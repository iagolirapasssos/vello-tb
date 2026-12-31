# Goldene and its ribbons: a DFT paper repeated with tight binding

> Goldene is a sheet of gold one atom thick. In October 2026, F. M. de Vasconcelos and coworkers calculated with DFT the properties of the nanoribbons cut from it [@vasconcelos2026]. Here every figure and table of that work is calculated again with VelloTB.

[[downloads]]

**The original:** [F. M. de Vasconcelos, K. A. L. Lima, P. V. Silva, E. C. Girão, A. C. Dias, D. S. Galvão and L. A. R. Junior, *Electronic, structural and magnetic properties of goldene nanoribbons*, arXiv:2610.30010 (2026)](https://arxiv.org/abs/2610.30010). The ideas, the structures, the DFT calculations and the conclusions about the material belong to the authors, and all the credit is theirs. **This page is not new research. It exists only to show the precision of the tool.** To write about goldene, cite their paper.

No figure of the original was copied. The drawings, the curves and the words are ours. The points marked “DFT” are values that we read from the graphs of the paper, so that you can see the difference.

## 1. The result in one table

[[table:summary]]

The paper uses DFT, with the SIESTA program, and gives no tight-binding parameters. So there was a fit, and the last column says what went into it. The real test is in the rows with “no”: widths that the model never saw stay within {{free}} eV of the curves of the paper, on average.

## 2. The structures

Goldene is a triangular lattice: each atom has six neighbours, 2.59 Å away. The ribbons have two cuts. In N-A, armchair, N counts the lines of atoms and the edge is straight. In N-Z, zigzag, the edge steps in and out.

[[fig:structures]]

[[projects]]

This is the complete code of the structures, in VelloScript. `goldene()`, `armchair(n)` and `zigzag(n)` give the sheet and the 29 ribbons of the paper:

[[code:structures]]

@@ In the IDE, the **VelloScript** tab takes this code, and **New project** already has four of these structures. The geometries are ideal ones: the paper has no table with its relaxed positions.

## 3. The model

Each gold atom has nine orbitals, 6s, 6p and 5d, and eleven electrons. The bands come from the usual equation, with overlap:

[[eq:secular]]

Hoppings and overlaps have the form of Mehl and Papaconstantopoulos [@mehl1996], one for each of the ten kinds of bond $\gamma$ ($ss\sigma$, $pd\pi$, $dd\delta$ and so on):

[[eq:pairs]]

The energy of each orbital depends on how many neighbours the atom has, and that is why the edge differs from the middle:

[[eq:onsite]]

Two sets of numbers are used:

- **`gold-nrl`**, published in 1996 for bulk gold [@mehl1996]. Nothing was changed. It gives total energies and is used in section 4.
- **`goldene`**, made here. We started from the numbers of 1996 and changed them so that the bands go through the points read from the paper, for four ribbons and the sheet:

[[eq:fit]]

The second term keeps the numbers from going far from the original ones. The ribbons 3-A, 6-A, 4-Z and 8-Z went in. The other 25 are predictions.

@@ Both are in the list of models of the IDE and in `tb.MODELS`. The second one is only for flat gold: it gives no energies and does not suit bulk gold.

## 4. Cohesive energy

This is the energy that each atom gains when the structure forms:

[[eq:cohesive]]

The model of 1996 gives {{cohesion}} eV per atom for the sheet, and the paper gives −4.66 eV. The absolute value does not agree: the methods are different, and the energy of the isolated atom weighs a lot in it. The useful comparison is how much more each ribbon costs than the sheet:

[[fig:energy]]

- **Armchair:** the curve of 1996 follows the one of the paper at every width, from {{a2}} eV in 2-A to {{a12}} eV in 12-A, with no fit.
- **Odd zigzag:** it also agrees, with {{z19}} eV in 19-Z.
- **Even zigzag:** here there is a difference. In the paper the even ribbons make a second curve, much higher, that hardly comes down. In our calculation even and odd widths follow one curve.

With the cost shared by all the atoms, a wide ribbon should come close to the sheet, even or odd, so we expected a single curve. We do not know where the second one comes from. Only the authors can tell.

## 5. The sheet

[[fig:sheet]]

The mean distance between our bands and the points of the paper is {{sheet}} eV. The 5d bands are almost all below the Fermi level, the zero of the graphs, and a wide band of 6s and 6p character crosses it. Goldene is a metal.

The density of states adds up the levels, and the projection uses the Mulliken charge [@mulliken1955] of each group $g$ of orbitals:

[[eq:dos]]

[[fig:surface]]

## 6. Armchair ribbons

They are all metals, as in the paper. The ribbons 3-A and 6-A went into the fit, and 9-A and 12-A are predictions.

[[fig:armchair-bands]]

The densities of states of the same four, with the part of the 5d and 6s orbitals:

[[fig:armchair-dos]]

Where are the states that conduct? The size of the circle is the weight of each atom in the states within 0.05 eV of the Fermi level:

[[fig:armchair-local]]

The 5d density of an edge atom is narrower than that of a middle atom, because it has fewer neighbours:

[[fig:armchair-places]]

The charge in each 5d orbital comes from the same sum, up to the Fermi level:

[[eq:mulliken]]

The values of the paper are in brackets:

[[table:armchair]]

The two calculations agree on the main point: the edge has more 5d electrons than the middle. Our totals are up to 0.2 electrons larger. The Mulliken charge depends on the basis, so the absolute numbers need not be the same.

## 7. Zigzag ribbons

Here is the only clear gap: {{gap4}} eV in 4-Z, against 0.77 eV in the paper. In 8-Z it is almost nothing, {{gap8}} eV against 0.04 eV, and then it is gone.

[[fig:zigzag-bands]]

The gap at each width:

[[fig:gap]]

The densities of states:

[[fig:zigzag-dos]]

In the two ribbons with a gap, the circles show the states around it, on each side. In the others, those of the Fermi level:

[[fig:zigzag-local]]

The 5d density of the edge and of the middle:

[[fig:zigzag-places]]

And the electrons in each 5d orbital, with those of the paper in brackets:

[[table:zigzag]]

The code for the bands, the Fermi level and the gap:

[[code:bands]]

## 8. Spin

The paper finds three magnetic ribbons: 5-Z, 8-Z and 13-Z. To repeat this the model needs an exchange energy. The form of Stoner [@stoner1938] was added to the library. In it each electron feels the moment $m_i$ of its atom:

[[eq:stoner]]

It has a single parameter. We use $I=1.62$ eV, the value that gives the magnetic energy of 5-Z in the paper:

[[eq:emag]]

[[fig:spin-bands]]

[[fig:spin-atoms]]

- **5-Z:** the moment is {{m5}} μB in each cell, the same as in the paper, with {{e5}} meV. The gap is {{down5}} eV for spin down and {{up5}} eV for spin up, against 0.09 and 0.73 eV.
- **13-Z:** it is magnetic in both calculations, but our moment is smaller, {{m13}} μB against 0.82 μB, and so is the energy, {{e13}} meV against −22.8 meV.
- **8-Z:** our magnetic state exists, but lies {{e8}} meV above the ordinary one. In the paper it lies 5.5 meV below.
- **What does not agree:** our model also makes 6-Z ({{e6}} meV) and 15-Z ({{e15}} meV) magnetic and, by 1 or 2 meV, 10-Z and 20-Z. In the paper they are not.

[[table:spin]]

A positive value means that the state without spin has the lower energy. The asterisk marks the loops that did not converge completely.

These are a few meV in each cell, much less than the error of the bands. **For magnetism this model is a first hint, and DFT has the last word.**

[[code:spin]]

@@ In the IDE: **Model > Physics to include > Hubbard U**, then **How it acts > Exchange I on the moment of the atom**. It is off by default, and without it nothing changes in other studies.

## 9. Every width

These are the figures of the supplementary material. First the armchair ribbons, from 2 to 12 lines:

[[fig:armchair-all]]

The zigzag ones, from 3 to 20 lines, without spin:

[[fig:zigzag-all]]

And with spin, with the moment of each one:

[[fig:spin-all]]

## 10. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| The sheet (section 5) | **New > Goldene** | Already set: Bands, Density of states and States on the atoms, path `G-M-K-G` | The rest is already off |
| An armchair ribbon (section 6) | **New > Armchair ribbon of goldene**, which is 8-A | Bands and Density of states, path `G-X` | The rest is already off |
| A zigzag ribbon (section 7) | **New > Zigzag ribbon of goldene**, which is 4-Z | The same | **Model > Physics to include > Hubbard U**, already off |
| Another width (section 9) | **VelloScript** tab, with the code of section 2 and `armchair(12)` or `zigzag(20)` | The same | The same |
| Spin (section 8) | **New > Magnetic ribbon of goldene**, which is 5-Z | Already set: Hubbard U, *Exchange I on the moment of the atom*, I = 1.62 eV, ferromagnetic start, mesh 48 × 1 × 1, smearing 0.01 eV | To compare with the state without spin, turn Hubbard U off and run again |
| Cohesive energy (section 4) | The same ribbon, with **Model > Choose a model > Gold spd with total energy (NRL)** | **Study > Total energy: On**, with *Model for energies* on automatic | Hubbard U |

Then press **Run**. The magnetic moment appears at the top of **Results**. The whole programs are in [papers/goldene-structures.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-structures.velo), [goldene-bands.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-bands.velo) and [goldene-spin.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene-spin.velo), the same ones shown in sections 2, 7 and 8.

## 11. What this comparison shows and what it does not

- **It shows** that, with a fit to one sheet and four ribbons, the program predicts the bands of wider ribbons with a mean error of {{best}} to {{free}} eV. Each calculation takes seconds on an ordinary computer.
- **It does not show** that tight binding replaces DFT. It learns from it. The fitted numbers carry the choices of the original calculation.
- **A second DFT differs too.** Our own PBE calculation of the sheet with plane waves, with the GPAW program, gave 5d bands 0.6 to 0.9 eV deeper than those read from the paper, with the same shape. The methods use different bases and pseudopotentials. That is more than the error of our fit.
- **The points of the paper** were read from images, with an error of some 0.02 eV in the bands and 0.02 eV per atom in the cohesive energy.

Everything can be repeated with [papers/goldene.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/goldene.velo), which made all the numbers of this page.

[[references]]
