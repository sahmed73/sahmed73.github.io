---
title: "A fairer speed benchmark and a clearer accuracy claim shaped a universal MLIP review"
description: "Two referees backed SevenNet-Omni, but asked for ablations, a corrected speed comparison and care in saying what accuracy gains mean."
date: 2026-12-22 07:30:00 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-70195-8"
source_title: "Optimizing cross-domain transfer for universal machine learning interatomic potentials"
source_authors: "Jaesun Kim, Jinmu You, Yutack Park et al."
source_venue: "Nature Communications"
source_date: 2026-03-03
source_url: "https://doi.org/10.1038/s41467-026-70195-8"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-70195-8/MediaObjects/41467_2026_70195_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---

## The claim
Training one machine-learning potential on 15 open datasets works best when task-specific parameters are regularized and a small "domain-bridging set" links the datasets, and the resulting SevenNet-Omni model reaches state-of-the-art accuracy across molecules, crystals and surfaces.

## What is new
The authors say most universal potentials stay inside one chemical domain or one level of theory. Few multi-task models, they note, are trained across several domains at once. Their additions are selective regularization of the task-specific weights, so the shared part of the model carries more of the physics, and a domain-bridging set made by recomputing about 0.1% of structures from several datasets with the settings of the PBE-level inorganic data. The article was received on 2025-11-04 and accepted on 2026-02-19, after two rounds of review.

## The evidence stack
The paper starts with a two-dataset test (MPtrj and SPICE) comparing no regularization, regularization of all parameters and regularization of only the task-specific ones. It then trains on 15 databases and benchmarks against UMA, DPA, eSEN, ORB, NequIP, GRACE and MACE. Tests include Matbench Discovery, grain boundaries, torsion barriers, organometallic reaction energies, molecular crystals, hybrid perovskites, inhibitor adsorption and metal–organic frameworks. A cautionary remark added in revision says accuracy gains mostly reflect agreement with PBE, not necessarily with reality.

## Referee room
**Referee 1** recommended publication with minor changes. Two points were mathematical: the Taylor expansion used to motivate the method needs smoothness conditions, and the paper should say whether the expansion drives the method or only motivates it. The authors answered that force-continuous potentials are at least once differentiable in the parameters, and that the expansion is a motivation rather than a component of the architecture. The referee also asked how regularization strength and loss weights were chosen. The rebuttal gave the reasoning for loss weights and a scan over regularization values on MPtrj and SPICE, showing errors rise when the strength is too large or too small. After revision this referee said they were "satisfied with all the changes".

**Referee 2** called the work novel and useful, praised the benchmark scale, and listed ten requests. They wanted a check that the shared parameters alone, with task-specific ones set to zero, give a sensible model. They also asked about the curriculum order, an inconsistency between "random" and "weighted" sampling for the bridging set, and wording that blurred accuracy against the training labels with accuracy against reality. Two requests were challenges to the comparisons: ORB inference speeds looked too low, and the description of ORB's equivariance might be wrong. The authors ran the zero-parameter test on a water-dimer energy curve, which showed that regularization improves the shared curve. They reported unstable training when starting from all datasets together, and no sign of forgetting across curriculum stages, while admitting the order was not optimized. They clarified that sampling weights differ by dataset but structures within a dataset are chosen at random, with no explicit structural-distance or active-learning step. For ORB, they found that compilation and graph-construction settings had been missed, rebenchmarked, and reported speeds in line with the ORB-v3 paper. They kept their equivariance statement, backing it with a rotation test showing small energy drift in ORB. They added an explanation of the weak UMA result on one benchmark after a check of their software environment. This referee ended with "I am satisfied with the changes".

The shared theme was transparency about method choices. Both referees wanted the training and regularization choices explained rather than assumed.

## What convinced the referees, and what nearly sank the paper
The file shows no rejection risk. Both first reports already favored publication. What changed the picture was documentation. The referees' closing comments say only that they were satisfied. The points with most potential to weaken trust were the speed comparison that looked unfair to ORB and the ambiguity over how the bridging set was built. The authors repaired both with new runs or clearer text.

## Lessons for computational-chemistry and MLIP authors
- Check that baselines run with their recommended acceleration settings, as the ORB speed discrepancy showed.
- If your method rests on a mathematical argument, say whether it drives the method or only motivates it, and state its assumptions.
- Describe data-selection procedures consistently between the main text and methods, since Referee 2 caught a contradiction.
- Test claims about learned components directly, for example by switching off task-specific parameters.
- Say what "improvement" refers to: agreement with the training functional is not agreement with experiment.
- Report why you chose hyperparameters, with a scan if possible.

## Claude's reading
This is interpretation. The review appears to have gone smoothly because the paper was broad and its main claim was backed by many benchmarks, so the referees spent their effort on checking details. The strongest revisions are the ones that added a new test, namely the zero-parameter check and the rebenchmark. The wording of the accuracy caveat is probably a useful habit for any paper that trains and tests against the same reference functional.

## Caveats
One paper is not a rule. Accepted papers show only what got through review, and a transparent review file leaves out confidential comments and editors' discussions. Only two referees reviewed this paper, and both were positive from the start. The full text came from Europe PMC, but supplementary material was not read.
