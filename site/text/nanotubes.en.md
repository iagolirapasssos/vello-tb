# Carbon nanotubes in magnetic fields: a paper calculated again

> In 1996 Hiroshi Ajiki and Tsuneya Ando worked out what a magnetic field across a carbon nanotube does to its electrons, first atom by atom and then with a theory of a few waves. Here every graph of that paper is calculated again with VelloTB. Each equation is explained, with the VelloScript code that does it and the place in the IDE where you can change it.

**The original:** [H. Ajiki and T. Ando, *Energy Bands of Carbon Nanotubes in Magnetic Fields*, J. Phys. Soc. Jpn. **65**, 505–514 (1996), doi:10.1143/JPSJ.65.505](https://doi.org/10.1143/JPSJ.65.505). The equations below keep its numbers, so that you can follow both side by side. The words, the code and the graphs are ours.

[[projects]]

## What came out

[[table]]

- All the graphs of the paper came out with the same shapes and scales, and its two theories agree with each other here as they do there.
- One number does not agree: the last line of the table. Our tight-binding and k·p results are equal to each other, and they also follow from the straight line of the paper's own Fig. 10, so we believe that the value printed in its text is a slip. We could not ask the authors.

## 1. The tube

A tube is a strip of graphene rolled up. Two whole numbers say which strip: the vector $\mathbf L = n\,\mathbf a_1 + m\,\mathbf a_2$ goes once around the tube. With $a = 2.46$ Å the lattice constant, its length, the length $T$ of the cell along the axis and the chiral angle are

$$L = a\sqrt{n^2 + nm + m^2}, \qquad T = \frac{\sqrt3\,L}{\gcd(2n+m,\,2m+n)}, \qquad \tan\eta = \frac{\sqrt3\,m}{2n+m}$$

The paper studies zigzag tubes, $(m,0)$, and armchair ones, $(m,m)$. It writes them with vectors 120° apart, $\mathbf L = n_a\mathbf a + n_b\mathbf b$, so its $n_a$ is our $n+m$ and its $n_b$ is our $m$. The remainder of $n-m$ divided by 3 decides everything about metals: $\nu = 0$ is a metal, $\nu = \pm1$ a semiconductor.

[[code:tube]]

**In the IDE:** Structure, Shape, Nanotube, then *n* and *m*.

## 2. One orbital on each atom

The electrons near the Fermi level live in the $p_z$ orbitals, which point out of the surface. The paper writes each state as a Bloch sum over the $2N$ atoms of the cell (eqs. 2.1 and 2.2) and keeps one number, the hopping $-\gamma_0$ between neighbours (eq. 2.8):

$$H_{ij}(k) = -\gamma_0 \sum_{\text{neighbours}} e^{ik\,(y_j - y_i)}, \qquad \gamma_0 = -\int \Phi_0^*(\mathbf r-\mathbf R_i)\,\mathcal H'\,\Phi_0(\mathbf r-\mathbf R_j)\,d\mathbf r$$

The energies are the eigenvalues of this matrix, $4m$ by $4m$ in a zigzag or armchair tube. The model *Graphene pz, first neighbours* is exactly this, with $\gamma_0 = 2.7$ eV.

There is one difference. VelloTB knows that on a curved surface the orbitals of two neighbours lean away from each other, and lowers the hopping a little. The paper does not. To get its model, choose *no angles* in **Model, Range and basis, Axes of the orbitals**, or write

```yaml
model: {use: graphene-pz, frames: scalar}
```

## 3. The magnetic field: Peierls' phase

A magnetic field enters through its vector potential $\mathbf A$, with $\mathbf H = \nabla\times\mathbf A$. In the field the orbital of an atom at $\mathbf R$ gains a phase (eq. 2.3), and when two orbitals meet the phases combine into one that sits on the bond. If the electrons stay close to their atoms, $\mathbf A$ can be taken at the middle of the bond (eqs. 2.4 to 2.7, and the appendix of the paper):

$$H_{ij} = -\gamma_0\, e^{ik(y_j-y_i)}\, \exp\left\{ \frac{ie}{\hbar}\,\frac{\mathbf A(\mathbf R_i)+\mathbf A(\mathbf R_j)}{2}\cdot(\mathbf R_j-\mathbf R_i) \right\}$$

So the field changes no hopping in size, only its phase. Around a closed path of atoms the phases add up to the flux inside it, in units of the flux quantum $h/e$, and this is what the electrons feel.

## 4. A gauge that keeps the cell small

Many potentials $\mathbf A$ give the same field. For a field along $z$ and a tube along $y$ the paper takes $\mathbf A = (0, Hx, 0)$, which does not change along the tube. The cell therefore stays the same for any field, and eq. 2.9 is what the computer solves:

$$H_{A_iB_j} = -\gamma_0 \exp\left\{ i\left[k + \frac{x_{A}+x_{B}}{2l^2}\right](y_{B}-y_{A}) \right\}, \qquad l = \sqrt{\frac{\hbar}{eH}}$$

The length $l$ is the radius of the smallest orbit of an electron in the field: 81 Å at 10 T. An electron with wave number $k$ feels $k + x/l^2$, a different wave number on each side of the tube.

VelloTB uses the same gauge for a field in any direction. The part across the tube has a potential along the axis, and the part along the tube has the round one, $\mathbf B\times\mathbf r/2$:

[[code:peierls]]

**In the IDE:** Model, Fields and charge. Before this page the field could only point along $z$, which in a tube is its own axis. Now *Direction* has *across the wire or tube*, and *Turn around the axis* chooses between an atom and the middle of a bond on top.

The same equation can be written by hand in a few lines. This program is in the VelloScript tab, under Examples, as *Nanotube in a magnetic field, matrix by hand*:

[[script:matrix]]

## 5. How strong is strong?

What counts is not the tesla but how many orbits fit in the tube. The paper uses two numbers: $L/2\pi l$, the radius of the tube over the radius of the orbit, and $HS/\phi_0$, the flux through one hexagon of area $S = \sqrt3a^2/2$ in flux quanta. They are related by

$$\left(\frac{L}{2\pi l}\right)^2 = \frac{1}{\sqrt3\,\pi}\left(\frac{L}{a}\right)^2 \frac{HS}{\phi_0}$$

One tenth of a quantum in each hexagon takes 7,900 T, far beyond any magnet. A thicker tube needs much less, because $L/2\pi l$ grows with its size: a tube 580 Å around reaches 1.15 at 10 T. That is why the paper gives everything in these units, and why small tubes in impossible fields say what happens in large tubes in real ones.

**In the IDE:** with a carbon nanotube open, *Fields and charge* shows both numbers beside the tesla. Type any of the three and the others follow.

## 6. Zigzag tubes: Figs. 3 to 7

The bands of the (24,0) tube while the field grows. Blue is tight binding, dashed orange the simplest k·p theory, explained below. As the field grows the bands at the Fermi level flatten: they turn into a Landau level, electrons that go around in circles on the top and on the bottom of the tube, where the field crosses the surface. The last panel is the extreme case of 0.2 quanta in each hexagon, where it matters whether the field passes through an atom (blue) or between two of them (green).

[[fig3]]

Close to the Fermi level there is a surprise. The simple theory says that a metallic tube stays a metal, but the atoms open a small gap (Fig. 4). Drawn against $L/2\pi l$ in units of $\gamma_0(a/L)^2$, that gap is one curve for tubes of any size (Fig. 5): it peaks at {{peak}} for $L/2\pi l = {{peak_at}}$ and disappears again when the Landau level forms.

[[fig4]]

The levels at $k=0$ against the flux in each hexagon (Figs. 6 and 7 of the paper, in one graph here) show where the simple theory stops working: near 0.1 quanta in the smallest tube, and sooner in the larger ones, where Landau levels from outside the zone fold back in.

[[fig6]]

**In the IDE:** open the project *Zigzag tube in a magnetic field* and press Run. For your own tube, turn on **Study, Levels against the magnetic field**.

## 7. Armchair tubes: Figs. 8 to 10

Armchair tubes keep their crossing: no gap at any field. But the point where the bands cross leaves $k = 2\pi/3a$ and moves, by an amount that grows as the square of the field, $(L/2\pi l)^4$.

[[fig8]]

[[fig9]]

## 8. The k·p theory: electrons as waves on a cylinder

The second half of the paper explains all this without atoms. Near the corners $K$ and $K'$ of the zone of graphene, the amplitude on each sublattice is a fast wave times a slow envelope, $F^A$ or $F^B$ (eq. 3.1). Put it in the equation of the atoms (eq. 3.2), expand the envelope between neighbours a distance $\tau_l$ apart (eqs. 3.3 and 3.4), and add the three neighbours with their phases (eq. 3.5). What remains, near $K$, is eq. 3.6:

$$\gamma\left[(\hat k_x - i\hat k_y) + \frac{a}{4\sqrt3}\,e^{3i\eta}\,(\hat k_x + i\hat k_y)^2\right]F^B = \varepsilon F^A, \qquad \gamma = \frac{\sqrt3}{2}\,a\gamma_0$$

and its conjugate from $F^A$ to $F^B$. The first part alone is Dirac's equation for a particle without mass: straight cones. The second part is $a/L$ times smaller. It bends the cones into triangles, the trigonal warping of graphene, and it knows how the tube was cut, through the angle $\eta$. Near $K'$ (eq. 3.8) the signs of $\hat k_y$ and of the second part are the opposite. The field enters by the rule of eq. 3.7:

$$\hat{\mathbf k} = -i\nabla + \frac{e}{\hbar}\mathbf A(\mathbf r)$$

On a flat sheet this keeps a Landau level exactly at zero energy even with the second part (eqs. 3.9 and 3.10). That is why the gap of section 6 closes again in a strong field.

## 9. Around the tube the wave must close

After one turn the wave has to meet itself (eqs. 3.11 to 3.13). The fast part brings a phase $2\pi\nu/3$, and a flux $\phi$ along the axis of the tube brings another, so the envelope can only have the wave numbers

$$\kappa_n = \frac{2\pi}{L}\left(n + \frac{\phi}{\phi_0} - \frac{\nu}{3}\right), \qquad n = 0, \pm1, \pm2\ldots$$

When $\nu = 0$ one of them is zero, the line passes through the tip of the cone, and the tube is a metal. Otherwise the closest line is $2\pi/3L$ away and there is a gap of $4\pi\gamma/3L$. Without a field across the tube, eq. 3.14 gives the energies directly:

$$\varepsilon = \pm\gamma\left\{\kappa^2 + k^2 + \frac{a}{2\sqrt3}\left[(\kappa^2-3k^2)\kappa\cos3\eta + (k^2-3\kappa^2)k\sin3\eta\right] + \frac{a^2}{48}(\kappa^2+k^2)^2\right\}^{1/2}$$

[[code:formula]]

This is Fig. 11. The dots are the tubes $(m,0)$, atom by atom. The second order explains why they fall a little below or above the simple curve, by turns.

[[fig11]]

## 10. A small matrix instead of all the atoms

In a field across the tube the part that crosses the surface changes as a cosine around it, so the potential is a sine (eq. 3.15):

$$\mathbf A = \left(0,\; \frac{LH}{2\pi}\sin\frac{2\pi x}{L},\; 0\right)$$

A sine couples each wave $n$ only to $n\pm1$, and its square to $n\pm2$. Writing the envelope as a sum of waves (eq. 3.16) turns the equation into a small matrix (eq. 3.17). With $\tilde\kappa = n + \phi/\phi_0 - \nu/3$ and $q = Lk/2\pi$, its elements (eq. 3.18), in units of $2\pi\gamma/L$, are

$$\begin{aligned} H_{n,n} &= \tilde\kappa + iq + \frac{\pi}{2\sqrt3}\frac aL e^{-3i\eta}\left[(\tilde\kappa - iq)^2 - \frac12\left(\frac{L}{2\pi l}\right)^{4}\right] \\ H_{n,n\pm1} &= \left(\frac{L}{2\pi l}\right)^{2}\left\{\mp\frac12 \pm \frac{\pi}{2\sqrt3}\frac aL e^{-3i\eta}\left[\tilde\kappa(n\pm1) - iq \mp \frac12\right]\right\} \\ H_{n,n\pm2} &= \frac{\pi}{8\sqrt3}\frac aL\left(\frac{L}{2\pi l}\right)^{4}e^{-3i\eta} \end{aligned}$$

Look at the last piece of $H_{n,n}$. It is there even for $\tilde\kappa = q = 0$, where the cones touch, and it grows as $(L/2\pi l)^4$. In a zigzag tube, $\eta = 0$, it is real and opens the gap. In an armchair tube, $\eta = 30°$, it is imaginary, like $iq$, so it only moves the crossing along $k$. One term explains both surprises.

VelloTB builds the matrix from its two pieces, $\hat k_x \pm i\hat k_y$ and its square, for both valleys, any chiral angle and any flux along the tube:

[[code:matrix]]

Atom by atom, the (84,0) tube takes a matrix of 336 by 336. Here 78 by 78 is enough, and it would not grow with the tube. The marks in the graphs below are the k·p theory to second order (Figs. 12 and 13), over the lines of the atoms (Figs. 5 and 10).

[[fig5]]

This program draws the first of the two graphs. It is in the VelloScript tab, under Examples, as *Gap of zigzag tubes against the field*:

[[script:gap]]

**In the IDE:** **Study, k·p theory of the nanotube**. Order 1 gives the straight cones, order 2 the triangles. The bands appear dashed over the tight-binding ones.

## 11. The field along the tube

If the field points along the axis, no flux crosses the surface, but the flux inside the tube shifts every $\kappa_n$. The gap of any tube, metal or not, goes up and down with a period of one flux quantum: the Aharonov-Bohm effect. The paper mentions it and gives its size, $2\pi\gamma/L$; here is the graph.

[[along]]

The atoms sit on a polygon and not on a circle, so the flux inside them is a little smaller, and the period of the lines a little longer, than in the theory: 0.3% in the (24,0) tube.

**In the IDE:** the project *Magnetic flux along a tube*, or *Direction: z* for any tube. *Fields and charge* then shows the flux in quanta.

## What was missing, and how to turn it on

All of this is optional and starts off, so your older projects give the same numbers as before.

| What | Where in the IDE | In a project file |
|---|---|---|
| Field in any direction | Model, Fields and charge, Direction | `fields: {magnetic: 1000, direction: across, turn: 3.75}` |
| Field in $L/2\pi l$ or in quanta per hexagon | the boxes below it, with a carbon tube open | the file keeps the tesla |
| No Zeeman splitting, as in the paper | the same group, Zeeman splitting | `fields: {zeeman: false}` |
| Hoppings without the curvature | Model, Range and basis, Axes of the orbitals: no angles | `model: {use: graphene-pz, frames: scalar}` |
| k·p theory over the bands | Study, k·p theory of the nanotube | `study: {kp: {on: true, order: 2}}` |
| Levels at one $k$ against the field | Study, Levels against the magnetic field | `study: {fan: {on: true, at: gamma, to: 20000}}` |
| Gap against the field or its turn | Study, Sweep of the gap, What changes | `study: {sweep: {on: true, what: fields.magnetic, from: 0, to: 2600, step: 100}}` |
| Energies in units of $\gamma_0$ | Results, Unit of energy | |

In a program, the same things are `tb.tube`, `tb.field_for`, `tb.kp_levels`, `tb.kp_gap`, `tb.kp_edge` and the `direction` of the fields of `tb.assemble`.

## How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Zigzag tubes, Figs. 3, 6 and 7 | **New > Zigzag tube in a magnetic field** | Already set: 1,073.5 T across the tube, k·p theory to second order, and Levels against the field up to 20,000 T | Zeeman, Light and Density of states are already off |
| Armchair tubes, Figs. 8 and 9 | **New > Armchair tube in a magnetic field** | Already set: 1,643.1 T, turn of 4.29°, k·p theory to second order | Zeeman, Light and Density of states are already off |
| Gap against the field, Figs. 5 and 12 | **New > Gap of a tube against the field** | Already set: Sweep of the gap, *Magnetic field (T)*, from 0 to 2,600, step 100 | Zeeman, Light and Density of states are already off |
| Field along the tube, section 11 | **New > Magnetic flux along a tube** | Already set: direction z, k·p to first order, Levels up to 3,000 T | Zeeman, Light and Density of states are already off |
| The model of the paper in a tube of yours | **Structure > Shape > Nanotube** | **Model > Range and basis > Axes of the orbitals: no angles** | **Fields and charge > Zeeman splitting** |
| Fig. 11 | Only on the computer | `npx velo run --release papers/ajiki.velo` | – |

Step by step, for the first figures:

1. In [the IDE](../), choose **New** and then *Zigzag tube in a magnetic field*. Press **Run**.
2. In **Results**, change the unit of energy to $\gamma_0$ and the unit of the field to the flux through a hexagon. You have Figs. 3(b) and 6(a).
3. In **Model, Fields and charge**, write 2.5 in $L/2\pi l$ and run again: Fig. 3(c).
4. In **Study**, set the k·p theory to first order. The gap at $k=0$ disappears from the dashed bands: that is Fig. 4.
5. In **Structure**, change *n* and *m* to any tube you like, a chiral one too.

## What the paper leaves out

In a real zigzag tube the leaning orbitals of section 2 open a gap of their own. With them, the (24,0) tube already has a gap of {{curved0}} $\gamma_0$ without any field, and {{curved1}} at $L/2\pi l = 1.2$, where the ideal model gives {{ideal1}}. The k·p theory used here does not have this effect. Leave *Axes of the orbitals* on automatic to include it in the tight-binding bands.

## Limits of this comparison

- The values with ≈ in the table were read from the printed curves, by eye.
- The k·p theory of second order cannot use waves shorter than a few atoms, so in small tubes it stops making sense in strong fields. The program says so in the notes of the results, and stops the dashed levels there.
- The spin is left out, as in the paper. In fields of thousands of tesla the Zeeman splitting is not small: 0.12 eV between the two spins at 1,000 T. Turn it on in *Fields and charge*.
- Nothing here includes how the electrons repel each other.

The program that made every number here is [papers/ajiki.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/papers/ajiki.velo), and the theory is in [src/tb/tb_kp.velo](https://github.com/iagolirapasssos/vello-tb/blob/main/src/tb/tb_kp.velo).
