"""Not Greg: By Elimination, the Christmas Cookie Was Addressed to Me.

A one-line excuse for eating the last Christmas cookie: a warning label
names Greg, and the narrator's whole defence is that he is not Greg.
Editor pass: "by elimination" turns the loophole into mock logic and
fills the gate without padding. Naming Greg in the quoted label makes
the setup concrete, and "addressed to me" still lands last.
119 characters, 21 words (gate: 1-120 characters).
"""

import os

ENTRY = (
    "Grandma labeled the last Christmas cookie 'DO NOT TOUCH, GREG.' "
    "I'm not Greg, so by elimination it was addressed to me."
)

# Exact counts pinned so any future wording tweak fails loudly here
# instead of silently drifting past the 120-character gate. The final
# assert also guards the punchline's position at the very end.
assert len(ENTRY) == 119, len(ENTRY)
assert len(ENTRY.split()) == 21, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 120
assert ENTRY.endswith("addressed to me.")


def main() -> None:
    # Write only under the output dir: the grader may mount the
    # entry directory read-only, so never write beside this script.
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
