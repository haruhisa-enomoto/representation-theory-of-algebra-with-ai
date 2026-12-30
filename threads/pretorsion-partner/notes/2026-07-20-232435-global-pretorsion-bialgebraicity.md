Date: 2026-07-20 23:24:35 JST
Agent: codex
Type: proof and synthesis

# Global bialgebraicity of the pretorsion lattice

## 1. Outcome and conventions

Let `A` be a finite-dimensional algebra over an arbitrary field.  Order
pretorsion theories by

```text
(T,F)≤(T',F')  iff  T⊆T' and F⊇F'.                 (1.1)
```

The main theorem of this note is

```text
PT(A) is bialgebraic.                                (1.2)
```

More precisely, directed joins are componentwise, every global element is
a join of the completely join-irreducibles in Claim 69, and every one of
those completely join-irreducibles is compact.  Consequently the compact
elements are exactly the finite joins of the two Claim 69 families.  Module
duality gives the exact meet-dual statements.

The proof uses Claims 39, 42, 47, and 62--69.  The load-bearing new points
are the directed-limit lemma and the fact that a fixed-half copoint partner
is already a global submodule copoint.

## 2. Directed joins are componentwise

Let `(T_i,F_i)`, `i∈I`, be a nonempty directed family in `PT(A)`.  Put

```text
T=⋃_i T_i,   F=∩_i F_i.                             (2.1)
```

Directedness is with respect to (1.1), so first halves increase and second
halves decrease.  The union `T` is quotient-closed and additive: any finite
collection of source objects occurs together at one upper stage.  The
intersection `F` is submodule-closed and additive.

### Lemma 2.1: trace stabilization

For every finite-length module `Y`, there is `i_Y` such that

```text
t_T(Y)=t_{T_i}(Y)   for every i≥i_Y.                (2.2)
```

Indeed, the submodules `t_{T_i}(Y)` form a directed increasing family.
Choose one with maximal length.  Every other member embeds in a common
upper-stage trace, so maximality forces equality; their union is the full
`T`-trace.

### Lemma 2.2: reject stabilization

For every finite-length module `Y`, there is `i_Y` such that

```text
r_F(Y)=r_{F_i}(Y)   for every i≥i_Y.                (2.3)
```

Choose `i₀` for which `r_{F_{i₀}}(Y)` has maximal length, and call this
reject `R`.  For any `j`, choose `k≥i₀,j`.  Rejects increase as the second
half decreases, so maximality gives

```text
r_{F_k}(Y)=R
```

and `r_{F_j}(Y)⊆R`.  Here maximality is among the individual stage
rejects; it is legitimate because their lengths are bounded integers.  The
standard finite-length evaluation embedding puts

```text
Y/R∈F_k⊆F_j.
```

The index `k` may depend on `j`, but the reject `R` does not.  Thus `Y/R`
belongs to every `F_j`, hence to `F`.  The quotient map gives
`r_F(Y)⊆R`, while `F⊆F_{i₀}` gives the reverse inclusion.  This proves
(2.3).

### Theorem 2.3

The pair `(T,F)` in (2.1) is a pretorsion theory and is the directed join:

```text
⋁_i(T_i,F_i)=(⋃_iT_i,∩_iF_i).                      (2.4)
```

#### Proof

Fix `X` and write

```text
U=t_T(X),   R=r_F(X),   Q=X/R.
```

By Lemmas 2.1--2.2 and directedness, choose one stage `k` at which all four
of the following have stabilized:

```text
t_{T_k}(X)=t_T(X),
r_{F_k}(X)=r_F(X),
r_{F_k}(U)=r_F(U),
t_{T_k}(Q)=t_T(Q).                                  (2.5)
```

Apply the trace/reject pair criterion to `(T_k,F_k)`.  Its two identities,
after substitution from (2.5), are exactly

```text
r_F(t_T(X))=r_F(X),
t_T(X/r_F(X))=t_T(X)/r_F(X).                        (2.6)
```

Thus `(T,F)` is pretorsion.  It is plainly an upper bound of the directed
family.  Every other upper bound contains every `T_i` and has second half
inside every `F_i`, so it lies above `(T,F)`.  ∎

The pointwise stabilization in this proof is uniform only on the finite
list of modules needed for one target `X`; no global stabilization stage is
asserted.

## 3. Fixed-half copoints are global copoints

Fix a quotient-closed `T`.  Let `M` be a copoint in the natural fixed-`T`
middle lattice, rooted at `X∈ind T`.  By Claim 66 choose a simple

```text
K⊆r_M(X)
```

so that

```text
M={Y∈ind T: every map X→Y kills K}.                 (3.1)
```

