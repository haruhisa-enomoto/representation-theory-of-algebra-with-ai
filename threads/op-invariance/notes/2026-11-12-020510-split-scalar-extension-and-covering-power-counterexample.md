# Split scalar extension and a covering-power counterexample

Date: 2026-11-12T02:05:10+09:00
Agent: Codex /root
Type: proof and certified finite computation

The unrestricted covering-power formula proposed as a possible route after
claim 35 is false. The preprojective algebra of type A4, with the grading
specified below, supplies a counterexample over an algebraically closed field
of characteristic two. Both shores still have equal profiles in this example.
Thus this is not a counterexample to universal OP.

The computation uses GF(2). Section 1 proves the scalar-extension lemma needed
to interpret it over its algebraic closure. That lemma is proved/agent and has
not been independently audited or owner-checked. The finite profiles and split
endomorphism residues are verified-computationally in the stated scope.

## 1. Split scalar extension preserves both closure lattices

Let F be a field and A a finite-dimensional representation-finite F-algebra.
Suppose every indecomposable X has End_A(X)/rad End_A(X) isomorphic to F as an
F-algebra. For any field extension K/F, the following hold:

1. A_K = K tensor_F A is representation-finite.
2. Scalar extension gives a bijection ind A -> ind A_K.
3. Under this bijection, the quotient-closed and submodule-closed subsets
   agree separately, including their ranks.

Here closure always includes finite direct sums and direct summands.

**Proof.** Let M be the sum of one representative of every indecomposable,
and put B=End_A(M). The simple B-modules have projective resolutions of length
at most two: apply Hom_A(M,-) to an almost-split sequence ending at each
nonprojective indecomposable, and use rad P -> P at a projective P.
Consequently gl.dim B <= 2.

The splitting assumption gives B/rad B = F^n. The ideal K tensor_F rad B is
nilpotent, and its quotient in B_K is K^n, so it is exactly rad B_K. The simple
B_K-modules are therefore precisely the scalar extensions of the simple
B-modules. Tensoring their projective resolutions proves gl.dim B_K <= 2.
Moreover B_K = End_(A_K)(M_K), and its semisimple quotient shows that the
summands X_K of M_K remain indecomposable and pairwise nonisomorphic.

The module M_K contains an additive generator of the projectives and of the
injectives: A and D_F A were in add M, and (D_F A)_K is D_K(A_K). For an
arbitrary finite-dimensional A_K-module N choose an injective copresentation
0 -> N -> I0 -> I1. Applying Hom_(A_K)(M_K,-) gives

    0 -> Hom(M_K,N) -> Hom(M_K,I0) -> Hom(M_K,I1).

The last two modules are projective B_K-modules. Thus Hom(M_K,N) is a second
syzygy and is projective because gl.dim B_K <= 2. Since A_K lies in
add M_K, Hom(M_K,-) is fully faithful; explicitly its component
on the regular module recovers a module map, and compatibility with maps
A_K -> M_K determines all other components. A projective Hom(M_K,N) is
represented by an object of add M_K, so full faithfulness gives N in add M_K.
This proves the first two assertions without assuming beforehand that scalar
extension preserves representation finiteness.

For the last assertion, Hom spaces commute with field extension. The trace
in Y of a finite sum of representatives is the image of its evaluation map;
the reject is the kernel of the joint evaluation map to those representatives.
Exact scalar extension preserves these images, kernels, and whether a map is
epic or monic. Hence all collective generation and cogeneration predicates,
and therefore both labelled closure lattices, agree. This proves the lemma.

## 2. The graded algebra and its twofold cover

Use right modules, with paths multiplied in traversal order. On vertices
0,1,2,3 put arrows

    a0: 0 -> 1,  a1: 1 -> 0,
    a2: 1 -> 2,  a3: 2 -> 1,
    a4: 2 -> 3,  a5: 3 -> 2.

The relations are

    a0 a1 = 0,
    a1 a0 = a2 a3,
    a3 a2 = a4 a5,
    a5 a4 = 0.

Assign degrees (0,1,0,1,0,1). Every relation is homogeneous. For period m,
replace vertex v by (v,s), s in Z/m, and lift a degree-d arrow starting at
height s to one ending at s+d. Lift every relation at each starting height.
Call the resulting algebra A_m; A_1 is the preprojective algebra above.

