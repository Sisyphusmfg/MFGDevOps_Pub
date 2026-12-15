---
title: Manufacturing system design — three steps, one joint — Three-step fastened joint — manufacturing system design (Research Report)
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: true
agent_maintenance: true
authority_rank: 1
persona: Marc Dugas
source: "Teaching model, 2026-12-06. Licensed standard texts were not opened. Blocked hosts: www.iso.org, www.aiag.org, en.wikipedia.org, standards.nasa.gov."
context_folder: Workstreams/Product_Lifecycle/
---

# Manufacturing system design — three steps, one joint

> **Published.** Marc Dugas, 2026-12-06, 8:34 PM America/New_York: make the Product Lifecycle files published and agent grounding. This file is the system model for one fastened joint. `Status: Active`. `agent_grounding: true`. Open questions stay open. It is not a torque specification.

**Route:** root [`README.md`](../../README.md) → [`INDEX.md`](INDEX.md) → this file.

**Parent flow:** [`Product_Design_Lifecycle_Flow.md`](Product_Design_Lifecycle_Flow.md) is the gate model from requirements through end of life. Stage 9 of that flow, release to manufacturing, is the pile this file unpacks for one joint: process flow, process sheets, PFMEA, control plan, tooling.

**One line:** three verbs on the floor (align, start, torque) sit on a joint design whose clamp load, friction, and datums are still open, and on a stack of records that keep those facts from getting lost.

There is no `/research` skill in this repo. The route above is the one that was used.

## The worked example

The operator does three things:

1. Align two parts.
2. Start a bolt.
3. Torque the fastener.

The joint those verbs belong to, called **J-001** here, is a teaching joint:

| Fact | Value in this example | Standing |
|------|------------------------|----------|
| Members | Two steel brackets. P-A has the clearance hole. P-B has no formed thread. | Chosen so the captured-nut rule applies |
| Female thread | Weld nut, welded in prefab | From the rank-1 DFM rule for structural members, weld-nut section. That DFM rule document is not in this public copy. |
| Fastener | One M8×1.25 bolt, property class 8.8, hexagon head | Size and class named. Proof load and stress area are ISO 898-1 table values and were not read from the standard |
| Coating | A zinc-flake callout (ISO 10683 is the usual document). Friction is a separate test | Coating text and friction text were not opened |
| Clamp load | The product CTQ | Minimum and maximum are **OPEN**. They come from the service load, which this example does not invent |
| Torque window | What the tool is allowed to stop inside | **OPEN** until a friction test exists |
| Station | One station, one fixture, the three steps in order | A balance sketch below uses an assumed takt. It is not a time study |

The frame bolting draft is a different station: four frame pieces, 32 bolts, a DC nutrunner, facts from Marc on 2026-12-02. That PFMEA is not in this public copy. This file does not revise that PFMEA.

## How this ERD was built

Marc asked to see the construction, so the diagram was grown in five snapshots. Each snapshot was rendered with `@mermaid-js/mermaid-cli` before the next entities were added. Snapshot 6 followed his review on 2026-12-06: every process step enters the PFMEA, the tool class follows the failure severity and the risk the customer will accept, and `Produces` sits between `Tool` and `TraceabilityRecord`. Snapshot 7 adds the path that puts the specified bolt at the station. Snapshot 8 puts `PlanForEveryPart` on the bolt specification. Snapshot 9 draws the work-instruction task into `Produces`. Snapshot 10 monitors pass or fail and updates the PFMEA occurrence rate. Snapshot 11 selects the fastening program from the clamp-load window, and adds the resource that operates the tool: an operator or automation, under the execution system.

Marc flagged the missing ERP identifiers on 2026-12-07. On 2026-12-15 he said to add them. Snapshot 12 is the diagram below. It adds the product model, the production work order, and the serialized unit. Fields that come from the ERP are marked `from ERP`. The station does not assign those values. This example does not invent them.

The construction rule was: start from the three verbs, and add an entity only when a fact can change, or be missing, on its own.

1. **Product design first.** Before anyone can write "torque," the joint has to say what clamp load is required, which bolt, which thread, which coating, which friction case, how the members share load, and which datums put the holes on the same axis. Those became `ProductDesign` through `Specification`. `Coating` and `FrictionCase` are both children of `Fastener` and are not children of each other. A coating callout does not set the torque coefficient.
2. **Then the artifacts that carry those facts to the floor.** A process step does not hold the datum scheme, the torque window, and the part bin as attributes. The sheet, the work instruction, the fixture locator, the fastening strategy, and the monitoring window each carry one of them. `Locator` points at `AlignmentFeature`, so the pin in the fixture is the same feature the drawing toleranced.
3. **Then what can go wrong, split into effect, mode, and mechanism.** `FailureEffect` points at the `CTQ` it violates. `Cause` holds the mechanism. `PreventionControl` and `DetectionControl` are separate, because a step can have one and lack the other. The torque window is a `DetectionControl` (`MonitoringWindow` implements it). It is not the clamp-load CTQ.
4. **Then the person, the money, and the record.** `ErgoAssessment` and `RiskAssessment` hang off the step, because the load changes with the verb. `ROI_Case` hangs off the station, because the capital choice is about the station. The tool does not write `TraceabilityRecord` directly. It performs a `Produces` act, and that act writes the record. The control plan and a detection method maintain the act. `CalibrationRecord` hangs off the tool only. A rundown record does not contain its own proof of calibration. The two meet at `Tool`.
5. **Cardinality from this joint, loosened only where a second instance is normal.** One joint has one clamp target and one or more steps. One step has one process sheet. One step enters one PFMEA. One tool performs many `Produces` acts. A `Produces` act writes zero or one trace record: a hand may write none, and a powered tool with process control writes one. One CTQ has many failure effects. A second clamp target would be a different joint, so that link stays one-to-one. One product model is ordered on many work orders. One work order builds many serialized units. One unit is one serial of one model. One act runs on one unit.
6. **Then the ERP identity of the unit.** The work order number, the product model number, and the serial number each come from the ERP, and each can change, or be missing, on its own. `ProductModel` is the model the order builds. `ProductionWorkOrder` is that order. `PartSerial` is the serialized unit, the assembly instance. The act and the torque record are about that unit. The torque record also names the joint. `PM_WorkOrder` stays the maintenance order on the tool. It is not this work order.

Poka-yoke is not its own entity. It is a `PreventionControl` whose `controlClass` says contact, count, or motion-step, and whose `stopsTheStep` says whether a failed check withholds the next step. Shingo's source-inspection book is the published classification (see Sources). The book was not quoted.

| Snapshot | What was added | Entities | Relationships |
|----------|----------------|----------|---------------|
| 1 | Product design: parts, joint, fastener, friction, clamp, datums, CTQ, DFM rule, specifications | 15 | 18 |
| 2 | Process flow, sheets, instructions, station, fixture, locators, tool, strategy, windows, presentation | 26 | 34 |
| 3 | PFMEA chain and control plan, measurement system, MSA | 37 | 54 |
| 4 | Ergonomics, task risk, ROI, trace record, calibration, PM, MES hold, UNS message | 47 | 68 |
| 5 | Same model as snapshot 4, titled | 47 | 68 |
| 6 | Review: every step enters the PFMEA; tool class follows severity and customer risk; `Produces` between tool and trace record | 49 | 76 |
| 7 | Bolt path: design specification, procurement, receiving, warehouse dispatch, lineside receipt, and the lot that ties them | 56 | 89 |
| 8 | Plan for every part on the bolt specification, governing the order, the warehouse issue, and the lineside location | 57 | 94 |
| 9 | Work-instruction task feeds `Produces` | 57 | 95 |
| 10 | Execution system monitors pass or fail. Classified fails update the PFMEA occurrence rate | 60 | 101 |
| 11 | Clamp-load window selects the fastening program. Resource operates the tool: operator fed by the work instruction, or automation that reports ready before the tool starts | 62 | 109 |
| 12 | ERP identity: product model, production work order, and the serialized unit. The act and the torque record are about that unit. Fields marked `from ERP` are assigned by the ERP | 64 | 114 |

No entity pair is related twice. A second fact about the same pair is an attribute or a child entity.

## The walk, one artifact at a time

Each artifact below names its inputs, its outputs, the role that owns it, and the decision it is carrying. Empty numbers stay empty.

### 1. Product design — the joint

