# Recognizing extension closure by integer mesh elimination

Date: 2026-09-15T21:41:16+09:00
Agent: /root
Status: proved/agent; implementation verified-computationally on the exact
finite scope in the linked result.

The owner requested a simpler discrete recognition procedure following the
comparison with Iyama's ladder calculus. The result here is an integer
cancellation algorithm on meshes. It avoids rational feasibility solvers,
determinants and enumeration of all signed circuits. It is Fourier–Motzkin
elimination specialized to the mesh-weight criterion, not a new general
τ-ladder theorem or a claim of novelty for elimination itself.

## Input and rules

Let A be a representation-finite Artin algebra. Let V be its finite set of
indecomposables, S the proposed support, and D=V\S. For each actual almost
split sequence 0→τX→E_X→X→0, form

    b_X=e_X+e_(τX)−[E_X].

Only nonprojective X contribute these rows. The input is the ordinary
marked valued AR graph, with actual middle-term multiplicities.

The mesh-weight theorem says that add S is extension-closed iff there is
a positive weight on every vertex of D such that b_X·w≥0, where w is zero
on S. We do not assign or search for any weights. Instead use a finite list
of formal signed integer rows, each with a strict/non-strict marker:

- erase the coordinates in S from each mesh row and mark it non-strict;
- for each vertex v∈D add the unit row e_v and mark it strict.

A marked row c means c·w>0; an unmarked row means c·w≥0. Thus the unit
rows encode positivity. All actual operations below concern integer rows
and their one-bit markers.

To eliminate a surviving vertex v:

1. retain the rows whose v-coordinate is zero;
2. for every pair of rows p e_v+r and −q e_v+s, with p,q positive
   integers, insert q r+p s; mark the new row strict iff at least one
   parent row was strict;
3. discard the old rows whose v-coordinate was nonzero.

Repeat on the remaining vertices. A strict zero row is a contradiction.
After all vertices are eliminated, the absence of a strict zero row is
equivalent to extension closure. Each run has at most |D| elimination
rounds. Intermediate row counts and coefficients can grow substantially;
no polynomial complexity bound is asserted.

The familiar elimination operation and preservation of feasibility are
described, for example, in the
[Carleton lecture notes on Fourier–Motzkin elimination](https://people.math.carleton.ca/~kcheung/math/notes/MATH3801/03/3_2_fourier_motzkin.html),
section "Fourier-Motzkin Elimination Method". The integer cross-multiplication,
strict markers, and certificate interpretation used here are detailed below.
The source is cited for the standard operation, not for a
representation-theoretic assertion.

## Proof of recognition and certificates

Fix the values of all coordinates except v. A row with positive
v-coefficient imposes a lower bound on w_v, and a row with negative
coefficient imposes an upper bound. A simultaneous choice exists iff every
lower bound is at most every upper bound, with strict inequality whenever
either bound is strict. These pairwise conditions are exactly the new
integer rows and the stated marker rule. With only lower or only upper
bounds a sufficiently large positive or negative value satisfies them;
positivity of an uneliminated coordinate is already one of the bounds.
Thus each elimination preserves feasibility of the full strict/non-strict
system projected onto its remaining coordinates.

After eliminating every coordinate, non-strict zero rows are tautologies
and strict zero rows are contradictions. Hence the algorithm is exact.
The rational mesh-weight theorem applies because its strict positive
condition is equivalent to the ≥1 normalization by scaling; conversely
the rational polyhedral systems admit rational witnesses whenever they
admit real ones. Rational numbers occur in this justification, not in the
procedure's arithmetic or output.

To retain failure certificates, let B_D be the matrix with mesh columns
restricted to the original complement D. Every generated row has the form

    c = B_D a + u,    a≥0, u≥0 integral,

where a records the original mesh rows and u the original strict unit
rows. The row is strict exactly when u≠0. Both vectors are maintained by
the same positive integer combinations as c. A strict zero row gives

    B_D a = −u ≤0,    u≠0.

Restore the erased S-coordinates and put z=B a. Its positive support
lies in S. Every negative coordinate outside S is therefore forced into
the extension-and-summand closure of S, by the established mesh implication
theorem. In particular the failure certificate is a checkable combination
of actual meshes, not just a Boolean rejection.

The implementation also stops early if a row has all coefficients
nonpositive and either is nonzero or is strict. Such a row is impossible
on strictly positive remaining coordinates. Here B_D a=c−u≤0 again gives
the same certificate. A nonzero nonnegative row is automatically satisfied
and can be removed, and non-strict zero rows can be removed as well.

## Computing the closure, rather than only recognizing it

Start with S. If recognition accepts, return S. Otherwise add every
outside vertex whose restored certificate coordinate z_v is negative and
restart recognition.

Each addition is forced by the original extension closure, and every
rejection adds at least one vertex. Consequently there are at most
|V\S| strict enlargement stages. At acceptance the result is a closed
support contained in cl(S) and containing S, hence exactly cl(S).

This uses certificates generated for the particular support under study.
It does not construct the whole implication hypergraph in advance.

## Example showing nonlocal extension detection

For 1→2→3, use S₁,S₂,S₃,L=[1,2],P₂=[2,3],P₁=[1,3]. Take
S={S₁,P₂}. Two ambient meshes are

    b₁=S₁+S₂−L,
    b₃=L+P₂−S₂−P₁.

Erasing S leaves S₂−L and L−S₂−P₁. Eliminating S₂ combines these to
−P₁, which is impossible if P₁ is assigned a positive weight. Restoring
the erased coordinates gives

    b₁+b₃=S₁+P₂−P₁.

Thus P₁ is forced. Adding P₁ gives the closed support {S₁,P₂,P₁}.
Individual AR endpoint rules could not start from {S₁,P₂}; elimination
permits the needed cancellation through intermediate vertices.

## Implementation and validation

`lib/finite_ar_reconstruction.py` now provides

    graph.extension_closure_elimination_test(S)
    graph.extension_closure_support(S).

The first returns acceptance, or a nonnegative integer mesh certificate
and its forced outside vertices. The second performs the closure iteration.
Neither calls the existing rational solver. The graph is assumed to be an
actual representation-finite Artin AR graph; these are not realization tests.

The implementation keeps positivity of remaining coordinates implicit.
When eliminating v, each negative row is also paired with the strict unit
row e_v. Nonnegative tautologies are removed. Proportional coefficient
rows are deduplicated using their primitive integer keys; if both strict
and non-strict versions occur, the strict one is retained. The stored
certificate is not divided when its coefficients are not divisible by the
same gcd. The heuristic minimizes the number of generated pairs, breaking
ties by vertex index; correctness is independent of the order.

The [verification result](../../../results/enomoto-questions/finite-ar-mesh-elimination.md)
covers every support in four previously certified AR graphs, 4,240
supports total. Recognition agrees with the preserved ENO-011 results;
each rejection certificate is checked by integer matrix multiplication;
and every closure agrees with intersection of all certified closed
supersets. Targeted tests additionally include a valued B₂ graph, a
semisimple boundary, and the linear A₃ cancellation example.

## Canonical implications

The complete general recognition algorithm now has a smaller operational
description than circuit enumeration: vertex elimination, integer mesh
combinations and strict markers. It also computes closure without
constructing all implications. This is an implementation and presentation
refinement of the existing full-Artin theorem. It does not strengthen the
standing theorem's mathematical scope or establish the previously missing
Iyama-style recursion for arbitrary induced Ext maps.