Let `C` be the full second-half partner reconstructed from `M`:

```text
C={Y:t_T(Y)∈add M}.                                 (3.2)
```

### Lemma 3.1

The full partner has the global simple-kernel description

```text
C={Y∈mod A: every map X→Y kills K}.                 (3.3)
```

#### Proof

Since `X∈T`, the image of every map `X→Y` lies in `t_T(Y)`.  Therefore
all maps `X→Y` kill `K` exactly when all maps `X→t_T(Y)` kill `K`.
Because `t_T(Y)∈T`, (3.1) identifies the latter condition with
`t_T(Y)∈M`, which is (3.2).  ∎

### Lemma 3.2

The class `C` is a copoint of the global lattice `L_S(A)`, with the same
root `X`.

#### Proof

Formula (3.3) makes `C` submodule-closed and shows that it omits `X`.
Suppose a submodule-closed class `C'` strictly contains `C` and still omits
`X`.  Choose `Y∈C'\C` and a map `f:X→Y` nonzero on `K`.  Its image `Q`
is a quotient of `X`, hence belongs to `T`, and a submodule of `Y`, hence
belongs to `C'`.  The corestricted map shows `Q∉C`.

Now

```text
M'=T∩C'
```

is a closed fixed-`T` middle.  It contains the automatic base because `C`
is already a partner of `T`, hence `φ(T)⊆C⊆C'`; and any `T`-object
cogenerated by `M'` belongs to `C'` by submodule closure.  It strictly
contains `M=T∩C`: if the possibly decomposable `Q` is not in `C`, at least
one of its indecomposable summands lies in `M'\M`.  Finally it omits `X`
because `C'` does.  This contradicts the copoint property of `M`.  ∎

Thus every copoint used to separate a fixed-`T` partner is already one of
the global submodule copoints occurring in Claim 69.

### Lemma 3.3

Every first-half partner of a global submodule copoint contains its root.
In particular, if `C` is rooted at `X`, then

```text
X∈ψ(C).                                             (3.4)
```

#### Proof

Claim 66 says that the unique upper cover of `C` in `L_S(A)` is
`add(C∪{X})`, which is submodule-closed.  Hence every proper submodule of
`X` belongs to `C`: its indecomposable summands belong to the one-point
cover and cannot be isomorphic to the longer indecomposable `X`.

Let `(T,C)` be pretorsion.  If `t_T(X)<X`, then this trace belongs to `C`
and also to `T` (finite length realizes the trace as an image of a finite
sum of `T`-objects).  The reconstruction identity

```text
C={Y:t_T(Y)∈T∩C}
```

would then put `X` in `C`, a contradiction.  Thus `t_T(X)=X`, and finite
length plus quotient closure gives `X∈T`.  Apply this to `T=ψ(C)`.  ∎

## 4. A copoint transfer lemma

### Lemma 4.1

Let `C` be a global submodule copoint rooted at `X`.  Suppose `(T,F)` is a
pretorsion theory satisfying

```text
F⊆C,   X∈T.                                         (4.1)
```

Then `(T,C)` is a pretorsion theory.  In particular,

```text
ψ(C)⊆T.                                             (4.2)
```

#### Proof

Choose a simple `K⊆r_C(X)`, so `C` is the global class of targets on which
all maps from `X` kill `K`.  Let

```text
G=mp_T(C)
```

be the least partner of `T` containing `C`.  Since `F` is already a
partner of `T`, its minimum partner satisfies

```text
φ(T)⊆F⊆C.                                           (4.3)
```

Claim 62 computes `G` by cogenerating over the automatic middle base with
the trace objects `t_T(Y)`, `Y∈C`.  Every such trace is a submodule of
`Y`, hence lies in `C`; the automatic base lies in `C` by (4.3).  Since
`X∈T`, every map from `X` to every one of these cogenerators kills `K`.
More explicitly, the middle of `G` is

```text
T∩Cogen(Z₀(T)∪{t_T(Y):Y∈C}).
```

Every map from `X` to any object cogenerated by the displayed generators
kills `K`, so this middle omits `X`.  Since `X∈T`, membership of `X` in
the full partner `G` is equivalent to membership in its middle; therefore
`G` also omits `X`.

But `G` is a global submodule-closed class containing the copoint `C`.
Any strict enlargement of `C` contains its root `X`.  Hence `G=C`, proving
that `(T,C)` is pretorsion.  Minimality of `ψ(C)` gives (4.2).  ∎

## 5. Global spatiality

### Theorem 5.1

Every element of `PT(A)` is a join of the global completely
join-irreducibles in Claim 69.

