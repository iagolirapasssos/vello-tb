# Good bands, wrong light: which tight-binding model works for optics?

> In 2025 A. Ghosh, A. M. Schankler and A. M. Rappe showed that a tight-binding model can get the bands right and the light wrong [@ghosh2025]. We did the comparison again for one layer of MoS₂, with a DFT of our own and seven models in VelloTB. Their conclusion holds. For this page the program gained a new, optional calculation: the current that light makes by itself in the material.

[[downloads]]

**The original:** [A. Ghosh, A. M. Schankler and A. M. Rappe, *Choosing tight-binding models for accurate optoelectronic responses*, Phys. Rev. B **111**, 125203 (2025)](https://doi.org/10.1103/PhysRevB.111.125203). The question, the way of comparing and the conclusion belong to the authors, and so does the credit. **This page is not new research. It exists only to show the precision of the tool.** To write about the subject, cite their paper.

No figure of the original was copied, and no curve of it was read. Everything in the plots was calculated here, the DFT reference included. From the paper we cite only the numbers of Table I.

## 1. The result in one table

[[table:summary]]

[[projects]]

## 2. The reference: a DFT of our own

The paper uses Quantum ESPRESSO and does not publish the wave functions. So we did our own DFT, with the program GPAW [@gpaw2024]: PBE functional, plane waves of 400 eV, a mesh of 24 by 24 points and 48 bands. The gap at K is {{gap}} eV. Spin-orbit coupling was left out, as in the paper.

Everything below is compared with that calculation. It is not the experiment: DFT gives too small a gap, and none of these calculations has the attraction between electron and hole.

## 3. The seven models

- **Eleven orbitals, Wannier.** The five d of molybdenum and the three p of each sulfur, taken from our DFT. In two versions: with all the hoppings, and only up to second neighbours.
- **Five orbitals, Wannier.** Only the d ones, also in two versions.
- **Three bands.** The model of Liu and coworkers, with $d_{z^2}$, $d_{xy}$ and $d_{x^2-y^2}$ and hoppings up to third neighbours [@liu2013].
- **Five bands.** The one of Wu, Qu and MacDonald, which adds $d_{xz}$ and $d_{yz}$ [@wu2015].
- **Eleven orbitals, Slater-Koster.** The one of Silva-Guillén and coworkers, with seven hoppings and five energies [@silva2016]. It has [a page of its own](../tmd/).

The Wannier models [@marzari1997] come out of the wave functions themselves. We project the DFT states on atomic orbitals $g_j$, make the result orthogonal and add the phases:

[[eq:wannier]]

The paper goes one step further and looks for the most compact Wannier functions. We stop at the projection.

## 4. The bands: almost all are right

The error is the mean distance to the DFT over the whole zone:

[[eq:bands]]

[[fig:bands]]

[[table:models]]

If the choice were made by the bands alone, the models with three and five bands would look excellent: {{three}} and {{five}} meV in the two bands around the gap.

## 5. The light: the order changes

Absorption depends on how the states change with $\mathbf k$, and not only on the energies:

[[eq:velocity]]

[[fig:sigma]]

The Wannier model with eleven orbitals follows the shape of the DFT, with a peak about a third higher. The three-band one comes out too high over the whole range and puts a peak near 3.3 eV, where the DFT has a valley. Its two bands are good and its states are not: sulfur is missing, and it takes part in the states next to the gap.

The error of the light is measured in the visible range:

[[eq:error]]

[[fig:scatter]]

If good bands ensured good light, the points would climb together from left to right. They do not. The Slater-Koster model with eleven orbitals has the worst bands of the group and one of the best lights, because it was fitted to the orbitals too.

## 6. The current that light makes

In a crystal with no centre of inversion, light moves the electrons to one side with no voltage applied. This is the *shift current* [@sipe2000]. Its size is

[[eq:shift]]

with the same convention as Ibañez-Azpiroz and coworkers [@ibanez2018]. The vector $\mathbf R_{cv}$ says how far the centre of the charge moves when the electron jumps from the valence to the conduction band:

[[eq:vector]]

It depends on the phases of the states, so it is the hardest test:

[[fig:shift]]

- **Eleven orbitals, Wannier:** the one most like the DFT, but only in part. The likeness between the curves is {{shift11}}, on a scale where 1 is equal.
- **Five orbitals, Wannier:** the curves are not alike, and the size comes out too large.
- **Slater-Koster, eleven orbitals:** it gets the light right, but the current has the wrong sign near 2.6 eV and is too large.
- **Three and five bands:** the sign is wrong, and the peak is about {{times}} times the one of the DFT.

The paper finds the same order. There the current of the eleven-orbital model agrees better than ours. Part of the difference must come from our Wannier functions, which are less compact, and from the position of the orbitals, which we take as points. We also noticed that the DFT changes a little with the number of bands used in the sum.

The models with three and five bands give exactly the same light. The mirror in the plane of the metal separates $d_{xz}$ and $d_{yz}$ from the other three orbitals, and light in the plane does not join the two groups.

@@ In VelloTB the current comes from `shift_at`, in `tb_analysis`, with the second derivative of the Hamiltonian, which a model with few bands needs for the sum to close. The tests of the library compare it with numerical derivatives and check that it vanishes in a crystal with inversion.

## 7. What was added to the program

The shift current is new and **comes turned off**. Without it, nothing changes in your projects. To turn it on:

- **In the IDE:** **Study > Light**, choose **On**, open **Options** and mark the direction. The first letter is that of the current, and the other two, of the light. Here it is *yyy*.
- **In the project file:** `study: {optics: {on: true, shift: [yyy]}}`.

The light of Wannier90 models is also new. It does not start by itself, because the files do not say the shape of the orbitals, only the centre. Choose **On** in **Study > Light**.

## 8. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Three bands: light and current (sections 5 and 6) | **New > Current made by light in MoS2** | Already set: Bands, Light up to 8 eV with 401 points, width 0.1 eV, mesh 24 × 24 × 1 with factor 1, polarization along x, and *yyy* | The rest is already off |
| Five bands | The same project, with **Model > Choose a model > MoS2, five bands (Wu)** | The same | The rest |
| Slater-Koster | The same project, with **MoS2, 11 orbitals (Silva-Guillen) > Its material too** | The same | **Model > Physics to include > Spin-orbit coupling**, if it is on |
| Wannier, eleven orbitals | The same project. Then **Model > Models from files > Wannier90 _hr.dat**, and choose together `mos2-11-all_hr.dat`, `mos2-11_centres.xyz` and `mos2.win`. In *Electrons in these bands*, write 14 | **Study > Light: On**, with *yyy* | The rest |
| Wannier, five orbitals | The same, with `mos2-5-all_hr.dat` and `mos2-5_centres.xyz`, and 2 electrons | The same | The rest |
| Only up to second neighbours | The files with `nnn` in the name | The same | The rest |

Then press **Run**. The plots **Optical conductivity** and **Shift current** are in **Results**, with a button to download the numbers.

[[files]]

## 9. The code

The three-band model, with the current turned on:

[[code:short]]

The same with a file of Wannier90, to run on your computer:

[[code:files]]

The seven models and the comparisons are in [papers/light.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/light.velo), the DFT in [papers/light-gpaw.py](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/light-gpaw.py), and the Wannier files in [papers/wannier](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/wannier).

## 10. What this comparison shows and what it does not

- **It shows** that the error of the bands is no guide for choosing a model for light, as the paper says.
- **It shows** that having every orbital of the gap matters more than having many hoppings.
- **It does not show** the numbers of the paper one by one. The DFT, the mesh (24 by 24 instead of 400 by 400) and the width (0.1 instead of 0.02 eV) are different.
- **It is not the measured spectrum**, where excitons rule.

[[references]]
