# DDMSEAPILib — enums

## DDMAutoMapParts

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| MapOff | 0 |  |
| MapOn | 1 |  |
| MapAsk | 2 |  |
| MapDefault | 3 |  |

## DDMDlgTestTypes

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMJoint | 1 |  |
| DDMContact | 2 |  |
| DDMMotion | 3 |  |
| DDMSpring | 4 |  |
| DDMDamper | 5 |  |
| DDMCoupler | 6 |  |
| DDMBushing | 7 |  |
| DDMARForce | 8 |  |
| DDMAOForce | 9 |  |
| DDMImpactForce | 10 |  |
| DDMTraceCurve | 11 |  |
| DDMLDisplacement | 12 |  |
| DDMVelocity | 13 |  |
| DDMAcceleration | 14 |  |
| DDMReactionForce | 15 |  |
| DDMADisplacement | 16 |  |
| DDMPart | 17 |  |

## DDMElementType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMElement_part | 1 |  |
| DDMElement_joint | 2 |  |
| DDMElement_constrainedJoint | 3 |  |
| DDMElement_pointCurve | 4 |  |
| DDMElement_curveCurve | 5 |  |
| DDMElement_forceActionOnly | 6 |  |
| DDMElement_forceActionReaction | 7 |  |
| DDMElement_spring | 8 |  |
| DDMElement_damper | 9 |  |
| DDMElement_impact | 10 |  |
| DDMElement_coupler | 11 |  |
| DDMElement_partMotion | 12 |  |
| DDMElement_contactPair | 13 |  |
| DDMElement_coordSystem | 14 |  |
| DDMElement_tracePath | 15 |  |
| DDMElement_bushing | 16 |  |
| DDMElement_contact3D | 17 |  |
| DDMElement_linearDisplacement | 18 |  |
| DDMElement_angularDisplacement | 19 |  |
| DDMElement_linearVelocity | 20 |  |
| DDMElement_linearAcceleration | 21 |  |
| DDMElement_reactionForce | 22 |  |
| DDMElement_reactionMoment | 23 |  |

## DDMForceUnits

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMForce_kilogram | 1 |  |
| DDMForce_newton | 2 |  |
| DDMForce_kilonewton | 3 |  |
| DDMForce_pound | 4 |  |
| DDMForce_kilopound | 5 |  |
| DDMForce_dyne | 6 |  |
| DDMForce_ounce | 7 |  |
| DDMForce_millinewton | 8 |  |
| DDMForce_centinewton | 9 |  |
| DDMForce_poundal | 10 |  |

## DDMFunctionType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMFunction_constant | 1 |  |
| DDMFunction_step | 2 |  |
| DDMFunction_harmonic | 3 |  |
| DDMFunction_dataPoints | 4 |  |
| DDMFunction_expression | 5 |  |

## DDMIntegratorType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMIntegrator_GSTIFF | 1 |  |
| DDMIntegrator_WSTIFF | 2 |  |
| DDMIntegrator_SI2_GSTIFF | 3 |  |

## DDMJointType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMJoint_revolute | 1 |  |
| DDMJoint_cylindrical | 2 |  |
| DDMJoint_translational | 3 |  |
| DDMJoint_spherical | 4 |  |
| DDMJoint_planar | 5 |  |
| DDMJoint_universal | 6 |  |
| DDMJoint_screw | 7 |  |
| DDMJoint_fixed | 8 |  |
| DDMJoint_inline | 9 |  |
| DDMJoint_inplane | 10 |  |
| DDMJoint_parallel | 11 |  |
| DDMJoint_perpendicular | 12 |  |
| DDMJoint_orientation | 13 |  |
| DDMJoint_LineCylTan | 14 |  |
| DDMJoint_BistopDistancePointPoint | 15 |  |
| DDMJoint_GconDistancePointPoint | 16 |  |
| DDMJoint_BistopDistancePointPlane | 17 |  |
| DDMJoint_GconCoincidentPointCylinder | 18 |  |
| DDMJoint_GconDistancePointCylinder | 19 |  |
| DDMJoint_GconCoincidentPointCone | 20 |  |
| DDMJoint_PointCam | 21 |  |
| DDMJoint_GconCoincidentPointSphere | 22 |  |
| DDMJoint_GconDistancePointSphere | 23 |  |
| DDMJoint_LineLineAng | 24 |  |
| DDMJoint_GconDistanceLineLine | 25 |  |
| DDMJoint_BistopDistanceLineLine | 26 |  |
| DDMJoint_BistopAngleLineLine | 27 |  |
| DDMJoint_GconGear | 28 |  |
| DDMJoint_GconCoincidentLinePlane | 29 |  |
| DDMJoint_BistopDistanceLinePlane | 30 |  |
| DDMJoint_GconDistanceLinePlane | 31 |  |
| DDMJoint_GconCoincidentLineCylinder | 32 |  |
| DDMJoint_GconTangentLineCylinder | 33 |  |
| DDMJoint_GconDistanceLineCylinder | 34 |  |
| DDMJoint_BistopDistancePlanePlane | 35 |  |
| DDMJoint_BistopAnglePlanePlane | 36 |  |
| DDMJoint_GconTangentPlaneCylinder | 37 |  |
| DDMJoint_GconDistancePlaneCylinder | 38 |  |
| DDMJoint_SurfaceSurface | 39 |  |
| DDMJoint_PlaneCam | 40 |  |
| DDMJoint_GconDistanceCylinderCylinder | 41 |  |
| DDMJoint_PointSurface | 42 |  |
| DDMJoint_BistopDistanceConeCone | 43 |  |
| DDMJoint_PlaneCylTan | 44 |  |
| DDMJoint_CylinderCam | 45 |  |
| DDMJoint_GconTangentCylinderSurface | 46 |  |
| DDMJoint_GconTangentSphereSphere | 47 |  |
| DDMJoint_GconTangentSphereLine | 48 |  |
| DDMJoint_BistopDistancePointLine | 49 |  |
| DDMJoint_GconDistanceSphereLine | 50 |  |
| DDMJoint_GconTangentSpherePlane | 51 |  |
| DDMJoint_GconDistanceSphereSphere | 52 |  |
| DDMJoint_GconTangentSphereCylinder | 53 |  |
| DDMJoint_GconTangentSphereCone | 54 |  |
| DDMJoint_GconTangentPlaneCone | 55 |  |