QPA knitting exhausts the AR components with exactly 40 indecomposables for
A_1 and 80 for A_2. Their algebra dimensions are 20 and 40. For each of these
120 indecomposables, QPA computes

    dim End(X) - dim rad End(X) = 1.

The finite-AR-component criterion gives completeness over GF(2), and Section 1
then gives completeness and identical closure predicates over its algebraic
closure. No extrapolation to characteristic zero or to other prime
characteristics is asserted.

The follow-up period-three run also exhausts the AR components, with algebra
dimension 60 and 120 indecomposables, all with residue dimension one.

## 3. Exact discrepancy

Write P_m(q) for either shore's profile in the two computed cases. They agree
coefficientwise on Q and S. The coefficients through degree eight are

    P_1: 1, 4, 12, 30, 66, 126, 223, 360, 546;
    P_2: 1, 8, 40, 156, 516, 1500, 3938, 9488, 21238.

But [q^8] P_1(q)^2 = 21240. Thus P_2 != P_1^2 on both shores. The total
counts provide a second numerical delimiter:

    P_1(1)   = 46,968,
    P_2(1)   = 2,205,451,748,
    P_1(1)^2 = 2,205,993,024.

The period-three profile agrees on the two shores and has total
103,572,946,464,696. Its first three moments also rule out a two-eigenvalue
replacement for the power formula. Newton's identities give

    e2 = (P_1^2 - P_2)/2 = q^8 + higher terms,
    e3 = (P_1^3 - 3 P_1 P_2 + 2 P_3)/6 = q^26 + higher terms.

Both displayed leading terms are exact computations from the full profiles.
Thus any single transfer matrix realizing these three trace moments must
have at least three nonzero eigenvalues, counted with algebraic multiplicity.
This does not determine its full characteristic polynomial or the degree of
the irreducible factor containing its Perron root.

The complete coefficient arrays, Horn premises and split-residue dimensions
are regenerated by `experiments/op-invariance/cyclic_cover_power_probe.py`
and stored in `data/op-invariance/cyclic_cover_power_probe.json`.
The [result manifest](../../../results/op-invariance/cyclic_cover_power_probe.md)
records commands, conventions and expected invariants.

The full profile counter conditions Boolean variables in the Horn formula,
propagates unit clauses, and factors disconnected components. It counts true
variables with weight q and free variables with factor 1+q. A second program,
`experiments/op-invariance/verify_cyclic_cover_power_counterexample.py`,
enumerates all Horn-closed sets through rank eight by adjoining a generator
and taking closure. It obtains the displayed coefficients independently of
that conditioning algorithm. Both counting methods consume the same QPA
trace/reject data; this is not an independent module-engine audit.

## 4. Consequence and remaining scope

A power formula for arbitrary integer-graded representation-finite algebras
cannot finish the campaign: that proposed strengthening is refuted, even over
an algebraically closed field. The earlier nine positive finite tests remain
valid but are insufficient support for that strengthening.

Unrestricted independence from the positive grading fails as well. Replace
the arrow degrees by (2,3,2,3,2,3); the relations are still homogeneous and
the reduction modulo two is unchanged, so the twofold cover is the same
A_2. In contrast the strictly positive grading (2,2,2,2,2,2) gives two
disjoint copies of A_1 modulo two, whose profile is P_1^2. This answers
negatively the broader positive-grading question raised in the pi session's
[route-delimitation note](2026-11-12-020035-power-law-scope-and-coxeter-obstruction.md).
It leaves that note's categorical-companion restriction unresolved.

The grading here has not been identified with the categorical grading of
claim 34, or with a dilation and vertex regrading of it. Therefore this note
does **not** refute the narrower power statement restricted to those exact
companion gradings. Establishing that identification is a separate task.
Likewise it does not contradict claim 35's common dominant factor, which never
asserted that all other eigenvalues vanish. Universal OP remains open; exact
comparison of the remaining transfer factors remains a viable route.

## Canonical implications

- Add the split scalar-extension lemma to the reusable claim catalog.
- Correct the current campaign map: unrestricted covering powers fail;
  distinguish this from the unresolved categorical-grading restriction.
- Preserve claim 35 and the universal OP status unchanged.
