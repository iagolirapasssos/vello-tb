# Penta-graphene: the published tight-binding models beside ours

> Nguyen, Vu and Tran published a tight-binding model for penta-graphene in 2020 [@nguyen2020]. Here the same material is calculated with VelloTB, and each question of that work is put to our model: neighbours, on-site energies, overlap, electric field and Seebeck coefficient.

[[downloads]]

**The original:** [T.-K.-Q. Nguyen, T.-T. Vu and V.-T. Tran, *Tight-binding description for the electronic band structure of penta-graphene*, Semicond. Sci. Technol. **35**, 095037 (2020)](https://doi.org/10.1088/1361-6641/ab98d9). The fitted model and the results of that paper belong to its authors, and the credit is theirs. This page is not new research. It is here only to show how accurate the tool is, with calculations, graphs and code of our own.

We read only the abstract of the 2020 paper, because the full text is behind a paywall. So this page does not repeat its tables or compare curve with curve. The numbers of the other works come from open texts, and every number marked “VelloTB” was calculated here.

## 1. The material

Penta-graphene is a sheet of carbon made only of pentagons, proposed in 2015 [@zhang2015]. The cell is a square of 3.64 Å with six atoms of two kinds. Two of them, C1, have four neighbours and lie in the middle plane. The other four, C2, have three neighbours and form pairs, half of them 0.6 Å above the plane and half 0.6 Å below.

[[fig:structure]]

[[projects]]

The whole structure, atom by atom, in VelloScript. It is the same sheet that the button above opens:

[[code:sheet]]

## 2. What the work of 2020 did

According to the abstract, the authors built a model with parameters fitted to first-principles calculations. They compared it with earlier models, added neighbours further away and tested how the on-site energies, the hoppings and the overlap change the bands. They chose a set that repeats the bands near the Fermi level and used it with a vertical electric field. Two results stand out: the field changes the gap a lot, and the intrinsic Seebeck coefficient is about 67 times that of graphene.

## 3. The same equation, with numbers from another place

Both models solve the same equation:

[[eq:secular]]

The difference is in $t$ and $s$. In the fitted model they are parameters, changed until the bands look like those of DFT. In ours they come from the orbitals of carbon:

[[eq:helmholz]]

The shapes and energies of the orbitals are the ones that Kienle, Cerda and Ghosh fitted to graphene, with $K=2.8$ [@kienle2006]. **Nothing was fitted to penta-graphene.** So what follows is a prediction, and it can be wrong.

## 4. Bands and gap

[[fig:bands]]

[[table:gaps]]

Our gap is direct, at Γ, and the edges of both bands sit almost entirely on the C2 atoms: {{top}}% in the valence band and {{bottom}}% in the conduction band. The value is close to common DFT calculations and to the model of Bravo and coworkers [@bravo2018]. It is below the hybrid functional and G₀W₀, which correct the gap that common DFT underestimates. The model with one π orbital on each C2 atom [@stauber2016] gives a much larger gap, and its authors shift the bands by 2.3 eV to compare them with DFT.

## 5. One ingredient at a time

These are the three questions of the 2020 work, put to our model.

[[fig:range]]

- **Neighbours.** With only the first neighbours the gap is {{near}} eV. It falls by half when the second shell enters, rises again with the third and stops changing after some 4 Å. Cutting too early gives a wrong number that looks fine.
- **Overlap.** With the same hoppings and $S=1$, the gap goes from {{gap}} to {{plain}} eV. The overlap is not a detail in this material, and an orthogonal model only gets it right because its hoppings were fitted to make up for it.
- **On-site energies.** Shifting the C1 atoms by 1 eV changes the gap by only {{shift}} eV, because the band edges live on the C2 atoms.

## 6. An electric field across the sheet

A vertical field changes the energy of each atom with its height:

[[eq:field]]

where $2h=1.2$ Å is the distance between the two layers of C2. At 1 V/Å the two are 1.2 eV apart, and the gap falls:

[[fig:field]]

This agrees with what the abstract of 2020 says. In our model the gap goes from {{gap}} to {{f1}} eV at 1 V/Å and to {{f2}} eV at 2 V/Å. These are strong fields, and here the charge does not move to screen them. With that screening the effect should be smaller.

## 7. The Seebeck coefficient

Without scattering, the thermopower depends only on the number of open channels $M(E)$, which the bands give:

[[eq:thermo]]

[[fig:seebeck]]

At 300 K the calculated peak is {{peak}} µV/K in penta-graphene and {{graphene}} µV/K in graphene, a ratio of {{ratio}}. The abstract of 2020 says 67. The ratio has a simple origin. In a semiconductor the peak follows the gap,

[[eq:peak]]

and graphene has no gap to make it grow. By the same rule, a ratio of 67 asks for a gap near 3.6 eV. That is our own estimate, since we do not know the gap of that model. Such a large Seebeck coefficient does not promise a good thermoelectric either, because in the middle of the gap there is almost no current.

## 8. Which model to use

| | Fitted model (2020) | VelloTB, from the orbitals |
|---|---|---|
| Where the numbers come from | a fit to the bands of penta-graphene | orbitals of carbon, fitted to graphene |
| Near the Fermi level | made to be right | a gap of {{gap}} eV, with no fit |
| Another geometry or a strain | depends on how the parameters change with distance | the hoppings are worked out again for each distance |
| Other materials | needs a new fit | 62 elements, with less accuracy |
| Overlap | tested in the paper | always included |

To repeat the bands of this sheet, a fitted model is better. For ribbons, tubes, defects or a strained sheet, ours already gives a first answer. The two meet: whoever has the table of the paper can paste it into the program.

## 9. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Bands and gap (section 4) | **New > Penta-graphene** | Already set: Bands and Density of states, path `G-X-M-G` | The rest is already off |
| Neighbours (section 5) | The same project | **Model > Range and basis > Radius**, with *rc* from 2 to 6 Å, one value at a time | The rest |
| Without overlap (section 5) | The same project | Bands | **Model > Range and basis > Orbitals that overlap** |
| Electric field (section 6) | The same project | **Study > Sweep of the gap: On**. In Options, *Field along z (V/Å)*, from 0 to 2, step 0.5. For a single field, **Model > Fields and charge > Ez** | Density of states, to go faster |
| Seebeck (section 7) | Only on the computer | `npx velo run --release papers/penta.velo`. In the IDE, Conductance is for wires and ribbons, not for sheets | – |

Then press **Run**. The values of a paper go in through **Model > Hoppings > Paste values already calculated**.

In VelloScript, the gap against the field takes a few lines:

[[code:field]]

The program that made every number of this page is [papers/penta.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/penta.velo).

[[references]]
