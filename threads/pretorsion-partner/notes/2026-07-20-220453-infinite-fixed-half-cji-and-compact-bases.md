Date: 2026-07-20 22:04:53 JST
Agent: codex
Type: proof and boundary example
Strand: infinite fixed-half irreducibles

# Completely join-irreducible fixed-half partners in arbitrary type

## Outcome

Let `A` be any finite-dimensional algebra over any field, with no
representation-finiteness assumption.  Fix an arbitrary quotient-closed
additive subcategory `T` and put

```text
F₀=φ(T),
Z₀=T∩F₀.
```

For `X∈ind(T\Z₀)`, let

```text
J_X=H_T({X})
   ={Y:t_T(Y)∈Cogen(Z₀∪{X})}.                       (0.1)
```

Then

```text
X ↦ J_X                                                (0.2)
```

is a bijection from `ind(T\Z₀)` to the completely join-irreducible elements
of the natural inclusion-ordered fixed-`T` partner lattice.  Every `J_X` is
compact, the classes `J_X` are pairwise distinct, and its greatest proper
lower partner has middle

```text
add(ind(T∩Cogen(Z₀∪{X}))\{X}).                     (0.3)
```

Thus the finite-type one-seed irreducible theorem survives exactly, provided
one says **completely join-irreducible**.  Every partner is a possibly
infinite join of the point hulls (0.1), so the natural fixed-`T` lattice is
spatial as well as algebraic.

If a partner has compact middle `Z`, then

```text
si(Z)\ind Z₀                                        (0.4)
```

is finite and is the unique minimal internal indecomposable seed set for `Z`
over `Z₀`.  It gives the finite canonical join representation

```text
F=⋁_{X∈si(Z)\ind Z₀}J_X.                            (0.5)
```

This representation join-refines every other join representation of `F`.
Equivalently, the direct sum of (0.4) is the unique minimal basic internal
extra seed module.  This does not make arbitrary seed presentations unique:
one may add redundant summands, and seeds outside `T` can have the same trace
data.  The fixed-second-half dual replaces relative split injectives by
relative split projectives.

The word “completely” is essential.  For the Kronecker algebra with
`T=mod A`, the full preprojective partner

```text
F_pp=add{P_i:i≥0}
```

is an ordinary binary join-irreducible, but it is noncompact, has no greatest
proper predecessor, and has no split-injective extreme.  Hence it is not
completely join-irreducible and is not a point hull.

## 1. Abstract finitary anti-exchange theorem

Let

```text
c:P(E)→P(E)
```

be a finitary anti-exchange closure on an arbitrary set, put `B=c(∅)`, and
order `L=Fix(c)` by inclusion.

### 1.1 Point self-extremality

For every `x∈E\B`, put `J_x=c({x})`.  Then

```text
J_x\{x}                                             (1.1)
```

is closed.

Indeed, otherwise finitarity gives an inclusion-minimal finite
`S⊆J_x\{x}` with `x∈c(S)`.  Choose `y∈S` and put

```text
K=c(S\{y}).
```

Minimality gives `x,y∉K`, while

```text
x∈c(K∪{y}),
y∈c(K∪{x}),
```

the second relation following from `y∈J_x`.  This violates anti-exchange at
the closed set `K`.

Every proper closed subset of `J_x` omits `x`, because a closed set containing
`x` contains `c({x})`.  Therefore (1.1) is the unique greatest proper closed
subset of `J_x`.  It follows that `J_x` is completely join-irreducible.  It
is compact because it has one generator.

If `J_x=J_y` for distinct `x,y∉B`, then `x` and `y` force one another over the
closed base `B`, again contradicting anti-exchange.  Thus point closures are
pairwise distinct.

### 1.2 No other completely join-irreducibles

Finitarity makes `L` algebraic: its compact elements are exactly the closures
of finite subsets.  In an algebraic lattice, every completely
join-irreducible element is compact.  Indeed, write it as the join of all
compact elements below it and apply complete join-irreducibility.

Hence a completely join-irreducible `J` has the form `c(S)` for finite `S`.
But

```text
c(S)=⋁_{x∈S}c({x}).                                  (1.2)
```

Complete join-irreducibility forces `J=c({x})` for one `x∈S\B`.  Therefore

```text
CJI(L)={c({x}):x∈E\B}.                              (1.3)
```

Every closed `C` is the join of `c({x})` for `x∈C\B`, proving spatiality.

This argument does not classify merely binary join-irreducible elements.
For example, downset closure on an infinite chain is finitary anti-exchange;
its top can be binary join-irreducible but noncompact and not completely
join-irreducible.