| | |
|---|---|
| Artifact | `ProductDesign`, `Part`, `Joint`, `JointMember`, `Fastener`, `ThreadSpec`, `Coating`, `FrictionCase`, `ClampLoadTarget`, `StiffnessModel`, `AlignmentFeature`, `GDTCallout` |
| Inputs | Service loads on the two brackets. The environment (vibration, temperature, disassembly). The material of each member. |
| Outputs | A joint with a role on each member (clearance side, threaded side), a bolt callout, a coating callout, a friction-test requirement, a clamp-load window, a stiffness story, and positioned holes tied to datums. |
| Owner | Product design engineer. Manufacturing engineering is in the review that accepts the datums and the weld nut. |
| Decision it carries | Where the clamp window sits between slip on the low side and yield or strip on the high side. Which member carries the female thread. How much of an external load the bolt will see. |

VDI 2230 is the calculation method for a highly stressed cylindrical bolted joint. A public calculator that claims to follow VDI 2230 Blatt 1:2015 defines the tightening factor as maximum preload divided by minimum preload, from friction scatter and tool scatter, and it takes the recommended torque at the low-friction end so the bolt is not the one that yields (kotaooka/torque-calc, Sources). This draft does not copy that formula and does not produce a torque.

The short form used in the NASA Goddard procedure, as restated by the torque-studio notes, is T = K · D · P. The same notes say measured nut factors for one fastener can differ by a factor of three between dry and lubricated, that a low K is the overload case, and that a high K is the slip case. Junker (SAE 690055) is cited there for transverse slip as the self-loosening mechanism: once the joint slides sideways, the thread can walk out. A low clamp load is a failure mode of its own.

`StiffnessModel` is the load-sharing story: after seating, an external load splits between the bolt and the compressed members, and embedding after the tool stops takes clamp load away. The split and the embedding loss for J-001 are **OPEN**.

`AlignmentFeature` and `GDTCallout` are the position of the clearance hole and the weld-nut pilot against a datum reference frame (ASME Y14.5 is the usual document; the text was not opened). The bolt can start square only if those callouts and the fixture pins describe the same features.

### 2. Specifications, CTQs, and the DFM rule

| | |
|---|---|
| Artifact | `Specification`, `CTQ`, `DFMRule` |
| Inputs | The joint above. External documents. The captured-nut rule. |
| Outputs | Named characteristics, each with a target and a tolerance or an explicit OPEN. The DFM rule that selected the weld nut. |
| Owner | Design owns the CTQ list. Quality flags special characteristics. Manufacturing engineering owns the DFM rule application in the review. |
| Decision it carries | Which characteristics are special. Whether a number lives on the drawing or is still unknown. |

The house research on PFMEA functions says to write the measurable down: a verb-noun with no characteristic gives the failure mode nothing to negate, and the control plan nothing to carry. The note on PFMEA function measurables (2026-11-01) is not in this public copy. That note's recommendation is still a proposal in its own words. The finding used here is the one that note states: name the characteristic.

J-001's CTQs:

| ID | Characteristic | Target in this draft |
|----|----------------|----------------------|
| C1 | Clamp load | OPEN. Min and max from the service load and the tightening factor |
| C2 | Thread survives, with a designed engagement length | Engagement length OPEN. The function-measurables note uses "≥2 full threads" as an illustration of writing a number down. That illustration is not this joint's engagement |
| C3 | Specified parts, one orientation, seated on the datums | Pins accept one orientation. Seat sensors true |
| C4 | Faying faces meet | Gap limit OPEN |
| C5 | Specified bolt: class, size, length, coating | M8×1.25, class 8.8, length OPEN, coating called out, friction tested |
| C6 | One accepted rundown on this serial | Batch count 1, result OK. The serial is the ERP serial on `PartSerial` |

The DFM rule used here is the rank-1 rule: on a structural member with no formed thread, the female thread is a captured nut, and a loose nut is not acceptable. The weld nut is welded in prefab. The same rule's missing-nut section says a missing nut is detected by torque and angle in the fastening system, or by a torque-wrench audit. That is a detection of presence. It is not a measurement of clamp load.

Specifications this model points at, and did not open, are listed under Sources. `Specification` is in the diagram so each CTQ and the fastener can name the document they depend on.

### 3. Process flow

| | |
|---|---|
| Artifact | `ProcessFlow`, `ProcessStep` |
| Inputs | The released design, or a design still in review. The three verbs. The CTQs. The ERP product model, the work order, and the serial of the unit (section 13). |
| Outputs | An ordered flow. The bolt's path to the station, then the three assembly verbs. Each step has a verb-noun and a named measurable. The act on each step is on that serial. |
| Owner | Manufacturing engineer for the station steps. Purchasing, receiving, the warehouse, and material handling own the path that feeds the station. The ERP owns the work order number, the product model number, and the serial number. |
| Decision it carries | Which verbs are separate steps. Whether align, start, and torque are one station or three. Whether the bolt's lot is recorded when the station consumes it. The ERP serial is on the unit the steps run on. |

| Step | Verb-noun | Measurable written on the step |
|------|-----------|--------------------------------|
| 02 | Release the bolt specification | The buyable callout matches C5: class, size, length, coating, and the friction requirement |
| 04 | Procure the bolt | The order cites that specification and an approved supplier |
| 06 | Receive the bolt | The lot, the quantity, and the certs match the order. Disposition is accept, hold, or reject |
| 08 | Dispatch the bolt from the warehouse | The issued lot is a lot that was received, and the destination is this line |
| 09 | Receive the bolt lineside | The lineside location holds one SKU, and the lot matches the dispatch |
| 10 | Align the two brackets | Seat sensors true, and the pins accept only one orientation, before the tool can start |
| 20 | Start the bolt | The specified bolt is on its thread. Identity and a clean start |
| 30 | Torque the fastener | Torque and angle inside the strategy windows. The numeric windows are OPEN |

Steps 02 through 09 are how the bolt arrives. Steps 10 through 30 are what the station does with it. On J-001 the bolt is specific to this joint, so these supply steps sit on this joint's flow. A catalog bolt used on many joints would hang the same chain off `BoltSpecification` instead of off one joint.

### The bolt's path to the station

| | |
|---|---|
| Artifact | `BoltSpecification`, `PlanForEveryPart`, `Supplier`, `ProcurementOrder`, `Receipt`, `MaterialLot`, `WarehouseDispatch`, `LinesideReceipt` |
| Inputs | `Fastener`, `Coating`, `FrictionCase`, and C5. Usage at the station. An approved supplier. A warehouse bin and a lineside location. |
| Outputs | A released buyable specification. A plan for that part number. An order that follows the plan. A received lot with a disposition. A warehouse issue. A lineside confirmation that stocks `PartPresentation`. |
| Owner | Product design releases the specification. Production control owns the plan for every part. Purchasing places the order. Receiving dispositions the lot. The warehouse dispatches it. Material handling and the station confirm it lineside. Quality owns the cert check and the hold. |
| Decision it carries | Order method, pack quantity, and delivery frequency. Which supplier the plan names. Inspect the lot, or put it away on the paperwork. Whether `Produces` records the lot it consumed. |

The design specification is not the fastener sketch. `BoltSpecification` is the released callout purchasing can buy: part number, revision, class, size, length, coating, and the friction requirement. It cites the external `Specification` documents (ISO 898-1 for the class, and the coating document). A new revision is a new specification. An open order against the old revision is a different object, which is why the order points at one specification.

`PlanForEveryPart` is the standing plan for that part number. It is not an order and it is not a tote. It names the supplier, the order method, the pack quantity, the delivery frequency, the warehouse bin, and the lineside location. `ProcurementOrder`, `WarehouseDispatch`, and `PartPresentation` read it. A new order follows the same plan. A new lot follows the same plan. The plan changes when the part number, the pack, the bin, or the lineside address changes. It does not change because a lot arrived.

`Supplier` is approved for that specification before any order. The plan names which approved supplier the orders use. `ProcurementOrder` is one line: this specification, this supplier, this quantity, taken from the plan. `Receipt` is the goods receipt against that line. A receipt creates one or more `MaterialLot` records. The lot is the identity that has to survive the rest of the trip. `WarehouseDispatch` draws one lot and names the line the plan already named. `LinesideReceipt` confirms that the tote which arrived is that lot, at the location the plan designated, and it fills `PartPresentation`.

A break at any handoff is how R5, the wrong bolt, gets to the operator's hand. The station tool still cannot see property class or coating. The checks that can see them are on this path: the cert at receiving, the scan at dispatch, and the scan at lineside. `Produces` may consume the lot (`consumedOn`). When it does, a bad lot can be joined to the serial that was fastened. When it does not, the genealogy stops at the lineside location.

