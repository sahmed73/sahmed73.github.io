---
title: "An evidence-auditing agent loop improves photophysics mechanism ranking over plain LLMs"
description: "MechCAL pairs a planner with RDKit and Amesp evidence workers and an auditor, and beats direct LLM prompting on a new 120-case benchmark of photophysical mechanisms."
date: 2026-12-21 07:16:10 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.31142"
source_title: "Evidence-Guided Scientific Agents for Molecular Photophysics"
source_authors: "Kuo-cheng Wu, Zexin Wei, Zijie Qiu et al."
source_venue: "arXiv preprint"
source_date: 2026-12-18
source_url: "https://arxiv.org/abs/2612.31142"
---
Language-model agents that explain molecular behavior are usually scored on whether their answer matches a reference, not on whether the evidence behind it holds up. This preprint introduces PhotoMechBench, a 120-case benchmark for ranking photophysical mechanisms from a molecule's SMILES string, and MechCAL, a multi-agent loop that gathers computed evidence and audits it before committing to a claim. Across three model backbones, MechCAL recovers more of the reference mechanisms and produces better-supported rankings than direct prompting. A stronger coding agent still recovers more mechanisms, but with weaker evidence scores.

In molecular photophysics, several mechanisms can coexist, such as restriction of intramolecular motion or charge transfer, and a structural motif can make one plausible without proving it. A SMILES string alone cannot show which one operates under a given condition. The benchmark therefore asks for more than a label: the system must rank three mechanism families out of a pool of 11, and for each give evidence, its limitations and what validation would be needed.

The 120 cases come from recent primary studies, and about 87% have two to four reference mechanisms. A language model drafted extractions, but two human reviewers made all final decisions over roughly two months. Scoring combines recovery metrics (Top-1 Primary and Recall@3) with MechRubric, in which a judge model rates each piece of evidence as sufficient, partial or insufficient without seeing the source paper. Two further metrics, Support@Top1 and ES-nDCG@3, fold the evidence ratings into the ranking score.

MechCAL splits the work among specialized roles. A planner is the only agent allowed to set the ranking. A reviewer flags coverage gaps without changing it. A macro-evidence worker uses RDKit for structure, donor-acceptor topology, flexibility and packing proxies, while a microscopic worker uses the Amesp program for conformations, electronic states, radiative brightness and torsional responses. A support auditor grades the evidence and returns feedback but cannot add evidence or reorder mechanisms. A deterministic claim gate then turns audit levels into claim states: supported, qualified, or hypothesis. Tools are reached through MCP. The loop runs at least 5 and at most 30 rounds, and stops early from round 5 once the last two rankings agree.

On the 120 cases, MechCAL with GPT-5.5 High reaches Top-1 Primary of 0.458 and Recall@3 of 0.678, against 0.433 and 0.517 for the same model prompted directly. Its ES-nDCG@3 is 0.313 against 0.223, and Support@Top1 is 0.975. With the two DeepSeek backbones, Recall@3 rises to 0.647 from roughly 0.45. Relative to direct prompting, the paper reports Recall@3 gains of 31% to 44% and ES-nDCG@3 gains of 40% to 78%. Giving a plain model tools did not reliably help and sometimes lowered recovery.

The comparisons add context. A baseline that simply guesses the three most common mechanisms scores a Recall@3 of 0.466, above direct prompting on both DeepSeek backbones, which the authors read as a sign that recovery metrics can reward frequency priors. Domain-trained chemistry models fared poorly, which the authors take to mean that domain training alone is not enough. An adapted ChemGraph agent was beaten on most metrics. Codex with GPT-5.5 High scored higher on recovery (Top-1 0.508, Recall@3 0.689), while MechCAL led on ES-nDCG@3 and Support@Top1.

Ablations on the smaller DeepSeek model show where the gains come from. Removing iterative feedback drops ES-nDCG@3 from 0.288 to 0.042 and Support@Top1 from 0.867 to 0.317. Using only the microscopic evidence gives the best recall among the ablations but weak evidence scores, and the full system is best on all four metrics.

The authors list several limits. The benchmark tests source-reported interpretations, not mechanistic proof. Evidence scores come from a single judge model that is also one of the evaluated backbones, so self-preference cannot be ruled out, although a human re-check of 90 judgments agreed with it 85% of the time. Conditions such as solvent or aggregation state are not inputs, the mechanism space is limited to 11 families, and computational claims are not checked against the tool outputs. For lab-facing agents in general, the paper's message is that auditing evidence is a design choice that can be measured, not only a matter of answer accuracy.
