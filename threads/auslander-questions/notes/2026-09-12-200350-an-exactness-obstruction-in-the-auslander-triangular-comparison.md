# An exactness obstruction in the Auslander–triangular comparison

Date: 2026-09-12T20:03:50+09:00
Agent: /root

Status: proved/agent for the conditional transfer and base-change argument;
verified-computationally for the two specified generators over F₂.
AUS-014 remains unresolved, including over algebraically closed fields.

## The question and the functor

For representation-finite A and an additive generator M of mod A, AUS-014
asks whether repdim End_A(M)=repdim T₂(A). The substantive case here is
nonsemisimple A; the known semisimple exception is not a new resolution.
The source is Maurice Auslander, *Representation dimension of Artin algebras*,
Queen Mary College Mathematics Notes (1971), final question (c), PDF 70/70
in the repository's Benson derivative
`references/derived/text/benson-auslander-m-representation-dimension-of-artin-algebras-retyped.txt`.

Put Γ=End_A(M). We use left A-modules, right Γ-modules, and the morphism
category C=Mor(mod A), equivalent to a triangular matrix module category.
For f:X→Y define

    H(f)=coker(Hom_A(M,X) → Hom_A(M,Y)).

The equivalence add M→proj Γ shows that H is full and dense: choose a
projective presentation to lift an object, and lift a map of cokernels
first to the target projective and then to the source projective.
These are additive properties; H is not exact for the ordinary exact
structure of C. For every nonzero X, the componentwise split sequence

    0 → (0→X) → (X --1→ X) → (X→0) → 0

is sent to Hom_A(M,X)→0→0. In particular, componentwise splitting alone
does not fix the problem.

## A sufficient condition for transferring an approximation bound

Let G be a generator-cogenerator of C. Suppose add G contains all three
families (X→0), (0→X), (X --1→ X), for X∈add M. Suppose also that H(G)
is a cogenerator for mod Γ. Then, for every integer d≥2,

    gldim End_C(G)≤d  implies  gldim End_Γ(H(G))≤d.

In particular repdim Γ≤d under these hypotheses. This is a conditional
criterion for a specified G, not a proof of AUS-014.

Proof. Consider a Hom_C(G,−)-exact short exact sequence
0→f₁→f₀→f→0. Maps from (X --1→ X) test its source components; maps
from (0→X) test its target components. Taking X to be the corresponding
last component shows that both component sequences split. Therefore
applying Hom_A(M,−) gives a diagram of two short exact sequences.

Maps from (X→0) into f are precisely maps X→ker f. Exactness under
Hom_C(G,−), with X=M, makes Hom_A(M,ker f₀)→Hom_A(M,ker f)
surjective. The snake lemma now gives a short exact sequence
0→H(f₁)→H(f₀)→H(f)→0. Moreover H(f₀)→H(f) is a right
add H(G)-approximation whenever f₀→f is a right add G-approximation:
fullness lifts a map H(G)→H(f) to G→f, which factors through f₀.

Auslander's approximation criterion supplies Hom_C(G,−)-exact
G-resolutions of length at most d−2. Apply the preceding argument
to each short exact piece. Density supplies every Γ-module this way.
The objects H(0→X)=Hom_A(M,X) show that H(G) is a generator;
it is a cogenerator by hypothesis. The same approximation criterion
then proves the claimed bound. This also covers d=2. ∎

