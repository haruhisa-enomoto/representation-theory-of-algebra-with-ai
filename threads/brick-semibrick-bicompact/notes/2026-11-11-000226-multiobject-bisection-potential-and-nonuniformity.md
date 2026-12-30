# Multiobject bisection potential and the uniformity obstruction

Date: 2026-11-11T00:02:26+09:00
Agent: OpenAI Codex
Status: proved/agent route analysis; no new conjecture resolution

This makes explicit the nonuniform termination observation in the rank-two
proof's higher-rank discussion. It does not supply the uniform termination
required for unrestricted Demonet.

## The weighted calculation

Let C_1,...,C_r be rigid two-term complexes satisfying
Hom(C_i,C_j[1])=0 for i<=j. Take positive multiplicities a_i and write

    c_ij=dim Hom(C_j,C_i[1]) for i<j,
    D=sum_(i<j) a_i a_j c_ij.

Suppose an adjacent pair E=C_i,L=C_(i+1) has e=c_(i,i+1)>0.
In an E-finite algebra it satisfies (GR), by the audited versality lemma.
Let Z be its rigid generic extension. If a=a_i>=b=a_(i+1), replace the
weighted pair by (E,a-b),(Z,b), deleting a zero coefficient. The one-sided
vanishings persist, both within the pair and with every outside C_j.
For an outside object, the relevant new reverse Hom dimension is at most
the sum of its former reverse Hom dimensions to E and L, by the exact
Hom sequence of E->Z->L.

For example, an earlier C_j contributes originally

    a_j (a c_(j,i)+b c_(j,i+1)),

whereas afterwards its contribution is at most

    a_j ((a-b)c_(j,i)+b(c_(j,i)+c_(j,i+1))),

which equals the original contribution. The same calculation holds for
a later C_j. The internal contribution drops from ab e to at most
(a-b)b(e-1). Therefore

    D_old-D_new >= b^2 e+(a-b)b >= b^2 e >0.

The case a<=b is symmetric, with min(a,b) in place of b. This proves the
weighted decrease including all external interactions, rather than only
the decrease for the bisected pair.

If a positive reverse Hom exists but none is adjacent, select a nonzero
pair of least index distance. Each object between its endpoints is
compatible with the first endpoint: the corresponding reverse Hom has
smaller index distance, and the forward Hom vanishes by the ordering.
Adjacent compatible swaps move that endpoint until the selected pair is
adjacent, preserving the one-sided order and D. No category-theoretic
mutation is claimed for these swaps; they merely reorder the list.

For positive integral multiplicities, every bisection decreases the
integer D by at least one and decreases sum a_i by min(a,b). Thus there
are at most min(D_initial, (sum of the initial multiplicities)-1)
bisections before all remaining objects are mutually compatible. Zero initial objects or
coefficients may first be discarded. The final compatible sum is rigid
and has the original K_0 class.

This is a constructive fixed-input procedure, not a finite menu uniform
in the input multiplicities. Both displayed bounds depend on those
multiplicities. For real coefficients, the decreases need not have a
positive uniform lower bound; infinite decreasing sequences are not
excluded.

## An actual increase of the unweighted sum

The unweighted sum cannot replace D, even when the ambient algebra is
representation-finite and every required generic-rigidity hypothesis holds.
Take the hereditary Dynkin D_4 quiver with arrows 1->0, 2->0, 3->0,
and left modules in the representation convention in which P_i has
paths starting at i. Put

    E=P_1, F=P_2 direct-sum P_3, L=P_0[1].

Equivalently these objects can be specified by their elementary
representations: P_0 is the sink simple; each P_i has one-dimensional
spaces at i and 0 and its single arrow is identity. All three objects
are rigid. The ordered list (E,F,L) has reverse shifted-Hom dimensions

    dim Hom(F,E[1])=0,
    dim Hom(L,E[1])=1,
    dim Hom(L,F[1])=2.

Its unweighted sum is three. E and F are compatible, so reorder to
(F,E,L) and bisect (E,L). The nonzero differential P_0->P_1 has cokernel
S_1, so Z=S_1 is rigid. For the child list (F,Z,L), the reverse dimensions
are respectively

    dim Hom(Z,F[1])=2,
    dim Hom(L,F[1])=2,
    dim Hom(L,Z[1])=0.

The sum is four. The first equality follows by applying Hom(-,F) to
0->P_0->P_1->S_1->0: Hom(P_1,F)=0 and dim Hom(P_0,F)=2. The last equality
is Hom(P_0,S_1)=0. Thus the increase is an exact Hom calculation inside
a Dynkin algebra, not merely a permissive numerical upper bound.

F is intentionally allowed to be decomposable, as the bisection theorem
allows arbitrary rigid endpoints and produces decomposable endpoints in
its own recursion. If one demands indecomposable initial endpoints,
the analogous A_3 fork with F=P_2 gives equality of the unweighted sums
(two before and two after), already refuting strict decrease.

## Consequence for the current attack

The weighted potential certifies individual runs and the example rules
out induction on the unweighted total reverse shifted-Hom dimension.
The unresolved task is an invariant or finite-state argument independent
of all input multiplicities. The geometric missing-set restrictions in
Claims 166--167 remain valid but do not supply that invariant. No rank-three
or unrestricted conclusion is drawn here.
