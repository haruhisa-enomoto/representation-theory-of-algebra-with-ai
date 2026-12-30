# Finite obstructions for the proper basic skew-seed corners

Date: 2026-10-10T00:07:39+09:00
Agent: /root
Status: verified-computationally over Q at the finite scope below

This package supports the
[proper-corner obstruction](../../threads/auslander-reiten-counterexample/notes/2026-10-10-000739-proper-skew-seed-corner-obstruction.md).
It leaves the ARC dimension record at 7708. The perfect-factorization and
branch-lifting consequences are proved in that note; the computation supplies
the exact finite inputs.

## Scope and conventions

The input is the ten-dimensional rational algebra

    C=Q<e,f;x:e→e,u:e→f,t:f→e>/(x², utu−3xu, tut−6tx),

with beta(x)=−x, beta(u)=u, beta(t)=−t. Python QPA computes its basis and
multiplication. Host arithmetic forms the tensor product and factor-swap
skew product. QPA computes every rational span and coordinate used to
construct the basic corners and their presentations.

Vertices are 0=ee+, 1=ee−, m={ef,fe}, p=ff+, q=ff−. The program verifies:

- the Cartan and beta-twisted trace matrices of the full basic seed,
  of dimension 116;
- the explicit trace identity for each of the eight corners retaining p
  and omitting q;
- Ext¹(S_p,S_p) of dimension one in the four corners retaining p,q and
  omitting m, of dimensions 8,26,26,56;
- the first positive self-extension in the remaining proper corners:
  degree three for {m,p,q} and {0,m,p,q}, and degree five for {1,m,p,q},
  in each case of dimension one;
- finite projective resolutions of all indecomposable injectives of the
  95-dimensional corner {0,1,m,p}, giving dimensions (0,0,2,4) on both sides.
- symbolic weighted-trace identities for every scalar twist
  alpha_s(x)=s x, alpha_s(t)=s t, alpha_s(u)=u on that 95-dimensional seed,
  including s=−1 and s²=−1.

This partitions all fifteen proper vertex subsets containing p. It is not
a census of other seeds or twists. The saved presentations include the
images of their arrows in the explicit skew product. Quotient dimensions
agree with the constructed corner bases. Paths multiply in traversal order;
QPA uses right modules, and the left injective calculation uses the opposite
algebra. All arithmetic is exact over Q with q=2.

## Reproduction

From the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_basic_skew_seed_corners.py --output data/auslander-reiten-counterexample/basic-skew-seed-corners.json
uv run python experiments/auslander-reiten-counterexample/check_basic_skew_seed_corners.py --verify data/auslander-reiten-counterexample/basic-skew-seed-corners.json
```

The program has no external data input. Verification reconstructs the stated
finite corners from C and compares every saved check; it does not repeat an
open-ended search. Generation completed in 16.81 seconds. The backend is
the Python binding to the source-faithful QPA Rust engine, qpa-rust 0.1.0,
with Python 3.12.11. SymPy 1.14.0 checks only the scalar polynomial identities.
A fresh verification of the final certificate passed in 16.81 seconds.
The session preflight passed. No GAP call was made.

The local output is
`data/auslander-reiten-counterexample/basic-skew-seed-corners.json`,
292046 bytes, SHA-256
`acf3055e25c91f4a7a2f3df41321d059200ed74a96bd74e4a83eac5fb1feb7f6`.
It is ignored by Git; this manifest and the program provide the regeneration
record. Metadata timestamps may change the hash on regeneration.
