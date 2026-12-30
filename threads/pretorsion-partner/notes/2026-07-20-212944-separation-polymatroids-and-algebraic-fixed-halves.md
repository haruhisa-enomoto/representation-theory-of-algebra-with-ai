Date: 2026-07-20 21:29:44 JST
Agent: codex
Type: proof
Strand: fixed-half structure and infinite representation type

# Relative separation polymatroids and algebraic fixed-half lattices

## Outcome

Let `A` be a finite-dimensional algebra over an arbitrary field.  No
representation-finiteness or finite generator for the fixed half is needed.

Fix a quotient-closed additive subcategory `T`.  Put

```text
F₀=φ(T),
Z₀=T∩F₀,
t=t_T.
```

For an arbitrary seed class `C`, define

```text
Z_C=T∩Cogen(Z₀∪{t(C):C∈C}),                         (0.1)

H_T(C)={X:t(X)∈Z_C}.
```

Then `H_T(C)` is the least second-half partner of `T` containing `C`.
The operator `H_T` is finitary, so the natural inclusion-ordered lattice of
partners of `T` is algebraic.  Its compact elements are exactly the
one-module hulls `H_T({C})`; the seed may be chosen internally in `T`.
Equivalently, the compact realized middles are exactly

```text
T∩Cogen(Z₀∪{U})       with U∈T.                     (0.2)
```

Here compactness is relative to the automatic base `Z₀`, which may itself be
infinite and need not have a finite cogenerator.  In the ambient pretorsion
order the fixed-`T` fiber is the opposite lattice, hence is dually algebraic
(coalgebraic), and the finite hulls are cocompact.

There is a quantitative local refinement.  For a target module `X`, put

```text
U_X=t(X),
R_X=r_Z₀(U_X),
S_X=soc R_X,
s_X=length S_X,
K_C(X)=S_X∩r_{t(C)}(U_X).                           (0.3)
```

For any possibly infinite seed class `C`, define

```text
ρ_X(C)=s_X-length(⋂_{C∈C}K_C(X)),                   (0.4)
```

with empty intersection `S_X`.  Then

```text
X∈H_T(C) ⇔ ρ_X(C)=s_X.                              (0.5)
```

Every finite restriction of `ρ_X` is an integral polymatroid rank, represented
blockwise on the multiplicity spaces of the simple summands of `S_X`.
Moreover, every rank value attained by an arbitrary seed class is already
attained by a finite subfamily `C₀` satisfying

```text
|C₀|≤ρ_X(C).                                        (0.6)
```

Thus membership of one target in an infinitely seeded hull has a witness of
at most `length soc r_Z₀(t_T(X))` supplied seeds.  This is a rootwise bound,
not a finite basis for the whole partner.

Everything has an exact fixed-second-half dual using the relative top of the
reject quotient.  When `T=Gen M` with `M` the finite basic Gen-minimal
generator, `Cogen Z₀=Cogen W_T` for `W_T=t_T(τM)`.  Hence the intrinsic
theorem specializes to the AR-seed formulas of claims 59--60.

## 1. The intrinsic least seeded partner

Claim 39 supplies the least partner `φ(T)` for arbitrary `T`, and claim 42
characterizes the realized middles for fixed `T` as precisely the additive
classes `Z⊆T` such that

```text
Z₀⊆Z,
Z=T∩Cogen Z.                                        (1.1)
```

The unique partner with middle `Z` is

```text
α_Z(T)={X:t(X)∈Z}.                                  (1.2)
```

First note that `t(C)∈T` for every finite-dimensional module `C`.  Indeed,
the trace is the sum of the images of all maps from `T`-objects to `C`.
Finite length makes it a finite sum.  That sum is an image of a finite direct
sum of `T`-objects, so additivity and quotient closure put it in `T`.

Now let `C` be any seed class.  The class in (0.1) has the form `T∩G`, where

```text
G=Cogen(Z₀∪{t(C):C∈C})
```

