# Canonical extension fibres and semibrick uniqueness

Date: 2026-09-28T21:58:23+09:00
Agent: /root
Status: proved/agent; not independently audited

Let A be a finite-dimensional algebra over an algebraically closed field k,
in arbitrary characteristic. Modules are finite-dimensional left modules.
Write U(A) for the assertion that the n ordinary simple modules form the
unique n-element semibrick. The owner authorized the full-resolution goal
for U(A) => brick-finite on September 28. This note gives a numerical
necessary condition and a construction of infinite semibricks when it
fails. It does not resolve that goal.

## The extension-fibre criterion

Fix nonzero modules N,Q with Hom_A(Q,N)=0, and set

    V = Ext^1_A(Q,N),
    h = dim_k V,
    r = dim_k End_A(N) + dim_k End_A(Q).

For x in V let E_x be the middle term of its extension, with the specified
embedding of N and quotient Q. Suppose there is a nonempty, invariant open
subset Omega of V with the following properties:

1. Every map E_x -> E_y, for x,y in Omega, carries the specified copy of
   N into the specified copy of N.
2. Omega contains a point x_0 whose middle term B=E_(x_0) is a brick.

Invariance means invariance under Aut_A(N) x Aut_A(Q), acting on extension
classes. For example, the first condition holds when the specified N is
the socle, a specified socle layer, or a specified radical layer of each
middle term.

**Theorem.** One has h >= r-1. If h=r-1, all brick middle terms in Omega
are isomorphic. If h>r-1, every brick in Omega can be included in an
infinite semibrick of middle terms from Omega. All members have dimension
vector dimvec N + dimvec Q.

Moreover, if a finite semibrick contains B, it can be extended by infinitely
many such middle terms while preserving every existing member.

### Proof

For x,y in Omega, a map E_x -> E_y induces endomorphisms b of N and a of
Q. Conversely, such a pair lifts exactly when its pushout and pullback
extension classes agree. The possible lifts form a torsor under
Hom_A(Q,N), which is zero. Consequently

    Hom_A(E_x,E_y)
      = ker L_(x,y),

    L_(x,y): End_A(N) direct-sum End_A(Q) -> V,
    L_(x,y)(b,a) = b_* x - a^* y.                         (1)

This is an equality after the natural identification just described.
In particular, these Hom spaces are kernels of matrices with entries
linear in x,y on a fixed r-dimensional domain.

Let G=Aut_A(N) x Aut_A(Q). It is an open subset of the r-dimensional
vector space End_A(N) direct-sum End_A(Q), hence is irreducible of
dimension r. Its orbits classify the isomorphism classes of middle terms
in Omega. The forward direction is the usual equivalence of extensions
under automorphisms of their endpoints; the reverse direction uses
condition 1 and the inverse of an isomorphism to identify the copies of N.
At a brick middle term the stabilizer is the diagonal scalar group k^*.
Thus its orbit has dimension r-1, proving h>=r-1.

When h=r-1, every brick orbit is locally closed of full dimension in the
irreducible variety Omega, so is open. Two distinct such orbits would be
disjoint nonempty open subsets, which is impossible. This proves the
equality case.

Suppose h>r-1 and fix a brick E_x in Omega. We claim that

    {y in Omega : Hom_A(E_x,E_y)=0}                       (2)

is nonempty and open. Openness follows from (1). If it were empty, the
kernel of L_(x,y) would be nonzero everywhere. At y=x it is one-dimensional,
spanned by the identity pair. On an open neighborhood of x its dimension
would therefore be exactly one. Constant-rank linear algebra gives a
local section of this kernel line bundle with value (1_N,1_Q) at x.
On a smaller neighborhood both coordinates of the section are invertible.
Their lifted map is an isomorphism of middle terms: it is an isomorphism
on the submodule N and the quotient Q. Hence the G-orbit of x would contain
an open neighborhood in Omega, contradicting its dimension r-1<h.
This proves the claim. The same argument gives the reverse-Hom open set

    {y in Omega : Hom_A(E_y,E_x)=0}.                      (3)

The brick locus in Omega is nonempty and open, again by (1) on the
diagonal. Starting with any prescribed brick, intersect that locus with
the two nonempty open sets (2)--(3) for every previously selected member.
The intersection is nonempty because Omega is irreducible. Recursion
produces an infinite semibrick. This requires no uncountability assumption:
only finitely many open conditions are imposed at each stage.

For the last assertion, middle terms of extensions can be chosen as an
algebraic family on the fixed vector space N direct-sum Q. Indeed, take
linear representatives of extension classes among the off-diagonal
1-cocycles for the fixed actions on N and Q. For each other member C of
the given finite semibrick, the conditions

    Hom_A(C,E_y)=0=Hom_A(E_y,C)

are open and hold at y=x_0. They can therefore be included among the
finitely many open conditions at every stage of the construction. QED.

The kernel-line argument is the same elementary mechanism used for
[linear arrow fibres](../../brick-semibrick-bicompact/notes/2026-09-08-150117-linear-arrow-fibres-and-open-canonical-labels.md).
Here the fibre consists of extension classes, and preservation of the
specified submodule is an explicit hypothesis. This proof does not assume
the general brick BT conjecture or ordinary self-extension vanishing.

