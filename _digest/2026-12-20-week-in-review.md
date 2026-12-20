---
title: "Agents learn to check their work while potentials are judged by their data"
description: "This week's posts paired agents with simulation checks and benchmarks, extended potentials to charge and spin, and showed how reference energies and sampling shape accuracy."
date: 2026-12-20 07:08:05 -0800
slot: weekly
reading_time: 3
week_start: 2026-12-14
week_end: 2026-12-19
---

## The week in brief

Two threads ran through the week. Agent papers kept asking how an agent knows it is right: by simulating its guess, by tool checks, or by a benchmark that exposes uncorrected errors. Potential papers asked what the training data and starting point decide: reference energies, sampling of the far field, and which electronic quantity the model is trained on.

## Highlights

- **Agents that verify.** [An NMR agent that checks its guesses by forward simulation solves 19 of 20 structures](/digest/2026/12/18/agents-verify-nmr-structures-forward-simulation/), and the [Physics First Exam benchmark](/digest/2026/12/14/physics-first-exam-agents-lab-errors/) finds the best agent completes half of 110 simulated experiments, mostly failing to correct measurement errors.
- **Agents that learn tools or search.** [CASCADE reaches 94.5% on a 116-task chemistry benchmark](/digest/2026/12/17/cascade-agents-acquire-skills-materials/) by acquiring skills on the fly, and [ReForge lets an LLM pick search regions](/digest/2026/12/15/reforge-llm-regions-cheaper-steels/) for cheaper cast steels.
- **Beyond energies and forces.** [CatHamIP predicts energies, forces and spin-polarized Hamiltonians with one network](/digest/2026/12/15/cathamip-one-network-energies-and-spin-hamiltonians/), and [training on charge density rather than partial charges](/digest/2026/12/16/facto-acks2-battery-interface-charge-density/) supports battery-interface runs.
- **Data and references decide quality.** [Seven potentials agree on Hg geometry but not binding because the far field was sparsely sampled](/digest/2026/12/17/mlip-hg-graphene-desorption-sampling/), [atomic reference energies can matter as much as the fine-tuning method for MACE](/digest/2026/12/18/mace-fine-tuning-atomic-references-replay/), and [clustering distortions first cuts DFT labeling to 200 structures per material](/digest/2026/12/19/clustering-before-dft-compact-mlip-datasets/).

## Every post this week

**Paper of the day**

- [Interatomic-potential descriptors let an NMR model trained on tiny molecules scale to 136 heavy atoms](/digest/2026/12/14/mlip-descriptors-nmr-shielding-large-molecules/): descriptors from eSEN cut 13C shielding errors on larger molecules against a descriptor-free baseline.
- [One network predicts both surface energies and spin-polarized electronic structure](/digest/2026/12/15/cathamip-one-network-energies-and-spin-hamiltonians/): reaction paths and MD come with electronic structure.
- [Training a potential on charge density, not partial charges, models battery interfaces](/digest/2026/12/16/facto-acks2-battery-interface-charge-density/): it holds up on 500 ps reactive runs and unseen electrolytes.
- [Seven MLIPs agree on Hg geometry but not binding, and sparse far-field data is why](/digest/2026/12/17/mlip-hg-graphene-desorption-sampling/): adsorption energies spread by 55 meV.
- [Atomic reference energies can matter as much as the fine-tuning method for MACE](/digest/2026/12/18/mace-fine-tuning-atomic-references-replay/): the start model matters too, and replay protects robustness.
- [Clustering random distortions first cuts DFT labeling to 200 structures per material](/digest/2026/12/19/clustering-before-dft-compact-mlip-datasets/): the resulting potentials match PBE for four carbon and boron nitride materials.

**Agentic research**

- [Best AI agent completes half of 110 simulated physics experiments, mostly failing to correct measurement errors](/digest/2026/12/14/physics-first-exam-agents-lab-errors/): frontier agents pass at most 50% of the tasks.
- [An LLM picks where to search, and three cast steels keep most strength at lower cost](/digest/2026/12/15/reforge-llm-regions-cheaper-steels/): three of four alloys kept 86–95% of estimated strength at 37–74% lower raw-material cost.
- [CASCADE agents learn tools on the fly and reach 94.5% on a chemistry benchmark](/digest/2026/12/17/cascade-agents-acquire-skills-materials/): it beats Codex and OpenClaw on the 116-task benchmark.
- [An NMR agent that checks its guesses by simulation solves 19 of 20 structures](/digest/2026/12/18/agents-verify-nmr-structures-forward-simulation/): 95% top-1 against 50–80% for standalone models.
