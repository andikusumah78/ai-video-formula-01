#!/usr/bin/env python3
"""Write the locked AI animation formula to /output/entry.txt.

The sealed gate takes UTF-8 text of 1 to 1000 characters that is not
only white space. The formula below names a prompt template, the
workflow step by step, the tool chain and the exact settings, locks
the character (sheet plus fixed seed plus one reference still), the
sound (one voice, sound design, music plan) and the visual quality
(9:16, 24fps, a single style), and applies it scene by scene to
"Milo the Orange Cat and the Rain Lantern". Pure Python stdlib, no
network calls, same bytes on every run.
"""

from pathlib import Path
import unicodedata

ENTRY = """AI ANIMATION FORMULA \u2014 Milo and the Rain Lantern
CHARACTER SHEET (paste verbatim every scene): Milo, small orange tabby cat, big green eyes, blue knitted scarf. Pixar-style 3D, soft warm light, seed 424242. One Milo ref still, reused every scene.
PROMPT TEMPLATE: '[SHEET] + [action], [camera], [light], seed 424242, 9:16, 24fps, smooth motion, no text.'
TOOLS: image gen (ref) > video gen (seed locked) > editor (cut, grade, mix).
WORKFLOW: 1 render Milo ref still. 2 generate each scene from ref + template, seed locked. 3 edit in story order. 4 mix sound. 5 re-render drift from the ref still.
SOUND: rain -18dB, piano 60bpm, Milo's meow = one cloned voice, same take.
SCENES: 1 Milo walks alone in gentle rain, lantern unlit, dolly-in. 2 Lantern glows warm gold, rain turns to sparkles, push-in. 3 Milo shares the light with friends under one big umbrella, wide shot.
CARRY-OVER: each scene starts from the last frame before it + same sheet, seed, voice; drift is fixed from the ref still."""

OUT_PATH = Path("/output/entry.txt")

# Every lock the formula promises, plus the scene application.
REQUIRED_PARTS = (
    "CHARACTER SHEET",
    "PROMPT TEMPLATE",
    "SOUND:",
    "SCENES:",
    "CARRY-OVER:",
)


def check_text(text):
    """Refuse anything the gate would refuse, before writing."""
    for part in REQUIRED_PARTS:
        if part not in text:
            raise SystemExit("formula is missing its " + part + " part")
    size = len(text)
    if size < 1 or size > 1000:
        raise SystemExit("formula must be 1-1000 characters, got %d" % size)
    if not text.strip():
        raise SystemExit("formula must not be only white space")
    if text != text.strip():
        raise SystemExit("formula must not start or end with white space")
    for ch in text:
        if ord(ch) < 0x20 and ch not in "\n\t":
            raise SystemExit("formula must not hold control characters")
        if ord(ch) == 0x7F:
            raise SystemExit("formula must not hold control characters")
        # Format characters (category Cf, e.g. zero-width space U+200B
        # or BOM U+FEFF) and non-breaking space U+00A0 look like nothing
        # or like a space, yet the gate counts them as content, so the
        # formula must hold none of them.
        if unicodedata.category(ch) == "Cf" or ch == "\u00a0":
            raise SystemExit("formula must not hold invisible characters")


def main():
    check_text(ENTRY)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    # The gate reads this file, so read it back and compare.
    landed = OUT_PATH.read_text(encoding="utf-8")
    if landed != ENTRY + "\n":
        raise SystemExit("entry.txt differs from the formula")
    check_text(landed.rstrip("\n"))


if __name__ == "__main__":
    main()
