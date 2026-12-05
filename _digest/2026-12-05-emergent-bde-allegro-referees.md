---
title: "Standard benchmarks and a second model decided review of an emergent-BDE paper"
description: "An Allegro potential's edge energies track bond-dissociation energies; referees asked for standard errors, MD stability and robustness checks, and both signed off after one revision."
date: 2026-12-05 07:24:19 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-74919-8"
source_title: "Chemical intuition on bond-dissociation energies as an emergent ability of universal machine-learning interatomic potentials"
source_authors: "Shinnosuke Hattori, Kohei Shimamura, Ken-ichi Nomura et al."
source_venue: "Nature Communications"
source_date: 2026-07-02
source_url: "https://doi.org/10.1038/s41467-026-74919-8"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-74919-8/MediaObjects/41467_2026_74919_MOESM7_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---
## The claim

An E(3)-equivariant Allegro potential trained only on total energies and forces, with no bond labels, learns per-bond energies that match literature bond-dissociation energies (BDEs) by bond type and bond order.

## What is new

The authors build an edge-wise decomposition (E3D) in which the total energy is a sum of per-edge terms. The paper's introduction frames the aim as interpretation: does a model trained at scale hold chemical concepts, and can that explain why reaction-energy errors keep falling with more data while activation-energy errors plateau at about 10^5 structures? The authors cite an earlier MACE study that learned an aliphatic C–H BDE from near-equilibrium data, and say theirs covers many bond types and orders.

## The evidence stack

Models were trained on SPICE2 and on MatPES, and tested on the Transition1x set. Learned symmetric bond energies are compared with reference BDEs by bond type, and the paper says the average values agree quantitatively. The distribution's mean error against references saturates beyond roughly 10^5 to 10^6 training structures, and a 2D entropy metric falls as data grows. A hybrid SPICE2 plus MatPES set cut activation-energy error from 0.58 to 0.44 eV at tensor size 128. The authors state that the emergent BDEs differ from literature by about 0.3 eV, against 0.022 eV for a supervised model, BonDNet.

## Referee room

**Referee 1** wanted the basics a potential paper normally shows. Energy and force errors and MD stability tests were absent, so the models could not be placed against the state of the art. This referee also asked whether another architecture such as MACE would behave the same way, and whether different seeds or hyperparameters would change the conclusions. They called the claim that bond order emerged from total energy alone misleading, since forces were in the loss and forces encode local curvature. They also asked what share of transition-state structures the data held, to judge the "scaling wall", and why a convergence range was chosen. The authors added energy and force errors (2.3 meV/atom and 23.9 meV/Å on full SPICE2) and NPT stability runs for silicon and aspirin. They analysed a separately trained public Allegro model with different cutoff, depth and data, and reported the same bond-type and bond-order pattern. They stated that SPICE2 holds no transition-state geometries, defined convergence through the entropy slope, and corrected an exponent in the text. Referee 1 was then fully satisfied.

**Referee 2** asked why the 0.3 eV error is so far from supervised BDE models, wanted the loss function and training details, and asked whether the effect is unique to E3D or holds out of distribution. The authors answered that the gap reflects the lack of supervision, added the loss, settings and a schematic to the supplement, and pointed to the activation-energy test as an out-of-distribution check. The referee accepted the revision without further comment. A third report, from an early-career co-reviewer, carries no comments in the file.

Shared concerns: both referees asked what the models do on standard measures and whether the effect survives a change of model or data.

## What convinced the referees, and what nearly sank the paper

Referee 1 said the authors' answers left the work "significantly strengthened" and recommended publication. Referee 2 wrote that the revised version was well qualified for publication. The file records no further reasons. What put the paper at risk, by the referees' own wording, was missing standard benchmarks, an untested single architecture and training run, and a headline claim they read as overstated. Referee 2's question on accuracy was answered by acknowledging the gap, not closing it.

## Lessons for computational-chemistry and MLIP authors

- Report energy and force errors and a short MD stability test even when the paper is about interpretation; Referee 1 opened with their absence.
- Show that a finding survives a second trained model; the public Allegro check answered the seed and hyperparameter concern.
- Describe supervision exactly: forces were in the loss, so the claim of training "solely on the total system energy" drew an objection.
- Give the criterion behind any convergence claim, such as the entropy-slope rule here.
- State the accuracy gap to specialised models instead of leaving referees to find it.
- Say what the training data lacks, here transition states, before presenting a scaling wall.

## Claude's reading

This is interpretation, not the referees' stated view. The revision turned a striking observation into one with controls: a second model, standard errors, stability runs and explicit definitions. The headline sentence about "total system energy" still appears in the published text that was available, so the wording dispute may have been settled by the new explanation of BDE as a thermodynamic quantity, not by rewording. The unresolved items, namely the 0.3 eV gap and why hybrid data helps, are both labelled open by the authors.

## Caveats

One paper is not a rule. Accepted papers only show what got through review, and the referee file leaves out confidential comments and editors' discussions. Version 0 carried a different title. The full text was read through Europe PMC, and figures and the supplement were not inspected beyond what the referee file reproduces.
