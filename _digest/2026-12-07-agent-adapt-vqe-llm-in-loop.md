---
title: "An LLM that steers ADAPT-VQE cuts measurement cost by up to 99.5 percent"
description: "In noiseless simulations, an LLM chooses each numerical step of ADAPT-VQE and needs far fewer energy evaluations than full-pool ADAPT-VQE."
date: 2026-12-07 07:13:10 -0800
slot: agents
reading_time: 3
source_id: "arxiv:2612.07285"
source_title: "Embedding LLM Agents in Computational Chemistry Algorithms--The Case of Agent-ADAPT-VQE"
source_authors: "Jianpeng Chen, Zirui Sheng, Jinjun Zeng, Cunxi Gong, Weitang Li"
source_venue: "arXiv preprint"
source_date: 2026-12-04
source_url: "https://arxiv.org/abs/2612.07285"
---
This preprint puts an LLM agent inside a quantum chemistry algorithm rather than around it. In ADAPT-VQE, a method for building a quantum circuit that approximates a molecule's ground-state energy, the agent is called at each step and decides which numerical operation to run next. In noiseless simulations of methane, phosphine and hypochlorous acid at 27 geometries, it needed 88.5 to 99.5 percent fewer equivalent energy evaluations than the standard full-pool version. Final parameter counts agreed within 6 percent, and energy errors differed by at most 0.166 mHa. The authors propose that LLM inference during execution can serve as a general computational resource.

ADAPT-VQE grows a circuit one operator at a time. Each round it measures an energy gradient for every candidate excitation in a pool, adds the largest, and re-optimizes the circuit angles. Measuring the whole pool is the main expense, and re-optimizing every angle adds more. Fixed shortcuts exist, such as screening a subset of candidates, adding several operators at once, or relaxing only the newest angle, but each follows a set schedule.

In Agent-ADAPT-VQE the algorithm hands the agent a record of the run: the current energy, the circuit angles, the measured gradients and how old they are, recent actions, the cost so far, and the cost of a full-pool check. The agent picks one of four actions. Screen measures a chosen number of candidate gradients. Grow appends one or more operators, which may act on disjoint orbitals, with starting angles set at zero or at a gap-based estimate. Opt runs BFGS on the last batch, the last 8 or 16 angles, or all of them, with a set iteration budget and tolerance. Check measures the missing pool components and tests convergence. The prompt asks the agent to limit both measurement cost and parameter count, with no numerical weights. Stopping needs a full-pool gradient norm below 0.01 Ha, certified by a complete check.

The tests use a minimal STO-3G basis, with orbitals from PySCF and exact results from full configuration interaction. A hydrogen chain of six atoms serves as the detailed case. Methane, phosphine and hypochlorous acid have one bond stretched across nine lengths from 0.7 to 2.3 Å. Cost is counted in equivalent energy evaluations, a measure that includes pool and parameter derivatives but leaves out the cost of running the LLM.

On the hydrogen chain, full-pool ADAPT-VQE took 37,249 evaluations and 32 angles, ending with a 1.554 mHa error. The agent with a screen size of 8 took 9,904 evaluations, 34 angles and a 1.518 mHa error, a 73.4 percent saving. Pool-derivative cost fell 85.0 percent and parameter-derivative cost 65.5 percent. Three models were compared. Two gave similar results, with 9,904 and 10,853 evaluations. The third took 32,077 evaluations and 63 angles after requesting 26 full-pool checks, against 3 for the first. Across the 27 bond-scan geometries, all five policies reached the gradient threshold. The agent used the fewest evaluations everywhere, with a median saving of 93.7 percent over the full pool and 81.4 percent over the add-eight-operators policy. At a short phosphine bond, the full pool took 17,100,859 evaluations and the agent 81,042. All four fixed policies reached chemical accuracy, 1.6 mHa, at every geometry, and the agent did at 26 of 27, missing at the stretched methane geometry with 1.625 mHa.

The baselines are fixed schedules inside the same ADAPT framework, not other adaptive methods. The authors contrast the work with learned operator shortlisting, shot allocation and reinforcement-learning circuit search, and note that a single agent can use a ranking right away, add a second screen, or relax before taking another ranking.

The authors state several limits. All results come from noiseless emulation, with no shot noise or hardware error. There is one trajectory per condition. The systems are small and use a minimal basis. Results vary strongly by model. The agent keeps no memory across geometries. Whether the approach carries over to hardware or to other chemistry codes is untested, though the idea of an agent making runtime decisions may suit other iterative simulation workflows.
