# The tight-binding method of VelloTB, equation by equation

> This article holds all the theory that the program uses, in the order in which it uses it: from the atoms to the matrix, from the matrix to the levels, and from the levels to the properties. Each equation is the one in the code, with the works that it came from.

[[downloads]]

## 1. The idea in one page

Tight binding describes the electrons of a material with a few orbitals on each atom. The wave function is a sum of these orbitals, and everything that has to be known fits in two tables: the energy of an electron in each orbital, and how easily it passes from one orbital to that of the next atom, the hopping. The idea was born with Bloch in 1929 [@bloch1929] and became a working tool with Slater and Koster in 1954 [@slater1954]. There are good reviews of the method [@goringe1997,papacon2003].

The program walks four steps:

1. Build the structure: the cell, the atoms and the neighbours of each one.
2. Build the matrices $H(\mathbf k)$ and $S(\mathbf k)$ from the model.
3. Solve the eigenvalue problem and fill the levels with the electrons.
4. Work out the properties from the levels and the vectors.

Energies are in eV and lengths in Å, unless something else is said.

## 2. Structure

A crystal is a cell that repeats. Its vectors $\mathbf a_i$, the reciprocal vectors $\mathbf b_j$ and the places of the atoms obey

[[eq:cell]]

with $\boldsymbol\tau_i$ the place of atom $i$ in the cell. A structure can repeat in three directions (a crystal), two (a sheet), one (a ribbon, a wire, a tube) or none (a molecule). A nanotube $(n,m)$ is the sheet rolled along the vector $\mathbf C$ [@saito1998]:

[[eq:tube]]

and two turned sheets have a common cell only at some angles [@lopes2007], given by two whole numbers $m$ and $r$:

[[eq:twist]]

On curved surfaces, the π orbital of each atom points along the direction that makes the same angle with its three bonds [@haddon1986].

@@ `tb_lattice`, `tb_build`, `tb_defects`. In the IDE: **Structure**.

## 3. From Schrödinger's equation to matrices

Each electron moves in the potential of all the atoms:

[[eq:schrodinger]]

The wave function is written with orbitals $\varphi_{i\alpha}$ centred on the atoms, already in the form that Bloch's theorem asks for [@bloch1929]:

[[eq:lcao]]

Putting (eq:lcao) in (eq:schrodinger) and projecting on each orbital turns the differential equation into matrices,

[[eq:blochsum]]

and the levels come from the generalized problem

[[eq:secular]]

When the orbitals of neighbouring atoms are taken as orthogonal, $S$ is the identity. When they are not, the program factors $S$ and goes back to an ordinary problem:

[[eq:cholesky]]

The same physics in second quantization, with $\varepsilon$ the on-site energies and $t$ the hoppings, is

[[eq:second]]

Graphene with one π orbital on each atom shows all of this in one line. With a hopping $t$ and an overlap $s$ between first neighbours [@castroneto2009],

[[eq:graphene]]

The bands touch at the corners of the zone, where $f=0$, and the slope there is the Fermi velocity. The overlap $s$ breaks the symmetry between the two bands.

@@ `tb_hamiltonian`, functions `assemble` and `at_k`. **Model > Range and basis** turns the overlap on.

## 4. Orbitals and the rules of Slater and Koster

Each orbital has a radial part and an angular one, with real spherical harmonics:

[[eq:orbital]]

The matrix element between two orbitals has terms where the potential belongs to one of the two atoms, and terms where it belongs to a third one. Slater and Koster [@slater1954] keep only the first kind, with two centres. The hopping then depends only on the distance $r$ and on the direction of the bond. With the $z$ axis along the bond, only orbitals with the same angular momentum around it mix, and a few integrals are left:

[[eq:twocenter]]

These are the numbers $V_{ss\sigma}$, $V_{sp\sigma}$, $V_{pp\sigma}$, $V_{pp\pi}$ and so on, which a model has to give. For a bond in any direction, both orbitals are turned:

[[eq:rotation]]

The matrices $D^\ell$ that turn the real harmonics come from a recurrence [@ivanic1996], so $f$ orbitals follow the same rule as $s$ orbitals. With $(l,m,n)$ the direction cosines of the bond, (eq:rotation) gives the table of 1954 again, for instance

[[eq:table]]

The order of the orbitals changes the sign when the sum of the two $\ell$ is odd:

[[eq:swap]]

