---
title: "Referees held a polarizable universal potential to its claims: scaling, baselines and long-range physics"
description: "Referee reports on a foundation potential with polarizable charge equilibration show how a wrong scaling claim, thin baselines and untested long-range physics shaped four rounds of review."
date: 2026-12-31 07:34:50 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-025-65496-3"
source_title: "A foundation machine learning potential with polarizable long-range interactions for materials modelling"
source_authors: "Rongzhi Gao, ChiYung Yam, Jianjun Mao et al."
source_venue: "Nature Communications"
source_date: 2025-11-25
source_url: "https://doi.org/10.1038/s41467-025-65496-3"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-65496-3/MediaObjects/41467_2025_65496_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 4
---
## The claim
An equivariant graph neural network potential combined with an explicit polarizable charge-equilibration (PQEq) electrostatic term and a D3 dispersion correction can serve as a universal potential for the periodic table up to Pu, capturing long-range interactions and field response at modest cost.

## What is new
The authors position the work against charge-equilibration (QEq) and fourth-generation neural network potentials, which use point or Gaussian charges, and against SpookyNet, which also keeps point-like charges. Their change is a core-shell PQEq scheme whose electrostatic energy is fitted directly, so no partial charges are trained. The paper was received on 2024-12-29 and accepted on 2025-10-15.

## The evidence stack
Bespoke models were tested on charged-state datasets (clusters, Au2 on MgO, benzotriazole on Cu) against 4G-HDNNP and a NequIP baseline. A universal model trained on MPtrj was then applied to bulk moduli, Li diffusion in garnet LLZO, BaTiO3 phase transitions and lithium–electrolyte interface reactions. The reports and rebuttals add ablations without long-range terms, comparisons with CHGNet and MACE-MP-0, field-response tests and fine-tuning.

## Referee room
**Referee 1** (an attached report) was constructive. The referee noted that a six-layer network has a receptive field far beyond 5 Å, asked for GNN-only and ablation baselines, asked what the charges mean, and asked for the universal model without long-range terms on every application. The authors added a GNN-only column to the charged-state table and showed lower bulk-modulus R² without the long-range term (0.86 to 0.89 against 0.93 to 0.94). The referee's remaining demand was a dimer plot out to 12 Å, and the referee was not persuaded that other publications doing the same justified stopping at 5 Å. The authors extended the plot to 12 Å.

**Referee 2** began by suggesting rejection, saying the work combined existing pieces and that benchmarking against current universal models was missing. The authors added CHGNet and MACE-MP-0 on the MatterSim test sets, with lower force errors. In round two the referee doubted MACE-MP-0 errors that were far larger than elsewhere, and asked whether forces had been checked by finite differences. The authors showed a Hellmann-Feynman-like term vanishes, added finite-difference agreement, and said they had found a mismatch in how the force and stress errors were defined and recomputed all models. The referee also challenged the claim that QEq cannot respond to a field, since the test field was perpendicular to the dipole. By round three the referee judged the manuscript publishable.

**Referee 3** doubted the universal label and the linear-scaling claim, and pointed out that the Poisson problem cannot scale linearly. The authors conceded that matrix inversion makes scaling cubic and re-plotted larger systems. The referee also questioned the BaTiO3 supercell comparison (10×10×10 against 4×4×4), the lithium thiophosphate case, thermostat choice, fine-tuning, and code that omitted the core model. In round two the referee asked whether the model had learned long-range physics or only gained expressivity, and rejected skipping the Ko et al. tests. The authors fine-tuned on a 20% subset: their model separated two charged NaCl clusters, while fine-tuned CHGNet and MACE-MP-0 gave one averaged surface. Round three asked for a log-log decay plot; the authors extended it beyond 16 Å. In round four Referee 3 supported publication.

**Shared concerns.** All three referees pressed on baselines and on whether long-range physics was truly shown. Referees 2 and 3 each doubted the linear-scaling claim, and Referees 1 and 3 each asked whether the long-range term, rather than extra model capacity, explained the gains.

## What convinced the referees, and what nearly sank the paper
Referee 2's opening line shows the risk: the report said the work "should be very heavily revised" and suggested rejection. The weak points were missing comparisons, the incorrect linear-scaling claim and bespoke-only testing of a universal model. Referee 3 later said the manuscript had "improved substantially" and that the results looked mostly solid, pointing to the added benchmarks, a table of baselines and the fine-tuning and decay tests.

## Lessons for computational-chemistry and MLIP authors
- Measure scaling instead of inferring it from a plot, and state the true cost (cubic here) before a referee does.
- Test a universal claim on the universal model itself; results for bespoke models do not show universality.
- Report ablations that isolate the new term, such as the same network without long-range physics, on the applications and not only on test errors.
- Use equal system sizes, or show them in the table, when comparing transition temperatures or other size-dependent results.
- Show forces checked by finite differences when they pass through a self-consistent solve.
- Plot extended-range curves and decay exponents, because a figure cut at the cutoff invites doubt.
- Release the core model with the submission.

## Claude's reading
This section is interpretation. The review was driven less by the electrostatic method than by how far the evidence matched the labels universal, foundation and linear. Most fixes were extra tests and corrected wording, not a new model. The rebuttal's comparison with MACE-MP-0 was the point where a referee questioned the numbers rather than the idea, which suggests a baseline run by the authors needs its script shared. The universality argument ended up resting on fine-tuning and field-response tests, which are cheaper to run than recomputing reference data.

## Caveats
One paper is not a rule. Accepted papers show only what got through review, and the file leaves out confidential comments and editors' discussions. Referee 1's report was an attached PDF and was read through the file's reproduction. The paper's full text was read for dates and framing; the supplementary figures were not seen, so statements about them rest on the authors' descriptions in the rebuttals.
