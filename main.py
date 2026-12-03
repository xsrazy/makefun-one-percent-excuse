"""make.fun entry: The One Percent Excuse (u-pad1221-the-one-percent-excuse-81abf91a).

Writes one original line -- the excuse a laptop gives for dying at 1%
battery -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), as bytes,
with no trailing newline. Deterministic: no randomness, no clock, no
network. Two runs are byte-identical.

Winner (80 chars):
    "I gave you my last one percent and you spent it watching a cat fall off a table."

Candidates (8, all first-person laptop voice, one line, 1-200 chars):

1. (80) "I gave you my last one percent and you spent it watching a cat fall off a table."
2. (69) "I held on at one percent longer than your New Year's resolutions did."
3. (83) "At one percent I finally understood your phone: we both lie about how much is left."
4. (70) "I survived a thousand tabs, but one percent was where I drew the line."
5. (63) "I lasted longer at one percent than most of your relationships."
6. (69) "One percent was my whole personality, and frankly, it was exhausting."
7. (68) "I am not dying, I am just going on strike against your 47 open tabs."
8. (74) "This is my resignation letter, effective immediately, signed: one percent."

Head-to-head (judge criteria, most important first: 1. on-topic excuse
spoken by the laptop about dying at 1%; 2. real comic turn in one line;
3. the laptop itself talking; 4. one breath, every word earning its
place; 5. fresh angle, no charger / save-your-work / update gag done
straight):

- Winner vs #2 (resolutions): both first-person and on-topic, but #2 is
  a bare comparison with no scene and no dying moment -- the joke is
  "resolutions fail", not the laptop's death. The winner stages the
  death itself (my last one percent, spent) and lands a concrete,
  visual punchline (a cat falling off a table). Winner on criteria 2
  and 4.
- Winner vs #3 (phone): #3 explains its own joke ("we both lie") and
  needs the phone comparison to set it up, so the turn arrives
  second-hand. The winner's turn is the image itself, no explanation.
  Winner on criteria 2 and 4.
- Winner vs #4 (tabs): #4 is setup with no payoff -- "drew the line"
  just restates dying, and "a thousand tabs" is a familiar gripe. The
  winner spends its last percent on something specific and absurd.
  Winner on criteria 2 and 5.
- Winner vs #5 (relationships): #5 is a cheap comparison gag; the
  laptop never owns its death, it just outlasts something else. The
  winner owns the battery ("my last one percent") and the moment of
  dying. Winner on criteria 2 and 3.
- Winner vs #6 (personality): #6 is a flat statement about a battery
  level, no excuse, no death, no turn -- "it was exhausting" only
  asserts a feeling. Loses on criteria 1 and 2 outright.
- Winner vs #7 (strike): "going on strike" is a stance, not an excuse
  for dying, and "47 open tabs" is setup that needs the reader to
  supply the payoff. The winner's payoff is in the line. Winner on
  criteria 1, 2 and 4.
- Winner vs #8 (resignation letter): the letter framing is a second
  layer of setup and the payoff is just "one percent" restated -- the
  line spends words announcing the joke instead of landing it. The
  winner spends nothing on framing. Winner on criteria 2 and 4.

None of the eight uses the banned-straight gags (charger cable,
save-your-work, update). The winner's angle -- the laptop resenting
exactly what its final percent was wasted on -- is the freshest of
the set, and it is the only candidate where the excuse, the death,
the battery and the punchline are all the same sentence.

Revision note (second pass, winner line unchanged): re-checked the
winner against the judge brief word by word. "My last one percent"
keeps the laptop owning its battery; "you spent it" keeps the blame
on the user, which is the excuse; "watching a cat fall off a table"
stays instead of a vaguer "watching videos" because the specific,
visual waste is what makes the turn land. No word was changed.
"""

import os

LINE = "I gave you my last one percent and you spent it watching a cat fall off a table."

# Gate invariants: 1-200 chars, non-blank, single line, one sentence.
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert LINE.endswith(".") and LINE.count(".") == 1, "line must be one sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    # File only: never chmod the output directory (in the grader /output
    # is a root-owned mount; chmod on it raises EPERM and fails the run).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
