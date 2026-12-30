# A counterexample to Wang's Cartan monotonicity conjecture

Date: 2026-09-27T13:50:01+09:00
Agent: /root; mathematical construction and proof by /root/fresh_candidates

Constructing author: `/root/fresh_candidates`, 2026-09-27. Evidence:
`proved/agent`; no independent mathematical audit has been performed. The
argument below works over every field. For the precise standing hypotheses of
the source, take k to be the algebraic closure of F_3.

## Statement and source

Qi Wang, *On τ-tilting finiteness of the Schur algebra*, arXiv:2010.05206v3,
Conjecture 4.13 (`conjecture-cartan`, source lines 1437–1439), proposes:
if A and B have the same quiver, B is τ-tilting finite, and
dim Hom_A(P_i,P_j) ≤ dim Hom_B(P_i,P_j) for every i,j, then
a_s(A) ≤ a_s(B) for 2 ≤ s ≤ the number of vertices. Here a_s counts basic
support τ-tilting modules with s indecomposable summands.

The standing field is algebraically closed of positive characteristic
(source line 73 in the currently fetched source); right modules are used
(line 139). The parent agent has separately supplied the same-day source and
forward-citation eligibility check. That check is literature work, not an
independent audit of the construction.

## The algebras

Let Q be the diamond with arrows

    a: 1 → 2,  b: 2 → 4,  c: 1 → 3,  d: 3 → 4.

Products of paths are in traversal order. Put

    A = kQ/(ab),                 B = kQ/(ab − cd).

Both ideals are admissible, and both algebras are basic, connected, and
nine-dimensional. Their right projective dimension vectors, in vertex order,
are (1,1,1,1), (0,1,0,1), (0,0,1,1), (0,0,0,1). Consequently the Cartan
matrix in Wang's convention c_ij = dim Hom(P_i,P_j) is, for both algebras,

    [1 0 0 0]
    [1 1 0 0]
    [1 0 1 0]
    [1 1 1 1].

We will prove that B is representation-finite and that

    a_3(A) = 18 > 16 = a_3(B).

This disproves Conjecture 4.13 even when the compared Cartan matrices are equal.

## Finiteness of B

Write a finite-dimensional B-module as a commutative diagram with spaces
V_1,V_2,V_3,V_4 and maps a,b,c,d, and let f = b∘a = d∘c.
Choose a complement U of ker f in V_1. The spaces

    U, a(U), c(U), f(U)

form a submodule isomorphic to (rank f) copies of the thin full-square
module: its space at every vertex is k and all arrows act as the identity.
This module is P_1 and also I_4. It is therefore injective, so this submodule
splits off. On the remaining direct summand the common map f has rank zero.

The remaining summand is a module over

    R = kQ/(ab,cd) = kQ/rad(kQ)^2.

For completeness, the separated quiver of R consists of

    1+ → 2−, 1+ → 3−;       2+ → 4−, 3+ → 4−;

and two isolated vertices. The elementary classification of representations
of either three-vertex fork gives the following complete list of non-simple
indecomposable R-modules: the four thin edge modules, the thin module on
{1,2,3} with both outgoing arrows nonzero, and the thin module on {2,3,4}
with both incoming arrows nonzero. Together with the four simples these are
ten modules. One can see this classification directly by choosing a vector
space complement to the radical at each vertex: arrow maps then run from top
spaces to radical spaces, and the two displayed forks separate. The isolated
simple representations and the simple representations within the forks
produce the four simples of R, without repetitions.

It follows that B has precisely these ten indecomposable modules together
with the full-square module P_1 = I_4. All are thin, and their nonzero arrow
maps may be chosen to be 1. This argument is valid over every field. In
particular, B is representation-finite and therefore τ-tilting finite.

## The coefficient a_3

A basic support τ-tilting module with three summands has support of size
three. Fixing its support S identifies it with a basic τ-tilting module over
the quotient by the vertices outside S. Thus a_3 is the sum of the numbers
of basic τ-tilting modules of the four three-vertex quotients.

Those quotients and their counts are:

| Support | Quotient of A | Count | Quotient of B | Count |
|---|---|---:|---|---:|
| {1,2,3} | outgoing fork 1→2, 1→3 | 5 | same | 5 |
| {2,3,4} | incoming fork 2→4, 3→4 | 5 | same | 5 |
| {1,2,4} | line 1→2→4 with its length-two path zero | 3 | same | 3 |
| {1,3,4} | path algebra of 1→3→4 | 5 | line with its length-two path zero | 3 |

The last relation in B is zero after deleting vertex 2 because ab=cd and
ab factors through the deleted vertex. In A, deleting vertex 2 removes the
only defining relation, leaving the path algebra on 1→3→4. The displayed
sums are 18 and 16.

Here are explicit small-module tables establishing the numbers without
requiring a computer or a counting formula. Relabel each quotient by
{1,2,3}. Let S_i be the simple at i, and let M_J denote the thin module on J
whose available arrows are nonzero. A list separated by commas denotes a
direct sum of its three entries. The lists below are the complete lists of
basic τ-tilting modules.

For the path algebra 1→2→3:

    M123, M23, S3
    M123, M23, S2
    M123, M12, S2
    M123, M12, S1
    M123, S1, S3.

