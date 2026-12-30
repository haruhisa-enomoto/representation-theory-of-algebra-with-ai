Date: 2026-07-21 00:40:01 JST
Agent: codex
Type: proof and complete limit classification

# Trace dichotomy and all Kronecker fixed-half limits

## 1. Outcome

This note finishes the ordinary noncomplete irreducible problem for every
fixed half of the algebraically closed Kronecker algebra.  It also isolates a
general, representation-theoretic test for when a minimum partner covers all
indecomposables and hence makes the entire fixed-half lattice an ordinary
upper interval.

For an arbitrary quotient-closed `T`, put

```text
F₀=φ(T),   Z₀=T∩F₀,   t=t_T.
```

Then the coverage condition from Claim 72 is equivalent to the trace
dichotomy

```text
for every X∈ind A,   t(X)=X or t(X)∈Z₀.             (1.1)
```

If `T=Gen M` with `M` its basic split-projective generator, Claim 58 turns
this into the one-line AR test

```text
for every X∈ind A,
t_M(X)=X or t_M(X)∈Cogen(τM).                       (1.2)
```

The intrinsic form (1.1) remains valid when an infinite quotient-closed
subcategory has no finite generator.

For the algebraically closed Kronecker algebra, every infinite
quotient-closed half satisfies (1.1).  Its minimum partner is computed
explicitly below, and its partner lattice is the corresponding upper interval
in `L_S`.  The remaining quotient-closed halves contain only finitely many
indecomposables, so their partner lattices are finite.  Consequently every
ordinary noncomplete irreducible in every fixed-half fiber is one of the
coordinate limits listed in Sections 6--7.  Module duality gives the complete
fixed-second-half statement.

## 2. The trace/reject coverage dichotomy

### Proposition 2.1

Let `T∈L_Q(A)`, put `F₀=φ(T)` and `Z₀=T∩F₀`, and let `t=t_T`.  The following
are equivalent:

```text
(a) ind A⊆T∪F₀;
(b) for every X∈ind A, t(X)=X or t(X)∈Z₀.           (2.1)
```

When these conditions hold,

```text
Partners(T)=[F₀,mod A] in L_S(A).                  (2.2)
```

If moreover `T=Gen M` and `M` is the basic Gen-minimal, equivalently
split-projective, generator, then (2.1) is equivalent to (1.2).

Dually, for `F∈L_S(A)`, put `T₀=ψ(F)`, `Z₀'=T₀∩F`, and `r=r_F`.  Then

```text
ind A⊆T₀∪F
iff for every X∈ind A,
    r(X)=0 or X/r(X)∈Z₀'.                           (2.3)
```

If `F=Cogen N` with `N` Cogen-minimal, the second alternative in (2.3) is

```text
X/r_N(X)∈Gen(τ⁻¹N).                                (2.4)
```

#### Proof

Quotient closure gives `t(X)∈T`, and therefore

```text
X∈T iff t(X)=X.                                    (2.5)
```

Fixed-first-half reconstruction gives

```text
X∈F₀ iff t(X)∈Z₀.                                  (2.6)
```

Equations (2.5)--(2.6) prove (2.1).  Equation (2.2) is then exactly Claim
72's indecomposable-covering interval lemma.  If `T=Gen M`, Claim 58 gives

```text
t=t_M,   Z₀=T∩Cogen(τM),                            (2.7)
```

and `t_M(X)` already belongs to `T`, proving (1.2).

On the dual side, submodule closure gives

```text
X∈F iff r(X)=0,                                     (2.8)
```

while fixed-second-half reconstruction gives

```text
X∈T₀ iff X/r(X)∈Z₀'.                               (2.9)
```

This proves (2.3), and the dual of Claim 58 gives (2.4).  ∎

Thus failure of interval saturation has an exact defect set

```text
D(T)={X∈ind A:0<t_T(X)<X and t_T(X)∉Z₀}.           (2.10)
```

Thus `D(T)=∅` is exactly the coverage hypothesis of Claim 72, and its
vanishing guarantees that the partner lattice is an upper interval.  No
converse from interval shape to coverage is asserted.

## 3. Kronecker quotient coordinates

Let

```text
A=k(1⇉2),   Λ=P¹(k),
P=add{P_n:n≥0},   I=add{I_n:n≥0},
R_λ=add{R_{λ,n}:n≥1}.
```

As in Claim 68, `P₀=S₂` and `I₀=S₁`.  Write

```text
R(λ,≤q)=add{R_{λ,n}:1≤n≤q},
```

with `R(λ,≤0)=0` and `R(λ,≤∞)=R_λ`.  Kronecker self-duality applied to
Claim 68 gives all quotient-closed subcategories.  The infinite ones have
exactly two forms.

