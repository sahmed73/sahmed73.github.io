---
title: "An LLM agent fits hadron decay models, with a gate that blocks unphysical ones"
description: "Auto-PWA lets an LLM propose, fit and judge partial wave models, with a deterministic physics gate and persistent memory, and recovered every injected resonance in three toy tests."
date: 2026-12-23 07:25:00 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.37520"
source_title: "A Goal-Driven Agentic AI Framework for Autonomous Partial Wave Analysis"
source_authors: "Benhou Xiang, Shuangshi Fang, Beijiang Liu"
source_venue: "arXiv preprint"
source_date: 2026-12-22
source_url: "https://arxiv.org/abs/2612.37520"
---

Partial wave analysis (PWA) fits amplitude models to particle-collision data to extract the properties of short-lived hadrons. The expert-driven loop of proposing, fitting and refining models usually takes months. This preprint presents Auto-PWA, a framework in which a large language model (LLM) runs that loop on its own. A deterministic gate blocks any model that breaks conservation laws, a knowledge base adds advice at each decision, and a persistent memory tracks the analysis. In three blind toy tests, it recovered every injected resonance from an empty configuration.

The authors argue that a general-purpose LLM cannot do this by prompting alone. Every candidate decay chain must obey exact rules, such as angular-momentum coupling, parity and identical-particle symmetry, and a model that breaks them is inadmissible however well it fits. The space of candidate models grows combinatorially with the number of final-state particles. Analyses also run for hundreds of rounds, which exceeds what an LLM can reliably hold in context, and an unconstrained model may declare convergence early while topologies remain untested.

The system wraps an existing fitting engine, CTPWA, in a goal-driven loop. The analyst supplies an initial configuration, a stopping condition and a round budget. In each round the agent proposes one or more model changes with expected effects, each change passes the gate, and the fits run. A change is kept only if it improves the fit beyond statistical fluctuation. The agent runs as a plugin on the DeepSeek Harness runtime, with physics tools (quantum-number checks, kinematic thresholds, access to the PDG table) and workflow tools that submit fits and keep records. The gate revalidates the whole configuration however it was produced, and a failing model never reaches the fitter.

Two further parts do the long-horizon work. The knowledge base holds short cards and longer playbooks with explicit applicability conditions, such as the rule that an antibaryon has opposite intrinsic parity to its baryon. A watcher subagent reads the run log and nominates at most one card for the next gate, and the agent must record whether it accepts the guidance and why. The guidance is advisory, while the physics checks are mandatory. The memory is an append-only ledger of configurations, fit results and verdicts, from which a deterministic tool, not the LLM, derives the current baseline, tried and rejected candidates, and pending hypotheses. A bounded digest of that state opens every round, and an interrupted run can resume from the files.

The tests used three toy Monte Carlo channels of increasing complexity, with no detector simulation or background. The truth amplitude was withheld, so the agent got only events, a phase-space file and an empty configuration. All three runs reached the fit-quality stopping condition and contained every injected resonance. The authors also compared the full system with a reduced one that lacked both the knowledge base and the memory, though the physics gate stayed on. In the first channel both versions finished, in 12 fits for the full system and 29 for the reduced one, with the full system ending at a slightly worse likelihood. In the second, the reduced version, missing the parity rule, kept trying wrong assignments and added a literature state whose spin-parity cannot occur in that system, so it matched the data in an unphysical way. In the third, the four-body channel, the full system identified nine decay chains in 52 fits. The reduced version explored six, never tested the other three, and an analyst stopped it at 91 fits before it reached the complete topology.

The caveats are the authors' own. The benchmarks are truth-level and background-free, with one run per framework and one LLM, so the fit counts show a trend and not a scaling law. Removing both supports at once means their separate effects are not isolated. Evaluation is the least developed part, because a full multidimensional goodness-of-fit test remains an open problem. The paper frames the tool as an aid to analysts, whose own proposals enter the same ledger, and lists pooling knowledge across analyses and faster model search as next steps. The code is public on GitHub.
