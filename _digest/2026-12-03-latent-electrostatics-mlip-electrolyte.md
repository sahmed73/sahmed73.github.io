---
title: "Charges learned only from energies and forces still tell ion pairs apart"
description: "A latent-electrostatics MLIP trained without charge labels separates contact from solvent-separated Li ion pairs in a battery electrolyte."
date: 2026-12-03 07:13:27 -0800
slot: paper
source_id: "arxiv:2611.37847"
source_title: "Interpreting Latent Electrostatics in Charge-Aware Machine Learning Potentials for Battery Electrolytes"
source_authors: "Abibat Adekoya-Olowofela, Sukriti Manna, Shola Folarin et al."
source_venue: "arXiv preprint"
source_date: 2026-11-27
source_url: "https://arxiv.org/abs/2611.37847"
---
## What's new

Charge-aware machine-learned interatomic potentials (MLIPs) add long-range electrostatics to models that otherwise only see nearby atoms. What the extra learned variables actually mean has been unclear. This preprint analyzes the latent electrostatic representation of a Moment Tensor Potential with Latent Electrostatics (MTP-LES) for a LiPF6/EC/EMC battery electrolyte.

The model was trained only on density functional theory (DFT) energies and forces. It had no supervision on atomic charges, dipole moments, Born effective charges, or ion-pair labels.

Even so, the authors report clear, structure-resolved differences between contact ion pairs and solvent-separated ion pairs. The differences appear in the latent charge on lithium, the response of coordinating oxygen atoms, and the long-range electrostatic energy. Effect sizes exceed |d| = 1, and the 95% bootstrap confidence intervals exclude zero.

The energy split is also informative. For the contact-pair ensemble, the long-range term is about 0.5 eV lower and the short-range term about 0.9 eV higher than for the dissociated ensemble. The two contributions compensate each other, so the total energy hides the difference. The oxygen response stays distinct after accounting for O-Li distance, which suggests it reflects the wider solvation environment and not just nearest-neighbor geometry.

## Why it matters

Charge-aware MLIPs are attractive for liquids and ionic systems, where long-range forces matter. Showing that the learned electrostatic variables carry physical information, and not just fitting freedom, is a step toward trusting them. It also gives a way to check such models against independent structural observables.

For researchers who use MLIPs for reactive or condensed-phase chemistry, the energy-partition view is a practical diagnostic: it can reveal how a model splits an interaction between short- and long-range parts.

## Caveats

This is a preprint, and the abstract is the source for this summary. The analysis covers one model type and one electrolyte composition. The latent quantities are model-internal, not measured charges, and the abstract describes them as a basis for further evaluation against independent observables. The results do not show that the latent charges match any reference charge scheme.
