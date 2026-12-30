# Koszul, grading, and covering consequences over perfect fields

Date: 2026-10-12T13:12:44+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent; deductions from the preceding constructing-agent standardness result, not independently audited or owner-checked; no novelty claim

## Scope

The owner asked whether the general-field standardness result extends useful
classical consequences of structure theory. This note proves three concrete
consequences, rather than merely restating reconstruction from the AR species.
It does not edit manuscripts or restart the separate Cartan campaign.

Throughout, k is perfect of characteristic different from two and A is a
finite-dimensional representation-finite k-algebra. Modules are finite-dimensional
left modules. The arguments also apply whenever a k-linear standard mesh model
with its usual almost split meshes is supplied directly.

Input: [perfect-field standardness](2026-10-12-130025-perfect-field-modulated-standardness-and-inseparable-obstruction.md),
Claim 71. Write M=⊕X for one representative of each indecomposable and E=End_A(M).
The input supplies a nonnegative grading on the category ind A, with identities
in degree zero, radical in positive degrees, irreducible maps in degree one,
and homogeneous quadratic almost split meshes. In particular

    E ≅ gr_rad E,      E_0 = ∏_X D_X,
    D_X = End_A(X)/rad End_A(X).

The statements below are field-scope deductions, not assertions that their
conclusions or methods are new in the literature. No search for exact priority
of these nonsplit formulations was performed.

## 1. The Auslander algebra is Koszul

Here Koszul has its usual meaning over a semisimple degree-zero algebra:
each simple right E_0-module, regarded as a graded E-module in degree zero,
has a graded projective resolution with its term in homological degree r
generated in internal degree r. It does not mean E_0 is a product of copies of k.

For an indecomposable X, put Q_X=Hom_A(M,X), an indecomposable projective right
E-module, and let T_X be its simple top. If X is not projective, the almost
split sequence ending at X gives the usual minimal resolution

    0 → Q_(τX) → Q_(V_X) → Q_X → T_X → 0.

In the standard mesh realization both maps between representables have degree
one: V_X is the sum of the predecessors with the division-ring multiplicities
specified by the species, and the first map is the paired mesh map. These are
indeed the almost split maps. The map to X is minimal right almost split;
the mesh map has zero composite and the prescribed irreducible components,
so its factor through the almost split kernel is invertible. This is also
the standard representable mesh resolution.

Write N⟨r⟩_d=N_(d-r). The graded resolution is therefore

    0 → Q_(τX)⟨2⟩ → Q_(V_X)⟨1⟩ → Q_X → T_X → 0.

For projective X, rad X→X is minimal right almost split. Its indecomposable
components are irreducible, and give instead

    0 → Q_(rad X)⟨1⟩ → Q_X → T_X → 0.

For simple projective X the left term is zero. Thus every simple has a linear
resolution and E is Koszul (of global dimension at most two).

Consequently the Yoneda algebra Ext*_E(E_0,E_0) is the quadratic dual, with the
usual handedness convention. Its division rings, degree-one generators and
degree-two relations can be read from the modulated mesh presentation. The
substantive gain is linearity and an explicit graded Ext calculation; global
dimension at most two was already a general Auslander-algebra fact.

This makes no claim that A itself is Koszul.

## 2. One grading makes every A-module gradable

First assume A is basic and choose the projective summand P=A of M. Its
endomorphism algebra is A^op. Taking the projective corner of the grading on E
and passing to the opposite gives

    A = ⊕_(d≥0) A_d,       A_0 semisimple,
    rad A = ⊕_(d>0) A_d.

Every X acquires a compatible grading through

    X ≅ Hom_A(P,X),

using right composition by End_A(P)=A^op. Composition in the graded category
is homogeneous, so this really is an A-module grading. Every finite module is
a direct sum of indecomposables and consequently admits a grading for this
single fixed grading on A.

Moreover, with these chosen gradings,

    Hom_A(X,Y) = ⊕_(d≥0) Hom_A(X,Y)_d,

where the right side consists of homogeneous A-linear maps of degree d. There
are no negative-degree maps. To see that these are all homogeneous maps, decompose
any ungraded morphism by its degree in the category and evaluate on P. Evaluation
is faithful, and its summands shift the module degrees by the corresponding
amounts. Therefore a map homogeneous for the module gradings has exactly its
matching categorical component. For distinct representatives X,Y the degree-zero
space is zero; for X=Y it is D_X.

The same conclusion holds for nonbasic A by using the additive category generated
by ind A and selecting the regular module P with its actual projective
multiplicities. Matrix amplifications do not change the argument.

