# Finite detection and finite variation for bounded bicompact generators

Date: 2026-09-08T10:51:38+09:00
Agent: codex
Status: proved/agent

## Results

Fix a finite-dimensional basic algebra A over an algebraically closed
field k and two dimension vectors m,n. All modules are finite-dimensional
left modules unless stated otherwise. There are integers b,c>=1, depending
on A,m,n, with these properties for every pair (M,N) of dimensions m,n:

1. If a nonzero X satisfies Hom_A(M,X)=Hom_A(X,N)=0, such an X exists
   with total dimension at most b.
2. If nonzero U,V of the same dimension vector satisfy
   Hom_A(U,N)=Hom_A(M,V)=0, such a pair exists with total dimension
   dim U=dim V<=c.
3. Subject to Hom_A(M,N)=0, the first finite test decides whether
   (T(M),F(N)) is a torsion pair. If it is, the second finite test
   detects failure of functorial finiteness.
4. Only finitely many bicompact torsion classes admit generators of
   dimensions m,n. On the bicompact parameter locus, the torsion class
   is locally constant, with open-and-closed fibers.

The bounds b,c can be chosen to work simultaneously over all algebraically
closed extensions of k. The bicompact locus is locally closed in
rep_A(m) times rep_A(n), as is its locus of non-functorially-finite pairs.

Consequently, for every algebraically closed extension K/k, Asai's
conjecture holds for A if and only if it holds for A_K. A counterexample
for A_K can be specialized to a counterexample for A with the same two
generator dimension vectors. This concerns a fixed algebra defined over
k, not arbitrary variation of the algebra or change of characteristic.

No effective values of b or c are obtained. In particular a bounded
module search without a separate proof of its cutoff does not become
a certificate by citing this theorem. None of the four campaign targets
is resolved.

## The common-orthogonal criterion

For any M,N with Hom_A(M,N)=0, one has

    (T(M),F(N)) is a torsion pair
       iff M^perp intersect ^perp N contains no nonzero finite module. (1)

The forward implication is torsion-pair orthogonality. Conversely,
F(N) is contained in M^perp. For X in M^perp, take its torsion sequence
for the torsion pair (^perp N,F(N)). Its torsion submodule lies in
M^perp because this is closed under submodules, and it lies in ^perp N.
The assumed zero intersection makes that submodule zero, so X is in
F(N). Hence F(N)=M^perp, and taking left perpendiculars gives
T(M)=^perp N. This proves (1).

## Open projections

Put P=rep_A(m) times rep_A(n). For each nonzero dimension vector d,
consider the open subset

    E_d={(M,N,X) in P times rep_A(d) :
                Hom_A(M,X)=0=Hom_A(X,N)}.

It is open because each Hom space is the kernel of a matrix of the
module-map equations. Its vanishing is a maximal-rank condition.
The product projection to P is flat and of finite presentation, hence
open. Thus O_d=image(E_d -> P) is open.

All these assertions can be made on the finite-type representation
schemes. The product projection remains open after base change. Its
image also commutes with field extension: a fiber is nonempty precisely
when its base extension is nonempty. Over an algebraically closed field,
a nonempty finite-type fiber has a point over that field. Thus O_d has
exactly the desired existence interpretation over every algebraically
closed extension of k, including at pairs not defined over k.

The union O=union_(d!=0) O_d is an open subset of the Noetherian space P,
so it is quasi-compact. It is therefore the union of finitely many O_d.
Taking b to be the largest total dimension in that finite subcover proves
assertion 1, including the simultaneous base-extension statement.
If O is empty, take b=1.

The same proof applies to

    E'_d={(M,N,U,V) in P times rep_A(d) times rep_A(d) :
                   Hom_A(U,N)=0=Hom_A(M,V)},

with open image Q_d in P. The open union Q=union_(d!=0) Q_d has a
finite subcover, giving assertion 2 and its uniform bound c. If Q is
empty, take c=1.

