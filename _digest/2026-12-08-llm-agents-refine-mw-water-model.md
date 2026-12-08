---
title: "LLM agents extend the mW water model, fixing compressibility but not melting"
description: "Agents added a coordination embedding to the mW single-site water potential, matching water's compressibility and density maximum but overestimating melting by about 20 K."
date: 2026-12-08 07:20:00 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.11592"
source_title: "LLM agents refine a single-site water model"
source_authors: "Alexander Zhao, Achuth Chandrasekhar, Dariush M. Heiranian et al."
source_venue: "arXiv preprint"
source_date: 2026-12-07
source_url: "https://arxiv.org/abs/2612.11592"
---
In this preprint, LLM agents changed the functional form of mW, a one-bead-per-molecule water model, instead of only retuning its parameters. Working in a loop of proposal, molecular dynamics (MD) testing, diagnosis and freezing, with humans approving each launch, they produced LLM-mW. It matches water's isothermal compressibility (46.4 versus 45.3 in units of 10^-6 per bar, against 19.5 for mW) and, though never fitted to it, places the density maximum at 278.5 K, against 277 K for water. It still melts about 20 K too warm, and the agents traced a remaining expansion error to a thermal-pressure deficit that several fixes did not remove.

The agents started from a polynomial representation of mW and, after early attempts with multi-site models failed to give a stable density, a human steered them to a single-bead model. Teams of specialist agents handled fitting, implementation, property checks and independent validation, built on Codex and Claude Code agents, and one round used the LLM-SR search method, which feeds the best candidates so far back to an LLM. Every candidate had to pass force and virial checks against finite differences, then short MD screens. Survivors were frozen and re-tested under a protocol committed in advance, with fresh seeds and three replicas per state. The whole campaign used 2,032 ns of MD. Of 372 human messages, only 6 percent were specific scientific suggestions.

The decisive step was an added coordination embedding and an undercoordination penalty. It raised the compressibility from 19.5 to 47.2 and made a density maximum appear at 281.4 K in one move, with later stages moving the maximum 2.9 K closer to experiment. The final potential keeps mW's pair and angular terms nearly unchanged and adds this embedding. The agents then attributed the leftover error in the expansion coefficient to the thermal-pressure coefficient, 4.3 bar per K against 5.7 for water. Five tests of new terms, each with a stated failure condition, all failed and were abandoned. A final change to three coefficients raised the slope by 0.43 bar per K, about a third of what archived-data reweighting predicted, and the resulting gain in the expansion coefficient was not statistically resolved.

Against mW, ML-mW and ML-BOP under one protocol, LLM-mW has the lowest error in the oxygen–oxygen radial distribution function and is the only model within 5 percent of water's compressibility. It gives an ice density of 0.916 g per cubic centimeter against 0.917 for ice and 0.979 for mW, and a 1000 bar density within 0.3 percent. The costs are a melting point bracketed at 292.5 to 295 K, an entropy of melting 17 percent below experiment, and a self-diffusion coefficient 2.2 times that of water. The authors suggest that a single temperature-independent potential cannot capture all of this, since a coarse-grained potential is really a free energy.

The paper also records where the agents went wrong. They set acceptance thresholds tighter than the noise in their own estimators, and a human approved a post hoc switch to a replica-mean criterion. They made two implementation slips that a human and code checks caught. The authors conclude that agent judgment was reliable mainly when independent simulations tested it. This is a single campaign with no controlled comparison against conventional search, so it shows what the agents did, not that they did better. The potential, code and results are on GitHub.