The lifecycle flow names this document as part of release to manufacturing, next to the mBOM, the PFMEA, and the control plan.

### 4. Process sheet and work instruction

| | |
|---|---|
| Artifact | `ProcessSheet`, `WorkInstruction` |
| Inputs | The step, the CTQs, the fastening strategy once it exists, the fixture. |
| Outputs | One sheet per step. One or more instructions that state the measurable. Each instruction is a task the execution system is allowed to run. A picture of the orientation. The reaction when the result is NOK. |
| Owner | Manufacturing engineer writes them. The execution system runs the task. Production supervises the run. Quality checks that special characteristics appear, which is the expectation already recorded in the function-measurables note from IATF 16949. |
| Decision it carries | How much judgment the instruction leaves the operator. Whether the task on the sheet is the task the controller and the operator are given. An instruction that says "tighten securely" has dropped C1. |

For J-001 the torque instruction cannot yet contain a newton-metre target. Writing one from a catalog K would publish a number the friction case has not earned. The instruction can say which program, which window names, and what a NOK looks like, and it can point at the OPEN friction case.

`WorkInstruction` feeds `Produces`. Each execution act runs one task from the sheet, in the sheet's order, with that task's measurable. The sheet is not only a document the operator can read. It is the task list the execution system is given. The instruction that feeds an act is one of the instructions on that step's sheet.

### 5. Cycle time and line balance

| | |
|---|---|
| Artifact | Attributes of `Station` and `ProcessStep` (sequence, and the time study when one exists). There is no separate balance entity. A balance is a comparison of the step times with takt. |
| Inputs | Available time, demand, and element times. |
| Outputs | Takt, the sum of the three steps, and a statement of whether one station holds them. |
| Owner | Manufacturing engineer, with production on the staffing. |
| Decision it carries | One station or a split. The split changes fixtures, trace points, and the ergo cycle. |

Sketch only, every time marked assumed, not a study:

| Element | Assumed seconds |
|---------|-----------------|
| Get and align the two parts | 15 |
| Start the one bolt | 8 |
| Run the tool | 12 |
| Handle in and out | 10 |
| Sum | 45 |
| Assumed takt | 60 |

Forty-five seconds sits inside a 60-second takt, with 15 seconds left. The same station with eight of the same bolts, and the same assumed 8 s and 12 s per bolt, is 8×8 + 8×12 = 160 seconds of start and torque before align and handle. That station does not fit the same takt. The schema does not grow. The instances and the repetition do.

### 6. Fixture, locators, and part presentation

| | |
|---|---|
| Artifact | `Fixture`, `Locator`, `PartPresentation` |
| Inputs | `AlignmentFeature` and its GD&T. The part numbers. The bolt SKU. |
| Outputs | A fixture whose pins and pads are the drawing datums. A presentation that offers one bolt SKU and one orientation of each bracket. |
| Owner | Manufacturing engineer, with the tool designer. |
| Decision it carries | Whether the part can be loaded reversed. Whether two bolt lengths can reach the same hand. |

`Locator` embodies `AlignmentFeature`. A pin that is "close enough" and a hole that is toleranced to a different datum are two features, and the bolt will start at an angle. Asymmetric pins are the contact poka-yoke for orientation. One SKU in the bolt presentation is the counting and selection control for C5. A mixed bin is a cause, not a training problem.

### 7. Fastening strategy and the tool

| | |
|---|---|
| Artifact | `Tool`, `FasteningStrategy`, `MonitoringWindow`, `CustomerRiskAcceptance` |
| Inputs | The clamp target, the friction case, the severity on each failure mode for this step, and the risk the customer will accept. |
| Outputs | A tool class, a strategy (torque, or torque plus angle), and windows. For J-001 the windows are named and their numbers are OPEN. The class for step 30 is OPEN until severity is confirmed and the customer has accepted a risk. |
| Owner | Manufacturing engineer. The customer owns the accepted risk. Quality owns the capability evidence. Maintenance owns calibration and PM. |
| Decision it carries | Which of the three tool classes the severity requires, and whether the customer accepts a lower class. Torque-only versus torque-angle comes after the class is a powered tool. |

Torque-only stops on a torque. The preload that torque produced moves inversely with K, so the same click is a high clamp when friction is low and a low clamp when friction is high. Torque plus angle, with the angle counted from a snug torque, gives the rundown a second signature: a cross-thread and a strip show torque and angle disagreeing, and a rehit on an already seated bolt shows little angle. The frame bolting draft records that two-stage pattern (snug with rehit detection, then an angle window) as the strategy on that station. The numbers there are OPEN too.

The tool class is one of three. A **hand**. A **manual tool**, such as a click wrench. A **powered tool with process control**, such as a DC nutrunner, handheld or on the fixture. `FailureMode` carries the severity that requires a class (`severityRequires`). `CustomerRiskAcceptance` is the risk the customer will accept, and it selects the class that is actually used (`selectsClass`). A high severity requires the powered tool with process control. A lower class is available when the customer has accepted that residual risk in writing on `CustomerRiskAcceptance`. Steps 10 and 20 on J-001 are the hand. The class for step 30 stays OPEN until those two inputs are filled.

VDI/VDE 2862 is the document that sets minimum requirements on the tightening system from the consequence of joint failure. The text was not opened. It is the published form of the same choice. The category of J-001 is an open question, and so is the customer's accepted risk.

`ClampLoadTarget` selects `FasteningStrategy`. The window is the allowable preload from the service load and the losses, up to the load the bolt and the parts can take. The program type is legal when that window is at least as wide as the program's tightening factor. The factor comes from the friction scatter and the tool. The numbers for J-001 wait on a real design. This file does not fill them. The method Marc named on 2026-12-06 is his note "How is the clamp load window determined" (Google Doc `1pP76fPhfUH8pyJRiaNVtNlJBkpuFH3nNTNqbw_torN4`).

ISO 16047 is the torque/clamp-force test that fills `FrictionCase`. It was not opened. The entity exists so the model has somewhere for K to live that is not the coating and not the work instruction.

### 8. PFMEA

| | |
|---|---|
| Artifact | `PFMEA`, `PFMEA_Item`, `FailureMode`, `FailureEffect`, `Cause`, `PreventionControl`, `DetectionControl` |
| Inputs | Every process step. The CTQs. The work elements at each step (person, fixture, tool, part, method, measurement). A step that is missing from the PFMEA is a missing row, not a step with no risk. |
| Outputs | One row per failure mode, with the effect pointing at a CTQ, the mechanism in `Cause`, and the controls split into prevention and detection. |
| Owner | Manufacturing engineer and quality engineer, in a cross-functional review. This draft has no named team. |
| Decision it carries | Which effects can leave the station. Where detection actually sits (often one step later). Which rows have no detection at all. |

Method named, handbook not opened: AIAG & VDA FMEA, seven steps (planning, structure, function, failure, risk, optimization, documentation). Action priority is the handbook's ranking. This draft does not score action priority, because the handbook tables were not opened (`www.aiag.org` is blocked). Detection is **OPEN**. Occurrence is not a guessed rating. A fail that is classified to a failure mode updates `OccurrenceRate` on that PFMEA row. Until the execution system has results, the rate is empty. There is no defect history in this draft. Severity below is a proposed assumption of this teaching scale, not a handbook score. `Confirmed by` and `Confirmed date` are empty.

Proposed severity, assumption: **9** when the joint can leave unclamped, yielded, stripped, with the wrong bolt, or missing the bolt. **8** when geometry or preload distribution is wrong and the bolt is still present.