@@ `tb_orbitals`. Ready bases: `s`, `pz`, `p`, `sp2`, `sp3`, `sp3s*`, `d5`, `sp3d5`, `sp3d5s*`, `sp3d5f7`, or one written by hand. **Model > Orbitals of each element**.

## 5. Where the hoppings come from

There are three ways, and the program takes all of them.

### 5.1 From a paper

Most models bring a $V$ fitted to experiments or to DFT. A law says how it changes with the distance [@harrison1999,goodwin1989,mehl1996]:

[[eq:laws]]

A table of points also works, read with cubic interpolation. The interactions end at a radius $r_c$, smoothly so that the forces do not jump,

[[eq:cutoff]]

or with the form used in the NRL models [@mehl1996]:

[[eq:fermicut]]

If a pair of elements is not in the model, the mean of the two pure pairs is used, and the program says so.

### 5.2 From the orbitals themselves

The extended Hückel method [@hoffmann1963] works the hopping out instead of reading it. Each orbital has Slater's form, with one or two exponents $\zeta$:

[[eq:slater]]

The overlap of two orbitals at a distance $r$ is an integral over all space. In elliptic coordinates with the atoms at the foci [@mulliken1949],

[[eq:prolate]]

it becomes a double integral,

[[eq:overlap]]

where $\Theta_{\ell\mu}$ is the part of the harmonic that depends on the angle with the bond. The integrand is a polynomial times two exponentials. The program uses 10 Gauss-Laguerre points in $\xi$, which are exact, and 48 Gauss-Legendre points in $\eta$. The hopping follows from the overlap by the rule of Wolfsberg and Helmholz [@wolfsberg1952],

[[eq:helmholz]]

with $E_\alpha$ the energy of the orbital in the atom, close to the ionization potential with its sign changed. The constant $K$ is 1.75 in Hoffmann's work. The weighted form of Ammeter and coworkers keeps very different orbitals from mixing in the wrong order [@ammeter1978]:

[[eq:ammeter]]

The library has shapes and energies for 62 elements, the ones collected by Hoffmann's group. For carbon there is also the set of Kienle, Cerda and Ghosh, fitted to DFT, with $K=2.8$ [@kienle2006].

[[fig:integrals]]

### 5.3 From another program

Values already calculated come in three ways: lines of text with the pair, the integral, the distance, the hopping and the overlap; `.skf` files of DFTB+ [@elstner1998]; and the Hamiltonian of Wannier functions [@marzari1997], from Wannier90 [@pizzi2020], where there are no two-centre integrals, only finished elements:

[[eq:wannier]]

The three ways give π bands of graphene that are much alike near the Fermi level and different far from it:

[[fig:graphene]]

@@ `tb_models`, `tb_huckel`, `tb_values`, `tb_io`. **Model > Hoppings**: the switch **Work out the hoppings from the orbitals** and the button **Paste values already calculated**.

## 6. The surroundings of each atom

Two-centre integrals forget the other atoms. Three optional corrections bring part of them back. An atom near a bond screens it [@tang1996]:

[[eq:screening]]

The on-site energy can follow the number of neighbours, which matters at edges and defects,

[[eq:coordination]]

or a density of neighbours, as in the NRL models [@mehl1996,bernstein2000]:

[[eq:nrl]]

@@ `local_density` and `screening`, in `tb_hamiltonian`. **Model > Local environment**.

## 7. Spin-orbit coupling and fields

Spin-orbit coupling doubles the basis, with spin up and spin down, and acts inside each shell of each atom:

[[eq:soc]]

An electric field changes the on-site energies. It only makes sense along directions where the material ends, with $\mathbf r_0$ the centre of the structure:

[[eq:electric]]

A magnetic field enters as a phase of the hoppings [@peierls1933]. In wires, ribbons and tubes the vector potential is chosen so that it does not change along the axis $\hat{\mathbf u}$, and the cell stays the same for any field:

[[eq:peierls]]

In a sheet that repeats both ways this is not possible, and the flux through the cell has to be a whole number of quanta:

[[eq:flux]]

The field also acts on the spin, if the Zeeman term is on:

[[eq:zeeman]]

For nanotubes there is also the k·p theory of Ajiki and Ando [@ajiki1996], which describes only the neighbourhood of the Fermi level and serves as a second opinion. Its second term is the bending of the cones of graphene:

[[eq:kp]]

It has [its own page](PAGES/nanotubes/LANG), with every graph of the original paper made again.

@@ `add_soc`, `add_electric` and `add_magnetic`, in `tb_hamiltonian`; `tb_kp`. **Model > Physics to include** and **Fields and charge**.

