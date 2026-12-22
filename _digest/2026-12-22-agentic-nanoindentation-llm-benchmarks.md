---
title: "Reasoning helps lab agents design better indentation tests, but not avoid false trends"
description: "A Sandia team benchmarks four LLM agents on seven nanoindentation tasks and a real Bruker instrument, finding reasoning helps but expert oversight is still needed."
date: 2026-12-22 07:21:00 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.35516"
source_title: "Agentic Nanoindentation"
source_authors: "Vivek Chawla, Prasad Iyer, Yang Ho et al."
source_venue: "arXiv preprint"
source_date: 2026-12-21
source_url: "https://arxiv.org/abs/2612.35516"
---

Researchers at Sandia National Laboratories built an LLM agent that plans, runs and interprets nanoindentation campaigns, then tested four language models on seven benchmark problems with known answers. Nanoindentation presses a tiny tip into a material to measure hardness and stiffness, and every curve yields numbers even when artifacts such as thermal drift or pile-up distort them. Turning on model reasoning raised the number of correct answers for every model. Even so, the agents still made characteristic mistakes, such as reading scatter as a trend. The authors conclude that the approach works today with an expert supervising, and that this preprint offers a way to measure progress toward full autonomy.

The agent runs inside Atlas, an open-source harness from Sandia that manages the loop, tool calls, state and guardrails. The instrument, a Bruker TI 990, has no programming interface, so commands are sent by software that mimics keyboard and mouse input. At each decision the model receives one structured record of the campaign so far. The record holds an instrument card listing capabilities and limits, results of earlier analyses, the agent's own earlier hypotheses, and a remaining budget of six acquisition rounds, 150 indents and seven analysis actions. A simple literature agent retrieves paper abstracts or text. Proposed commands pass a preflight check and an emulator that enforces command order, which matters because moving the stage with the tip in contact can damage it. Scripted tools extract hardness and reduced modulus, and a separate plot analyzer describes each plot.

The seven benchmarks cover planning, pattern recognition, confounders and analysis. Tasks include measuring depth and strain-rate effects in tungsten, mapping a two-phase specimen, finding phase boundaries and composition gradients, separating strain-rate effects from thermal drift or from location, and auditing a faulty calibration. Four benchmarks also have negative versions in which the effect is absent. Each case ran three times with different noise seeds, and a frontier model graded the reports against a rubric. A human regraded 13 criteria from ten evaluations and agreed on 11 of them.

Reasoning made a clear difference. Correct answers out of 51 criteria rose from 33 to 43 for GLM-5.2, from 24 to 37 for Gemma-4-31B-it, from 25 to 38 for GPT-5.2 and from 14 to 17 for Inkling-Small. Most of the 44 gains, 35 of them, came from changed measurement strategy rather than better reading of the same data. Reasoning agents added discriminating experiments, repeated tests to separate scatter from effects, and indented farther apart. The open-weight GLM-5.2 with reasoning beat the proprietary GPT-5.2. Each model failed differently. GPT-5.2 most often accepted the premise in the user's prompt, for example finding three phases in a single-phase specimen. Gemma committed to the simplest interpretation, and Inkling rarely committed to any answer.

Reasoning helped agents find effects that exist but did not help them confirm that none exist. On the negative datasets, GLM and GPT searched much more with reasoning without improving, while Gemma was the most reliable at reporting an absent effect. Many agents also sized their experiments from default spacing rules rather than from the 1 mm specimen, so small patches hid trends such as a radial hardness change. In the drift benchmark, agents set stabilization waits of 5 to 60 seconds, far shorter than the roughly 27-minute drift time constant in the emulator.

The paper also tested two add-ons. A scripted uncertainty estimate placed in the agent's knowledge base reduced wrong claims in the thermal-drift benchmark at no added cost. A separate LLM critic helped less, took up to 2.7 times longer and sometimes degraded conclusions.

On the real instrument, the agent examined aluminum. It confirmed a pile-up artifact by in situ imaging and applied a correction from the literature it had retrieved, using its own code. Hardness moved from 0.61 to 0.54 GPa and reduced modulus from 67.3 to 63.1 GPa. The agent noted that the corrected modulus sat even further below the expected value. For now the study supports a human-on-the-loop workflow, since models still sometimes mistake analysis artifacts for material behavior. The work is a preprint, and the benchmark data are held back until acceptance.
