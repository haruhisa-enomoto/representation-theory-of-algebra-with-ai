# Hom-orthogonality does not characterize vertex submodules

Date: 2026-09-28T07:24:52+09:00
Agent: /root
Constructing author: /root/paper_candidates
Status: proved/agent; Fei's recorded Conjecture 4.9 is refuted.
Independent audit, lead proof recheck and owner checking: deferred.

## Exact result and target

For every field k there is a connected basic 15-dimensional k-algebra A,
an indecomposable six-dimensional projective-injective left module P,
and L⊂P with Hom_A(L,P/L)=0 such that dim L is not a vertex of the convex
hull of all submodule dimension vectors of P. The example has four simples.

Over C this refutes Jiarui Fei, *Combinatorics of F-polynomials*,
arXiv:1909.10151v3, Conjecture 4.9, formal label `conj:vertex`, source
`Combinatorics-of-F-polynomials-07-31-21.tex` 825–827. That conjecture
asserts the Hom-vanishing criterion for E-birigid modules: modules both
tau-rigid and tau-inverse-rigid. Every projective-injective module has
these two properties.

The conjecture was already recorded at entry 60 of the ninth-campaign
inventory. Its standing scope is finite-dimensional basic C-algebras,
with relations allowed. The subsequent acyclic-quiver restriction begins
after the conjecture. It has no Jacobian or nondegenerate-potential
hypothesis, and its conclusion does not depend on a scheme/variety
interpretation. This is a distinct statement from Conjecture 4.5 (Claim 211).
The final journal wording remains unverified because the publisher supplied
only metadata/abstract in the earlier source check.

## The construction

Let B be the four-dimensional Kronecker path algebra, with two arrows
u→v. Let N₀ and N₁ have one-dimensional vertex spaces and arrow maps
(1,0) and (1,1), respectively. Put V=N₀⊕N₁ and DV=Hom_k(V,k).
There are no nonzero maps N₀→N₁. Form the triangular algebra

    A = [ k   0   0 ]
        [ V   B   0 ]
        [ k  DV   k ],

where the product DV⊗_B V→k is evaluation. The full author proof gives
all product coordinates and associativity. Let t,s be the top and bottom
idempotents. Then P=Ae_t=(k,V,k) is projective. Multiplication gives a
nondegenerate associative pairing e_sA×Ae_t→k, identifying P with the
injective module D(e_sA).

For every B-submodule U⊂V there is an A-submodule L_U=(0,U,k) of P.
Take L=L_N₀. Directly from the module action,

    Hom_A(L,P/L) = Hom_B(N₀,N₁) = 0.

In vertex order (t,u,v,s), however,

    dim L_0 = (0,0,0,1),
    dim L   = (0,1,1,1),
    dim L_V = (0,2,2,1).

Thus dim L is the midpoint of two distinct submodule dimension vectors,
and cannot be a vertex. The argument works over every field, including
characteristic two, since the midpoint is taken in the real dimension-vector
space. C supplies the exact original field scope.

The [complete frozen constructing proof](../../../results/homological-implications/fei-birigid-vertex/authored-proof.md)
contains the multiplication, basicness, connectedness, injective pairing,
source E-birigidity and Hom calculation. No computation or machine
certificate is a mathematical dependency. Root has preserved this argument
without an independent mathematical review.

## Literature and provenance

The [exact source screen](../../../results/homological-implications/fei-birigid-vertex/source-screen.md)
and [four current follow-up comparisons](../../../results/homological-implications/fei-birigid-vertex/followup-source-screen.md)
found no matching earlier full resolution in their stated coverage.
The immediately preceding campaign's correctly resolved 20-record citation
graph was reused, along with the valid journal-DOI leads. Its wrong-target
OpenAlex journal branch remains rejected. No provider job or new source
fetch was needed for this distinct assertion in the same paper.

A later Fei paper says that the Hom-vanishing converse fails for general
modules, but does not impose E-birigidity in that warning. That statement
alone does not establish a prior resolution of the present conjecture.
No publication-priority or exhaustive-literature claim is made here.

The author proof SHA256 is
`3edee6c145a4f95d0effaf20c07022dc7596f689fbc68aa5b13e42bcba694c81`.
The [manifest](../../../results/homological-implications/fei-birigid-vertex/artifacts.json)
records source provenance and byte-transfer integrity, not independent
mathematical verification.

## Canonical implications

Claim 212 and the settled-conjecture index record the exact new refutation.
It does not subsume Claim 211: the present algebra is not claimed Jacobian,
and uniqueness of a submodule is not the premise used here.
This completes the twenty-fourth campaign. No manuscript was edited.
Independent audits remain deferred. Another campaign requires owner renewal.

The result package retains bounded Atlas and homological selection handoffs.
Those strands produced no further theorem or allocated target. The naive
minimal-wild subdivision route failed; Buan–Hanson was already closed by
Claim 191, and the pure-projective candidate was already proved in-source
for right noetherian rings. No new data/ files were produced; citation data
under `data/homological-implications/fei-one-point/` were reused as inputs.
