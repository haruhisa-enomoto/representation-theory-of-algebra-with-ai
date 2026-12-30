Date: 2026-08-29T20:11:56+09:00
Agent: Codex
Status: proved/agent

# A nine-object Hom retract replaces the missing-length theorem

## Proposition

Let `k` be an algebraically closed field.  Products of paths are written from
left to right.  Let

```text
Λ = kQ/(el-r², le, lre, lr², r²e, r³),
```

where

```text
r:b→b,   e:b→x,   l:x→b,   d:z→x.
```

Then `Λ` is representation-infinite.  The proof is uniform in the
characteristic and uses neither a missing-length theorem nor covering theory.

## 1. The finite source

Let `F` be the bound category with objects `1,…,9`, arrows

```text
ρ₁:1→2,   ρ₂:2→4,   ε₁:1→3,   λ₁:3→4,
δ₆:6→5,   λ₅:5→2,   ε₂:2→8,   δ₉:9→8,   δ₇:7→3,
```

and relations

```text
ε₁λ₁=ρ₁ρ₂,                 λ₅ε₂=0.             (1.1)
```

It is useful to picture a commutative diamond on `1,2,3,4`, two length-two
arms `6→5→2` and `9→8←2`, and the remaining arm `7→3`.

The Tits form of this presentation is

```text
q(v)=Σᵢvᵢ²-Σ_{a:i→j}vᵢvⱼ+v₁v₄+v₅v₈.
```

For

```text
v=(3,5,4,3,2,1,2,2,1)
```

one has

```text
Σᵢvᵢ²=73,       Σ_{a:i→j}vᵢvⱼ=86,
v₁v₄+v₅v₈=13,  hence q(v)=0.                  (1.2)
```

Here is the short dimension argument behind the usual nonpositive-Tits
certificate.  The affine variety of `F`-representations of dimension vector
`v` sits in an affine space of dimension `86`.  Relation `(1.1)` imposes at
most `3·3+2·2=13` scalar equations, so this variety has dimension at least
`73`.  The base-change group has dimension `Σᵢvᵢ²=73`, while its diagonal
scalar subgroup fixes every representation.  Every orbit therefore has
dimension at most `72`.  Consequently there are infinitely many orbits.  If
`F` had only finitely many indecomposable modules, there would be only
finitely many direct-sum isomorphism classes of the fixed dimension vector
`v`, a contradiction.  Thus `F` is representation-infinite.

For completeness, the affine-dimension fact just used is the elementary
height bound: the common zero set of `m` polynomials in affine `N`-space, if
nonempty, has an irreducible component of dimension at least `N-m`.  The zero
representation shows nonemptiness here.  This is a direct dimension count,
not an openness or deformation-transfer argument.

## 2. The occurrence inside `Λ`

Define a functor `Φ:F→Λ` on objects by

```text
1,2,4 ↦ b,          3,5,8 ↦ x,          6,7,9 ↦ z,
```

and on arrows by

```text
ρ₁,ρ₂ ↦ r,     ε₁,ε₂ ↦ e,     λ₁,λ₅ ↦ l,
δ₆,δ₇,δ₉ ↦ d.
```

The two relations in `(1.1)` map respectively to `el=r²` and `le=0`, so `Φ`
is well defined.  Its surviving Hom basis consists of the nine identities and
the following fifteen entries:

```text
F(1,2):r      F(1,3):e      F(1,4):r²     F(1,8):re
F(2,4):r      F(2,8):e      F(3,4):l
F(5,2):l      F(5,4):lr
F(6,2):dl     F(6,4):dlr    F(6,5):d
F(7,3):d      F(7,4):dl     F(9,8):d.     (2.1)
```

All displayed words belong to the normal basis

```text
1_b,r,r²; 1_x; 1_z; e,re; l,lr; d,dl,dlr
```

of `Λ`.  For each pair `(i,j)`, define

```text
πᵢⱼ:Λ(Φi,Φj)→F(i,j)
```

to take the coefficient of the word displayed in `(2.1)` (or of the identity
when `i=j`) and to be zero if `F(i,j)=0`.  Multiplication by any of the nine
source arrows on either side commutes with these projections.  Indeed, the
only nonmonomial product is `el=r²`, and the only killed source product is
`le`; the remaining products are read directly from the twelve normal words.
Thus `π=(πᵢⱼ)` is an `F`-`F`-bimodule retraction

```text
Λ(Φ-,Φ-) → F(-,-)
```

of the map induced by `Φ`.

The complete finite check has `222` left and right naturality identities.  It
is verified over the integers by

```text
experiments/multiplicative-basis-characteristic-two/
external_fold_hom_retract.py.
```

## 3. Why a Hom retract detects infinite type

We record the elementary categorical argument.  For a finite `F`-module `N`,
let `Φ₊N` denote left Kan extension to `Λ`, and let `Φ*` denote restriction.
The `F`-bimodule decomposition

```text
Λ(Φ-,Φ-) = F(-,-) ⊕ ker π
```

gives, naturally in `N`,

```text
Φ*Φ₊N = N ⊕ (N⊗_F ker π).                         (3.1)
```

Suppose that `Λ` were representation-finite, with indecomposable modules
`X₁,…,X_t`.  If `N` is an indecomposable `F`-module, decompose `Φ₊N` into the
`X_s`.  By `(3.1)`, `N` is an indecomposable summand of a finite direct sum of
the fixed restrictions `Φ*X_s`.  Krull--Schmidt then leaves only finitely many
possibilities for `N`.  This would make `F` representation-finite, contrary
to Section 1.  Hence `Λ` is representation-infinite.

## Comparison with the earlier route

The shape of `F` is the occurrence displayed in Figure 51 of Bautista,
Gabriel, Roiter, and Salmerón, *Representation-finite algebras and
multiplicative bases*, Invent. Math. 81 (1985), 217–285, published page 261.
The argument above reconstructs the exact local source, its Hom retraction,
and the implication for representation type.  It does not import their
cleaving or covering results.

The previous regression proof produced a `30`-dimensional indecomposable
`Λ`-module and then invoked Bongartz's missing-length theorem.  The present
proof removes both that module and that theorem.  Its nonformal content is one
nine-object diagram, the null-vector calculation `(1.2)`, and the coordinate
projection table `(2.1)`.

## Evidence

- Exact certificate:
  [external_fold_hom_retract.py](../../../experiments/multiplicative-basis-characteristic-two/external_fold_hom_retract.py).
- Recorded output:
  [external_fold_hom_retract.md](../../../results/multiplicative-basis-characteristic-two/external_fold_hom_retract.md).

## Canonical implications

- The remaining external-entrance case in full fold isolation no longer
  depends on Bongartz's missing-length theorem.
- The old `30`-dimensional module remains a valid cross-check but is no longer
  load-bearing.
- The next campaign step is to attach this local obstruction to the existing
  human last-entrance reduction and then reconstruct the characteristic-two
  normalization package.
