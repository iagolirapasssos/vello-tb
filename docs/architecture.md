# Architecture

```
src/
  tb/                     the library: no page, no network, usable alone (use tightbinding)
    tb_elements           masses, radii, colors, electrons
    tb_orbitals           bases s to f, rotations, two-center rules, spin-orbit matrices
    tb_lattice            cells, periodic neighbour lists, supercells, strain
    tb_build              crystals, ribbons, tubes, tori, coils, cones, scrolls, twisted layers, slabs, wires, dots
    tb_defects            doping, vacancies, adatoms and the other changes, one function for each
    tb_hamiltonian        H(k) and S(k): hopping laws, environment terms, fields; edit_hoppings for custom terms
    tb_linalg             eigenvalues (Householder and QL, Cholesky), sparse shift-invert, counting of levels
    tb_kspace             Monkhorst-Pack meshes, paths, smearing
    tb_scf                self-consistent charges, Hubbard mean field, Broyden mixing
    tb_kpm                Chebyshev expansion for thousands of atoms
    tb_analysis           densities, projections, masses, optics, Chern numbers
    tb_transport          surface Green functions, conductance, thermopower
    tb_mechanics          energy, forces, stress, relaxation, elastic constants, phonons
    tb_models             published parameters and the bibliography
    tb_ruler              distances and angles, and the change that sets one
    tb_cloud              orbitals, spin and charge in space, surfaces, cube files
    tb_fast               the inner loops of the eigenvalue solver in WebAssembly SIMD
    tb_dft                input files for SIESTA, Quantum ESPRESSO and VASP, zip files
    tb_io                 XYZ, CIF, POSCAR, Wannier90, SKF, and bands and densities from DFT
    tb_config             the configuration file: defaults, checks, JSON and YAML
    tb_jobs               a study cut into small independent jobs for any number of cores
    tb_export             CSV, JSON, HDF5
    tb_compare            RMSE and alignment against DFT
    tb_article            the paper: text, LaTeX, Markdown, HTML
  work/                   the pool of cores: hand (one core), team (many), remote (a cluster over HTTP);
                          server, ranks and batch for the program without a page
  ide/                    the page: state, small interface pieces, viewer, charts, one file for each panel;
                          render, figure and movie make the pictures and animations of papers
  app.velo                puts the page together
  engine.velo             the worker file: planner, core, helper and the runner of programs
  cluster.velo            the program for the other computers
build.velo                makes the site in dist/
site/                     the pages beside the IDE (a paper calculated again)
papers/                   the programs behind those pages, and their numbers
tests/                    library, cluster and browser tests
```

Two ideas hold it together.

**A study is data.** The interface only edits a plain map, the configuration. The library takes that map and gives another map back, the results. The same configuration gives the same numbers in the page, on a cluster and in a terminal, and random choices carry their seed.

**Jobs do not know where they run.** `tb_jobs` asks a pool to run named tasks (`levels`, `dos`, `optics`, `phonon`...) on lists of arguments. The pool can be one core, the workers of the page or a cluster. The page itself only draws, so it answers while a calculation runs.

```mermaid
flowchart LR
  P[Page: panels, viewer, charts] -->|configuration| S[Study worker: plans]
  S -->|jobs| W1[Core 1]
  S -->|jobs| W2[Core 2]
  S -->|jobs over HTTP| C[Cluster program]
  C --> T1[Threads]
  C --> J[Computers that joined]
  S -->|results| P
```

## Adding things

- **A model:** one entry in `MODELS` (tb_models.velo) with its reference in `REFS`.
- **A shape:** a function in tb_build.velo, a line in its `build`, and its fields in `src/ide/catalog.velo`.
- **A property:** a task in `run_task` and a stage in `study` (tb_jobs.velo), a chart in `src/ide/plots.velo`, a paragraph in tb_article.velo.
