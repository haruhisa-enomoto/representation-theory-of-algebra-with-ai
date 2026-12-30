# Core proof of finite completion, with the finiteness dependencies isolated

Date: 2026-10-03T02:05:36+09:00
Agent: Codex (Astra, high)
Status: proved/agent; focused constructing-agent core-proof check requested by dot.
Not an independent audit. No example scan or manuscript work.

## Statement

Let k be a field, A a finite-dimensional unital k-algebra, and mod A
the category of finite-dimensional right A-modules. For every M there
is a finite module G such that, for N=M direct-sum G,

    Sol(N)={V <= N : Hom_A(V,N/V)=0},

with its order of ACTUAL submodule inclusion, is a finite lattice and

    q_N: tors A -> Sol(N),  T |-> t_T(N)

is surjective and preserves all set-indexed meets and joins, including
empty families. The fixed M component of q_N(T) is t_T(M).
Each added summand in the construction has length at most length(M).
No representation-finiteness, brick-finiteness, functorial-finiteness,
countability, or bound on the number of modules of a given length is assumed.

This core statement asserts existence of G without requiring brick summands;
it does NOT assert that every finite-dimensional G works. Claim 26's stronger
brick-only version is separated below, so its extra filtration inputs are
not silently used in the short proof. The catalog retains its stated
algebraically closed scope for that full package; the core argument works
over any field under the cited finiteness theorem.

## Inputs

The sole non-elementary representation-theoretic input to the core proof is:

(F) For each finite module X, the set of ACTUAL U <= X satisfying
Hom(U,X/U)=0 is finite.

Precise source: Enomoto, Finiteness and growth of brick chain filtrations,
arXiv:2609.10217v2, Theorem 2.5(2), source label thm:solid-finite/item:solid-finite,
local source/main.tex lines 464--499. Its field and right-module conventions
are at lines 264--278; this part does not assume algebraic closure.
This is the owner's existing theorem, not a new input established here.

The elementary torsion facts used below are also recorded in the same
source, Section 2.1, lines 303--319, Lemma 2.2 and Proposition 2.3,
labels lem:torsion-part-characterization and prop:torsion-parts,
lines 340--395. We prove the needed facts here to avoid a hidden lemma.

A torsion class T is closed under quotients, extensions and finite sums.
The sum of its submodules of X is a finite sum by finite length and is
in T; call it t_T(X). A nonzero map from an object of T to X/t_T(X)
would have a nonzero image in T; its inverse image in X contradicts
maximality of t_T(X). Thus X/t_T(X) lies in T-perp.
Conversely U in T with X/U in T-perp implies U=t_T(X).
In particular torsion parts are solid.

If U is solid, the class left-perp(X/U) is a torsion class containing U.
Hence tors(U) is contained in it, and U=t_(tors U)(X). Thus all solid
submodules occur as actual torsion parts. Finally

    t_T(X direct-sum Y)=t_T(X) direct-sum t_T(Y).

For one inclusion use the T-submodule on the right; for the other,
project the left-hand T-submodule to each summand and use quotient
closure and maximality.

Arbitrary meets of torsion classes are intersections, and

    (join_i T_i)-perp = intersection_i (T_i-perp).

For the nontrivial inclusion, a module Y in the right-hand side has
every T_i contained in the torsion class left-perp(Y), so their join
is also contained there. These formulas include the empty families.
No external lattice theorem is required.

## Finite recursion: exactly what is quotiented out

Work in a skeleton of mod A, choosing the representative of [M] to be M.
Start with M and 0. Whenever X has been included, include representatives
of U and X/U for every U in Sol(X). Ignore the trivial cuts 0 and X
when making new descendants.

For a fixed representative X, (F) gives finitely many ACTUAL cuts,
so it gives finitely many child isomorphism classes. Replacing X by
an isomorphic representative transports its submodules and quotients
bijectively, so this branching rule is well-defined up to isomorphism.
It does not range over all embeddings of all isomorphic copies.

Every nontrivial child has strictly smaller positive composition length.
Induction on length therefore proves that the entire descendant set of
each X is finite: a node has finitely many children and each child's
descendant set is finite by induction. This is the finite-branching step
as well as the termination step, not merely a bounded-length argument.
Let E be the resulting finite set of representatives.

For every X in E and every GLOBAL torsion class T, both t_T(X) and
X/t_T(X) are isomorphic to representatives in E. Indeed t_T(X) is solid
and the recursive rule includes precisely these endpoints. Full closure
under arbitrary submodules and quotients is neither used nor asserted.

Set N to be the direct sum of the nonzero representatives in E.
Then N=M direct-sum G (the zero case is immediate).

## Why the two membership restrictions determine each other

