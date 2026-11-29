---
title: "Machine-learned potentials get stress-tested while chemistry agents are graded on their own work"
description: "This week's posts probed where MLIPs fail, how to run them faster, and whether LLM agents can design, run and check chemistry."
date: 2026-11-29 07:10:00 -0800
slot: weekly
reading_time: 3
week_start: 2026-11-23
week_end: 2026-11-28
---

## The week in brief

Two threads ran through the week. Machine-learned interatomic potentials (MLIPs) were tested hard, with results that show both where they hold up and where they break. Agentic AI for chemistry moved from demonstrations to measurement, with benchmarks and self-audits showing how much human oversight is still needed.

## Highlights

- **Where MLIPs fail is specific.** [Five MLIPs fail on nitromethane decomposition, each for a different reason](/digest/2026/11/26/mlip-nitromethane-failure-modes/): each error traced to a different cause, and only some fixes worked. A related audit found [a universal MLIP matches DFT on neutral dimer binding but fails for charged ones](/digest/2026/11/26/universal-mlip-charged-dimers/).
- **Better reliability scores do not always help.** [Better uncertainty scores did not cut DFT costs when screening materials with MLIPs](/digest/2026/11/24/mlip-screening-reliability/).
- **Foundation MLIPs can work out of the box.** [Foundation MLIPs beat a classical potential on Cu-Zr-Al metallic glass](/digest/2026/11/28/foundation-mlips-metallic-glasses/), and [fine-tuned MLIPs back ReaxFF's picture of water passivating silicon](/digest/2026/11/27/reaxff-mlip-silicon-water/).
- **Agents are being graded.** [Best LLM agent scores 0.545 on a chemistry benchmark with 75 tools](/digest/2026/11/26/crucible-chemistry-agent-benchmark/) and [eight LLMs identify a hidden chemical only 24% to 67% of the time](/digest/2026/11/28/chemdeduce-llm-unknown-identification/). Systems that audit themselves, such as [an agent harness that caught its own overclaim](/digest/2026/11/25/mathharness-materials-autoresearch/), point the same way.
- **Review shapes claims.** The week's [paper dissection](/digest/2026/11/26/simpoly-polymer-mlff-referees/) showed a polymer force-field paper surviving review by narrowing its claims.

## Every post this week

**Paper of the day**

- [A general MLIP tracks rotation barrier shapes in a bio-based polymer, but runs low](/digest/2026/11/25/mace-rotation-barriers-polymer/): MACE-OFF23 matched DFT profile shapes but underestimated barriers by 3-20%.
- [Five MLIPs fail on nitromethane decomposition, each for a different reason](/digest/2026/11/26/mlip-nitromethane-failure-modes/): the cause of each failure determines which fix works.
- [Fine-tuned MLIPs back ReaxFF's picture of water passivating silicon](/digest/2026/11/27/reaxff-mlip-silicon-water/): both model types show the same key surface features.
- [Foundation MLIPs beat a classical potential on Cu-Zr-Al metallic glass](/digest/2026/11/28/foundation-mlips-metallic-glasses/): MACE models trained with disordered data transfer across compositions.

**Agentic research**

- [ChatAtom: a multi-agent LLM system turns plain-language requests into full MD workflows](/digest/2026/11/23/chatatom-md-agents/): specialised agents cover planning, scripting, running and analysis.
- [An AI agent workflow automates multireference calculations along reaction pathways](/digest/2026/11/24/casper-multireference-agent/): CASPER keeps active spaces consistent on five transition-metal reactions.
- [An agent harness ran a weeks-long DFT study and caught its own overclaim](/digest/2026/11/25/mathharness-materials-autoresearch/): an auditor overturned one claim before publication.
- [Best LLM agent scores 0.545 on a chemistry benchmark with 75 tools](/digest/2026/11/26/crucible-chemistry-agent-benchmark/): synthesis planning and closed-loop optimization were hardest.
- [An LLM agent for perovskite ligands tests its own design rules: 19 of 35 held](/digest/2026/11/27/perovagent-ligand-design/): proposed principles were checked statistically.
- [Eight LLMs identify a hidden chemical only 24% to 67% of the time](/digest/2026/11/28/chemdeduce-llm-unknown-identification/): models are weak at choosing experiments and updating hypotheses.

**Paper dissection**

- [A polymer force-field paper survived two 'send it elsewhere' verdicts by narrowing its claims](/digest/2026/11/26/simpoly-polymer-mlff-referees/): referees pushed on baseline fairness, chain structure and a priority claim.

**Earlier field-slot posts (retired slot)**

- [Symmetry-constrained diffusion model generates grain boundaries at a target energy](/digest/2026/11/23/symmetric-diffusion-grain-boundaries/): generated boundaries stayed equivalent in a periodic cell.
- [Better uncertainty scores did not cut DFT costs when screening materials with MLIPs](/digest/2026/11/24/mlip-screening-reliability/): gains on standard metrics often failed to improve screening.
- [Tabulating radial weights speeds equivariant MLIP dynamics up to 5.9x](/digest/2026/11/25/jet-mlips-faster-equivariant-md/): step time improved 1.5-5.9x without retraining.
- [A universal MLIP matches DFT on neutral dimer binding but fails for charged ones](/digest/2026/11/26/universal-mlip-charged-dimers/): error rose from 1.37 to 8.5-22.9 kcal/mol for charged systems.