is submodule-closed, and it contains `Z₀`.  Claim 42 therefore makes `Z_C` a
realized middle and `H_T(C)=α_{Z_C}(T)` a partner.  It contains every seed,
because `t(C)∈Z_C`.

If a partner `F=α_Z(T)` contains the seeds, then `Z` contains `Z₀` and all
their traces.  Using (1.1),

```text
Z_C
=T∩Cogen(Z₀∪t(C))
⊆T∩Cogen Z
=Z.
```

Thus `H_T(C)⊆F`, proving the claimed leastness.  In particular `H_T` is a
closure operator on a set skeleton of `mod A`, and its closed sets are exactly
the partners of `T`.

## 2. Finite character and algebraicity

If `X∈H_T(C)`, then `t(X)` embeds into a finite direct sum of objects from
`Z₀` and finitely many variable trace seeds

```text
t(C₁),…,t(C_r),       C_i∈C.
```

The whole base `Z₀` is present at every stage, so the same monomorphism proves

```text
X∈H_T({C₁,…,C_r}).
```

Consequently

```text
H_T(C)=⋃_{C₀⊆C finite}H_T(C₀).                     (2.1)
```

The possible infinitude of `Z₀` is harmless: a particular Cogen witness uses
only finitely many base objects, and base objects are not supplied seeds.

We use the following standard fact with its short proof.  If `c` is a
finitary closure operator on a set, then `Fix(c)`, ordered by inclusion, is
algebraic, and its compact elements are precisely `c(C₀)` for finite `C₀`.

For the nontrivial direction, suppose

```text
c(C₀)⊆⋁_iF_i=c(⋃_iF_i)
```

with `C₀` finite and the `F_i` closed.  Finitarity gives, for every
`x∈C₀`, a finite witness inside `⋃_iF_i`.  Finitely many indices contain all
these witnesses, and their finite join contains `c(C₀)`.  Thus `c(C₀)` is
compact.  Conversely every closed `F` is the directed join

```text
F=⋁_{C₀⊆F finite}c(C₀).                             (2.2)
```

If `F` is compact, a finite subjoin suffices and combines into the closure of
one finite union of seed sets.

Apply this to `H_T`.  A finite family of modules can be replaced by its
direct sum, and

```text
t(C₁⊕⋯⊕C_r)=t(C₁)⊕⋯⊕t(C_r).
```

Only the internal trace matters.  Hence the compact partners are exactly

```text
H_T({U})       with one U∈T,                         (2.3)
```

including `U=0` for the bottom partner.  The order isomorphism

```text
F↦T∩F
```

between partners and realized middles preserves compactness, and (2.3)
becomes exactly (0.2).

This does not say that every partner has a finite seed.  It says that every
partner is a directed join of compact finite-seed partners, and that a partner
is itself finitely seeded exactly when it is compact.  In particular, the
Kronecker full-preprojective partner of claim 59 is a concrete noncompact
element, not a counterexample to algebraicity.

## 3. The relative separation rank

Fix `X` and use (0.3).  For a seed class `C`, the least-hull formula and
`U_X∈T` give

```text
X∈H_T(C)
⇔U_X∈Cogen(Z₀∪{t(C):C∈C}).                         (3.1)
```

For any target class `B`, finite length gives

```text
U_X∈Cogen B ⇔ r_B(U_X)=0.                           (3.2)
```

Indeed, a cogenerating monomorphism kills the reject.  Conversely, if the
intersection of all kernels is zero, a finite tuple of maps already has zero
common kernel and gives a monomorphism into a finite direct sum of `B`-objects.

The reject in (3.1) is

```text
L=r_Z₀(U_X)∩⋂_{C∈C}r_{t(C)}(U_X)≤R_X.              (3.3)
```

For a submodule `L≤R_X`,

```text
soc L=L∩soc R_X,
```

and every nonzero finite-length module has nonzero socle.  Therefore `L=0`
if and only if

