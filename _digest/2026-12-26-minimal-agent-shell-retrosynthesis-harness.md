---
title: "A bare Python shell with RDKit out-plans specialised retrosynthesis harnesses"
description: "On 100 novel drug-like targets, a minimal LLM shell beat a tree-search harness by 16 to 29 points on first-route plausibility at about a quarter of the cost, though no route was tested in a lab."
date: 2026-12-26 07:12:30 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.38860"
source_title: "The Bitter Lesson in Retrosynthesis: Minimal Agent Shells vs. Specialized LLM Harnesses"
source_authors: "Alejandro Flores Sepúlveda, Jean-Louis Reymond"
source_venue: "arXiv preprint"
source_date: 2026-12-23
source_url: "https://arxiv.org/abs/2612.38860"
---
Many language-model agents for chemical synthesis planning wrap the model in elaborate chemistry-specific scaffolding. A team at the University of Bern tested whether that scaffolding is still needed. They compared a minimal shell, giving the model only Python, RDKit and a stock lookup, with two specialised harnesses and classical search. On 100 novel drug-like molecules, the minimal shell beat the tree-search harness by 16 to 29 percentage points on plausible first routes, at about a quarter of the estimated API cost. The work is an arXiv preprint, and no route was tested in a laboratory.

Retrosynthesis plans a synthesis backwards from a target molecule to purchasable starting materials. Unlike code, it has no fast local check: a model can confirm a molecule's syntax and whether it is for sale in milliseconds, but not whether a multi-step route works in a flask. The authors ask whether the "bitter lesson", that general methods scaling with compute overtake hand-coded rules, holds here, as it did for coding agents.

The minimal shell, called Freehand, runs in a network-isolated container with a default system prompt and no chemistry advice. Freehand-Pure offers Python, RDKit and read-only lookup in a catalogue of 255,436 building blocks. Freehand+MLP adds one command that suggests precursors for a single reaction, using a small neural network trained on patent reactions. The rivals were zero-tool prompting, AND-OR Tree Search (AOT*), RetroGraft (which repairs a complete route using 270,000 reaction templates, retrieval and a reaction database), and classical search such as RetroChimera-Retro*. Tested models were GPT-6-Luna, GPT-6.1 Sol and GPT-6.3 Astra at medium reasoning effort, plus Gemini 4 Neon for some planners.

Routes were scored only after planning, with the URSA benchmark tools and ChemCensor. A route passes Solv-2 if all starting materials are purchasable, every reaction centre has precedent and the other functional groups are compatible. The main metric is Solv-2@1, whether the first route passes. Targets were URSA-expert-2026, 100 molecules with no published routes, plus 100 known clinical candidates and agrochemicals.

On novel targets with Sol, Freehand+MLP reached 33% against 4% for zero-tool prompting and AOT*. With Astra it reached 24% against 7% for AOT* and 9% for zero-tool. Both shells matched or beat RetroGraft: on Sol, 33% against 20%, and on Astra, 24% against 23%. On known compounds, Freehand+MLP led RetroGraft by 16 points on Sol (39% against 23%) and 18 on Astra (38% against 20%). With the weak Luna model every planner scored 0 to 4%, so the advantage appears only with capable models. Native RetroGraft was cheaper per target, and local RetroChimera-Retro* matched the best medium-effort shells at 26.0% on first routes and 44.7% within ten routes. At high effort, Astra Freehand+MLP reached 32% and 54%.

The harnesses failed in opposite ways. AOT* discarded a passing route for a failing one on 10 of 100 Astra targets, while RetroGraft's verifier accepted 355 of 401 failing Freehand first routes (89%). Freehand routes were also shorter, by 1.6 to 2.0 steps, and kept stereocentres better on Sol and Astra. Two independent forward predictors gave the same ordering.

Minimal shells still lack a reaction verifier. Among failing first routes with purchasable starting materials, 56 to 67% had precedent for every reaction centre but failed the functional-group check. At high effort, Astra found a passing route for 54 targets but ranked one first for only 32. On Neon, 52 Freehand+MLP runs hit the $2.50 spending cap and 30 returned no route, counted as failures.

The authors list three limits: no laboratory testing, possible training exposure to the known compounds, and effort varied only on Astra with one run per setting. They suggest that agent designers should favour simple tools and spend effort on a verifier that can pick the passing route.
