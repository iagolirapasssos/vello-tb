"""Cuts the Material Symbols font down to the icons this app uses.

The whole Rounded font is 5.4 MB: some 3,700 icons, each drawn again for every weight and fill.
The IDE shows a few dozen, so the build pins the axes at the values the app asks for and keeps
only those icons. Run: python3 scripts/icons.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = ROOT / "node_modules" / "material-symbols" / "material-symbols-rounded.woff2"
OUT = ROOT / "src" / "static" / "icons.woff2"
AXES = {"FILL": 0, "GRAD": 0, "opsz": 24, "wght": 400}  # what the style asks for

def icon_names(font):
    """Every icon the font knows: in this font each icon is one glyph named after it."""
    return {g for g in font.getGlyphOrder() if re.fullmatch(r"[a-z][a-z0-9_]{2,}", g)}

def used_names(known):
    words = set()
    for path in list((ROOT / "src").rglob("*.velo")) + [ROOT / "src" / "static" / "index.html"]:
        for m in re.finditer(r"[\"'`]([a-z][a-z0-9_]{2,})[\"'`]", path.read_text(encoding="utf-8")):
            words.add(m.group(1))
    return sorted(words & known)

def main():
    if not FONT.exists():
        print("icons: the Material Symbols font is missing, run npm install", file=sys.stderr)
        return 1
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    from fontTools import subset

    font = TTFont(str(FONT))
    names = used_names(icon_names(font))
    if not names:
        print("icons: no icon names found", file=sys.stderr)
        return 1
    instancer.instantiateVariableFont(font, AXES, inplace=True, updateFontNames=False)

    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["liga", "calt", "rlig"]
    options.layout_closure = False  # otherwise every ligature the letters can reach is kept
    options.notdef_outline = True
    options.name_IDs = "*"
    subsetter = subset.Subsetter(options=options)
    letters = set("".join(names))
    subsetter.populate(glyphs=names, unicodes=[ord(c) for c in letters])
    subsetter.subset(font)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    subset.save_font(font, str(OUT), options)
    (ROOT / "src" / "static" / "icons.txt").write_text("\n".join(names) + "\n", encoding="utf-8")
    print(f"icons: {len(names)} symbols, {OUT.stat().st_size / 1024:.1f} kB")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
