---
title: "An NMR agent that checks its guesses by simulation solves 19 of 20 structures"
description: "A preprint pairs a team of Gemini agents with forward NMR simulation and 25 chemistry checks, reaching 95% top-1 on a 20-compound test where standalone models scored 50–80%."
date: 2026-12-18 07:12:30 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.28288"
source_title: "Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data"
source_authors: "Hadi Tavassol, Wujing Xian, Eric First et al."
source_venue: "arXiv preprint"
source_date: 2026-12-17
source_url: "https://arxiv.org/abs/2612.28288"
---
This preprint from Google describes an agentic pipeline that works out a molecule's connectivity from its formula and routine one-dimensional proton and carbon NMR peak lists. A team of language-model agents proposes candidate structures, and a separate physics-based verifier simulates each candidate's spectrum and compares it with the experiment. On a 20-compound experimental benchmark, the pipeline ranks the correct structure first for 19 compounds (95.0%) and within the top three for all 20, against 50.0–80.0% top-1 for five standalone frontier models. The benchmark is small and was built to be hard for the base model, so the numbers are point estimates.

The inverse NMR problem is hard because the number of plausible isomers grows quickly with molecule size, overlapping multiplets blur the data, and exchangeable protons move with the solvent. The authors argue against two common shortcuts. Spectral libraries cannot help with new compounds and can repeat old misassignments. Single-pass neural decoders can make an early mistake in a ring or substituent that cascades into a wrong scaffold. So the pipeline uses no web access and no spectral database. Agents see only the formula, solvent and peak lists, and each candidate is audited by calculation.

The system has two layers. The agent layer, run here by Gemini 4 Argon, is organized as four stages of five-agent teams. Stage 1 proposes candidates and votes, Stage 2 enumerates and ranks 3D stereoisomers, Stage 3 critics audit the residuals, and Stage 4 judges examine where competing candidates differ. A flagged defect triggers a repair step of up to four cycles. The second layer is a verifier with no network or LLM access. It runs 25 RDKit chemistry gates (19 constitutional, 6 stereochemical), generates conformers, and predicts shifts with a Uni-Mol-based NMRNet model. It then matches predicted to observed peaks with the Hungarian algorithm. Predicted 2D correlations can suggest a follow-up experiment but were not tested against real 2D spectra.

The forward simulator is accurate enough to act as a referee. Its non-labile proton error is 0.101–0.168 ppm across four experimental datasets, including 6,000 molecules in 17 solvents. Some of those sets overlap its training or tuning data, as the authors note. On the inverse task, a two-by-two ablation with Gemini 4 Argon shows that both parts matter: a single agent with the verifier reached 65.0%, and the agent team without the verifier only 35.0%. The full combination reached 95.0%. The only Top-1 miss ranked the true structure second.

Search effort adapted to difficulty. For 12 of 20 targets, early consensus needed 16–38 candidates. For the other eight, a deeper search considered 198–387, about ten times more, but changed no top-1 result on this set. The authors present it as a stress test that exposes close alternatives and their margins.

The paper lists limits. The 20 spectra come from open-access articles, so pretraining exposure cannot be ruled out, and ten targets were picked because the base model struggled. Wilson intervals overlap across several comparisons, and the system assumes a known formula, a pure compound and pre-picked peaks. Enantiomers give identical spectra in achiral solvents, so absolute configuration needs other methods, and some pipeline components are unreleased. For anyone building research agents, the transferable point is the design: an executable verifier that the language model cannot talk its way past.
