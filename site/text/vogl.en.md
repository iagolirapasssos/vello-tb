# Sixteen semiconductors with thirteen numbers each: the sp³s∗ model of 1983

> In 1983 P. Vogl, H. P. Hjalmarson and J. D. Dow published a small tight-binding model for silicon and fifteen other semiconductors [@vogl1983]. It is still in use. Here the tables of that paper go into VelloTB as they are printed, and we check whether they give back the numbers that the paper promises.

[[downloads]]

**The original:** [P. Vogl, H. P. Hjalmarson and J. D. Dow, *A semi-empirical tight-binding theory of the electronic structure of semiconductors*, J. Phys. Chem. Solids **44**, 365 (1983)](https://doi.org/10.1016/0022-3697%2883%2990064-1). The model, the parameters and the ideas belong to the authors, and so does the credit. **This page is not new research. It exists only to show the precision of the tool.** To use the model in a work of yours, cite their paper.

No figure of the original was copied. The plots, the words and the code are ours, and the values of the paper are cited beside the calculated ones.

## 1. The result in one table

[[table:summary]]

The tables of the paper are right, with one exception: a wrong sign for ZnTe, explained in section 5. The few differences come from the model itself and not from the program: they appear where the paper compares with another calculation and the model does not get there.

[[projects]]

## 2. The model

Each atom has five orbitals: s, three p, and a higher s called s∗. Only the four nearest neighbours count. With two atoms in the cell, the matrix is 10 by 10:

[[eq:bloch]]

The anion $a$ and the cation $c$ are joined by four sums of phases, one for each combination of signs of the neighbours:

[[eq:factors]]

VelloTB does not use these ready formulas. It adds neighbour by neighbour, for any structure, with the integrals of Slater and Koster [@slater1954]. The paper writes the hoppings already added over the four neighbours, so they have to be converted:

[[eq:convert]]

This conversion is the only arithmetic between Table 1 of the paper and our model. If it were wrong, nothing below would agree.

@@ In the IDE: **Model > Choose a model**, and look for the titles with *sp3s∗ (Vogl)*. All sixteen are there: C, Si, Ge, Sn, SiC, AlP, AlAs, AlSb, GaP, GaAs, GaSb, InP, InAs, InSb, ZnSe and ZnTe.

## 3. Why there is an s∗

Without s∗, the model gets the valence bands right and the conduction bands wrong. In GaP the true gap is indirect: the lowest empty energy is at X. An sp³ model with first neighbours puts it at Γ.

[[fig:excited]]

The s∗ sits above everything and pushes down the p levels of the conduction band near X and L. The gap of GaP goes from {{gap_sp3}} eV, direct, to {{gap_sp3s}} eV, at X. The authors themselves say that s∗ is a device, made to get the edges of the conduction band right with few numbers.

## 4. Where the numbers come from

The paper solves the equations backwards. The known energies at Γ and X give the hoppings. Two examples:

[[eq:fits]]

The differences between the two atoms come from the energies of the free atoms:

[[eq:levels]]

That is why the model gives back almost exactly the energies used in the fit. The whole check, with energies measured from the top of the valence band:

[[table:levels]]

- **Γ, all sixteen:** equal to Table 2 in every case, to the same two decimals.
- **X, conduction, compounds:** also equal. This is what s∗ adjusts.
- **X, valence (X₁ and X₃):** here our calculation with s∗ falls up to {{valence}} eV below Table 2. Without s∗ the agreement is exact. The paper fits these levels in the sp³ model and then adds s∗ without redoing the fit.
- **X, conduction, C, Si, Ge and Sn:** Table 2 has {{si_table}} eV for silicon, and the model gives {{si_x}} eV at X. The printed number is not the energy at X. It is close to the minimum of the conduction band, which in silicon lies on the way from Γ to X: {{si_low}} eV, at {{si_at}} % of the way.

[[fig:silicon]]

## 5. A wrong sign for ZnTe

In Table 1, the s energy of zinc in ZnTe appears as 0.9350 eV. With that value the model does not give back the energies of the paper's own Table 2. With −0.9350 it does: Γ₁ at −13.31 and 2.56 eV, as printed. Almost certainly a minus sign is missing on the page. The model `znte-sp3s` of VelloTB uses the negative value.

With the right sign, one difference is left in ZnTe: X₃ of the conduction band gives {{znte}} eV, and the table has 6.94 eV. The paper sets one of the couplings of s∗ to zero in this case, and then nothing can take the level there.

## 6. The density of states of GaP

[[fig:dos]]

The three regions of the valence band are there: the s band of phosphorus from −13 to −10 eV, the peak at −7 eV and the wide p part up to the top. The paper shows the same division and compares it with photoemission measurements.

## 7. The inverse square law

The hoppings change little from one material to another when each is multiplied by the square of the bond length $d$, a rule that comes from Harrison [@harrison1999]:

[[eq:scaling]]

[[fig:scaling]]

The lines are the means that the paper gives. Carbon, SiC and the compounds of zinc stray the most.

## 8. The universal model

If the hoppings depend only on $d$, and the energies only on the atoms, a semiconductor can be put together with nothing fitted to it. One rule is missing, for the sums:

[[eq:sums]]

[[fig:universal]]

The universal model of GaP gets the shape of the valence bands right. The conduction bands come out wrong: the gap is {{gap_universal}} eV instead of {{gap_sp3s}}. The paper says the same: the model is for comparing materials and not for gaps.

The interesting comparison is the top of the valence band measured from the vacuum, which has a closed formula in the model:

[[eq:top]]

[[fig:tops]]

The difference between two materials says how much the band jumps at the junction between them:

[[table:offsets]]

Three of the five values are within 0.02 eV of the ones in the paper, and the other two within 0.08 eV. Ours use nothing beyond equation (eq:top) and Tables 2 and 3. The likely cause of the differences is the reading: the paper tells the reader to take these values from a plot.

## 9. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Bands of GaP (section 3) | **New > Gallium phosphide (Vogl)** | Already set: Bands, and Density of states with a width of 0.12 eV | Light, Total energy and Conductance are already off |
| Bands without s∗ | The same project. In **Model > Hoppings > P-Ga**, write 0 in “s∗p sigma” and “ps∗ sigma” | Bands | The rest |
| GaAs or another of the sixteen | **New > Gallium arsenide (Vogl)**, or **Model > Choose a model > Its material too** | Bands; in **Study > k-points**, path `L-G-X-K-G` | Spin-orbit, in **Model > Physics to include**: the model does not have it |
| Energies at Γ and X (section 4) | Any of the sixteen | Bands, with the path `G-X`, and download the table of the plot | The rest |
| Universal model (section 8) | The project of GaP. Change the energies in **Model > Orbitals of each element** and the hoppings in **Hoppings** to the values of the equations | Bands and Density of states | The rest |

Then press **Run**. The gap and where it lies appear at the top of **Results**. To save the numbers of each curve, use the download button of the plot.

## 10. The code

GaAs with the numbers of the paper written by hand. Paste it into the **VelloScript** tab of the IDE, or run it on your computer:

[[code:short]]

The program that made every number of this page, with the sixteen materials, is [papers/vogl.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/vogl.velo). It runs in a few seconds with `npx velo run --release papers/vogl.velo`.

## 11. What the model does not do

- **The valence bands and the first conduction band are the part to trust.** The higher the band, the less it means.
- **It has no spin-orbit coupling.** The paper gives a table to add it. In GaSb it raises the top of the valence band by about 0.3 eV.
- **It gives no total energies or forces**, so it cannot relax a structure.
- **The geometry is fixed.** The numbers are for the bond length of the crystal. For a stretched bond, use the inverse square law in **Model > Hoppings > With distance**.

[[references]]
