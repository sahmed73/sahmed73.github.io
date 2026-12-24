---
title: "CatPaw runs catalysis DFT studies as task graphs and answers 65% of benchmark tasks"
description: "A multi-agent system plans DFT studies as dependency graphs with validators and memory, and beats three agent baselines on a new 72-task catalysis benchmark."
date: 2026-12-24 07:12:53 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.37106"
source_title: "CatPaw: an agentic system for computational catalysis through graph engineering"
source_authors: "Situo Zhang, Xuanze Lin, Xianyang Zhang et al."
source_venue: "arXiv preprint"
source_date: 2026-12-22
source_url: "https://arxiv.org/abs/2612.37106"
---
CatPaw is a multi-agent system that turns a plain-language catalysis question into a set of linked density functional theory (DFT) calculations and runs them. It treats each study as a directed graph of calculations, checks structures and settings before spending compute, and keeps reusable memory of what worked. On CatBench, a new benchmark of 72 expert-curated tasks, it reached 65.3% answer accuracy and a 94.7% completion rate with the same language model as three baseline agent setups, which scored 26.4% to 36.1% on accuracy. The paper is an arXiv preprint.

The problem is that a computational catalysis study is a chain of dependent steps. Researchers build a slab, place an adsorbate, choose spin and correction settings, run several calculations and compare energies that must share one consistent basis. The authors name three failure modes for language-model agents: context drift over long chains, plausible but unjustified chemical choices, and no way to carry lessons from one study to the next.

CatPaw's design answers each of these. A Supervisor agent converts the research goal into a graph in which each node is a physically meaningful calculation and each edge a prerequisite, and it can extend the graph during a run. Each node goes to a Coordinator that routes it through specialist agents for structure modeling, model validation, input preparation, parameter validation, execution and analysis. The agents share 30 tools and 9 role-scoped skills, with VASP as the main DFT engine and databases such as the Materials Project supplying structures. Models and parameters pass through worker–validator loops before anything runs, with optional human review for uncertain cases. All structures, inputs and results are saved in a shared workspace of files, which carries state between nodes. Three memory banks (task planning, structure modeling, parameter choice) store validated outcomes and fixes.

For evaluation, CatBench covers nine task types, from molecular and bulk optimization to d-band center analysis, adsorption energies and reaction profiles. Each task is graded against expert reference values within set tolerances. The authors compared CatPaw with ReAct, Claude Code and ChemCrow, all given the same tools, skills and model (MiniMax-M2.7). Answer accuracy was 65.3% for CatPaw against 26.4% (ReAct), 33.3% (Claude Code) and 36.1% (ChemCrow). Completion rates were 94.7% against 68.8%, 72.9% and 69.8%. The gap was widest on dependency-heavy tasks: on reaction profiles CatPaw solved 37.5% against at most 25.0%, and on tasks of the highest workflow complexity it scored 44.4% against 22.2% for the best baseline.

Two ablations help separate what matters. Turning off both validators cut answer accuracy from 65.3% to 48.6% and completion from 94.7% to 86.6%. For memory, the authors froze banks built from 38 single-calculation warm-up tasks and tested eight held-out reaction-profile tasks. Workflow memory alone raised completion but left answer accuracy at 37.5%. Adding modeling memory lifted it to 50.0%, and all three memories together reached 62.5%. Two case studies then recovered published findings: oxygen-vacancy electron localization in ceria slabs, and acetonitrile hydrogenation on nickel and palladium-modified nickel.

The authors list limits. The system starts from database structures, so amorphous or nonstoichiometric materials rely on the language model's own knowledge, which may be unreliable. It cannot reason jointly over coordinates and images of structures, and its backend is almost entirely DFT, with no machine learning potentials yet. The benchmark comparison also uses one language model, so it shows the value of the harness, not of any particular model.
