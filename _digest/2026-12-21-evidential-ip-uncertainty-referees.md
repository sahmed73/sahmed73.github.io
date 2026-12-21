---
title: "Timing comparisons and missing recent baselines shaped review of evidential MLIP uncertainty"
description: "Referee reports on a single-model uncertainty method for interatomic potentials focused on newer baselines, unfair cost comparisons and active-learning evidence."
date: 2026-12-21 07:55:10 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-025-67663-y"
source_title: "Evidential deep learning for interatomic potentials"
source_authors: "Han Xu, Taoyong Cui, Chenyu Tang et al."
source_venue: "Nature Communications"
source_date: 2025-12-20
source_url: "https://doi.org/10.1038/s41467-025-67663-y"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-67663-y/MediaObjects/41467_2025_67663_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---
## The claim
An evidential interatomic potential (eIP) gives per-component force uncertainties from one model and one forward pass, with little extra cost and no loss of accuracy compared with other uncertainty methods.

## What is new
The authors say earlier attempts to combine evidential deep learning with interatomic potentials performed unsatisfactorily and may have used poor architecture design. Their design predicts uncertainty per atom through forces, gives one value per Cartesian force component, and uses Bayesian quantile regression instead of a Gaussian assumption. They position it against ensembles, dropout, Gaussian mixture models, mean-variance estimation and shallow ensembles.

## The evidence stack
Tests used the ISO17 molecular set with 1%, 5%, 30% and 100% of the training data, and a silica glass set. On ISO17 in-distribution tests, Spearman correlations of 0.74 to 0.86 and ROC-AUC values of 0.86 to 0.93 are reported. On silica, the paper reports that eIP matches or beats the ensemble on ROC-AUC at near single-model cost. Applications cover active learning on water with uncertainty-driven dynamics, and a universal potential trained on MPtrj (Spearman 0.76, ROC-AUC 0.914) used on LiFePO4 and PDMS. Error bars come from five independent runs.

## Referee room
**Referee 1** called the work a meaningful contribution but asked for comparison with newer single-model methods (LTAU, prediction rigidity, shallow ensembles) and a test on architectures beyond PaiNN. The referee also felt the active-learning section was disconnected from the core claim, and found several timing statements misleading. The authors discussed the newer methods, added a shallow-ensemble comparison, and applied eIP to TorchMD-Net and AlphaNet on the silica data. They also admitted an error: expectation-maximization time had been counted as GMM inference time, and they corrected the figure. They declined to compare UQ methods inside a full active-learning loop, saying results there depend heavily on data splits and MD randomness. They also fixed an equation typo that Referee 1 had spotted. Referee 1 recommended publication in the second round.

**Referee 2** asked for discussion of aleatoric uncertainty in foundation-model datasets such as MPtrj, a demonstration that the evidence regularizer reduces overconfidence, and more detail on the silica dataset and the water force field. The authors added a regularization-weight ablation using a miscalibration measure, a dataset description, and named SPC/E. Referee 2 found the article ready, though the code comment asked for a more detailed README.

**Referee 3** was positive but suggested the topic might be too niche for the journal, a decision left to the editor. Their one real objection was that the ensemble was shown as four times more expensive, arguing that multi-GPU training and shared computation make that overstated. The authors agreed it was an oversimplification and revised the text. The referee also asked whether aleatoric uncertainty tracks label noise. The authors could not run the ideal test on a 699-atom dataset, used a proxy of low-accuracy labels, and reported a surprising result that they hypothesized came from regularization. Referee 3 had no further objections.

Across reports, shared concerns were fair cost comparisons, clarity of the active-learning demonstration, and incomplete positioning against recent methods.

## What convinced the referees, and what nearly sank the paper
All three referees ended with approval of the revision: one recommended publication in its current form, one found the article ready, and one had no objections. The file does not state why each changed view beyond thanks for the added experiments and responses. Risks visible in the file are the niche-audience comment from Referee 3, the benchmark limited to earlier work, the unfavorable timing framing, and an inconsistency between main-text and SI equations that the authors had to correct.

## Lessons for computational-chemistry and MLIP authors
- Report cost comparisons with the baseline's realistic implementation, since Referee 3 challenged the four-times-ensemble claim.
- Check that timing components sit in the right column; counting EM time as GMM inference drew a correction.
- Test a new method on more than one architecture when claiming generality.
- Cite and compare against the newest methods, or explain why not.
- Keep main-text and SI equations consistent.
- Say plainly when a diagnostic, such as entropy from short trajectories, is approximate.

## Claude's reading
This is interpretation, not the referees' stated view. The authors answered most requests with added experiments, and their refusal to run a cross-method active-learning study did not draw further objection. The aleatoric-noise experiment is the least settled result, since the authors themselves note its surprising outcome and limited validation.

## Caveats
One paper is not a rule, and accepted papers only show what got through review. The referee file leaves out confidential comments and editors' discussions. Received and accepted dates were not available in the text I could read, so timing is not discussed. Full text was read through Europe PMC.
