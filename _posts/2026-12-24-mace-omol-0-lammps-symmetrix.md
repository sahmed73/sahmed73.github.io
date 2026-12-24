---
layout: post
title: "Running MACE-OMOL-0 in LAMMPS with Symmetrix"
description: "Two ways to run the extra-large MACE-OMOL-0 model in LAMMPS through Symmetrix, mine and the maintainer's, compared for speed, memory, accuracy, and stability."
permalink: /perspectives/mace-omol-0-lammps-symmetrix/
date: 2026-12-24 00:00:00 -0800
category: Project notes
topic: Machine-learning interatomic potentials
reading_time: 7
---

I wanted to run molecular dynamics on boxes of about 25,000 atoms with MACE-OMOL-0, a foundation model trained on the 100-million-calculation OMol25 dataset of molecules.<sup><a href="#ref-1" aria-label="Reference 1">[1]</a> <a href="#ref-2" aria-label="Reference 2">[2]</a></sup> The model is large. With the route I had working in LAMMPS,<sup><a href="#ref-3" aria-label="Reference 3">[3]</a></sup> a box of only 3,192 atoms already took 68 GiB on an 80 GB GPU and ran at 1.6 steps per second. [Symmetrix](https://github.com/wcwitt/symmetrix) is an open-source library built to run MACE models faster and with less memory,<sup><a href="#ref-4" aria-label="Reference 4">[4]</a></sup> but it did not support this model yet.

I had been working on adding that support and had a version that worked for neutral systems. When I described it on the [GitHub issue](https://github.com/wcwitt/symmetrix/issues/26) asking for this feature, the maintainer, [wcwitt](https://github.com/wcwitt), replied that they had also been looking at these models. They had just shared [their own branch](https://github.com/wcwitt/symmetrix/tree/omol) and were open to another version if it was better or more tested. So I tried theirs and ran it next to mine. It is just as fast in practice and it also handles charge and spin, so it is the one I use now. This article shows the results for both.

> **The short version:** in LAMMPS, MACE-OMOL-0 now runs about 16 times faster than my starting point on one H100 GPU, with less than one seventh of the memory. The two Symmetrix versions agree with the original model and with each other. I recommend the maintainer's branch because it covers more cases.

<details class="essay-toc" open>
<summary>In this post</summary>
<ol>
<li><a href="#speed-and-memory">Speed and memory</a></li>
<li><a href="#larger-boxes">Larger boxes</a></li>
<li><a href="#are-the-forces-right">Are the forces right?</a></li>
<li><a href="#is-the-simulation-stable">Is the simulation stable?</a></li>
<li><a href="#charge-and-spin">Charge and spin</a></li>
<li><a href="#how-the-two-versions-differ">How the two versions differ</a></li>
<li><a href="#how-to-run-it">How to run it</a></li>
<li><a href="#limits">Limits</a></li>
<li><a href="#references">References</a></li>
</ol>
</details>

## Speed and memory

The first comparison uses the same 3,192-atom box on the same H100 GPU. The starting point is the LAMMPS ML-IAP interface running MACE in float64, with a small local fix for the charge and spin inputs.

<figure class="essay-figure research-workflow">
<img src="{{ '/assets/blog/omol0-three-codes.png' | relative_url }}" alt="Bar charts for 3,192 atoms on one H100. Speed in float64: ML-IAP 1.6, my version 14.0, maintainer's branch 12.9 steps per second. In float32-mixed: my version 27.3, maintainer's branch 26.4. Peak memory in float64: 68, 14, and 19 GiB. In float32-mixed: 8 and 9 GiB." width="3000" height="1500" loading="lazy">
<figcaption>(a) MD speed and (b) peak GPU memory for 3,192 atoms on one H100 GPU.</figcaption>
</figure>

With all codes in float64, both Symmetrix versions are about 8 times faster than ML-IAP. The mixed-precision mode, float32-mixed, doubles that. I did not use ML-IAP in lower precision because its float32 mode failed my energy check.

The two Symmetrix versions are close. Mine is 3% faster in mixed precision and 8% faster in float64. The memory comparison needs one detail: Symmetrix stores part of the model as splines, and I ran mine with 256 spline points and the maintainer's with 1,024. With 256 points, the maintainer's branch needs 6.9 GiB in mixed precision, less than mine.

## Larger boxes

The same comparison from 1,096 to 25,536 atoms, in mixed precision, on two kinds of GPU:

<figure class="essay-figure research-workflow">
<img src="{{ '/assets/blog/omol0-scaling.png' | relative_url }}" alt="Speed and memory of my version and the maintainer's branch for six cases: 1,096 and 3,192 atoms on one L40S, 12,768 and 25,536 atoms on two L40S, and 3,192 and 25,536 atoms on one H100. The bars of the two versions are almost the same height in every case, from about 60 steps per second at 1,096 atoms to 3.4 at 25,536 atoms on one H100." width="3000" height="2580" loading="lazy">
<figcaption>(a) MD speed on a log scale and (b) peak memory of the fullest GPU, in float32-mixed precision.</figcaption>
</figure>

The speeds agree within about 3% in every case. A box of 25,536 atoms fits on one H100 and runs at about 3.4 steps per second. At a 0.25 fs time step, 200 ps would take a little under three days.

## Are the forces right?

A fast simulation with wrong forces is worthless, so I set the limits before running these tests. The largest error of any force component had to stay below 10<sup>−2</sup> eV/Å, and the energy error below 10<sup>−4</sup> eV per atom. The reference is the original PyTorch model in float64.

<figure class="essay-figure research-workflow">
<img src="{{ '/assets/blog/omol0-force-accuracy.png' | relative_url }}" alt="Left: forces from both LAMMPS versions plotted against PyTorch forces lie on the diagonal. Right: distribution of force errors. My version and the maintainer's branch with 256 spline points give the same curve, ending at 0.0013 eV per angstrom. The maintainer's branch with 1,024 points ends at 0.0004. The limit is 0.01." width="3000" height="1500" loading="lazy">
<figcaption>Forces on 3,192 atoms. (a) LAMMPS against PyTorch. (b) Share of force components with an error larger than the value on the horizontal axis; the numbers in brackets are spline points.</figcaption>
</figure>

Both versions stay well below the limit. With the same 256 spline points, their error curves lie on top of each other, which is a useful check because the two were written separately. With 1,024 points the largest error drops from 0.0013 to 0.0004 eV/Å, so the remaining error comes mostly from the splines. The energies agree with PyTorch to better than 10<sup>−6</sup> eV per atom in both versions.

## Is the simulation stable?

Correct forces on one structure do not guarantee a stable run. I ran both versions from the same structure and the same starting velocities, for 10 ps at 300 K and then 1 ps without a thermostat, where the total energy should stay constant.

<figure class="essay-figure research-workflow">
<img src="{{ '/assets/blog/omol0-stability.png' | relative_url }}" alt="Left: temperature of both runs settles near 300 K within 1 ps and stays there for 11 ps. Right: total energy during the last 1 ps fluctuates by less than 2.5 micro-electronvolts per atom in both runs, with no visible drift." width="3000" height="1500" loading="lazy">
<figcaption>Runs with 3,192 atoms. (a) Temperature; the thermostat is turned off at the dotted line. (b) Change in total energy after that point.</figcaption>
</figure>

Both runs hold their temperature, and the total energy stays within 2.5 µeV per atom of where it started. My limit allowed a drift of 100 µeV per atom over that time.

## Charge and spin

This is where the maintainer's branch does more. It takes the total charge and spin as settings in the LAMMPS input, while mine works only for neutral systems with paired electrons. I tested three more states of the 1,096-atom box with their branch, again against PyTorch. Spin is given as the multiplicity, 2S + 1, so 1 means that all electrons are paired.

| Charge | Spin | Energy error (eV/atom) | Largest force error (eV/⁠Å) | Energy drift (eV/atom/ps) |
|---|---|---|---|---|
| 0 | 1 | 1.2 × 10<sup>−8</sup> | 0.0007 | −1.5 × 10<sup>−7</sup> |
| −1 | 2 | 4 × 10<sup>−8</sup> | 0.0015 | −6 × 10<sup>−7</sup> |
| +1 | 2 | 2 × 10<sup>−8</sup> | 0.0023 | −5 × 10<sup>−6</sup> |
| 0 | 3 | 2 × 10<sup>−8</sup> | 0.0015 | −2 × 10<sup>−7</sup> |

All of them pass. I also ran the box with the wrong charge on purpose. It failed, which shows that the test can catch that mistake.

## How the two versions differ

Two features of MACE-OMOL-0 were missing from Symmetrix, and we handled them differently.

**A third layer.** In a MACE model, atoms exchange information with their neighbors in rounds called interaction layers. Symmetrix handled models of this type with two layers, and MACE-OMOL-0 has three. I added the third one as a special case. The maintainer rewrote that part as a general loop over layers.

**Total charge and spin.** I computed the effect of one state, neutral with paired electrons, in advance and folded it into the model's per-element tables. This matches the original model to about 10<sup>−11</sup> eV per atom, but every other state needs a new model file. The maintainer's branch keeps charge and spin as inputs, so one file covers every state that the model supports. That file is also smaller, 1.8 GB against 6.1 GB for the seven elements in my boxes.

One general version in the main project is more useful than two, so I shared my test results on the issue and did not submit mine. I used Claude Code, an AI coding agent, for much of the programming and testing of my version, which is one more reason for the checks above.

## How to run it

Build LAMMPS with the pair styles from the `omol` branch, following its [instructions](https://github.com/wcwitt/symmetrix/blob/omol/pair_symmetrix/README.md), and convert the model with the extractor in the same branch. I used 1,024 spline points for the maintainer's branch unless stated otherwise. The main input lines for one GPU are:

```
atom_modify  map yes
pair_style   symmetrix/mace/foundation/float32-mixed no_domain_decomposition charge 0 spin 1
pair_coeff   * * model.json H C N O P S Zn
```

For several GPUs, replace `no_domain_decomposition` with `mpi_message_passing`. The branch was not merged when I wrote this and may change, so record the commit you use. My tests used `1d739d0`.

## Limits

- **Agreement is not accuracy.** These tests show that LAMMPS reproduces the model. They do not show that the model is right for a given chemistry, which needs its own comparison with quantum calculations.
- **Short runs.** The stability runs of the maintainer's branch lasted about 10 ps, at up to 3,192 atoms. The 12,768-atom box is a periodic copy of the 3,192-atom one and ran for 1 ps, so it tests the code at scale rather than a new structure. The 25,536-atom box is a copy too, and I measured only its speed and memory with this branch.
- **Charged boxes need care.** The model applies the total charge to every atom. In my 1,096-atom box, removing one electron lowered the energy by 38 eV, which is not physically reasonable. The original PyTorch model gives the same number, so this comes from the model and not from Symmetrix.
- **License.** MACE-OMOL-0 is distributed under the [Academic Software License](https://github.com/gabor1/asl), so I do not share converted model files. The original is in the [mace-foundations releases](https://github.com/ACEsuit/mace-foundations/releases/tag/mace_omol_0).

New to these models? Start with [Machine-learning interatomic potentials, explained from zero]({{ '/perspectives/machine-learning-interatomic-potentials-explained/' | relative_url }}).

## References

<ol class="references">
<li id="ref-1">Batatia, I., Kovács, D. P., Simm, G. N. C., Ortner, C., &amp; Csányi, G. (2022). <a href="https://arxiv.org/abs/2206.07697">MACE: Higher Order Equivariant Message Passing Neural Networks for Fast and Accurate Force Fields.</a> arXiv:2206.07697.</li>
<li id="ref-2">Levine, D. S., et al. (2025). <a href="https://arxiv.org/abs/2505.08762">The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models.</a> arXiv:2505.08762.</li>
<li id="ref-3">Thompson, A. P., et al. (2022). <a href="https://doi.org/10.1016/j.cpc.2021.108171">LAMMPS - a flexible simulation tool for particle-based materials modeling at the atomic, meso, and continuum scales.</a> <em>Computer Physics Communications</em>, 271, 108171.</li>
<li id="ref-4">Kovács, D. P., et al. (2025). <a href="https://doi.org/10.1021/jacs.4c07099">MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules.</a> <em>Journal of the American Chemical Society</em>, 147, 17598.</li>
</ol>