```text
⋂_{C∈C}K_C(X)=0.
```

This proves the full-rank threshold (0.5).

Put

```text
I_X(C)=⋂_{C∈C}K_C(X).
```

Then

```text
I_X(C∪D)=I_X(C)∩I_X(D),
I_X(C)+I_X(D)⊆I_X(C∩D).
```

The modular composition-length identity gives

```text
ρ_X(C)+ρ_X(D)≥ρ_X(C∪D)+ρ_X(C∩D).                  (3.4)
```

Together with normalization, monotonicity, and integrality, this makes every
finite restriction of `ρ_X` an integral polymatroid rank.

### Block-linear representation

Write the semisimple module `S_X` as

```text
S_X=⊕_λ S_X,λ,
S_X,λ≅L_λ^(m_λ),
D_λ=End_A(L_λ).
```

The multiplicity space

```text
V_λ=Hom_A(L_λ,S_X,λ)
```

is a right `D_λ`-space of dimension `m_λ`.  Each kernel `K_C(X)` gives a
subspace

```text
U_λ,C=Hom_A(L_λ,K_C(X)∩S_X,λ)≤V_λ.
```

Taking annihilators in the left `D_λ`-dual, equivalently a right
`D_λ^op`-space, gives

```text
ρ_X(C)
=Σ_λ dim_Dλ(Σ_{C∈C}U_λ,C^⊥).                       (3.5)
```

Thus an isotypic `S_X` gives one division-ring-representable polymatroid.
In general `ρ_X` is the sum, on the same seed set, of representations over
possibly different division rings.  It should be called
**semisimple-block representable**, not necessarily representable over one
common field.

### Compression of infinite seed classes

Let `C` now be arbitrary and put `I=I_X(C)`.  Start with `L₀=S_X`.  Whenever
`L_i>I`, some seed kernel fails to contain `L_i`; otherwise `L_i⊆I`.  Intersect
with such a kernel to obtain a strict length drop.  After at most

```text
length S_X-length I=ρ_X(C)
```

steps, the chosen finite seed set `C₀⊆C` satisfies

```text
I_X(C₀)=I_X(C),
ρ_X(C₀)=ρ_X(C),
|C₀|≤ρ_X(C).                                        (3.6)
```

Full rank gives the membership bound in (0.6).  If `s_X=0`, then
`X∈φ(T)` and the empty seed family is the correct witness.

## 4. Finite-type circuit and capacity consequences

Assume now that `A` is representation-finite.  Every quotient-closed `T` has
a finite basic Gen-minimal generator, and on

```text
E=ind(T\Z₀)
```

the ranks above recover claim 60's contracted fixed-`T` closure:

```text
X∈cl(C) ⇔ ρ_X(C)=s_X.                               (4.1)
```

Thus cones are full-rank singletons and rooted-circuit stems are
inclusion-minimal full-rank sets.  They are spanning sets in the local
polymatroid, not matroid circuits.

For an external seed `Y≠X`, call

```text
q_X(Y)=ρ_X({Y})
```

its separation capacity at `X`.  If `C` is a rooted-circuit stem, normalized
submodularity and minimality give

```text
s_X≤Σ_{Y∈C}q_X(Y),
|C|≤s_X.                                            (4.2)
```

Consequently, if every member of `C` has capacity at most `q≥1`,

```text
ceil(s_X/q)≤|C|≤s_X.                                (4.3)
```

The upper bound is the circuit-arity theorem of claim 60; the capacity lower
bound is the additional numerical information supplied by the polymatroid.

If every external singleton has capacity at most one, the restriction of
`ρ_X` to `E\{X}` is a matroid rank, possibly of total rank below `s_X` when
no external seeds span the root.  Whenever a rooted circuit exists, its stem
is a matroid basis of rank `s_X` and therefore has exactly `s_X` elements.
The qualifier `Y≠X` is essential: the tautological singleton `{X}` has rank
`s_X`.