Put R_T={X in E : X in T} and F_T={X in E : X in T-perp}.
Orthogonals in the next display are taken within E:

    R_T = left-perp_E(F_T),     F_T = (R_T)-perp_E.       (1)

Orthogonality gives one inclusion in each equality. If X is not in T,
its nonzero quotient f_T(X) belongs to T-perp and is represented in E.
The quotient map X -> f_T(X), followed by an isomorphism to that
representative, disproves left orthogonality. If Y is not in T-perp,
then t_T(Y) is nonzero, belongs to T and is represented in E; its
inclusion into Y disproves right orthogonality. This also explains why
working up to isomorphism loses none of the witnesses.

For X in E, the actual t_T(X) is the greatest member of

    { U in Sol(X) : the isomorphism class of U belongs to R_T }.   (2)

It is itself a candidate, and every candidate is a T-submodule of X.
Consequently R_T determines all actual parts in the fixed summands.
Conversely the full-summand test t_T(X)=X recovers R_T. Additivity and
(1) give

    q_N(T)=q_N(U) iff R_T=R_U iff F_T=F_U.              (3)

There is no dimension-vector or abstract-isomorphism replacement for
equality of submodules in this formula.

## Arbitrary operations and actual order

Suppose q_N(T_i)=q_N(U_i) for every i. By (3), R_Ti=R_Ui.
Restriction of intersections gives

    R_(meet_i T_i)=intersection_i R_Ti=intersection_i R_Ui.

So the meets have equal observations. By (1) also F_Ti=F_Ui, and
the torsion-pair join identity gives

    F_(join_i T_i)=intersection_i F_Ti=intersection_i F_Ui.

So the joins have equal observations. Thus equality of q_N values is
a congruence for arbitrary operations. Completeness is proved here;
it is not deduced from a finite number of classes.

Furthermore

    q_N(T) <= q_N(U) iff R_T subset R_U.               (4)

For the forward direction test each full X summand; for the reverse
apply (2) in each fixed summand. This inclusion is equivalent to

    R_(T meet U)=R_T,

which is exactly the quotient order. By the solid-cut characterization
above q_N maps ONTO Sol(N). Therefore its induced bijection from the
complete quotient is an order isomorphism to the actual-submodule poset.
This proves the target is a lattice and that q_N preserves all its
intrinsic lattice operations. Those operations are NOT asserted to
be ambient sums or intersections of submodules. The empty operations
give 0 and N.

There are at most 2^|E| different R_T, so the target is finite.
Projection onto the distinguished M summand recovers t_T(M), proving
retention of all the original information.

## Brick-only enhancement: additional input, not part of the core argument

For Claim 26's stronger assertion use the finite set b(X) of brick
isomorphism classes in all brick-chain filtrations of X. Precise inputs:

- Enomoto, arXiv:2609.10217v2, Corollary 2.9, label cor:bcf-finite,
  source/main.tex lines 571--583: b(X) is finite.
- Ringel, Brick chain filtrations, arXiv:2411.18427v4,
  Section 10.4 Proposition (a), source/bricks5.tex 1539--1565:
  restriction of a brick-chain filtration to a direct summand.
- Same source Section 1.3(4), lines 243--249: duality of filtrations.
- Same source Section 11.1(2) and Theorem 11.2, lines 1593--1655:
  complete torsion chains and complete brick chains, and the induced
  unique filtration of a finite module. These are arbitrary complete
  chains, NOT a tau-tilting-finite maximal-chain assertion.

The additional detection lemma is:
T intersect b(X) determines t_T(X), monotonically, and
T-perp intersect b(X) determines it antitonically.
For a solid V <= X choose a complete torsion chain THROUGH tors(V).
The induced filtration has V as a term; its initial brick labels c_V
lie in tors(V) and build V by extensions, hence tors(V)=tors(c_V).
Thus V belongs to T iff all c_V belong to T. The greatest-solid-cut
description proves detection. Duality proves the torsion-free assertion.
The chain-through-the-cut step is essential; arbitrary filtration labels
cannot simply be assumed to generate tors(V).

Close b(M) recursively under B -> b(B). Every genuinely new child has
strictly smaller length: a brick of the same length as B appearing as
a filtration subquotient of B must be B itself. Finite branching follows
from finite b(B), so the closure S is finite. Set N=M plus the sum of S.
Summand restriction gives b(N) subset S. Full and zero tests on the
brick summands, together with the detection lemma, give (3) with S
in place of E; its monotone version gives (4). The same operation and
order argument finishes the stronger theorem, with all added lengths
at most length(M).

This is the most delicate EXTRA input to the catalog formulation.
The core theorem and the following separation/inverse-limit conclusions
do not need it.

## Separation and inverse limits without a hidden finiteness hypothesis

