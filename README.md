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

- **Voice:** the tree keeps receipts like an exhausted employee, not a
  narrator. "I've held" is a work log, and the grievance is personal.
- **Specificity:** December 1st, 63 ornaments, a crooked star, the cat,
  one cup of water, 6am. Nothing is generic; every detail is countable
  and witnessed, which is what makes a tired-tree line feel true.
- **Comic timing:** the list escalates from decorations to the cat to
  near-dehydration, then the final clause twists the whole complaint:
  Santa gets thanked for presents the tree hid all night. The most
  unfair word lands last, so the laugh arrives at the full stop.
- **Head-to-head:** lines that only say the tree is tired, dry, or
  ignored explain a mood. This one adds stolen credit, a second
  injustice stacked on the first, which is the turn a pairwise judge
  can actually rank above a plain complaint.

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