| ID | Step | Failure mode | Mechanism (`Cause`) | Prevention | Detection | S |
|----|------|--------------|---------------------|------------|-----------|---|
| R1 | 10 | Parts not on the datums | Pin not entered, or the operator stops short | P1 pins, P2 seat interlock | D1 seat sensor | 8 |
| R2 | 10 | Wrong part or reversed part | Similar parts in one bin, or a symmetric outline | P1 asymmetric pins, P3 presentation | D2 scan | 8 |
| R3 | 10 | Gap at the faying faces | Debris, burr, or weld spatter between the faces | P4 upstream face condition | None on this station | 8 |
| R4 | 20 | Cross-thread | Bolt started at an angle, or step 10 left the holes offset | P1, P5 chamfer and align-complete before start | D3 torque-angle at step 30 | 9 |
| R5 | 20 | Wrong bolt | Mixed stock: class, length, or coating | P3 one SKU presented | Length may show up as angle. Class and coating have no detection in the tool | 9 |
| R6 | 20 | Bolt never started | No count on the start | P6 counted presentation | D4 batch count at step 30, which a rehit can satisfy | 9 |
| R7 | 30 | Clamp load low | Friction higher than the torque setting assumed, early stop, embedding after the tool stops, or a gap closing under the bolt | P7 windows once K is known, P2 seat | D3 torque window. The window measures torque | 9 |
| R8 | 30 | Clamp load high, or the bolt yielded | Friction lower than assumed, or tool overshoot | P7 windows set from the low-friction case | D3 upper windows | 9 |
| R9 | 30 | Stripped thread | Engagement too short, over-torque, or spatter in the weld nut | P8 designed engagement and a thread mask at weld | D3 torque collapses while angle runs | 9 |
| R10 | 30 | Started, not torqued | The fixture releases without an OK | P9 release only on OK | D5 missing OK holds the serial | 9 |
| R11 | 30 | A rehit is stored as OK | A second pull on a seated bolt meets a torque with almost no angle | P10 rehit rule in the program | D3 angle from snug | 8 |
| R12 | 30 | Wrong program, or overdue calibration | Pset not locked to the serial, PM not interlocked | P11 program lock, P12 calibration due blocks enable | D6 audit and D7 MSA | 9 |
| R13 | 04 | Wrong bolt bought | The order cites an old revision, a different class, or a supplier who is not approved for this specification | P13 order cites the released specification and an approved supplier | D8 match of the order to the specification, before the order is sent | 9 |
| R14 | 06 | Nonconforming lot accepted | Identity or certs do not match the order, and receiving puts the lot away | P14 lot stays on hold until identity and certs match | D8 receiving check. A dock-to-stock rule deletes this detection | 9 |
| R15 | 08 | Wrong lot dispatched | The pick is from the neighboring bin, or the destination is the wrong line | P15 scan of lot and destination | D9 scan at dispatch | 9 |
| R16 | 09 | Wrong bolt accepted lineside | The tote is not the dispatched lot, or two SKUs share the location | P16 one SKU per location, scan on receipt | D10 scan at lineside. After this, R5 is the same bolt in the operator's hand | 9 |
| R17 | 02 | No plan for every part, or a stale plan | Order, dispatch, and lineside follow memory. Pack, supplier, warehouse bin, or lineside address is whatever was used last time | P17 the order, the dispatch, and the lineside location read `PlanForEveryPart` | D8, D9, and D10 compare the event to the plan | 9 |

That is **17** PFMEA rows for one bolt. Twelve are the station. Five are the path that puts the bolt there, including a missing plan.

Prevention controls in those rows: **P1** datum pins, **P2** seat interlock, **P3** single-SKU presentation, **P4** face condition from upstream, **P5** chamfer and align-complete, **P6** counted pick, **P7** torque and angle windows, **P8** engagement and thread mask, **P9** release interlock, **P10** rehit rule, **P11** program locked to the serial, **P12** calibration due blocks enable, **P13** the order cites the released specification and an approved supplier, **P14** the lot stays on hold until identity and certs match, **P15** scan of lot and destination at dispatch, **P16** one SKU per lineside location and a scan on receipt, **P17** the order, the dispatch, and the lineside location read `PlanForEveryPart`. **17** prevention controls. P7 has no numbers yet.

Detection controls that exist: **D1** seat sensor, **D2** part scan, **D3** torque-angle signature (cross-thread, strip, rehit, high and low are signatures of this one control), **D4** batch counter, **D5** hold on a missing OK, **D6** residual torque audit on a sample, **D7** MSA of the transducer, **D8** the order and the receiving check against the specification and the certs, **D9** scan at dispatch, **D10** scan at lineside. **10** detection controls. D6 measures residual torque on a finished joint. It does not measure clamp load. R3 has no detection. Class and coating are visible on the cert and the scans. They are still invisible to the tool at step 30. D8 is gone if receiving is dock-to-stock.

### 9. Error-proofing and release

| | |
|---|---|
| Artifact | `PreventionControl.stopsTheStep`, the release rule on `MES_Hold` |
| Inputs | The PFMEA rows whose detection sits late or is missing. |
| Outputs | A step that withholds the next step, and a fixture that withholds the part, when the check fails. |
| Owner | Manufacturing engineer. Controls engineering implements the interlock. |
| Decision it carries | Warning versus stop. A lamp is a warning. An interlock is a stop. |

For this draft, "zero faults forward" means three gates on J-001:

- The tool stays disabled until the seat check is true (step 10).
- Step 30's program rejects a signature that is not a clean rundown (cross-thread, strip, rehit). That detection is one step later than the start. The model shows that lateness on R4.
- The fixture opens, and the serial leaves, only when the rundown is OK and the batch count is complete. A restart stores another record. It does not delete the NOK.

The frame bolting draft records a station where the operator can restart after NOK, with no lockout. A DC tool and a release interlock are two controls. Having the tool does not create the interlock.

Shingo's three poka-yoke methods show up as: contact (the pins), fixed-value counting (one bolt, batch count 1), and motion-step (align complete before the tool enables).

### 10. Control plan and the measurement system

| | |
|---|---|
| Artifact | `ControlPlan`, `ControlPlanItem`, `MeasurementSystem`, `MSA_Study` |
| Inputs | The CTQs, the PFMEA controls, the strategy windows. |
| Outputs | One control-plan line per characteristic that is checked, with sample, frequency, and reaction. A named measurement system. An MSA scope that says what was studied. |
| Owner | Quality engineer, with manufacturing engineering. |
| Decision it carries | What is checked on every unit, and what is only audited. What the reaction is allowed to be. |

| Line | CTQ | Method | Sample | Reaction in this draft |
|------|-----|--------|--------|------------------------|
| CP1 | C3 seat | Seat sensor | Every cycle | Tool stays disabled |
| CP2 | C3 identity and orientation | Scan and pins | Every cycle | Do not start |
| CP3 | C4 gap | No instrument on this station | — | OPEN. The row exists so the missing check stays visible |
| CP4 | C5 bolt identity | Single-SKU presentation | Every cycle | Wrong stock does not reach the hand. Class and coating are not seen by the tool |
| CP5 | C1 via torque and angle | Strategy windows | Every cycle | NOK, no release. Window numbers OPEN |
| CP6 | C6 one OK | Batch count and release | Every cycle | Hold the serial |

The AIAG control-plan and MSA manuals were not opened. The lifecycle flow names the control plan, MSA, and PPAP as the validation package around this process. The function-measurables note already records that a control plan is built from the FMEA and that special characteristics have to appear in both.

`MeasurementSystem` for the tool measures torque and angle. An MSA on that transducer answers whether the torque reading is repeatable. It does not answer whether the torque reading is the clamp load. The study that connects them is the ISO 16047-style torque-tension test on this bolt, this coating, and this bearing face, stored as `FrictionCase`. Those are two studies.

### 11. Task risk and ergonomics

| | |
|---|---|
| Artifact | `RiskAssessment`, `ErgoAssessment` |
| Inputs | The three steps, the tool's reaction, reach to the fixture, cycles per shift. |
| Outputs | A task-based hazard list for the person, and an ergo score when a sheet is actually filled in. Both scores are OPEN here. |
| Owner | Safety for the task risk. An ergonomist, or safety, for the ergo sheet. These are not the PFMEA owners. PFMEA severity is about the joint. |
| Decision it carries | Whether the person absorbs the tightening moment. That choice is also the capital choice. |

Hazards named for a task assessment of J-001: pinch at the hole and the weld nut while seating, the bolt turning against a finger at start, and the tool's reaction at stall during torque. Noise is not scored.

Ergo methods named, worksheets not filled in:

- RULA (McAtamney and Corlett, Applied Ergonomics, 1993) scores upper-limb posture and load for a posture. It is the right family for the reach at step 10 and the wrist at step 30. The paper was not opened and no score is invented.
- EAWS, the European Assembly Worksheet used on automotive assembly cycles, scores posture, force, and repetition across the cycle. The sheet was not opened and no point total is invented.
- EN 1005-3 is the machinery standard for recommended force limits. The text was not opened, so no newton limit is stated.
- The NIOSH lifting equation scores a two-handed lift. Step 30's load is a reaction moment at the wrist. That equation does not score this task.

Cycles per shift equal paid time minus breaks, divided by takt. Both inputs are OPEN. The assumed 60-second takt is only the balance sketch. Repetition in the ergo score becomes the problem when the bolt count rises and the wrist takes every rundown.

A reaction bar, or a spindle fixed to the fixture, moves the stall moment into the fixture. The person then loads parts. That is option C in the ROI.

