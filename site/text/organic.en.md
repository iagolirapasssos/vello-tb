# Gaps of 30 organic molecules: measured, DFT and tight binding

> In 2016, J. C. S. Costa and coworkers used light to measure the gap of 28 molecules of OLEDs, solar cells and transistors, and compared them with DFT [@costa2016]. Here the same molecules are calculated with the extended Hückel model that already comes with VelloTB, with no change to the program and nothing fitted. The model gets almost every trend right and the value of the gap wrong.

[[downloads]]

**The original:** [J. C. S. Costa, R. J. S. Taveira, C. F. R. A. C. Lima, A. Mendes and L. M. N. B. F. Santos, *Optical band gaps of organic semiconductor materials*, Opt. Mater. **58**, 51 (2016)](https://doi.org/10.1016/j.optmat.2016.03.041). The measurements, the DFT calculations and the conclusions belong to the authors, and so does all the credit. **This page is not new research. It exists only to show how precise the tool is, with its errors in plain view.** To write about the subject, cite their paper.

No figure of the original was copied. The drawings and the words are ours. The “measured” and DFT values are cited from Tables 2 to 5 of the paper.

## 1. The result in one table

[[table:trends]]

**In one sentence:** of the ten trends in the table, eight appear, and the gap comes out {{miss}} eV below the measured one on average.

That is what to expect from this method. Extended Hückel was made to show shapes and trends [@hoffmann1963]. The program itself says, in the words of the model, that gaps can be off by 1 eV or more.

## 2. What the paper measures

Each substance was dissolved in chloroform, and the spectrum shows which light it absorbs. The optical gap comes from the wavelength where the absorption begins:

[[eq:edge]]

There are four families:

- **Oligoacenes:** benzene rings fused in a line, from naphthalene to pentacene, and rubrene.
- **Oligothiophenes:** chains of two to six rings with sulfur. In the α ones the rings join beside the sulfur, in the β ones they do not.
- **Triphenylamines:** nitrogens with three rings, used to carry positive charges.
- **Quinolinates:** three ligands around Al, Ga or In. Alq₃ is the classic molecule of OLEDs.

Pentacene and α-6T do not dissolve enough. For pentacene the paper cites the mean value of films, and for α-6T only the DFT one.

## 3. The molecules

The paper keeps its geometries in the supporting information, which we did not use. The ones here are ours, relaxed with another program, GFN2-xTB [@bannwarth2019]. The file of each one is in [papers/molecules](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/molecules), and the program that made them is [papers/organic-shapes.py](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/organic-shapes.py).

The shape matters. With a simpler geometry, from a force field, the gaps of the 21 molecules without a metal change by 0.18 eV on average, and by up to 0.4 eV in the worst case. That is less than the error of the model, but it is not zero.

[[projects]]

## 4. The model

Each atom brings its s and p orbitals, and the levels of the molecule come from the same equation as in the rest of the program:

[[eq:secular]]

The orbitals have a simple form, with one number $\zeta$ and one energy $E_i$ for each. The overlap is an integral, which the program works out:

[[eq:orbital]]

The hopping is proportional to the overlap, by the rule of Wolfsberg and Helmholz [@wolfsberg1952] in the form of Ammeter and coworkers [@ammeter1978]:

[[eq:helmholz]]

with $K=1.75$, the value of Hoffmann. The energies and the $\zeta$ are the general table of the method, the same for any molecule. The gap is the distance between the last filled level and the first empty one:

[[eq:gap]]

As a check, eight of the molecules were also calculated with the extended Hückel of RDKit, another program. The gaps agree to 0.0004 eV. So the errors below belong to the method and not to a mistake in the calculation.

## 5. All the gaps

[[fig:ladder]]

[[table:all]]

The model is below the measured value for every molecule. Its correlation with the {{known}} known values is {{like}}. That of the DFT of the paper is {{dft_like}}, and it errs to the other side: it lies {{dft_over}} eV above the optical gap on average.

## 6. The size of the molecule

The larger the molecule, the more the electrons spread and the smaller the gap. The paper shows this in two families, and so does the model:

[[fig:chain]]

- **Thiophenes:** the curve has the right shape. The order of the six measured ones, α and β together, is the same.
- **Acenes:** the order is right too, but the curve is {{acenes}} eV too low, the worst error among the families.
- **For carbon only:** the model `graphene-pz-strain`, made for graphene, has one orbital on each atom and hoppings that follow the length of each bond. For the acenes it is {{stretched}} eV below the measured gap, better than the general model. It has no parameters for sulfur or metals, and is not meant for these molecules with nitrogen.

## 7. Against the peak of the light

Fig. 6 of the paper sets the DFT gap against the energy of the last absorption peak. We drew it again with both calculations:

[[fig:peaks]]

The points of DFT fall near the line. Ours follow the same direction, about {{peak}} eV below, and scatter more: the distance goes from {{peak_least}} to {{peak_most}} eV.

## 8. Where the model fails

**The nitro groups.** In the paper, nitro hardly changes the gap. In our calculation it falls from {{al}} to {{alno2}} eV with aluminium, and to {{inno2}} eV with indium. The first empty level shows why: {{nitro}} % of it lies on the nitro groups. The likely explanation is that the general table gives oxygen and nitrogen energies that are too low for this group, and the model does not let the charge move to correct that.

**The change of metal.** The measured gap falls a little from Al to Ga and to In: 2.79, 2.76 and 2.74 eV. Ours rises: {{al}}, {{ga}} and {{in}} eV. The DFT of the paper rises too: 3.07, 3.14 and 3.28 eV. In our calculation the metals have almost no part in the two levels at the edge, {{metal}} % of each at most. They act only by moving the ligands. These are differences of hundredths of an eV, smaller than the error of the method.

**Bromine.** The measured gap of Al(qBr)₃ is 0.04 eV larger than that of Alq₃. Ours is smaller. Here too the measured difference is very small.

**The value of the gap.** The model treats each electron alone, with general hoppings. Also, light does not measure the distance between two levels. The electron and the hole attract each other, and the optical gap is smaller than the distance between the levels of a theory that includes the repulsion between electrons [@bredas2014]:

[[eq:exciton]]

Neither B3LYP DFT [@becke1993] nor extended Hückel calculates $E_{\text{bind}}$. Comparing either of them with light is an approximation, and part of the agreement may be one error that hides another.

## 9. One number in the IDE

The $K$ of the rule (eq:helmholz) is a field of the IDE. With a larger $K$ every hopping grows, and so does the gap. This is what happens to the mean error:

[[fig:setting]]

With $K=1.9$ the mean error falls from {{miss}} to {{miss19}} eV, and to {{thio19}} eV in the thiophenes. That is a fit: we chose the number by looking at the measurements, and it does not count as a prediction. It does not solve everything either. The acenes stay {{acenes19}} eV too low, and ask for a larger $K$ than the thiophenes. No single value suits the four families.

@@ In the IDE: **Model > Hoppings > K**. It starts at 1.75.

## 10. The color

The program also works out which light the molecule absorbs, from its levels:

[[eq:light]]

[[fig:light]]

The color moves to the red when the molecule grows, as in Figs. 4 and 5 of the paper. But these are not the measured curves. The peaks are shifted to lower energies. The ripples of anthracene and tetracene are missing too, because they come from the vibrations of the molecule, which are not in this calculation.

## 11. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Gap and absorption of one molecule (sections 4 to 6 and 10) | **New > Anthracene**, **Terthiophene** or **Alq3** | Already set: Light up to 6 eV with polarization along x, y and z, and States on the atoms | Total energy is already off |
| The other 27 molecules | **Structure > Files > Open XYZ, CIF, POSCAR**, with a file from [papers/molecules](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/molecules). In **Model > Choose a model**, *Any element, from its orbitals (extended Hückel)* | **Study > Light: On**, with x, y and z marked, and **States on the atoms: On** | **Total energy** |
| Share of the nitro groups in the first empty level (section 8) | One of the molecules with nitro, as above | **States on the atoms**, seen at Γ | The rest |
| Gap with K = 1.9 (section 9) | Any of them | **Model > Hoppings > K**, with 1.9 | The rest |
| Mean error against K (section 9) | Only on the computer | `npx velo run --release papers/organic.velo setting` | – |

Then press **Run**. The gap appears at the top of **Results**.

## 12. The code

A short program, with the whole molecule written atom by atom:

[[code:short]]

@@ In the IDE: **New > Anthracene**, **Terthiophene** or **Alq3**, then **Run**. For another molecule, open an XYZ file in **Structure > Files** and choose **Any element, from its orbitals (extended Hückel)** in **Model**.

The program that made every number on this page is [papers/organic.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/organic.velo).

## 13. What this comparison shows and what it does not

- **It shows** that a general model, with nothing fitted, orders molecules of the same family well.
- **It shows** that the size of the molecule, the α or β form and the twist are well described.
- **It does not show** that the model gives the gap of a new molecule. An error of 0.6 eV is the difference between absorbing blue light and absorbing yellow light.
- **It is no good** for comparing metals, nor for groups that pull a lot of charge, such as nitro.
- **For a value to trust**, use time-dependent DFT or the measurement.

[[references]]
