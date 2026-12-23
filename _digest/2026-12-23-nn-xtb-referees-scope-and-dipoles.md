---
title: "Scope limits and a dipole test shaped the review of a neural-network xTB"
description: "Referees liked NN-xTB's accuracy but one demanded dipoles, geometries, ions and scope limits; the authors added tests, a fallback rule and a substitute for S30-L."
date: 2026-12-23 07:40:00 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-73184-z"
source_title: "NN-xTB: density functional accuracy at semi empirical speed with neural network extended tight binding"
source_authors: "Y. Xia, A. Thie, J. Soon et al."
source_venue: "Nature Communications"
source_date: 2026-05-20
source_url: "https://doi.org/10.1038/s41467-026-73184-z"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-73184-z/MediaObjects/41467_2026_73184_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---

## The claim
Letting a neural network make bounded, environment-dependent shifts to a few GFN2-xTB Hamiltonian parameters brings density-functional accuracy at near tight-binding cost, for example cutting the GMTKN55 weighted mean absolute error from 25.0 to 3.78 kcal/mol.

## What is new
The authors position the method against Δ-correction schemes, which add a learned term to the energy. NN-xTB instead corrects the Hamiltonian parameters and keeps the self-consistent solution, charge and spin treatment, and long-range physics. The abstract also states that vibrational frequency errors fall from 200.6 to 12.7 cm⁻¹ with runtime up by less than 20%.

## The evidence stack
According to the abstract, the benchmarks span main-group thermochemistry, noncovalent interactions, molecular forces, vibrational spectra and supramolecular complexes. Force errors are lowest on eight of ten rMD17 molecules and 10–40% better than leading machine-learned potentials. The paper also trains a general model and molecule-specific models, and tests charged systems. The full text could not be read for this post, so the details below come from the abstract and the peer review file.

## Referee room
**Referee 1** was positive from the start. They praised the motivation, the "scale and thoroughness" of the evaluation and the bounded-correction design, and noted results that in places beat the best neural-network potentials. Their only request was to cite earlier Hamiltonian-learning work, which the authors added. In round two they said the comments were adequately addressed.

**Referee 2** liked the idea but said the "first and most obvious loss is generality": xTB covers most of the periodic table, while NN-xTB is limited to trained main-group elements. Their recommendation depended on six checks and one wording fix.

- *Dipole moments.* The authors added a benchmark in the supplement. The base model, never trained on dipoles, had a mean error of 0.61 D against 0.45 D for GFN2-xTB. A variant calibrated with a dipole loss reached 0.33 D against 0.41 D, without degrading forces, GMTKN55 energies or frequencies "beyond statistical noise".
- *S30-L complexes.* The authors declined, arguing that S30-L uses free energies that mix electronic, thermal and solvation effects. They offered the gas-phase L7 set instead: 1.82 kcal/mol against 2.83 for GFN2-xTB.
- *DES15K ionic interactions.* They added part of DES15K to the training set and report a test error of 0.36 kcal/mol against 1.63 for GFN2-xTB, and updated the GMTKN55 score.
- *Geometries.* On W4-11-GEOM, RMSD fell from 0.022 to 0.009 Å, with similar convergence steps.
- *H₂ and H₂⁺.* H₂ dissociation was added, with the equilibrium distance moving from 0.78 to 0.74 Å. For open-shell H₂⁺ the authors said the model falls back to GFN2-xTB and lies outside the validated domain.
- *Untrained elements.* The authors said that setting the correction to zero recovers GFN2-xTB exactly, and added a "Scope and extensibility" passage plus an element note in the abstract.
- *Language.* Phrases such as "source of truth" were replaced with operator-level descriptions.

In the second round Referee 2 said they were happy with the answers, recommended publication and asked for one citation fix in a table caption. The file does not show whether they accepted the L7 substitute for S30-L specifically, and open-shell cases remain outside the method.

Referee 1 praised the breadth of the evaluation, while Referee 2 asked for properties beyond forces, energies and frequencies.

## What convinced the referees, and what nearly sank the paper
Referee 2's closing words say the revision "better demonstrates the robustness" of the method. The file shows no outright rejection risk: Referee 1 was favorable at once, and Referee 2 praised the idea but made their recommendation depend on the added tests. The sharpest threat was the claim of "DFT-level accuracy" while properties such as dipoles and ions were untested, and the generality concern. Disclosing that the base model's dipoles were worse than GFN2-xTB's, and stating the zero-correction fallback, defused both.

## Lessons for computational-chemistry and MLIP authors
- Test properties your model was not trained on, such as dipoles and geometries, and report them even when they are worse than the baseline.
- State the validated domain, including elements, charge and spin states, in the abstract, and say what happens outside it.
- If a requested benchmark mixes effects, as S30-L does, explain why and offer a clean alternative rather than silence.
- Stress-test sparse regimes, such as ions, with dedicated data before claiming robustness.
- Cite earlier work on the same idea, here Hamiltonian learning, to place the contribution.

## Claude's reading
This is interpretation. The review looks like a case where a method's framing, "density-functional accuracy", invited a request for the full set of properties a semiempirical method is expected to handle. The zero-correction fallback turned a generality objection into a scope statement. Reporting the worse base dipoles probably helped credibility, but the file does not say so.

## Caveats
One paper is not a rule, and accepted papers only show what got through review. The referee file leaves out confidential comments and editors' discussions. The numbers for the added tests come from the authors' rebuttal, and the full text was unavailable here, so the final manuscript may differ in detail.
