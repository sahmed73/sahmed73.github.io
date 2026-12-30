---
title: "A cheap pair potential found 2D candidates; phonon checks made reviewers accept them"
description: "Referee reports on a screen of non-van der Waals 2D materials show the initial stability evidence was too thin, and that systematic phonons and relaxation analysis settled the review."
date: 2026-12-30 07:20:24 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-76806-8"
source_title: "High-Throughput Prediction of Exfoliable Non-van der Waals Materials from a Universal Potential"
source_authors: "Tom Barnowsky, Carsten Timm, Rico Friedrich"
source_venue: "Nature Communications"
source_date: 2026-08-25
source_url: "https://doi.org/10.1038/s41467-026-76806-8"
topic: other
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-76806-8/MediaObjects/41467_2026_76806_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---
## The claim
A fitted pairwise "exfoliation and cleavage potential" (XCP) can find cleavable surfaces in experimentally known bulk crystals, and density functional theory (DFT) on the best of them yields 2,531 likely exfoliable non-van der Waals (non-vdW) two-dimensional candidates, most of them dynamically and thermodynamically stable.

## What is new
Existing descriptors were built for layered vdW crystals. The authors present XCP, a sum of Morse and Yukawa terms fitted per element pair, as a cheap way to rank bond strengths in any bulk structure. Two search schemes sit on top of it: HKLSEARCH for planar cuts and BONDDEL for corrugated ones. An exfoliability ratio R flags strongly anisotropic bonding. Earlier work had targeted single material families, so the novelty is breadth, a screen of 44,030 cleavable surfaces (final abstract count) drawn from a database of experimentally observed crystals. The final text acknowledges earlier bonding-network work for finding cleavage planes and adds that XCP also ranks bond strengths.

## The evidence stack
From the abstract and the referee file: XCP is fitted to energies and forces of known bulk crystals, then used to screen. DFT relaxations and exfoliation energies follow for candidates with R above 1.5. The authors added, during review, phonon spectra for all candidates using a foundation MLIP (mace-mh-1), with SevenNet-omni as a consistency check. A structure counts as unstable if its largest imaginary frequency exceeds 0.1 THz. By that criterion 64.4% of candidates are stable. The authors set this against near-100% for vdW 2D materials and 28.4% reported for a database of mostly generated structures. The MLIP re-relaxed structure matched the DFT one closely enough for 64.9% of candidates, and only those enter the statistic. The full text was not readable in this run, so the dates and other main-text details rest on the abstract and the referee file.

## Referee room
**Referee 1** was the harshest. They saw the idea of cleavage prediction as explored before and found the revised framing, a new class of 2D materials, more compelling. But stability had been shown for only six systems by molecular dynamics, which they judged insufficient for more than 2,000 candidates. They asked for phonons, preferably a convex-hull analysis, and a quantitative look at how layers relax. They also raised monolayer versus few-layer stability, passivation in liquid exfoliation, and Wulff shapes. The authors retitled the work, added the earlier approach to the discussion, ran phonons on all candidates, and plotted thickness and area changes after relaxation. They gave examples such as MgSiO3 (15% area increase, 30% thinner) and K2O (23% thicker, 18% less area). They added Wulff shapes for the six showcased systems and noted that surface passivation is expected. This referee does not appear in the second round of the file, so their final view is not recorded there.

**Referee 2** saw an interesting idea but disputed that it identifies known 2D materials. Only 6 of 29 experimentally exfoliated non-vdW materials pass R above 1.5, and hematene and silicene do not. The authors replied that experimentally tested materials were mostly picked by trial and error, so low R is expected, and that 1.5 is a conservative cutoff for model reliability. In round two, this referee found the explanation "reasonable", asked only to see R values in the main text, and recommended publication once they were added (1.06 and 1.13). They also asked why phonons were missing and whether a surface energy suffices as a growth descriptor. The authors added phonons and limited their claim to exfoliability and equilibrium shapes.

**Referee 3** was positive but asked about transferability. An element-wise pair potential averages over chemical environments. The loss function was not balanced across pair types. PBE can overestimate bond lengths and underweight weak bonds. They also asked how many layers were unique, how many candidates overlapped other databases, and why Bi and Sb were found only by BONDDEL. The authors added a quantitative environment analysis, stated that unbalanced training favours common chemistries, and argued that consistent PBE use largely cancels the error. This referee wrote that the concerns were cleared.

Shared concerns: stability evidence beyond a few cases (Referees 1 and 2), and how far a simple potential can be trusted (Referees 2 and 3).

## What convinced the referees, and what nearly sank the paper
Referee 2 wrote that the revision was "convincingly" improved, citing the phonon calculations and the relaxation discussion. Referee 3 said the concerns had been cleared. What put the paper at risk was Referee 1's recommendation against publication at the first round, resting on stability evidence for six systems and on novelty against earlier cleavage work.

## Lessons for computational-chemistry and MLIP authors
1. Validate a large candidate list systematically, not with a showcase. Referee 1 objected that six systems cannot support over 2,000.
2. Use a screening model with an honest cutoff. The R above 1.5 threshold answered Referee 2's apparent contradiction with experiment.
3. State the limits of a simple model. Admitting that XCP averages environments and is not for molecular dynamics met Referee 3's objections.
4. Report failure rates. Showing only 64.4% were stable, and trimming the showcase after some failed, made the claim credible.
5. Position against prior work in the text. The retitling and added citations answered Referee 1's novelty concern.
6. Pre-empt reference-level objections. Say how PBE bias enters the fit and the energies.

## Claude's reading
This is interpretation. A foundation MLIP did the unglamorous validation work that a cheap screening potential could not. The review seems to have turned on whether the stability claim matched the scale of the candidate list, more than on the potential itself. Using one MLIP with a second as a check, and counting only structures where it agreed with DFT, looks like a pragmatic way to make a high-throughput claim defensible.

## Caveats
One paper is not a rule, and accepted papers only show what got through review. The referee file leaves out confidential comments and editors' discussions. Referee 1's second-round view is not in it. The main text could not be read in this run, so the summary of the paper rests on the abstract and the authors' quoted rebuttal passages.
