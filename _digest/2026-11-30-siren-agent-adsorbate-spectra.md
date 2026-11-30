---
title: "LLM agent infers adsorbate structures on catalysts from vibrational spectra"
description: "SIREN pairs a language model with a machine-learned force field to propose surface structures and refine them against measured or simulated spectra."
date: 2026-11-30 07:17:00 -0800
slot: agents
source_id: "arxiv:2611.36367"
source_title: "Agentic Inference of Adsorbate Configurations on Catalyst Surfaces from Vibrational Spectra"
source_authors: "Dong Hyeon Mok, Seungjun Cha, Jaekyum Kim et al."
source_venue: "arXiv preprint"
source_date: 2026-11-26
source_url: "https://arxiv.org/abs/2611.36367"
---

## What's new

Vibrational spectra can reveal what sits on a catalyst surface, but overlapping peaks from several species and binding sites make them hard to interpret. The authors present SIREN (Spectroscopy-Informed Reasoning for Electrocatalytic Networks), an agent built around a large language model.

The agent works in a loop. It proposes an adsorbate configuration, a machine-learned force field computes the vibrational fingerprint of that proposal, and the gap between the computed and target spectrum guides the next change. The agent can alter which species are present, where they bind and how they are arranged.

On computational benchmarks across four catalyst surfaces, SIREN recovered the target spectra more often than Bayesian optimization alone. The authors then applied it to experimental high-resolution electron energy loss spectra of Rh(111) and to potential-dependent surface-enhanced Raman spectra of oxide-derived Cu. For CO2 electroreduction, they compared the inferred intermediates with reported product Faradaic efficiencies to explore possible reaction pathways.

## Why it matters

Turning a spectrum into an explicit atomistic hypothesis is a slow, expert-driven step in mechanism studies. An agent that combines language-model reasoning with fast force-field calculations is a concrete example of closing that loop, and it yields structures a chemist can inspect rather than a single fitted number.

## Caveats

This is a preprint. The abstract reports a higher recovery rate than Bayesian optimization alone but gives no numbers here, and the benchmarks are computational. For the experimental cases, the agent produces hypotheses about the surface state, not confirmed structures; the link to Faradaic efficiencies is exploratory. Results depend on the accuracy of the machine-learned force field used to compute spectra. This summary is based on the abstract.
