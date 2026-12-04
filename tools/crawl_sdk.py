"""Mirror the public Solid Edge SDK help (Document!X site) and convert it to Markdown.

Phase 1 (crawl): BFS over same-directory .html pages, raw HTML cached in CACHE.
Phase 2 (convert): guide pages -> docs/sdk-<ver>/guide/*.md,
                   reference pages -> docs/sdk-<ver>/reference/<Lib>/<Type>.md
                   (type page + all member pages merged into one file).

Usage: python tools/crawl_sdk.py crawl|convert|both [version=107] [cache_dir]
"""
import collections
import concurrent.futures as cf
import os
import re
import sys
import threading
import time
import urllib.parse

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify

MODE = sys.argv[1] if len(sys.argv) > 1 else "both"
VER = sys.argv[2] if len(sys.argv) > 2 else "107"
CACHE = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.environ.get("TEMP", "."), f"se_sdk_{VER}")
KNOWN_BASES = {
    # Public (no login) SDK help sites.
    "2022": "https://docs.sw.siemens.com/documentation/external/PL20200701135947994/en-US/api/",
}
BASE = KNOWN_BASES.get(VER, f"https://support.industrysoftware.automation.siemens.com/trainings/se/{VER}/api/")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "docs", f"sdk-{VER}")
SEEDS = ["Welcome.html", "SolidEdgeTOC.html", "ProgrammersGuide.html", "EnvironmentsToc.html"]
SKIP_RE = re.compile(r"^(stylesheets|script|images)/|\.(css|js|jpg|png|gif|swf)$", re.I)

session = requests.Session()
session.headers["User-Agent"] = "Mozilla/5.0 (docs mirror for personal reference)"


def cache_path(page):
    return os.path.join(CACHE, page.replace("/", "__"))


def fetch(page):
    cp = cache_path(page)
    if os.path.exists(cp):
        with open(cp, encoding="utf-8", errors="replace") as f:
            return f.read()
    for attempt in range(4):
        try:
            r = session.get(BASE + page, timeout=40)
            if r.status_code == 404:
                return None
            r.raise_for_status()
            r.encoding = r.apparent_encoding if r.encoding is None else r.encoding
            text = r.text
            with open(cp, "w", encoding="utf-8") as f:
                f.write(text)
            return text
        except requests.RequestException:
            time.sleep(2 * (attempt + 1))
    return None


def links(html):
    out = set()
    for m in re.finditer(r'href="([^"#?]+\.html?)', html, re.I):
        href = urllib.parse.unquote(m.group(1))
        if "://" in href or href.startswith("/") or SKIP_RE.search(href):
            continue
        out.add(href)
    return out


def crawl():
    os.makedirs(CACHE, exist_ok=True)
    seen, lock = set(SEEDS), threading.Lock()
    queue = collections.deque(SEEDS)
    done = 0
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        futures = {}
        while queue or futures:
            while queue and len(futures) < 32:
                p = queue.popleft()
                futures[ex.submit(fetch, p)] = p
            fin, _ = cf.wait(list(futures), return_when=cf.FIRST_COMPLETED)
            for fu in fin:
                p = futures.pop(fu)
                html = fu.result()
                done += 1
                if html:
                    for l in links(html):
                        with lock:
                            if l not in seen:
                                seen.add(l)
                                queue.append(l)
                if done % 500 == 0:
                    print(f"crawled {done}, queued {len(queue)}, seen {len(seen)}", flush=True)
    print(f"crawl done: {done} pages")


# ---------------------------------------------------------------- conversion

def code_lang(title, code):
    t = (title or "").lower()
    if "c#" in t or "csharp" in t:
        return "csharp"
    if "c++" in t or "cpp" in t:
        return "cpp"
    if "python" in t:
        return "python"
    if "visual basic" in t or "vb" in t:
        return "vb"
    if re.search(r"^\s*(using |namespace |\[STAThread\])", code, re.M):
        return "csharp"
    if re.search(r"^\s*#include", code, re.M):
        return "cpp"
    return "vb"