## 2. Compact closed sets have canonical finite bases

Let `C` be compact.  Choose an inclusion-minimal finite set `S` with
`c(S)=C`.  Define the extreme points relative to the automatic base by

```text
ex(C)={x∈C\B:x∉c(C\{x})}.                           (2.1)
```

Then

```text
S=ex(C).                                             (2.2)
```

First, every extreme point belongs to every generating set: a generator
omitting `x` lies in `C\{x}` and cannot generate `x`.

Conversely, let `x∈S` and suppose it is not extreme.  Finitarity gives a
finite `D⊆C\{x}` with `x∈c(D)`.  Restrict `c` to the finite set

```text
U=S∪D,
c_U(V)=c(V)∩U.
```

The restriction is a finite anti-exchange closure.  The set `S` is a minimal
generator of its top `U`, whereas `(S\{x})∪D` is another generator omitting
`x`.  This contradicts the finite convex-geometry fact that the extreme
points form the unique minimal generator and lie in every generator of a
closed set.  Thus `x` is extreme, proving (2.2).

It follows that `ex(C)` is finite, is the unique minimal generator of `C`, and
is contained in every generating set.  Consequently

```text
C=⋁_{x∈ex(C)}c({x})                                  (2.3)
```

is irredundant.  It is canonical even against infinite join representations.
If `C=⋁_iC_i` and an extreme `x` belonged to no `C_i`, then

```text
⋃_iC_i⊆C\{x},
```

and closedness of `C\{x}` would force the join to omit `x`.  Hence some
`C_i` contains `x`, and `c({x})⊆C_i`.  Thus (2.3) join-refines every join
representation.

Compactness is sharp.  A noncompact closed set can have no extreme points and
no minimal generating family.

## 3. Relative fixed-first-half closure is anti-exchange

Return to fixed `T` and set

```text
E=ind T,
B=ind Z₀.
```

Claims 42 and 62 identify realized middles with the fixed sets of

```text
c_T(S)=ind(T∩Cogen(Z₀∪add S)).                      (3.1)
```

This closure is finitary.  It is also anti-exchange in arbitrary
representation type.

Let `C` be `c_T`-closed and put

```text
G=Cogen(add C).
```

Then `G` is globally submodule-closed and

```text
ind(T∩G)=C.                                         (3.2)
```

If distinct `X,Y∈E\C` forced one another over `C` under `c_T`, then (3.2)
puts both outside `G`, and they force one another over the globally
submodule-closed class `G`.  This contradicts the arbitrary-type
anti-exchange theorem for submodule closure (`image-closed:11`).  The
possibly infinite base `Z₀` causes no problem.

Apply Sections 1--2 to (3.1).  Under the order isomorphism between middles
and partners, point closures become the classes (0.1), proving (0.2)--(0.3)
and spatiality.  In particular, (0.3) is the middle of the unique greatest
proper lower partner of `J_X`.

For a compact middle `Z`, its abstract extreme basis is representation-
theoretic.  Since `Z₀⊆Z`, an external point `X∈ind(Z\Z₀)` is extreme exactly
when

```text
X∉Cogen(Z\{X}).                                     (3.3)
```

The elementary split-injective test (`image-closed:3`, dual) identifies
(3.3) with split injectivity of `X` relative to `add Z`.  Hence

```text
ex(Z)=si(Z)\ind Z₀,                                 (3.4)
```

which proves (0.4)--(0.5).

In ambient `PT(A)` order, fixed-`T` order is reversed.  Therefore the
point-hull classification becomes a classification of cocompact completely
meet-irreducibles in the ambient fixed-`T` fiber, and compact canonical joins
become cocompact canonical meets.  These are fiber statements, not claims of
global `PT(A)` irreducibility.

## 4. Fixed-second-half dual

Fix an arbitrary submodule-closed `F`, put

```text
T₀=ψ(F),
Z₀'=T₀∩F,
E_F=ind F.
```

The relative Gen closure

```text
c_F^∨(S)=ind(F∩Gen(Z₀'∪add S))                      (4.1)
```

is finitary and anti-exchange by the global quotient-closure theorem
(`image-closed:11`).  Hence its point first-half hulls, indexed by
`ind(F\Z₀')`, are exactly the completely join-irreducibles of the
inclusion-ordered fixed-`F` lattice, are compact and pairwise distinct, and
have lower middles obtained by deleting their indexing point.

Every compact middle `Z` has the unique finite basis

