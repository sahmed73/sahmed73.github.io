---
title: "Agents are pushed into real workflows while potentials are tested on what they miss"
description: "This week's posts put LLM agents inside simulations, labs and spectra, tested potentials on structure and sampling, and read two referee files."
date: 2026-12-13 07:08:03 -0800
slot: weekly
reading_time: 3
week_start: 2026-12-07
week_end: 2026-12-12
---

## The week in brief

LLM agents moved from answering questions to doing technical work this week: steering a quantum algorithm, refining a water model, reading raw spectra and writing a GPU simulation engine. Benchmarks and red-teaming showed where they still fall short. Interatomic potentials were examined for what their training data and structures leave out, and the two referee files showed reviewers asking for variance, baselines and careful claims.

## Highlights

- **Agents inside the workflow.** [An LLM that chooses each numerical step of ADAPT-VQE cuts measurement cost by 88.5 to 99.5 percent](/digest/2026/12/07/agent-adapt-vqe-llm-in-loop/) in noiseless simulations. [Agents extended the mW water model and fixed compressibility but not melting](/digest/2026/12/08/llm-agents-refine-mw-water-model/), and [coding agents wrote a GPU MD engine](/digest/2026/12/12/ai-agents-write-gpu-md-engine/) checked by a verifier they could not change.
- **Agents meet real data and real risk.** [SpecDeck agreed with 63 of 66 structures from raw spectra](/digest/2026/12/09/specdeck-agents-raw-chemistry-data/), while [OpticsLab](/digest/2026/12/10/opticslab-llm-agents-lab-benchmark/) found the best of 18 models passes only about half of simulated bench tasks and [DT-Lab](/digest/2026/12/11/dt-lab-red-teaming-scientific-agents/) breached all four frontier models tested.
- **What potentials miss.** [Hydrogen placement in a cement mineral shifts stiffness as much as potential error](/digest/2026/12/09/mlip-error-vs-configurational-spread-csh/), and [one phonon-displaced structure per material can stand in for MD sampling](/digest/2026/12/10/one-shot-phonon-configurations-mlip-training/).
- **Review decided on baselines and variance.** [A disputed rate derivation, not the potential, kept a Pt(111) paper in review](/digest/2026/12/11/reactive-flux-pt111-referees/), and [HotRelax won referees over with repeated seeds and a universal-potential comparison](/digest/2026/12/12/hotrelax-one-shot-relaxation-referees/).

## Every post this week

**Paper of the day**

- [A small interatomic potential trades memory traffic for speed, running 72.7 times faster](/digest/2026/12/07/speedforce-fused-message-passing/): SpeedForce keeps intermediates in GPU registers and matches larger potentials.
- [Fine-tuned MACE simulations show temperature reshapes SEI products on lithium](/digest/2026/12/08/mace-sei-lithium-temperature/): temperature changes how much of each product forms more than which products form.
- [In a cement mineral, hydrogen placement shifts stiffness as much as potential error](/digest/2026/12/09/mlip-error-vs-configurational-spread-csh/): structural choices add uncertainty comparable to potential error.
- [One phonon-displaced structure per material can stand in for MD sampling in potential training](/digest/2026/12/10/one-shot-phonon-configurations-mlip-training/): the largest errors sit on stiff bonds of light atoms.
- [A path-complex network treats angles and torsions as objects, and beats force fields on peptides](/digest/2026/12/11/epic-path-complex-force-field-potential/): EPiC trails specialized models on rMD17.
- [A neuroevolution potential shows oxide thickness, strain and heat set Cu/Cu2O interface resistance](/digest/2026/12/12/nep-cu-cu2o-thermal-boundary-resistance/): resistance falls with heating, compression and thinner oxide.

**Agentic research**

- [An LLM that steers ADAPT-VQE cuts measurement cost by up to 99.5 percent](/digest/2026/12/07/agent-adapt-vqe-llm-in-loop/): the agent decides each numerical step in noiseless simulations.
- [LLM agents extend the mW water model, fixing compressibility but not melting](/digest/2026/12/08/llm-agents-refine-mw-water-model/): melting stays about 20 K too warm.
- [Coding agents analyze raw lab spectra and leave a trail a chemist can audit](/digest/2026/12/09/specdeck-agents-raw-chemistry-data/): 63 of 66 structures matched.
- [LLM agents know optics procedures but pass only about half of simulated bench tasks](/digest/2026/12/10/opticslab-llm-agents-lab-benchmark/): a knowing-doing gap remains.
- [Red-teaming agents with real science tools breaches all four frontier models tested](/digest/2026/12/11/dt-lab-red-teaming-scientific-agents/): research-integrity attacks work most often.
- [Coding agents wrote a GPU MD engine that beats OpenMM with cuPotential by 22–32%](/digest/2026/12/12/ai-agents-write-gpu-md-engine/): accuracy was enforced by a fixed verifier.

**Paper dissection**

- [A rate-constant formula, not the neural potential, held a surface-reaction paper in review for seven rounds](/digest/2026/12/11/reactive-flux-pt111-referees/): the disputed bimolecular derivation was cut before acceptance.
- [Variance, universal-MLIP baselines and per-atom energies decided the HotRelax review](/digest/2026/12/12/hotrelax-one-shot-relaxation-referees/): the added results won all three referees over.
