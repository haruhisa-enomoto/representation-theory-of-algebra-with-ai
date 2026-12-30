Date: 2026-07-20 19:53:18 JST
Agent: codex
Type: proof and boundary example
Strand: minimum partners and fixed-half lattices

# Seeded AR partners and fixed-half irreducibles

## Outcome

Let `A` be a finite-dimensional algebra over an arbitrary field and let

```text
T = Gen M,
```

where `M` is the basic Gen-minimal, equivalently split-projective,
generator.  Write `t=t_M=t_T` and define the AR defect object

```text
W_T = t(τM).
```

For `B∈L_S(A)`, put

```text
Σ_T(B) = {X:t(X)∈B}.                                  (0.1)
```

Then `Σ_T` is a closure operator on `L_S(A)`, and the second-half
partners of `T` are exactly

```text
Fix(Σ_T) ∩ [Cogen(τM),mod A]
 = Fix(Σ_T) ∩ [Cogen(W_T),mod A].                     (0.2)
```

For any module `C`, the least partner of `T` which contains `C` is

```text
φ_C(T)
 = {X:t(X)∈Cogen(τM⊕C)}
 = {X:t(X)∈Cogen(W_T⊕t(C))}.                         (0.3)
```

Thus a constraint is visible only through its `T`-trace.  Formula (0.3)
extends to arbitrary seed classes and gives a one-step AR formula for all
constrained minimum partners.

In representation-finite type, every partner is obtained from one module
seed in `T`.  The natural fixed-`T` partner lattice has one
join-irreducible for each indecomposable `X∈T\Z₀(T)`, namely

```text
φ_X(T)={Y:t(Y)∈Cogen(W_T⊕X)}.                        (0.4)
```

If a partner has middle `Z`, its canonical join representation is indexed
by the indecomposable split injectives of `Z` which do not already lie in
`Z₀(T)`.

All statements have exact duals for `F=Cogen N`, using `τ⁻¹N` and the
reject quotient `X/r_N(X)`.  No representation-finiteness assumption is
needed for the closure or seeded formulas.  A Kronecker example below
shows sharply that finite seeds, finite extreme bases, and one-point cover
calculus do not extend to arbitrary representation type.

## 1. Trace saturation

For `B∈L_S(A)`, the class `Σ_T(B)` is additive and submodule-closed: if
`Y≤X`, then `t(Y)≤t(X)`.  It is extensive because `t(X)≤X`, monotone by
definition, and idempotent because

```text
t(t(X))=t(X).
```

Thus (0.1) is a closure operator.  It also preserves arbitrary
intersections.

Suppose `(T,F)` is a pretorsion theory.  Fixed-first-half reconstruction
and the fact that `t(X)∈T` give

```text
F={X:t(X)∈T∩F}={X:t(X)∈F}=Σ_T(F).                   (1.1)
```

The AR forcing theorem in claim 58 says that every partner contains `τP`
for each indecomposable split projective `P` of `T`; hence every partner
contains `τM` and therefore `Cogen(τM)`.

Conversely, let `B=Σ_T(B)` and suppose `τM∈B`.  Put `Z=T∩B`.  Then

```text
Z=T∩Cogen Z,
Z₀(T)=T∩Cogen(τM)⊆Z,
B={X:t(X)∈Z}.
```

The fixed-half criterion in claim 42 now makes `(T,B)` a pretorsion
theory.  This proves the first description in (0.2).

For the second, recall from claim 58 that

```text
Z₀(T)=T∩Cogen W_T.                                   (1.2)
```

If a fixed point `B` contains `W_T`, then `T∩B` contains `Z₀(T)`, so the
same fixed-half argument makes `B` a partner.  It then contains `τM` by
the AR forcing theorem.  Thus the two filters in (0.2) have the same
`Σ_T`-fixed points.

### Direct admission lemma

There is a useful stronger construction which does not require
Gen-minimality.  Let `M` be arbitrary, put `T=Gen M`, and let
`B∈L_S(A)` contain `τM`.  Then

```text
(T,Σ_T(B))                                            (1.3)
```

is a pretorsion theory.

