# Compact half cancellation always preserves compactness

Date: 2026-07-21 01:50:04 JST
Agent: codex
Type: proof and obstruction package
Strand: extremal normal--conormal classification

## Status

The compactness/approximation equivalence, the finite-deletion theorem, the
general compact-half-cancellation theorem, the active-side replacement
formulas, and the algebraically closed Kronecker profile are `proved/agent`.
The Auslander--Smal\o inputs used in the finite-layer proof are
`proved/literature`, with exact hypotheses and published pages visually
checked.  The approximation criterion was independently derived by
`/root/compactness_abstract` and `/root/compactness_module`; the global theorem
was independently proved by `/root/compactness_counterexample` and audited by
`/root/compactness_abstract` and `/root/compactness_audit`; the Kronecker
profile was derived by `/root/compactness_kronecker` and included in the final
audit.

In particular, the former question whether a compact half cancellation can
have a noncompact lower endpoint is resolved positively: it cannot.

## 1. Setup

Let `A` be an artin algebra, let `Z` be a compact image-closed
subcategory of `mod A`, and let

```text
P=direct-sum sp(Z),                 I=direct-sum si(Z)
```

be its canonical normal--conormal pair.  Thus, by Claim 60,

```text
Z=Fac P intersect Sub I,
Gen Z=Fac P,                       Cogen Z=Sub I.       (1.1)
```

Let `X in sp(Z) union si(Z)` and put `D=Z-{X}`.  Claim 61 says that `D`
is image-closed.  The question addressed here is when `D` is again compact.

## 2. An exact compactness criterion by two test approximations

Fix a projective generator `G_A` and an injective cogenerator `J_A` of
`mod A`.  For every full additive summand-closed subcategory `C`,

```text
Gen C is compact
iff G_A admits a left add(C)-approximation,             (2.1)

Cogen C is compact
iff J_A admits a right add(C)-approximation.            (2.2)
```

Here a map `a:G_A -> C_0`, with `C_0 in add C`, is a left approximation if
every map from `G_A` to an object of `add C` factors through `a`.  The right
approximation in (2.2) is dual.

For (2.1), first suppose that `Gen C` is compact.  Since

```text
Gen C=join_(Y in ind C) Gen Y,
```

compactness gives a finite object `C_0 in add C` with
`Gen C=Fac C_0`.  Choose a finite generating family of `Hom(G_A,C_0)` over
the central artinian ground ring and combine it into a map
`a:G_A -> C_0^r`.  Given `Y in C`, choose an
epimorphism `C_0^n ->> Y`.  Projectivity of `G_A` lifts every map
`G_A -> Y` to `C_0^n`, and the chosen generating family then factors that lift
through `a`.  Thus `a` is a left `add C`-approximation.

Conversely, suppose that `a:G_A -> C_0` is a left `add C`-approximation.
For `Y in C`, choose an epimorphism `G_A^n ->> Y`.  Each component
`G_A -> Y` factors through `a`, so the induced map `C_0^n -> Y` has the same
epimorphic composite and is itself epic.  Hence

```text
C subset Fac C_0,                  Gen C=Fac C_0,
```

which is compact.  This proves (2.1); injective envelopes and extension of
maps into `J_A` give (2.2).

For an image-closed `C`, Claim 60 now gives the exact two-test criterion

```text
C is compact
iff G_A has a left add(C)-approximation
    and J_A has a right add(C)-approximation.           (2.3)
```

Equivalently, there is a more conceptual exact statement:

```text
C is compact in L_I(A)
iff C is functorially finite in mod A.                  (2.4)
```

Indeed, (2.1)--(2.2) say that compactness is equivalent to a finite cover and
a finite cocover.  Auslander--Smal\o, *Preprojective modules over artin
algebras*, J. Algebra 66 (1980), Theorem 4.5, pp. 86--87, prove for every
additive subcategory closed under images that finite cover and finite cocover
are equivalent to covariant and contravariant finiteness, respectively.  The
hypotheses and both directions were checked in the published scan; local OCR
is at
`references/derived/text/auslander-smalo-preprojective-modules-over-artin-algebras.txt`,
lines 3619--3634.  Thus (2.4) is an exact synthesis of Claim 60 and their
theorem, not merely a sufficient criterion.  The elementary proof above also
establishes the two test-object refinements (2.1)--(2.3).