#### Proof

For `(T,F)∈PT(A)`, Claim 47 gives

```text
(T,F)=(T,mod A)∨(ψ(F),F).                           (5.1)
```

The boundary term is a join of boundary point irreducibles:

```text
(T,mod A)=⋁_{X∈ind T}(Gen X,mod A)                  (5.2)
```

by Claim 65.

Put `T₀=ψ(F)` and work in the natural fixed-`T₀` partner lattice.  Claim
66 expresses `F` as an intersection of its fixed-`T₀` copoint partners:

```text
F=∩_{a∈A}C_a.                                       (5.3)
```

By Lemma 3.2 each `C_a` is a global submodule copoint.  Since `T₀` is a
partner of `C_a`, minimality gives

```text
ψ(C_a)⊆T₀.
```

Hence every global section irreducible

```text
j_a=(ψ(C_a),C_a)
```

lies below `(T₀,F)`.  Let `j=⋁_a j_a`.  Its second coordinate is `F` by
(5.3), while its first coordinate is a partner of `F`.  Therefore it
contains the minimum partner `ψ(F)=T₀`.  Since `j≤(T₀,F)`, its first
coordinate is also contained in `T₀`; equality follows.  Thus

```text
(ψ(F),F)=⋁_{a∈A}(ψ(C_a),C_a).                       (5.4)
```

Equations (5.1)--(5.4) prove spatiality.  ∎

## 6. Every global completely join-irreducible is compact

Compactness may be tested against nonempty directed joins.  For an
arbitrary family, apply this criterion to the directed family of its finite
subjoins.

### 6.1 Boundary family

Let

```text
b_X=(Gen X,mod A).
```

If `b_X≤⋁_i(T_i,F_i)` for a directed family, Theorem 2.3 gives
`X∈⋃_iT_i`.  Hence `X∈T_i` at some stage, and quotient closure gives
`Gen X⊆T_i`.  Thus `b_X≤(T_i,F_i)`.

### 6.2 Section family

Let `C` be a global submodule copoint rooted at `X`, and put

```text
s_C=(ψ(C),C).
```

Suppose

```text
s_C≤⋁_i(T_i,F_i)=(T,F)                              (6.1)
```

for a directed family.  Then `X∈ψ(C)⊆T=⋃T_i`, so some `T_i` contains
`X`.  Also `F=∩F_i⊆C`.  Claim 67 makes the global copoint `C` cocompact in
`L_S(A)`, so finitely many `F_i` already have intersection contained in
`C`.  Directedness supplies one common upper stage `k` with

```text
X∈T_k,   F_k⊆C.                                     (6.2)
```

Lemma 4.1 applied to `(T_k,F_k)` gives `ψ(C)⊆T_k`.  Together with (6.2),
this says `s_C≤(T_k,F_k)`.  Hence `s_C` is compact.

By Claim 69 these two families exhaust `CJI(PT(A))`, so every global
completely join-irreducible is compact.

## 7. Bialgebraicity and all compact elements

Theorem 5.1 makes every element a join of global completely
join-irreducibles, and Section 6 makes every such irreducible compact.
Therefore `PT(A)` is algebraic.

Module duality gives an order anti-isomorphism

```text
PT(A)≅PT(A^op)^op.
```

The algebraicity theorem applies to `A^op`, so `PT(A)` is also
co-algebraic.  This proves (1.2).

Spatiality now gives the exact compact classification:

```text
K∈PT(A) is compact
 iff K is a finite, possibly empty, join of Claim 69 CJIs.             (7.1)
```

Indeed, finite joins of compact elements are compact.  Conversely, express
a compact `K` as the join of all completely join-irreducibles below it and
apply compactness to select finitely many.  Dually,

```text
K is cocompact
 iff K is a finite, possibly empty, meet of Claim 69 CMIs.             (7.2)
```

No uniqueness or canonicality of these finite global expressions is
asserted: `PT(A)` need not be semidistributive.

## 8. Canonical implications

- The fixed-half bialgebraicity theorem extends to the whole pretorsion
  lattice: `PT(A)` is bialgebraic for arbitrary `A` and field.
- Directed joins have the unusually simple componentwise formula (2.4),
  even though arbitrary joins generally require the constrained-minimum
  formula of Claim 39.
- Claims 47, 66, and 69 give a spatial decomposition of every global pair;
  every global complete irreducible is compact or cocompact as appropriate.
- Compact and cocompact global elements are exactly finite joins/meets of
  the two boundary/section irreducible families.
- This still does not classify ordinary noncompact binary irreducibles;
  the Kronecker full-preprojective phenomenon remains relevant there.
