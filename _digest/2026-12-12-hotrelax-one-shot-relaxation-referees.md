---
title: "Variance, universal-MLIP baselines and per-atom energies decided the HotRelax review"
description: "Referees of a one-shot crystal relaxation network asked for repeated seeds, a universal-potential comparison and per-atom energies; the added results won all three over."
date: 2026-12-12 07:28:08 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-79929-0"
source_title: "High-order tensor neural network for iteration-free structure relaxation"
source_authors: "Shaobo Yu, Haoting Zhang, Yu Han et al."
source_venue: "Nature Communications"
source_date: 2026-12-11
source_url: "https://doi.org/10.1038/s41467-026-79929-0"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-79929-0/MediaObjects/41467_2026_79929_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---
## The claim

HotRelax, a high-order tensor neural network trained only on paired unrelaxed and relaxed structures, predicts relaxed crystal structures in one forward pass, with accuracy comparable to the best earlier one-shot models and no force labels.

## What is new

The authors position HotRelax against DeepRelax, E3Relax and E3Relax-H2. Their main conceptual step is decoupling coordinates and lattice (DCL): the model predicts atomic displacement in the initial cell and a separate lattice change, instead of coupled Cartesian targets. They also describe a compact tensor backbone and lattice information injected at every message-passing layer, without the global lattice nodes of E3Relax. They benchmark on five datasets and add a DFT energy check and an OC20 workflow in which HotRelax preprocesses structures for an energy model. The paper was received on 30 June 2026 and accepted on 2 November 2026.

## The evidence stack

The paper compares structure error and match rate against earlier models on X-Mn-O, Materials Project, C2DB, a 2D-defect set and OC20. It adds DFT single-point energies on two datasets and a downstream energy-prediction test. In the review file, the revised evidence includes five-seed averages with standard deviations, a PaiNN ablation of DCL, per-atom energy distributions, and comparisons with MACE and EquiformerV2 relaxation. An uncertainty output is also tested against coordinate error.

## Referee room

**Referee 1** questioned fractional coordinates, which seem to suit only bulk crystals and are not invariant to supercell choice. The referee also saw an error tail near 10 eV/atom that would limit the method to pre-relaxation. The authors replied that fractional coordinates are an intermediate step, that the final target and evaluation stay Cartesian, and that catalyst slabs have a fixed lattice. They conceded the model is not strictly invariant to supercell redefinition and reworded the text. The tail, they said, came from plotting energy per cell. Per atom it vanishes, and 893 X-Mn-O structures got lower in energy, 94 were unchanged and 20 rose. Referee 1 accepted the answers.

**Referee 2** was the most demanding. Gains of 4–12% came from single training runs, so the referee required multiple seeds. The referee also wanted a systematic comparison with universal potentials, per-atom energies with a 50 meV/atom threshold, and discussion of a regressor averaging over competing minima. The referee also questioned whether the energy model in the OC20 pipeline was trained on cleaner inputs than it sees at inference. The authors retrained with five seeds and added E3Relax-H2. They report that HotRelax-S3 and E3Relax-H2 are "broadly comparable overall". On C2DB, HotRelax took 1.458 s per structure against 25.79 s for MACE-MP-0b, with a better match rate (85.1% against 69.6%). On OC20, EquiformerV2 was more accurate but far slower. The fraction within 50 meV/atom rose from 1.31% to 52.1% on X-Mn-O and from 79.3% to 90.1% on MP. They added uncertainty estimates with rank correlations of 0.79 to 0.89 against error, and a limitations passage. On the training-input concern, they pointed out that the reported results use held-out structures, and they softened the claim that the pipeline removes distribution shift. Referee 2 judged the response careful and the paper ready.

**Referee 3** found the method sound but asked for clearer novelty. DCL, the referee argued, is the main idea, so it should be presented first, and the authors should show whether it works with other backbones and explain the choice of HotPP and the lattice mechanism. The authors reorganized the text, added a PaiNN ablation (match rate 75.7% to 84.2%), explained that HotPP was chosen for its tensor representation and because their group developed it, and described the lattice features. Referee 3 recommended publication.

Shared concern: Referees 1 and 2 both questioned how far the claims reach, on invariance, the energy tail and superiority over earlier models, and Referee 3 asked for sharper novelty claims.

## What convinced the referees, and what nearly sank the paper

Referee 1 wrote that the points were "satisfactorily addressed". Referee 2 said the authors made "a very careful attempt" at all critiques. Referee 3 said the main comments were well addressed and cited the extra analyses. Referee 2's first report said the work might be better suited to a more specialized journal if the key concerns were not resolved.

## Lessons for computational-chemistry and MLIP authors

- Report repeated runs with spread when gains are a few percent; the authors' own seed study changed their wording from superiority to parity.
- Compare with a pretrained universal potential on accuracy and wall time, not one example.
- State energies per atom with a chemically meaningful threshold.
- Define metric conventions, since coordinate error with and without periodic alignment differed between papers.
- Say what the model cannot guarantee, such as basin matching or supercell invariance, and offer an uncertainty signal.
- Separate the main idea from architecture choices and test it in a second backbone.

## Claude's reading

This is interpretation. The tempered claims and added baselines look like what moved Referee 2, whose first report was the most conditional. The authors did not concede on everything: they kept the training-input design and argued that held-out evaluation answers the concern. Referee 2 still accepted.

## Caveats

One paper is not a rule. Accepted papers show only what got through review. The file leaves out confidential comments and editors' discussions. Full text was read from the published PDF, but the supplementary information was not.
