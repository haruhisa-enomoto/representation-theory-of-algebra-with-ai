# Every critical singular path has length two

Date: 2026-08-27T04:00:55+09:00
Agent: codex

## Theorem

In a basic representation-finite algebra over an algebraically closed field,
every critical singular arrow path has length two.

The proof is classification-free and characteristic-independent.  Claims 29
and 30 contract a hypothetical longer path to one four-object seam, Claim 31
separates its reverse corner factors, and one eight-object coefficient
retraction gives the contradiction.

## 1. The critical seam data

Assume a critical path of length at least three exists.  Use Claim 30 and
write its contracted seam as

```text
b --α→ c --δ→ d --β→ a.                         (1.1)
```

Choose representatives with

```text
αδβ=0.                                                     (1.2)
```

Here:

- `α` is a full target-only arrow;
- `β` is a full source-only arrow;
- `δ` is a full bitransit arrow;
- `αδ` and `δβ` are full generators; and
- for compatible corner parameters `σ,ρ`,

  ```text
  σδ=δρ.                                                 (1.3)
  ```

Claim 29 gives nonzero sandwiches at the two seam cuts.  Since the corner
radicals are principal, this implies

```text
ασ≠0,                       ρβ≠0.                   (1.4)
```

Claim 31 gives the reverse separation

```text
[σ](δM(d,c))=0,             [ρ](M(d,c)δ)=0.        (1.5)
```

## 2. The eight-object one-relation source

Let `K` have eight vertices and seven arrows

```text
                         d₁ --β→ a₁
                         |
                         ρ
                         v
b₀ --α→ c₀ --δ→ d₀ --β→ a₀
             |
             σ
             v
       b₁ --α→ c₁,                                    (2.1)
```

where the central length-three path is subject to the sole relation

```text
(b₀→c₀→d₀→a₀)=0.                              (2.2)
```

All other paths are nonzero and no two distinct nonzero paths are parallel.
Thus `K` is a finite thin normed category.

Give `c₀,d₀` dimension `3`, give `c₁,d₁` dimension `2`, and give
the four remaining vertices dimension `1`.  The base-change group has
dimension

```text
2·3²+2·2²+4·1²=30.                                  (2.3)
```

The seven arrow matrices have total dimension

```text
3+9+3+6+2+6+2=31.                                      (2.4)
```

Relation `(2.2)` is one scalar equation.  On the open set where the first
column and its image under the central `3×3` matrix are nonzero, the last row
varies in a two-dimensional annihilator.  The relation locus therefore has a
constructible subset of dimension `30`.  Every orbit has dimension at most
`29`, because the common scalar subgroup fixes every representation on the
connected support.  Hence `K` is representation-infinite.

## 3. The occurrence in the critical seam

Map the arrows in `(2.1)` to the correspondingly labelled morphisms
`α,δ,β,σ,α,ρ,β` of `(1.1)`.  Relation `(2.2)` maps to
`(1.2)`.  The remaining length-two path images are

```text
αδ,             δβ,             ασ,             ρβ,
```

and are nonzero by the seam data.  Thus the resulting functor `F:K→A` is
nonzero on every nonzero source Hom-space.

Define a Hom retraction by residues on diagonal pairs, zero on source-zero
pairs, and coefficient projection on the following nonidentity pairs:

```text
central pairs:       [α], [δ], [β], [αδ], [δβ];
lower arm:           [σ], [α], [ασ];
upper arm:           [ρ], [β], [ρβ].                    (3.1)
```

The two copies of `[α]` and of `[β]` belong to different occurrence
pairs.  Expected products follow the source multiplication table, using
`(1.3)` for transport through `δ`.  The central product through all three
arrows gives zero on both sides by `(1.2)` and `(2.2)`.

Here is the complete exceptional-coefficient audit for the seven arrows:

```text
[ασ](sα),       s∈rad End(b),
[σ](hα),        h∈M(c,b),
[ρβ](βv),       v∈rad End(a),
[ρ](βq),        q∈M(a,d),
[σ](δr),        r∈M(d,c),
[ρ](rδ),        r∈M(d,c).                         (3.2)
```

The first four vanish by the one-way port and return estimates from the
proof of Claim 28.  The last two are exactly Claim 31.  All omitted generator
contexts are endpoint residues, corner-power shifts, or source-zero pairs
whose projection is identically zero.  Therefore `(3.1)` is a natural
two-variable Hom retraction.

Claim 4 transfers representation-infinite type from `K` to `A`, contradicting
the hypothesis.  No critical path of length at least three exists, so every
critical path has length two.

## Canonical implications

- Every singular arrow path contains a singular adjacent pair, by the
  minimal-critical-subpath argument of Claim 25.
- The first structural hypothesis `(C)` in Claim 25 is now proved.
- Zero detection is reduced to acyclicity of the singular-pair incidence
  graphs; no uniqueness theorem for the adjacent pair is needed.