def unwrap_code_tables(node, store):
    """Document!X puts samples in <table><th>Title | Copy Code</th>...<pre>..</pre></table>.
    Replace each with a placeholder token; md() swaps fenced code back in after markdownify."""
    for pre in list(node.find_all("pre")):
        table = pre.find_parent("table")
        code = pre.get_text().replace("\xa0", " ").replace("\r", "").strip("\n")
        lines = code.split("\n")
        if len(lines) > 6 and sum(1 for l in lines[1::2] if not l.strip()) > 0.8 * (len(lines) // 2):
            code = "\n".join(lines[0::2])  # source was double-spaced
        title = ""
        if table is not None:
            th = table.find("th")
            if th:
                title = re.sub(r"\s*Copy Code\s*$", "", th.get_text(" ", strip=True)).strip()
        if not title:
            tab = pre.find_parent(class_=re.compile(r"(i-filtered-content|FilteredContent)"))
            if tab is not None:
                title = {"CS": "C#", "VB.NET": "Visual Basic", "CPP": "C++"}.get(
                    " ".join(tab.get("class", [])).split("-")[-1], "")
                title = f"Example ({title})" if title else ""
        lang = code_lang(title, code)
        key = f"XXCODEBLOCK{len(store)}XX"
        store[key] = (f"**{title}**\n\n" if title else "") + f"```{lang}\n{code}\n```"
        (table if table is not None else pre).replace_with(f"\n\n{key}\n\n")


def md(node):
    if node is None:
        return ""
    for pop in node.select(".PopupContent, .i-popup-content, script, style"):
        pop.decompose()
    store = {}
    unwrap_code_tables(node, store)
    text = markdownify(str(node), heading_style="ATX", bullets="-", escape_underscores=False,
                       escape_asterisks=False)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    for k, v in store.items():
        text = text.replace(k, "\n\n" + v + "\n\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return text.strip()


def fix_links(text):
    # Rewrite links to other SDK pages to point at converted markdown.
    def rep(m):
        label, href = m.group(1), m.group(2)
        href = urllib.parse.unquote(href)
        if "://" in href:
            return m.group(0)
        page = href.split("#")[0]
        if not page.lower().endswith((".html", ".htm")):
            return label
        stem = page.rsplit(".", 1)[0]
        parts = stem.split("~")
        if len(parts) >= 2:
            lib, typ = parts[0], re.sub(r"_(members|properties|methods|events)$", "", parts[1])
            anchor = ("#" + parts[2].lower()) if len(parts) > 2 else ""
            return f"[{label}](../reference/{lib}/{typ}.md{anchor})"
        return f"[{label}](../guide/{stem}.md)"
    return re.sub(r"\[([^\]]*)\]\(([^)\s]+)\)", rep, text)


def section(soup, name):
    return soup.find(id=f"{name}SectionContent") or soup.find(id=f"i-{name}-section-content")


def vb_syntax(soup):
    sec = section(soup, "syntax")
    if sec is None:
        return ""
    vb = sec.find(class_=re.compile(r"FilteredContentVisual|i-filtered-content-VB"))
    target = vb or sec
    for br in target.find_all("br"):
        br.replace_with("\n")
    txt = target.get_text("").replace("\xa0", " ")
    txt = re.sub(r"\n\s*\n+", "\n", txt).strip()
    return re.sub(r"^Visual Basic\s*", "", txt)


def params(soup):
    sec = section(soup, "parameters")
    if sec is None:
        return ""
    out = []
    for dt in sec.find_all("dt"):
        dd = dt.find_next_sibling("dd")
        desc = ""
        if dd:
            for t in dd.select("table"):  # giant enum value tables
                t.decompose()
            desc = re.sub(r"\s+", " ", dd.get_text(" ")).strip()
        out.append(f"- **{dt.get_text(strip=True)}** — {desc}")
    if not out:
        return md(sec)
    return "\n".join(out)


def examples(soup):
    sec = section(soup, "example")
    if sec is None:
        return ""
    for ul in sec.select("ul"):  # language tab headers ("Example (Visual Basic)")
        if ul.find("a", href=re.compile("^#(i-tab-content|TabContent)")):
            ul.decompose()
    return md(sec)


def page_title(soup):
    t = (soup.find(id="PageTitleText") or soup.find(class_="i-page-title-text") or soup.find(id="PageTitle")
         or soup.title)
    return re.sub(r"\s+", " ", t.get_text(" ")).strip() if t else ""


def convert_reference(page, soup):
    parts = []
    title = page_title(soup)
    parts.append(f"### {title}\n")
    for name, fn in (("description", lambda s: md(section(s, "description"))),
                     ("syntax", vb_syntax), ("parameters", params),
                     ("propertyvalue", lambda s: md(section(s, "propertyvalue"))),
                     ("returnvalue", lambda s: md(section(s, "returnvalue"))),
                     ("remarks", lambda s: md(section(s, "remarks"))),
                     ("example", examples)):
        body = fn(soup)
        if not body:
            continue
        if name == "syntax":
            parts.append("```vb\n" + body + "\n```\n")
        elif name == "description":
            parts.append(body + "\n")
        else:
            label = {"propertyvalue": "Property value", "returnvalue": "Return value"}.get(name, name.capitalize())
            parts.append(f"**{label}**\n\n{body}\n")
    return fix_links("\n".join(parts))


def convert():
    files = sorted(os.listdir(CACHE))
    ref = collections.defaultdict(dict)  # (lib,type) -> {member or '' : md}
    guide_dir = os.path.join(OUT, "guide")
    os.makedirs(guide_dir, exist_ok=True)
    nguide = 0
    for fn in files:
        if not fn.lower().endswith((".html", ".htm")) or "__" in fn:
            continue
        with open(os.path.join(CACHE, fn), encoding="utf-8", errors="replace") as f:
            html = f.read()
        soup = BeautifulSoup(html, "html.parser")
        stem = fn.rsplit(".", 1)[0]
        parts = stem.split("~")
        if len(parts) >= 2:
            if re.search(r"_(members|properties|methods|events)$", parts[-1]):
                continue
            lib, typ = parts[0], parts[1]
            member = "~".join(parts[2:])
            ref[(lib, typ)][member] = convert_reference(fn, soup)
        else:
            body = soup.find(id="BodyContent") or soup.find(id="i-body-content") or soup.body
            for el in body.select("#BeforeHeaderContent, #HeaderContent, #FooterContent, .BreadcrumbsContainer, "
                                  "#ToggleAllSectionsLink, #i-before-header-content, #i-header-content, "
                                  "#i-footer-content, .i-breadcrumbs-container, .i-collapse-all, .i-expand-all"):
                el.decompose()
            text = fix_links(md(body))
            if len(text) < 40:
                continue
            with open(os.path.join(guide_dir, stem + ".md"), "w", encoding="utf-8") as f:
                f.write(f"<!-- Source: {BASE}{fn} -->\n# {page_title(soup)}\n\n{text}\n")
            nguide += 1
    libs = collections.defaultdict(list)
    for (lib, typ), members in ref.items():
        d = os.path.join(OUT, "reference", lib)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, typ + ".md"), "w", encoding="utf-8") as f:
            f.write(f"<!-- Source: {BASE}{lib}~{typ}.html -->\n# {lib}.{typ}\n\n")
            if "" in members:
                f.write(members[""] + "\n\n")
            for m in sorted(k for k in members if k):
                f.write(f'<a id="{m.lower()}"></a>\n\n## {typ}.{m}\n\n' + members[m] + "\n\n")
        libs[lib].append((typ, len(members)))
    for lib, types in libs.items():
        with open(os.path.join(OUT, "reference", lib, "README.md"), "w", encoding="utf-8") as f:
            label = f"Solid Edge {VER}" if len(VER) == 4 else f"Solid Edge ST{VER[-1]}"
            f.write(f"# {lib} ({label} SDK help)\n\n")
            for typ, n in sorted(types):
                extra = f" ({n - 1} members)" if n > 1 else ""
                f.write(f"- [{typ}]({typ}.md){extra}\n")
    write_index(libs, guide_dir)
    print(f"guide pages: {nguide}, reference types: {len(ref)}, libs: {sorted(libs)}")


