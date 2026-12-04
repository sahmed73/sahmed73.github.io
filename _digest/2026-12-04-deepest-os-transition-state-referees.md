---
title: "A transition-state potential passed review after removing unfair comparisons and adding experiments"
description: "DeePEST-OS reviewers challenged unfair speed and baseline comparisons and asked for experimental grounding; the authors cut claims and added out-of-distribution tests."
date: 2026-12-04 07:30:00 -0800
slot: dissection
reading_time: 5
source_id: "doi:10.1038/s41467-026-72945-0"
source_title: "Reactive machine learning potential for accelerating transition state search in organic synthesis"
source_authors: "Kaipai Ren, Kun Tang, Yujing Zhao et al."
source_venue: "Nature Communications"
source_date: 2026-05-08
source_url: "https://doi.org/10.1038/s41467-026-72945-0"
topic: mlip
referee_file: "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-72945-0/MediaObjects/41467_2026_72945_MOESM2_ESM.pdf"
referee_license: "CC BY 4.0"
review_rounds: 2
---

## The claim

DeePEST-OS, a MACE potential trained to correct GFN2-xTB toward DFT, optimizes organic transition states in seconds, with a 0.60 kcal/mol mean barrier error on 1,000 unseen reactions across ten elements.

## What is new

The authors position the work against two groups. React-OT and similar models cover only C, H, N and O at a lower DFT level. Earlier MACE barrier work used a narrow reaction set. They offer a dataset, DORTS, of 74,837 reactions built from 255 textbook templates, with xTB sampling along reaction paths and DFT labels (omega-B97M-V/def2-TZVP) on a 9,017-reaction subset. The model adds a delta-learning layer on top of xTB.

## The evidence stack

On 1,000 held-out reactions, delta-learning cut the geometry error from 0.19 to 0.12 Å and the barrier error from 0.93 to 0.60 kcal/mol compared with plain MACE. A distance-based applicability cutoff and a test on Transition1x (3.80 kcal/mol barrier error) probe transfer. A Zatosetron synthesis gives a 1.18 kcal/mol Gibbs-barrier error against DFT. A Diels-Alder set of 11 reactants gives R² of 0.76 against measured diastereomeric excess, against 0.82 for DFT. All errors are relative to DFT, not experiment.

## Referee room

Two rounds, three referees; Referee 2 was a co-reviewer with no listed comments.

**Referee 1** liked the new elements and the delta-learning idea. The concerns were the dependence on xTB (poor for metals, cubic scaling), an unfair comparison with React-OT, and a loose timing story. They also asked why barrier errors looked lower than a published model at similar geometry error. The authors dropped the React-OT comparison from one figure, reran both models on the same GPU, added scaling tests and a discussion of xTB limits, and compared error against geometry deviation. In round two Referee 1 said all points were addressed.

**Referee 3** called the conclusions supported but pressed on novelty, hype, and what "accuracy" means when the target is DFT. This referee called the fit unsurprising "given that it's a 'delta-ML' model". Further asks: reaction types listed, random-subset coverage checked, transferability quantified, vibrational and free-energy effects, and one experiment-facing test. The authors added a template table, a coverage plot, the applicability cutoff, the Transition1x test, Gibbs energies and the Diels-Alder set. They also corrected the template count from 294 to 255. Round two: "no further major comments", with minor requests for axis labels and a permanent code deposit. Both were done.

**Shared concerns:** fair benchmarking, dependence on xTB, and the gap between DFT agreement and real-world prediction.

## What convinced the referees, and what nearly sank the paper

Referee 1 wrote that the authors had done "substantial work" and that all comments were addressed. Referee 3 wrote that the new analyses gave "further insight" into the model's applicable range. The file does not say which single change mattered most. The risks it shows are the benchmark comparisons that were not like for like, plain claims of novelty and speed, and results measured only against DFT.

## Lessons for computational-chemistry and MLIP authors

- Run speed comparisons on the same hardware and the same steps; Referees 1 and 3 each flagged mismatched resources.
- State what the approach adds over plain MACE and earlier MACE barrier work; Referee 3 opened with this.
- Report where the model stops working: the applicability cutoff and the out-of-distribution test answered a transferability request.
- Include some experimental comparison, even a small one, because DFT agreement alone was questioned.
- Cut superlatives. Referee 3 listed examples and the authors removed them.
- Deposit code with a permanent identifier, not only a personal repository.

## Claude's reading

This is interpretation, not the referees' stated reasoning. The paper seems to have moved from strong claims to measured ones. Dropping the unfair React-OT figure cost the authors a headline comparison but removed a shared objection. The new tests, notably the applicability cutoff and the experiment-facing set, answered "how far can I trust this?" with numbers instead of assurances. The 3.80 kcal/mol barrier error on out-of-distribution reactions is noticeably higher than the in-distribution figure, and the authors presented it as acceptable relative to another model, so that point was handled by comparison rather than closed.

## Caveats

One paper is not a rule. Accepted papers show only what got through review. The referee file omits confidential comments and editors' discussions, and Referee 2 has no visible comments. The paper's full text was read in the open-access version, but figures were not inspected.