## 8. Filling the levels

Sums over the Brillouin zone use regular meshes [@monkhorst1976], and the path of the bands follows the points of high symmetry of each lattice [@setyawan2010]:

[[eq:mesh]]

Points $\mathbf k$ and $-\mathbf k$ have the same levels when nothing breaks time reversal, and only one of them is calculated. The Fermi level is the one that gives the right number of electrons, with $g_s$ equal to 2 without spin and 1 with it:

[[eq:filling]]

In metals, the occupation of Methfessel and Paxton converges with fewer points [@methfessel1989]:

[[eq:mp]]

What the forces bring to a minimum is the free energy:

[[eq:free]]

@@ `tb_kspace`. **Study > k-points** and **Numerics**.

## 9. When charge and spin answer back

In a material with different atoms the charge moves, and the potential that it makes changes the Hamiltonian. The charges come from Mulliken's analysis [@mulliken1955]:

[[eq:mulliken]]

In the SCC-DFTB scheme [@elstner1998] they come back as a potential on each atom:

[[eq:scc]]

The function $\gamma$ is the Coulomb energy between two exponential clouds of charge. Far away it is $e^2/r$, and on one atom it is the Hubbard parameter $U^{\mathrm H}$:

[[eq:gamma]]

with a short-ranged $s$. Ohno's form is the other choice [@ohno1964]:

[[eq:ohno]]

In crystals the sum of $1/r$ does not converge term by term, and the program uses Ewald's [@ewald1921]:

[[eq:ewald]]

Magnetism enters with the Hubbard term in mean field [@hubbard1963], which explains, for example, the magnetic edges of zigzag graphene ribbons [@fujita1996]:

[[eq:hubbard]]

with $n^0_\alpha$ the filling of the neutral atom. The electronic energy takes away what the sum of the levels counts twice:

[[eq:electronic]]

The loop runs until the charge that goes in is the one that comes out. Modified Broyden mixing uses the earlier attempts to aim the next one [@johnson1988]:

[[eq:broyden]]

where the vectors $\mathbf u_l$ and the weights $\gamma_l$ come from the last eight rounds.

@@ `tb_scf`. **Model > Physics to include**: SCC and Hubbard U.

## 10. Electronic, optical and topological properties

Densities of states, total and projected on each orbital:

[[eq:dos]]

Effective masses and velocities are derivatives of the bands, worked out with fourth-order finite differences:

[[eq:mass]]

Mayer's bond order measures how many pairs of electrons two atoms share [@mayer1983], and the participation ratio says over how many atoms a state spreads:

[[eq:bondorder]]

[[eq:ipr]]

Light is treated in the dipole approximation. The velocity operator is the derivative of $H$, with no new parameters [@pedersen2001]:

[[eq:optics]]

In a sheet, the conductivity in units of $e^2/4\hbar$ gives the fraction of light absorbed, with $\alpha_{\mathrm f}\simeq1/137$. Graphene absorbs $\pi\alpha_{\mathrm f}\simeq2.3\%$ [@gusynin2006]. In a crystal, it gives the imaginary part of the dielectric function:

[[eq:absorption]]

The Chern number adds the phases around each square of a mesh over the zone [@fukui2005], and is a whole number even on small meshes. Haldane's model is the test [@haldane1988]:

[[eq:chern]]

@@ `tb_analysis`, `tb_maps`. **Study > Electrons**.

## 11. Transport

A wire with any piece in its middle conducts as Landauer said [@landauer1957], with the transmission written with Green functions [@fisher1981]:

[[eq:landauer]]

The self-energies $\Sigma_L$ and $\Sigma_R$ are the effect of the two endless leads, with $g$ the Green function at the tip of each and $V$ the coupling:

[[eq:selfenergy]]

The tip of an endless lead is found by decimation: each round doubles the length of the chain, and a few rounds are enough [@sancho1985]. Starting from $e_0=e^s_0=(E+i0^+)S_{00}-H_{00}$ and the two couplings $\alpha_0$ and $\beta_0$,

[[eq:decimation]]

and at the end $g=(e^s)^{-1}$. At a temperature $T$, integrals of the transmission give the conductance, the thermopower and the heat carried by the electrons:

[[eq:thermo]]

@@ `tb_transport`. **Study > Conductance**.

## 12. Energy, forces and mechanics

A model with a total energy adds a repulsion between the atoms to the filled levels, in pairs or as a function of a sum [@xu1992]:

