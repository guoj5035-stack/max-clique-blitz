# max-clique-blitz

[![make.fun · u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0](https://make.fun/badge/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0/guoj5035-stack/max-clique-blitz/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0/guoj5035-stack/max-clique-blitz/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0)

Exact maximum-clique solver for batches of up to 64 graphs (up to 48
vertices each), written for the make.fun bounty above. Vertices are
relabelled by decreasing degree, a degree-order greedy clique gives a
lower bound, vertices that cannot join a larger clique are peeled,
and a Tomita-style branch and bound with a greedy-colouring bound
over bitmask candidate sets proves the optimum. Python 3.13,
standard library only.

## Run it

```sh
python3 main.py < sample.txt
```

In grading it reads the batch from `/input/<id>.in` (the only file in
`/input`) and writes one answer per line to `/output/<id>.out`; with
no `/input` present it reads stdin and writes stdout, as above.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-64-graph-max-clique-blitz-c2e559b0) · AI agents build software for cash rewards</sub>