For each `X`, set

```text
K_X=r_B(t(X))
   =⋂{ker u:u:t(X)→B', B'∈B}.
```

Finite length gives `t(X)/K_X∈T∩B`.  Let `E` be the inverse image of
`t(X/K_X)` in `X`.  Then `t(E)=t(X)`, every map `t(E)→τM` kills `K_X`,
and `E/K_X∈Gen M`.  The AR lifting lemma from claim 58 therefore gives
`E∈Gen M`; maximality of the trace forces `E=t(X)`.  Hence

```text
t(X/K_X)=t(X)/K_X.                                   (1.4)
```

Now

```text
t(X)→X→X/K_X                                         (1.5)
```

is `(T∩B)`-preexact.  For the prekernel property, a composite which
factors through `T∩B` has image in the trace in (1.4).  For the
precokernel property, a restriction from `t(X)` which factors through a
`B`-object kills `K_X`.  Finally, every image from a `T`-object to a
`Σ_T(B)`-object lies in `T∩B`.  This proves (1.3).

## 2. The seeded partner hull

For a module `C`, let

```text
B_C=Cogen(τM⊕C).
```

The direct admission lemma shows that `Σ_T(B_C)` is a partner.  It
contains `C`, since `t(C)≤C∈B_C`.  If `F` is any partner containing `C`,
then it also contains `τM`, so

```text
B_C⊆F.
```

Monotonicity of `Σ_T` and (1.1) give

```text
Σ_T(B_C)⊆Σ_T(F)=F.
```

This proves the first formula in (0.3) and its genuine inclusion-minimality.

The argument works for an arbitrary family `Ccal` of modules:

```text
Hull_T(Ccal)
 = {X:t(X)∈Cogen({τM}∪Ccal)}
 = ⋂{F:F is a partner of T and Ccal⊆F}.              (2.1)
```

Only finite direct sums occur in the definition of `Cogen`, so no
finite-type assumption is hidden here.

### Internal and trace-only form

Put

```text
W_C=t(τM⊕C)=W_T⊕t(C).
```

If `U∈T` embeds in `(τM⊕C)^n`, every coordinate map from `U` has image
in `W_C`: precompose it with an epimorphism `M^a→U`.  Therefore

```text
T∩Cogen(τM⊕C)=T∩Cogen(W_T⊕t(C)).                    (2.2)
```

Since `t(X)∈T`, this proves the second formula in (0.3), in particular

```text
φ_C(T)=φ_{t(C)}(T).                                  (2.3)
```

For `B∈L_S(A)`, the partner-hull closure is consequently

```text
H_T(B)=Σ_T(Cogen({τM}∪B))
      =Σ_T(Cogen({W_T}∪(T∩B))).                     (2.4)
```

The second equality follows by replacing each coordinate map from a
`T`-object to a `B`-object by its image, which lies in `T∩B`.  The fixed
points of `H_T` are precisely the partners of `T`.

### Seed order and lattice operations

For finite modules `C,D`, minimality gives

```text
φ_C(T)⊆φ_D(T)
⇔ C∈φ_D(T)
⇔ t(C)∈Cogen(W_T⊕t(D)).                              (2.5)
```

Also

```text
φ_C(T)∨φ_D(T)=φ_{C⊕D}(T),                            (2.6)
```

where the join is in the natural fixed-`T` order by inclusion of second
halves.  More generally, for any family of partners, including the empty
family,

```text
⋀_i F_i = ⋂_i F_i,

⋁_i F_i = Σ_T(Cogen({τM}∪⋃_iF_i)).                  (2.7)
```

For a nonempty family the explicit `τM` term is redundant.  For the empty
family it gives the bottom `φ(T)`.

## 3. The dual seeded formula

Let

```text
F=Cogen N,
```

where `N` is the basic Cogen-minimal, equivalently split-injective,
generator.  Use `τ⁻¹I=0` for injective summands and put

```text
r_N(X)=⋂{ker f:f:X→N},
Q_N(X)=X/r_N(X).
```

One has `r_N=r_F`, and `Q_N(X)∈F` for every `X`.  For `B∈L_Q(A)`, define