Type A, for an arbitrary vector `h∈(N₀∪{∞})^Λ` and `ε∈{0,1}`:

```text
Q_h^ε
 =add(I ∪ ⋃_{λ∈Λ}R(λ,≤h_λ)
        ∪({P₀} if ε=1)).                            (3.1)
```

Type B, for `a≥1` and `ε∈{0,1}`:

```text
V_a^ε
 =add(I ∪ all regulars ∪ P[≥a]
        ∪({P₀} if ε=1)).                            (3.2)
```

Here `V_1^1=mod A`.  Every remaining quotient-closed class is a finite Type-A
class

```text
Q(p,h,ε)
 =add(I[≤p] ∪ ⋃_λR(λ,≤h_λ)
        ∪({P₀} if ε=1)),
|h|≤p+1,                                            (3.3)
```

where `p<∞`; the usual `p=-1,h=0` bottom convention is allowed.

## 4. Minimum partners for infinite Type A

For `h` in (3.1), put

```text
C(h)={λ:h_λ<∞},   S(h)={λ:h_λ=∞},

F_h=add(P ∪ ⋃_{λ∈C(h)}R_λ).                        (4.1)
```

### Theorem 4.1

For both Boolean values,

```text
φ(Q_h^ε)=F_h.                                       (4.2)
```

In particular, the minimum partner depends only on which tube coordinates
are infinite, not on the finite cutoff sizes.  Moreover,

```text
ind A=Q_h^ε∪F_h,                                   (4.3)

Partners(Q_h^ε)=[F_h,mod A] in L_S(A).             (4.4)
```

#### Proof

First take `ε=0`.  The traces on indecomposables are

```text
t(P_n)=0,   t(I_n)=I_n,

t(R_{λ,n})=
  R_{λ,n},       if n≤h_λ or h_λ=∞,
  R_{λ,h_λ},     if n>h_λ<∞,                        (4.5)
```

where `R_{λ,0}=0`.  For `ε=1`, they are instead

```text
t(P_n)=P₀^(n+1),   t(I_n)=I_n,

t(R_{λ,n})=
  R_{λ,n},
      if n≤h_λ or h_λ=∞,
  R_{λ,h_λ}⊕P₀^(n-h_λ),
      if n>h_λ<∞.                                  (4.6)
```

The sums in (4.6) describe the corresponding submodule of `R_{λ,n}`.
Slope separation and (4.5)--(4.6) give the two trace/reject identities for
`(Q_h^ε,F_h)` directly.  If an indecomposable `X` lies in `F_h`, then
`r_{F_h}(X)=0` and `t(X)∈F_h`.  If `X` does not lie in `F_h`, it is a
preinjective or belongs to a tube indexed by `S(h)`; in either case

```text
Hom(X,F_h)=0,   r_{F_h}(X)=X,   t(X)=X.
```

The two pair identities are immediate in both cases.  Thus `F_h` is a
partner.

It remains to prove minimality.  Let `F` be any partner.  For `ε=0`, the
first pair identity applied to `P_n` gives

```text
r_F(P_n)=r_F(t(P_n))=0,
```

so every `P_n` lies in `F`.  For `ε=1`, suppose first that `P₀∉F`.  Since
`P₀` is simple and `F` is submodule-closed,

```text
r_F(P₀²)=P₀².
```

Apply both pair identities to `P₁`.  Since

```text
t(P₁)=P₀²,   P₁/P₀²≅I₀,
```

the first identity gives `r_F(P₁)=P₀²`, while the second gives
`t(I₀)=0`, contradicting `I₀∈Q_h^1`.  Hence `P₀∈F`; reconstruction and
(4.6) then force every `P_n` into `F`.

Fix `λ∈C(h)` and put `q=h_λ`.  If `q=0`, equations (4.5)--(4.6) and the
already forced `P₀` show that the trace of every `R_{λ,n}` belongs to the
middle `Q_h^ε∩F`; reconstruction forces the whole tube `R_λ` into `F`.
If `q>0`, the cutoff object `R_{λ,q}` is a relative split projective of
`Q_h^ε` and

```text
τR_{λ,q}=R_{λ,q}.
```

Claim 58's arbitrary-half AR forcing lemma puts `R_{λ,q}` in every partner.
It therefore belongs to the middle.  Equations (4.5)--(4.6), together with
the forced `P₀` in the Boolean-one case, again let reconstruction force every
longer `R_{λ,n}`.  Hence `F_h⊆F`, proving (4.2).

Equation (4.3) is immediate from the slope trichotomy: `F_h` supplies all
preprojectives and the tubes with finite cutoff, while `Q_h^ε` supplies all
preinjectives and every tube with infinite cutoff.  Proposition 2.1 now gives
(4.4).  ∎

