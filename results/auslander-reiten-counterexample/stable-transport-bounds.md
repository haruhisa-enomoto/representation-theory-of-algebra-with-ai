# Two finite stable-transport dimension bounds

Python QPA over Q verifies the small inputs to the
[stable-transport proof](../../threads/auslander-reiten-counterexample/notes/2026-10-09-204832-stable-transport-and-two-mutation-bounds.md).
The two specified mutations give raw triangular-algebra lower bounds 5152
and 9232. No new ARC pair or exact transported connecting dimension is claimed.

The program checks minimal approximation data over the 200-dimensional core,
the 25- and 68-dimensional mutated simple images, their 7- and 4-dimensional
quotients, the required maps on Hom spaces, six coefficient-module Hom rows,
and every possible projective subtraction allowed by the recorded socle
bounds. The four input coefficient modules are inherited from the
[periodic-quotient certificate](periodic-quotient-arc.md); their action
matrices are copied into this certificate, whose verifier checks their
relations and the new finite calculations. It does not repeat their earlier
projective-prefix and cosyzygy construction.

The lower bounds additionally use the constructing-agent argument in the
linked note. A finite computation alone is not an all-degree ARC proof.
There was no GAP call and no identified Python-QPA defect.

Generate from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_stable_transport_bounds.py --output data/auslander-reiten-counterexample/stable-transport-bounds.json
```

Verify the stored finite data:

```bash
uv run python experiments/auslander-reiten-counterexample/check_stable_transport_bounds.py --verify data/auslander-reiten-counterexample/stable-transport-bounds.json
```

The deterministic generation uses the existing local files
`data/auslander-reiten-counterexample/tensor-first-core.json` and
`data/auslander-reiten-counterexample/periodic-quotient-arc.json`.
The output includes their hashes and the core presentation, coefficient
actions, approximation matrices, finite Hom data, and arithmetic remainders.
Verification is self-contained from that output and does not rerun a search.

Run: 2026-10-09, /root. Backend: qpa-rust 0.1.0 through Python 3.12.11.
Conventions: right modules, traversal-order path products, vertices
ee,ef,fe,ff. Generation completed in about 30 seconds including core setup;
the two mutation blocks took 12.82 and 8.34 seconds.

Local, untracked output:

```text
data/auslander-reiten-counterexample/stable-transport-bounds.json
bytes: 88089
sha256: 7e9e5de23f57de5054b426601d73b941e7cb927915dc84c32dc2081917088a8c
```

The ordinary ARC record remains dimension 9688. The new bounds concern only
the two transported constructions before any further corner or quotient.
