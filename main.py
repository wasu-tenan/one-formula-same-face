"""Write the reusable AI image formula entry.

One formula locks Maya Rook's face, a Kodak Portra 400 style and a
3200K key light across three scenes, with fill-in slots and a
pass/fail checklist. The text is fixed so every run is identical.
"""

import os
from pathlib import Path

# Gate limits from the competition rules: entry.txt must be
# UTF-8 text of 1 to 1000 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 1000

# The entry text. Keep it inside the 1-1000 character gate: the
# face block and the style/light block are copied verbatim into
# every prompt, and only the {} slots in TEMPLATE ever change.
ENTRY = """MAYA ROOK, 34, archivist, never recast:
FACE (verbatim): oval, cheekbones 1.3x jaw; almond hazel eyes #6B4A2F, 1 eye-width apart, left iris +2mm; straight brows, 4mm gap; narrow nose, flared left nostril; full lower lip, mole 3mm below right mouth corner; tan #B07A52 skin, pores/freckles; centre-part black bob 2cm above shoulders, 3 silver strands left temple.
STYLE+LIGHT: Kodak Portra 400, grain 12%; palette only #0F4C4C/#D9A441/#F2E6D0; 3200K key 45deg left, 2:1; rim #9FC5D8 right; soft shadow, no flash/neon/airbrush.
TEMPLATE: [FACE]+[STYLE+LIGHT]+{scene=Jakarta bookshop}|{pose=3/4,chin level}|{wardrobe=mustard coat}|{camera=85mm f/2.8}; swap {} only.
SCENES: 1 Jakarta bookshop, shelving atlas. 2 Lisbon tram, cream scarf, ticket. 3 Kyoto lab, teal apron, labelling jars. Mole/bob/key unchanged.
CHECK: mole/eyes/bob exact? key left, shadow right? only 3 hexes? pores visible, 5 fingers, no extra people/text? Fail=new seed only. Reuse: swap FACE, keep ratios/hexes/light."""


def main() -> None:
    # Fail loudly rather than write an entry the gate would refuse.
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} chars, outside the gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
