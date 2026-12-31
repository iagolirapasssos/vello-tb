# Validation

`tests/library.velo` repeats these checks. "Paper" is the value printed in the source of the parameters or in the reference named in the row.

| Quantity | VelloTB | Paper | Source |
|---|---|---|---|
| Graphene, levels at Γ, first neighbours, t = 2.7 eV | ±8.1 eV | ±3t = ±8.1 eV | Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009) |
| Graphene, Fermi velocity | 8.745 × 10⁵ m/s | 3ta/2ħ = 8.74 × 10⁵ m/s | same |
| Graphene, optical conductivity below 2 eV | 1.00 e²/4ħ | 1 (πα of the light absorbed) | same |
| Silicon sp3d5s*, gap | 1.131 eV | 1.13 eV | Boykin, Klimeck and Oyafuso, Phys. Rev. B 69, 115201 (2004) |
| Diamond (carbon sp3), lattice constant | 3.554 Å | 3.555 Å | Xu, Wang, Chan and Ho, J. Phys.: Condens. Matter 4, 6047 (1992) |
| Diamond, bulk modulus | 468 GPa | 456 GPa | same |
| Diamond, Raman mode at Γ | 36.7 THz | 37.8 THz | same |
| Silicon NRL, lattice constant | 5.409 Å | 5.426 Å | Bernstein et al., Phys. Rev. B 62, 4477 (2000) |
| Silicon NRL, B / C11 / C12 / C44 | 109 / 179 / 70 / 95 GPa | 108 / 179 / 73 / 95 GPa | same |
| Nanotubes (n, n), channels at the Fermi level | 2 | 2 | zone folding |
| Landau levels of graphene | ∝ √(nB) | v√(2eħnB) | same as graphene |
| Haldane model, Chern number | 1 and 0 across the transition | ±1 and 0 | Haldane, Phys. Rev. Lett. 61, 2015 (1988) |
| Rock salt, Madelung constant | 1.747565 | 1.747565 | standard value |
| Extended Hückel, overlaps of s and p orbitals | equal to 10⁻¹³ | closed formulas | Mulliken et al., J. Chem. Phys. 17, 1248 (1949) |
| Extended Hückel, levels of molecules with s, p and d orbitals | equal to 2 × 10⁻⁶ eV | the same molecules in RDKit | YAeHMOP, in RDKit |
| Carbon from its orbitals, gap of tubes (6,0) / (9,0) / (10,0) / (13,0) / (16,0) | 0.120 / 0.074 / 0.911 / 0.716 / 0.586 eV | 0.12 / 0.075 / 0.91 / 0.71 / 0.59 eV | Kienle, Cerda and Ghosh, J. Appl. Phys. 100, 043714 (2006) |
| Forces against differences of the energy | 10⁻⁴ eV/Å or better | | |

Not checked against outside data yet: `.skf` files from real DFTB+ sets, `vasprun.xml` and `DOSCAR` from real runs (the readers were tested with small files written for the tests), and thermopower.

## Density functional theory

