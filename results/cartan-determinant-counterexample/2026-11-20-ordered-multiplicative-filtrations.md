# The radical and socle depths of the ordered algebra

Date: 2026-11-20T06:13:35+09:00
Agent: /root/dg, /root

The deterministic standard-library Python 3.12.11 replay expands the 39-letter presentation into 2,499 nonempty normal words and assigns their depths using the eleven integer scores in [the proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-061335-the-minimum-length-of-a-balanced-multiplicative-filtration.md). It checks all 9,602 internal cuts, the four-by-four Peirce counts at each depth and all sixteen sandwich ranks used to force the ninth power. The exact successive totals are 35, 112, 196, 404, 336, 536, 368, 416, 96. It checks that (0,6,9,12,19,31,32) has maximal length and that there is no reflected quadratic product through 2. These last two facts give the lower and upper witnesses for [all subdivision lengths](../../threads/cartan-determinant-counterexample/notes/2026-11-20-061335-the-exact-socle-depth-of-an-exchange-quotient.md).

From the repository root:

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_multiplicative_filtrations.py > data/cartan-determinant-counterexample/2026-11-20-ordered-multiplicative-filtrations.json
```

The output includes all nine Peirce matrices. Its SHA-256 is `269193ffcf8da3eacb57e92ffe39db880067397e9c7c46df9a84cb830906fd24`. All checks count monomial coordinates without field-dependent division.
