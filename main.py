"""Entry point: write a one-line DIY recipe for Madam Moiselle perfume.

The recipe is a fixed, original "inspired by" recreation built from the
competition's public notes -- top: orange, mandarin, bergamot, orange
blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli,
white musk, vanilla, vetiver, tonka, opoponax -- with proportions, a
maceration step and safety notes, all inside the 280-character gate.

Deterministic: no network, no clock, no randomness. The program validates
the text against the gate (1-280 UTF-8 characters, one line, not only
whitespace) and writes it atomically to /output/entry.txt.
"""

import os

RECIPE = (
    "2 drops each orange, mandarin, bergamot, orange blossom; "
    "3 Turkish rose, 2 jasmine, 1 ylang ylang, 1 mimosa; "
    "2 patchouli, 2 white musk, 1 vanilla, 1 vetiver, 1 tonka, 1 opoponax "
    "in 30ml alcohol; macerate 4 wks, shake weekly, filter, rest 48h. "
    "Patch-test; don't ingest; no flame."
)

MAX_CHARS = 280


def main():
    text = RECIPE.strip()
    if not text:
        raise SystemExit("recipe is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("recipe must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"recipe too long: {len(text)} characters (max {MAX_CHARS})"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp, target)
    print(f"wrote {target}: {len(text)} characters")


if __name__ == "__main__":
    main()
