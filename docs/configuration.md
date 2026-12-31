# Configuration files

A project is one YAML or JSON file. The panels of the IDE edit it, and **Study > Project file > Edit as text** shows it whole. What is left out uses the default, so the smallest useful file is `model: graphene-pz`. Two complete ones are in [examples/](../examples).

```yaml
name: Doped ribbon
structure:
  build: {kind: ribbon, edge: zigzag, width: 8, sheet: {prototype: honeycomb, a: 2.46, elements: [C]}}
  steps:                                    # changes, applied in order
    - {op: supercell, n: [4, 1, 1]}
    - {op: substitute, with: N, fraction: 0.05, sublattice: A, seed: 7}
model:
  use: graphene-pz                          # start from a ready model and change parts of it, or write a whole one
  species: {N: {basis: pz, onsite: {p: -0.9}, electrons: 2}}
  pairs:
    C-C: {radial: {type: exponential, r0: 1.42, delta: 0.45}, values: {pp_pi: -2.7}, overlap: {pp_pi: 0.05}}
  range: {cutoff: 1.8, smooth: 0.2}
  orthogonal: false                         # H c = E S c
terms:
  scc: {on: true, mixing: broyden, alpha: 0.3, tolerance: 0.000001}
  soc: false
  hubbard: {on: false, u: 2.7, start: antiferro}       # kind: stoner for the exchange of d metals
fields: {electric: [0, 0.05, 0], magnetic: 0, direction: z, doping: 0}
```

## Structure

`build` has a `kind`: crystal, ribbon, flake, nanotube, torus, coil, cone, c60, scroll, mobius, ripple, stack, twisted, slab, wire, dot. In place of `build`, a structure can list `cell` (three vectors in Å), `pbc` (three true or false) and `atoms` (`[element, x, y, z]`).

| `op` | What it does | Its fields |
|---|---|---|
| `supercell` | multiplies the cell | `n: [a, b, c]` |
| `recell` | new cell vectors | `matrix`, one row for each |
| `substitute` | dopes | `with`, and which atoms |
| `vacancy` | removes atoms | which atoms |
| `adatom` | adds atoms | `with`, `site: top`, `bridge` or `hollow`, `height`, `side`, or `pos: [x, y, z]` |
| `stone-wales` | turns bonds by 90° | which atoms |
| `passivate` | closes cut bonds | `with: H` |
| `distance` | sets the distance between two atoms | `atoms: [1, 2]`, `to: 1.45`, `move: side` (`side`, `second`, `first`, `both` or `scale`), `cell: [1, 0, 0]` when the second one is in a neighbour cell |
| `strain` | deforms | `e: [xx, yy, zz, yz, xz, xy]` |
| `layers` | sets the distances between layers | `gaps: [3.35, 3.5]`, in order (null keeps one), or `gap` for all, in Å |
| `shake`, `rotate`, `move`, `periodic`, `box` | | `by` and `seed`; `angle` and `axis`; `by`; `pbc`; `pad` |

Which atoms: `atoms: [1, 5]` (numbers from 1), or `fraction`, or `count`, with `seed`; filtered by `element`, `sublattice: A`, `edge: true`, `within: {center, radius}`, and `apart` for the least distance between them. `off: true` keeps a step in the file without using it.

## Model

`species.X` has `basis` (s, pz, p, sp2, sp3, sp3s*, d5, sp3d5, sp3d5s*, sp3d5f7) or `orbitals`, a list of `{shell, l, m, e, e_up, e_down}`; `onsite` energies by shell or by orbital; `electrons`; `soc` (λ by shell); `hubbard` (U by shell); `gamma_u` (U for the charges).

`terms.hubbard` has two kinds. `orbital`, the usual one, is `U n↑ n↓` inside each orbital, good for the π electrons of carbon. `stoner` lets the spins of all the orbitals of an atom see its whole moment, with levels shifted by `∓ I m / 2`, where `I` is written in `u`: it suits d metals and leaves the bands as they are when there is no moment.

`pairs.A-B` has `values` for the two-center integrals (`ss_sigma`, `sp_sigma`, `pp_pi`, `dd_delta`, `s*p_sigma`...). A list gives one value for each shell of neighbours. `overlap` has the same names. `radial.type` says how they change with the distance:

| Law | V(r) | Parameters |
|---|---|---|
| `constant` | V | |
| `harrison` | V (r0/r)^n | r0, n |
| `exponential` | V exp(-(r - r0)/δ) | r0, delta |
| `gsp` | V (r0/r)^n exp(n[-(r/rc)^nc + (r0/rc)^nc]) | r0, n, rc, nc |
| `polynomial` | c0 + c1 r + c2 r² ... | c |
| `nrl` | (e + f r + g r² + d r³) exp(-h² r) | e, f, g, h, d |
| `table` | through the points of a table | r, values |