[[eq:total]]

The forces are the exact derivative of that energy. The term with $S$ is there because the orbitals move with the atoms [@feynman1939,pulay1969]:

[[eq:forces]]

With them the program relaxes the atoms and the cell by the FIRE method [@bitzek2006], a dynamics with a brake: the velocity is set to zero whenever it points against the force. Stress and elastic constants come from small strains to both sides, with the atoms relaxed in each one:

[[eq:stress]]

The moduli of a polycrystal are Hill's averages [@hill1952] between the bounds of Voigt and Reuss, and a sheet has formulas of its own:

[[eq:hill]]

[[eq:sheetmoduli]]

The curve of energy against volume is fitted with the third-order equation of Birch and Murnaghan [@birch1947]:

[[eq:birch]]

Vibrations come from the forces that appear in a supercell when one atom is moved by $h$ [@parlinski1997]:

[[eq:phonons]]

and they give the free energy and the heat capacity of the lattice:

[[eq:thermal]]

@@ `tb_mechanics`. **Study > Atoms and forces**.

## 13. Very large systems

Solving the matrix costs the cube of the number of orbitals. With thousands of atoms, the density of states is found without the levels, by an expansion in Chebyshev polynomials [@weisse2006]. The Hamiltonian is scaled to fit between $-1$ and $1$, and the moments come from random vectors:

[[eq:kpm]]

Jackson's kernel $g_n$ removes the ripples of the cut series. The price is a width in energy that falls with the number of moments:

[[eq:jackson]]

@@ `tb_kpm`, `tb_linalg`. The program takes this way by itself in large cells, and **Study > Numerics** changes the choice.

## 14. How the work is done

- Dense matrices: Householder's reduction to a tridiagonal matrix and QL iterations, in real arithmetic when the matrix allows it.
- Each point $\mathbf k$, strain, displacement or energy of a transmission is a job of its own. The jobs are shared by the cores of the computer or by the machines of a cluster, and the result is the same.
- A calculation with overlap whose matrix $S$ is not positive is refused with a message, instead of giving numbers without meaning.

## 15. How right it is

Every value of this table is worked out again in the tests of the program. The whole list is in [docs/validation.md](https://github.com/iagolirapasssos/vello-tb/blob/main/docs/validation.md).

[[table:checks]]

[[fig:tubes]]

## 16. How to reproduce it in the IDE

Open the [IDE](https://iagolirapasssos.github.io/vello-tb/) and follow the line of the result you want. What is not in the table can stay as it comes.

| Result | Open | Turn on | Turn off |
|---|---|---|---|
| Bands with spin-orbit coupling (section 7) | **New > Silicon** or **New > MoS2 with spin-orbit** | Bands, and **Model > Physics to include > Spin-orbit coupling** | Compare by running again without it |
| Hoppings worked out from the orbitals (section 5) | **New > Tube from its orbitals** | **Model > Hoppings > Work out the hoppings from the orbitals**, already on | Energy, light and transport are already off |
| Self-consistent charge (section 9) | **New > Nitrogen-doped graphene** | **Self-consistent charges (SCC)**, already on | – |
| Magnetism (section 9) | **New > Magnetic zigzag ribbon** | **Hubbard U (mean field)**, already on | – |
| Chern number (section 10) | **New > Chern insulator** | **Study > Topology: On** | Light is already off |
| Conductance (section 11) | **New > Nanotube (6,6)** | **Study > Conductance: On** | – |
| Energy, lattice and phonons (section 12) | **New > Diamond** | **Relaxation**, **Energy and size**, **Elastic constants** and **Phonons**: On | – |
| Thousands of atoms (section 13) | **New > Large sheet with holes** | **Study > Numerics > Solver: Chebyshev expansion** | Bands |

Then press **Run**. The first case, written as a program for the computer or for the **VelloScript** tab:

[[code:first]]

Every calculation of the table in section 15 runs with `velo run --release tests/library.velo`.

## 17. What the method does not do

- It is as good as its parameters. A set fitted to the bands near the gap can be wrong far from it.
- Two-centre integrals leave out the three-centre terms, except for the corrections of section 6.
- Extended Hückel gets shapes and trends right. Gaps can be off by 1 eV or more, and it has no total energy to be trusted: here it gives no forces.
- Interactions between electrons enter only in mean field. Excitons, satellites and Mott insulators are left out.
- The optics has no local-field effects and no Drude term, and the transport is coherent, without phonons.

[[references]]
