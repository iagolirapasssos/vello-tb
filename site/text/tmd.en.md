# MoS₂, MoSe₂, WS₂ and WSe₂: the bands and the light of a 2016 paper, worked out again

> In 2016 J. Á. Silva-Guillén, P. San-Jose and R. Roldán published tight-binding parameters for four semiconductors one layer thick and calculated the light they absorb [@silva2016]. Here the tables of that paper go into VelloTB as they are printed. The bands agree, one number of the table seems to be a misprint, and the height of the absorption does not agree.

[[downloads]]

**The original:** [J. Á. Silva-Guillén, P. San-Jose and R. Roldán, *Electronic Band Structure of Transition Metal Dichalcogenides from Ab Initio and Slater–Koster Tight-Binding Model*, Appl. Sci. **6**, 284 (2016)](https://doi.org/10.3390/app6100284), published under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence. The model, the parameters and the conclusions belong to the authors, and so does the credit. **This page is not new research. It exists only to show the precision of the tool.** To use the model in a work of yours, cite their paper.

The plots, the words and the code are ours. Where a curve says “paper”, we read the points from Fig. 5 of the original.

## 1. The result in one table

[[table:summary]]

[[projects]]

## 2. The model

Each layer has a plane of metal (Mo or W) between two planes of sulfur or selenium. The model takes the five d orbitals of the metal and the three p orbitals of each of the other two atoms: eleven in all.

The mirror in the plane of the metal splits the eleven into two groups that do not mix. The group of six holds the valence and conduction bands:

[[eq:basis]]

The paper writes the matrix in blocks, with the bonds between metal and chalcogen and between equal atoms in neighbouring cells:

[[eq:blocks]]

[[eq:parts]]

The matrices $t_i$ come from seven integrals of Slater and Koster [@slater1954]: $V_{pd\sigma}$, $V_{pd\pi}$, $V_{dd\sigma}$, $V_{dd\pi}$, $V_{dd\delta}$, $V_{pp\sigma}$ and $V_{pp\pi}$. VelloTB uses the same seven, plus the five energies of each material, and puts together the whole matrix of eleven orbitals neighbour by neighbour. It does not use the ready formulas of the appendix, so this is an independent check.

@@ In the IDE: **Model > Choose a model**, and look for *11 orbitals (Silva-Guillen)*. In a program they are called `mos2-sk`, `mose2-sk`, `ws2-sk` and `wse2-sk`.

## 3. The bands

[[fig:bands]]

All four have a direct gap at K, as the paper says. Spin-orbit coupling acts inside each atom:

[[eq:soc]]

It separates the two valence bands at K, much more in tungsten than in molybdenum:

[[table:gaps]]

## 4. Which orbitals make each band

The paper insists on one point: getting the energies right is not enough, the orbitals of each state must be right too. The share of each orbital is

[[eq:share]]

The values of the model in the paper are in parentheses. $d_2$ adds $d_{xy}$ and $d_{x^2-y^2}$, and $d_0$ is $d_{3z^2-r^2}$:

[[table:shares]]

The largest difference is {{share}}, in WSe₂. In the other three the numbers are those of the paper.

## 5. A wrong digit in WS₂

Table 2 of the paper has $V_{pd\sigma}=7.911$ eV for WS₂. In the other three materials the value lies between 3.7 and 5.8 eV. With 7.911 the model does not give back even the results of the paper itself:

[[table:misprint]]

[[fig:misprint]]

With 4.911 everything falls into place. The first digit was probably changed in print. The arXiv version has the same 7.911, and we could not ask the authors. The model `ws2-sk` of VelloTB uses 4.911.

## 6. The light

The conductivity says how much light the layer absorbs at each energy. It is the Kubo formula, as in the paper, with the sum taken over both spins:

[[eq:light]]

Near the gap it rises in two steps. The first, A, comes from the upper valence band; the second, B, from the lower one, set apart by the spin-orbit coupling:

[[fig:steps]]

Here each curve of the paper was multiplied by one number, written beside the title, so that the shapes can be compared. The ripples of our curves on the steps come from the mesh of $\mathbf k$ points, which is finite. The places of the steps agree:

[[table:onsets]]

## 7. The height does not agree

Without the change of scale the difference is large:

[[fig:heights]]

The main peaks appear at similar energies, because those depend only on the bands. But our conductivity is larger, by a factor that goes from about 2, at the peaks, to about 15, and changes from one material to another.

We checked our height in two ways.

**With theory.** Near the gap the electrons at K behave like Dirac particles with mass, and the height of the first step does not depend on the material. There are two valleys, with one spin in each, and at the edge the absorption is twice that of graphene for each cone:

[[eq:step]]

Our first step lies between {{low}} and {{high}} $e^2/h$. That is a little more, as expected when the bands are not perfect cones. In the paper it lies between 0.1 and 0.4.

**With a DFT of our own.** We calculated MoS₂ with DFT, with no tight binding. A little above the gap the conductivity is {{dft}} $e^2/h$, and the model gives {{sk}}, both without spin-orbit coupling. In the paper, after the second step, it is about 0.9. The details are on [another page](../light/).

Our height is above the DFT, but on the same scale as the DFT and the theory. That is why we trust it. We do not know where the one in the paper comes from. It may be a matter of units or of the scale of the plot, and only the authors can answer. Their conclusions about the steps do not depend on it.

## 8. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Bands and light of WS₂ (sections 3 and 6) | **New > Light on WS2** | Already set: spin-orbit, Bands and Light up to 3.5 eV, with 351 points, width 0.02 eV, a mesh 4 times the main one and only the polarization along x | The rest is already off |
| Another material | The same project. In **Model > Choose a model**, find the material and press **Its material too** | Check that **Model > Physics to include > Spin-orbit coupling** and **Study > Light** are still on | The rest |
| Gap without spin-orbit (section 3) | The same project | Bands | **Model > Physics to include > Spin-orbit coupling** |
| Share of each orbital (section 4) | The same project | **Study > Bands > Options > Colors of the bands: Each orbital** | Spin-orbit |
| The printed number, 7.911 (section 5) | The same project. In **Model > Hoppings > S-W**, write 7.911 in “pd sigma” | Bands | Spin-orbit |

Then press **Run**. The plot of the light is in **Results**, in units of $e^2/4\hbar$. To turn it into $e^2/h$, multiply by $\pi/2$.

## 9. The code

[[code:short]]

@@ This program runs in the **VelloScript** tab of the IDE and on your computer.

The program that made every number of the page is [papers/tmd.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/tmd.velo): `npx velo run --release papers/tmd.velo bands` and `npx velo run --release papers/tmd.velo light MoS2`.

## 10. What this comparison shows and what it does not

- **It shows** that the matrix put together neighbour by neighbour gives the same bands and the same orbitals as the formulas of the paper.
- **It shows** that the places of steps A and B come out right.
- **It does not show** the measured spectrum. In these materials the electron and the hole attract each other strongly, and light is absorbed in peaks below the gap, the excitons. Neither the paper nor this calculation has them.
- **The gap is the DFT one**, smaller than the real one, because the parameters were fitted to it.

[[references]]
