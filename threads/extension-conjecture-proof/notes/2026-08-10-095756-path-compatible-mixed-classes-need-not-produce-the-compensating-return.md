# Path-compatible mixed classes need not produce the compensating return

Date: 2026-08-10T09:57:56+09:00
Agent: codex
Type: exact computational guardrail for the Claim 75 concatenation route

## Statement

Consider the 12-dimensional two-vertex algebra from Claim 4, with loops
`x,y`, arrows `a:1->2`, `b:2->1`, and relations

```text
x^2+ab,       xa+ay,       y^2,       ba,
all paths of length four.                                  (1)
```

Over each of `Q`, `GF(2)`, and `GF(5)`, let `S_1,S_2` be the right simples.
The exact minimal projective multiplicities begin

```text
source S_1: (1,0), (1,1), (1,1), (0,1), (1,0),
source S_2: (0,1), (1,1), (0,2), (1,1), (0,2).           (2)
```

Consequently

```text
dim Ext_A^3(S_1,S_2)=1,
dim Ext_A^1(S_2,S_1)=1,
dim Ext_A^4(S_1,S_1)=1.                                  (3)
```

Nevertheless the Yoneda product

```text
Ext_A^3(S_1,S_2) tensor Ext_A^1(S_2,S_1)
    -> Ext_A^4(S_1,S_1)                                  (4)
```

is zero. At the same time `Omega_A^4(S_1)~=S_1`. Thus the compensating
degree-four self-return is not the product of the evident degree-three
mixed escape with the degree-one return class.

More strongly, the dimensions of the spaces of new generators of the
self-Ext algebra in degrees zero through eight are

```text
(1,1,0,0,1,0,0,0,0).                                  (5)
```

Here a positive-degree generator means a class outside the span of every
binary product of positive-degree classes of smaller degrees. Thus the
degree-four return is a genuinely new generator of `Ext_A^*(S_1,S_1)`, not
merely a class independent of the particular mixed product in (4).

It is also not the opposite asymmetric mixed product. Exact comparison
lifting gives

```text
Ext_A^1(S_1,S_2) tensor Ext_A^3(S_2,S_1)
    -> Ext_A^4(S_1,S_1) = 0.                            (6)
```

These exhaust all positive-degree binary factorizations through simple modules:
factorizations through `S_1` vanish by (5), the two nontrivial asymmetric
factorizations through `S_2` vanish by (4) and (6), and the middle
factorization vanishes because `Ext_A^2(S_2,S_1)=0`. Hence the degree-four
periodicity class is a new generator of the full Yoneda category on
`S_1,S_2`.

This is verified exactly over all three displayed fields. In particular,
the rational calculation persists after scalar extension to every
characteristic-zero field.

## Verification

The maintained verifier constructs (1) through QPA's quotient-algebra
algorithms, computes the minimal syzygies, and records the complete
two-source projective multiplicity profiles through degree eight. For (4),
it computes basis maps

```text
alpha:Omega_A^3(S_1)->S_2,
beta:Omega_A(S_2)->S_1.
```

It lifts `alpha` to projective resolutions, restricts the lift to obtain

```text
Omega(alpha):Omega_A^4(S_1)->Omega_A(S_2),
```

and computes `beta Omega(alpha)` in the one-dimensional shifted model of
`Ext_A^4(S_1,S_1)`. Its coordinate is zero over each coefficient field.
The same syzygy-lifting algorithm repeated three times computes the reverse
degree split (6), again with zero coordinate.
It also computes, degree by degree, the span of all products of lower-degree
self-extension classes and a vector-space complement; the exact complement
dimensions give (5).

Exact command from the repository root:

```text
UV_CACHE_DIR=/tmp/hc-uv-cache uv run python \
  experiments/extension-conjecture-proof/verify_degree_three_escape.py
```

Engine: the `qpa` Python binding backed by `qpa-rust`, smoke-checked with
`tools/research_preflight.py --profile qpa-python`; right modules and
traversal-order path products. The tracked manifest is
[`degree-three-escape.json`](../../../results/extension-conjecture-proof/degree-three-escape.json),
and the verifier is
[`verify_degree_three_escape.py`](../../../experiments/extension-conjecture-proof/verify_degree_three_escape.py).

## Boundary exposed

Claim 75 cannot be closed by taking any path-compatible outgoing mixed
class and composing it with the first available incoming Ext class. Even in
the smallest exact escape-and-return model, the obvious product vanishes
while a new self-Ext-algebra generator supplies the return.

The universal square branch would need an identity tying its specific
comparison class to the independent compensating return, or an operation
higher than the ordinary binary Yoneda product. Support matching and
one-step concatenation are both insufficient.

## Canonical implications

- A path-compatible mixed Ext escape plus a reverse Ext class need not have
  nonzero Yoneda product.
- The degree-four return in the standard escape example is an independent
  generator of the full Yoneda category on the simples, not a binary product
  through either vertex.
- Claim 75 must be propagated through the full comparison or a higher
  operation, not arbitrary binary composition.
