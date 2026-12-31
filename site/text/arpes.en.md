# Photoemission of graphene: an experiment repeated on the computer

> When light pulls electrons out of graphene, each state of the bands shows up with its own brightness. In October 2026, C. Schmitt and coworkers measured that brightness with linear and circular light, and showed that it can serve as a gauge for other experiments [@schmitt2026]. Here the graphene figures of that work are calculated with VelloTB and put beside the measured points.

[[downloads]]

**The original:** [C. Schmitt, H. Kirschner, J. Erhardt, L. Gehrig, P. Keßler, K. Strauß, M. Spring, B. Liu, S. Enzner, A. Gottwald, V. Feyer, T. Kim, C. Cacho, C. Jozwiak, A. Bostwick, E. Rotenberg, L. Plucinski, F. S. Tautz, R. Claessen, S. Soubatch and S. Moser, *Turning graphene into an intensity gauge for Angle-Resolved Photoemission Spectroscopy*, Phys. Rev. Research 8, 043081 (2026)](https://doi.org/10.1103/7ddz-xy1y), published under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. The samples, the measurements, the method and the conclusions belong to the authors, and so does all the credit. **This page is not new research. It exists only to show how precise the tool is.** To write about the subject, cite their paper.

No figure of the original was copied. The pictures and the words are ours. The points marked “measured” are values that we read from the plots of the paper. The raw data of the authors are in [the repository of the University of Würzburg](https://doi.org/10.58160/uaabat31rcvf42nu) and were not used here.

## 1. The result in one table

[[table:summary]]

The last column matters. Rows with “no” are predictions: nothing from the experiment went into them. Rows with “yes” use the waves that the authors measured, and test only our part of the work: the bands, the interference between the atoms and the geometry of the light.

**In one sentence:** with the measured waves the program repeats the experiment; with the carbon atom alone it gets the first change of sign of the circular light right and misses the other two.

## 2. What is measured

A photon of energy $h\nu$ comes in, and an electron goes out with what is left. The direction in which it leaves tells the momentum it had in the crystal:

[[eq:energy]]

$W$ is the work function and $\mathbf G$ is a vector of the reciprocal lattice. The detector counts electrons, and the count mixes three things: the response $\chi$ of the detector, the flux of photons and the cross section of the material:

[[eq:measured]]

The cross section is the physics, and it is what the program calculates. The geometries of the paper:

- **NI:** the light comes along the normal of the sample.
- **FWD and BWD:** the light comes at 45°, and the electron leaves to one side or the other.
- **Circular light:** at 65° from the normal, along Γ–M.

## 3. The sheet

This is the usual graphene, with one $p_z$ orbital on each atom and $t=2.7$ eV:

[[eq:secular]]

$\mathbf n_j$ are the three first neighbours. The two parts $c_A$ and $c_B$ say how much of the state is on each atom of the cell, and with which sign. This is the complete code of the structure:

[[code:sheet]]

[[projects]]

## 4. How bright each state is

The amplitude adds what leaves each orbital. If the waves of the two atoms arrive together the state is bright, and if they arrive opposed it goes dark:

[[eq:intensity]]

$\boldsymbol\epsilon$ is the electric field of the light and $\mathbf M_a$ is the dipole of orbital $a$. From an orbital $\ell_0$, light leads only to waves with $\ell_0+1$ and $\ell_0-1$ [@goldberg1981]. From $2p$ come one wave $s$ and one wave $d$, each with its own size $R_\ell$ and phase $\delta_\ell$:

[[eq:dipole]]

[[eq:radial]]

Here $u(r)$ is the radial shape of the orbital and $w_\ell(r)$ is the wave that leaves. The paper calls the two sizes $|g|$ (wave $s$) and $|f|$ (wave $d$), as in an earlier work of the group [@kern2023], and $\Delta\sigma$ is the difference of phase between them.

## 5. The wave that leaves the atom

The experiment measures $|g|$, $|f|$ and $\Delta\sigma$. Can they be calculated with no data at all? The program solves the carbon atom from scratch, with density functional theory [@vosko1980]:

[[eq:atom]]

The total energy comes out as {{total}} hartree, the same as in the NIST table to the fifth decimal [@kotochigova1997]. Then it solves the wave that leaves, in the potential of the same atom:

[[eq:wave]]

A fast electron feels less exchange than electrons at rest. We use the form of Hara [@hara1967], in which $\eta$ compares its speed with that of the others:

[[eq:exchange]]

The result, with a single scale factor for the pair $s$ and $d$:

[[fig:waves]]

**Here the lone atom fails.** In the measurement the wave $s$ almost vanishes near 43 eV, where the wave $d$ has its maximum. It is a minimum of the kind that Cooper described [@cooper1962]. In the free atom both curves are smooth and the wave $d$ is always the larger one; in the measurement $s$ leads almost everywhere. The authors reach the same conclusion: the surroundings of the atom in the solid change the wave that leaves.

The phase tells a similar story:

[[fig:phase]]

Ours crosses zero at {{flip}} eV, or at {{flip_ground}} eV with the exchange of the ground state. The paper finds zero at 32 eV. After that, the measured phase climbs to $2\pi$ at 62 eV, and that of the atom does not.

The cloud of the orbital comes closer. The paper fits its DFT density with a hydrogen-like orbital and finds a nuclear charge of 2.8:

[[eq:cloud]]

Our atom, with none of their data, gives **{{z}}** when the wave $rR(r)$ is compared, and {{z_shell}} when the charge in each shell is compared:

[[fig:cloud]]

The number depends on what is fitted. With the density $R^2$ alone, which weighs more near the nucleus, it comes out as {{z_bare}}. Our cloud is tighter there than that of a single charge.

With a single charge the waves that leave are Coulomb waves, and the paper shows their squares:

[[fig:coulomb]]

The points of the paper fall on the curve on the left, with a mean difference of {{push}}. It belongs to an electron **pushed away** by the nucleus, which is the sign of the formula as printed. With the electron pulled by the ion, the physical case, the minimum of the wave $s$ disappears, as the right side shows. We could not repeat the phase curve of Fig. 11(a) from the printed formulas. It may be a convention that we did not identify, and only the authors can tell.

The program has four choices for this wave: `atom` (the atom solved here, the default), `hydrogen` (one charge), `plane` (a plane wave) and `measured` (the table read from the paper, for carbon only).

## 6. The horseshoe

A cut 1.35 eV below the crossing of the bands is almost a circle around K, with a radius of {{small}} to {{large}} Å⁻¹. The detector does not see the whole circle. On one side the waves of the two atoms cancel [@shirley1995], and a horseshoe is left:

[[fig:horseshoe]]

The dashed line is the contour of the band. The paper follows the intensity along it, by the angle $\beta$, for each energy. First the measurement:

[[fig:beta-read]]

The calculation with the measured waves:

[[fig:beta-ours]]

And with the free atom alone:

[[fig:beta-atom]]

In the BWD case the difference is plain to see: the dark stripe near 43 eV comes from the minimum of the wave $s$, and the free atom does not have it. The numbers say the same. This is the mean distance between the calculated and the measured shapes, with each row of energy from 0 to 1:

[[table:miss]]

- **BWD:** {{back}} with the measured waves, against {{back_atom}} with the free atom.
- **NI:** {{normal}}. Adding the scattering by the three first neighbours brings it to {{normal_near}}.
- **One caveat:** with the light along the normal only the wave $d$ counts. The $|f|$ of Fig. 5 gives a bright band narrower in energy than the measured map. That is why the measured wave does not beat that of the atom in NI.

## 7. Circular light

Circular light adds the two polarizations a quarter of a turn apart. The dichroism compares the two hands:

[[eq:light]]

Near K, the signal comes from the meeting of the waves $s$ and $d$:

[[eq:sine]]

So the dichroism measures the phase, which linear light does not show. With two equal waves and a phase of $\pm\pi/2$, the corners of the zone are blue on one side and orange on the other, and the colors swap with the sign of the phase:

[[fig:geometric]]

[[fig:shift]]

**With the energy, the color changes three times.** The paper sees it at 32, 55 and 62 eV:

[[fig:dichroism]]

- **With the measured waves,** our changes fall at the three energies, because the phase came from them. The test here is the shape of the curve between the changes. The narrow dip at 43 eV is the minimum of the wave $s$.
- **With the free atom,** the first one comes at {{flip}} eV and the others do not appear.
- **With scattering in the whole sheet,** as many times as needed, the change moves to {{flip_layer}} eV. The value depends a lot on the potential chosen between the atoms, so we do not count it as a prediction.
- **The heights cannot be compared.** The values of the paper reach ±1 and the text does not explain the scale. Our maximum is 0.64, and we multiplied the curves so that they fit in the same plot.

At 47 eV the phase is far from zero, and each corner has one color. Near 55 eV the phase is a multiple of $\pi$, and the colors change in nature:

[[fig:at47]]

The bands along K–M–K′ show the passage:

[[fig:cuts]]

## 8. When the neighbours show up

At 60 eV the signal of the phase almost vanishes. What is left comes from the electron that hits the neighbouring atoms before it leaves, the Daimon effect [@daimon1993,boban2025]. In the program, the wave that leaves, $\mathbf D_0$, meets the other atoms once, or as many times as needed [@beeby1968]:

[[eq:scatter]]

$G$ takes the wave from one atom to another, and $t_\ell$ says how each atom turns it. The potential between the atoms adds the clouds of the neighbours [@mattheiss1964]. With phase zero and only the first neighbours, each corner gets two halves of opposite colors, and they swap when the energy crosses the point K, as in Figs. 3(c) and 4 of the paper:

[[fig:slices]]

@@ In the IDE: **Study > Photoemission (ARPES) > Scattering by the other atoms**. It is off by default.

## 9. With the light in the plane of K

If the light comes along Γ–K, two corners lie in its plane. There, by symmetry, the two hands give almost the same, and the corner loses its color:

[[fig:corner]]

[[fig:nine]]

This is the pattern of Fig. 9 of the paper, measured at the ALS with 90 eV.

## 10. Graphene as the gauge

This is the central idea of the paper. If the cross section of graphene is known, measuring graphene and another material in the same machine takes the detector and the beam out of the account:

[[eq:gauge]]

We calculated the cross section of graphene in the geometry of the beamline I05 of Diamond, with light at 50° from the normal, added over a disk of 0.2 Å⁻¹ around K. Then we did the sums of the paper again with their intensities:

[[fig:gauge]]

- **Graphene:** our curve is, on average, {{gauge}} away from that of the paper, on a scale from 0 to 1. With the free atom the difference is {{gauge_atom}}.
- **Beam and detector:** the peak at 43.7 eV and the rise after 60 eV come out in both. The levels differ because the zero of the axes of Figs. 12(a) and 12(b) is not printed.
- **Indenene:** the cross section comes out with its maximum near 52 eV and its minimum near 62 eV, as in the paper.
- **One choice of ours:** the paper does not say from which side of K the light comes. One side gives their curve and the other does not. We use the one that does.

The bands of graphene in that geometry, with linear light:

[[fig:six]]

**What was not calculated:** the bands of indenene, in Fig. 6(a). The paper gives no model for them, and we did not want to make one up.

## 11. Noise and pieces

The paper cleans the maps by splitting each one in pieces, from the strongest to the weakest, with the singular value decomposition:

[[eq:svd]]

We did the same with **our** map and noise made on the computer, for 41 turns of the sample:

[[fig:pieces]]

[[fig:like]]

In our case two pieces already hold {{like2}}% of the picture and eight hold {{like8}}%. In the measurement it takes eight to go past 90%. A real map has more detail than our noise.

## 12. The code

A short program, with each step of this page:

[[code:short]]

@@ In the IDE, open **Study**, turn on **Photoemission (ARPES)** and run. The result has the bands as the detector sees them and a map at one energy. Photon, light, angles, wave and scattering are under **Options**. It is off by default, and without it nothing changes in the other studies. In the project file it is `study.arpes`.

The program that made every number of the page is [papers/arpes.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/arpes.velo).

## 13. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| The horseshoe (section 6) | **New > Graphene in photoemission** | Already set: Photoemission (ARPES) with photons of 34.4 eV, linear p light at 45°, wave *measured in graphene (2026)*, map at −1.35 eV around K | Bands in 3D, energy, phonons and Light are already off |
| Circular light over the whole zone (section 7) | **New > Circular light on graphene** | Already set: 47 eV, *dichroism: left minus right*, map at −1.2 eV around Γ | The same |
| The free atom (sections 6 and 7) | Either of the two | **Options > Wave of the electron that leaves: worked out from each atom** | The same |
| The neighbours (section 8) | Either of the two | **Options > Scattering by the other atoms: once, by the first neighbours** | Go back to *none* to compare |
| Another photon energy or map energy | Either of the two | **Options > Photon energy** and **Energy of the map** | The same |
| Calibration curve and noise (sections 10 and 11) | Only on the computer | `npx velo run --release papers/arpes.velo gauge` and `npx velo run --release papers/arpes.velo pieces` | – |

Then press **Run**. The bands as the detector sees them and the map are in **Results**.

## 14. What this comparison shows and what it does not

- **It shows** that the bands and the interference between the atoms, together with the measured waves, repeat the maps and the calibration curve of the paper.
- **It shows** that the atom solved here is exact for an atom: its energies are equal to those of NIST.
- **It does not show** that the experiment can be left out. The minimum at 43 eV and the changes at 55 and 62 eV do not come from the free atom, and scattering in the sheet does not bring them back safely.
- **Our graphene is alone.** Theirs lies on silicon carbide, with hydrogen or indium under it.
- **The measured points** were read from pictures, with an error of a few percent of the height of each plot.

[[references]]
