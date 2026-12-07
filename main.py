#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the repeatable formula to /output/entry.txt for the sealed gate
(UTF-8 text of 1-1000 characters, not only white space). The formula
names the prompt template, the workflow step by step, the tool chain
and the exact settings, locks the character (sheet + fixed seed +
reference still), the sound (one voice, sound design, music plan)
and the visual quality (9:16, 24fps, one style), and applies it scene
by scene to "Milo the Orange Cat and the Rain Lantern". Pure Python
stdlib, no network, deterministic.
"""

import os
import unicodedata

ENTRY = """AI ANIMATION FORMULA \u2014 Milo and the Rain Lantern
CHARACTER SHEET (paste verbatim every scene): Milo, small orange tabby cat, big green eyes, blue knitted scarf. Pixar-style 3D, soft warm light, seed 424242. One Milo ref still, reused every scene.
PROMPT TEMPLATE: '[SHEET] + [action], [camera], [light], seed 424242, 9:16, 24fps, smooth motion, no text.'
TOOLS: image gen (ref) > video gen (seed locked) > editor (cut, grade, mix).
WORKFLOW: 1 render Milo ref still. 2 generate each scene from ref + template, seed locked. 3 edit in story order. 4 mix sound. 5 re-render drift from the ref still.
SOUND: rain -18dB, piano 60bpm, Milo's meow = one cloned voice, same take.
SCENES: 1 Milo walks alone in gentle rain, lantern unlit, dolly-in. 2 Lantern glows warm gold, rain turns to sparkles, push-in. 3 Milo shares the light with friends under one big umbrella, wide shot.
CARRY-OVER: each scene starts from the last frame before it + same sheet, seed, voice; drift is fixed from the ref still."""


def main():
    text = ENTRY
    # The formula is only complete when all three locks and the scene
    # application are in it: character sheet, sound plan, carry-over
    # rules, and the three Milo scenes.
    for required in ("CHARACTER SHEET", "PROMPT TEMPLATE", "SOUND:",
                     "SCENES:", "CARRY-OVER:"):
        if required not in text:
            raise SystemExit("entry text is missing " + required)
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry text must be 1-1000 characters")
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    if any(ord(ch) < 0x20 and ch not in "\n\t" or ord(ch) == 0x7F for ch in text):
        raise SystemExit("entry text must not contain control characters")
    # Invisible characters the gate would count as content but a reader
    # (and the judge) cannot see: Unicode format characters (category Cf,
    # e.g. zero-width space U+200B, BOM U+FEFF) and the non-breaking space
    # U+00A0, which is not ordinary whitespace yet looks identical to it.
    if any(unicodedata.category(ch) == "Cf" or ch == "\u00a0" for ch in text):
        raise SystemExit("entry text must not contain invisible format characters")
    if text != text.strip():
        raise SystemExit("entry text must not start or end with whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != text + "\n":
        raise SystemExit("entry.txt does not match the entry text")
    if not 1 <= len(content) <= 1000:
        raise SystemExit("entry.txt must be 1-1000 characters")


if __name__ == "__main__":
    main()