Total energies in hartree with the cells, cutoffs, grids and pseudopotentials of the tests of [eminus](https://github.com/wangenau/eminus), whose reference values come from PWDFT.jl and JDFTx. `tests/dft.velo` runs them all in some seconds.

| Case | VelloTB | Reference |
|---|---|---|
| Si, LDA | -7.785143 | -7.785143 |
| Si, PBE | -7.726629 | -7.726629 |
| Si, LDA, two k-points of the user | -7.493530 | -7.493530 |
| H, PBE | -0.489849 | -0.489850 |
| H2, PBE | -1.131175 | -1.131175 |
| He, PBE | -2.588705 | -2.588705 |
| Li, PBE | -6.022241 | -6.022240 |
| LiH, PBE | -6.580019 | -6.580019 |
| CH4, PBE | -7.745197 | -7.745197 |
| Ne, PBE | -29.965354 | -29.965354 |
| H, LDA | -0.469823 | -0.469823 |
| H2, LDA | -1.103621 | -1.103621 |
| He, LDA | -2.542731 | -2.542731 |
| Li, LDA | -0.243013 | -0.243013 |
| LiH, LDA | -0.793497 | -0.793497 |
| CH4, LDA | -7.699509 | -7.699509 |
| Ne, LDA | -29.876365 | -29.876365 |
| H2 with spin, PBE | -1.131175 | -1.131175 |
| He with one electron, LDA | -1.868720 | -1.868721 |
| Li metal, kT = 0.0001 hartree | -5.369971 | -5.369971 |
| Li metal, kT = 0.001 hartree | -5.371218 | -5.371219 |
| Li metal with spin | -5.404467 | -5.404468 |

Against other programs, with settings of our own:

| Case | VelloTB | Other program |
|---|---|---|
| Boron nitride sheet, 820 eV, 3 × 3 mesh, total energy (eV) | -347.71619 | -347.71619 (eminus) |
| Ribbon of 4 rows (4-AGNR, C8H4), PBE gap at k = 0 (eV) | 2.415 | 2.403 (GPAW, other pseudopotentials) |
| The same, k = 1/4 | 3.183 | 3.178 (GPAW) |
| The same, k = 1/2 | 5.408 | 5.399 (GPAW) |

Forces agree with finite differences of the energy to about 0.002 eV/Å.

## Two published papers, calculated again

`papers/unfolded.velo` builds the ribbons and sheets of opened C60 of Phys. Rev. B 95, 195124 (2017) and repeats its tight-binding study (one π orbital, −3 eV between neighbours). The widths where the gap closes agree with the paper: n = 7 for l-AB and o-AB, n = 5 for o-AA. [The page of results](https://iagolirapasssos.github.io/vello-tb/results/) shows every band, state and gap beside the DFT values.

`papers/ajiki.velo` repeats every graph of H. Ajiki and T. Ando, "Energy Bands of Carbon Nanotubes in Magnetic Fields", J. Phys. Soc. Jpn. 65, 505 (1996), with both of its theories. [The page](https://iagolirapasssos.github.io/vello-tb/nanotubes/) explains the equations beside the code.

| | Paper | VelloTB |
|---|---|---|
| Peak of the gap of metallic zigzag tubes in a field, γ₀(a/L)² | about 9.4 at L/2πl = 1.15 (read from Fig. 5) | 9.38 at 1.15 |
| That gap at 10 T, 580 Å around | 0.51 meV | 0.507 meV |
| Shift of the crossing of armchair tubes at (L/2πl)⁴ = 10, L/a = 10√3 | about 17.6 (read from Fig. 10) | 17.55 |
| Shift at 10 T, 300 Å wide, 2π/a | 2.4 × 10⁻⁵ | 1.44 × 10⁻⁴, in both theories |

The last value does not agree. The straight line of the paper's own Fig. 10 gives ours.

`papers/penta.velo` calculates penta-graphene, for which no parameter here was fitted. [The page](https://iagolirapasssos.github.io/vello-tb/penta/) compares it with the published models.

| Gap of penta-graphene | eV |
|---|---|
| VelloTB, orbitals fitted to graphene | 2.51 |
| VelloTB, Hoffmann's general parameters | 0.95 |
| DFT, common functionals ([Einollahzadeh et al.](https://doi.org/10.1016/j.ssc.2015.12.012)) | 2.21 to 2.36 |
| DFT, HSE06 ([Zhang et al.](https://doi.org/10.1073/pnas.1416591112)) | 3.25 |

`papers/goldene.velo` repeats the DFT work of F. M. de Vasconcelos et al. on gold one atom thick ([arXiv:2610.30010](https://arxiv.org/abs/2610.30010)). The model `goldene` was fitted to the bands of the sheet and of four ribbons, read from the graphs of the paper; the other widths are predictions. [The page](https://iagolirapasssos.github.io/vello-tb/goldene/) has every figure.

| Goldene | Paper (DFT) | VelloTB | In the fit |
|---|---|---|---|
| Bands of the sheet, mean distance (eV) | | 0.045 | yes |
| Bands of 3-A, 6-A, 4-Z, 8-Z (eV) | | 0.069, 0.078, 0.064, 0.047 | yes |
| Bands of 9-A, 12-A, 12-Z, 16-Z (eV) | | 0.050, 0.039, 0.055, 0.036 | no |
| Gap of 4-Z (eV) | 0.77 | 0.61 | yes |
| Energy of 12-A above the sheet (eV/atom), `gold-nrl` of 1996 | about 0.20 | 0.20 | no |
| Energy of 20-Z above the sheet (eV/atom), `gold-nrl` of 1996 | about 0.80 | 0.23 | no |
| Magnetic energy of 5-Z, 8-Z, 13-Z (meV) | -34.0, -5.5, -22.8 | -33.4, 2.2, -4.4 | 5-Z only |

The energies of the even zigzag ribbons and the magnetism of 6-Z, 8-Z and 15-Z do not agree.

`papers/arpes.velo` repeats the graphene part of a photoemission experiment by C. Schmitt et al. ([Phys. Rev. Research 8, 043081 (2026)](https://doi.org/10.1103/7ddz-xy1y), CC BY 4.0). [The page](https://iagolirapasssos.github.io/vello-tb/arpes/) has every figure. The points of the paper were read by us from its graphs.

| Photoemission | Reference | VelloTB | Uses their data |
|---|---|---|---|
| Total energy of the carbon atom (hartree), [NIST](https://doi.org/10.1103/PhysRevA.55.191) | -37.425749 | -37.425749 | no |
| Waves of a hydrogen-like orbital, ratio d/s at 50 eV (exact integral) | 2.8590 | 2.8612 | no |
| Circular dichroism changes sign at (eV), free atom | 32, 55, 62 | 41 | no |
| The same, with the measured waves | 32, 55, 62 | 32, 55, 62 | yes, the phase |
| Cross section of graphene at the beamline I05, mean difference on a scale from 0 to 1 | | 0.03 | yes, the waves |
| The same, free atom | | 0.69 | no |

The minimum of the s wave near 43 eV does not come from a free atom, nor from scattering in the sheet as it is done here. For quantitative work with graphene use `wave: measured`.

`papers/organic.velo` puts the extended Hückel gaps of 30 organic molecules beside the ones measured by J. C. S. Costa et al. ([Opt. Mater. 58, 51 (2016)](https://doi.org/10.1016/j.optmat.2016.03.041)). [The page](https://iagolirapasssos.github.io/vello-tb/organic/) has every molecule.

| Gaps of organic molecules | Reference | VelloTB |
|---|---|---|
| Eight molecules, against the extended Hückel of RDKit, largest difference (eV) | | 0.0004 |
| 29 optical gaps, mean error, nothing fitted (eV) | | 0.62, always too low |
| The same with K = 1.9, chosen on these data (eV) | | 0.28 |
| Correlation with the optical gaps; DFT of the paper: 0.96 | | 0.84 |
| Order of the oligoacenes and of the oligothiophenes | | the same |
| Gap from Al to In in the quinolinates | falls 0.05 eV | rises 0.03 eV |
| Al(qNO2)3 (eV) | 2.81 | 1.60 |

`papers/vogl.velo`, `papers/tmd.velo` and `papers/light.velo` repeat three more papers. The pages [vogl](https://iagolirapasssos.github.io/vello-tb/vogl/), [tmd](https://iagolirapasssos.github.io/vello-tb/tmd/) and [light](https://iagolirapasssos.github.io/vello-tb/light/) have every number.

| Semiconductors and light | Reference | VelloTB | Agrees |
|---|---|---|---|
| Energies at Γ, 16 semiconductors, [Vogl et al. (1983)](https://doi.org/10.1016/0022-3697%2883%2990064-1), Table 2 | | equal to 0.01 eV | yes |
| X1c of Si (eV), the same table | 1.13 | 1.63 (the minimum, on the way to X, is 1.17) | no |
| Valence step Ge/GaAs, universal model (eV) | 0.50 | 0.48 | yes |
| Share of d orbitals at K, valence, WS2, [Silva-Guillén et al. (2016)](https://doi.org/10.3390/app6100284) | 0.94 | 0.94, with V_pdσ = 4.911 instead of the printed 7.911 | yes |
| Start of the light, MoS2 and WSe2 (eV) | 1.72, 1.29 | 1.75, 1.35 | yes |
| Height of the first step of the light, MoS2 (e²/h) | 0.39 | 2.22 (theory of a massive Dirac cone: 1.57) | no |
| Bands of MoS2, Wannier model with 11 orbitals, distance to DFT (meV), [Ghosh et al. (2025)](https://doi.org/10.1103/PhysRevB.111.125203) | 40 | 33 | yes |
| Shift current of the same model against our DFT, likeness from -1 to 1 | | 0.5 | in part |

## Original study: strain in ribbons of opened C60

`papers/strain/*.yaml` are the 20 inputs of [our article](https://iagolirapasssos.github.io/vello-tb/strain/), each with tight binding and DFT on the same atoms. `papers/strain-read.velo` puts the results together and `papers/strain-rule.velo` compares the slopes of 16 levels with a sum over bond orders. Six of the cases were repeated with GPAW: the gaps differ by 0.007 eV at most. The lattice constant of graphene is 2.490, 2.469 and 2.472 Å with 680, 850 and 1000 eV, so lengths of carbon need about 850 eV (the automatic cutoff is 820 eV).
