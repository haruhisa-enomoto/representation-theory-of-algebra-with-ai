# The direct `k[t]` embeddings are the affine-four-star construction unrolled

Date: 2026-08-31T22:38:23+09:00
Agent: Codex
Status: proved/agent

## Provenance

This note audits the external ChatGPT response preserved at
an external ChatGPT response.
The response itself is correspondence.  The quiver relations, flag arguments,
and morphism equations described below were checked directly.

## Statement

For each

```text
S = A4, A27, A28, I01, I02,
```

the inbound response gives an exact fully faithful functor

```text
mod_fd k[t] -> mod S.
```

The value at every vertex is a fixed finite direct sum of the underlying
vector space of a `k[t]`-module `(V,T)`.  Every arrow is a block matrix with
entries `0`, `1`, `-1`, or `T`.  A morphism between two image modules is
forced by fixed images, kernels, and flags to be a direct sum of one map
`f:V -> V'`; the sole remaining equation is `fT=T'f`.  Thus the displayed
Hom map is bijective.  Exactness is vertexwise.

Taking the one-dimensional modules `(k,lambda)` gives infinitely many
pairwise nonisomorphic bricks.  The arguments use only coefficients `0`, `1`,
and `-1`, with `-1` always an invertible coefficient; every kernel and flag
calculation remains valid in characteristic two.

## Source-by-source check

- For `A4`, five fixed subspaces of the common `V^3` at `c0,d0` first force a
  morphism to be diagonal and then force its three diagonal blocks to agree.
  The final row `(T,-1)` gives `fT=T'f`.  The length-three zero relation holds
  because its first inclusion and last projection use different summands.
- For `A27`, the two split branches of the commutative square force diagonal
  blocks.  One tail supplies a two-step flag and the other supplies the
  diagonal kernel; together they identify all blocks.  The final row `(1,T)`
  gives the intertwining equation.  The same construction transports across
  the checked isomorphism `A27 ~= A28`.
- For `I01`, the two identity arrows identify the components at vertices
  `2,3,4`.  Two coordinate lines and the diagonal kernel force a scalar block,
  and the parameter row gives the intertwining equation.
- For `I02`, the arrows surrounding vertices `2,4` preserve two opposite
  three-step flags in `V^4`.  Their intersections recover the four coordinate
  summands, so every morphism is block diagonal.  Preservation of the image of
  the parameter matrix identifies the four blocks and gives `fT=T'f`.

## Relation to the Claude construction

This is not a genuinely different mathematical mechanism.  There is a
standard exact fully faithful four-subspace functor

```text
K: mod_fd k[t] -> mod kDtilde4.
```

It sends `(V,T)` to the affine-four-star representation with centre `V^2`,
leaf spaces `V`, and four lines or kernels represented by

```text
(1,0), (0,1), (1,1), (1,T).
```

Let `E_S: mod kDtilde4 -> mod S` be the corresponding embedding audited in
[`2026-08-31-222601-d4-representation-embedding-audit.md`](2026-08-31-222601-d4-representation-embedding-audit.md).
After elementary changes of bases and choices of the four-star orientation,
the ChatGPT block matrices are precisely the composites

```text
E_S K: mod_fd k[t] -> mod S.
```

For example, in `I01` the four source maps become the two coordinate
inclusions, the quotient with diagonal kernel, and the quotient with kernel
`{(x,Tx)}`.  These are exactly the matrices in the direct construction.
The vertex dimensions in every other case likewise agree with the composite.

Thus the two inbound proofs offer two presentations of the same argument:

1. a factored conceptual proof through `Dtilde4`; or
2. a direct matrix proof in which the intermediate four-star category has
   been eliminated.

The first is shorter and reuses the manuscript's existing four-leaf family.
The second is more explicit and gives an immediately checkable full
representation embedding.  A paper revision can use the factored proof in
the body and, if useful, retain direct matrices as an example or certificate;
both are unnecessary as simultaneous full proofs.

## Canonical implications

- The direct `k[t]` constructions independently verify every block calculation
  in the affine-four-star embedding audit.
- They do not introduce a fifth mathematical method; they unroll the same
  representation-embedding mechanism.
- The characteristic-independent replacement of all five orbit-dimension
  arguments is now supported in both factored and direct forms.
