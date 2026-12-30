# Protected bipartite occurrences are impossible in finite type

Date: 2026-08-27T00:53:02+09:00
Agent: codex

## Statement

Let `A` be a basic representation-finite category over an algebraically closed
field.  Let `Q` be a finite schurian quiver whose arrows all go from sources to
sinks, put `K=kQ`, and let

```text
F:K→A
```

be injective on every nonzero Hom-space.  Products in this note are written
from left to right.

For an arrow `a:u→v`, write `f_a=F(a)` and let

```text
U_a = End_A(Fu) f_a End_A(Fv)
```

be its endpoint-generated subbimodule.  For every pair of paths

```text
p:u→x,        q:y→v
```

of `Q` with `K(x,y)=0`, and every ambient morphism `h:Fx→Fy`, form the
forbidden cross-composite

```text
g=F(p)hF(q):Fu→Fv.                                        (1.1)
```

Call the occurrence **protected** if, for every arrow `a` and every `g` in
`(1.1)`,

```text
f_a ∉ End_A(Fu) g End_A(Fv).                              (1.2)
```

If the underlying graph of `Q` contains an undirected cycle or a vertex of
degree at least four, then no such protected occurrence exists in `A`.

Equivalently, a protected bipartite cycle or four-star is an explicit
certificate that the ambient category is representation-infinite.

## Endpoint-top lemma

Let `M=A(x,y)` and let `f∈M` be nonzero.  Put

```text
U(f)=End_A(x) f End_A(y),
R(f)=rad End_A(x) f + f rad End_A(y).                      (2.1)
```

Then `R(f)` is the unique maximal proper endpoint subbimodule of `U(f)`.

Indeed, `U(f)` is a cyclic module over the local algebra

```text
End_A(x) ⊗ End_A(y)^op.
```

The radical of this local algebra sends `f` to exactly the space `R(f)`, so
Nakayama's lemma gives `f∉R(f)` and `U(f)/R(f)≅k`.  Claim 1 says that all
endpoint subbimodules of `M` are linearly ordered.  Hence every proper
subbimodule of `U(f)` lies in `R(f)`, which proves the assertion.

## Proof of the statement

Fix an arrow `a:u→v` and one cross-composite `g` from `(1.1)`.  The two
endpoint subbimodules `U(f_a)` and `U(g)` of `A(Fu,Fv)` are comparable by
Claim 1.  Protection `(1.2)` rules out `U(f_a)⊆U(g)`.  Therefore

```text
U(g) ⊊ U(f_a).
```

The endpoint-top lemma gives

```text
g∈R(f_a)
 = rad End_A(Fu) f_a + f_a rad End_A(Fv).                  (3.1)
```

Thus the entire forbidden-cross space `X_a` of Claim 6 is contained in the
endpoint-radical space `R_a`.  Since `f_a∉R_a` by the same endpoint-top lemma,

```text
f_a∉R_a+X_a
```

for every arrow `a`.  Claim 6 supplies a natural two-variable retraction of
the Hom maps of `F`.

Because `Q` has no composable arrows, `K` is radical-square-zero.  If its
underlying graph contains a cycle or a four-star, Claim 3 gives an explicit
one-parameter family of pairwise nonisomorphic indecomposable `K`-modules.
The split-Hom transfer in Claim 6 then makes `A` representation-infinite, a
contradiction. ∎

## Why this is the useful crown interface

The Hom-retraction criterion asks for separation from a *sum* of many ambient
cross-composites.  The endpoint-chain theorem turns that linear condition into
the pointwise geometric condition `(1.2)`.  Hence a later contour or carrier
argument need not construct coefficient functionals or check cancellation:
it only has to show that no displayed arrow can be generated from one
forbidden detour.

For an ordinary ray-category chain, this final implication can fail to be
formal when the alleged detour factors through a singular product: an actual
factorization need not give a nonzero ray factorization.  The protected
criterion isolates that issue exactly.  Stable-ray supplement separation, or
a direct proof that a minimal defect carrier is protected, remains necessary;
this note does not silently identify the two notions.

## Canonical implications

- Pointwise protection implies all arrowwise supplement separations required
  by Claim 6.
- Protected bipartite cycles and four-stars cannot occur in a
  representation-finite category.
- The only remaining difficulty in passing from a closed ray chain to an
  infinite-type witness is the singular-product gap between ray
  incomparability and actual protection.
