---
title: "Potentials are tested at transition states while agents are checked against experiment"
description: "This week's posts tested MLIPs on reaction barriers and free energies, showed agents driving real calculations, and read two referee files."
date: 2026-12-06 07:10:00 -0800
slot: weekly
reading_time: 3
week_start: 2026-11-30
week_end: 2026-12-05
---

## The week in brief

Machine-learned interatomic potentials (MLIPs) were pushed to the hard parts of chemistry this week: reaction barriers, transition states, long-range electrostatics and crystal free energies. LLM agents were shown running real calculations and being checked against verification steps or experiment. Two referee files showed that reviewers asked for the same things: fair baselines, standard benchmarks and clear limits.

## Highlights

- **Barriers are where MLIPs strain.** [The best pretrained potential gets 96% of CHNO reaction barriers within 1 kcal/mol](/digest/2026/11/30/pretrained-potentials-reaction-barriers/), but force errors grow at transition states and most models underestimate the hardest barriers. The week's [first referee dissection](/digest/2026/12/04/deepest-os-transition-state-referees/) covered a transition-state potential that passed review after unfair comparisons were removed and experimental tests were added.
- **Cheap labels and hybrids reduce cost.** [Fine-tuning across DFT convergence levels needs only a handful of high-quality labels](/digest/2026/12/01/transfer-learning-dft-convergence/), and [a polarizable water model with a small MACE correction recovers long-range physics](/digest/2026/12/02/scme-mace-water-hybrid/).
- **Long-range physics, learned or built in.** [Charges learned only from energies and forces still tell ion pairs apart](/digest/2026/12/03/latent-electrostatics-mlip-electrolyte/) in a battery electrolyte.
- **Fine-tuning and free energies.** [Fine-tuning a universal potential on CO2 in Mg-MOF-74 fixes low-pressure uptake](/digest/2026/12/04/fine-tuning-uma-mof-co2-isotherms/), and [normalizing flows give anharmonic free energies for 23 molecular crystals](/digest/2026/12/05/normalizing-flows-anharmonic-crystal-free-energies/).
- **Agents drive real tools.** Agents ran mechanism searches with automatic checks, steered additive discovery with expert feedback, and scheduled MLIP and DFT jobs on HPC systems.
- **Review asks for controls.** The [second dissection](/digest/2026/12/05/emergent-bde-allegro-referees/) showed referees asking for standard benchmarks and a second model.

## Every post this week

**Paper of the day**

- [Best pretrained potential gets 96% of CHNO reaction barriers within 1 kcal/mol](/digest/2026/11/30/pretrained-potentials-reaction-barriers/): tested on 9,017 reaction pathways, with errors growing at transition states.
- [Fine-tuning an MLIP across DFT convergence levels needs only a handful of high-quality labels](/digest/2026/12/01/transfer-learning-dft-convergence/): average error can hide rare failures.
- [A polarizable water model plus a small MACE correction recovers long-range physics](/digest/2026/12/02/scme-mace-water-hybrid/): validated against DFT for clusters, liquid water and ice.
- [Charges learned only from energies and forces still tell ion pairs apart](/digest/2026/12/03/latent-electrostatics-mlip-electrolyte/): contact and solvent-separated Li ion pairs are distinguished.
- [Fine-tuning a universal potential on CO2 in Mg-MOF-74 fixes low-pressure uptake](/digest/2026/12/04/fine-tuning-uma-mof-co2-isotherms/): about 200 trajectories recover most of the gain.
- [Normalizing flows give anharmonic free energies for 23 molecular crystals](/digest/2026/12/05/normalizing-flows-anharmonic-crystal-free-energies/): corrections average 0.85 kJ/mol, mostly from entropy.

**Agentic research**

- [LLM agent infers adsorbate structures on catalysts from vibrational spectra](/digest/2026/11/30/siren-agent-adsorbate-spectra/): a language model and a machine-learned force field refine structures against spectra.
- [Expert-guided LLM loop finds two anhydride additives that stabilise 4.7 V lithium-metal cells](/digest/2026/12/01/flex-llm-electrolyte-additives/): experts choose tests and results feed back without retraining.
- [An LLM agent runs quantum-chemistry mechanism searches and repeats across models](/digest/2026/12/02/coragent-transition-state-agent/): two LLMs reached the same stationary points on three test reactions.
- [Open framework lets LLM agents drive MLIP and DFT jobs on HPC systems](/digest/2026/12/03/matsim-agents-hpc-materials/): an open-source framework aimed at supercomputer scale.

**Paper dissection**

- [A transition-state potential passed review after removing unfair comparisons and adding experiments](/digest/2026/12/04/deepest-os-transition-state-referees/): referees challenged speed and baseline comparisons.
- [Standard benchmarks and a second model decided review of an emergent-BDE paper](/digest/2026/12/05/emergent-bde-allegro-referees/): both referees signed off after one revision.
