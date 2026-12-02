---
title: "An LLM agent runs quantum-chemistry mechanism searches and repeats across models"
description: "CoRAgent drives transition-state searches with an LLM and verifies each result; two different LLMs reached the same stationary points on three test reactions."
date: 2026-12-02 07:13:40 -0800
slot: agents
source_id: "arxiv:2612.01886"
source_title: "CoRAgent: Evidence-Driven Transition-State Search and Mechanistic Inference"
source_authors: "Jihang Zhai, Yuhao Chen, Danyang Xiong et al."
source_venue: "arXiv preprint"
source_date: 2026-12-01
source_url: "https://arxiv.org/abs/2612.01886"
---

## What's new

Working out a reaction mechanism means exploring conformers, transition states and intermediates on a complex potential energy surface, then revising hypotheses as results come in. CoRAgent (Computational Research Agent) automates that loop with a large language model.

The LLM proposes and refines hypotheses, guided by a structured "Research Memory". It calls quantum-chemistry software through modular "Scientific Skills". It then checks the output automatically: whether a located point is truly a stationary point, whether the reaction path connects the right reactant and product, and whether the electronic state is consistent. Those checks decide which calculations come next.

The authors test it on three systems at the M06-2X/6-31G(d,p) level:

- a concerted Diels-Alder cycloaddition of 1,3-butadiene and propene, with several orientations (DA001);
- a stepwise, BF3-activated cycloaddition with a shallow zwitterionic intermediate and a rate-determining step that depends on the functional (DA002);
- a spin-state competition between triplet hydrogen-atom transfer and singlet C–O coupling for a β-keto carbon radical with HO2• (H001).

They report that the agent carried out pathway localization, elimination of competing mechanisms and electronic-structure diagnostics on all three. Independent runs driven by two different LLMs found identical stationary-point topologies, with relative electronic energy differences below 0.1 kcal/mol along the primary pathways.

## Why it matters

Transition-state searches are tedious and easy to get wrong, for example by accepting a saddle point that does not connect the intended species. Building verification into the loop, and checking that different LLMs agree, speaks to reproducibility, a common concern with agentic tools. Hydrogen-atom transfer and radical coupling are also central to antioxidant and oxidation chemistry, so tools like this could eventually support mechanism studies there.

## Caveats

This is a preprint. The abstract reports three benchmark systems, one density functional and basis set, and two LLMs, so the evidence is narrow. Agreement between the two models shows consistency, not that the mechanisms match experiment. The abstract does not describe failure cases, compute cost or how much human setup was needed. This summary rests on the abstract and arXiv listing only.
