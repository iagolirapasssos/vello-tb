<p align="center"><img src="src/static/icon.svg" width="72" alt=""></p>
<h1 align="center">VelloTB</h1>
<p align="center">A tight-binding workshop for materials, in the browser. Draw or build a structure, dope it, choose a model, and get its electronic, optical, transport and mechanical properties, with a paper that explains the calculation.</p>
<p align="center"><a href="https://iagolirapasssos.github.io/vello-tb/"><b>Open the IDE</b></a> · <a href="docs/guide.md">Guide</a> · <a href="docs/configuration.md">Configuration files</a> · <a href="docs/cluster.md">Cluster</a> · <a href="docs/architecture.md">Architecture</a> · <a href="docs/validation.md">Validation</a> · <a href="https://iagolirapasssos.github.io/vello-tb/results/">Opened C60, a paper reproduced</a> · <a href="https://iagolirapasssos.github.io/vello-tb/nanotubes/">Nanotubes in a magnetic field, a paper reproduced</a></p>

![A carbon torus doped with nitrogen](docs/img/structure.png)

Everything here is written in [VelloScript](https://github.com/iagolirapasssos/velo-lang) ([documentation](https://iagolirapasssos.github.io/velo-lang/)): the page, the 3D viewer, the numerical library, the workers, the cluster program, the build and the tests. The interface speaks English, Portuguese and Spanish.

## Video lessons

Twelve short lessons, spoken in English with Portuguese subtitles. They also play inside the IDE and on [their page](https://iagolirapasssos.github.io/vello-tb/videos/).

| | |
|---|---|
| [![Lesson 1](videos/lesson-1.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-1) | [![Lesson 2](videos/lesson-2.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-2) |
| **1. Ribbons, doping and defects.** Zigzag, armchair, nitrogen, vacancies, tubes, layers | **2. Writing the cells of a paper.** PRB 95, 195124, atom by atom in VelloScript |
| [![Lesson 3](videos/lesson-3.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-3) | [![Lesson 4](videos/lesson-4.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-4) |
| **3. Finding the graphs of the paper.** Bands, states, the width where the gap closes, maps, DFT files | **4. Sending the work to a cluster.** One file, one line to paste, more computers |
| [![Lesson 5](videos/lesson-5.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-5) | [![Lesson 6](videos/lesson-6.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-6) |
| **5. New structures without programming.** Shapes, dopants, holes, layers, and atoms drawn by hand | **6. New structures with a few lines of code.** A sheet with a hole, a twisted ribbon, twelve studies in a loop |
| [![Lesson 7](videos/lesson-7.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-7) | [![Lesson 8](videos/lesson-8.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-8) |
| **7. More precise results.** The mesh, the hoppings, the orbitals, and DFT beside them | **8. The distance between two atoms.** The 3D ruler, and the gap that follows it |
| [![Lesson 9](videos/lesson-9.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-9) | [![Lesson 10](videos/lesson-10.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-10) |
| **9. Spin and charge polarization.** Magnetic edges, a ribbon in a field, the dipole | **10. Figures and animations for a paper.** Orbitals, 1200 dpi, vectors, MP4 and GIF |
| [![Lesson 11](videos/lesson-11.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-11) | [![Lesson 12](videos/lesson-12.jpg)](https://iagolirapasssos.github.io/vello-tb/videos/#lesson-12) |
| **11. An executable for the cluster.** Linux, Windows and Mac, with options for cores and Slurm | **12. Hoppings from the orbitals.** Working them out, and adding values that you already have |

## What it does

- **Structures.** Crystals and sheets, ribbons, flakes, nanotubes with any (n, m) and several walls, tori, coils, cones, fullerenes, ribbons and sheets of opened C60 ([PRB 95, 195124](https://doi.org/10.1103/PhysRevB.95.195124)), scrolls, Möbius strips, ripples, stacked and twisted layers, slabs, nanowires, quantum dots. Or draw atom by atom with the mouse, or open XYZ, CIF and POSCAR files.
- **Changes.** Doping by percentage, count, sublattice, element or by painting over atoms; vacancies, adatoms, Stone-Wales defects, strain, new cells, multiplied cells. Each change is a line in a list that can be edited, switched off or undone.
- **Models.** 39 published parameter sets, and one fitted here to published bands, with their references, each one open to change: s, p, d and f orbitals or a basis written by hand, Slater-Koster rules, seven laws for the distance, any range, overlap (H c = E S c), screening and coordination terms, spin-orbit coupling, self-consistent charges, Hubbard U, electric fields, and magnetic fields in any direction. Wannier90 `_hr.dat` and DFTB+ `.skf` files load too.
- **Hoppings from the orbitals.** For 62 elements the hoppings and overlaps can be worked out from the orbitals themselves (extended Hückel), so a material needs no published table. Values calculated elsewhere can be pasted as lines of text.
- **Studies.** Bands with orbital colors, along lines and over the whole Brillouin zone (flat and in 3D), the states next to the gap drawn on the atoms, the gap against the width, a strain or a field, total and projected densities of states, Fermi level, gap, effective masses and Fermi velocity, charges and moments, optical conductivity, Chern numbers, Landauer conductance and thermopower, total energy, forces, relaxation, equation of state, elastic constants, phonons and heat capacity. Small systems are solved exactly, large ones with a Chebyshev expansion.
- **Photoemission (ARPES).** The bands and the constant-energy maps as a detector sees them, for any photon energy, direction and polarization of the light, circular dichroism included. Off by default, in Study.
- **Nanotubes in magnetic fields.** The field across or along the tube, typed in tesla, in L/2πl or in flux quanta; the levels while it grows; and the k·p theory of [Ajiki and Ando (1996)](https://doi.org/10.1143/JPSJ.65.505) over the bands. [Every graph of that paper, with its equations and the code](https://iagolirapasssos.github.io/vello-tb/nanotubes/).
- **A paper.** Methods, equations, parameters, results, approximations and limits are written from what was calculated, in three languages. Every section can be edited, and the whole exports to LaTeX (REVTeX, with the figures as pgfplots), Markdown, HTML and PDF.
- **Distances.** A 3D ruler shows any distance or angle and changes it to four decimals, by hand or by a typed number.
- **Figures and animations for papers.** Structures, orbitals, spin and charge polarization, dipoles and vibrations with soft shadows, up to 1200 dpi, as PNG, SVG and cube files; animations of the camera, of a state in time, of vibrations and of a changing field as MP4 and GIF. Everything downloads in one zip.
- **Layers.** Change the distance between each pair of layers, in any stack, twisted bilayer or layered crystal; the coupling follows the distance.
- **DFT with the same settings.** Tight binding, DFT or both, chosen with one button: the same atoms, k-points, smearing, charge and field go to the two methods, and the results come out side by side. Plane waves, PBE or LDA, pseudopotentials for 94 elements, spin, forces and relaxation, written in VelloScript after [eminus](https://github.com/wangenau/eminus) and checked against its published reference energies; a script repeats any calculation in eminus or [PySCF](https://github.com/pyscf/pyscf).
- **Other DFT programs.** Download the coordinates (XYZ, CIF, POSCAR) or ready input files for SIESTA, Quantum ESPRESSO and VASP, with the same lines of the bands; then import bands or densities from Quantum ESPRESSO, VASP, SIESTA or CSV; the errors (RMSE, mean, largest, by band group) go to the results and to the paper.
- **VelloScript inside.** Write programs that run studies in a loop and plot the answers, or functions that change the atoms and the Hamiltonian of every study.
- **A page that never freezes.** All the work happens in background workers, one for each core, and can be stopped at any moment. For more, generate an executable for Linux, Windows or Mac with the study inside, with options for cores, Slurm and PBS, or let other computers work for the page: [how the cluster works](docs/cluster.md).

![Bands and density of states of a magnetic zigzag ribbon](docs/img/results.png)

## Run it on your computer

```bash
git clone https://github.com/iagolirapasssos/vello-tb
cd vello-tb
npm install
npx velo run build.velo          # makes dist/
npx serve dist                   # or any other static server
```

Tests: `npx velo run tests/all.velo` (add `browser` for the ones in a real browser).

## The library

The method itself is a library, `src/tb`, that comes with VelloScript as `use tightbinding`:

```
use tightbinding as tb

let r = await tb.study({
  model: "silicon-spds",
  structure: {build: tb.MODELS["silicon-spds"].structure}
}, tb.local_pool())
print(r.gap.value)      # 1.131 eV
```

## Theory

The **Theory** button at the top of the IDE opens [Bloch Studio](https://iagolirapasssos.github.io/bloch-studio/), a free interactive book on solid state physics by the same author, in English, Portuguese and Spanish, with chapters on tight binding that use VelloTB.

## Articles

Every article has a table that says how to reproduce it in the IDE (what to open, turn on and turn off) and the code it uses.

**Original study**

- [Strain in semiconducting nanoribbons of opened C60](https://iagolirapasssos.github.io/vello-tb/strain/): how strain moves the gap, the band edges and the masses of three ribbons, with tight binding and DFT on the same atoms, and a short rule with bond orders that explains it. PDF in [English](docs/papers/VelloTB-strain.en.pdf), [Portuguese](docs/papers/VelloTB-strain.pt.pdf) and [Spanish](docs/papers/VelloTB-strain.es.pdf).

**Papers of other authors, calculated again.** They exist only to show the precision of the tool; the credit belongs to the authors of the original papers.

- [The method, equation by equation](https://iagolirapasssos.github.io/vello-tb/theory/): all the theory in the program, with 66 equations and the works they come from. PDF in [English](docs/papers/VelloTB-theory.en.pdf), [Portuguese](docs/papers/VelloTB-theory.pt.pdf) and [Spanish](docs/papers/VelloTB-theory.es.pdf).
- [Penta-graphene](https://iagolirapasssos.github.io/vello-tb/penta/): the published tight-binding models beside ours. PDF in [English](docs/papers/VelloTB-penta.en.pdf), [Portuguese](docs/papers/VelloTB-penta.pt.pdf) and [Spanish](docs/papers/VelloTB-penta.es.pdf).
- [Goldene and its ribbons](https://iagolirapasssos.github.io/vello-tb/goldene/): the figures and tables of a DFT paper by F. M. de Vasconcelos and coworkers ([arXiv:2610.30010](https://arxiv.org/abs/2610.30010)) calculated again with tight binding, only to show how precise the tool is. PDF in [English](docs/papers/VelloTB-goldene.en.pdf), [Portuguese](docs/papers/VelloTB-goldene.pt.pdf) and [Spanish](docs/papers/VelloTB-goldene.es.pdf).
- [Photoemission of graphene](https://iagolirapasssos.github.io/vello-tb/arpes/): the graphene figures of an experiment by C. Schmitt and coworkers ([Phys. Rev. Research 8, 043081](https://doi.org/10.1103/7ddz-xy1y)) calculated beside the measured points, only to show how precise the tool is. PDF in [English](docs/papers/VelloTB-arpes.en.pdf), [Portuguese](docs/papers/VelloTB-arpes.pt.pdf) and [Spanish](docs/papers/VelloTB-arpes.es.pdf).
- [Gaps of 30 organic molecules](https://iagolirapasssos.github.io/vello-tb/organic/): the measured and DFT gaps of a paper by J. C. S. Costa and coworkers ([Opt. Mater. 58, 51](https://doi.org/10.1016/j.optmat.2016.03.041)) beside the extended Hückel ones, with nothing fitted: the trends come out, the values are 0.62 eV too low. PDF in [English](docs/papers/VelloTB-organic.en.pdf), [Portuguese](docs/papers/VelloTB-organic.pt.pdf) and [Spanish](docs/papers/VelloTB-organic.es.pdf).
- [Sixteen semiconductors](https://iagolirapasssos.github.io/vello-tb/vogl/): the sp3s* tables of P. Vogl, H. P. Hjalmarson and J. D. Dow ([J. Phys. Chem. Solids 44, 365](https://doi.org/10.1016/0022-3697%2883%2990064-1)) checked number by number. PDF in [English](docs/papers/VelloTB-vogl.en.pdf), [Portuguese](docs/papers/VelloTB-vogl.pt.pdf) and [Spanish](docs/papers/VelloTB-vogl.es.pdf).
- [MoS2, MoSe2, WS2 and WSe2](https://iagolirapasssos.github.io/vello-tb/tmd/): bands and light with the parameters of J. Á. Silva-Guillén, P. San-Jose and R. Roldán ([Appl. Sci. 6, 284](https://doi.org/10.3390/app6100284)). PDF in [English](docs/papers/VelloTB-tmd.en.pdf), [Portuguese](docs/papers/VelloTB-tmd.pt.pdf) and [Spanish](docs/papers/VelloTB-tmd.es.pdf).
- [Good bands, wrong light](https://iagolirapasssos.github.io/vello-tb/light/): seven models of MoS2 beside a DFT of our own, after A. Ghosh, A. M. Schankler and A. M. Rappe ([Phys. Rev. B 111, 125203](https://doi.org/10.1103/PhysRevB.111.125203)). PDF in [English](docs/papers/VelloTB-light.en.pdf), [Portuguese](docs/papers/VelloTB-light.pt.pdf) and [Spanish](docs/papers/VelloTB-light.es.pdf).
- Papers calculated again: [opened C60](https://iagolirapasssos.github.io/vello-tb/results/) and [nanotubes in magnetic fields](https://iagolirapasssos.github.io/vello-tb/nanotubes/).

## Credits of the DFT

The DFT follows these open-source programs. Please cite them in papers that use it (the paper that the program writes already does):

- [eminus](https://github.com/wangenau/eminus), Apache-2.0: the method and the reference energies. W. T. Schulze, S. Schwalbe, K. Trepte and S. Gräfe, [SoftwareX 29, 102035 (2025)](https://doi.org/10.1016/j.softx.2025.102035).
- [PWDFT.jl](https://github.com/f-fathurrahman/PWDFT.jl), where the pseudopotential part of eminus comes from, and [DFTK.jl](https://github.com/JuliaMolSim/DFTK.jl), MIT, for the way the states are found.
- [PySCF](https://github.com/pyscf/pyscf), Apache-2.0: the second check. Q. Sun and others, [J. Chem. Phys. 153, 024109 (2020)](https://doi.org/10.1063/5.0006074).
- Pseudopotentials: S. Goedecker, M. Teter and J. Hutter, [Phys. Rev. B 54, 1703 (1996)](https://doi.org/10.1103/PhysRevB.54.1703); C. Hartwigsen, S. Goedecker and J. Hutter, [Phys. Rev. B 58, 3641 (1998)](https://doi.org/10.1103/PhysRevB.58.3641); M. Krack, [Theor. Chem. Acc. 114, 145 (2005)](https://doi.org/10.1007/s00214-005-0655-y); values as kept by [CP2K](https://github.com/cp2k/cp2k-data).

## How far to trust it

The numbers were checked against the papers that the parameters come from, and [docs/validation.md](docs/validation.md) shows both side by side. Tight binding is as good as its parameters: read the section "Approximations and limits" that each paper gets, and compare with DFT or experiment before drawing conclusions about a new material.

## License

[Apache License 2.0](LICENSE). Copyright 2026 Francisco Iago Lira Passos. Third-party parts and the sources of the parameters are in [NOTICE](NOTICE).