For 1→2→3 with the length-two path zero:

    M12, M23, S3
    M12, M23, S2
    M12, S1, S3.

For the outgoing fork 1→2, 1→3:

    S1, M12, M13
    M123, M12, M13
    M123, M12, S2
    M123, M13, S3
    M123, S2, S3.

For the incoming fork 1→3, 2→3:

    M13, M23, S3
    M13, M23, M123
    M13, S1, M123
    M23, S2, M123
    S1, S2, M123.

To check completeness, the indecomposables in the hereditary cases are the
three simples and the three displayed non-simple thin modules; in the
radical-square-zero line they are the three simples and M12,M23. Their
nonzero Auslander–Reiten translates are respectively

| Algebra | Nonzero translates |
|---|---|
| free line | τS1=S2, τS2=S3, τM12=M23 |
| zero-relation line | τS1=S2, τS2=S3 |
| outgoing fork | τS1=M123, τM12=S3, τM13=S2 |
| incoming fork | τS1=M23, τS2=M13, τM123=S3 |

All other indecomposables in these lists are projective and have translate
zero. Substituting these translates into Hom(M,τM)=0 leaves exactly the
triples displayed above. Hom between thin modules is obtained directly from
the commutative arrow squares, so the table and its completeness are
independent of the field.

## Computational supplement

The constructing agent's fixed-witness certificate uses QPA over F_3 with
right modules and traversal-order path multiplication. AR knitting exhausts
at 14 indecomposables for A and 11 for B. The entire coefficient vectors are

    (a_0,...,a_4)(A) = (1,4,10,18,23),
    (a_0,...,a_4)(B) = (1,4,10,16,15).

The proof uses only a_3 and the elementary finiteness argument for B. The
remaining coefficients are supplementary exact F_3 computation, not needed
for the field-independent refutation. The certificate checker reconstructs
the recorded modules, checks that they are pairwise non-isomorphic
indecomposables containing all projectives, checks closure under all
irreducible predecessors and successors, recomputes Hom(M_i,τM_j), and
checks the support τ-tilting combinations. This is author verification of
one fixed witness, not an independent mathematical audit.

Owned program:
`experiments/homological-implications/wang_cartan_tau_tilting_counterexample.py`.

Owned local data:
`data/homological-implications/wang-cartan-tau-tilting-counterexample.json`.


## Exact conjecture and literature screening

The target is Qi Wang, *On tau-tilting finiteness of the Schur algebra*,
arXiv:2010.05206v3, Conjecture 4.13, labelled `conjecture-cartan` in
`references/items/arxiv/2010.05206v3/source/classical-schur-alg-final.tex`,
lines 1437–1439. The preceding paragraph defines the Cartan entries as
`c_ij=dim Hom(P_i,P_j)` and requires the same quiver with admissible ideals.
The number `a_s` counts basic support tau-tilting modules with exactly `s`
indecomposable summands (line 1416). The paper uses finite right modules
(line 139) and assumes an algebraically closed field of characteristic
`p>0` (line 73).

The conjecture says that entrywise `C_A≤C_B`, for algebras on the same
quiver with B tau-tilting finite, implies `a_s(A)≤a_s(B)` for all
`2≤s≤|Q_0|`. It is not restricted to Schur algebras. Taking the field to be
the algebraic closure of F_3 meets the standing field hypothesis.

On 2026-09-27, the local catalogs and settled-conjecture index contained
no matching closure or separate allocation. The forward-citation command

```bash
uv run python tools/reference_citations.py arxiv:2010.05206v3 --json
```

completed both providers: Semantic Scholar retrieved 16 citing records,
OpenAlex 15, with 17 merged bibliographic records. The complete output is
`data/homological-implications/wang-cartan-monotonicity/citations.json`.
The most relevant later works were compared with the exact target:
Aoki–Wang arXiv:2110.02000v2, Wang arXiv:2310.00358v3, and Wang
arXiv:2206.00239v2 address their respective Schur, Borel–Schur, and
two-point classifications, without a resolution of the general Cartan
conjecture. The author's arXiv:2608.00395v1 was also screened; its
conjecture concerns one-point extensions and the second brick–Brauer–Thrall
conjecture. Targeted searches for the exact conjecture number, same-Cartan
support tau-tilting counts, and a Cartan monotonicity counterexample found
no matching settlement. This records the search outcome, not a guarantee
of publication priority or complete literature coverage.

The mathematical construction and proof are due to
`/root/fresh_candidates`. `/root` checked source eligibility and integrated
the records. Independent proof/counterexample audits, lead proof rechecking,
and owner checking have not been performed, as directed by the owner.

## Canonical implications

Wang’s Conjecture 4.13 is refuted at constructing-agent evidence level.
Claim 190 records the counterexample; the sixth September 27 campaign
therefore achieves its goal of one further distinct recorded conjecture
closure. The claim does not rely on a positive answer in any preceding
campaign or on the unsuccessful candidate strands. No manuscript is edited.

The finite computation and reproduction instructions are recorded in
[the computation manifest](../../../results/homological-implications/wang-cartan-tau-tilting-counterexample.md).
The symbolic all-field argument above, not a finite-field computation,
supplies the algebraically closed field scope required by the source.
