---
title: "Agents get band structures and phonons right, but waste cluster time and slip on convergence"
description: "A benchmark of nine models on Quantum ESPRESSO tasks finds skills lift accuracy and cut cost, recipes raise compute efficiency, and one reporting slip can void a run."
date: 2026-12-31 07:21:05 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.47202"
source_title: "Benchmarks, Skills and Workflows: Agentic AI for Materials Simulations"
source_authors: "Guoyuan Liu, Aleksandr Poliukhin, Junfeng Qiao et al."
source_venue: "arXiv preprint"
source_date: 2026-12-29
source_url: "https://arxiv.org/abs/2612.47202"
---
This preprint asks whether general-purpose coding agents can run first-principles materials calculations on a cluster without a human. The authors built a benchmark for electronic band structures and phonon frequencies, tested nine models at three levels of domain support, and graded both the numbers and the procedure. Agents already reach high numerical accuracy, but they use computing time inefficiently and sometimes make convergence or reporting mistakes. Written skills and executable workflow recipes help, in different ways.

Each task is a routine simulation that an expert could finish in a few days. The agent gets a natural-language prompt, crystal structures, a wall-clock budget and cluster access, runs Quantum ESPRESSO jobs through Slurm over SSH, and files a machine-readable report. The band-structure task covers 200 crystals from the MC3D database. The phonon task uses a four-step perturbation-theory workflow on ten cubic semiconductors and insulators. Reference values come from AiiDA workflows and a published carrier-mobility study, and tolerances are set per quantity.

Grading has three parts. A deterministic Judge compares outputs with references and measures compute efficiency, the fraction of allocated CPU time used by the declared calculations. An LLM Critic reads the trace, report and files and answers yes/no rubric questions one at a time, with evidence the benchmark verifies. Some items are critical: failing one invalidates a material or the whole task. The design rests on a simple observation, that a band gap can match its reference even when the agent used the wrong crystal structure.

Three setups were compared across nine models, 27 configurations in all. Bare gives the model general tools only. Skills adds task instructions and accumulated experience through a package called LICIA. Skills+Recipes instead adds recipes run by a conventional workflow engine, ANTIA. Averaged over the nine models, skills raised numerical accuracy from 95.2% to 99.2% and nearly halved mean cost per task, from $38.17 to $19.65. HPC cost fell from $33.71 to $12.54 while inference cost rose from $4.46 to $7.11. Cluster time dominated: the most expensive Bare run, with GLM-5.3, cost $108.73 for HPC against $2.60 for inference.

The mean overall score nevertheless fell from 70.7% to 67.7%. The main cause was one critical violation: GLM-5.3 with Skills recorded an unsupported Fermi energy for OsTi in an intermediate progress report. Both the calculation output and the final report held the correct value, and the run still scored zero because the rubric treats a fabricated value in any report as critical. Recipes mostly improved efficiency, raising mean compute efficiency from 35.7% to 59.0%, with eight of nine models gaining over Skills alone. Four of the five configurations on the observed cost–score frontier paired lower-tier models with recipes.

Bare agents show recurring errors. The Critic flagged coarse k-point meshes in 1,181 band-structure cases. One agent set a symmetry tolerance so loose that it erased a small displacement of titanium atoms and halved the primitive cell, a critical violation even though the Fermi energy stayed in tolerance. For GaAs, two agents used unshifted meshes that overestimated the dielectric constant by more than a factor of two. For AlAs, two agents kept the default convergence threshold and overshot a transverse optical frequency; with skills or recipes both tightened it and passed all 33 checks.

The authors list caveats. Critic verdicts vary: four GPT Critics differed by about four percentage points on the same runs, and one Critic scored the same run 100%, 100% and 87.5% on repeats. Agents also did not always follow the support provided, since some wrote their own inputs even when workflow tools were available. The authors stopped tuning once the tasks were fixed, so results are a baseline, and they plan harder properties and longer workflows next.
