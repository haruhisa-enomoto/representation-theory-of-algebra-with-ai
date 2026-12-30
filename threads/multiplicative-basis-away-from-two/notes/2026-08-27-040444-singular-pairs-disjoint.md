# Distinct singular pairs share no arrow

Date: 2026-08-27T04:04:44+09:00
Agent: codex

## Theorem

In a basic representation-finite algebra over an algebraically closed field,
two distinct singular paths of length two do not share an arrow.

The proof is classification-free and characteristic-independent.  It uses
one six-object hereditary source, the inward-port transit lemma, and explicit
coefficient projections.

## 1. Reduction to a common first arrow

By Claim 24, a singular pair

```text
α:x→m,                    β:m→y
```

has `α` target-only and `β` source-only.  Hence one arrow cannot be the
second member of one singular pair and the first member of another: that
would require it to lack both endpoint ports, contrary to Claim 1.

Up to duality, it is therefore enough to exclude two distinct pairs

```text
αβ,                       αγ.                         (1.1)
```

Keep one representative of `α` fixed.  Apply the unit calculation of Claim
24 separately to `β` and `γ`, changing those second arrows at their source
port.  We may assume simultaneously that

```text
αβ=0=αγ.                                              (1.2)
```

Write `End_A(m)=k[t]/(t^N)`.  Singularity says that each middle sandwich is
nonzero.  Claim 28 says `αt²=0` or `t²β=0`; hence every insertion of
`t^q`, `q≥2`, vanishes between `α` and `β`.  Since the sandwich is
nonzero and `(1.2)` kills the constant term,

```text
αtβ≠0.                                                     (1.3)
```

Likewise,

```text
αtγ≠0,               αt^qβ=αt^qγ=0  for q≥2. (1.4)
```

## 2. Cross-factor exclusion

We need the two first-lower rays `tβ,tγ` to be separated from the
opposite direct arm.  Suppose, for example, that a product `γu`,
`u:y_γ→y_β`, had a nonzero coefficient on the ray `tβ`.  The
source-controlled chain `A(m,y_β)=End_A(m)β` then gives, after endpoint
unit adjustment,

```text
γu=(a₀+a₁t+⋯)tβ,              a₀≠0,             (2.1)
```

modulo terms below the displayed ray.  Multiply by `α`.  The left side is
zero by `(1.2)`, while `(1.3)`--`(1.4)` reduce the right side to

```text
a₀αtβ≠0,
```

a contradiction.  Therefore

```text
[tβ](γ A(y_γ,y_β))=0.                              (2.2)
```

Interchanging `β,γ` gives

```text
[tγ](β A(y_β,y_γ))=0.                              (2.3)
```

Terms strictly below `tβ` or `tγ` contain at least `t²` and vanish after
left multiplication by `α`, so the argument covers endpoint-unit multiples,
not merely literal equalities.

## 3. The six-object occurrence

Let `K` be the path category

```text
             u --β→ y₁
             |\
            t  γ→ z₁
             |
             v
             d --β→ y₂
              \
               γ→ z₂.                                  (3.1)
```

Thus the two central vertices are joined by `t`, and each has two leaves.
Put dimension `2` at `u,d` and `1` at the four leaves.  As in Claim 31, the
representation space and base-change group both have dimension `12`, while
every orbit has dimension at most `11`.  Hence `K` is
representation-infinite.

Map the five source arrows to `β,γ,t,β,γ`.  The two length-two paths
map to `tβ,tγ`, which are nonzero by `(1.3)`--`(1.4)`.  Define coefficient
projections on the seven nonidentity source Hom-spaces, residues on
diagonals, and zero on source-zero pairs.

The complete nonformal naturality audit is:

```text
[tβ](βv),       v∈rad End(y_β),
[tγ](γw),       w∈rad End(y_γ),
[t](βq),        q∈A(y_β,m),
[t](γr),        r∈A(y_γ,m),
[tβ](γu),       u∈A(y_γ,y_β),
[tγ](βu),       u∈A(y_β,y_γ).                    (3.2)
```

The first two vanish because `β,γ` are source-only: target-end radical
actions skip their first source layer.  The next two are their one-way return
estimates.  The last two are `(2.2)`--`(2.3)`.  Direct-arm cross-products have
two radical factors and cannot hit the ordinary-arrow coefficients
`[β],[γ]`.  All other contexts are power shifts or zero source pairs.
Thus coefficient projection is a natural Hom retraction.

Claim 4 transfers representation-infinite type from `K` to `A`, a
contradiction.  Distinct singular pairs cannot share their first arrow.  The
dual proof excludes a shared second arrow, completing the theorem.

## Canonical implications

- Every singular-pair incidence graph from Claim 25 is a matching, hence a
  forest.
- Together with Claim 32, both structural hypotheses of Claim 25 are now
  proved.
- All singular paths can therefore be annihilated simultaneously by
  independent same-ray arrow changes.

