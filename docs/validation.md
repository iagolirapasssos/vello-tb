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
| Forces against differences of the energy | 10⁻⁴ eV/Å or better | | |

Not checked against outside data yet: `.skf` files from real DFTB+ sets, `vasprun.xml` and `DOSCAR` from real runs (the readers were tested with small files written for the tests), and thermopower.

## A published paper, calculated again

`papers/unfolded.velo` builds the ribbons and sheets of opened C60 of Phys. Rev. B 95, 195124 (2017) and repeats its tight-binding study (one π orbital, −3 eV between neighbours). The widths where the gap closes agree with the paper: n = 7 for l-AB and o-AB, n = 5 for o-AA. [The page of results](https://iagolirapasssos.github.io/vello-tb/results/) shows every band, state and gap beside the DFT values.
