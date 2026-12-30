Date: 2026-07-20 23:39:30 JST
Agent: codex
Type: proof and explicit classification

# Ordinary limit irreducibles and global boundary/section transfer

## 1. Outcome and conventions

Write `JI(L)` and `MI(L)` for the nonbottom binary join-irreducibles and
the nontop binary meet-irreducibles of a complete lattice `L`.  This note
does not use `JI` as an abbreviation for complete irreducibility.

There are two outcomes.

First, Claim 47 admits an exact binary upgrade for every finite-dimensional
algebra over every field:

```text
JI(PT(A))
 = {(T,mod A):T∈JI(L_Q(A))}
   ⊔ {(ψ(F),F):F∈MI(L_S(A))},                       (1.1)

MI(PT(A))
 = {(mod A,F):F∈JI(L_S(A))}
   ⊔ {(T,φ(T)):T∈MI(L_Q(A))}.                       (1.2)
```

Thus ordinary global irreducibility introduces no extra interaction
between the two halves: all of it is transferred from ordinary boundary
irreducibility.

Second, for the algebraically closed Kronecker algebra, the coordinate
model of Claim 68 gives the complete list of ordinary boundary
irreducibles.  Besides the complete irreducibles there are only two
join-limit families and one meet-limit class.  Substitution in (1.1)--(1.2)
then gives every ordinary global limit irreducible explicitly.

## 2. Binary global boundary/section theorem

Recall the universal decompositions

```text
(T,F)=(T,mod A)∨(ψ(F),F),
(T,F)=(T,φ(T))∧(mod A,F).                           (2.1)
```

They immediately force any binary join-irreducible onto the lower boundary
or the `ψ`-section, and any binary meet-irreducible onto the upper boundary
or the `φ`-section.

The down-set of `(T,mod A)` is exactly the corresponding boundary down-set,
and boundary joins agree with joins in `L_Q(A)`.  Consequently

```text
(T,mod A)∈JI(PT(A))  iff  T∈JI(L_Q(A)).             (2.2)
```

Fix a proper `F∈L_S(A)`, put `T₀=ψ(F)`, and write `x=(T₀,F)`.  If

```text
x=(T₁,F₁)∨(T₂,F₂),                                 (2.3)
```

then `F=F₁∩F₂`.  If `F` is meet-irreducible, one `F_i` equals `F`.
The corresponding pair lies below `x`, and minimality of `ψ(F)` forces its
first half to equal `T₀`; hence that factor is `x`.  Therefore `x` is
join-irreducible.

Conversely, suppose

```text
F=F₁∩F₂,  F₁⊋F,  F₂⊋F.                             (2.4)
```

Let `G_i=mp_{T₀}(F_i)` be the least partner of `T₀` containing `F_i`.
Claim 47's intersection lemma, whose proof works for arbitrary families,
gives

```text
G₁∩G₂=F.                                           (2.5)
```

Both `(T₀,G_i)` are strictly below `x`, while the global join formula and
(2.5) give

```text
x=(T₀,G₁)∨(T₀,G₂).                                 (2.6)
```

Thus `(ψ(F),F)` is join-irreducible exactly when `F` is
meet-irreducible.  This proves (1.1); module duality proves (1.2).
The unions are disjoint because a meet-irreducible `F` is not `mod A`, and
dually.

This proof is genuinely binary: replacing the two factors by an arbitrary
family recovers Claim 47's complete-irreducible theorem.

## 3. Kronecker coordinate operations

Assume now that `k` is algebraically closed and

```text
A=k(1⇉2).
```

Use Claim 68's notation

```text
P_n=(k^n⇉k^(n+1)),
R_{λ,n}=(k^n⇉k^n),
I_n=(k^(n+1)⇉k^n),
```

where `λ∈Λ=P¹(k)`, `n≥1` for regulars, and `P₀=S₂`, `I₀=S₁`.
After deleting the independent Boolean object `I₀`, the submodule lattice
is `L'`, whose elements are

```text
A(p,h)=add(P[≤p]∪⋃_λR(λ,≤h_λ)),  |h|≤p+1,
U_a=add(all P,all R,I[≥a]),       a≥1,
U_∞=A(∞,(∞)_λ).
```

For type-A elements, coordinatewise minimum gives the meet, while

```text
A(p,h)∨A(q,g)
 =A(max{p,q,|max(h,g)|-1},max(h,g)).                (3.1)
```

The sums and `-1` in (3.1) are interpreted with `0-1=-1` and
`∞-1=∞`.  Every type-A element lies below `U_∞`, and

```text
U₁>U₂>⋯>U_∞.                                       (3.2)
```

Finally,

```text
L_S(A)≅L'×2.                                       (3.3)
```

## 4. All ordinary join-irreducibles of `L'`

They are exactly