The scalar obtained by taking the rank of all external noncone seeds detects
junctions exactly, and distributivity says that this scalar is below `s_X`
at every root.  This is claim 60's common-nonzero-kernel criterion rewritten
in rank notation, not an additional distributivity theorem.

## 5. The AR specialization

Suppose

```text
T=Gen M
```

for the finite basic Gen-minimal, equivalently split-projective, generator,
and put

```text
W_T=t_T(τM).
```

Claim 58 gives

```text
Z₀=T∩Cogen W_T.
```

Since `W_T∈Z₀` and every object of `Z₀` embeds into a finite sum of copies of
`W_T`,

```text
Cogen Z₀=Cogen W_T.                                 (5.1)
```

Therefore

```text
Z_C=T∩Cogen(W_T⊕t(C)),                              (5.2)

R_X=r_W_T(t_T(X)),
S_X=soc r_W_T(t_T(X)).                              (5.3)
```

Equations (0.4)--(0.6) are exactly the AR-seed separation-rank and bounded
witness formulas.  The split-projective generator is thus a finite
representation of the intrinsic automatic base; it is not needed for the
general algebraicity or polymatroid theorem.

## 6. Fixed-second-half dual

Fix any submodule-closed additive `F`.  Put

```text
T₀=ψ(F),
Z₀'=T₀∩F,
r=r_F,
q(X)=X/r(X).
```

Finite length gives `q(X)∈F`.  For a seed class `C`, define

```text
Z_C^∨=F∩Gen(Z₀'∪{q(C):C∈C}),                       (6.1)

H^F(C)={X:q(X)∈Z_C^∨}.                             (6.2)
```

The dual of claim 42 proves that this is the least first-half partner of `F`
containing `C`.  It is a finitary closure.  Hence the inclusion-ordered
fixed-`F` lattice is algebraic, and its compact elements are exactly the
one-module hulls with internal seed in `F`.  This inclusion order agrees with
the ambient pretorsion order.

For the local rank, put

```text
U_X=q(X),
P_X=top(U_X/t_Z₀'(U_X)),
J_C(X)=image(t_{q(C)}(U_X)→U_X/t_Z₀'(U_X)→P_X).
```

Then

```text
ρ_X^∨(C)=length(Σ_{C∈C}J_C(X))                     (6.3)
```

is a semisimple-block representable polymatroid rank, and

```text
X∈H^F(C) ⇔ ρ_X^∨(C)=length P_X.                    (6.4)
```

Every attained dual rank is realized by at most that many supplied seeds.
If `F=Cogen N` has a finite basic Cogen-minimal generator, the intrinsic base
is generated by `V_F=Q_N(τ⁻¹N)`, recovering the dual AR formula.

## Audit and scope

The intrinsic hull and algebraicity proofs were independently derived and
adversarially audited.  The arbitrary-`T` trace membership, infinite-base
finitarity, arbitrary-join compactness, compact-to-finite-seed converse,
ambient order variance, exact fixed-`F` dual, local reject-socle threshold,
division-ring sides, submodularity signs, and infinite-seed compression were
checked separately.

The result is conditional on the established arbitrary-intersection/minimum
partner theorem (claim 39) and fixed-half middle theorem (claim 42).  It does
not assert natural-order co-algebraicity, global algebraicity of `PT(A)`,
one-point covers, extreme bases, or completely irreducible labels in infinite
type.  It also gives no root-independent bound on the number of seeds needed
to generate a whole partner.

## Canonical implications

- Record algebraicity of every natural fixed-half partner lattice and the
  exact compact/finitely-based-middle classification.
- Record the intrinsic relative separation polymatroid and its bounded
  compression theorem, with the AR form as the Gen-finite specialization.
- Replace the infinite-type opportunity's open algebraicity question by the
  remaining natural-order co-algebraicity, complete-irreducible-label, and
  global-`PT` questions.