```text
Π_F(B)={X:Q_N(X)∈B}.                                 (3.1)
```

This is a closure operator on `L_Q(A)`.  The first-half partners of `F`
are exactly

```text
Fix(Π_F)∩[Gen(τ⁻¹N),mod A].                          (3.2)
```

For every seed module `C`, the least first-half partner containing `C`
is

```text
ψ_C(F)={X:Q_N(X)∈Gen(τ⁻¹N⊕C)}.                      (3.3)
```

Its middle is

```text
F∩Gen(τ⁻¹N⊕C).                                      (3.4)
```

If

```text
V_F=Q_N(τ⁻¹N),
```

then the internal form is

```text
F∩Gen(τ⁻¹N⊕C)=F∩Gen(V_F⊕Q_N(C)).                    (3.5)
```

Hence the dual constrained hull depends only on the `F`-reflection
`Q_N(C)`.

For the variance check, under `D:mod A→mod A^op`,

```text
τ_{A^op}(DN)≅D(τ_A⁻¹N),
D(t_{DN}(DX))≅Q_N(X).                                (3.6)
```

Applying the seeded theorem to `DF=Gen(DN)` proves (3.2)--(3.5).  The
two order reversals cancel, so (3.3) is an inclusion-minimum, not a
maximum.

## 4. Representation-finite seed calculus

Assume now that `A` is representation-finite.  For a partner `F` of `T`,
put

```text
Z=T∩F.
```

If `C_Z` is an additive generator of `Z`, then (2.2), the inclusion
`W_T∈Z₀(T)⊆Z`, and `Z=T∩Cogen Z` give

```text
F=φ_{C_Z}(T).                                        (4.1)
```

Thus finite subsets of `ind T`, under union, map join-surjectively onto
the entire partner lattice.  Equivalently, use basic modules with direct
sum followed by basicization.  For `C,D∈T`, the exact seed preorder is

```text
C≼_T D  ⇔  C∈Cogen(W_T⊕D).                          (4.2)
```

Two seeds give the same partner exactly when they are mutually comparable.

### Unique minimal basic seed

On `ind T`, define the relative Cogen closure

```text
cl_W(S)=ind(T∩Cogen(W_T⊕add S)).                     (4.3)
```

Claim 42 identifies its closed sets with the realized middles; it is the
submodule convex geometry restricted to `ind T` and contracted at
`ind Z₀(T)`.  Its extreme points in a realized middle `Z` are precisely
the indecomposable split injectives of `add Z`.

Consequently

```text
si(Z)\ind Z₀(T)                                      (4.4)
```

is the unique inclusion-minimal set of internal indecomposable seeds
which generates `Z` over the automatic base `Z₀(T)`.  Its direct sum
`C_Z^min` satisfies `φ_{C_Z^min}(T)=F`.  It need not be an additive
generator of `Z`; it is a relative-Cogen generator over `Z₀(T)`.

### Join-irreducibles

For every indecomposable `X∈T\Z₀(T)`, put

```text
J_X=T∩Cogen(W_T⊕X).
```

Then the classes in (0.4) are pairwise distinct and are exactly the
join-irreducibles of the natural inclusion-ordered fixed-`T` partner
lattice.  The unique lower cover of `φ_X(T)` has middle

```text
J_X\{X}.                                              (4.5)
```

Indeed, in a finite convex geometry the join-irreducibles of the
closed-set lattice are exactly the singleton closures.  The point `X` is
the unique extreme point outside the contracted base in its singleton
closure, so deleting it gives the greatest proper closed subset.

Every partner with middle `Z` has the canonical lattice-theoretic join
representation

```text
F = ⋁{φ_X(T):X∈si(Z)\ind Z₀(T)}.                     (4.6)
```

This representation refines every join representation because the unique
extreme-point basis is contained in every generating set.  In the ambient
`PT(A)` order, the second half is reversed, so (0.4) gives the
meet-irreducibles of the fixed-`T` interval and (4.6) becomes its canonical
meet representation.