```text
A(p,0),                         p≥0,                (4.1)
A(p,(p+1)e_λ),                 p≥0, λ∈Λ,           (4.2)
U_a,                            a≥1,                (4.3)
F_pp=A(∞,0),                                         (4.4)
E_λ=A(∞,∞e_λ),                 λ∈Λ.                 (4.5)
```

The first three families are the completely join-irreducibles

```text
Cogen P_p,  Cogen R_{λ,p+1},  Cogen I_a.
```

The last two are ordinary but not completely join-irreducible.

### 4.1 Finite preprojective height

Let `p<∞` and `d=|h|`.  If `0<d≤p`, choose `λ` with `h_λ>0`.  Then

```text
A(p,h)=A(p-1,h)∨A(p,h-e_λ),                         (4.6)
```

and both factors are strict.  If `d=p+1` and the support of `h` contains
distinct `λ,μ`, then

```text
A(p,h)=A(p,h-e_λ)∨A(p,h-e_μ).                       (4.7)
```

This leaves only (4.1) and (4.2).  They are join-irreducible directly from
(3.1): a join attaining the full preprojective coordinate in (4.1), or the
single saturated tube coordinate in (4.2), must contain the target as a
factor.

### 4.2 Infinite preprojective height

If `0<|h|<∞`, then for any positive coordinate

```text
A(∞,h)=A(|h|-1,h)∨A(∞,h-e_λ).                       (4.8)
```

If `h` has at least two positive coordinates, lower different positive
coordinates in two factors; this also handles infinite values by replacing
one of them by any smaller value.  The coordinatewise maximum recovers
`h`.  Hence only `h=0` and a single coordinate of value `∞` survive.

For `F_pp`, a binary join attaining preprojective height `∞` has a factor
of preprojective height `∞`, and zero tube height forces that factor to be
`F_pp`.  For `E_λ`, a binary maximum equal to `∞` at `λ` has a factor with
that infinite height; all other coordinates then force the factor to be
`E_λ`.  Thus both are join-irreducible.

Their noncompact directed presentations are

```text
F_pp=⋁_{p≥0}A(p,0),
E_λ =⋁_{n≥1}A(n-1,ne_λ).                            (4.9)
```

No finite subjoin reaches the displayed limit.  Claim 68's exact
cocompact list also shows that neither class is cocompact.

### 4.3 Preinjective tails

Every strict lower element of `U_a` is either type A or some `U_b` with
`b>a`.  The join of two such elements is still strict, so every finite
`U_a` is join-irreducible.  In contrast, two distinct single-tube cuts
have join `U_∞`, so `U_∞` is not join-irreducible.

## 5. All ordinary meet-irreducibles of `L'`

They are exactly

```text
A(p,h),  p<∞ and |h|=p+1,                           (5.1)
D_{λ,n}=A(∞,h^{λ,n}),           λ∈Λ, n≥0,           (5.2)
U_a,      a≥2,                                      (5.3)
U_∞,                                                  (5.4)
```

where `p=-1,h=0` is allowed in (5.1), and

```text
h^{λ,n}_λ=n,   h^{λ,n}_μ=∞ for μ≠λ.                (5.5)
```

The first three families are exactly Claim 68's completely
meet-irreducible copoints.  The last class is ordinary but not completely
meet-irreducible.

For finite `p`, if `|h|≤p`, then

```text
A(p,h)=A(p+1,h)∧A(p,h+e_λ),                         (5.6)
```

with both factors strict.  If `|h|=p+1`, every strict upper type-A element
has preprojective coordinate at least `p+1`, so two strict upper elements
cannot meet back to `A(p,h)`.  Type-B upper elements do not alter this
conclusion.

For `p=∞`, two finite tube coordinates can be increased separately to
give a strict binary meet decomposition.  With exactly one finite tube
coordinate, every strict type-A upper element increases it, so a binary
meet cannot return to (5.2).  With no finite tube coordinate the element
is `U_∞`.  Its only strict upper elements are the finite `U_a`, and the
meet of two of these is again a finite tail.  Therefore `U_∞` is binary
meet-irreducible, although

```text
U_∞=⋂_{a≥2}U_a                                      (5.7)
```

shows that it is neither completely meet-irreducible nor cocompact.  It is
also noncompact because no finite point seed has infinite preprojective
height without introducing a positive preinjective.

## 6. Reinsert `I₀` and compare compactness

For every lattice `L`,

```text
JI(L×2)={(j,0):j∈JI(L)} ⊔ {(bottom,1)},             (6.1)
MI(L×2)={(m,1):m∈MI(L)} ⊔ {(top,0)}.                (6.2)
```

Thus `JI(L_S(A))` consists of the classes (4.1)--(4.5) with `I₀` absent,
together with `{I₀}`.  Its only noncomplete members are `F_pp` and the
`E_λ`; they are also its only noncompact join-irreducibles and its only
join-irreducibles that are not cocompact.