These conclusions are stronger than saying merely that A admits some grading:
one grading works for every module, and the normalized indecomposables have
simultaneously compatible Hom gradings.

Important qualification: this corner grading on A need not be its radical
grading and need not be generated in degree one. Paths between projective
vertices can pass through nonprojective indecomposables. Do not transfer the
Koszul conclusion of Section 1 from E to A.

## 3. Dense integer covering with acyclic quiver

For the basic algebra, let P_i range over its indecomposable projectives. Define
a locally bounded species category with objects (i,n), n∈Z, and

    Hom((i,n),(j,m)) = Hom_A(P_i,P_j)_(m-n).

Composition is inherited from the graded projective category. Translation of
all heights by one acts freely, and the orbit category is the projective
category of A. This is the integer covering attached to the grading; it need
not be connected.

Every noninvertible homogeneous morphism has positive degree. Consequently
arrows strictly increase height and the covering quiver has no oriented cycles.
At each vertex the endomorphism ring is the division algebra D_(P_i).

An A-module X lifts to a finite-support module on this cover by setting its
value at (i,n) to Hom_A(P_i,X)_(-n). For an arrow of degree m−n, precomposition
maps the value at (j,m) to the value at (i,n), as required for a contravariant
representation of the projective category. Summing over heights recovers X.

Thus pushdown is dense on finite-dimensional modules, including on the chosen
indecomposables. The summation construction is exact and faithful. Every
indecomposable can be studied on a finite height interval with acyclic quiver.
This is a concrete covering-theoretic payoff over nonsplit fields, without
having to descend a universal covering or choose scalar arrow bases.

Do not confuse this with a proof of all classical stronger covering statements:
acyclic quiver alone does not justify any unproved assertion about directedness
of the module category, universal-cover density, accessibility, or no-gap.
Those require further arguments and are not conclusions of this note.

## 4. All module endomorphism algebras inherit positive gradings

For any finite A-module N=⊕X^(m_X), the categorical grading gives

    B=End_A(N)=⊕_(d≥0) B_d,
    B_0 ≅ ∏_X Mat_(m_X)(D_X),
    rad B = ⊕_(d>0) B_d.

The last equality holds because the positive part is a nilpotent ideal with
semisimple quotient. Unlike E, B need not be generated in degree one or Koszul.

An immediate homological corollary is:

> If End_A(N) has finite global dimension, its ordinary Cartan determinant,
> formed from composition multiplicities, is one.

Here is an elementary graded-Cartan proof valid with division-ring coefficients.
Pass to the basic graded algebra of B. Let C(t) have entries the graded
composition multiplicities of its indecomposable projectives, with simples
concentrated in degree zero. Then C(t)∈Mat_n(Z[t]) and C(0)=I. Finite global
dimension gives finite minimal graded projective resolutions of all simples.
Their alternating graded multiplicities give a matrix P(t)∈Mat_n(Z[t]) with

    C(t)P(t)=I.

The powers are nonnegative since the radical has strictly positive degrees.
Thus det C(t) is a unit of Z[t], and its constant term forces det C(t)=1.
Specializing t=1 gives det C(B)=1. The entries are composition multiplicities,
not raw k-dimensions, so no splitness assumption has entered this proof.

Taking N=A gives the familiar representation-finite finite-global-dimension
consequence over perfect fields of characteristic different from two. This
section is a corollary of the grading package, not a claim of a new Cartan
method or a change to the separate Cartan thread's campaign scope. We do not
assert any characteristic-two extension here without its additional geometric
standardness hypotheses.

## 5. What does not automatically extend

A k-multiplicative basis, zero-one matrices, a Z-model, and finiteness of algebra
isomorphism classes of fixed k-dimension do not follow just by replacing quivers
with species. Division algebras and their bimodules carry genuine arithmetic
data. For example, Q has infinitely many quadratic extensions, each of which
is already a two-dimensional semisimple representation-finite Q-algebra.

Likewise reconstruction uses the full k-linear modulation and mesh pairings,
not merely the valued translation graph. The failure over imperfect fields
in the preceding note shows why this qualification matters.

## Canonical implications

- Add the nonsplit perfect-field Koszul consequence as Claim 72.
- Add simultaneous gradability, the dense acyclic integer cover, and positive
  endomorphism gradings as Claim 73, with the Cartan statement a consequence
  recorded here rather than a duplicate catalog entry in this thread.
- Link these consequences beside Claim 71 in the ledger. No manuscripts,
  independent audits, computations, or data files are part of this checkpoint.
