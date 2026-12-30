# Focused self-check of finite torsion completion

Date: 2026-10-02T20:21:54+09:00
Agent: Codex (Astra, high)
Status: proved/agent, unchanged; constructing-agent self-check, not an
independent audit or owner check. Publication novelty remains uncertified.
Scope: the finite-completion statement and its consequences only.
No reverse-forcing investigation or manuscript edit.

## Question and precise statement

Can the torsion decompositions visible on one finite module be retained
inside a finite observation which respects both operations of tors A?

Let A be a finite-dimensional algebra over an algebraically closed field,
and all modules be finite-dimensional right A-modules. A torsion class T
is an isomorphism-closed full subcategory closed under quotients, extensions
and finite direct sums. Its right Hom-orthogonal is F=T-perp. The unique
torsion decomposition is 0 -> t_T(X) -> X -> f_T(X) -> 0.

Sol(X) denotes the set of ACTUAL submodules V<=X with Hom(V,X/V)=0,
ordered by inclusion, not a set of abstract isomorphism classes. Each is
t_T(X) for some T, for example T=tors(V). Isomorphic solid submodules
are necessarily equal: if U,V<=X are solid and U is isomorphic to V,
then Hom(V,X/U)=0 gives V<=U, and equal lengths give equality.

**Theorem candidate for discussion (agent proof).** For every M there is a
finite direct sum G of bricks of composition length at most length(M)
such that N=M direct-sum G has finite Sol(N), and

    q_N : tors A -> Sol(N),  T |-> t_T(N)

is a surjective complete lattice homomorphism. Sol(N)'s order is actual
submodule inclusion. Its meet and join mean its intrinsic greatest lower
bound and least upper bound; they are not asserted to be ambient
submodule intersection and sum. Complete means that, for EVERY set-indexed
family, including the empty family,

    q_N(meet_i T_i) = meet_i q_N(T_i),
    q_N(join_i T_i) = join_i q_N(T_i).

The finite quotient is tors A modulo equality of q_N values. In particular
it need not be tors(A/I). Projection to the fixed M summand retains every
distinction originally visible on M.

[The original proof](2026-10-02-200448-finite-completion-of-torsion-observations.md)
establishes the brick-summand refinement. The simpler argument below
establishes the core theorem with arbitrary finite added summands.

## A second proof of the core statement

This uses only finiteness of Sol(X), the standard torsion decomposition,
finite length, and additivity of torsion radicals. It avoids complete
torsion chains and the original finite-brick detection lemma.

Start with the finite family E_0={M,0}, interpreted up to isomorphism.
For each X already present add the isomorphism classes of V and X/V for
every V in Sol(X). Repeat, and choose one representative of each class.

Each node has finitely many children because Sol(X) is finite. Except for
0 and X, all children have strictly smaller positive composition length.
Thus the finitely branching descendant tree has bounded depth, and its
set E of distinct isomorphism classes is finite. This is stronger than
saying that each individual stage is finite; bounded descent rules out an
infinite union of successive finite stages. M=0 is immediate.
By construction t_T(X) and f_T(X) are represented in E for every X in E
and every global torsion class T.

Put N_0=direct-sum_(X in E) X. For T write R_T=T intersect E and
F_T=T-perp intersect E. For a subset R of E, write R-perp_E for the
objects Y in E with Hom(R,Y)=0, and analogously left-perp_E F.

**Both restrictions determine one another:**

    R_T = left-perp_E F_T,    F_T = R_T-perp_E.             (A)

One inclusion is orthogonality. If X is not in T, its nonzero quotient
f_T(X) is in F_T and the quotient map witnesses failure of left
orthogonality. If Y is not in T-perp, its nonzero submodule t_T(Y) is in
R_T and inclusion witnesses failure of right orthogonality.

For each X in E, t_T(X) is the greatest actual V in Sol(X) with
[V] in R_T. Indeed such V is in T, hence maps to zero in f_T(X), while
t_T(X) itself is one of the candidates. Additivity therefore gives

    t_T(N_0)=t_U(N_0) iff R_T=R_U iff F_T=F_U.             (B)

Conversely equality of parts on N_0 detects membership of every X
summand by t_T(X)=X, and detects F membership by t_T(X)=0. These are
equalities in the fixed summands, not just equality of total dimensions.

**Arbitrary operations.** If R_Ti=R_Ui for every i, then
R_(intersection Ti)=intersection_i R_Ti gives meet compatibility.
By (A), F_Ti=F_Ui; the exact identity

    (join_i T_i)-perp = intersection_i (T_i-perp)

