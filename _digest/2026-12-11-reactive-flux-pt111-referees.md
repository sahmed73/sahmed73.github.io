---
title: "A rate-constant formula, not the neural potential, held a surface-reaction paper in review for seven rounds"
description: "A neural-network potential and metadynamics paper on CO oxidation on Pt(111) cleared review only after authors cut a disputed bimolecular rate derivation."
date: 2026-12-11 07:30:00 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-77226-4"
source_title: "First principles reactive flux theory for surface reactions revealing multiple channels and recrossing dynamics"
source_authors: "Chen Li, Xiongzhi Zeng, Yongle Li et al."
source_venue: "Nature Communications"
source_date: 2026-09-16
source_url: "https://doi.org/10.1038/s41467-026-77226-4"
topic: md
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-77226-4/MediaObjects/41467_2026_77226_MOESM6_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 7
---
## The claim
Combining well-tempered metadynamics with reactive flux theory on a neural-network potential gives first-principles rate coefficients for CO oxidation and CO desorption on Pt(111) that sit within a factor of about 4–5 of experiment for oxidation, while the paper's harmonic transition state theory is two orders of magnitude above the hindered-translator variant and, for desorption, two orders above experiment.

## What is new
The authors position the work against earlier reactive-flux calculations on surfaces, which used one reaction coordinate and umbrella sampling. Here three collective variables (two C–O distances and the carbon height) let oxidation and its competing desorption channel be sampled together. The potential is an embedded atom neural network fitted to DFT data for a 3×3 slab with 63 moving degrees of freedom. The paper was received in February 2025 and accepted in August 2026.

## The evidence stack
The network potential is checked against DFT stationary points (a 0.95 eV oxidation barrier and a 1.42 eV CO adsorption energy). Rates come from three independent metadynamics runs per temperature, reported as mean and standard deviation, and are compared with published velocity-resolved experiments. Transmission coefficients settle near 0.82 for oxidation and 0.3 for desorption. A committor analysis, added in review, tests the dividing surfaces. The paper says the oxidation rates stay 4–5 times above experiment, and that its desorption model is less reliable.

## Referee room
The file shows five referee slots over seven versions of comments.

**Referee 1** doubted that the agreement validated the method, because a barrier about 0.1 eV lower than a previous value could make harmonic theory match experiment too. The authors added a table of barriers from other functionals (0.74 to 1.16 eV), admitted the match owes something to the barrier, and rewrote their conclusions. The referee then recommended publication.

**Referee 2** is a co-reviewer under a peer-review training scheme and left no comments.

**Referee 3** raised the most. Early points covered the harmonic-theory wording, the permutation symmetry of the oxygen distances, and how starting structures for the desorption transmission coefficient were sampled. The authors rewrote the wording, showed a two-dimensional free-energy map, and explained that CO₂ bias was removed in post-processing. The referee accepted these. A different point never settled: the prefactor for bimolecular rates, where the authors used a spherical-shell volume tied to the reaction coordinate. The referee argued it lacked a rigorous basis and that a different coordinate scale would give different rates. Five rounds followed, with long derivations from both sides. At the end the referee wrote that dropping the disputed lines would make the paper "fine and ready to be published".

**Referee 4** asked about training-data coverage, uncertainty, committor probabilities and the title's "multiple channels". The authors added a data-coverage figure, error bars and a committor analysis, and kept the title. The referee then supported publication.

**Referee 5** joined at version 4 and recommended publication after minor edits, such as defining the transmission coefficient at first use.

Shared concerns were that the agreement with experiment could not separate potential errors from rate-theory errors, and that rate uncertainties and dividing-surface quality needed to be shown.

## What convinced the referees, and what nearly sank the paper
Referee 1 said the authors had "carefully answered all of my previous questions". Referee 4 said the concerns were "properly" addressed. These moves were the new tables, error bars and committor plots.

The paper nearly stalled on one derivation. Referee 3 called the volume expression "only approximate" and argued the authors could use the exact form. The authors responded by deleting the disputed lines from the main text and supplement. The file contains no later report from this referee, so it does not show their reaction to the deletion.

## Lessons for computational-chemistry and MLIP authors
- Report uncertainty on rates early. Referees 3 and 4 both asked for it, and three independent runs answered them.
- Separate potential error from theory error. Referee 1 showed a barrier shift of about 0.1 eV could mask the difference between rate theories.
- Test dividing surfaces or coordinates with a committor check, and say plainly when one is imperfect, as the authors did for desorption.
- Show where training data sit in configuration space and how active learning chose them, as Referee 4 asked.
- Cite a derivation or drop it. A formula without rigorous support, kept as a convenience, cost this paper several rounds.
- Fix naming and definitions (collective variables, symbols, first-use terms) before submission.

## Claude's reading
This is interpretation, not the referees' stated reasons. The neural potential drew few objections; the dispute was about theory presentation. The authors won most points by adding evidence, but on the volume term, deletion ended the standoff. A lesson is that an optional, non-essential derivation can become the price of acceptance.

## Caveats
One paper is not a rule. Accepted papers only show what got through review, and the referee file leaves out confidential comments and editors' discussions. Attached referee PDFs and the figures the authors describe were not available to read. The paper text came from the open-access version in Europe PMC.
