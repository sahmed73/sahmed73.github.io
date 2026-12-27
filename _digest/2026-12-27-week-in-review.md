---
title: "Agents face benchmarks and referees while potentials meet liquids, defects and charge"
description: "This week's posts tested agents on real instruments and benchmarks, probed where machine-learned potentials fail, and showed what referees asked of uncertainty and universal-model papers."
date: 2026-12-27 07:08:16 -0800
slot: weekly
reading_time: 3
week_start: 2026-12-21
week_end: 2026-12-26
---

## The week in brief

Two threads ran through the week. Agent papers measured agents against benchmarks and real instruments, and found that coding skill and reasoning help but do not guarantee scientific validity. Potential papers mapped where machine-learned interatomic potentials break: in bulk liquids, at defects, and wherever charge and electronic structure matter. Three dissections showed referees pressing on baselines, fair timing comparisons and scope limits.

## Highlights

- **Agents and validity.** [DogmaBench finds the best coding agent solves 67% of biomolecular research tasks](/digest/2026/12/25/dogmabench-agents-biomolecular-research/), and [reasoning helps lab agents design better indentation tests but not avoid false trends](/digest/2026/12/22/agentic-nanoindentation-llm-benchmarks/). [MechCAL](/digest/2026/12/21/mechcal-agents-photophysics-evidence/) and [Auto-PWA](/digest/2026/12/23/auto-pwa-agent-hadron-fits/) add evidence audits or a physics gate, and [CatPaw](/digest/2026/12/24/catpaw-dft-agent-catbench/) plans DFT studies as task graphs with validators.
- **Simpler can win.** [A bare Python shell with RDKit out-plans specialised retrosynthesis harnesses](/digest/2026/12/26/minimal-agent-shell-retrosynthesis-harness/), though no route was tested in a lab.
- **Where potentials fail.** [MACE-OFF24 trails OPLS on organic liquid properties, with halogens worst](/digest/2026/12/21/mace-off24-organic-liquids-halogens/), and [defect-specific training beats fine-tuned foundation models on nitrogen in diamond](/digest/2026/12/23/diamond-nitrogen-defect-mlip-benchmark/).
- **Charge and electronic structure.** [GRACE with ACKS2 acts as both metal and insulator](/digest/2026/12/24/grace-acks2-electrochemical-mlip/), and [tight-binding descriptors let a neural network potential see band gaps and bias](/digest/2026/12/26/5g-hdnnp-electronic-structure-descriptors/).
- **What referees asked.** The three dissections turned on [timing comparisons and missing baselines](/digest/2026/12/21/evidential-ip-uncertainty-referees/), [a fairer speed benchmark and a clearer accuracy claim](/digest/2026/12/22/sevennet-omni-cross-domain-referees/), and [scope limits and a dipole test](/digest/2026/12/23/nn-xtb-referees-scope-and-dipoles/).

## Every post this week

**Paper of the day**

- [MACE-OFF24 trails OPLS on organic liquid properties, and halogens fare worst](/digest/2026/12/21/mace-off24-organic-liquids-halogens/): good densities, but large errors in compressibility and surface tension.
- [One MACE potential covers over 1,000 ligand-protected metal nanoclusters](/digest/2026/12/22/mace-mpc-nanocluster-potential/): MACE-MPC beats general foundation models on most nanocluster benchmarks.
- [Defect-specific training beats fine-tuned foundation models on nitrogen in diamond](/digest/2026/12/23/diamond-nitrogen-defect-mlip-benchmark/): fine-tuning added no accuracy over training from scratch.
- [GRACE plus ACKS2 charge equilibration lets one potential act as both metal and insulator](/digest/2026/12/24/grace-acks2-electrochemical-mlip/): it simulates a biased copper–water cell and Fe2+/Fe3+ energetics.
- [Adversarial training lets MACE predict molecules it never saw labels for](/digest/2026/12/25/daimon-label-free-transfer-mace/): DAIMON cuts errors on unlabeled molecules.
- [Tight-binding descriptors let a neural network potential see band gaps and bias](/digest/2026/12/26/5g-hdnnp-electronic-structure-descriptors/): a fifth-generation HDNNP captures effects local models miss.

**Agentic research**

- [An evidence-auditing agent loop improves photophysics mechanism ranking over plain LLMs](/digest/2026/12/21/mechcal-agents-photophysics-evidence/): MechCAL beats direct prompting on a new 120-case benchmark.
- [Reasoning helps lab agents design better indentation tests, but not avoid false trends](/digest/2026/12/22/agentic-nanoindentation-llm-benchmarks/): four LLM agents tested on seven tasks and a real instrument.
- [An LLM agent fits hadron decay models, with a gate that blocks unphysical ones](/digest/2026/12/23/auto-pwa-agent-hadron-fits/): it recovered every injected resonance in three toy tests.
- [CatPaw runs catalysis DFT studies as task graphs and answers 65% of benchmark tasks](/digest/2026/12/24/catpaw-dft-agent-catbench/): it beats three agent baselines on a 72-task benchmark.
- [DogmaBench: the best coding agent solves 67% of biomolecular research tasks](/digest/2026/12/25/dogmabench-agents-biomolecular-research/): coding skill does not guarantee scientific validity.
- [A bare Python shell with RDKit out-plans specialised retrosynthesis harnesses](/digest/2026/12/26/minimal-agent-shell-retrosynthesis-harness/): it wins on first-route plausibility at about a quarter of the cost.

**Paper dissection**

- [Timing comparisons and missing recent baselines shaped review of evidential MLIP uncertainty](/digest/2026/12/21/evidential-ip-uncertainty-referees/): referees focused on newer baselines, unfair cost comparisons and active-learning evidence.
- [A fairer speed benchmark and a clearer accuracy claim shaped a universal MLIP review](/digest/2026/12/22/sevennet-omni-cross-domain-referees/): two referees backed SevenNet-Omni but asked for ablations and a corrected speed comparison.
- [Scope limits and a dipole test shaped the review of a neural-network xTB](/digest/2026/12/23/nn-xtb-referees-scope-and-dipoles/): the authors added tests, a fallback rule and a substitute for S30-L.
