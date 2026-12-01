---
title: "Expert-guided LLM loop finds two anhydride additives that stabilise 4.7 V lithium-metal cells"
description: "FLEX screens 24,327 fluorinated candidates with language models, lets experts pick tests, and feeds results back without retraining."
date: 2026-12-01 07:16:00 -0800
slot: agents
source_id: "arxiv:2611.40689"
source_title: "Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models"
source_authors: "Haoxiang Yin, Liwen Zhang, Gang Wu et al."
source_venue: "arXiv preprint"
source_date: 2026-11-30
source_url: "https://arxiv.org/abs/2611.40689"
---
## What's new

FLEX is a closed loop in which large language models (LLMs) propose electrolyte additives and explain their choices, while human experts decide which molecules to test. The team seeded the search with fluorinated molecules mined from the literature and expanded the space to 24,327 candidates. Five LLMs screened it, experts chose molecules for experiments, and the results went back to the models as feedback without any retraining.

Per the abstract, feedback redirected the selection and made the explanations more actionable, as rated by experts. Of nine additives tested, two cyclic anhydrides improved lithium reversibility and protected both electrodes. Cells with them kept at least 78.9% of capacity after 80 cycles at 4.7 V, against 11.3% for the base electrolyte, and over 92% after 26 pouch-cell cycles. A mechanism analysis linked lithium reversibility more closely to Li+-coordinated reduction potentials than to LUMO energies, and distilled two design routes.

## Why it matters

Additive discovery is mostly trial and error. This paper shows a pattern that is cheap to adopt: a general-purpose LLM, given a few interpreted experimental outcomes in its context, can steer a small experimental budget. Only nine molecules were tested, so the loop works with the few experiments a typical lab can afford. The finding that coordinated reduction potentials track performance better than LUMO energies is a useful warning for anyone using single-molecule orbital energies as a screening proxy for electrolyte or lubricant additives.

## Caveats

This is a preprint and the summary rests on its abstract. Nine tested additives is a small sample, and the abstract does not state how an LLM-free or random selection would have performed, so the benefit of the LLM step over expert choice alone is not established here. The expert ratings of explanations are subjective, and the reported cycling results come from the authors' own cells. Independent replication, and tests on other electrolyte systems, are needed before the design routes can be treated as general.
