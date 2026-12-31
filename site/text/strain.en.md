# Strain in semiconducting nanoribbons of opened C₆₀: a bond-order rule checked with DFT

> We calculate how strain along the axis changes the bands of three semiconducting nanoribbons made of pieces of opened C₆₀ (l-AB, l-BB and o-AA), with the 7-AGNR as a control. The same structures, relaxed with DFT, were studied with DFT-PBE and with a tight-binding model of one orbital per carbon, with no fitted parameter. The change of each level next to the gap comes out of a short sum: the bond order of the state in each bond, times how much that bond grows. In DFT, the gap of l-AB grows 40 meV and the one of l-BB grows 61 meV for each 1% of stretching, and the one of o-AA only 10 meV. The rule gets the direction of 15 of the 16 levels right and, with a single factor of 1.13, the size with a typical error of 9 meV for each 1%. The gap of l-AB and l-BB is ruled by the long bonds that join the molecules: they are the ones that stretch most.

*Manuscript not yet reviewed by other researchers.*

[[downloads]]

## 1. Introduction

A sheet of graphene has no gap. Cut into nanoribbons it gains one, which depends on the width and the edges [@son2006], and today these ribbons are made atom by atom on metals [@cai2010]. Rings that are not hexagons open more options. Ribbons with squares and octagons [@liu2017] and ribbons with pentagons at the edges [@xu2021] have already been made.

In 2017 we proposed another family: ribbons and sheets built with the two molecules that are left when a C₆₀ opens [@lira2017]. They have pentagons and hexagons and, depending on how they are joined, they are semiconductors with gaps from 0 to 1.5 eV. Later, the nanotubes made of the sheets of this family were studied too, also in an electric field [@silva2019].

What happens when these ribbons are stretched is not known. The question is practical, because a ribbon on a substrate is almost never at its natural length. For armchair graphene ribbons the answer is known: the gap goes up and down in a zigzag with strain [@sun2008,lu2010,li2010], and the effective mass follows the gap [@tayo2014]. In conjugated polymers stretching also opens or closes the gap, and the nodes of the frontier orbitals explain the direction [@bhattacharjee2024].

The work closest to ours is from 2026 and deals with the 4–5–6–8 ribbon, which has rings of four, five, six and eight sides [@gomes2026]. Its gap grows with stretching, and a tight binding whose hopping falls with distance follows the DFT. There, every point is calculated. Here we look for a rule that gives the direction and the size of the change from the ribbon without strain.

We searched journals and arXiv, up to December 2026, for works on the opened C₆₀ family. We found the two cited above, and neither deals with strain in the ribbons. That is the part we study here, with two questions:

- How do the gap, the band edges and the masses of these ribbons change with strain?
- Can the change be predicted from the orbitals of the ribbon without strain alone, without repeating the calculation?

## 2. Methods

### 2.1 The ribbons

[[fig:cells]]

The three opened C₆₀ ribbons are made of naphthalene units joined by pentagons and hexagons. The names are the ones of the 2017 paper. The edges carry hydrogen. The 7-AGNR is the control, because its answer is already known. The strain $\varepsilon$ changes the period along the axis, from −4% to +4% around the starting period, in five points. At each point the atoms were relaxed with the period fixed. In the two larger ribbons, l-BB and o-AA, the relaxation under strain started from the atoms already relaxed, stretched.

### 2.2 DFT

We solve the Kohn-Sham equations [@hohenberg1964,kohn1965]

[[eq:ks]]

