---
title: "Coding agents analyze raw lab spectra and leave a trail a chemist can audit"
description: "SpecDeck lets coding agents interpret raw NMR, MS and other data, agreeing with 63 of 66 structures and prompting a taxane structure revision."
date: 2026-12-09 07:11:50 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.13505"
source_title: "Open-ended and auditable chemical discovery with AI agents"
source_authors: "Nicholas T. Runcie, Andrew S. Hackett, Jeremy Robertson et al."
source_venue: "arXiv preprint"
source_date: 2026-12-08
source_url: "https://arxiv.org/abs/2612.13505"
---
SpecDeck is a framework that lets coding agents interpret raw experimental data from chemistry labs and record every claim in a report that links back to the signals supporting it. The Oxford authors tested it on 593 unpublished measurements, mostly NMR and mass spectrometry. On 66 samples, the Opus 5.5 agent matched the authors' structure in 63 cases, and its follow-up leads were confirmed in new experiments. The work is a preprint, but it shows how agents might make the full content of routine spectra usable.

Most of what a spectrum contains is never examined, because chemists focus on the question at hand, such as whether a reaction worked. Byproducts, conformations and dynamic processes go unnoticed. Existing machine-learning tools for spectra are mostly trained on simulated data or spectra of purified compounds, so they struggle with real samples that contain noise, impurities, residual solvents and overlapping signals. The authors argue that language-model agents can reason like a chemist, and that coding agents can also write and run their own analysis scripts.

SpecDeck gives an agent four things: skills describing what an analysis should deliver, a Python environment for scientific calculations, Model Context Protocol tools for recording findings, and an interactive viewer. The agent works on the instrument's raw data files rather than on peak lists. It records each finding as an observation at its location, such as a peak. Observations from the same source, for instance one proton seen in several spectra, are grouped into an entity that is then assigned to atoms in a molecule, with any ambiguity kept. A chemist can click a signal or an atom, see the linked evidence, and send the selection to the agent as context for a question. The framework is open source and not tied to one technique.

In the structure test, 379 spectra from 66 samples were analyzed by two agents without web search. After the agents corrected the authors' own records in seven cases (mislabelled compounds, unexpected mixtures and a structure wrongly assigned in an earlier thesis), they agreed with 63 structures from Opus 5.5 and 58 from Astra 6.2. Most disagreements came with the agent stating that the data could not settle the answer and suggesting experiments. A task took about 23 minutes and roughly $8.53 in tokens on average. In one stereochemistry case, the agent found two easily missed clues, a deshielded hydroxyl proton and a W-type coupling, and compared them with Boltzmann-weighted conformer ensembles. Its prediction of NOE contacts was then found in a withheld NOESY spectrum.

The prospective case studies went further. An agent found that a sample expected to be one compound was a mixture of five, and follow-up NMR, HRMS and LC-MS supported all five. In a pyrazole sample, an agent saw tautomer exchange from 34 spectra, fitted a two-site exchange model (rates of 73 to 706 per second, rising with concentration, and a 60:40 population ratio), and flagged one sample that exchanged at least 20 times faster than expected, apparently because of trace acid or base. In a pooled mixture that turned out to be reacting, the agent proposed a network of more than 50 species, of which the authors confirmed nine in control experiments; they did not isolate every proposed product.

The most striking case involved a taxane reported in a 2017 thesis as a 6,13-diol. The agent proposed a 7,13-diol, and the supervisor of the original work agreed after reviewing the evidence. That means the enzyme hydroxylated the unactivated C-7 position, which is what the thesis had hoped to achieve. The authors say they know of no earlier report of this on such a sparsely oxygenated core, and are re-evaluating the work.

The authors stress that expert judgment is still needed to separate established findings from plausible hypotheses, and that agents sometimes overlooked or misread signals. They expect full signal assignment and conformational analysis to become routine, and suggest agent-annotated datasets and experiments designed with agent analysis in mind.