gives join compatibility through (B). Thus the kernel is a complete
congruence. No step infers completeness merely from a finite target.
The empty families give 0 and N_0.

**The order.** t_T(N_0)<=t_U(N_0) iff R_T is contained in R_U:
one direction tests full summands and the other uses the greatest-cut
description above. Also R_T contained in R_U iff
R_(T meet U)=R_T, which is exactly the quotient order. Finally every
solid V<=N_0 is t_(tors V)(N_0); hence the quotient is Sol(N_0).

There is also a concrete finite description of this quotient.
Its elements are all pairs (R,F) of subsets of E satisfying
R=left-perp_E F and F=R-perp_E, ordered by inclusion of R.
Every such pair is realized by the global torsion class left-perp F:
its intersection with E is R, and its right orthogonal intersects E
in F. This is the familiar concept lattice of the finite Hom-zero
relation, not a newly coined type of lattice.

## What remains load-bearing in the brick refinement

Let b(X) be the set of brick isomorphism classes appearing in all
brick-chain filtrations of X. The original proof recursively closes
b(M) under B |-> b(B). For C in b(B), C different from B implies
length(C)<length(B). Equal length forces one filtration factor, hence
C is isomorphic to B. The same finite-branching, bounded-depth argument
therefore terminates. Ringel's summand restriction gives b(N) contained
in the finite closed brick set.

The delicate lemma is that membership of b(X) in T detects t_T(X),
and the dual statement detects it from T-perp. For each solid V<=X
one must choose a complete torsion chain THROUGH tors(V). Its initial
labels ending at V generate tors(V). An arbitrary filtration of V
does not justify this assertion. This condition is explicit in the
original proof and has not been dropped.

The essential nonformal input for the core theorem is Enomoto's
finiteness of Sol(X), checked at arXiv:2609.10217v2, source/main.tex
lines 463--499. Its stated scope includes our field assumptions.
The stronger brick formulation additionally uses finite brick labels,
Ringel's direct-summand restriction, duality and complete-chain result.
No failed step was identified. The direct endpoint proof removes the
most delicate lemma from the core claim, but this remains self-check.

## Consequences, with scope and direction guards

Distinct torsion classes are separated by a finite complete quotient:
choose X belonging to one and not the other and complete X. This is
residual finiteness with COMPLETE, not merely binary, homomorphisms.

For the inverse limit, give tors A the membership topology as a subset
of {0,1} indexed by module isomorphism classes. Quotient and extension
closure are finite-coordinate closed implications, so this is compact
Hausdorff. Each constructed finite quotient has clopen fibers. Completing
finite direct sums gives common refinements. Separation gives injectivity
into the inverse limit; surjectivity follows by compactness and the finite
intersection property, or the dense-image argument in the original proof.
Operations are coordinatewise. Only binary lattice operations are claimed
continuous as ordinary topological operations.

For forcing state the direction explicitly: for fixed C the set

    { B : contracting a B-labelled cover forces C-labelled covers }

is finite. DIRRT order simples as maximal elements, so this is their
principal upper set; calling it a downset without specifying the opposite
convention would be misleading. The quotient completing C retains its
C-labelled covers and contracts every cover labelled outside the finite
closed brick set. That proves the stated containment, not the reverse.

The subfactor and length necessary conditions were already implicit in
DIRRT's congruence equiv_B. If B forces C, that congruence contracts C's
cover, which makes B a subfactor of C. Thus length(B)<=length(C) is NOT a
new independent result. The proposed new consequence is FINITENESS of
this set, which a length bound alone does not give.

There is no conflict with the Kronecker algebra's infinite regular family
or its complete Boolean lattice of torsion classes. A fixed finite
completion uses finitely many brick tests; infinitely many such quotients
are needed globally. Bounded-length approximation already sees infinitely
many pairwise Hom-orthogonal regular simples of length two. Nor can one
replace the recursive solid endpoints by ALL subfactors: a Kronecker
projective of dimension (1,2) has infinitely many nonisomorphic regular
simple quotients. Most are not its solid torsion-free quotients.

We do not claim that every complete quotient of a profinite lattice is
profinite. Barkley's warning and DIRRT's abstract lattice counterexample
therefore do not contradict this construction for tors A.

## Primary-literature comparison

All local locators below are relative to references/items/arxiv/.