For the two geometric inputs see the Stacks Project, tags
[01UA](https://stacks.math.columbia.edu/tag/01UA) (flat morphisms locally
of finite presentation are universally open) and
[04ZA](https://stacks.math.columbia.edu/tag/04ZA) (quasi-compactness in a
Noetherian space), checked on 2026-09-08.

## Bicompactness and the non-ff locus

Let

    H_0={(M,N) in P : Hom_A(M,N)=0}.

This is open. By (1) the bicompact locus is

    B=H_0 minus O.                                             (2)

It is closed in H_0, hence locally closed in P. When (M,N) lies in B,
its torsion pair is (^perp N,M^perp). Thus Q detects exactly numerical
overlap of its two halves: there are nonzero U in T(M) and V in F(N)
of the same dimension vector.

Asai's numerical-disjointness theorem says that a bicompact torsion
class is functorially finite if and only if no such overlap exists.
The exact source is *Bicompact torsion classes and conjectures on brick
infinite algebras*, arXiv:2604.04505v1,
`source/bicompact_tors1_arXiv1.tex`, lines 935–1059, theorem
`Thm_bicom_num_dis` and its proof. Therefore the counterexample locus is

    Z=B intersect Q = (H_0 intersect Q) minus O.                (3)

It is locally closed. Equations (2) and (3) involve finitely many
witness dimensions by the preceding section; they commute with
algebraically closed field extension. This proves assertion 3.

## Finitely many torsion classes for fixed generator dimensions

Fix (M,N) in B, and denote its torsion class by T. The relative open
subset of B defined by

    Hom_A(M',N)=0=Hom_A(M,N')                                  (4)

is exactly the set of pairs (M',N') generating T. Indeed the first
vanishing implies T(M') subset ^perp N=T, and the second implies
T subset ^perp N'=T(M'). The converses are torsion-pair orthogonality.

Thus the fibers of the map from B to its represented torsion classes
are open. Their complements are unions of other fibers, so each is also
closed. Since B is Noetherian, it has finitely many irreducible
components. Two disjoint nonempty open subsets cannot both meet the
same irreducible component. Consequently there are only finitely many
fibers, proving assertion 4.

In particular both the functorially finite and non-functorially-finite
loci are open and closed inside B. This relative assertion does not say
that bicompactness, or a counterexample, survives arbitrary perturbation
of the modules in P; B itself can be a proper closed subset of H_0.
Taking the finite union over all m,n of bounded total dimensions gives
the same finiteness conclusion for bounds rather than exact vectors.

## Arbitrary algebraically closed field extensions

Let K/k be algebraically closed. For pairs defined over k, (2) commutes
with extension, so bicompactness is preserved and reflected. Equation
(3), or the numerical-overlap criterion alone, then preserves and
reflects functorial finiteness of a bicompact pair.

Now suppose a counterexample (M_K,N_K) for A_K is not necessarily
defined over k. Fix its dimension vectors m,n and form the locus Z over
k as above. The given pair supplies a K-point of Z_K. Hence Z is
nonempty. As a nonempty locally closed finite-type k-scheme, it has a
k-point (M_0,N_0). By (3) this is a non-functorially-finite bicompact
pair for A, with the same two generator dimension vectors.

This proves fixed-algebra invariance of the truth of Asai's conjecture
under arbitrary algebraically closed extensions. It supplements Claim
82, which handles algebraic extensions of arbitrary base fields. It
does not assert that an algebra with transcendental structure constants
can be replaced by an algebra over the algebraic closure of the prime
field: the algebra was fixed throughout the product-projection proof.

## Canonical implications

A search with bounded generator dimensions has a Noetherian parameter
space, finitely many bicompact torsion classes, and uniform finite
witness dimensions for both the common-orthogonal test and the numerical
obstruction. This makes specialization legitimate once the relevant
loci are established, and excludes a counterexample created solely by
an algebraically closed extension of a fixed algebra.

The outstanding computational issue is to obtain usable certified bounds
or an algebra-specific replacement for them. No stabilization observed
at several successive test dimensions proves that later O_d or Q_d add
nothing. The existence proof above provides no stopping rule for that
enumeration.
