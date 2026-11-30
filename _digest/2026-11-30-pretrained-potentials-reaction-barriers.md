---
title: "Best pretrained potential gets 96% of CHNO reaction barriers within 1 kcal/mol"
description: "A test on 9,017 reaction pathways shows molecular-trained foundation potentials are accurate, but errors grow at transition states and most underestimate hard barriers."
date: 2026-11-30 07:16:00 -0800
slot: paper
source_id: "doi:10.26434/chemrxiv.15012574"
source_title: "Accuracy and Limits of Pretrained Interatomic Potentials Across Molecular Reaction Pathways"
source_authors: "Austin Ellis, Ryan Morelock, Soumendu Bagchi et al."
source_venue: "ChemRxiv preprint"
source_date: 2026-11-23
source_url: "https://doi.org/10.26434/chemrxiv.15012574"
---

## What's new

Pretrained machine-learning interatomic potentials are increasingly used to search for reaction pathways. The authors point out that common reactive test sets share structures with the training data of several of these models, so reported accuracy may be flattering.

To test the models on unseen data, they used DORTS-9K, a separately generated dataset of 9,017 gas-phase reaction pathways. They compared energies and forces from fifteen pretrained models against DFT single-point values at fixed geometries derived from GFN2-xTB. For reactions containing only carbon, hydrogen, nitrogen and oxygen (CHNO), they extended the comparison to seventeen models.

Models trained on molecular data were the most accurate. The best, UMA-M OMol, had a median force error of 0.018 eV/Å and reproduced 96% of the 3,713 CHNO barriers within 1 kcal/mol. Force errors rose from the reaction endpoints to the transition-state anchors for all molecular models, nearly doubling for UMA-M OMol.

Among the 38 CHNO reactions with the largest UMA-M OMol barrier errors, all models except AIMNet2 and AIMNet2-RXN underestimated the DFT barriers, by 6.5% to 85.2% depending on model and reaction. These included hydrogen transfers involving nitrous acid and an azide/isocyanate template.

## Why it matters

Reaction barriers decide rates, so a potential that is accurate near equilibrium but too low at transition states can make reactions look easier than they are. For anyone using foundation potentials for reactive simulation or mechanism screening, the results give a concrete picture of where they can be trusted and where a DFT check is still needed. They also support choosing a model trained on molecular data over a general one for molecular reactions.

## Caveats

This is a preprint and has not been peer reviewed. The comparison uses single-point DFT calculations at fixed GFN2-xTB-derived geometries, not full reaction-path optimization with each model. All reactions are gas-phase, and the barrier statistics cover only the CHNO subset. The systematic underestimation was reported for the 38 worst-case reactions, not for the whole dataset. This summary is based on the abstract.