### 12. ROI and make versus automate

| | |
|---|---|
| Artifact | `ROI_Case`, `CapitalOption` |
| Inputs | The joint's failure consequence (OPEN). The takt sketch. Access for a spindle. Labor content. The cost of a missed clamp that leaves with no serial attached. |
| Outputs | A comparison of options on risk, feasibility, and cost. A decision, which is OPEN. |
| Owner | Manufacturing engineer, with finance. Safety has a veto once the joint class is known. |
| Decision it carries | Which tool class severity requires, and whether the customer accepts a lower class. Mounting, handheld or fixtured, is a second choice inside the powered class. |

No prices are stated. A payback from invented prices would be a false ROI.

| Class | What the person does | What the joint gets | When it is enough | Cost elements to price later |
|-------|----------------------|---------------------|------------------|------------------------------|
| Hand | Aligns, starts, and may tighten by feel | No stored torque or angle | Severity is low, and the customer has accepted that residual risk | Labor, and warranty with no genealogy |
| Manual tool | Pulls a click wrench | A torque stop, no angle, no stored result, no rehit check | The customer has accepted a manual tool for this severity | Wrench, its calibration, labor |
| Powered tool with process control | Runs a DC tool. The tool may be in the hand, with a reaction bar, or a spindle on the fixture | Windows, a `Produces` act, and a trace record | Severity requires a controlled process, or the customer has not accepted a lower class | Controller, tool, PM, calibration. A spindle adds the fixture and takes the stall moment off the wrist |

The hand and the manual tool can be the feasible choice and still be the wrong class for the severity. `CustomerRiskAcceptance` is the record of that choice. It is OPEN for J-001. VDI/VDE 2862 is the standard that publishes the same split. Its text was not opened.

### 13. Traceability, and where the record goes

| | |
|---|---|
| Artifact | `ProductModel`, `ProductionWorkOrder`, `PartSerial`, `Produces`, `TraceabilityRecord`, `CalibrationRecord`, `PM_WorkOrder`, `MES_Hold`, `UNS_Message` |
| Inputs | The ERP product model, the ERP work order, and the ERP serial. The tool, the step, the strategy, the joint, the control plan, and the detection method that maintains the act. |
| Outputs | One serialized unit. One `Produces` act each time a work-instruction task is run on that unit with a tool. Zero or one trace record from that act, carrying the same serial and the joint. A pass or fail for the act. A hold when the result is NOK. A message other systems can read. A calibration and a PM record that share the tool identity with the act. |
| Owner | The ERP owns the work order number, the product model number, and the serial number. Controls engineering for the record layout. Quality for the hold rules. Maintenance for calibration and PM. |
| Decision it carries | Which fields are mandatory before the fixture opens. Whether a NOK can be overwritten. Which system is allowed to be the only copy. The three ERP identifiers are mandatory on the unit. The station does not assign them. |

The ERP identifies the unit the station is building. Three fields come from the ERP, and the diagram marks each one `from ERP`:

| ERP field | Where it sits | Role |
|-----------|---------------|------|
| Product model number | `ProductModel.productModelNumber`, and as a foreign key on `ProductionWorkOrder`, `PartSerial`, and `ProductDesign` | The model the order builds. A released design is itemized as one product model. A design still in review may have no model number yet. |
| Work order number | `ProductionWorkOrder.workOrderNumber`, and as a foreign key on `PartSerial` | The order. One work order orders one product model and builds many units. |
| Serial number | `PartSerial.serialNumber`, and as a foreign key on `Produces` and `TraceabilityRecord` | The serialized unit, the assembly instance. This is the primary key of `PartSerial`. |

`ProductionWorkOrder` orders `ProductModel`. `ProductionWorkOrder` builds `PartSerial`. `ProductModel` is serialized as `PartSerial`. The product model on the unit is the product model on its work order. `ProductDesign` is itemized as `ProductModel` when the ERP has assigned the model number. `partNumber` on `PartSerial` stays the engineering part. It is not the product model number. This example sets neither value.

The unit is what the joint, the torque record, and the pass or fail are about. `Produces` is run on `PartSerial`, so the act carries `serialNumber`. `PassFailResult` judges that act, one result per act, so the result is the result for that serial. `TraceabilityRecord` stores the same serial and the joint (`jointId`). A hand can run the act and write no torque record. The serial is still on the act, and the pass or fail is still on the act. A powered tool copies the serial into the torque record.

`PM_WorkOrder` is the maintenance order on the tool. It is not the ERP work order. The two do not share a number.

This example does not fill in a work order number, a product model number, or a serial. Those values belong to a real ERP order.

Open Protocol is the public tightening-controller interface led by Atlas Copco and implemented across brands. This draft did not open that specification. An implementer's simulator (Jarrekstar/open-protocol-device-simulator) lists 23 fields for the last-tightening result, MID 0061. That list is an implementer's reading, and pages in that repository disagree about which revisions they cover. The fields used here, from the longer list, are: cell, channel, controller name, VIN or serial (the ERP `serialNumber` on `PartSerial`), job, parameter set, batch size, batch counter (it increments on OK), tightening status, torque status, angle status, torque and angle with their limits, timestamp, and tightening id.

Those fields fill `TraceabilityRecord`. The VIN or serial in that list is the ERP serial, not a number the station makes up. The record hangs off `Produces`, and `Produces` hangs off `Tool` and off `PartSerial`. A hand can perform `Produces` and write no record. A powered tool with process control writes one record per act. The control plan maintains `Produces`, and so does the detection method (`DetectionControl`). The fields do not include the transducer serial or the calibration certificate. `CalibrationRecord` and `PM_WorkOrder` hang off `Tool`. A complete tightening message can still be silent on whether the transducer was in calibration at that timestamp. The join is tool identity plus time.

`MES_Hold` is the genealogy and the release. The serial stays held until the OK exists and a person has dispositioned any NOK. The Unified Namespace value brief describes a namespace other systems subscribe to, instead of a private link from the controller to each consumer. That brief is not in this public copy. `UNS_Message` is that publication. The topic path belongs to the Unified Namespace idea. It is not designed in this file.

### 14. What the execution system monitors

| | |
|---|---|
| Artifact | `ExecutionSystem`, `PassFailResult`, `OccurrenceRate` |
| Inputs | Each `Produces` act. The work-instruction task that fed it. The failure modes already named on the PFMEA. |
| Outputs | One pass or fail for every act. A fail classified to a failure mode. An occurrence rate on that PFMEA row, counted from those fails. |
| Owner | The execution system records the pass or fail. Quality classifies a fail to a failure mode. The PFMEA owner accepts the updated occurrence rate. |
| Decision it carries | Whether every act is judged, including a hand task that writes no torque record. Who is allowed to classify the fail. How many results are enough to replace an empty occurrence rate. |

`Produces` is what was run, on the serialized unit. `PassFailResult` is the judgment of that act: pass or fail. The execution system monitors those results. A hand can fail a task and still write no `TraceabilityRecord`. The pass or fail is still monitored, and it is still the result for that ERP serial. The trace record, when the tool writes one, is the payload behind that judgment.

A pass has no failure mode. A fail is an occurrence of one `FailureMode`. Those occurrences update `OccurrenceRate` on the PFMEA row for that mode. The rate is the occurrence the next PFMEA review uses. It is a count of fails over the acts that were judged, not a number chosen in the room before any unit ran.

This execution system is the monitor of the task that was produced. It is not a plant-execution design that looks up a model number and sends complexity codes. That design is not in this public copy. `ProductModel` in this file is the ERP model number on the unit. It is not that lookup.

### 15. Who operates the tool

| | |
|---|---|
| Artifact | `Resource`, `ToolRelease` |
| Inputs | The execution system. The tool. The work instruction, when the resource is an operator. The bolt the system names, when the resource is automation. |
| Outputs | A resource of type operator or automation, assigned to the tool. For automation, a ready report that lets the execution system start the tool. |
| Owner | Manufacturing engineering chooses operator or automation. The execution system directs the resource. Production supervises an operator. Controls engineering owns the ready report. |
| Decision it carries | Operator or automation for this tool. The work instruction feeds an operator. An automation is told which bolt to fasten, reports ready, and only then does the execution system start the tool. |

`Resource.resourceType` is `operator` or `automation`. The execution system directs the resource. The resource operates one tool.

An operator is fed by the work instructions (`feedsManual`). The sheet is what the person is told to do.

Automation is not fed by the sheet. The execution system assigns the bolt on `ToolRelease`. The automation reports ready on that same release. The release is what starts `Produces`. A manual act can run without a ready report. An automated act does not start until the report is back.