No finiteness, support, or boundedness condition on `h` is used here.

## 5. Minimum partners for infinite Type B

### Theorem 5.1

For `a≥1`,

```text
φ(V_a^ε)=add P[≤a-1],                               (5.1)
```

except for the top class

```text
V_1^1=mod A,   φ(V_1^1)=0.                          (5.2)
```

Every minimum pair covers all indecomposables.  Consequently,

```text
Partners(V_a^ε)=[add P[≤a-1],mod A]                 (5.3)
```

outside (5.2), while the top case has the full interval

```text
Partners(mod A)=L_S(A)=[0,mod A].                  (5.4)
```

#### Proof

The classes in (3.2) are Gen-finite:

```text
V_a^0=Gen P_a,
V_a^1=Gen(P_a⊕P₀).
```

For `a≥2`, one has

```text
τP_a=P_{a-2},   τP₀=0.                              (5.5)
```

Claim 58's formula

```text
φ(Gen M)={X:t_M(X)∈Cogen(τM)}                       (5.6)
```

now gives (5.1): the excluded modules `P_j`, `j<a`, have zero trace for
`ε=0`, while for `ε=1` their trace is `P₀^(j+1)`; these and only these
outside objects pass (5.6).  The same calculation handles `a=1,ε=0` and
gives `φ(V_1^0)=add P₀`.  Finally `P₀⊕P₁` is a projective generator of
`mod A`, so (5.6) gives (5.2).

The union of `V_a^ε` with the class in (5.1) contains every indecomposable.
Proposition 2.1 proves (5.3)--(5.4).  ∎

## 6. Type-A interval coordinates and their limits

Fix `Q_h^ε`, and abbreviate `C=C(h)`, `S=S(h)`.  Every member of its
partner interval is obtained by choosing heights in the still-uncompleted
tubes `S`, then possibly crossing into a preinjective tail.  More precisely,

```text
Partners(Q_h^ε)≅K_S×2,                              (6.1)
```

where `K_S` starts with the product

```text
(N₀∪{∞})^S                                         (6.2)
```

and attaches the reverse-`ω` chain

```text
U_∞<⋯<U₃<U₂<U₁                                    (6.3)
```

above its all-`∞` top.  The Boolean coordinate records `I₀`.  The tubes in
`C` are already full in every interval element.

For `λ∈S`, let

```text
E_{C,λ}=add(F_h∪R_λ),                               (6.4)
```

and put

```text
F_∞=add(P∪all regulars∪{I₀}).                      (6.5)
```

The ordinary irreducibles which are not complete are exactly

```text
natural JI: E_{C,λ},   λ∈S;
natural MI: F_∞.                                    (6.6)
```

There are no other collective or branching limit families, even for
infinite `S`.  Indeed, in the product (6.2) a binary join-irreducible limit
must be one `∞`-axis, while the only binary meet-irreducible created at the
product/tail junction is its all-`∞` top.  The product-with-`2` rule gives
(6.6).

The exact relative compactness tests are as follows.  If an interval element
has variable height vector `x∈(N₀∪{∞})^S`, then it is compact exactly when

```text
supp(x) is finite and every nonzero x_λ is finite,  (6.7)
```

and it is cocompact exactly when

```text
0<#{λ∈S:x_λ<∞}<∞.                                  (6.8)
```

Every finite tail is both compact and cocompact.  Consequently:

- `E_{C,λ}` is always noncompact, and it is cocompact exactly when
  `2≤|S|<∞`;
- `F_∞` is never cocompact, and it is compact exactly when `S=∅`.

The edge cases are genuine.  If `S=∅`, there is no family (6.4), while
`F_∞` is simultaneously the Boolean completely join-irreducible and the
noncomplete meet-irreducible.  If `|S|=1`, the sole `E_{C,λ}` is the
product/tail junction `U_∞` without `I₀`, whereas `F_∞` is the distinct
junction with `I₀`.

Ambient fixed-`Q_h^ε` order reverses natural inclusion.  Hence its
noncomplete ambient irreducibles are

```text
JI: (Q_h^ε,F_∞),
MI: (Q_h^ε,E_{C,λ}),   λ∈S.                        (6.9)
```

Under this reversal, `E_{C,λ}` gives an ambient compact MI exactly when
`2≤|S|<∞`, and it is never ambient cocompact.  The `F_∞` pair is always
ambient noncompact and is ambient cocompact exactly when `S=∅`.

## 7. Type-B intervals and their limits

Put `b=a-1` outside the top exception and `b=-1` for `V_1^1=mod A`.  The
natural partner lattice is