If T differs from U, choose X in their symmetric difference. A completion
containing X distinguishes them by the full-X test. Thus finite complete
quotients separate torsion classes.

One can obtain inverse-limit surjectivity without topology. Use all finite
families E with the endpoint property above in a fixed skeleton, directed
by inclusion; a finite union still has the endpoint property. Restriction
gives bonding complete homomorphisms. Let (c_E) be a compatible tuple of
quotient values. Each nonempty fiber q_E^{-1}(c_E) is a closed interval
[a_E,b_E]: take its meet and join, which remain in the fiber by completeness.
A common refinement shows that any two such fibers intersect, so
a_E <= b_F for all E,F. Hence a=join_E a_E satisfies
a_E <= a <= b_E for every E and realizes the whole tuple.
Separation gives uniqueness. The resulting isomorphism preserves arbitrary
operations coordinatewise.

The usual membership topology supplies the topological formulation:
tors A is closed in the product {0,1}^{iso(mod A)}, since zero-membership,
quotient closure and each short-exact-sequence extension implication are
closed finite-coordinate conditions. Finite sums follow from split exact
sequences. The maps above depend on finitely many coordinates, and every
membership coordinate is recovered by a full-summand test. Thus the
topology is exactly the inverse-limit topology. Tychonoff's compactness
theorem is the only general topology input, and is not needed for the
algebraic inverse-limit proof. Binary lattice operations are continuous;
no continuity assertion for arbitrary-arity operations is intended.

Neither the index set nor the ambient brick set has to be finite or
countable. No assertion that all modules up to a length bound form a
finite set has entered the proof. Complete quotients of a profinite
lattice need not themselves be profinite; the claim is about tors A,
not every complete quotient of it.

## Prior-art assessment and review priority

The orthogonal-restriction mechanism is already present in Treffinger,
Scattering diagrams for Artin algebras, arXiv:2608.04233v1, Section 3:
source/main.tex 729--769 (label thm: torsion pairs of bounded length),
797--804 (cor:sametorsion-free), 842--891 (bounded-length quotient maps),
918--922 (cor:limit1). Those length-restricted quotients can be infinite.
An inverse-limit statement using those quotients alone therefore does not
establish separation by FINITE complete quotients.

Barkley, Extended weak order for the affine symmetric group,
arXiv:2502.05875v1, Section 5, source/main.tex 1921--1955,
already uses cofinite complete congruences and profinite lattice terminology.
This is not new terminology or a new general inverse-limit principle.
Asai--Iyama--Mousavand--Paquette, arXiv:2506.13602v2,
Proposition 5.9, supplies the familiar finite all-bricks evaluation setting
when A is brick-finite; the exact hypothesis comparison is recorded in
the existing trim comparison note.

The checked sources and the focused current search did not identify the
precise arbitrary-A adaptive finite completion as an existing theorem.
That is limited evidence, not a publication-priority claim. The appropriate
framing remains a short corollary of the owner's solid finiteness theorem
plus standard torsion-pair and lattice arguments.

No inconsistency or concealed representation-finiteness hypothesis was
found in the core proof. The point to inspect most closely is that the
recursion applies (F) to EVERY newly added representative and includes BOTH
endpoints of EVERY solid cut. Finiteness of Sol(M) alone, a bound on length,
or one-sided closure would not justify (1). The proof above supplies exactly
that stronger closure. For the brick-only enhancement, inspect the
complete-chain-through-tors(V) detection lemma separately.

No canonical mathematical correction was necessary. Attach this compact
proof to Claim 26 and record the requested focused review checkpoint;
do not upgrade evidence status or restart substitute-generator exploration.


## Subsequent bounded external core review, reported by dot

Recorded: 2026-10-03T02:19:58+09:00.
Provenance: dot's coordination message in source thread
01a0fb68-3d7e-77bc-94f9-d637694680c8, reporting a separate bounded logical
check conducted without repository edits. The review text was relayed by dot;
no additional lead-agent audit was commissioned or repeated.

The reported check found no gap in the CORE proof. It verified Enomoto v2's
arbitrary-field, right-module and actual-solid-submodule hypotheses; finite
endpoint closure; mutual orthogonality; actual-order reflection; arbitrary-family
congruence compatibility; and the inverse-limit argument.

This scope does NOT cover the brick-only strengthening, later counterexamples,
or publication novelty. Claim 26 as a whole is not marked independently audited
because it contains assertions outside this review.

Retain the precise wording: there EXISTS a finite-dimensional G; Sol(N) uses
its intrinsic lattice operations, not ambient sum/intersection. For the
profinite conclusion use a global skeleton and the initial/inverse-limit
topology from the finite discrete quotients. It is a compact Hausdorff
topological lattice for finitary operations; no continuity of arbitrary
infinitary operations is asserted.
