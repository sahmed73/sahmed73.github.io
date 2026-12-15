---
title: "An LLM picks where to search, and three cast steels keep most strength at lower cost"
description: "ReForge lets a language model propose search regions for a steel-redesign pipeline; three of four cast alloys kept 86–95% of estimated strength at 37–74% lower raw-material cost."
date: 2026-12-15 07:13:05 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.15802"
source_title: "ReForge: LLM-Guided Redesign of High-Strength Steels for Lower Raw-Material Cost"
source_authors: "Chijung Park, Achuth Chandrasekhar, Amir Barati Farimani"
source_venue: "arXiv preprint"
source_date: 2026-12-09
source_url: "https://arxiv.org/abs/2612.15802"
---
ReForge is an agentic framework that redesigns an existing ultra-high-strength steel to cost less while keeping its mechanical properties. A large language model (LLM) decides which composition and processing ranges are worth searching. Separate numerical tools then generate candidates, predict yield strength, tensile strength and elongation with uncertainty, and return a trade-off front. In the preprint, three of four redesigns that were cast and measured kept 86–95% of their anchor alloy's estimated tensile strength at 37–74% lower raw-material cost. Strength was inferred from hardness in a single cast per alloy, so the validation is preliminary.

The problem is that steels with yield strengths above 1000 MPa often owe that strength to costly elements such as nickel, cobalt, molybdenum and tungsten. Earlier machine-learning pipelines pair a property predictor with an optimizer, but they search spaces fixed in advance, so they can tune the elements they are given and cannot decide which to drop or add. The authors give the LLM that decision and keep all property numbers out of its hands: no generative model runs inside the predictor or generator, so every estimate the LLM sees is computed.

The system is exposed to a client LLM through two Model Context Protocol servers. In a session, the user supplies an anchor alloy and constraints. The LLM proposes several composition regions with written rationales, then processing windows for the best compositions. A validator clips regions, screens candidates for metallurgical feasibility and gates those far from the training data. An optimizer (random sampling, NSGA-II or Bayesian optimization) searches within each region and the server returns the feasible Pareto front. The LLM can inspect each round's results before proposing again.

The predictor was pretrained on 10,122 observations from 995 US patents, extracted by an LLM, then fine-tuned on 528 hand-curated observations from 53 sources. Its inputs are composition, processing parameters and encoded text of the processing route. Under source-grouped cross-validation, which is harder than a random split, mean absolute errors were 182.4 MPa for yield strength, 181.2 MPa for tensile strength and 2.75 percentage points for elongation. This beat the tree-based baselines and two published composition-only models, though by modest margins in places. A random split gave much lower errors, which the authors call optimistic. Lower prediction bounds, built with a CV+ method, had observed coverage of 0.79, 0.78 and 0.80 against an 80% target, but fell below that for candidates far from the training data. That motivated the support-distance gate.

The agent's contribution was tested on AF-1410 steel. LLM-proposed regions reached the highest feasible hypervolume under every optimizer. Even random sampling inside them beat Bayesian optimization in a local region around the anchor. Shuffled regions of equal size, placed on random elements, reached only about one-eighth of that hypervolume, so the gain came from where the LLM looked and not from region size.

Four anchors were redesigned and one candidate each was cast as a roughly 30 g button, heat-treated and measured for Rockwell C hardness: USAF-96, Eglin steel, PH 13-8 Mo and AerMet 100. The agent mostly cut costly elements and added cheaper hardenability sources, lowering aging or tempering temperatures. Using hardness converted to tensile strength, retention ranged from 73% to 95%, with PH 13-8 Mo the weakest and USAF-96 the strongest. Measured strength fell below the predictions in all four, so the authors treat the predictor as a ranking tool, not an absolute estimator. For AerMet 100 the agent noted its design may no longer be a nickel–cobalt secondary-hardening steel, despite the constraint. Tensile tests are planned, and code and data are available on request.
