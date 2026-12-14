---
title: "Best AI agent completes half of 110 simulated physics experiments, mostly failing to correct measurement errors"
description: "The Physics First Exam benchmark finds frontier agents pass at most 50% of visually operated 3D lab tasks, with stronger models failing mainly on uncorrected measurement errors."
date: 2026-12-14 07:10:13 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.17605"
source_title: "Physics First Exam: Can Frontier Agents Complete Foundational Physics Experiments?"
source_authors: "Zhengzhou Cai, Yuxin Chen, Jiazhou Xu et al."
source_venue: "arXiv preprint"
source_date: 2026-12-10
source_url: "https://arxiv.org/abs/2612.17605"
---
Language-model agents are increasingly proposed as autonomous scientists, but most physics benchmarks test them on textbook problems or on idealized simulators that hand over clean numbers. This preprint introduces Physics First Exam (PFE), a benchmark of 110 foundational experiments rebuilt as interactive 3D laboratories that agents operate only through rendered images. Across nine model and harness pairs, the best one, GPT-6-Astra running in Codex, passes 50.0% of tasks, and all open-weight models stay below 12%. Weaker models fail at seeing and handling the apparatus, while stronger ones fail at experimental practice, above all by leaving measurement errors uncorrected.

Each task gives the agent only a goal, such as measuring a physical quantity, with the governing law and apparatus already known. The 110 tasks cover mechanics, optics, electromagnetism, thermodynamics and modern physics, built from 116 apparatus classes and 1,056 interactive objects. Each laboratory runs in a browser sandbox, with the scene rendered in Three.js and a custom physics engine behind it. The engines add realistic measurement imperfections: systematic biases that call for calibration, and random noise that calls for repeated trials. In selected labs the authors also change known physical constants and tell the agent so, which stops it from reciting a textbook value.

The agent sees only 1280 × 720 camera frames. Native shell, file, browser, web-search and code-execution tools are switched off, leaving 11 generic tools: camera controls (look, front), six manipulation primitives (pick, move, rotate, release, turn, press), and wait, calculate and answer. The simulation clock is frozen between turns, so slow inference cannot spoil a dynamic measurement. An external verifier accepts an answer only if every target quantity falls within a task-specific tolerance, tighter than the modelled biases and altered constants. The tasks were built by agents, then stress-tested by an adversarial loop of constructor, solver and auditor agents, and finally reviewed by humans. Each run had a budget of 500 tool calls, a single attempt, and high reasoning effort.

The results show a clear ladder. Claude-Opus-5.5 in Claude Code passed 43.6% and GPT-6.1-Sol in Codex 36.4%, while Kimi-K3.1, DeepSeek-V4.1-Flash and GLM-5.3-Flash scored 8.2% to 11.8% under either harness. Swapping Codex for Claude Code moved the open-weight models by 0.9 to 1.8 percentage points, which the authors take as evidence that model capability, not scaffolding, is the bottleneck. Cost and efficiency pulled apart: GPT-6-Astra cost $14.59 per task against $2.95 for GPT-6.1-Sol, yet it used the fewest tokens (5.95 million) and steps (131.8). Flash-tier models cost under $2.25 per task but burned 14 to 19 million tokens each.

The authors labelled the root cause of each failed run for three models. For DeepSeek-V4.1-Flash, 62.6% of failures came from visual perception (23.2%) and embodied control (39.4%): misreading scales, or looping through viewpoint and alignment attempts without reaching a valid state. For GPT-6-Astra those two causes fell to 16.4%, and 83.6% of failures came from experimental practice. Error mitigation alone accounted for 40.0% of its failures and 38.6% of GPT-6.1-Sol's, for example skipping zero-offset calibration, background subtraction or repeated averaging. A smaller group of failures were ungrounded submissions, answers no measurement supported, such as memorized constants: 11.1% of DeepSeek's failures, 8.6% of GPT-6.1-Sol's and 1.8% of GPT-6-Astra's.

For lab-automation work, the message is that a capable agent can run the apparatus yet still skip the checks a careful human would do. The benchmark is simulated, covers undergraduate-level experiments, and gives each agent one attempt, so the pass rates describe this setup, not real laboratories. The authors conclude that reliable experimentation under realistic constraints, a prerequisite for discovering physical laws, remains beyond current agents.