## DDMMessageType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMMessageType_ErrorsAndWarnings | 1 |  |
| DDMMessageType_ErrorsOnly | 2 |  |
| DDMMessageType_AllMessages | 3 |  |
| DDMMessageType_NoMessages | 4 |  |

## DDMMotionType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMMotion_fixed | 1 |  |
| DDMMotion_free | 2 |  |
| DDMMotion_displacement | 3 |  |
| DDMMotion_velocity | 4 |  |
| DDMMotion_acceleration | 5 |  |

## DDMPartMotionType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMPart_excluded | 1 |  |
| DDMPart_moving | 2 |  |
| DDMPart_grounded | 3 |  |

## DDMPartParameterSource

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMPart_useUserSettings | 1 |  |
| DDMPart_useMaterial | 2 |  |
| DDMPart_usePart | 3 |  |

## DDMPlotResult

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMPlot_TranslationalDisplacement | 1 |  |
| DDMPlot_TranslationalVelocity | 2 |  |
| DDMPlot_TranslationalAcceleration | 3 |  |
| DDMPlot_AngularVelocity | 4 |  |
| DDMPlot_AngularAcceleration | 5 |  |
| DDMPlot_TotalForceOnPoint | 6 |  |
| DDMPlot_TotalForceAtLocation | 7 |  |
| DDMPlot_TotalTorqueOnPoint | 8 |  |
| DDMPlot_TotalTorqueAtLocation | 9 |  |
| DDMPlot_PowerConsumption | 10 |  |
| DDMPlot_PotentialEnergyDelta | 11 |  |
| DDMPlot_StrainKineticEnergy | 12 |  |
| DDMPlot_TranslationalKineticEnergy | 13 |  |
| DDMPlot_AngularKineticEnergy | 14 |  |
| DDMPlot_KineticEnergy | 15 |  |
| DDMPlot_TranslationalMomentum | 16 |  |
| DDMPlot_AngularMomentumAboutCM | 17 |  |
| DDMPlot_CMPosition | 18 |  |
| DDMPlot_CMVelocity | 19 |  |
| DDMPlot_CMacceleration | 20 |  |
| DDMPlot_CMAngularVelocity | 21 |  |
| DDMPlot_CMAngularAcceleration | 22 |  |
| DDMPlot_PressureAngle | 23 |  |
| DDMPlot_ElementForce | 24 |  |
| DDMPlot_ElementTorque | 25 |  |
| DDMPlot_ProjectionAngle | 26 |  |
| DDMPlot_MotionGeneratorForce | 27 |  |
| DDMPlot_MotionGeneratorTorque | 28 |  |

## DDMPlotXAxis

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMPlot_vsTime | 1 |  |
| DDMPlot_vsFrame | 2 |  |
| DDMPlot_vsResult | 3 |  |

## DDMProductId

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMProduct_SimplyMotion | 1 |  |
| DDMProduct_Motion | 2 |  |
| DDMProduct_MotionProfessional | 3 |  |

## DDMResultsComponent

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMComponent_x | 1 |  |
| DDMComponent_y | 2 |  |
| DDMComponent_z | 3 |  |
| DDMComponent_magnitude | 4 |  |

## DDMStatusType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMSolveFailed | 1 |  |
| DDMSaveFailed | 2 |  |
| DDMSucceeded | 3 |  |

## DDMTimeUnits

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DDMTime_hour | 1 |  |
| DDMTime_minute | 2 |  |
| DDMTime_second | 3 |  |
| DDMTime_millisecond | 4 |  |