def write_index(libs, guide_dir):
    guides = sorted(f[:-3] for f in os.listdir(guide_dir) if f.endswith(".md"))
    whatsnew = [g for g in guides if re.search(r"WhatsNew$", g)]
    readmes = [g for g in guides if re.search(r"Readme$", g)]
    other = [g for g in guides if g not in whatsnew and g not in readmes]
    label = f"Solid Edge {VER}" if len(VER) == 4 else f"Solid Edge ST{VER[-1]}"
    L = [f"# {label} SDK help (Markdown mirror)", "",
         f"Converted from {BASE} by `tools/crawl_sdk.py`. Reference pages merge each type's page with all of its "
         "member pages (description, VB syntax, parameters, remarks, VB.NET/C# examples); members are anchored as "
         "`Type.md#membername` (lower case).", "",
         "## Programmer's Guide", "", "Start with [ProgrammersGuide](guide/ProgrammersGuide.md).", ""]
    L += [f"- [{g}](guide/{urllib.parse.quote(g)}.md)" for g in other]
    L += ["", "## What's New (API changes per release)", ""]
    L += [f"- [{g}](guide/{g}.md)" for g in whatsnew]
    L += ["", "## Reference", "", "| Library | Types |", "|---|---|"]
    L += [f"| [{lib}](reference/{lib}/README.md) | {len(t)} |" for lib, t in sorted(libs.items())]
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    if MODE in ("crawl", "both"):
        crawl()
    if MODE in ("convert", "both"):
        convert()