```text
[A(b,0),mod A]⊆L_S(A),                              (7.1)
```

using Claim 68's submodule coordinates.  Its ordinary noncomplete
irreducibles are exactly

```text
natural JI: P,   P_λ=add(P∪R_λ),   λ∈Λ;
natural MI: F_∞.                                    (7.2)
```

All of them are neither compact nor cocompact in (7.1).  To see exhaustion,
the finite-`p` coordinates and finite tails are compact.  A join-irreducible
at preprojective height `∞` is forced by the coordinatewise maximum rule to
be `P` or one `P_λ`.  Meet-irreducibility depends only on the upper cone, so
the only noncomplete possibility is still the product/tail junction `F_∞`.

The lower cutoff does create additional *complete* relative point
irreducibles.  For example, besides the surviving axes, it includes

```text
A(max{b,n-1},ne_λ),   n≥1.                          (7.3)
```

Thus (7.1) should not be read by merely intersecting the full-lattice CJI
list.  This cutoff effect does not create any new limits.

After reversing to ambient fixed-`V_a^ε` order, the noncomplete list is

```text
JI: (V_a^ε,F_∞),
MI: (V_a^ε,P),   (V_a^ε,P_λ),   λ∈Λ,               (7.4)
```

and all displayed pairs are neither compact nor cocompact in the fiber.

## 8. Finite halves and exhaustion

Every quotient-closed Kronecker class not covered by Sections 4--5 is one of
the finite classes (3.3).  It contains only finitely many indecomposable
isoclasses.  Fixed-half reconstruction injects its partner set into the set
of possible middles inside that finite set.  Therefore its partner lattice
is finite.  Every ordinary irreducible there is complete, and every element
is both compact and cocompact.

These finite fibers need not be upper intervals.  The smallest warning is

```text
T=add P₀,   φ(T)=add I₀.                             (8.1)
```

The submodule-closed class `add(P₀,I₀)` lies in `[φ(T),mod A]` but is not a
partner.  On `P₁`, one has

```text
t_T(P₁)=P₀²,
r_{add(P₀,I₀)}(P₁)=P₀²,
r_{add(P₀,I₀)}(t_T(P₁))=0,                          (8.2)
```

violating the first pair identity.  Thus the theorem classifies all fixed
halves and all their limits, but asserts an interval model only for the
infinite halves.

Kronecker self-duality exchanges `P_n` with `I_n`, reindexes `λ`, and
preserves inclusion.  It transfers Sections 3--8 verbatim to every fixed
submodule-closed half.  Natural compactness and cocompactness are preserved;
natural inclusion agrees with ambient order for fixed second half, whereas it
is reversed for fixed first half.

## 9. Which fiber limits survive globally

Claim 71's binary boundary/section theorem makes the survival test exact.

For Type A, the ambient JI in (6.9) is globally join-irreducible exactly when

```text
Q_h^ε=ψ(F_∞)=I,
```

equivalently `ε=0` and `h_λ=0` for every `λ`.  Otherwise the strict
decomposition is

```text
(Q_h^ε,F_∞)
 =(Q_h^ε,mod A)∨(I,F_∞).                            (9.1)
```

No Type-A ambient MI in (6.9) survives globally; for every `λ∈S`,

```text
(Q_h^ε,E_{C,λ})
 =(mod A,E_{C,λ})∧(Q_h^ε,F_h)                      (9.2)
```

is strict.

For Type B, `(V_a^ε,F_∞)` never survives globally.  The ambient MIs
`(V_a^ε,P)` and `(V_a^ε,P_λ)` survive exactly in the top exception
`V_1^1=mod A`, where they are Claim 71's boundary classes.  For every proper
`V_a^ε` and `E∈{P,P_λ}`,

```text
(V_a^ε,E)
 =(mod A,E)∧(V_a^ε,φ(V_a^ε))                       (9.3)
```

is strict.  The fixed-second-half survival statements are the dual ones.

## 10. Canonical implications

- The indecomposable-covering property has the intrinsic trace/reject
  dichotomy (2.1)--(2.3), and the split-projective generator form (1.2).
- Every infinite fixed half of the algebraically closed Kronecker algebra is
  interval-saturated; every non-interval fixed half is finite and contributes
  no ordinary noncomplete irreducible.
- Equations (4.2) and (5.1)--(5.2) compute `φ(T)` for every infinite
  quotient-closed Kronecker class.
- Sections 6--8 classify every ordinary noncomplete irreducible in every
  Kronecker fixed-half fiber, including all compact/cocompact edge cases.
- Claim 71 determines exactly which of these fiber limits survive globally;
  all other proper-fiber placements decompose through the boundary and the
  minimum section.