## Final entity-relationship diagram

Snapshot 12. Sixty-four entities, one hundred fourteen relationships, no pair used twice. Rendered with `@mermaid-js/mermaid-cli`. `ProductModel`, `ProductionWorkOrder`, and `PartSerial` carry the ERP product model number, work order number, and serial number. Each of those fields is marked `from ERP` on the diagram.

```mermaid
---
title: System model for the three-step joint
---
erDiagram
    ProductDesign ||--|{ Part : includes
    ProductDesign ||--|{ Joint : defines
    ProductDesign ||--o| ProcessFlow : releasedAs
    ProductDesign |o--o| ProductModel : itemizedAs
    ProductionWorkOrder }o--|| ProductModel : orders
    ProductionWorkOrder ||--o{ PartSerial : builds
    ProductModel ||--o{ PartSerial : serializedAs
    Joint ||--|{ JointMember : clamps
    JointMember }o--|| Part : uses
    Joint ||--|{ Fastener : tightenedBy
    Fastener }o--|| ThreadSpec : hasThread
    Fastener }o--o| Coating : carries
    Fastener ||--o{ FrictionCase : testedAs
    Fastener ||--|{ BoltSpecification : releasedAs
    Specification }o--o{ BoltSpecification : citedBy
    CTQ ||--o{ BoltSpecification : buysTo
    Supplier }o--o{ BoltSpecification : approvedFor
    BoltSpecification ||--o| PlanForEveryPart : plannedBy
    PlanForEveryPart }o--o| Supplier : namesSupplier
    PlanForEveryPart ||--o{ ProcurementOrder : governsBuy
    PlanForEveryPart ||--o{ WarehouseDispatch : governsIssue
    PlanForEveryPart ||--o| PartPresentation : designates
    BoltSpecification ||--o{ ProcurementOrder : orderedOn
    Supplier ||--o{ ProcurementOrder : fulfills
    ProcurementOrder ||--o{ Receipt : receivedAgainst
    Receipt ||--|{ MaterialLot : creates
    MaterialLot ||--o{ WarehouseDispatch : drawnBy
    WarehouseDispatch ||--o| LinesideReceipt : deliveredTo
    PartPresentation ||--o{ LinesideReceipt : filledBy
    MaterialLot ||--o{ LinesideReceipt : confirmedOn
    MaterialLot |o--o{ Produces : consumedOn
    Joint ||--|| ClampLoadTarget : requires
    ClampLoadTarget ||--o| FasteningStrategy : selects
    Joint ||--o| StiffnessModel : describedBy
    Joint ||--|{ AlignmentFeature : locatedBy
    AlignmentFeature }o--|| Part : machinedOn
    AlignmentFeature ||--|{ GDTCallout : tolerancedBy
    AlignmentFeature ||--o{ Locator : embodiedBy
    Joint ||--|{ CTQ : characterizedBy
    CTQ }o--o{ Specification : limitedBy
    Specification }o--o{ Fastener : governs
    DFMRule }o--o{ Joint : constrains
    DFMRule }o--o{ CTQ : shapes
    ProcessFlow ||--|{ ProcessStep : sequences
    Joint ||--|{ ProcessStep : realizedBy
    ProcessStep ||--|| ProcessSheet : documentedBy
    ProcessSheet ||--|{ WorkInstruction : expandsTo
    WorkInstruction }o--o{ CTQ : states
    WorkInstruction ||--o{ Produces : feeds
    WorkInstruction }o--o{ Resource : feedsManual
    ExecutionSystem ||--o{ Produces : runs
    Produces ||--|| PassFailResult : judged
    ExecutionSystem ||--o{ PassFailResult : monitors
    ExecutionSystem ||--o{ Resource : directs
    Tool ||--o| Resource : operatedBy
    ExecutionSystem ||--o{ ToolRelease : assignsBolt
    Resource ||--o{ ToolRelease : reportsReady
    ToolRelease |o--o| Produces : starts
    ToolRelease }o--o| Fastener : namesBolt
    PassFailResult }o--o| FailureMode : occurrenceOf
    FailureMode ||--o| OccurrenceRate : updates
    OccurrenceRate }o--|| PFMEA_Item : revisesO
    ProcessStep }o--|| Station : runsAt
    Station ||--o{ Fixture : mounts
    Fixture ||--|{ Locator : locatesWith
    Station ||--o{ Tool : uses
    ProcessStep ||--o| FasteningStrategy : applies
    Tool ||--o{ FasteningStrategy : runs
    FasteningStrategy ||--|{ MonitoringWindow : boundedBy
    ProcessStep ||--o| PartPresentation : fedBy
    PartPresentation }o--o{ Part : presents


    ProcessFlow ||--|| PFMEA : analyzedBy
    PFMEA ||--|{ ProcessStep : analyzes
    ProcessStep ||--|{ PFMEA_Item : analyzedIn
    PFMEA ||--|{ PFMEA_Item : contains
    PFMEA_Item ||--|{ FailureMode : names
    FailureMode ||--|{ FailureEffect : leadsTo
    FailureMode ||--|{ Cause : arisesFrom
    FailureMode ||--o| CustomerRiskAcceptance : judgedBy
    FailureMode }o--o| Tool : severityRequires
    CustomerRiskAcceptance }o--o| Tool : selectsClass
    Cause }o--o{ PreventionControl : reducedBy
    FailureMode }o--o{ DetectionControl : foundBy
    FailureEffect }o--|| CTQ : violates
    ProcessStep }o--o{ PreventionControl : preventedAt
    ProcessStep }o--o{ DetectionControl : detectedAt
    ProcessFlow ||--|| ControlPlan : controlledBy
    ControlPlan ||--|{ ControlPlanItem : lists
    CTQ ||--|{ ControlPlanItem : controlledOn
    PreventionControl |o--o{ ControlPlanItem : deployedAsPrevention
    DetectionControl |o--o{ ControlPlanItem : deployedAsDetection
    MeasurementSystem |o--o{ ControlPlanItem : measures
    DetectionControl }o--o| MeasurementSystem : uses
    MeasurementSystem ||--o{ MSA_Study : studiedBy
    MonitoringWindow |o--o| DetectionControl : implements


    ProcessStep ||--o| ErgoAssessment : loadedBy
    ProcessStep ||--o| RiskAssessment : hazardRatedBy
    Station ||--o{ ROI_Case : justifiedBy
    ROI_Case ||--|{ CapitalOption : compares
    CapitalOption }o--o| Tool : selects
    Tool ||--o{ Produces : performs
    ProcessStep ||--o{ Produces : executedAs
    FasteningStrategy |o--o{ Produces : governs
    ControlPlan ||--o{ Produces : maintains
    DetectionControl ||--o{ Produces : maintains
    Produces ||--o| TraceabilityRecord : writes
    Joint ||--o{ TraceabilityRecord : loggedFor
    PartSerial ||--o{ TraceabilityRecord : records
    PartSerial ||--o{ Produces : runOn
    Part ||--o{ PartSerial : identifiedAs
    Tool ||--o{ CalibrationRecord : calibratedBy
    Tool ||--o{ PM_WorkOrder : maintainedBy
    TraceabilityRecord ||--o| MES_Hold : gates
    TraceabilityRecord ||--o| UNS_Message : publishedAs

    ProductDesign {
        string designId PK
        string productModelNumber FK "from ERP"
        string revision
        string releaseState
        string ownerRole
    }
    ProductModel {
        string productModelNumber PK "from ERP"
    }
    ProductionWorkOrder {
        string workOrderNumber PK "from ERP"
        string productModelNumber FK "from ERP"
    }
    Part {
        string partNumber PK
        string revision
        string material
        string threadFormed
    }
    Joint {
        string jointId PK
        string serviceRole
        int memberCount
        string failureConsequence
    }
    JointMember {
        string memberId PK
        string jointId FK
        string partNumber FK
        string role
        string holeType
    }
    Fastener {
        string fastenerId PK
        string propertyClass
        string headStyle
        string lengthNote
    }
    BoltSpecification {
        string boltSpecId PK
        string fastenerId FK
        string revision
        string partNumber
        string lengthNote
        string coatingNote
        string frictionRequirement
    }
    PlanForEveryPart {
        string pfepId PK
        string boltSpecId FK
        string orderMethod
        string packQuantity
        string deliveryFrequency
        string warehouseLocation
        string linesideLocation
    }
    Supplier {
        string supplierId PK
        string name
        string approvalStatus
    }
    ProcurementOrder {
        string orderId PK
        string boltSpecId FK
        string supplierId FK
        string quantity
        string dueDate
    }
    Receipt {
        string receiptId PK
        string orderId FK
        string receivedAt
        string disposition
    }
    MaterialLot {
        string lotId PK
        string receiptId FK
        string lotCode
        string certStatus
    }
    WarehouseDispatch {
        string dispatchId PK
        string lotId FK
        string destination
        string quantity
    }
    LinesideReceipt {
        string linesideId PK
        string dispatchId FK
        string lotId FK
        string presentationId FK
        string confirmedAt
        string skuCheck
    }
    ThreadSpec {
        string threadId PK
        string designation
        string pitchMm
        string stressAreaNote
    }
    Coating {
        string coatingId PK
        string standard
        string system
    }
    FrictionCase {
        string caseId PK
        string fastenerId FK
        string testMethod
        string kMin
        string kMax
    }
    ClampLoadTarget {
        string targetId PK
        string jointId FK
        string fMinNote
        string fMaxNote
        string basis
    }
    StiffnessModel {
        string modelId PK
        string jointId FK
        string loadFactorNote
        string embeddingNote
    }
    AlignmentFeature {
        string featureId PK
        string featureType
        string datum
    }
    GDTCallout {
        string calloutId PK
        string featureId FK
        string characteristic
        string tolerance
        string modifier
    }
    CTQ {
        string ctqId PK
        string name
        string specialChar
        string target
        string tolerance
    }
    DFMRule {
        string ruleId PK
        string statement
        string appliesWhen
    }
    Specification {
        string specId PK
        string body
        string document
        string edition
    }
    ProcessFlow {
        string flowId PK
        string designId FK
        string revision
    }
    ProcessStep {
        string stepId PK
        int sequence
        string verbNoun
        string measurable
    }
    ProcessSheet {
        string sheetId PK
        string stepId FK
        string revision
    }
    WorkInstruction {
        string wiId PK
        string sheetId FK
        string revision
        string measurableStated
    }
    Station {
        string stationId PK
        string name
    }
    Fixture {
        string fixtureId PK
        string stationId FK
        string datumScheme
    }
    Locator {
        string locatorId PK
        string fixtureId FK
        string featureId FK
        string locatorType
    }
    Tool {
        string toolId PK
        string stationId FK
        string toolClass
        string controller
    }
    Produces {
        string producesId PK
        string wiId FK
        string toolId FK
        string stepId FK
        string planId FK
        string detectionId FK
        string strategyId FK
        string serialNumber FK "from ERP"
    }
    ExecutionSystem {
        string systemId PK
        string name
    }
    Resource {
        string resourceId PK
        string systemId FK
        string toolId FK
        string resourceType
    }
    ToolRelease {
        string releaseId PK
        string systemId FK
        string resourceId FK
        string fastenerId FK
        string ready
    }
    PassFailResult {
        string resultId PK
        string producesId FK
        string systemId FK
        string outcome
        string modeId FK
    }
    OccurrenceRate {
        string rateId PK
        string modeId FK
        string pfmeaItemId FK
        string failCount
        string opportunityCount
        string rating
    }
    CustomerRiskAcceptance {
        string acceptanceId PK
        string modeId FK
        string severityConsidered
        string acceptedRisk
        string toolClassChosen
    }
    FasteningStrategy {
        string strategyId PK
        string stepId FK
        string toolId FK
        string method
        int stages
    }
    MonitoringWindow {
        string windowId PK
        string strategyId FK
        string variable
        string minLimit
        string maxLimit
    }
    PartPresentation {
        string presentationId PK
        string stepId FK
        string method
        string mixRisk
    }

    PFMEA {
        string pfmeaId PK
        string flowId FK
        string revision
        string method
    }
    PFMEA_Item {
        string pfmeaItemId PK
        string pfmeaId FK
        string stepId FK
        string severityProposed
    }
    FailureMode {
        string modeId PK
        string pfmeaItemId FK
        string name
    }
    FailureEffect {
        string effectId PK
        string modeId FK
        string ctqId FK
        string description
    }
    Cause {
        string causeId PK
        string modeId FK
        string mechanism
    }
    PreventionControl {
        string preventionId PK
        string name
        string controlClass
        string stopsTheStep
    }
    DetectionControl {
        string detectionId PK
        string name
        string detectsClampLoad
    }
    ControlPlan {
        string planId PK
        string flowId FK
        string phase
        string revision
    }
    ControlPlanItem {
        string cpItemId PK
        string planId FK
        string ctqId FK
        string sampleSize
        string frequency
        string reaction
    }
    MeasurementSystem {
        string msId PK
        string measurand
        string instrument
    }
    MSA_Study {
        string studyId PK
        string msId FK
        string method
        string result
    }

    ErgoAssessment {
        string ergoId PK
        string stepId FK
        string method
        string cyclesPerShift
        string postureNote
    }
    RiskAssessment {
        string riskId PK
        string stepId FK
        string method
        string hazard
    }
    ROI_Case {
        string caseId PK
        string stationId FK
        string horizon
        string decision
    }
    CapitalOption {
        string optionId PK
        string caseId FK
        string name
        string laborMode
    }
    TraceabilityRecord {
        string recordId PK
        string producesId FK
        string jointId FK
        string serialNumber FK "from ERP"
        string torque
        string angle
        string result
        string timestamp
    }
    PartSerial {
        string serialNumber PK "from ERP"
        string partNumber FK
        string workOrderNumber FK "from ERP"
        string productModelNumber FK "from ERP"
    }
    CalibrationRecord {
        string calId PK
        string toolId FK
        string dueDate
        string certificate
    }
    PM_WorkOrder {
        string woId PK
        string toolId FK
        string workType
        string dueCycles
    }
    MES_Hold {
        string holdId PK
        string recordId FK
        string disposition
    }
    UNS_Message {
        string messageId PK
        string recordId FK
        string topic
    }
```


