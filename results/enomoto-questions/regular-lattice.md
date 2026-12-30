# Twelve-element regular lattice certificate

Date: 2026-09-12T21:43:00.047128+09:00
Agent: /root
Status: verified-computationally for the single finite lattice

The Q20 attachment supplies the following upper covers, on vertices 0–11:

```text
0: 1,3,8     1: 2,5      2: 7,9     3: 4,5
4: 6,10      5: 6        6: 7       7: 11
8: 9,10      9: 11      10: 11     11: none
```

Run from the repository root:

```sh
uv run python experiments/enomoto-questions/verify_regular_lattice.py
```

Backend: Python 3.12.11 standard library; exact finite sets and integers.
There is no coefficient field, module side or algebra engine in this pure
order calculation. The verifier derives meet/join, semidistributivity,
cover-generated congruences, canonical labels and core-label sets from the
covers. Its congruence-uniformity check uses bijectivity of the standard
join- and meet-irreducible congruence maps. The 18 edges give degree three
at every vertex. The core-label order has incomparable maximal common lower
bounds 3 and 4 for vertices 7 and 10, hence is not a lattice.

The complete run passed. Its machine-readable certificate and software/time
metadata are at `data/enomoto-questions/regular-lattice.json` (ignored by Git).
The script embeds the small input and regenerates that output, so the record
is reproducible without the ignored file. There was no broader lattice search.
The [mathematical audit](../../threads/enomoto-questions/notes/2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md#eno-020)
checks the source theorem which turns this finite witness into a torsion-lattice
nonrealizability result.
