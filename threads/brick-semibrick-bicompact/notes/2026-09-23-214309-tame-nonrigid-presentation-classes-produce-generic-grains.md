# Tame nonrigid presentation classes produce generic grains

Date: 2026-09-23T21:43:09+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be finite-dimensional over an algebraically closed field of arbitrary
characteristic. For an integral projective Grothendieck class gamma, write
P_1(gamma) -> P_0(gamma) for its reduced presentation space, with no common
indecomposable summand in the two projective terms. Call gamma tame when
the generic two-presentation invariant E(gamma,gamma) is zero. Call it
rigid when some presentation is two-term presilting. Tameness tests two
independently general presentations; rigidity tests a presentation against
itself. These conditions are different.

**Theorem.** If A has a tame nonrigid integral class, then A has a generic
grain. If gamma is also generically indecomposable, the grain G can be
chosen with

```text
length_(End_A G) G <= dim_k nu P_1(gamma),                   (1)
```

where nu is the Nakayama functor from finite projectives to finite
injectives. Here a grain is an indecomposable pure-injective G with
Ext^1_A(cogen G,G)=0, and generic means infinite-dimensional and endofinite.

Consequently, for an E-tame algebra A, the following are equivalent:

1. A is not E-finite, or equivalently some integral class is outside its
   support tau-tilting g-vector fan.
2. A admits a generic grain.
3. A admits an infinite-dimensional Sigma-pure-injective grain.
4. A admits an infinite-dimensional grain with no dense chain of
   pp-definable subgroups.

All four conditions imply an infinite semibrick and an infinite family of
bricks of one fixed dimension. The equivalence does not assert that brick
infinitude implies any of conditions 1--4. That implication remains the
full Demonet target in this class.

The earlier fixed-dimension conclusion also needs only tameness of the
individual Euler class: if N is a generic grain, B=A/Ann_A N and its Euler
weight theta satisfies E_B(theta,theta)=0, then the infinite brick family
exists. For basic A its common dimension is at most
(dim_k B)^2 length_(End_A N) N, as before. Global E-tameness of B is a
sufficient condition for this, but is not necessary for the argument.

## The finite family

First assume gamma is generically indecomposable, tame and nonrigid.
Plamondon's correspondence supplies a generically indecomposable,
generically tau-reduced component Z with g-vector gamma. The alternative
of a shifted projective cannot occur because that class would be rigid.
Pfeifer's presentation calculation gives

```text
c_A(Z)>0,             min_(V,W in Z) dim_k Hom_A(V,tau W)=0, (2)
```

where c_A(Z) is the generic number of parameters. The first statement
uses nonrigidity and the second uses tameness of this particular gamma.
Global E-tameness of A is unnecessary here.

Shrink to a nonempty open subset where the modules are indecomposable,
their minimal projective presentations have the prescribed terms, and
dim Hom_A(V,tau V)=c_A(Z)>0. In particular they are not projective.
The pair locus with Hom_A(V,tau W)=0 contains a nonempty open subset
of Z times Z. Intersect it with its transpose. Its two projections contain
a common nonempty open subset U. For V in U the two directional vanishing
conditions therefore hold on a nonempty open subset of the other factor.

Inductively choose V_1,V_2,... in U, at each step also in these open
subsets for the previously chosen modules. Irreducibility makes every
finite intersection nonempty. Thus

```text
Hom_A(V_i,tau V_j)=0                   whenever i!=j.       (3)
```

The V_i are pairwise nonisomorphic: an isomorphism would contradict their
positive self tau-Hom dimension and (3). This construction uses only finite
intersections of open subsets at each step, so it works over countable
algebraically closed fields too. It is the initial construction in
Pfeifer's final lemma, before his passage to stable quotients.

Set X_i=tau V_i. Auslander--Reiten translation bijects finite
indecomposable nonprojectives and noninjectives, so the X_i are nonzero,
indecomposable and pairwise nonisomorphic, with tau^- X_i=V_i. Equation
(3) becomes

```text
Hom_A(tau^- X_i,X_j)=0                 whenever i!=j.       (4)
```

The standard computation of tau from a minimal projective presentation
also gives

```text
X_i = ker(nu P_1(gamma) -> nu P_0(gamma)).                  (5)
```

In particular dim X_i <= dim nu P_1(gamma). A uniform upper bound would
still suffice if one started with presentations containing redundant
projective summands.

## Extracting the grain

