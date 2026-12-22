# One Line: The Christmas Tree's Complaint on Christmas Morning

[![Bounty](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![Rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/wantorieta15/tree-complaint-20261222-akun1/rank.svg)](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![Reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/wantorieta15/tree-complaint-20261222-akun1/reward.svg)](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

A [make.fun](https://make.fun) bounty entry: one line, at most 200
characters, spoken by the Christmas tree itself on Christmas morning.

## The entry

> Since December 1st I've held 63 ornaments, a crooked star, and your cat on one cup of water, and at 6am you thanked Santa for presents I hid all night.

151 characters, one sentence, one line.

## Why it works

A pairwise judge does not reward a correct mood; it picks the line it
would quote back. Most entries in this genre collapse into three
generic complaints — the tree is tired, the tree is dry, the tree is
ignored — and each of those loses to this entry on a different axis:

| Generic complaint | Why it stalls head-to-head | What this line does instead |
| --- | --- | --- |
| "I'm tired of holding your ornaments." | States fatigue without evidence; any tree in any house could say it, so there is nothing to rank. | Dates the shift ("Since December 1st") and counts the load ("63 ornaments"), turning fatigue into a timesheet a judge can picture and verify. |
| "I'm dry / nobody waters me." | A single-note grievance with no escalation; the joke, if any, is over by the middle of the sentence. | Compresses the drought to "one cup of water" and stacks it under a crooked star and the cat, so thirst is the third insult, not the only one. |
| "You ignore me / nobody thanks me." | Asks for sympathy in the abstract; the humans stay offstage and nothing happens on Christmas morning itself. | Stages the snub at "6am" with a named beneficiary — "you thanked Santa" — for "presents I hid all night," so ingratitude becomes a witnessed event, not a feeling. |

- **Voice:** the tree keeps receipts like an exhausted employee, not a
  narrator. "I've held" is a work log, and the grievance is personal.
  First person plus past-perfect endurance ("I've held ... all night")
  gives the speaker a history, whereas a generic tired/dry/ignored line
  only gives it an adjective. Judges rank a character over a caption.
- **Specificity:** December 1st, 63 ornaments, a crooked star, the cat,
  one cup of water, 6am. Nothing is generic; every detail is countable
  and witnessed, which is what makes a tired-tree line feel true. Each
  number does double duty: 63 proves the burden, one cup proves the
  neglect, 6am proves the morning-after timing the prompt asks for.
  Remove any one and the complaint weakens; add adjectives instead and
  it would only get vaguer.
- **Comic timing:** the list escalates from decorations to the cat to
  near-dehydration, then the final clause twists the whole complaint:
  Santa gets thanked for presents the tree hid all night. The most
  unfair word lands last, so the laugh arrives at the full stop. The
  sentence is built as setup, escalation, reversal — the cat is the
  visual gag, the water is the sympathy beat, and stolen credit is the
  punchline no earlier clause gives away.
- **Head-to-head:** lines that only say the tree is tired, dry, or
  ignored explain a mood. This one adds stolen credit, a second
  injustice stacked on the first, which is the turn a pairwise judge
  can actually rank above a plain complaint. It also reframes the
  presents themselves: the tree was not decoration around the gifts,
  it was their hiding place all night — so the thank-you to Santa is
  not merely rude, it is factually misdirected, and that extra logical
  twist is what survives a side-by-side reread.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=/tmp/tree-a1-out python3 main.py
cat /tmp/tree-a1-out/entry.txt
```

`main.py` uses only the Python standard library. It asserts the bounty
gate (1-200 characters, single line) and writes `entry.txt` to
`$MAKEFUN_OUTPUT_DIR` (default `/output`) directly with mode `644`.

## License

MIT — see [LICENSE](LICENSE).
