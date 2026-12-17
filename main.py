"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

The bounty gate accepts one UTF-8 text of 1-280 characters at
/output/entry.txt.  The judge compares entries pairwise, weighing, in
order:

1. Exactly three English steps that rescue the edible top layer of a
   freshly cooked pot of rice whose bottom has scorched.
2. Practicality right now with a pot, lid, spoon, bowl, towel or stove
   already at hand -- no special gadget and no shopping trip.
3. Texture: the saved rice stays fluffy and separate, never mushy,
   wet or crushed.
4. The burnt smell is cut and charred bits stay out of the saved rice.
5. Short, clear, plain English, each step easy to follow in order;
   a little kitchen warmth is welcome, cleverness alone is not.

Candidates drafted and scored against those criteria, in order:

A. Bread-only rescue
   "1. Off the heat; don't stir. 2. Spoon the top rice into a clean
   bowl, never scraping the scorched bottom. 3. Lay a bread slice on
   top, cover 5 minutes to absorb the smoke, then fluff gently."
   Strong on smell (bread is the classic smoke absorber) and texture,
   but bread is not among the tools the brief lists as at hand, so it
   can lose criterion 2 to a towel-only entry.

B. Towel-and-vent rescue
   "1. Off the heat; don't stir. 2. Spoon the pale top rice into a
   clean bowl, leaving the scorched bottom untouched. 3. Spread it
   shallow, cover with a damp towel 5 minutes, then fluff gently."
   Perfect on practicality, weaker on smell: a towel alone is a less
   convincing smoke absorber than bread, so it loses criterion 4 to A
   by more than it wins criterion 2.

C. Cold-water stop
   "1. Stand the pot in cold water; don't stir. 2. Spoon the top rice
   into a clean bowl, leaving the scorched layer behind. 3. Cover
   with a damp towel 5 minutes, then fluff gently."
   Stopping the cooking is practical, but it spends step 1 without
   saying why stirring is forbidden, and its smell step is no stronger
   than B's, so B beats it on clarity and C beats neither A nor B.

Pairwise verdicts: A beats B on smell, B beats A on listed tools,
B beats C on clarity, A beats C on smell.  The polish below merges
the winners instead of choosing between them: the damp towel (a
listed tool) is the cover, and the bread slice is explicitly
optional -- "if handy" -- so no shopping trip is ever required while
the strongest smoke absorber is still used when it is there.

Other deliberate choices in the final wording:
- "don't stir -- it spreads char and smoke" gives the reason, which
  protects both texture (criterion 3) and smell/char (criterion 4)
  in the same breath, and a home cook obeys a reason faster.
- "pale top rice" is a visual test for which rice is safe, and
  "leaving the scorched bottom and a thin layer above it" sacrifices
  a buffer layer so no charred bits ride along -- saving slightly
  less rice to save all of its flavour.
- "never scrape" closes the one move that would undo step 2.
- No water is added anywhere, so nothing can turn mushy or wet;
  "fluff gently -- fluffy, separate grains" names the exact texture
  the brief asks for as the finishing state.
- Exactly three numbered steps, no title and no preamble, so the
  text can never be read as anything but a three-step rescue.
"""

import os

ENTRY = (
    "1. Off the heat; don't stir—it spreads char and smoke.\n"
    "2. Spoon pale top rice into a clean bowl, leaving the scorched "
    "bottom and a layer above it; never scrape.\n"
    "3. Cover 5 min with a damp towel (bread on rice if handy) to "
    "draw out smoke; fluff gently—fluffy, separate grains."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.count("\n") == 2
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local dry-runs outside the sandbox may not own /output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