The approximation criterion is recorded, with both orientations, in
Osamu Iyama, *Representation dimension and Solomon zeta function*,
[arXiv:math/0311281v1](https://arxiv.org/abs/math/0311281v1),
`source/arxiv-source.tex`, lines 1104–1108. Its definitions of r and
representation dimension are at lines 1096–1097.

A second source guard matters here. Finite equivalence preserves
|r|=sup_X inf_N gldim End(X⊕N), by Iyama's theorem at lines 1129–1137.
The separate stable-equivalence clause preserves representation dimension.
The first assertion does not give invariance of representation dimension
under H. Conflating these invariants would falsely bypass the conditions above.

## The local Nakayama test

Take R_n=k[t]/(tⁿ), U_i=R_n/(t^i), U₀=0, and
Γ_n=End_Rn(⊕_{i=1}^n U_i). Denote the map U_a→U_b, 1↦t^c, by [a,b,c];
a zero stalk uses c=0. Let H_n be the triangular generator listed in the
[prior AUS-012 proof](2026-09-12-094436-triangular-matrices-over-prime-power-rings-have-representation-dimension-three.md).
That proof gives gldim End(H_n)≤3. The current calculation does not change it.

It contains all stalks, but only [1,1,0] and [n,n,0] among the identities.
Adding the missing identities is therefore a real enlargement of the
approximation problem. There is also a cogenerator issue: the triangular
injectives are (I --1→ I) and (I→0), for injective R_n-modules I,
and H kills both types.

The Γ_n-projectives are P_l=H([0,l,0]). Its injectives are
I_l=H([n,n,l]) for 1≤l<n, together with I_n=P_n.
Indeed, at vertex i the quotient defining H([n,n,l]) has basis

    t^(n−i), …, t^(n−i+min(i,l)−1).

Pair this basis with Hom_Rn(U_l,U_i), whose basis consists of the powers
from max(i−l,0) to i−1, by taking the coefficient of t^(n−1) in
composition U_l→U_i→R_n. The bases pair perfectly and composition
makes the pairing natural. This identifies the module with
D Hom_Rn(U_l,M), the required right Γ_n-injective.

Two natural attempts are consequently

    G⁺_n = H_n ⊕ ⊕_{l=1}^n [l,l,0] ⊕ ⊕_{l=1}^{n−1} [n,n,l],
    K_n  = H(H_n) ⊕ ⊕_{l=1}^{n−1} I_l,

with repeated summands removed. G⁺_n satisfies all the containment
conditions of the transfer criterion, and both displayed modules are
generator-cogenerators in their respective categories.

The exact QPA calculation at n=4, k=F₂ finds

    pd of the End(G⁺₄)-simple at [0,3,0] > 4,
    pd of the End(K₄)-simple at P₃ > 4.

Thus neither generator witnesses the desired bound three, or even four.
This is a failure of these prescribed generators, not a lower bound on
repdim Γ₄. No assertion of infinite projective dimension is made.

The calculation also checks that all summands have endomorphism division
ring F₂. Hence the endomorphism algebras are split, their radicals and
minimal projective resolutions commute with field extension, and these
nonzero resolution terms persist over the algebraic closure of F₂.
Alternatively, finite-dimensional Ext groups commute with field extension,
which preserves and reflects the projective dimension of the specified
module. Also End(G)⊗K≅End(G⊗K). The same obstruction therefore holds
within the owner's algebraically closed field scope. This argument does
not transfer the result to different characteristics.

## Computation and source audit

The [verification record](../../../results/auslander-questions/auslander-triangular-transfer.md)
gives the exact command, presentations, conventions and retained data.
Only the specified two modules over F₂ were checked. The QPA profile
of the repository preflight passed in this session.

The legacy QPA simple-resolution operation has a misleading nontermination
string: it prints the selected summand index, not the resolution cutoff.
The verifier never parses that numeral. In the source-faithful Rust routine
`crates/qpa-gbnp/src/module/approximations.rs`, lines 390–467 in the
adjacent QPA checkout at this audit, parameter length=5 runs three stages.
At stage r, a kernel in add G would terminate with projective dimension
at most r+1. Three nonzero kernels after removing all add G summands
therefore establish pd>4. The raw string and all three dimension vectors
are retained. Earlier all-finite outputs used in AUS-012 are unaffected.
An additional scratch attempt to construct a complete quiver presentation
of End(K₄) was interrupted before returning; it supplies no evidence.

A fresh forward-citation request for the original monograph is retained at
`data/auslander-questions/aus014-transfer/source-citations.json`.
OpenAlex completed its record, returning a title/author match dated 1995;
its edition identity was not certified. Semantic Scholar returned HTTP 429.
This is incomplete literature coverage, not certification that AUS-014
remains open in the current literature. No publication-priority claim is made.

During selection, AUS-049 was excluded: its checked dossier already proves
it over perfect fields using Chang–Tang, arXiv:2607.24466v1. The stale
one-line entry in QUESTIONS.md is corrected to match that dossier.

## Canonical implications

AUS-014 remains unresolved. The current attack establishes an exact
transfer criterion and rules out two explicit generator choices, already
over an algebraically closed field of characteristic two. It does not
resolve another original question and does not complete the pool goal.
The next worthwhile route needs a materially different generator, or a
comparison argument not requiring this enlargement; blindly adding
identities and injectives to H_n is no longer an untested route.