Apply Schlegel's bounded-endolength accumulation proposition to
U_0={X_i | i>=1}. Equation (4) satisfies its cofinite tau^- orthogonality
hypothesis: the one exceptional index for a fixed i is i itself. Since
each End_A(X_i) is a finite-dimensional local k-algebra with residue
division algebra k, every simple End_A(X_i)-module has k-dimension one.
Hence

```text
length_(End_A X_i) X_i = dim_k X_i <= dim_k nu P_1(gamma).   (6)
```

The proposition now says that the Ziegler boundary
closure(U_0) minus U_0 is nonempty and tau^- rigid, and that every point
in this boundary is generic with endolength bounded by the right side of
(6). Choose G in the boundary. Infinite tau^- rigidity here is the
finite-image Hom condition, which is equivalent to the grain condition
Ext^1_A(cogen G,G)=0. This proves the theorem and (1).

For a tame nonrigid gamma that is not generically indecomposable, use its
generic canonical decomposition. At least one component is nonrigid:
otherwise the generic summands are rigid and mutually E-orthogonal, so
their sum is rigid. Every component is tame because its diagonal generic
E-invariant is a nonnegative summand of E(gamma,gamma)=0. Apply the
argument above to a nonrigid component. Bound (1) has only been stated
for the generically indecomposable input used in its proof.

## The equivalence under E-tameness

For E-tame A, failure of E-finiteness supplies a tame nonrigid class, so
1 implies 2 by the theorem. The
[endomorphism-length Euler argument](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
proves 2 implies 1 without requiring E-tameness. Every pp subgroup of an
endofinite module is invariant under its endomorphism ring, so its pp
subgroups satisfy the descending chain condition. It is therefore
Sigma-pure-injective, giving 2 implies 3. The
[pp-subgroup extraction argument](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
gives 3 implies 4 implies 2. The infinite-semibrick conclusion follows
from the Euler argument, and the fixed-dimension conclusion under
E-tameness is the
[Pfeifer consequence](2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md).

For the individual-Euler-class refinement, apply Pfeifer's final lemma
directly to the component of theta over B. Nonrigidity gives positive
parameter count and E_B(theta,theta)=0 gives the required cross tau-Hom
vanishing. The stable quotients in his proof have dimensions bounded by
dim P_0(theta). The estimate of that dimension in the linked consequence
uses only the Euler formula, so its bound is unchanged. This proves the
refinement without a global E-tameness hypothesis.

Neither converse is obtained merely by taking a limit of arbitrary
tau-rigid modules. Both (4) and the uniform bound (6) are essential to
the extraction used here. The wild hereditary preprojective boundary
discussed in the Euler note has no generic point and supplies neither
this bounded family nor a contradiction to the theorem.

## Source audit

- Calvin Pfeifer, *Remarks on tau-tilted versions of the second
  Brauer--Thrall Conjecture*, arXiv:2308.09576v1,
  `source/taubrauerthrall.tex`: lines 538--562 for the presentation-to-
  component correspondence; lines 573--594 for generic E and tau-Hom;
  lines 597--656 for positive parameter count outside the g-fan;
  lines 778--823 for the E-tameness equivalence; lines 997--1027 for
  the inductive family (3).
  The proof of the equivalence lemma applies to the chosen class and
  component; a global E-tameness assumption is not needed for (2).
- Kevin Schlegel, *Infinite tau-tilting theory*, arXiv:2606.23297v1,
  `source/preprint.tex`: the proposition and proof at lines 767--783
  give cofinite tau^- orthogonality, the boundary and its endolength
  bound. The grain convention is stated at line 693. The source's bound
  uses Herzog's endolength theorem, not an inference from ordinary
  dimension for an infinite module.
- The canonical-decomposition facts used for the final reduction are
  also the ones invoked in Pfeifer's equivalence lemma, lines 800--808.
  The endofinite/Sigma-pure-injective and pp-lattice implications are
  audited in the linked pp-subgroup note.

## Canonical implications

Claim 139 now has a converse for E-tame algebras: generic-grain existence
is exactly failure of E-finiteness. More generally the construction works
for a single tame nonrigid class over an arbitrary algebra and supplies
the quantitative bound (1). The fixed-dimension conclusion for a generic
grain likewise requires only tameness of its individual Euler class. This
strengthens the connection between finite presentations and large modules
without imposing defined Krull--Gabriel
dimension or conditions on the endomorphism division ring.

It also identifies the present logical limit. In the residual E-finite
case there is no tame nonrigid class from which to start. Obtaining one
from brick infinitude, or obtaining a generic grain directly, is still
unproved. The equivalence is a proof tool and an equivalent-strength
formulation in the E-tame case, not a resolution of any full campaign node.