```text
sp(Z)\ind Z₀',                                      (4.2)
```

by the elementary split-projective test, and the corresponding point hulls
give its canonical join representation.  Fixed-`F` inclusion agrees with
ambient pretorsion order.

## 5. Global one-sided and image-closed corollaries

Apply Sections 1--2 to the arbitrary-type anti-exchange theorem for the
global `Gen`, `Cogen`, and image closures (`image-closed:11`), using the
fixed-lattice identification for `L_I(A)` (`image-closed:1`).  On a chosen
isoclass skeleton `ind A`, their fixed lattices `L_Q(A)`, `L_S(A)`, and
`L_I(A)` are algebraic and spatial, and

```text
CJI(L_Q(A))={Gen X:X∈ind A},
CJI(L_S(A))={Cogen X:X∈ind A},
CJI(L_I(A))={icl(add X):X∈ind A}.                (5.1)
```

The point closures in each row of (5.1) are pairwise distinct and compact.
For a point closure `J_X`, its greatest proper lower element is
`add(ind J_X\{X})`.  Every closed subcategory is a possibly infinite join of
the corresponding point closures.

For compact `Q∈L_Q(A)`, `S∈L_S(A)`, and `Z∈L_I(A)`, the unique finite
internal indecomposable bases are respectively

```text
sp(Q),              si(S),              sp(Z)∪si(Z). (5.2)
```

Here the first two identifications use the split-projective/injective test
(`image-closed:3`), and the third uses the image-closed deletability theorem
(`image-closed:4`).  Consequently

```text
Q=⋁_{X∈sp(Q)}Gen X,
S=⋁_{X∈si(S)}Cogen X,
Z=⋁_{X∈sp(Z)∪si(Z)}icl(add X)                       (5.3)
```

are canonical even against arbitrary join representations.  In finite
representation type this recovers the familiar ordinary join-irreducible and
canonical-basis statements.  In infinite type it classifies completely
join-irreducibles and compact objects only.

## 6. Kronecker boundary: ordinary versus complete irreducibility

Use claim 59's Kronecker notation.  For

```text
J_i=Cogen P_i=add{P₀,…,P_i},
```

the theorem gives compact completely join-irreducibles with

```text
(J_i)_*=add(ind J_i\{P_i})=J_(i-1)
```

for `i>0`, with the evident bottom convention at `i=0`.

The full preprojective class is

```text
F_pp=⋁_{i≥0}J_i.                                    (6.1)
```

Every proper submodule-closed additive subclass of `F_pp` is a bounded
initial segment: containing `P_i` forces `J_i`.  Therefore the join of two
proper subclasses is still a bounded initial segment.  This makes `F_pp`
ordinary binary join-irreducible.

On the other hand, (6.1) has no finite subjoin equal to `F_pp`, so `F_pp` is
noncompact.  The chain of proper predecessors has no greatest element, and
claim 59 already shows that no `P_i` is split injective in `F_pp`.  Thus
`F_pp` is not completely join-irreducible and has no extreme basis.  This is
the sharp reason the finite-type claim must be reformulated using complete,
not ordinary, join-irreducibility.

## Audit and scope

The abstract self-extremality, algebraic CJI converse, finite restriction,
unique compact basis, arbitrary-join canonicity, relative anti-exchange,
infinite-base handling, split-injective/projective translation, dual order
variance, and Kronecker limit boundary were independently derived and
adversarially audited.

The theorem depends on the fixed-half middle theorem (`pretorsion-partner:42`),
algebraicity theorem (`pretorsion-partner:62`), arbitrary-type one-sided
anti-exchange (`image-closed:11`), and elementary split-projective/injective
test (`image-closed:3`).  The global closure corollaries additionally use the
fixed-lattice and image-closed deletability results (`image-closed:1,4`).  It
classifies completely join-irreducibles, not all ordinary join-irreducibles,
and does not settle natural-order
co-algebraicity, completely meet-irreducibles, or global irreducibility in
`PT(A)`.

## Canonical implications

- Extend the point-hull completely join-irreducible classification and exact
  punctured lower cover from finite to arbitrary representation type.
- Record unique finite split-injective/projective bases and canonical joins
  for compact fixed-half partners.
- Apply the same theorem to `L_Q(A)`, `L_S(A)`, and `L_I(A)`: all are
  algebraic and spatial, their completely join-irreducibles are their point
  closures, and their compact objects have the expected split-extreme
  canonical bases.
- Record the Kronecker full-preprojective partner as an ordinary but not
  completely join-irreducible limit element.