## 3. Replacing the deleted active coordinate

Suppose first that `X in sp(Z)`, and write `P=X direct-sum P'`.  If

```text
a:X -> B,                          B in add D,            (3.1)
```

is a left `add D`-approximation, then

```text
Gen D=Fac(P' direct-sum B).                               (3.2)
```

Indeed, for `Y in D`, take an epimorphism `P^n ->> Y`.  Every component
from an `X` summand factors through (3.1), so replacing all `X` summands by
copies of `B` gives an epimorphism from `(P' direct-sum B)^n` to `Y`.
The reverse inclusion in (3.2) is immediate because `P',B in add D`.

Dually, if `X in si(Z)`, write `I=X direct-sum I'`.  A right
`add D`-approximation

```text
C -> X,                            C in add D,             (3.3)
```

gives

```text
Cogen D=Sub(I' direct-sum C).                             (3.4)
```

Claim 61 supplies the inactive-side equalities

```text
X notin sp(Z)  => Gen D=Gen Z,
X notin si(Z)  => Cogen D=Cogen Z.                       (3.5)
```

Consequently, approximations of `X` on precisely its active sides suffice
to make `D` compact.  Section 4 proves that these approximations always exist
after a legal deletion from compact `Z`; thus the apparent one-sided
approximation obstruction is not realizable.

## 4. The finite-deletion and general half-cancellation theorems

We use the first finite layers of the classical relative preprojective and
preinjective partitions.  For an additive category `C`, Auslander--Smal\o
write

```text
P_0(C)=sp(C),
P_1(C)=sp(C with every P_0(C)-summand removed),
```

and continue recursively; dually they define `I_i(C)`.  A preprojective
partition means that each finite `P_i(C)` covers the residual after the
earlier layers, and a preinjective partition means that each finite `I_i(C)`
cocovers the corresponding residual.  These definitions are on published
p. 75 (local OCR lines 1990--2122).  Their Theorem 3.3, p. 76 (local OCR
lines 2292--2318), says that a covariantly finite subcategory has a
preprojective partition and, dually, a contravariantly finite subcategory has
a preinjective partition.

Since compact image-closed `Z` has both a finite cover and a finite cocover,
Theorem 4.5 and Theorem 3.3 give finite layers

```text
P_i=P_i(Z),                         I_i=I_i(Z).           (4.1)
```

In particular `P_0=sp(Z)` and `I_0=si(Z)`.

There is a useful strengthening from one deletion to every finite deletion.
Let `F subset ind Z` be finite and put

```text
D_F=add(ind Z minus F).                                    (4.2)
```

Choose `m` beyond every finite preprojective layer met by `F`, so that
`F intersect P_m` is empty, and put

```text
A_F=(union_(i<m)(P_i minus F)) union P_m.                 (4.3)
```

This is a finite cover of `D_F`.  Indeed, an indecomposable of `D_F` in an
earlier `P_i` is covered by its identity, while every other indecomposable
lies in the residual covered by `P_m`.  All members of (4.3) avoid `F`.
Dually, choosing `n` with `F intersect I_n` empty gives a finite cocover

```text
B_F=(union_(i<n)(I_i minus F)) union I_n.                 (4.4)
```

Therefore:

**Finite-deletion theorem.**  If a finite deletion `D_F` from a compact
image-closed `Z` is again image-closed, then `D_F` is compact.  More
explicitly,

```text
Gen D_F=Fac A_F,                    Cogen D_F=Sub B_F,
D_F=Fac A_F intersect Sub B_F.                            (4.5)
```

Now take `F={X}` with `X in sp(Z) union si(Z)`.  Claim 61, equivalently
Iyama's half-cancellation theorem, supplies exactly the missing hypothesis:
`D=Z-X` is image-closed.  Hence:

**General compact-half-cancellation theorem.**  Every half cancellation of
a compact image-closed subcategory has a compact lower endpoint.

For one deletion only the first residual layers are needed.  Define

```text
A_X=P_0                              if X notin P_0,
A_X=(P_0 minus {X}) union P_1        if X in P_0,

B_X=I_0                              if X notin I_0,
B_X=(I_0 minus {X}) union I_1        if X in I_0.          (4.6)
```

Then `A_X` is a finite cover and `B_X` a finite cocover of `D`, so

