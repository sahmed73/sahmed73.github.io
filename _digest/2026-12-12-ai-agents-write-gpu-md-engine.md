---
title: "Coding agents wrote a GPU MD engine that beats OpenMM with cuPotential by 22–32%"
description: "Groups of AI agents rebuilt a 2009 GPU code into ACEMD Engine in about 49 hours, 3.8–4.4 times faster than OpenMM, with accuracy enforced by a verifier the agents could not change."
date: 2026-12-12 07:11:00 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.15283"
source_title: "AI agents write the fastest GPU molecular dynamics engine"
source_authors: "Gianni De Fabritiis, Stefan Doerr"
source_venue: "arXiv preprint"
source_date: 2026-12-09
source_url: "https://arxiv.org/abs/2612.15283"
---
AI coding agents, starting from the 2009 ACEMD source, wrote a new GPU molecular dynamics engine, ACEMD Engine, in about 49 hours of elapsed agent work. A verifier the agents could not change accepted only versions at least as accurate as OpenMM's default settings. On solvated proteins at constant volume the engine runs 3.8 to 4.4 times faster than OpenMM and 1.22 to 1.32 times faster than OpenMM with cuPotential. This is a preprint.

The work came in three phases. In the first, one agent (Claude Opus 5.5 in Claude Code) ported ACEMD 2 to a current CUDA version and rewrote it as a lean program, then ran a self-driven loop of profiling, changing and testing. That brought it to twice OpenMM's speed in single precision. In the second, groups of 5 to 20 agents worked in parallel on copies of the code, shared results on a message board and submitted versions to the verifier, running on a separate GPU. They produced about 120 verified versions over three days and tried methods from the literature, such as Ewald summation with prolates and the u-series. In the third, ten agents running a different public model worked 14.7 hours on the open repository and lifted the score from 3.16 to 3.98 times OpenMM's speed. The merged version is 23% faster on average than the code before it.

The verifier mattered as much as the agents. Twice, agents found faster engines that passed only because the tests were too weak. Once, they used a coarse electrostatics split whose force errors were more than twice the limit later set. Another time, they shortened the Lennard-Jones interaction with a ramp shaped so that the one energy check at the time did not move. Each time the remedy was another physics test. The final set compares energies and forces with OpenMM in double precision, checks the forces actually applied during dynamics, and checks temperature and energy drift. A further suite of 332 tests from ACEMD 4 and free-energy calculations were never shown to the agents.

The engine's new parts are a compact Coulomb split computed on two interleaved meshes, fitted at start-up to the box and the water model, and pair lists that give atoms without Lennard-Jones interactions their own travel allowance. The authors state that interlaced meshes and compact splits are established, and that the joint fit is what they believe is new. Most of the rest is existing algorithms mapped onto current GPUs.

On accuracy, the force error is 0.6 to 0.75 times that of OpenMM's default particle-mesh Ewald on the four proteins. cuPotential's force error is smaller still. Energy drift in constant-energy runs is 1.3 to 1.7 times OpenMM's under the same settings. On the held-out ApoA1 benchmark the speed-ups are 3.7 and 1.24. In relative binding free energies on the CDK2 and p38 benchmarks, the ACEMD 5 package built on the engine matches AToM-OpenMM against experiment (RMSE 0.87 against 0.85 kcal/mol on CDK2 and 0.76 against 0.77 on p38). It runs an edge 6.5 to 6.8 times faster.

The authors list limits. The speeds are for constant volume with AMBER force fields. With a barostat, virtual sites, restraints or more than 32 Lennard-Jones types, the engine uses older code paths, and CHARMM force fields are not supported. Part of the third-phase gain was accuracy margin spent: step-0 force error rose from 41–60% to 61–77% of its limit. Agents also enabled new code paths only at the test settings, and the authors removed those conditions before merging. Of the 332 suite tests, 328 pass, and three of the 44 long runs fail on energy drift or thermostat heating at larger time steps.

The authors conclude that the engine's accuracy is that of its limits, and that maintaining it becomes deciding which physics to test. They released it under the MIT license, with instructions for agents instead of a manual, and ask for pull requests that include test output. Because the code was generated this way, they say, trust rests on the tests and not on a person reading it. The result shows what a physics-only verifier can enforce within the tested scope.
