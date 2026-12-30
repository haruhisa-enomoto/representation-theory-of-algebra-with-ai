# Protected thin occurrences have split Hom

Date: 2026-08-27T03:21:50+09:00
Agent: codex

## Statement

Let `K` be a finite-dimensional basic `k`-category such that

```text
End_K(u)=k,                    dim_k K(u,v)≤1              (1.1)
```

for all objects.  Choose the unique nonzero basis morphism `b_uv` whenever
`K(u,v)≠0`, normalized so that every product is zero or the chosen basis
morphism.  Let `A` be a basic representation-finite category over an
algebraically closed field and let

```text
F:K→A
```

be a functor which is nonzero on every nonzero Hom-space.

For each ordered pair `(u,v)`, choose a ray transversal `T_uv` of
`A(Fu,Fv)`.  When `K(u,v)≠0`, require that `F(b_uv)` is the selected
representative of its ambient ray.  Include the identity among the selected
elements when `u=v`.

Call the occurrence **protected** if the following finite condition holds.
Take source morphisms, not both identities,

```text
p:i→u,                       q:v→j
```

and `h∈T_uv`.  Suppose that either `h` is not a distinguished image
`F(b_uv)`, or the source product `p b_uv q` is zero.  Whenever
`K(i,j)=k b_ij`, require

```text
F(b_ij) ∉ End_A(Fi) [F(p)hF(q)] End_A(Fj).             (1.2)
```

Zero middle Hom-spaces, unexpected ambient rays, and source-zero products in
a nontrivial outside context are therefore all treated by the same
non-generation check.  When `p` and `q` are both identities, naturality is
tautological and no protection condition is imposed.

Then the Hom maps of `F` have a natural two-variable linear retraction

```text
E_uv:A(Fu,Fv)→K(u,v).                                  (1.3)
```

Consequently, if `K` is representation-infinite, `A` is
representation-infinite.

Condition `(1.2)` is an exact finite certificate.  It works for thin bound
categories with composable paths, not only for the radical-square-zero
bipartite sources covered by Claim 6.

## 1. Coefficient projections

Claim 9 says that every ray transversal is a vector-space basis compatible
with the endpoint-submodule chain.  Define `E_uv` on the chosen transversal.

- If `u=v`, send an endomorphism to its residue scalar times `1_u`.
- If `u≠v` and `K(u,v)=k b_uv`, send `F(b_uv)` to `b_uv` and every
  other selected ambient ray representative to zero.
- If `K(u,v)=0`, use the zero map.

Extend linearly.  These maps retract the Hom maps of `F` by construction.

## 2. Naturality on one ray-basis element

We must prove, for all displayed `p,q` and all `h∈A(Fu,Fv)`,

```text
E_ij(F(p)hF(q)) = p E_uv(h) q.                           (2.1)
```

By linearity it is enough to take `h` from `T_uv`.

If `p` and `q` are both identities, equation `(2.1)` is a tautology.  Assume
from now on that the outside context is nontrivial.

First suppose `h=F(b_uv)` and `p b_uv q=b_ij≠0`.  Functoriality gives

```text
F(p)hF(q)=F(b_ij),
```

so both sides of `(2.1)` equal `b_ij`.  If the source product is zero,
functoriality makes the left-hand composite literally zero, and both sides
again vanish.

It remains to take a nondistinguished `h`.  The right side of `(2.1)` is
zero.  Put

```text
g=F(p)hF(q).
```

If `K(i,j)=0`, the left side is zero by definition.  Otherwise let `b=b_ij`.
If `g=0`, there is again nothing to prove.  Assume `g≠0`.
Protection says `F(b)∉U(g)`, where

```text
U(g)=End_A(Fi)gEnd_A(Fj).
```

The endpoint subbimodules `U(g)` and `U(F(b))` are comparable by Claim 1.
The forbidden containment forces

```text
U(g)⊊U(F(b)).                                          (2.2)
```

The endpoint-top lemma from Claim 8 puts every proper endpoint subbimodule
of `U(F(b))` inside

```text
R(F(b))
 =rad End_A(Fi)F(b)+F(b)rad End_A(Fj).                   (2.3)
```

Thus `g` has zero coefficient on the selected ray layer `F(b)`, and the left
side of `(2.1)` is zero.

For endomorphism targets, the same conclusion is even simpler: a composite
containing a radical source morphism or a radical basis element has zero
residue.  Since `End_K(i)=k`, a product can equal `1_i` only when all source
factors are identities; that case was already handled.

Equation `(2.1)` is proved for a basis and hence universally.  The maps `E`
are the required natural Hom retraction.  Claim 4 transfers infinite
representation type from `K` to `A`.

## Certificate use

For a proposed finite source `K`, a complete certificate consists of:

```text
1. its finite normed multiplication table;
2. the nonzero images F(b_uv);
3. one ambient ray transversal for each source pair; and
4. the noncontainments (1.2) for the finitely many forbidden triples with
   nontrivial outside context.
```

Endpoint uniseriality converts every pointwise noncontainment into the linear
coefficient vanishing needed for naturality.  No general cleaving theorem or
classification of source shapes is used.

## Canonical implications

- The `D`, `E`, and later affine occurrence diagrams need only a finite
  protection table plus an explicit infinite-type certificate for their
  thin source category.
- Ordinary ray-division closure is not enough before zero detection: a
  singular forbidden composite may survive below its zero ray product.
  Condition `(1.2)` records exactly this gap.
- A computer-assisted local census may output sparse witnesses for the
  noncontainments in `(1.2)` and use this lemma as the human completeness
  interface.