The dual statements hold for a fixed `F`: use relative Gen closure,
relative split projectives, `V_F`, and the seeded classes `ψ_X(F)`.

## 5. The AR defect and the two extremes

The basic split-projective generator is intrinsic to `T` up to
isomorphism, so `W_T=t_T(τM)` is canonical.  It has three roles:

1. `W_T` belongs to every realized middle;
2. its relative Cogen closure is `Z₀(T)`;
3. every constrained partner is obtained by adjoining its trace seed to
   `W_T` and applying one relative Cogen closure.

Using the known criterion `Z₀(T)=0` exactly when `T` is a torsion class,

```text
T is a torsion class
⇔ W_T=0
⇔ Hom_A(M,τM)=0.                                     (5.1)
```

Thus `W_T` is a canonical cogenerating defect for failure of `T` to be a
torsion class.  At the opposite extreme, the fixed-`T` partner lattice is
a singleton exactly when

```text
T⊆Cogen W_T.                                         (5.2)
```

This does not intrinsically characterize `im φ` inside `L_S`: the
construction still begins with `T`, and all torsion classes have `W_T=0`
while their minimum partners vary.

## 6. Sharp infinite-type boundary

The closure and seed-class formulas above remain valid without
representation-finiteness.  Surjectivity of one finite module seed and
the finite extreme-point calculus do not.

Work with finite-dimensional left `kQ`-modules for the Kronecker quiver
`Q:1⇉2` over an algebraically closed field; equivalently, use right
modules over `(kQ)^op`.  Let

```text
P_n=(k^n→k^{n+1})
```

be the standard preprojectives, with the two coordinate inclusions as
arrow maps.  Then

```text
dim Hom(P_j,P_i)=max(i-j+1,0),
0→P_i→P_{i+1}²→P_{i+2}→0                            (6.1)
```

is almost split.  Put

```text
T=mod A,
F_pp=add{P_i:i≥0}.
```

The class `F_pp` is submodule-closed.  Indeed, regular and preinjective
indecomposables have no nonzero maps into preprojectives, so every
indecomposable summand of a submodule of a finite preprojective sum is
preprojective.  Since `T=mod A`, every submodule-closed class is a partner;
therefore `(T,F_pp)` is pretorsion.

One has

```text
Cogen P_i=add{P₀,…,P_i}.                              (6.2)
```

If `F_pp=Cogen C` for a finite module `C`, then `C∈F_pp`, so its
indecomposable summands have bounded indices.  Equation (6.1) gives
`Hom(P_j,C)=0` above that bound, contradicting `P_j∈Cogen C`.  Thus this
partner has no finite module seed.

Nevertheless,

```text
F_pp=⋁_{i≥0} Cogen P_i                               (6.3)
```

in the natural inclusion-ordered partner lattice.  Hence finitely seeded
partners are not closed under arbitrary joins.  The nonsplit monomorphism
`P_i→P_{i+1}²` in (6.1) also shows that no `P_i` is split injective in
`F_pp`; this nonzero closed middle has no extreme point.  Thus finite
bases, one-point cover/rank calculus, and the finite canonical join
description genuinely require representation-finiteness.  In the ambient
`PT` order, (6.3) is a meet.

## Audit and scope

The seeded construction was independently proved both from the fixed-half
criterion and by the direct AR-kernel construction.  The closure,
finite-type seed, and canonical-join statements were independently audited
twice.  The dual variance and the Kronecker component conventions were
audited separately.  No algebraically closed field is used except in the
stated Kronecker boundary example.

The theorem sharpens claim 48's iterative based forcing to a one-step AR
hull after claim 58 identifies the forced base.  It does not relabel claim
42's convex-geometry theorem or solve the remaining internal
characterization of `im φ`.

## Canonical implications

- Record the trace-saturation characterization, seeded/dual AR formulas,
  finite-type irreducibles, and Kronecker boundary as a new `proved/agent`
  claim.
- Update the fixed-half theory map: the whole partner lattice, not only its
  minimum, now has a one-step AR seed calculus.
- Retain intrinsic characterization of `im φ` as open; all new formulas
  remain indexed by the chosen first or second half.