`range` is `{shells: 2}`, `{cutoff: 5.0, smooth: 0.5}` or `{distances: [1.42, 2.46], tolerance: 0.1}`. A pair can have its own `cutoff`, and then its own `smooth` (0 when it is not written). `environment.screening` and `environment.onsite` correct for surfaces and defects. `hoppings` is a list of single matrix elements, `{i, j, a, b, R, t, ti}`.

### Hoppings worked out from the orbitals

A model with `integrals` needs no numbers for its pairs. The hopping and the overlap of two atoms come from their orbitals, `r^(n-1) exp(-ζ r)`, integrated over space: `S = <a|b>` and `H = K S (E_a + E_b) / 2`. It is off in every model of a paper, and on in `extended-huckel` (62 elements) and `carbon-huckel` (graphene and nanotubes).

```yaml
model:
  use: extended-huckel
  species: {C: {basis: pz}}                 # only the pi bands; without this line, s and p
  integrals: {from: orbitals, K: 1.75, weighted: true}
  pairs:                                    # a pair written by hand takes the place of the calculated one
    C-C: {type: constant, values: {pp_pi: -2.7}, overlap: {pp_pi: 0.1}, cutoff: 1.6}
```

`weighted` is the formula of [Ammeter et al. (1978)](https://doi.org/10.1021/ja00480a005), in which K grows when the two energies differ. The energies and shapes of the orbitals are in the table of the library; `species.X.onsite` and `species.X.radial`, such as `{p: {n: 2, zeta: 1.6}}` or `{d: {n: 3, zeta: [5.75, 2.2], c: [0.58, 0.58]}}`, change them. A shape written there is used as it is.

In the IDE: **Model > Hoppings > Work out the hoppings from the orbitals**.

### Values already calculated

**Model > Hoppings > Paste values already calculated** reads one value to a line: the pair, the integral, the distance in Å, the hopping in eV and, if there is one, the overlap. A line with an element, a shell and an energy sets the on-site energy.

```
C    p      -0.45
C-C  pp_pi  1.42  -2.78   0.117
C-C  pp_pi  2.46  -0.15   0.004
```

In a program, `tb.read_values(text)` gives the same model and `tb.write_values(model)` writes it back. A file from Wannier90 (`_hr.dat`) or DFTB+ (`.skf`) goes in through **Models from files**.

## Study and numerics

`study` turns each part on, off or `auto`: bands, dos, masses, charges, optics, topology, transport, energy, relax, eos, elastic, phonons, states, map, sweep. `kspace` has `mesh`, `path` (such as `G-M-K-G`), `points_per_segment` and your own `points`. `smearing.kind` is fermi, gaussian, mp or none. `solver.kind` is auto, dense or kpm, with `moments` and `vectors`.

## Density functional theory

`method` says who does the work: `tb` (tight binding, the default), `dft`, or `both`. The two methods read the same file: atoms, k mesh and shift, path of the bands, smearing, charge, electric field and spin are the ones above, so nothing has to be set twice. With `both` the results come out side by side, with the errors of the model already measured.

```yaml
method: both
dft:
  functional: pbe          # pbe or lda
  cutoff: auto             # eV; auto picks one that suits the elements (carbon: 820)
  vacuum: 10               # angstrom of empty space around what does not repeat
  spin: auto               # auto: polarized when the tight-binding study is
  relax: false             # move the atoms to rest first; both methods then use the relaxed atoms
  fmax: 0.03               # eV/angstrom, where the relaxation stops
  grid: fast               # fast: three quarters of the full grid of the density; full
  tolerance: 0.000003      # eV that the density may still give
  mixing: 0.7
```

`masses`, `bands` and `dos` follow the switches of `study`. A flat sheet or ribbon also gets the weight of its pi orbitals, which is what a pz model is compared with.

The method (plane waves, k-points, separable pseudopotentials of Goedecker, Teter and Hutter) was written again in VelloScript after [eminus](https://github.com/wangenau/eminus) (Apache-2.0; Schulze, Schwalbe, Trepte and Gräfe, [SoftwareX 29, 102035](https://doi.org/10.1016/j.softx.2025.102035)). **Script with these settings**, in Study, writes a Python file that repeats the calculation in eminus or in [PySCF](https://github.com/pyscf/pyscf). Cite them, and the pseudopotentials, in papers that use this part: the paper that the program writes already does.

What it costs: memory and time grow with the number of plane waves and of electrons. Graphene takes seconds in the page, a ribbon of 18 atoms some minutes on four cores. For more, use the cluster or the executable.

## Light and shift current

- `study.optics`: `{on: auto, max: 8.0, points: 240, width: 0.08, mesh_factor: auto, axes: [0]}`. The optical conductivity for light polarized along each axis (0, 1, 2).
- `study.optics.shift`: a list, empty by default. Each item has three letters, such as `yyy` or `zxx`: the direction of the current, then the polarization of the light twice. It gives the shift current of a crystal with no centre of inversion, `J_a = 2 σ_abb E_b²`, in nm µA/V² for sheets and µA/V² for crystals, with the convention of [Ibañez-Azpiroz et al. (2018)](https://doi.org/10.1103/PhysRevB.97.245143). It works for `xyz` too, with two different polarizations. A direction that symmetry forbids comes out as small ripples around zero, which fade as `mesh_factor` grows: for one layer of MoS2, `xyy` falls from 8 to 0.08 nm µA/V² between the factors 1 and 4, while `yyy` stays at 124.
- Models from Wannier90 files have no light on `auto`, because the files give only the centre of each orbital. `optics: {on: true}` runs it with each orbital taken as a point.

## States, maps and sweeps

- `study.states`: `{on: "auto", at: "edges", count: 2}`. The share of each atom in the `count` states on each side of the gap, at the edges of the bands, at `"gamma"` or at a point `[k1, k2, k3]`.
- `study.map`: `{on: "auto", mesh: "auto", bands: 1}`. For sheets: `bands` bands on each side of the gap over the whole Brillouin zone.
- `study.sweep`: `{on: false, what: "structure.build.width", from: 1, to: 6, step: 1}`. Repeats the gap for each value. `what` is a number of the structure, the model, the terms or the fields written as a path, or `strain.x`, `strain.y`, `strain.xy` in per cent. `values: [1, 2, 5]` gives a list instead of a range. Each value is one job, so a cluster does them side by side.

- `study.fan`: `{on: false, at: gamma, from: 0, to: auto, points: 61}`. The levels at one point of the zone (`gamma`, `valley` for a carbon nanotube, or `[k1, k2, k3]`) while the magnetic field goes from `from` to `to`, in tesla.
- `study.kp`: `{on: false, order: 2, waves: auto}`. For one carbon nanotube, one cell long: the bands of the k·p theory of [Ajiki and Ando (1996)](https://doi.org/10.1143/JPSJ.65.505), to first or second order, over the tight-binding ones.

## Photoemission (ARPES)

`study.arpes`, for sheets in the xy plane, off by default. It gives the bands along the path and a map at one energy, with the intensity that a detector would see. With every key at its usual value:

```yaml
study:
  arpes:
    on: false
    photon: 50         # eV
    work: 4.4          # work function, eV
    light: p           # p, s, left, right, dichroism (left minus right), or a vector [x, y, z]
    incidence: 65      # degrees from the normal
    azimuth: 0         # degrees from x, the side the light goes to
    wave: atom         # atom, measured (carbon in graphene), hydrogen, plane
    charge: 2.8        # for wave: hydrogen
    scatter: none      # none, near (first neighbours, once), layer (all of them, any number of times)
    inner: 0           # inner potential, eV
    escape: 6          # escape length, angstrom
    width: 0.08        # resolution, eV
    temperature: 300   # K
    energy: auto       # of the map, from the Fermi level; auto is 1 eV below the filled bands
    center: auto       # G, K, M... or [k1, k2, k3]; auto is the top of the filled bands
    span: auto         # side of the map, 1/angstrom
    points: 61         # on each side of the map
```

`atom` solves each atom with density functional theory and takes the wave that leaves from its potential. `measured` uses the sizes and phases that C. Schmitt et al. found for graphene ([Phys. Rev. Research 8, 043081](https://doi.org/10.1103/7ddz-xy1y)). [The article](https://iagolirapasssos.github.io/vello-tb/arpes/) explains each part and compares it with the experiment.

## Sheets with two kinds of carbon

`{kind: crystal, prototype: penta}` is penta-graphene, with `a: 3.64`, `u: 0.1302` (where the outer atoms are) and `height: 0.6`. `elements: [C1, C2]` lets a model treat the two kinds of carbon apart.

## Fields

- `electric`: V/Å along x, y and z, only where the material ends.
- `magnetic`: tesla. `direction` is `z` (the default), `x`, `y`, a vector, or `across`: at right angles to a tube, wire or ribbon, turned by `turn` degrees around it. In a sheet it is always `z`, and the field is rounded to whole flux quanta in the cell. `zeeman: false` leaves the spin out.
- `doping`: electrons added to the cell.

Hoppings between pz orbitals fall on curved surfaces, because the orbitals lean. `model: {use: graphene-pz, frames: scalar}` leaves that out.

## Opened fullerenes

`{kind: "unfolded", assembly: "l-AB", width: 1}` builds the ribbons and sheets of Phys. Rev. B 95, 195124 (2017): `l-AB`, `l-BB`, `t-AB`, `t-BA`, `o-AA`, `o-AB`, `sheet-1`, `sheet-2`, `sheet-3`, and the pieces `molecule-A` and `molecule-B`. `join: "beta-beta"` joins wide t-AB ribbons side on side; `bond` and `link` are the lengths inside a unit and between units, in angstrom.
