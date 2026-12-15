---
title: Product Design Lifecycle Flow — Product design lifecycle — functional requirements to end of life (Process Flow)
doc_type: procedure
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-07
agent_grounding: true
agent_maintenance: true
authority_rank: 1
source: Authored by Claude in chat on 2026-11-14 from Marc's request ("functional requirements → design → iterative development with cross-functional teams → release to manufacturing → end of life"). Companion to the Claude Whiteboard "Product Design Lifecycle Flow" (https://claude.ai/artifact/Pncts3LkMr7oCmVwsmkKsS, private until shared). Generic industry practice (APQP-style gates, AIAG-VDA FMEA, IATF 16949 control-plan linkage); not a Sisyphus Mfg procedure yet.
persona: Marc Dugas
Context Folder: Workstreams/Product_Lifecycle/
---

# Product Design Lifecycle Flow

> **Published.** Marc Dugas, 2026-12-06, 8:34 PM America/New_York: make the Product Lifecycle files published and agent grounding. This file is that reference model, from functional requirements to end of life. `Status: Active`. `agent_grounding: true`. Gate names in the body stay generic until a Sisyphus gate model replaces them. The Whiteboard named in `Source:` is the picture. This file is the text and the source of record.

**One line:** requirements to retirement, with a loop back at every gate.

## Flow

```mermaid
flowchart LR
    subgraph S1["1 · Define & design"]
        A1["Functional requirements<br/>VOC, regulations, use cases"] --> A2["Measurable spec<br/>targets, tolerances, CTQs"]
        A2 --> A3["Concept design<br/>alternatives, trade studies"]
        A3 --> G1{"Concept gate?"}
        G1 -- rework --> A3
        G1 -- pass --> A4["Detailed design<br/>CAD, drawings, eBOM"]
        A4 --> A5["Cross-functional review<br/>DFMEA, DFM/DFA, suppliers"]
        A5 -- iterate --> A4
    end
    subgraph S2["2 · Validate & release"]
        B1["Prototype build"] --> B2["Design validation<br/>DVP&R testing"]
        B2 --> G2{"Meets reqs?"}
        G2 -- "fail: change design" --> B1
        G2 -- pass --> B3["Design freeze<br/>ECN, released BOM"]
        B3 --> B4["Release to manufacturing<br/>mBOM, process sheets, PFMEA, Control Plan"]
        B4 --> B5["PV build & PPAP"]
    end
    subgraph S3["3 · Produce & retire"]
        C1["Production launch (SOP)"] --> C2["Sustaining engineering<br/>ECR/ECN, field data"]
        C2 --> C3["Service & spares"]
        C3 --> G3{"End of life?"}
        G3 -- "not yet" --> C2
        G3 -- yes --> C4["Last-time buy<br/>obsolescence notice"]
        C4 --> C5["Retire & archive<br/>lessons learned"]
    end
    A5 --> B1
    B5 --> C1
    C5 -. "lessons learned" .-> A1
```

## Stages