```text
D=Fac A_X intersect Sub B_X.                              (4.7)
```

Applying Claim 60 to the finite cover and cocover gives the mutation
coordinates (with basic direct sums understood)

```text
direct-sum sp(D)=nu_q(direct-sum A_X),
direct-sum si(D)=nu_s(direct-sum B_X).                   (4.8)
```

Here `nu_q` and `nu_s` are the normal and conormal minimalizations from Claim
60.  In particular, when the q-side is active every new
q-recruit of Claim 61 lies in the finite first layer `P_1(Z)`; dually every
active s-recruit lies in `I_1(Z)`.  Thus the relative-AR candidate set is
finite for every compact mutation, even in infinite representation type.

The finite-layer argument also proves that compact image-closed categories
are stable under every finite sequence of legal half cancellations.

## 5. The sharper doubly extreme formula

Assume now that

```text
X in sp(Z) intersect si(Z).                              (5.1)
```

Let `t_D(X)` be the trace in `X` of all objects of `D`, and let `r_D(X)` be
the intersection of the kernels of all maps from `X` to objects of `D`.
Finite length realizes each by finitely many maps.

First,

```text
t_D(X) != X.                                             (5.2)
```

Otherwise a finite sum of objects of `D` would map epimorphically to `X`.
Split projectivity of `X` in `Z` would make `X` a summand of an object of
`add D`, a contradiction.  Image closure puts the proper image `t_D(X)` in
`Z`, and its smaller length prevents an `X` summand, so `t_D(X) in add D`.
The inclusion

```text
t_D(X) -> X                                              (5.3)
```

is a right `add D`-approximation by the definition of trace.

Dually,

```text
r_D(X) != 0.                                             (5.4)
```

If it were zero, finitely many maps would give a monomorphism from `X` to
an object of `add D`; split injectivity would again force an impossible
`X` summand.  Image closure puts the proper image `X/r_D(X)` in `add D`, and

```text
X -> X/r_D(X)                                            (5.5)
```

is a left `add D`-approximation because every map `X -> D'`, `D' in D`,
kills `r_D(X)`.

Notice the cross-direction: split injectivity supplies the left
approximation needed by the quotient coordinate, while split projectivity
supplies the right approximation needed by the submodule coordinate.
Equations (3.2) and (3.4) prove that `D` is compact, with the explicit pair

```text
Gen D
 =Fac((P/X) direct-sum X/r_D(X)),

Cogen D
 =Sub((I/X) direct-sum t_D(X)).                          (5.6)
```

Thus every doubly extreme compact half cancellation preserves compactness
over every artin algebra.

## 6. Why abstract convex geometry does not settle the question

Compactness preservation is false for finitary anti-exchange closures in
general.  Let

```text
E={0<1<2<...<infinity}
```

and let closure be downset closure.  This closure is unary, finitary, and
anti-exchange.  The top `Z=E=cl({infinity})` is compact and `infinity` is its
unique extreme point, but

```text
D=Z-{infinity}=N
```

is a noncompact closed set: a finite subset generates only a finite initial
segment.  Moreover `D` has no extreme points.  The closed-set lattice is a
distributive algebraic and co-algebraic complete chain.  Hence none of these
abstract lattice properties forces the lower cover of a compact element to
be compact, and finite recruit sets alone do not suffice.

The height-two downset geometry with infinitely many incomparable
`y_i<infinity` gives the complementary failure mode: deleting `infinity`
leaves a noncompact lower cover with infinitely many new extremes.  These are
abstract obstructions, not module-theoretic counterexamples.

## 7. The exact Kronecker mutation profile

Let `k` be algebraically closed and let `A=k(1⇉2)`.  Use the standard
indecomposables

```text
P_n=(k^n⇉k^(n+1)),
R_(lambda,n)=(k^n⇉k^n),
I_n=(k^(n+1)⇉k^n),
```

where `n>=0` for `P_n,I_n`, `n>=1` for regulars, `P_0=S_2`, and `I_0=S_1`.

Claims `pretorsion-partner:65` and `pretorsion-partner:68` imply the following
compact one-sided dichotomy.  Every compact quotient-closed subcategory has
finitely many indecomposables or is

```text
V_a^epsilon
 =Gen(P_a direct-sum epsilon P_0)
 =add(I_all, R_all, P[>=a], epsilon P_0),                (7.1)
```

