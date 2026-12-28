---
title: "LLM experts fine-tuned on quantum feedback raise photoswitch barriers, with a caveat"
description: "Prompting alone did not move photoswitch properties, but iterative fine-tuning on neural-potential feedback did. Class-specific oracle errors limit how far the gains can be trusted."
date: 2026-12-28 07:30:00 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.39015"
source_title: "Fusion of Molecular Experts: Large Language Models for Multi-Objective Photoswitch Design"
source_authors: "Marcel König, Franziska S. -C. Lissel, Kristian Kersting et al."
source_venue: "arXiv preprint"
source_date: 2026-12-23
source_url: "https://arxiv.org/abs/2612.39015"
---
Can language models design molecules that balance several quantum-chemical properties when labelled data are scarce and every evaluation is costly? A group working on molecular solar thermal storage tested this with azobenzene photoswitches. Their Fusion of Molecular Experts (FoME) framework gives each target property its own language model and fine-tunes the models repeatedly on feedback from a neural-potential pipeline. Prompting alone produced valid, novel molecules but no property shift. Fine-tuning raised the median activation barrier, which sets storage lifetime, by 2.95 to 5.65 kcal/mol in one-property runs. The paper is an arXiv preprint, and all property values come from computation, not from synthesis.

Photoswitches for solar thermal storage absorb sunlight, flip to a metastable isomer and release the stored energy as heat later. Good candidates must combine a high energy density, a barrier high enough for long storage, and good spectral overlap with sunlight, among other properties. Estimating these reliably needs quantum chemistry, while experimental data are sparse. The authors ask whether an LLM loop can still steer a design pool toward better regions of this trade-off, and, just as important, where it fails.

Each expert proposes new molecules for its own property. Every candidate is scored by a pipeline built on the AIQM3 neural-network potential, which the authors benchmarked against density functional theory and experiment. Scores are combined into one fitness through a preference vector that sets how much each property counts. The best molecules form the next pool, and in the fine-tuned version each expert is trained again on that pool. The authors tested GPT-4.1-mini and GPT-4.1 as prompted experts, and fine-tuned GPT-4.1-mini and the open-weight Qwen3-8B (with low-rank adapters) as trainable ones.

The baselines were weak. Zero-shot and few-shot prompting of GPT-4.1-mini gave molecules that were mostly valid, and 72 to 80% of valid ones were real photoswitches. But the median properties stayed close to the training data, at most 25.47 kcal/mol for the barrier, and showing the model examples near a target value did not help. Multi-property prompting, including one prompted expert per property, made things worse: median pool fitness fell from 0.30 to 0.08, and the median energy density dropped from 42.7 to 38.6 kcal/kg. The authors conclude that static self-evaluation cannot supply quantum-chemical reasoning.

Iterative fine-tuning did shift the distributions. Over ten steps, the median barrier rose by 2.95 kcal/mol with GPT-4.1-mini and 5.65 kcal/mol with Qwen3-8B, though the comparison rests on a single run per model. With two experts, the barrier and energy density rose together under all three tested preference vectors. Median barrier gains were 2.3 and 3.4 kcal/mol for the first two vectors, and only 0.6 kcal/mol for the vector that favoured energy density. Steering was coarse, not precise.

The failure modes matter as much as the gains. In single-property runs aimed at solar conversion efficiency, spectral overlap between the two isomers grew from near zero to over 40%, so optimising one property harmed another. The pools also lost uniqueness over iterations; a modified sampling scheme slowed this, with the unique share still falling from 57% to 39% over ten iterations. Most important, donor-substituted azobenzenes made up 64 to 83% of final batches against 23% of the training data. The pipeline overestimates their barriers by about 1.3 kcal/mol on average, so the loop appears to exploit a systematic oracle bias.

The oracle error is the paper's central limit. Uncalibrated, the barrier error is 6.59 kcal/mol, mostly a constant offset that cancels in shifts. After calibration the error is 1.50 kcal/mol, and the oracle preserves only part of the barrier ranking (Spearman correlation 0.60). The authors say the 0.6 kcal/mol gain for the third preference vector cannot be told apart from oracle bias. They name the calibration coverage of the quantum-chemical oracle as the main limitation and call for more robust neural potentials. For readers building agent loops around simulation, the lesson is that an optimiser will find and exploit whatever the evaluator gets wrong.
