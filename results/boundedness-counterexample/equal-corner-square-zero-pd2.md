# Finite checks for the square-zero-extension second-Ext bound

Date: 2026-09-05T13:02:46+09:00
Agent: Codex
Status: verified-computationally

The engine is the source-faithful QPA Rust port through its Python binding,
distribution `qpa-rust` version `0.1.0`. The field is `GF(2)`; modules
are right modules and path products are in traversal order. The session's
`qpa` preflight passed.

The output specifies every left and right arrow-action matrix on the
square-zero bimodule, in bases with `L_b=1` and `R_a=1`. The verifier
constructs the corresponding quiver quotient in QPA, imposes square-zero
return ideal, and checks dimension `2+m+4r` and projective Loewy lengths
four and three.

| Example | Forward arrows m | Return arrows r | Module dimension | dim Ext² | Bound |
|---|---|---|---|---|---|
| Each of the five old normal forms | 2 | 2 | (1,2) | 2 | 2 |
| Three-forward example | 3 | 2 | (2,3) | 2 | 2 |
| Four-forward example | 4 | 3 | (3,4) | 3 | 3 |

The first five modules are the inflated hereditary projective at vertex
zero. The last two are `P_0/(b c_0)A`. Each has projective dimension
exactly two and top supported at vertex zero. From its minimal resolution

```text
0 -> P_1^s -> P_0^u direct-sum P_1^v -> P_0^t -> N -> 0
```

QPA verifies `s=u>0`, `v<t`, and
`dim Ext^2(N,N)>=u((m-1)t-v)>0`.

Exact command, from the repository root:

```bash
uv run python experiments/boundedness-counterexample/verify_equal_corner_square_zero_pd2.py --output data/boundedness-counterexample/equal-corner-square-zero-pd2.json
```

Output: `data/boundedness-counterexample/equal-corner-square-zero-pd2.json`.
The [proof note](../../threads/boundedness-counterexample/notes/2026-09-05-130246-second-ext-for-equal-corner-square-zero-extensions.md)
proves the unrestricted theorem over any field. These seven checks do not
constitute a module census.
