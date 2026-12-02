---
title: "A polarizable water model plus a small MACE correction recovers long-range physics"
description: "SCME-MACE adds a neural-network short-range correction to a polarizable force field and is validated against DFT for water clusters, liquid water and ice."
date: 2026-12-02 07:13:30 -0800
slot: paper
source_id: "arxiv:2612.00567"
source_title: "Equivariant Neural Network-Augmented Polarizable Force Fields for Solvent Simulations: Water as an Example"
source_authors: "Anoop Ajaya Kumar Nair, Moritz Sallermann, Magnus Andreas Hilduberg Christiansen et al."
source_venue: "arXiv preprint"
source_date: 2026-11-30
source_url: "https://arxiv.org/abs/2612.00567"
---

## What's new

Machine-learned interatomic potentials describe short-range bonding well, but they only see atoms inside a finite cutoff radius. Long-range electrostatics and many-body polarization therefore need extra machinery. This preprint takes a different route for water: keep a physics-based polarizable force field for the long-range part, and let a neural network fix only what is left over.

The hybrid, called SCME-MACE, combines the Single-Center Multipole Expansion (SCME) with a MACE equivariant graph neural network. SCME uses geometry-dependent multipole moments up to the hexadecapole, plus self-consistently induced dipoles and quadrupoles. The network starts from the mace-mp-0 foundation model and is trained by "difference learning". It learns the residual short-range interactions that SCME misses, which avoids counting long-range electrostatics twice.

The authors check the model against density-functional-theory reference data for water dimers, trimers and clusters up to hexamers, and for liquid water and ice. They report sub-meV-per-atom accuracy for reference interaction energies. They also report that the model recovers the correct long-range decay of the interaction energy beyond the network's cutoff, where standard MACE fails. It captures the induction-driven anisotropy of cluster polarizabilities and reproduces infrared vibrational spectra.

## Why it matters

Charged and polar species, interfaces and solvents all depend on interactions that reach past a typical ML cutoff. Instead of building long-range terms into every network architecture, this design lets a transferable physical model carry them. The network then has a narrower job, and the split between physics and learned correction is easy to inspect. That matters for anyone building ML potentials for condensed-phase systems, such as lubricant–water mixtures or reactive liquids, where polarization and hydrogen bonding shape the chemistry.

## Caveats

This is a preprint and has not been peer reviewed. Only water is tested, and the paper's own title presents it as an example. Whether the approach carries over to other solvents, mixed systems or reactive chemistry is not shown in the abstract. This summary rests on the abstract and the arXiv listing, not on a read of the full text.