| Source | Exact comparison |
|---|---|
| Enomoto, *Finiteness and growth of brick chain filtrations*, 2609.10217v2, source/main.tex 463--499 and 571--583 | Supplies finiteness of solid cuts and brick labels. Neither recursive completion nor the finite complete quotients are stated there. This is an application of the owner's own theorem, not a replacement of it. |
| Existing thread Claim 13, note 2026-09-05-120025-finite-brick-tests-and-hrs-equivalence.md; nonlattice example in note 2026-09-03-090503-torsion-part-theory.md, Section 5 | Finite detection and failure of the naive inclusion poset were already known locally. The new step is a finite family closed under its own torsion tests. |
| Ringel, *Brick chain filtrations*, 2411.18427v4, source/bricks5.tex 243--249, 1539--1582, 1593--1655 | Supplies duality, restriction to direct summands and complete-chain realization for the brick refinement. No finite lattice completion statement found. |
| Pavon, *Detecting derived equivalences with the CHZ criterion*, 2509.12983v2, source/2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex 325--368 | Torsion-part interval partitions and torsion-pair operations; an interval partition alone does not establish a lattice congruence. |
| Treffinger, *Scattering diagrams for Artin algebras*, 2608.04233v1, source/main.tex 700--804, 842--891, 918--922 | Length-restricted torsion and torsion-free classes determine each other; length quotients and their inverse limit. The same restriction principle is used here. Those quotients need not be finite; adaptive finite closure is the additional step. |
| Demonet--Iyama--Reading--Reiten--Thomas, *Lattice theory of torsion classes: Beyond tau-tilting theory*, 1711.01785v4, source/arxiv-source.tex 1589--1650 | Brick forcing, congruence equiv_B and the already implicit subfactor necessity. Filtration characterizations in the tau-tilting-finite part do not alone prove finite forcing ancestors for arbitrary A. |
| Barkley, *Extended weak order for the affine symmetric group*, 2502.05875v1, source/main.tex 1921--1955 | Existing terminology: cofinite complete congruences and profinite lattices. Establishes analogous properties for specified weak-order lattices, not a theorem about all finite-dimensional algebra torsion lattices. General quotients need not retain profiniteness. |

The focused comparison found no exact prior finite-completion theorem.
It does NOT establish exhaustive publication novelty. The credible framing
is a potentially useful new corollary/construction from the owner's
finiteness theorem plus standard restriction/orthogonality methods.
It should not be advertised as a new general theory of profinite lattices.

## Small example and reproducible check

For A=k(1->2->3), right interval modules X=[1,2], Y=[2,3] give
M=X direct-sum Y with seven solid cuts. The two socle simples S2,S3
have two incomparable minimal common upper bounds, X direct-sum S3
and S2 direct-sum Y. Thus Sol(M) is not a lattice.

For N=X direct-sum Y direct-sum S1 direct-sum S2 direct-sum S3,
Sol(N) has twelve elements, a complete quotient of the fourteen-element
torsion lattice. Multiplicities of repeated summands can be omitted:
they introduce no new equality tests or order tests.

The existing QPA GF(5) certificate exhausts all six indecomposables and
fourteen torsion classes, checks every trace and all equal-fiber binary
join/meet comparisons. Its hash and reproduction command remain in the
[execution manifest](../../../results/ringel-brick-chain-filtrations/finite_torsion_completion.md).
It is a finite example, not proof of the arbitrary-algebra theorem.

The supplementary host-only verifier reuses that exact hashed Hom matrix
and checks all 32 subsets of the five selected indecomposables. Its finite
Hom-orthogonal concept lattice has exactly twelve elements, precisely the
restrictions of the fourteen global torsion classes. Their equality and
inclusion agree with the previously computed actual torsion traces. It
also checks all 196 binary operation pairs and all 16384 indexed subsets
of the fourteen classes, including empty families. No module operation
is reimplemented and the original QPA certificate is unchanged.

## Assessment and canonical implications

This warrants a short owner discussion rather than shelving: it repairs
a concrete nonlattice observation, has a short proof from an existing
theorem, and produces finite quotients where length truncations can remain
infinite. Lead with the module completion and A3 example. Present the
profinite and forcing consequences as consequences, with the known
terminology and known length bound clearly attributed.

Retain Claim 26 at proved/agent. Add this self-check as evidence without
upgrading it to independent verification. Replace the proposed immediate
reverse-forcing continuation in the ledger by the pending base-statement
and novelty discussion requested by dot. No reverse-forcing computation
has been started. Both manuscripts remain unchanged.
