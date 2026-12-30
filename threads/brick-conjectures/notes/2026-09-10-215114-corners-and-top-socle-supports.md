# Corners and top–socle support in the finite-size question

Date: 2026-09-10T21:51:14+09:00
Agent: /root
Status: proved/agent; the finite-size semibrick question remains open

Let A be a nonzero basic finite-dimensional algebra over an algebraically
closed field k, with n simple-module classes. Modules are left modules.
Write U(A) for the assertion that the simple modules are its unique
n-element semibrick. The [preceding reduction](2026-09-10-212235-finite-size-semibricks-and-the-brick-discrete-boundary.md)
proves descent to quotients and the open-orbit consequence. Here we prove
descent to corners and a stronger restriction on a minimal counterexample.
The functor arguments themselves work over arbitrary fields.

## The intermediate extension

Choose e to be a sum of primitive vertex idempotents, and put B=eAe.
Let K be the class of A-modules killed by e; these are modules over
A/AeA. Restriction M->eM is exact, with adjoints

    L(X)=Ae tensor_B X,       R(X)=Hom_B(eA,X).

The canonical map L(X)->R(X) restricts to the identity on X. Explicitly,
it takes ae tensor x to the function eb |-> ebae x. Let c(X) be its
image. Then ec(X)=X. As a quotient of L(X), the module c(X) has no
nonzero quotient in K; as a submodule of R(X), it has no nonzero
submodule in K. These assertions also follow directly from adjunction.

Conversely, if M has neither such a submodule nor such a quotient,
the counit L(eM)->M is surjective and the unit M->R(eM) is injective:
their cokernel and kernel respectively are killed by e. Their composite
is the canonical map. Hence M is naturally isomorphic to c(eM).

The functor c is fully faithful. A map between two c-images is determined
by restriction to e, since the image of a map with zero restriction
would be a submodule in K. Every B-map lifts functorially through c,
so restriction induces

    Hom_A(cX,cY) = Hom_B(X,Y).

For finite modules, the essential image consists exactly of modules
whose top and socle have only simple types belonging to e. Indeed,
a nonzero finite module in K has both a simple subobject and a simple
quotient of a deleted type. Each B-simple lifts to the corresponding
A-simple. We do not claim that c is exact.

This standard construction is also described in Pressland–Sauter,
*Special tilting modules for algebras with positive dominant dimension*,
arXiv:1705.03367v3, local
`Special_tilting_modules_for_algebras_of_positive_dominant_dimension.tex`,
lines 1112–1174. That passage treats an arbitrary idempotent of an
arbitrary finite-dimensional algebra; no dominant-dimension hypothesis
is used here. The assertions needed above were also proved directly.

## Semibrick gluing and descent

**Proposition 1.** If S is a semibrick of B and T is a semibrick of
A/AeA, then c(S) union T, with T inflated to A, is an A-semibrick.
In particular U(A) implies U(eAe).

**Proof.** Full faithfulness preserves all Hom spaces within c(S),
and inflation does the same within T. A map from T into c(S) would
have image in K, and a map from c(S) into T would give a quotient
in K. Both are zero. The two collections have no common nonzero
isomorphism class since their e-restrictions differ.

If B has m simple classes, take an m-element semibrick S and let T
be all n-m simples of A/AeA. Under U(A), the resulting n-element
semibrick must be the A-simples. Restriction to e then says that S
was precisely the B-simples. This proves U(B). QED.

For a nonbasic algebra and an arbitrary idempotent, pass to its basic
algebra: the corner is Morita equivalent to the vertex corner indexed
by the indecomposable projective types occurring in Ae. Morita equivalence
preserves semibricks, their cardinalities and simple objects. Thus the
descent assertion holds for arbitrary finite-dimensional A and idempotents.

For a finite semibrick S, let V(S) be the union of all simple types in
the tops and socles of its members, ignoring multiplicities. Under U(A),

    |S| <= |V(S)|,

and equality is possible only when S consists of simple A-modules.
To see this, add all A-simples outside V(S). They are Hom-orthogonal
to every member of S. If |S|>|V(S)|, the enlarged semibrick has more
than n elements, contradicting U(A). If equality holds, it has n
elements, so U(A) forces all of them to be simple. This sharpens the
bound by total composition-factor support for this hypothesis; it is
not a proof that U(A) holds or implies brick-finiteness.

## A counterexample minimal under quotients and corners

**Proposition 2.** If U(A) fails to imply brick-finiteness, there is
a basic connected counterexample C with the following properties:

- Every proper quotient and every proper vertex corner of C is brick-finite.
- C has finitely many bricks of each dimension, and every brick is open.
- All but finitely many bricks are faithful and satisfy
  supp(top M) union supp(soc M) = all simple C-types.
- For every nonsimple brick in the last class, its top and socle supports
  form a partition into two nonempty sets. Two such bricks in a semibrick
  must have the same partition.

**Proof.** Pass to a basic algebra and then choose a counterexample of
least algebra dimension among those obtainable by successive nonzero
quotients and vertex corners. This choice exists since algebra dimensions
are positive integers and decrease at each proper operation. Proposition 1
and the preceding quotient reduction preserve U. A brick-infinite proper
quotient or proper vertex corner would therefore be a smaller
counterexample, which is impossible. Connectedness follows by taking a
brick-infinite component otherwise.

The preceding reduction gives open bricks, brick-discreteness and all but
finitely many bricks faithful, since C is in particular minimal
brick-infinite under quotients. For any proper vertex subset W, take its
idempotent e_W. The bricks whose top and socle supports lie in W are
exactly the c-images of bricks over e_W C e_W, by the intermediate
extension equivalence. There are finitely many of them because that
corner is brick-finite. There are only finitely many proper W, proving
the third assertion after also deleting the finitely many unfaithful bricks.

If a nonsimple brick M had a simple type S in both top and socle, the
composite M->S->M would be a nonzero noninvertible endomorphism.
Thus the two supports are disjoint, and they are nonempty. Together
with their full union this gives the asserted partition.
For two such bricks M,N, different top subsets imply either a type
in top M and soc N or one in top N and soc M. The corresponding
composite through that simple gives a nonzero cross Hom, contradicting
the semibrick condition. QED.

Consequently, some fixed partition supports infinitely many faithful
open bricks of unbounded dimensions in any such C. The argument does
not show that those bricks are pairwise Hom-orthogonal, nor that their
radical square vanishes. In particular it does not reduce the problem
to the already settled radical-square-zero cases. For two-vertex
algebras, the proper corners are local already, so the corner restriction
alone gives no further classification.

## Stable families and generic bricks also lift from a corner

There are two additional useful consequences of the same construction.

If X is a theta-stable B-module, extend theta by zero on the deleted
vertices to obtain an A-weight. For any nonzero proper submodule N of
cX, the vector eN is nonzero and proper in X: otherwise N or cX/N
would be a nonzero module killed by e. Thus theta(eN)<0, proving that
cX is stable for the extended weight. Full faithfulness preserves
nonisomorphism, and

    dim_k X <= dim_k cX <= (dim_k Ae)(dim_k X).

Therefore infinitely many theta-stable B-modules of one dimension give
infinitely many A-modules stable for one weight and one dimension,
by the finite pigeonhole principle. The same dimension argument
without weights lifts ordinary brick continuity.

For arbitrary modules the construction and full-faithfulness proof
still apply. If X is a generic B-brick with division endomorphism ring
D and endolength r, then End_A(cX)=D. The canonical map defining cX
commutes with D, and cX is a quotient of Ae tensor_B X. A k-basis of
Ae gives a D-linear surjection from finitely many copies of X onto
that tensor product. Hence cX has finite D-length, at most
(dim_k Ae)r. It is infinite-dimensional over k since ecX=X. Thus it
is a generic A-brick with the same endomorphism division ring. In
particular commutativity, and finite dimension over the centre, are
preserved. None of these arguments substitutes c for an exact functor.

## Source check and canonical implications

The finite-size source remains Mousavand–Paquette, *Hom-orthogonal
modules and brick-Brauer-Thrall conjectures*, arXiv:2407.20877v2,
`arxiv-source.tex`, lines 227–241. Its hypothesis and the same-day
forward-citation limits are recorded in the preceding note.

The original unfaithful-brick reduction was also consulted:
Mousavand–Paquette, *Minimal (τ-)tilting infinite algebras*,
arXiv:2103.12700v2, extensionless TeX file
`Minimal_tau_tilting_infinite_algebras_Version_2`, lines 712–740.
The current official record still lists v2. Its proof uses varying
annihilator ideals and bounded levels of torsion classes; it does not
supply a new stability assertion used here. The local catalog had missed
the identity because the TeX filename has no extension. Its title and
authors were checked at lines 220–221, manually recorded, and the
selected metadata entry refreshed. The source original was unchanged.

Claim 17 is strengthened with corner descent, the top–socle cardinality
bound and the minimal-counterexample restriction. These are agent proofs,
not owner-checked results or a full resolution. The campaign remains
active with free pivots and all exclusions retained. No new allocation,
resolution, mathematical computation, data file or manuscript edit occurs.