| # | Stage | Input | Output (measurable where possible) | Cross-functional roles |
|---|-------|-------|-------------------------------------|------------------------|
| 1 | Functional requirements | Voice of customer, regulations, use cases, prior lessons learned | Requirement list, each traceable to a source | Product management, design, quality |
| 2 | Measurable spec | Requirement list | Every requirement stated with a target and tolerance; CTQs and special characteristics flagged | Design, quality |
| 3 | Concept design | Measurable spec | Two or more alternatives with trade-study scores | Design, manufacturing engineering, cost |
| G1 | Concept gate | Trade study | Pass, or rework with reasons recorded | Program leadership |
| 4 | Detailed design | Selected concept | CAD, drawings with GD&T, eBOM | Design |
| 5 | Cross-functional review (iterative) | Detailed design | DFMEA; DFM/DFA findings closed or accepted; supplier feasibility; serviceability input; early PFD and PFMEA draft | Design, manufacturing, quality, purchasing/suppliers, service |
| 6 | Prototype build | Review-cleared design | Design-intent parts and build issues log | Prototype shop, manufacturing |
| 7 | Design validation | Prototypes, DVP&R | Test results against each requirement | Test/validation, design |
| G2 | Meets requirements? | DV results | Pass, or design change and rebuild | Design, quality |
| 8 | Design freeze | Validated design | Released drawings and BOM under ECN control | Design, configuration management |
| 9 | Release to manufacturing | Released design | mBOM, process flow, process sheets, PFMEA, Control Plan, tooling and gauges | Manufacturing engineering, quality |
| 10 | PV build & PPAP | Production process | Run-at-rate, capability (Cpk) on special characteristics, MSA, PPAP approval | Manufacturing, quality, customer |
| 11 | Production launch | PPAP approval | Start of production | Operations |
| 12 | Sustaining engineering | Field and plant data | ECR/ECN changes; DFMEA and PFMEA updated with what was learned | Sustaining engineering, quality |
| 13 | Service & spares | Production design | Service parts, service documentation | Service, aftermarket |
| G3 | End of life? | Demand, cost, supply, regulation | Continue sustaining, or start end of life | Program leadership |
| 14 | Last-time buy & obsolescence | EOL decision | Customer and supplier notices; last-time-buy quantities; service-part plan | Purchasing, service, sales |
| 15 | Retire & archive | Last builds complete | Records archived per retention rules; tooling dispositioned; lessons learned fed to the next program's step 1 | Program, quality, records |

## Related documents

- **Step 2 is where Method A starts.** A measurable spec here is what lets each PFMEA process function in step 9 state its requirement instead of implying it. The note on PFMEA function measurables (2026-11-01) is not in this public copy.
- **Step 9 outputs** are checked with a PFMEA quality checklist and built per the standard process for creating a manufacturing BOM. Those documents are not in this public copy.
- **Step 9 for one fastened joint** is unpacked in [`Manufacturing_System_Design_Three_Step_Joint.md`](Manufacturing_System_Design_Three_Step_Joint.md): align, start, and torque, with the entity model of the system around those three steps.
- **Step 3 and step 5** use the Atomic Rule Format for DFM rules. The atomic-format checklist is not in this public copy.
- **Schedule risk across steps 4–10** is covered by a launch-scheduling note on man-months. That document is not in this public copy.

## Measures (proposed)

Baselines are unknown until a recent program is reviewed against this flow.

| Measure | Baseline | Current | Target | How to check |
|---------|----------|---------|--------|--------------|
| Requirements with a stated target and tolerance at concept gate | TBD | TBD | 100% of CTQs / special characteristics | Count in the measurable spec at G1 |
| Design changes after design freeze (ECNs in the first 6 months of production) | TBD | TBD | Trending down program to program | ECN log by release date |
| PFMEA step rows with a named measurable characteristic at release to manufacturing | TBD | TBD | ≥95%; 100% for special characteristics | PFMEA Quality Checklist rows 7–9 |
| Lessons-learned items reviewed at the next program's step 1 | TBD | TBD | 100% | Requirements review record |

## Open points

- Gate names, owners and criteria above are generic. Replace them with Sisyphus Mfg's own gate model if one exists.
- The Whiteboard and this file must be kept in step by hand; this file wins if they differ.

## Revision log

Append a row. Do not edit a prior row. The log was opened at publication. The earlier rows are the file history up to that point.

| When | Revision |
|------|----------|
| 2026-11-14 | Authored as a draft reference model. Companion text for the Claude Whiteboard of the same name. |
| 2026-12-06 | Step 9 points at the three-step joint model in this folder. |
| 2026-12-06 8:34 PM ET | Published. Marc Dugas set `Status: Active` and `agent_grounding: true`. Revision log added. |
| 2026-12-07 | public copy on 2026-12-07; links to documents that are not in this repository were removed. |
