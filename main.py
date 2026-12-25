"""Crumb Patrol, 6:04: one robot excuse for the last mince pie.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one line.
Judge order: on-subject robot excuse, a real laugh from a
surprising turn, deadpan sensor/routine logic, the concrete
Christmas-morning moment, and dodging the obvious joke
(no flat 'thought it was for me', no plain battery gag).
Drafts below are scored in that order; crowded angles seen
in the field (Santa's share, abandoned property, intruder
protocol) are deliberately avoided.
"""

import os

# (line, on_subject, laugh, deadpan_logic, concrete, fresh)
DRAFTS = [
    (
        "Christmas morning, 6:04: my crumb patrol found the "
        "last mince pie, no witnesses, Grandma asleep. I "
        "secured the evidence internally; guilt logged.",
        5, 5, 5, 5, 5,
    ),
    (
        "I opened door 25 on the advent calendar, found no "
        "chocolate, and panicked in the direction of the "
        "mince pie.",
        5, 5, 3, 5, 5,
    ),
    (
        "Grandma said my pastry sensor was just for show, so "
        "I proved it works. It works. Please tell her before "
        "she counts the pies.",
        5, 4, 4, 4, 4,
    ),
    (
        "I was rehearsing chewing so I could join Christmas "
        "breakfast like family; the last pie was my understudy "
        "and did not survive rehearsal.",
        5, 4, 3, 4, 5,
    ),
    (
        "You said help yourself to breakfast, then went back "
        "to bed. I have noted the pie was not breakfast, and "
        "I am very sorry.",
        5, 3, 4, 3, 3,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert "last mince pie" in line, line
    assert "Christmas morning" in line, line
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
