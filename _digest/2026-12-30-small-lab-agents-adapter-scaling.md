---
title: "Scaling back a distilled adapter keeps small lab agents from stalling on real instruments"
description: "Small Qwen3.5 models distilled from simulated lab procedures finish more real bench tasks when their learned weight update is applied at 65–70% strength instead of in full."
date: 2026-12-30 07:12:42 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.44020"
source_title: "Sim-to-Real Distillation and Adapter Scaling for Autonomous Laboratory Agents"
source_authors: "Emmanuel A. Olowe, Danial Chitnis"
source_venue: "arXiv preprint"
source_date: 2026-12-27
source_url: "https://arxiv.org/abs/2612.44020"
---
Language-model agents that run measurement instruments must keep track of instrument state over long procedures, and the small models that can run on a lab's own computers tend to drift or loop. This preprint from the University of Edinburgh trains 4-billion and 9-billion-parameter Qwen3.5 models on verified procedures from a larger teacher, then weakens the learned weight update after training. Tested on real oscilloscopes, generators and power supplies, the scaled-down models stalled far less and set up more measurements correctly. The work is a preprint, and the bench was small, with 72 physical tasks.

The task is hard because errors compound. To measure a filter's gain, an agent must confirm each instrument's identity, power the circuit, choose the generator's load setting to match the connected input, pick a voltage range and time base that capture complete cycles, and wait for settling. A stopped oscilloscope can return a stale waveform that looks plausible, and the agent must switch every output off even if acquisition fails. Small models lack this procedural knowledge and, once distilled, tend to repeat text or tool calls without progress.

The training data came from a teacher model, Qwen4-35B-A3B, which wrote and ran Python against simulated instruments through the PyTestLab library. A controller admitted a demonstration only after checking its commands, readings, results and shutdown. No language model judged them. Each training epoch used 2,528 verified procedures from 434 task families, plus 160 interpretation exercises and 400 dialogues. The students learned by imitation using low-rank adapters. After training, the authors multiplied the adapter by a strength between 0 and 1, so that 0 gives the original model and 1 applies the full change. No retraining was needed.

In simulation, moderate strength worked best. On 61 simulated tasks, the stock 4B model completed 18. The two-epoch distilled 4B model completed 33 at 70% strength, with five stalls. At full strength it completed 22 and stalled on 18, which the authors call a performance cliff, though the data do not locate a threshold. A one-epoch 4B model and a 9B model showed smaller declines. Fewer stalls did not guarantee safe behaviour: at 70% strength the 4B model failed all three simulated power-supply ramps, once raising a voltage from 13.71 to 18.28 V with the output on.

On the real bench, the 72 tasks covered instrument control (Track A), prescribed measurements (Track B) and open investigations (Track C). On a 22-task subset, the distilled 4B model at full strength stalled on 13 runs, 9 of them in call loops. At 70% it stalled on 3, with 1 loop. Twelve of those 22 scaled runs used another computer, but on the ten tasks run on the same computer, loop endings fell from five to zero. Across the 24 Track B measurement tasks, correct instrument setups rose from 0 to 9 for the 4B model and from 1 to 19 for the 9B model. Across 48 control and measurement tasks, completions rose from 15 to 23 at 4B and from 18 to 24 at 9B.

The gains were uneven. Distillation helped setup and shutdown more than calculation or reporting. Distilled 4B did not complete any of the 24 open investigations in Track C, though it met more individual checks than the stock model, including verified shutdown on 18 tasks against three. Neither distilled model reliably verified instrument identity before writing, since only 294 of 2,528 training demonstrations did so. On Track B, each distilled model fully completed three of 24 tasks, against none for the stock models. The 9B comparison also differed from stock in generation settings and numerical precision, and Track C for 9B was only half finished and not graded. The statistical tests were exploratory.

The authors conclude that small local models can take on instrument procedures if the training signal is verified execution, and that tuning the adapter strength afterward is a cheap way to avoid the stalls that full-strength distillation causes. They note that the bench results rest on one set of instruments and a modest number of tasks.
