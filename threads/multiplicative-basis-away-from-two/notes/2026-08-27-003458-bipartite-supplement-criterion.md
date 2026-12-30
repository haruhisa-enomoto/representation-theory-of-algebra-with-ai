# The bipartite supplement criterion

Date: 2026-08-27T00:34:58+09:00
Agent: codex
Status: proved/agent

## Result

Let `Q` be a finite quiver whose vertices are partitioned into sources and
sinks and whose arrows all go from a source to a sink.  Thus no two arrows
compose.  Assume there is at most one arrow between two vertices and put
`K=kQ`.

Let `A` be a basic finite-dimensional `k`-category with local endpoint
algebras, and let

```text
F:K→A
```

be a linear functor which is injective on every nonzero Hom-space.  Write
`f_a=F(a)` for an arrow `a:u→v`.

For every vertex `u`, let

```text
ε_u:End_A(Fu)→k
```

be the residue map.  For an arrow `a:u→v`, define its endpoint-radical space

```text
R_a=rad End(Fu) f_a + f_a rad End(Fv).                  (S.1)
```

Define its forbidden-cross space `X_a` to be the span of all composites

```text
F(p) h F(q):Fu→Fv                                      (S.2)
```

where `p:u→x` and `q:y→v` are paths of `Q`—necessarily identities or single
arrows—`h:Fx→Fy` is arbitrary, and

```text
K(x,y)=0.                                               (S.3)
```

If every displayed arrow is separated from its obstruction space,

```text
f_a ∉ R_a+X_a,                                          (S.4)
```

then the natural Hom map

```text
K(x,y)→A(Fx,Fy)                                         (S.5)
```

has a retraction natural in both variables.  Consequently, if `K` is
representation-infinite, then so is `A`.

Thus a bipartite affine or crown occurrence requires no informal cleavage
construction: the complete certificate is the finite list of nonmemberships
`(S.4)`.

Path products in this note are written from left to right.

## 1. Coefficient projections

Fix an arrow `a`.  By `(S.4)`, elementary finite-dimensional linear algebra
gives a functional

```text
ℓ_a:A(Fu,Fv)→k
```

such that

```text
ℓ_a(f_a)=1,                 ℓ_a(R_a+X_a)=0.             (1.1)
```

Indeed, extend a basis of `R_a+X_a` by `f_a` and then to a basis of the whole
Hom-space; take the coefficient of `f_a`.

Define maps

```text
E_x,y:A(Fx,Fy)→K(x,y)                                  (1.2)
```

as follows:

- if `x=y`, use `ε_x` times the identity of `x`;
- if there is an arrow `a:x→y`, use `ℓ_a` times `a`;
- otherwise use zero.

The normalization in `(1.1)` and `ε_x(1)=1` show immediately that `E` is a
retraction of `(S.5)`.

## 2. Naturality

It remains to prove that `E` is natural.  For paths

```text
p:u→x,                 q:y→v
```

and an ambient morphism `h:Fx→Fy`, naturality is the single equation

```text
E_u,v(F(p)hF(q))=p E_x,y(h) q.                         (2.1)
```

There are only three cases.

1. **All source morphisms are identities.**  Equation `(2.1)` is tautological.

2. **The middle source Hom is an identity.**  Suppose, for example, that
   `x=y=v` and `p=a:u→v`.  Write

   ```text
   h=ε_v(h)1_v+h₀,             h₀∈rad End(Fv).
   ```

   Then

   ```text
   ℓ_a(f_a h)=ε_v(h)
   ```

   because `f_a h₀∈R_a`.  This is `(2.1)`.  The source-endomorphism case is
   identical using the first summand of `(S.1)`.

3. **The middle source Hom is zero.**  The right side of `(2.1)` is zero.
   If the outside Hom `K(u,v)` is also zero, so is the left side by definition.
   If `K(u,v)=ka`, the composite on the left is one of the generators of
   `X_a` in `(S.2)`, and `(1.1)` again makes it zero.

There are no further cases.  If `K(x,y)` contains a nonidentity arrow, no
nonidentity `p` can end at its source and no nonidentity `q` can start at its
target, because all arrows go from sources to sinks.  Thus `(2.1)` holds
universally.

The maps `(1.2)` give the desired two-variable Hom retraction.  Claim 4 now
transfers representation-infinite type from `K` to `A`.

## Why this helps with closed chains

The occurrence quiver of a closed alternating chain is a bipartite cycle, and
its path category has the monodromy family of Claim 3.  The chain
incomparabilities are intended to prove exactly `(S.4)` for stable
representatives of its rays.  Hence the whole Jans--Roiter chain criterion
splits into two independent statements:

```text
ray incomparability ⇒ supplement separation (S.4),

supplement separation ⇒ explicit infinite type.
```

The second statement is now completely proved.  The first is the remaining
local power-and-transit lemma; it is no longer mixed with adjunctions,
module families, or a long list of naturality squares.

## Canonical implications

- A finite Hom-retraction certificate for a bipartite occurrence is equivalent
  to checking the arrowwise separations `(S.4)`.
- The remaining self-contained chain-criterion obligation is precisely the
  stable-ray supplement-separation lemma.
