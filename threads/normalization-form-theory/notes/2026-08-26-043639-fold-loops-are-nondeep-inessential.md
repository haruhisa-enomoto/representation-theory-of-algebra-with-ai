# Fold loops are absent from nondeep essential coordinates

Date: 2026-08-26T04:36:39+09:00
Agent: codex
Status: proved/agent

## Proposition 164

Let `P=ray(A)` for a basic finite-dimensional representation-finite algebra
over an algebraically closed field, and let `r` be the base loop of a
completed folded carrier.  Then `r` does not occur exactly once on one side
of any nondeep essential contour.  In particular a marked characteristic-two
fold loop is not a nondeep essential arrow.

The statement is deliberately narrower than the full protected-loop theorem:
an essential contour with deep common value is not excluded here.

## 1. A fold loop cannot be an endpoint of a bridge

Write the folded return as

```text
U=r²,                         r³≠0.
```

Let `a` be the first cycle arrow and `d` the last.  The two factorizations of
`r³` show

```text
ra≠0,                         dr≠0.                 (164.1)
```

Suppose an unramified bridge leaves the folded base through an arrow `g`.
Its bridge relation makes `rg≠0`.  Use three occurrences of the base and map
the following acyclic quiver into `P`:

```text
                         a
                       ↗
base₀ --r→ base₁ --r→ base₂
                       ↘
                         g .                         (164.2)
```

The unoriented source is affine `D̃₄`.  Every source path survives by
`r²≠0`, `(164.1)`, and `rg≠0`.  At its only branching source the complete
cleaving test says that each of `r,a,g` must not factor through either of the
other two.  These six conditions hold because they are three distinct
quiver arrows: a nontrivial factorization of one would contradict
irreducibility, while equality of two rays would identify the corresponding
arrows.  Thus `(164.2)` is cleaving, contrary to representation-finiteness.

If the bridge enters the folded base, use `dr≠0` and the opposite occurrence

```text
                         d
                       ↘
base₀ ←r-- base₁ ←r-- base₂
                       ↗
                         g .                         (164.3)
```

Its six sink conditions are the exact dual.  Hence no unramified bridge can
use a folded base loop as either endpoint parameter.

The exact certificate

```text
uv run python \
  experiments/normalization-form-theory/fold_loop_nondeep_essentiality.py
```

checks the affine Cartan null root `(1,2,1,1,1)`, positive definiteness of
every proper principal minor, and the complete six source and six sink
factorization conditions.  At the null root the representation variety and
base-change group both have dimension eight, while common scalars stabilize
every representation; hence the affine source has infinitely many
isomorphism classes over every algebraically closed field.

## 2. Exhausting nondeep contours

Let `(p,q)` be nondeep and essential, and suppose that `r` occurs exactly
once in `p` in one of the endpoint forms used to define an essential arrow.

If the contour has distinct endpoints, the endpoint theorem and the later
carrier completion leave two possibilities.

1. In the simple-side locus, claims 48 and 56 make both sides the two arms of
   an exact clean diamond.  Its complete relative quiver has six displayed
   arrows and no loop at any of its four vertices, so `p` cannot contain
   `r`.
2. In the two-port locus, claims 30--31 make the bridge unramified and claim
   43 makes its full generator one quiver arrow between its two endpoint
   loops.  The unique primitive loop at the folded endpoint is `r`, so
   Section 1 gives a contradiction.

It remains to consider equal endpoints.  The endpoint reduction puts the
common ray in a positive corner-power layer.  Claim 31 says that an
essential nondeep power contour has order exactly two, and claim 42 identifies
its completed folded carrier.  Distinct folded carriers cannot share the
base by claim 35, so this is the given carrier.  If, for example,

```text
p=r u                         and                         p=r²
```

as rays, ray cancellation gives `u=r`.  Since `r` is irreducible, a quiver
path representing it has length one and is the loop arrow itself.  Thus `p`
contains two occurrences of `r`, not one.  The terminal occurrence case is
dual.

These alternatives exhaust claim 29 and prove Proposition 164.

## Canonical implications

- Remove every marked fold loop from the support needed to normalize
  nondeep contour functions.
- Reduce the protected-loop scalar-holonomy gate to deep essential contours
  (or to an argument which bypasses their individual classification).
- Do not yet invoke the full penny-farthing isolation statement or conclude
  `H²(P_Y,k×)=0`.
