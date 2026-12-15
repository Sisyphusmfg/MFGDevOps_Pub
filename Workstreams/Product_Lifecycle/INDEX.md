---
title: Product Lifecycle — Domain Index
doc_type: readme-index
domain: product-lifecycle
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: true
agent_maintenance: true
authority_rank: 1
---

# Product Lifecycle — Domain Index

Public copy of the product design lifecycle, and of the manufacturing-system model for one fastened joint. The joint diagram includes the work order, the product model, and the serial on the unit. Clamp load, friction, and torque numbers stay open. The example does not fill in work-order, model, or serial values.

## Document Control

| Field | Value |
|-------|-------|
| Domain | product-lifecycle |
| Owner | Marc Dugas |
| Last Updated | 2026-12-15 |
| Parent | Root [`README.md`](../../README.md) |

## Question → authoritative document

| If the question is about… | Authoritative document | Rank |
|---|---|---|
| The product design lifecycle flow, from functional requirements through end of life | [`Product_Design_Lifecycle_Flow.md`](Product_Design_Lifecycle_Flow.md) | 1 |
| The manufacturing system for one fastened joint, the bolt path, or the clamp window and the resource that runs the tool | [`Manufacturing_System_Design_Three_Step_Joint.md`](Manufacturing_System_Design_Three_Step_Joint.md) | 1 |
| Where the work order number, product model number, and serial number sit on the fastened unit | [`Manufacturing_System_Design_Three_Step_Joint.md`](Manufacturing_System_Design_Three_Step_Joint.md) | 1 |
| A PFMEA method, a design-for-manufacturing rule, a manufacturing BOM, an atomic rule, launch scheduling, or a unified namespace document | Not in this public copy. The content files name the idea and say the document is not here | — |
| Why a choice was made | [`DECISIONS.md`](DECISIONS.md) | — |

## Document register (on-disk)

| File | Updated | Rank | Description |
|------|---------|------|-------------|
| [`INDEX.md`](INDEX.md) | 2026-12-15 | 1 | This file — domain router |
| [`README.md`](README.md) | 2026-12-15 | — | Human onboarding |
| [`AGENTS.md`](AGENTS.md) | 2026-12-15 | — | Agent instructions for this domain |
| [`DECISIONS.md`](DECISIONS.md) | 2026-12-15 | — | Decision log (human-in-the-loop). Prefix `PLC-D` is unused |
| [`Product_Design_Lifecycle_Flow.md`](Product_Design_Lifecycle_Flow.md) | 2026-12-15 | 1 | Product design lifecycle from functional requirements to end of life. The diagram in the file is the picture |
| [`Manufacturing_System_Design_Three_Step_Joint.md`](Manufacturing_System_Design_Three_Step_Joint.md) | 2026-12-15 | 1 | Manufacturing system for one fastened joint: bolt path, clamp window, the resource that runs the tool, and the work order, product model, and serial on the unit |

## Cross-links

| Domain | INDEX |
|--------|-------|
| Root | [`../../README.md`](../../README.md) |
