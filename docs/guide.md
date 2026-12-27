# Guide

**1. Structure.** Pick a shape and set its numbers, or press **New** for ready projects. The tools over the drawing turn the view, select, draw atoms, dope, erase and move. Choose the element beside them. To dope a share of the atoms, press **Dope** in the panel. **Multiply the cell** makes the calculated cell larger; the grid button over the drawing only repeats it on the screen.

**Distances.** The ruler (key 7) measures between any two atoms. Point at an end and drag it, or type the distance with four decimals: one side moves, only that atom, both, or the whole material by the same share. The change is a line of the list like any other. **View**, **Distances and angles** shows the length of the bonds and hides it again. Choose a model whose hopping follows the distance, or the electrons will not notice.

**2. Model.** Each ready model names its paper. Switch on self-consistent charges, spin-orbit coupling or Hubbard U, add fields, or open the orbitals and hoppings to change any number. Your changes are kept apart from the ready model and can be undone at once.

**3. Study.** Each part is on *Auto*: it runs when it makes sense for the structure and does not take long. Press **Run** (Ctrl + Enter). The page keeps working, and **Stop** ends the calculation at once.

**4. Results.** Point at a chart to read it, and download each one as SVG, as PNG at 600 or 1200 dpi, or as CSV. All results leave as CSV, JSON or HDF5.

**Figures.** Pictures for a paper, with soft shadows, at the width of one or two columns and up to 1200 dpi: the structure, the states next to the gap as orbitals in space, the spin and the charge of each atom as clouds, arrows and colors, the dipole, the vibrations. White, black or transparent background, scale bar, axes, legend. As PNG, as SVG to edit, or as a cube file for VESTA and VMD.

**Animations.** In the same tab: the camera goes around, a state goes through its phase, the atoms vibrate, or a field, a strain, a distance or U changes and each frame is its own study. They leave as MP4, GIF or PNG frames. In **Study**, *When it finishes* makes every figure and animation by itself. **Everything** puts figures, animations, charts, tables and results in one zip.

**5. Article.** The text follows what was calculated. The pencil opens a section: write in simple Markdown with `$formulas$`, and cite with `[@key]`. Your text stays when the study runs again.

**6. VelloScript.** A program can call `study`, `plot`, `table`, `open` and `show`, and the whole library as `tb`:

```
let gaps = []
for n in 4..=16 {
  let r = await study({
    model: "graphene-pz",
    structure: {build: {kind: "nanotube", n: n, m: 0, cells: 1}},
    study: {optics: false, transport: false, energy: false}
  })
  gaps.push(r.gap.value)
}
plot("Gap of (n, 0) tubes", {"n": Array.from({length: 13}, (_, i) => i + 4), "Gap (eV)": gaps}, {dots: true})
```

**Change the studies** holds two functions, `structure(s)` and `hamiltonian(sys)`, that every study started with the button uses.

**7. Cluster.** See [cluster.md](cluster.md).
