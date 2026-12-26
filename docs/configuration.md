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
  hubbard: {on: false, u: 2.7, start: antiferro}
fields: {electric: [0, 0.05, 0], magnetic: 0, doping: 0}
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
| `strain` | deforms | `e: [xx, yy, zz, yz, xz, xy]` |
| `shake`, `rotate`, `move`, `periodic`, `box` | | `by` and `seed`; `angle` and `axis`; `by`; `pbc`; `pad` |

Which atoms: `atoms: [1, 5]` (numbers from 1), or `fraction`, or `count`, with `seed`; filtered by `element`, `sublattice: A`, `edge: true`, `within: {center, radius}`, and `apart` for the least distance between them. `off: true` keeps a step in the file without using it.

## Model

`species.X` has `basis` (s, pz, p, sp2, sp3, sp3s*, d5, sp3d5, sp3d5s*, sp3d5f7) or `orbitals`, a list of `{shell, l, m, e, e_up, e_down}`; `onsite` energies by shell or by orbital; `electrons`; `soc` (λ by shell); `hubbard` (U by shell); `gamma_u` (U for the charges).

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

`range` is `{shells: 2}`, `{cutoff: 5.0, smooth: 0.5}` or `{distances: [1.42, 2.46], tolerance: 0.1}`. `environment.screening` and `environment.onsite` correct for surfaces and defects. `hoppings` is a list of single matrix elements, `{i, j, a, b, R, t, ti}`.

## Study and numerics

`study` turns each part on, off or `auto`: bands, dos, masses, charges, optics, topology, transport, energy, relax, eos, elastic, phonons. `kspace` has `mesh`, `path` (such as `G-M-K-G`), `points_per_segment` and your own `points`. `smearing.kind` is fermi, gaussian, mp or none. `solver.kind` is auto, dense or kpm, with `moments` and `vectors`.
