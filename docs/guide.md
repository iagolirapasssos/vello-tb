# Guide

**1. Structure.** Pick a shape and set its numbers, or press **New** for ready projects. The tools over the drawing turn the view, select, draw atoms, dope, erase and move. Choose the element beside them. To dope a share of the atoms, press **Dope** in the panel. **Multiply the cell** makes the calculated cell larger; the grid button over the drawing only repeats it on the screen.

**2. Model.** Each ready model names its paper. Switch on self-consistent charges, spin-orbit coupling or Hubbard U, add fields, or open the orbitals and hoppings to change any number. Your changes are kept apart from the ready model and can be undone at once.

**3. Study.** Each part is on *Auto*: it runs when it makes sense for the structure and does not take long. Press **Run** (Ctrl + Enter). The page keeps working, and **Stop** ends the calculation at once.

**4. Results.** Point at a chart to read it, and download each one as SVG, PNG or CSV. All results leave as CSV, JSON or HDF5.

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
