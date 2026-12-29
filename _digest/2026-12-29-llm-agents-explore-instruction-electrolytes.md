---
title: "Telling an LLM agent to explore moves its materials search; alternating refines it"
description: "In a solid-electrolyte search from LGPS, an agent with no policy stays near the start, Explore prompts move it away, and alternating Explore and Exploit refines what it finds."
date: 2026-12-29 07:13:12 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.43635"
source_title: "Escaping Exploitation by Enforcing Exploration in LLM Agents for Materials Discovery"
source_authors: "Shuichiro Ozawa, Izumi Takahara, Teruyasu Mizoguchi"
source_venue: "arXiv preprint"
source_date: 2026-12-27
source_url: "https://arxiv.org/abs/2612.43635"
---
LLM agents that propose candidates, read the evaluations and propose again are now used to search for alloys, catalysts and crystals, but they tend to under-explore. A University of Tokyo team tested how an explicit instruction in the prompt changes what such an agent proposes, using a search for Li-ion solid electrolytes that starts from Li10GeP2S12 (LGPS). Left alone, the agent stayed near LGPS, just as when told to exploit. Told to explore, it moved to other structural types and produced most of the large gains. Alternating the two instructions let exploitation refine what exploration found. This is an arXiv preprint.

The agent, called E4 Agent, ran 30 turns per run. Each turn it proposed three candidate crystal structures by editing known structures with Python code, saw their evaluations, and reflected before the next turn. Candidates counted as eligible if they stayed solid, were electronic insulators and were thermodynamically stable. The score was the Li diffusion coefficient at 600 K from molecular dynamics with a machine-learning interatomic potential, relative to LGPS. Four conditions differed only in the instruction: none, Explore (change structural type, anion framework and element group; a lower score is acceptable), Exploit (small edits such as single-element substitutions), and Alternate (Explore first, then switching every turn). Each condition ran three times with each of three models: GPT-6.2 Sol, Claude Opus 5.5 and Kimi K3.1 Pro.

The best score alone did not separate the conditions cleanly. With every model the median best was highest under Alternate (3.0 to 5.7 times LGPS), and for GPT every Alternate run beat every run of the other conditions. For Kimi, though, the No-policy median (2.5) exceeded Explore (1.7), and the Alternate margin was within run-to-run variation. The authors therefore base their claims on where candidates moved. No-policy and Exploit candidates stayed close to LGPS in structure, while 79 to 87% of Explore candidates and 63 to 78% of Alternate candidates lay more than 0.5 angstrom away. Under Explore and Alternate the best candidate reached argyrodite, NASICON and other known structural types, including halides and oxides.

Moving away was not enough on its own. Only 4 to 18% of the far-away candidates were eligible and beat LGPS under Explore, against 34 to 43% under Alternate. Under Explore the best candidate left its structural type almost as often as under Alternate (25 moves versus 27 across nine runs), but only 24% of its updates came within a type, compared with 63% under Alternate. In one GPT run, an Explore turn moved the best candidate to the argyrodite type, Exploit turns then substituted elements and added Li vacancies within it, and a later Explore turn jumped to an oxychloride that Exploit turns refined further.

The agent also wrote down the score it expected for each candidate, which exposed its policy. Across No policy, Exploit and the Exploit turns of Alternate, only 1 of 2,023 candidates carried a prediction below LGPS, while 41 to 61% did under Explore. Across all 36 runs, 11 single updates raised the best score by 1 or more (in units of the LGPS value). Nine came in Explore turns, and in 8 of those the agent had predicted a score below the current best. In one case a hollandite-type structure was predicted at 1.1 and computed at 8.2. The authors read this as closer to serendipity than aim, and note that Explore only drew out known families the models already knew. Alternate used about half the reasoning tokens of Explore alone.

The authors list limits. There is one starting structure and one task, three runs per condition, and values from a machine-learning potential with 30 ps runs, not verified by first-principles calculations or experiment. Kimi ran at higher reasoning effort in the main runs, and extra runs at lower effort only partly separated model from effort. They suggest assuming that an agent defaults to exploitation, giving exploration as an explicit instruction that allows lower scores, following it with exploitation, and asking the agent for its expected score on each proposal.