## Application to radical and socle layers

For every proper nonzero submodule N of a brick B, with Q=B/N, one has

    Hom_A(Q,N)=0.                                        (4)

Otherwise a nonzero Q->N would compose with B->Q and N->B to give a
nonzero noninvertible endomorphism of B.

Let J=rad A. Take N=soc^j B or N=J^j B, provided 0<N<B. The corresponding
extension locus in V is open, invariant, and contains the class of B:

- If N=soc^j B, then J^j N=0, so N is contained in soc^j E_x in every
  extension. Equality is the open condition that the common kernel of
  the action maps from J^j has its minimum possible dimension.
- If N=J^j B, then J^j Q=0, so J^j E_x is contained in N in every
  extension. Equality is the open condition that the span of the images
  of the action maps from J^j has its maximum possible dimension.

Every module map preserves these radical and socle layers. Equation (4)
and the theorem therefore apply. Define

    delta(B,N) = dim Ext^1_A(B/N,N)
                 - dim End_A(B/N) - dim End_A(N) + 1.     (5)

For each such layer delta(B,N)>=0. If it is positive, B belongs to an
infinite semibrick whose members have the same chosen layer N and quotient
B/N. Any preassigned finite semibrick containing B can be extended in this
way.

In particular, if U(A) holds, or merely if mod A has no infinite semibrick,
then every one of these numbers is zero. For the first socle and radical
layers this gives

    dim Ext^1_A(B/soc B, soc B)
      = dim End_A(B/soc B) + dim End_A(soc B) - 1,

    dim Ext^1_A(top B, rad B)
      = dim End_A(top B) + dim End_A(rad B) - 1.           (6)

These identities apply to every nonsimple brick B. Neither rad B nor
B/soc B is asserted to be a brick or to be rigid.

They also hold for every open brick, even if other bricks of A move in
families. To see this, an open brick orbit is dense in an irreducible
component and can belong to no other component: any component containing
the brick contains its orbit closure. Thus that orbit is open near B in
the whole representation variety. Pulling it back along the algebraic
extension family gives an open subset of Omega consisting of middle
terms isomorphic to B, hence an open G-orbit. The orbit dimension forces
h=r-1. The identities are therefore numerical consequences of the
existing open-orbit reduction, with the strict case giving an explicit
extension fibre in which to construct the missing semibrick.

## Individual simple types and divisibility

For an ordinary simple S_i, let N_i be the full
S_i-isotypic part of soc B, and write N_i=S_i^(b_i), with b_i>0.
The condition N_i=soc_(S_i) E_x is open in Ext^1_A(B/N_i,N_i): N_i is
always contained in that isotypic socle, and equality means that
dim Hom_A(S_i,E_x) has its minimum possible value b_i. Every map preserves
this isotypic socle. Thus the theorem applies to this cut too.

Under U(A), putting Q_i=B/N_i gives

    b_i dim Ext^1_A(Q_i,S_i) = dim End_A(Q_i) + b_i^2 - 1.

Consequently

    dim End_A(Q_i) = 1 mod b_i,
    dim Ext^1_A(Q_i,S_i)
      = b_i + (dim End_A(Q_i)-1)/b_i.                    (7)

Without U(A), failure of the displayed congruence at even one brick
forces delta(B,N_i)>0 and hence an infinite semibrick of its dimension.
This is an endomorphism-dimension test requiring no Ext calculation once
brickness and the indicated isotypic socle have been established.

Dually, let S_i^(t_i) be the S_i-isotypic quotient of top B, and let K_i
be the kernel of the canonical map B -> S_i^(t_i). Under U(A),

    dim End_A(K_i) = 1 mod t_i.

Here the extension locus where the specified kernel is K_i is open
because the top multiplicity is bounded below by t_i and equality is an
open rank condition. This formulation avoids choosing an arbitrary
subspace of an isotypic socle or top: such a choice need not be preserved
by module maps, and the theorem cannot be applied to it automatically.

## Scope and remaining proof requirement

The strict inequality in (5) gives an actual algebraic family of bricks
and an infinite semibrick, not only a nonzero first-order deformation.
It therefore disproves U(A) for the algebra in question. The equality
case only controls the fibre with the two endpoint modules fixed. It
does not bound the number, dimensions, or representation types of the
endpoint modules as B varies.

The existing minimal-counterexample reduction still permits faithful
open bricks of unbounded dimension. No proof has been obtained that
their canonical extension fibres must eventually have positive delta,
or that all the equalities above imply a bound on brick dimensions.
That is the global gap in this route. All full campaign targets remain
open, and the finite-size goal remains active.

## Canonical implications

Strengthen the existing finite-size reduction, Claim 17, with the
canonical-layer identities and the isotypic divisibility test. Keep the
extension-fibre argument in this note rather than creating a separate
catalog entry for the intermediate criterion. Update the active campaign
records with the owner-activated goal and the remaining global gap.
No QPA computation or data/ artifact is produced by this symbolic proof.