Similarly, `MI(L_S(A))` consists of (5.1)--(5.4) with `I₀` present,
together with `ind A\{I₀}`.  Its only noncomplete member is

```text
F_∞=add(all P,all R,I₀)=(U_∞,1).                   (6.3)
```

This class is neither compact nor cocompact.  The single-tube cuts are
complete and cocompact but noncompact; every other meet-irreducible is
both compact and cocompact.

## 7. Quotient-side limits under Kronecker self-duality

Choose a contravariant Kronecker self-duality and denote its induced
projective reindexing by `λ↦λ^∨`.  It sends

```text
P_n↔I_n,   R_{λ,n}↔R_{λ^∨,n}.                       (7.1)
```

With the ordered-arrow-preserving standard identification one may take
`λ^∨=λ`, since a Jordan block is similar to its transpose; changing the
arrow identification composes this with a projective-linear permutation.
The induced correspondence between `L_Q(A)` and `L_S(A)` preserves
inclusion.  In particular it sends `JI` to `JI` and `MI` to `MI`; it does
not exchange them.  Since the regular parameter ranges over all of `Λ`, we
reindex it and suppress `∨` below.

Put

```text
I    =add{I_n:n≥0},
I_λ  =add({I_n:n≥0}∪{R_{λ,n}:n≥1}),                (7.2)
T_∞  =add({I_n:n≥0}∪{R_{μ,n}:μ∈Λ,n≥1}∪{P₀}).      (7.3)
```

Then the ordinary join-irreducibles of `L_Q(A)` are its complete point
classes `Gen X` together with `I` and all `I_λ`.  Its ordinary
meet-irreducibles are its completely meet-irreducibles together with the
single limit `T_∞`.

## 8. Exact global Kronecker limit irreducibles

Also put

```text
P    =add{P_n:n≥0}=F_pp,
P_λ  =add({P_n:n≥0}∪{R_{λ,n}:n≥1}),                (8.1)
F_∞  =add({P_n:n≥0}∪{R_{μ,n}:μ∈Λ,n≥1}∪{I₀}).      (8.2)
```

Besides the completely join-irreducibles of Claim 69, the ordinary
join-irreducibles of `PT(A)` are exactly

```text
(I,mod A),
(I_λ,mod A),                    λ∈Λ,
(I,F_∞).                                           (8.3)
```

Besides the completely meet-irreducibles of Claim 69, the ordinary
meet-irreducibles are exactly

```text
(mod A,P),
(mod A,P_λ),                    λ∈Λ,
(T_∞,P).                                           (8.4)
```

The section coordinates in (8.3)--(8.4) use the exact identities

```text
ψ(F_∞)=I,   φ(T_∞)=P.                               (8.5)
```

Here is a direct proof of the first.  The pair `(I,F_∞)` is pretorsion.
Indeed, `Hom(I_m,P_n)=Hom(I_m,R_{λ,n})=0`; maps to `I₀`, the intersection
of the two halves, already factor through that intersection.  Every
indecomposable belongs to one of the two halves, so the required
approximation sequences are split by components.  Equivalently, for
`m≥1`,

```text
r_{F_∞}(I_m)=P₀^m,
I_m/P₀^m≅I₀^(m+1),                                 (8.6)
```

and the trace/reject pair criterion is immediate on indecomposables.

Now let `T` be any first-half partner of `F_∞`.  Every proper submodule of
`I_m`, `m≥1`, belongs to `F_∞`.  If `t_T(I_m)<I_m`, then the trace belongs
to both `T` and `F_∞`; reconstruction would incorrectly put `I_m` in
`F_∞`.  Hence `t_T(I_m)=I_m`, and quotient closure gives `I_m∈T`.
Moreover `I₀` is a quotient of every positive `I_m`.  Thus `I⊆T`, proving
minimality.  The second equality in (8.5) is its self-dual statement.

Every member of (8.3) is noncompact: a compact binary
join-irreducible in a complete lattice is completely join-irreducible.
Dually, every member of (8.4) is noncocompact.  These lists therefore give
all global binary limit irreducibles, not merely examples.

## 9. Canonical implications

- Claim 47's global irreducible theorem is exact for ordinary binary as
  well as complete irreducibility, with `CJI/CMI` replaced by `JI/MI`.
- For Kronecker `L_S`, ordinary and complete irreducibility differ only at
  `F_pp`, the one-tube completions `E_λ`, and the all-regular limit `F_∞`
  on the meet side.
- Kronecker self-duality preserves the boundary lattice order.  It swaps
  preprojectives with preinjectives, but does not swap `JI` with `MI`.
- The global Kronecker lattice has exactly the noncomplete families in
  (8.3)--(8.4).  Hence the boundary/section construction preserves every
  Kronecker ordinary limit irreducible exactly as predicted by (1.1)--(1.2).
- The arbitrary fixed-half classification of noncompact binary
  irreducibles remains open; bialgebraicity alone controls only compact
  and completely irreducible elements.