## Design flow

The same dependencies as a sequence. The PFMEA sends changes back to the fixture and the strategy. The torque number waits on the friction test, which is upstream of the strategy even though the test is often run late. The ERP product model, the work order, and the serialized unit identify which assembly the act and the trace record belong to.

```mermaid
flowchart TD
    pd[Product design: joint, fastener, datums, CTQs]
    pmod[Product model from ERP]
    pwo[Work order from ERP]
    unit[Serialized unit]
    spec[Bolt specification]
    pfep[Plan for every part]
    buy[Procurement]
    recv[Receiving]
    wh[Warehouse dispatch]
    line[Lineside receipt]
    dfm[DFM rule check]
    pfd[Process flow: align, start, torque]
    wi[Process sheet and work instruction]
    bal[Cycle time and line balance]
    fix[Fixture and locators]
    clamp[Clamp load window]
    strat[Fastening program]
    res[Operator or automation]
    pres[Part presentation]
    fmea[PFMEA of every step]
    ep[Release interlock]
    cp[Control plan]
    det[Detection method]
    msa[MSA and torque-tension study]
    ergo[Task risk and ergonomics]
    roi[Customer risk acceptance]
    act[Produces]
    pfres[Pass or fail]
    exec[Execution system monitors]
    occ[PFMEA occurrence rate]
    rec[Trace record]
    mes[MES hold]
    uns[UNS message]
    cmms[CMMS calibration and PM]
    pd --> pmod --> pwo --> unit --> act
    pd --> spec --> pfep --> buy --> recv --> wh --> line --> pres
    pfep -.-> wh
    pfep -.-> line
    pd --> dfm --> pfd --> wi --> bal --> fix --> strat --> pres --> fmea --> ep --> cp --> msa
    wi --> ergo
    clamp --> strat
    wi --> res
    exec --> res
    res -.-> exec
    wi --> act
    act --> pfres
    exec --> pfres
    pfres -.-> occ
    occ -.-> fmea
    fmea --> roi
    roi --> strat
    strat --> act
    cp --> act
    det --> act
    act --> rec
    rec --> mes
    rec --> uns
    strat --> cmms
    fmea -.-> fix
    fmea -.-> strat
```


## What the three steps cost in complexity

Schema (the diagram):

| | Count |
|--|------:|
| Entities | 64 |
| Relationships | 114 |
| Snapshots to get there | 12 |

Instance, for this one bolt and these three steps:

| | Count |
|--|------:|
| Process steps | 8 |
| CTQs | 6 |
| PFMEA rows | 17 |
| Prevention controls | 17 |
| Detection controls | 10 |
| PFMEA rows with no detection | 1 (R3, the gap), plus class and coating on R5 |
| Control-plan lines | 6, one of them with no instrument |
| Capital options | 3 |
| Trace records per good unit | 1, plus any NOK retries |
| Numbers still OPEN | Clamp window, K, torque window, engagement length, gap limit, takt inputs, ergo score, joint class, S confirmation, all O and D |
| ERP identifiers on the unit | 3: work order number, product model number, serial number. The schema holds them. This example does not fill in the values |

What that means on a real line:

- The schema is the part that does not shrink when the process is "just three steps," and it does not grow in proportion when the line adds a second joint of the same kind. A second joint reuses `ThreadSpec`, `Specification`, `DFMRule`, and the control pattern. It needs its own clamp target, friction case, datums, and windows.
- The instances grow with the bolts. Eight bolts on this station, at the assumed element times, miss a 60-second takt. Thirty-two bolts, which is the frame bolting station's count, are thirty-two chances to cross-thread and thirty-two records, even if the PFMEA keeps one row per failure mode and puts the count in the batch size.
- The knowledge that does not copy forward is the knowledge the three verbs hide: the clamp target, the friction test, the datum identity between drawing and fixture, the joint class that chooses the tool, and the release rule that stops a NOK from leaving. Those five are still OPEN on J-001.

## Sources

In this public copy:

| Document | Use |
|----------|-----|
| [`Product_Design_Lifecycle_Flow.md`](Product_Design_Lifecycle_Flow.md) | The gate model. This file unpacks stage 9 for one joint. `status: Active`. `agent_grounding: true`. |

Named, and not in this public copy:

| Document | Use |
|----------|-----|
| PFMEA function measurables note, 2026-11-01 | Write the measurable on the process function. Records the AIAG & VDA step-3 expectation and the IATF link from special characteristics to the FMEA and the control plan. Its own recommendation stays a proposal until a decision adopts it. |
| DFM rule for captured nuts on structural members | Weld nut on a structural member with no formed thread. Missing-nut detection by torque and angle, or by audit. |
| Frame bolting station PFMEA | Draft of a different station. Used only as that draft's recorded strategy and its recorded restart-after-NOK behavior. |
| Unified Namespace value brief | What a unified namespace is for: one namespace other systems subscribe to. Topic design stays with that idea. |

Public pages opened:

| Source | Use |
|--------|-----|
| [kotaooka/torque-calc](https://github.com/kotaooka/torque-calc) README | A calculator that states it follows VDI 2230 Blatt 1:2015. Tightening factor as max preload over min preload. Recommended torque taken at the minimum friction so the bolt does not yield. Stress areas checked by that project against ISO 898-1 tables. The formula in that README is not copied here. |
| [rohanbaba/torque-studio](https://github.com/rohanbaba/torque-studio) README | Restates T = K · D · P from NASA GSFC 540-PG-8072.1.2B. States that nut factor can vary by a factor of three, dry versus lubricated, and which side of that range overloads or slips. Cites Junker, SAE 690055, for transverse slip. |
| [Jarrekstar/open-protocol-device-simulator](https://github.com/Jarrekstar/open-protocol-device-simulator) | Implementer's list of MID 0061 tightening-result fields. Not the Open Protocol specification. Revision coverage in that repository is inconsistent across its own pages. |

Named, and not opened. `www.iso.org`, `www.aiag.org`, `en.wikipedia.org`, and `standards.nasa.gov` were blocked, so catalog pages and the NASA procedure were not fetched. No clause text is quoted from these.

| Document | Why it is in the model |
|----------|------------------------|
| ISO 898-1 | Property class 8.8, proof load, tensile load, stress area. Tables not read. |
| ISO 16047 | Torque/clamp-force test that fills `FrictionCase`. |
| ISO 10683 | Usual specification for a zinc-flake coating. Friction is a separate agreement. |
| VDI 2230 Blatt 1 | Calculation of a highly stressed bolted joint, including the tightening factor. |
| VDI/VDE 2862 Blatt 1 | Minimum requirements on the tightening system from the consequence of failure. The category of J-001 is OPEN. |
| ASME Y14.5 | Datum reference frame and position tolerances on the alignment features. |
| AIAG & VDA FMEA Handbook (2019) | Seven-step PFMEA and action priority. Tables not used. |
| AIAG APQP, Control Plan, PPAP, MSA | The package the lifecycle flow wraps around process design and validation. |
| ISO 5393 | Performance test for rotary tools. Related to the tool MSA. Not used for a number. |
| McAtamney and Corlett, Applied Ergonomics 24(2), 1993, 91–99 | RULA. |
| EAWS (European Assembly Worksheet) | Cycle-level assembly screening of posture, force, and repetition. |
| EN 1005-3 | Recommended force limits for machinery. No limit copied. |
| NIOSH revised lifting equation (Waters, Putz-Anderson, Garg, and Fine) | Scores a two-handed lift. It does not score reaction torque. |
| Shigeo Shingo, *Zero Quality Control: Source Inspection and the Poka-yoke System*, Productivity Press, 1986 | Contact, counting, and motion-step methods. Stop versus warning. |
| Junker, SAE paper 690055 (1969) | Transverse vibration and self-loosening. Cited through the torque-studio notes. The paper was not opened. |
| NASA GSFC 540-PG-8072.1.2 | Nut-factor form of torque and preload. Cited through the torque-studio notes. `standards.nasa.gov` was blocked. |

## Open questions

These are not decision rows. They are the inputs this model refuses to invent.

1. What clamp-load window does a real design require for J-001, and what tightening factor follows from the real friction scatter and the real tool? The relationship is drawn: `ClampLoadTarget` selects `FasteningStrategy`. The numbers are not in this file.
2. What K range does an ISO 16047 test give for this bolt, this coating, and this bearing face?
3. What engagement length does the weld nut provide with the chosen bolt length?
4. For each failure mode, what severity stands, and what residual risk will the customer accept? Those two choose the tool class: hand, manual tool, or powered tool with process control. VDI/VDE 2862 is the published form of that choice. Its text was not opened.
5. Who confirms severity, occurrence, and detection, and on what history?
6. What are the real takt, the shift pattern, and the ergo score once a sheet is filled in?
7. Which capital option is funded once questions 1, 2, and 4 have answers?
8. What topic path should `UNS_Message` use? That question belongs to the Unified Namespace idea, which is not in this public copy.
9. Which supplier is approved for this bolt specification, and does receiving inspect the lot or put it away on the paperwork?
10. Does `Produces` record the `MaterialLot` it consumed? If it does not, a bad lot cannot be joined to the serial that was fastened.
11. Who classifies a fail to a failure mode, and how many judged acts are enough before `OccurrenceRate` replaces an empty occurrence on the PFMEA row?

## Revision log

Append a row. Do not edit a prior row. The log was opened at publication. The earlier rows are the file history up to that point.

| When | Revision |
|------|----------|
| 2026-12-06 5:01 PM ET | Draft filed. Three assembly steps and the entity-relationship diagram. |
| 2026-12-06 5:10 PM ET | Every process step enters the PFMEA. Tool class is hand, manual tool, or powered tool with process control. `Produces` sits between the tool and the trace record. |
| 2026-12-06 5:21 PM ET | Bolt path added: design specification, procurement, receiving, warehouse dispatch, lineside receipt, and the lot. |
| 2026-12-06 6:06 PM ET | `PlanForEveryPart` added on the bolt specification. |
| 2026-12-06 7:23 PM ET | `WorkInstruction` feeds `Produces`. |
| 2026-12-06 7:30 PM ET | Execution system monitors pass or fail. A classified fail updates the PFMEA occurrence rate. |
| 2026-12-06 8:34 PM ET | Published. Marc Dugas set `Status: Active` and `agent_grounding: true`. Revision log added. |
| 2026-12-06 8:47 PM ET | Clamp-load window selects the fastening program. Numbers stay empty until a real design. `Resource` added: operator, fed by the work instruction, or automation, which reports ready before the execution system starts the tool. |
| 2026-12-07 | Public copy. Links to documents that are not in this repository were removed. |
| 2026-12-15 5:20 PM ET | ERP identifiers added. `ProductModel` and `ProductionWorkOrder` are the ERP model and the ERP work order. `PartSerial` is the serialized unit: `serialNumber` is the key, with the work order and the product model. The act and the torque record carry that serial. Fields that come from the ERP are marked `from ERP`. `PM_WorkOrder` stays the maintenance order on the tool. |
| 2026-12-15 | Public copy brought current. Links to documents that are not in this repository stay removed. |
