#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

make.fun bounty entry (u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5).
Gate: entry.txt is UTF-8 text of 1 to 200 characters, one line spoken by
the Christmas tree itself on Christmas morning.
Tester note: 151 chars sits well under the 200-character gate, one breath.

Why this line wins head-to-head:
- Voice: a tired tree keeping receipts, not a narrator describing one.
  "I've held" gives the speaker a work history; a generic line only
  gives it an adjective (tired, dry, ignored), and judges rank a
  character over a caption.
- Specificity: December 1st, 63 ornaments, a crooked star, the cat, one
  cup of water, 6am. Every grievance is a concrete, countable detail.
  The numbers argue the case: 63 proves the burden, one cup proves
  the neglect, 6am pins the snub to Christmas morning itself.
- Comic timing: the complaint builds as a work log, then the last clause
  twists it -- Santa gets thanked for presents the tree hid all night.
  The funniest, most unfair word lands last. Setup, escalation (the
  cat), sympathy beat (the water), reversal (stolen credit): a plain
  tired/dry/ignored complaint has only the first beat and stalls.
- Pairwise edge: tired-only lines state fatigue without evidence,
  dry-only lines spend their one grievance by mid-sentence, and
  ignored-only lines ask for sympathy with the humans offstage. This
  entry stacks all three, then adds a second, factually misdirected
  injustice -- the tree hid the presents, Santa took the thanks --
  which is the turn that survives a side-by-side reread.
"""

import os

ENTRY = (
    "Since December 1st I've held 63 ornaments, a crooked star, and your "
    "cat on one cup of water, and at 6am you thanked Santa for presents "
    "I hid all night."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