for `a>=1`, `epsilon in {0,1}`.  Dually, every compact submodule-closed
subcategory has finitely many indecomposables or is

```text
U_b^eta
 =Cogen(I_b direct-sum eta I_0)
 =add(P_all, R_all, I[>=b], eta I_0),                    (7.2)
```

for `b>=1`, `eta in {0,1}`.

For completeness, compactness gives a finite internal seed by Claim 65.
Claim 68's exact cogeneration formula says that a finite seed without a
positive preinjective has only a bounded preprojective prefix and finitely
many finite tube prefixes, hence finitely many indecomposables.  If it
contains a positive preinjective, the least index `b` produces exactly
(7.2).  The quotient statement (7.1) is dual.  Thus the dichotomy does not
follow merely from Claim 68's catalog of cocompact elements; it follows from
its seed formula together with Claim 65.

Let `Z` be compact and put `Q=Gen Z`, `S=Cogen Z`.  If either `Q` or `S`
has finitely many indecomposables, then so do `Z=Q intersect S` and its
deletion `D`, so `D` is compact.  Otherwise (7.1)--(7.2) force

```text
Z=Z(a,b;epsilon,eta)
 =add(R_all, P[>=a], I[>=b], epsilon P_0, eta I_0).       (7.3)
```

Claim 60 identifies its extremes exactly as

```text
sp(Z)={P_a} union epsilon{P_0},
si(Z)={I_b} union eta{I_0}.                              (7.4)
```

There are therefore only four possible half cancellations, all compact:

```text
Z(a,b;epsilon,eta)-P_a
  =Z(a+1,b;epsilon,eta),

Z(a,b;1,eta)-P_0
  =Z(a,b;0,eta),

Z(a,b;epsilon,eta)-I_b
  =Z(a,b+1;epsilon,eta),

Z(a,b;epsilon,1)-I_0
  =Z(a,b;epsilon,0).                                    (7.5)
```

The non-Boolean mutations recruit exactly `P_(a+1)` and `I_(b+1)` on their
respective sides; deleting `P_0` or `I_0` recruits nothing.

This also explains why the natural Kronecker limit candidates fail.  For
example,

```text
F_infinity=add(P_all,R_all,I_0)
```

is noncompact, but `F_infinity union {I_a}` is not image-closed: collective
images from finite preprojective sums to finite sums of `I_a` fill every
`I_m`, `m>=a`.  Image closure therefore adds the whole compact tail `U_a`,
not one boundary point.  A compact tail loses only its finite boundary and
advances to the next one in (7.5); it cannot jump to the noncompact limit in
one half cancellation.

## 8. Consequences and remaining mutation questions

The compactness part of the half-cancellation problem is now closed:

```text
compact image-closed
 = functorially finite image-closed,                    (8.1)

finite image-closed deletion of a compact class
 => compact,                                             (8.2)

compact half cancellation
 => compact half cancellation endpoint.                 (8.3)
```

Thus the compatible normal--conormal classification in Claim 60 can also be
read as a classification of functorially finite image-closed subcategories.
For a finite legal deletion, (4.3)--(4.8) give finite normal/conormal candidate
sets and their exact minimalizations.  The former putative q-only/s-only
approximation obstruction disappears: the needed approximations exist because
the lower endpoint is again compact, equivalently functorially finite.

The Kronecker calculation remains useful, but now as an exact mutation
profile rather than as the maximal proved scope of compactness preservation.
The open mutation questions are instead quantitative and structural: bound
the sizes of the finite first-layer recruit sets in natural algebra classes,
determine their normal/conormal minimalization without enumerating the layer,
and prove or refute the conjectural type-A maximum
`floor((n-1)/2)` beyond the verified range through `A9`.

## Canonical implications

- Add a durable claim for (2.4), the finite-deletion theorem, the general
  compact-half-cancellation theorem, the first-layer normal/conormal formulas,
  and the sharper doubly-extreme/Kronecker profiles.
- Update opportunity O10: compactness preservation is resolved positively;
  only exchange size and structural computation remain.
- Record that abstract algebraicity, anti-exchange, distributivity, and even
  co-algebraicity do not imply the module theorem; the essential extra input
  is finite-layer approximation theory for image-closed module categories.