with the PBE functional [@perdew1996], the norm-conserving pseudopotentials of Goedecker, Teter and Hutter [@goedecker1996,hartwigsen1998,krack2005] and plane waves up to 850 eV. The program is the DFT module of VelloTB, written in VelloScript after the open code **eminus** [@eminus2025], [github.com/wangenau/eminus](https://github.com/wangenau/eminus), with ideas of **DFTK** [@dftk2021], [github.com/JuliaMolSim/DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl). It repeats 22 reference energies published with eminus. There are 8 Å of empty space around each ribbon, and the forces left are below 0.02 eV/Å.

### 2.3 Tight binding

Each carbon comes in with one $p_z$ orbital, and only first neighbours talk to each other:

[[eq:tb]]

[[eq:hop]]

The law of the distance and its exponent are the ones of Pereira, Castro Neto and Peres [@pereira2009]. **No number was fitted to the ribbons.**

### 2.4 The same settings in the two methods

[[table:settings]]

## 3. The rule

If the ribbon stretches a little, each bond changes its length and, with it, its hopping. To first order the energy of state $n$ changes by the mean value of the change of the Hamiltonian, which is the Hellmann-Feynman theorem [@feynman1939]. In tight binding this becomes a sum over the bonds:

[[eq:rule]]

with the bond order of that state, in the sense of Coulson [@coulson1939],

[[eq:order]]

It reads directly:

- $dt/dd$ is positive, because the hopping is negative and weakens with distance.
- In a **bonding** bond of the state ($p>0$), stretching **raises** the energy.
- In an **antibonding** bond ($p<0$), stretching **lowers** the energy.
- A bond whose length does not change does not count.

The gap changes by the difference between the two states:

[[eq:gap]]

The $p_{ij}$ come from a single calculation, on the ribbon without strain. The $dd_{ij}/d\varepsilon$ are the ones of the DFT, because the atoms do not follow the cell to the letter (section 4.5).

## 4. Results

### 4.1 At rest

The total energy at each point gives the stiffness and the period at rest of each ribbon. We fitted the five points with

[[eq:energy]]

Here $L$ is the period, $\varepsilon_0$ is the strain of lowest energy and $Y_\mathrm{1D}$ is the stiffness: the force, in nanonewtons, that would double the length if the ribbon were a perfect spring.

[[table:rest]]

[[fig:bands]]

The bands next to the gap are all π: the out-of-plane orbitals weigh more than 95% in the four levels we follow. Without strain the gaps are close to the ones we published in 2017 with another program [@lira2017]: 1.27 against 1.30 eV in l-AB, 0.81 against 0.89 eV in l-BB and 0.74 against 0.74 eV in o-AA. In l-AB and l-BB the gap is direct, at Γ. In o-AA it is indirect, from Γ to X. Tight binding gives gaps 0.35 to 0.40 eV larger in these three, and 0.12 eV smaller in the 7-AGNR.

### 4.2 The gap against strain

[[fig:gap]]

Each ribbon answers in its own way:

- **7-AGNR:** in DFT the gap rises until about 0% and then falls, because two pairs of levels cross. This is the known zigzag [@sun2008,lu2010,li2010]. In tight binding the crossing is near −4%, so its curve only falls.
- **l-AB:** the gap grows over the whole range, from 1.02 to 1.43 eV. Compressed beyond −3%, the ribbon goes from a direct to an indirect gap, because the top of the valence moves from Γ to X. Tight binding does not show this change down to −4%.
- **l-BB:** the gap grows almost in a straight line, from 0.57 to 1.05 eV, and stays direct.
- **o-AA:** the gap hardly changes: it goes from 0.72 to 0.80 eV and stays indirect.

### 4.3 The four levels around the gap

The gap mixes two levels and may change place in the Brillouin zone. So we follow the levels one by one: valence and conduction at Γ and at X. In the 7-AGNR we follow the two pairs at Γ, which cross.

[[fig:levels]]

All the DFT levels go down together from the vacuum when the ribbon stretches: by 42 to 47 meV for each 1% in the 7-AGNR, l-AB and l-BB, and 17 in o-AA. This common part does not change the gap, and a model with a fixed site energy does not have it. It was taken out of the plots. The dashed lines are the rule (eq:rule), multiplied by a single number, 1.13, the same for all 16 levels.

In the three ribbons of opened C₆₀, two DFT levels cross inside the range: the conduction ones at X in l-AB, near 0%, the valence ones at X in l-BB, near +3%, and the conduction ones at Γ in o-AA, near +4%. In these cases we follow the state, not its place in the list.

The change of l-AB to an indirect gap can be read directly in the figure: under compression the valence at X rises 55 meV for each 1%, and the valence at Γ hardly moves.

### 4.4 Where the direction comes from

[[fig:orders]]

In l-AB, six bonds are longer than 1.45 Å. Four of them join one molecule to the next. They are also the ones that stretch most: 0.012 Å for each 1%.

- In the **conduction at Γ** they are bonding. Alone they add up to +38 of the +35 meV of the rule.
- In the **valence at X** they are antibonding and add up to −34 of the −35 meV.
- In the **valence at Γ** they pull −19 meV, and the short bonds of the naphthalene pull +18. The level stays still.

So the gap of l-AB grows because the conduction rises and the valence stays. In l-BB the story is the same and stronger: the long bonds add up to +41 of the +42 meV of the conduction, and −22 in the valence. In o-AA the long ones add up to +34 in the conduction at X, but the others take 22 away. Little is left, and the gap hardly changes.

### 4.5 The rule against the DFT

[[fig:slopes]]

[[table:slopes]]

The rule and the DFT agree on the direction in 15 of the 16 levels. The one that fails is the valence at Γ of o-AA, where both numbers are below 5 meV. The correlation is 0.96 and the typical error (root mean square), after the factor, is 9 meV for each 1%. The worst cases are the valence at X of o-AA and of l-AB, with an error of 16 meV.

The factor 1.13 says that the DFT levels move a little more than the simple model expects. It is the same as using β = 3.8 in place of 3.37. The whole tight-binding calculation, repeated at each strain, gives almost the same as the sum: first order is enough.

For the gap, which is the difference of two levels:

[[table:gaprate]]

The last column of the table of the levels shows what the rule would give if every atom just followed the cell. The slopes get larger, and a factor of 0.71 would be needed to correct them. Inside the ribbon the atoms rearrange and relieve part of the strain, as already seen in graphene [@debeule2025]. That is why it is worth using the relaxed lengths.

### 4.6 Effective masses

[[eq:mass]]

[[fig:mass]]

In l-AB and l-BB, while the gap is direct, the mass follows the gap: it is 0.11 to 0.15 electron masses for each eV of gap, for both kinds of carrier. This was already known for graphene ribbons [@tayo2014]. Stretching these two ribbons opens the gap and makes the carriers a little heavier.

In the 7-AGNR the mass jumps near 0%, when one pair of levels overtakes the other: from 0.12 to 0.35 for the holes. In o-AA the holes are heavy, and their mass falls from 1.17 to 0.51 between −4% and +4%.

## 5. Checks

- **Plane waves:** with 680, 850 and 1000 eV, the lattice constant of graphene comes out as 2.490, 2.469 and 2.472 Å. With 680 eV the bonds are 0.9% too long, so we used 850 eV.
- **Another program:** we repeated six cases with GPAW [@gpaw2024], which describes the core in another way, on the same atoms: l-AB at −4, 0, 2 and 4%, o-AA at 0% and the 7-AGNR at 4%. The largest difference in the gap is 0.007 eV. The levels next to the gap, measured from the vacuum, differ by 0.04 eV at most.
- **Same states:** with the functions of GPAW, we measured the overlap of each level next to the gap with the tight-binding state. It is 0.95 or more. This also confirms the changes of order in the conduction of l-AB, at X, and of o-AA, at Γ.
- **Forces:** on our atoms, GPAW still sees forces of up to 0.22 eV/Å. The two descriptions of carbon prefer slightly different lengths.

## 6. Limits

- PBE gives gaps smaller than the measured ones. The directions and the ratios between slopes should change little with another functional, but this was not tested.
- The ribbons are free. On a metal, charge transfer and the screening of the substrate change the gap.
- Strain goes up to 4%. Breaking was not studied.
- The factor 1.13 was obtained from these four ribbons. Before using it in others, it is good to check one case with DFT.
- The three ribbons have the smallest width of each kind.

## 7. Conclusion

Stretching opens the gap of the l-AB and l-BB ribbons, by 40 and 61 meV for each 1%, and hardly changes the one of o-AA. Compressing l-AB beyond 3% turns the gap from direct to indirect.

The answer comes from a short sum, with a single tight-binding calculation and the bond lengths: the bond order of each state, times how much the bond grows. It gets the direction of 15 of the 16 levels right. It also says where to look: at the long bonds that join the molecules. When they dominate the sum and the conduction is bonding there, stretching opens the gap.

This suggests a cheap test for new ribbons. Before running DFT at many strains, it is enough to look at the bond orders of the ribbon without strain.

## 8. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/). The steps below repeat one point. For another, change the ribbon and the strain.

| Step | Where | What to do |
|---|---|---|
| 1 | **New > Stretched ribbon of opened C60, two methods** | Opens l-AB at 2%, with everything in this table already on and off. To set it by hand, follow steps 2 to 8 |
| 2 | **Structure > Shape > Opened C60** | Choose the ribbon l-AB, l-BB or o-AA. For the 7-AGNR: **Ribbon**, armchair, width 7 |
| 3 | **Structure > Doping, defects and strain** | *Strain*, with xx = 2 (in %) |
| 4 | **Model > Choose a model** | *Graphene pz, hoppings that follow the distance* |
| 5 | **Study > Both, compared** | **Turn on**: the DFT runs beside tight binding |
| 6 | **Study > Options of the DFT** | PBE, *Cutoff* 850, *Empty space* 8, **turn on** *Relax the atoms with the DFT first* |
| 7 | **Study > k-points** | **Turn on** *Choose the Monkhorst-Pack mesh* with 4 × 1 × 1 (2 in l-BB, 8 in the 7-AGNR) and **turn on** *Move the mesh by half a step* |
| 8 | **Study** | **Turn off** density of states, light, transport, energy and phonons. **Leave on** bands and effective masses |
| 9 | **Run** | **Results** has the table *The two methods* and the plots side by side |

[[open]]

Each case took 3 to 40 minutes on 2 cores, so the executable or the cluster is worth using. The project file, which the IDE opens in **Project > Open a project**, is this one:

[[code:study]]

## 9. The code

A short program, for the **VelloScript** tab or for your computer:

[[code:short]]

The rule (eq:rule), the way it was used in the figures and tables:

[[code:rule]]

## 10. Data and credits

The 20 inputs are in [papers/strain](https://github.com/iagolirapasssos/vello-tb/tree/main/papers/strain). The program [strain-read.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/strain-read.velo) puts the results together in [strain.json](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/data/strain.json), with the relaxed atoms, the gaps, the levels and the masses. [strain-rule.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/strain-rule.velo) applies the rule.

The DFT uses the method and the reference values of eminus ([github.com/wangenau/eminus](https://github.com/wangenau/eminus), Apache-2.0) and ideas of DFTK ([github.com/JuliaMolSim/DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl), MIT). VelloTB is at [github.com/iagolirapasssos/vello-tb](https://github.com/iagolirapasssos/vello-tb).

[[references]]
