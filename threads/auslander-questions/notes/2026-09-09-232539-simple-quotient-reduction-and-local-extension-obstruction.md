# Reduction to simple quotients and an obstruction for local extensions

Date: 2026-09-09T23:25:39+09:00
Agent: /root

Status: proved/agent for the extension statements; proved/literature for
the nonsimple-quotient input. AUS-047 remains unresolved.

## Nonsimple quotients are already covered

Let A be an Artin algebra, P indecomposable projective, and U a nonzero
indecomposable direct summand of rad P. The inclusion U→P is irreducible.
If it is left almost split, the sequence with cokernel C=P/U is almost
split and has middle P. Otherwise it is properly irreducible in the
terminology of Auslander–Reiten–Smalø.

Auslander, Reiten and Smalø, *Representation Theory of Artin Algebras*,
Cambridge Studies in Advanced Mathematics 36 (1995), XI Theorems 5.8–5.9,
pp. 396–397, prove that the cokernel of such a properly irreducible
monomorphism has indecomposable almost split middle whenever it is
nonsimple. The exact hypotheses and formulas were visually checked in
the existing derivatives for original PDF pages 406–407. The reusable
text is `references/derived/text/auslander-reiten-smalo-modules-determining-morphisms.ocr.txt`,
lines 1027–1112. This result has full Artin scope and requires no global
bound on middle terms.

Consequently allocation 43 reduces exactly to the following case:

    α(A)≤2, P indecomposable projective, rad P nonzero indecomposable:
    must α(P/rad P)=1?

Indeed P/U is simple exactly when U=rad P. The self-injective case is
already [Claim 16](../CLAIMS.md#16-the-two-middle-quotient-assertion-holds-for-self-injective-algebras).
The textbook's explicit example with decomposable middle at a simple
quotient does not settle the present question: its algebra has an almost
split sequence with three middle summands.

## The simple injective at a new source

Work over a field k with a finite-dimensional split basic algebra A.
Let S be a nonprojective simple injective, let P₀→S be its projective
cover, and let P₁→rad P₀ be a projective cover. Write ν=D Hom_A(−,A)
for the Nakayama equivalence between projectives and injectives. Then

    0→τS→νP₁→νP₀=S→0

is almost split. In particular, α(S) equals the number of indecomposable
summands of P₁, with multiplicity.

To verify this, the definition of DTr gives the displayed kernel.
The map νP₁→S is nonzero because ν is faithful on projectives, and
therefore is surjective. A simple injective vertex has no incoming
arrows, so P₁ has no summand P₀. Thus νP₁ has no summand S, and the
sequence does not split. Auslander–Reiten duality and the stable
translation equivalence give

    D Ext¹_A(S,τS) ≅ overline End_A(τS)
                      ≅ underline End_A(S) ≅ k.

Here the bars mean quotient by maps through injectives and projectives,
respectively. Hence there is only one nonzero extension class up to
scalar, and the displayed nonsplit sequence is the almost split one.

## Local one-point extension obstruction

Let B be a finite-dimensional basic local k-algebra with B/rad B=k
and dim_k B>1. Let N be a finite right B-module with

    r = dim_k(N/N rad B) ≥ 2.

Form the one-point extension A=B[N], with module convention
(V,Y,f:V⊗_k N→Y). Its two indecomposable projectives are
P=(k,N,id) and (0,B). Let S=(k,0,0) be its simple injective at the
new source. Then

    α_A(S)=r,     α(A)≥r+1≥3.

No self-injectivity assumption on B is needed.

**Proof.** The preceding calculation gives α_A(S)=r. The old
indecomposable injective of A is

    I=(Hom_B(N,DB), DB, evaluation).

Its socle is (0,soc DB). Its new-vertex dimension is dim_k N≥r≥2,
so I is neither of the two indecomposable projectives of A.
The subspace Hom_B(N,soc DB) has dimension r. In I/soc I it gives
a submodule S^r: its evaluation maps land in the removed socle.
Since S is injective, this submodule splits. The complementary module
has nonzero old component DB/soc DB. Thus I/soc I has at least r+1
indecomposable summands.

No summand of I/soc I is projective: an epimorphism from the
indecomposable nonprojective I onto such a summand would split.
The standard almost split sequence ending at an indecomposable
nonprojective injective has middle

    J ⊕ τ(I/soc I),

where J is injective. Translation therefore preserves the number of
summands in I/soc I, proving α_A(I)≥r+1. This is the dual of the
projective-source formula used in Auslander–Reiten, *Uniserial functors*
(1980), Lemma 4.4, p. 30; that source page and its formula were checked.
∎

This rules out every noncyclic attached module over a split local base
as a way to obtain a counterexample at the new source. For cyclic N the
new simple already has α=1. It does not settle possible counterexamples
at old vertices of such an extension.

## Effect on the construction work

Disposable tests over F₅ had produced local failures with N of top
length two over the three-generator exterior algebra. The obstruction
above excludes their global hypotheses without any further census.
The larger Ω²-simple attachment calculation was terminated after its
presentation was constructed: it cannot satisfy the required global
bound, and no output from its unfinished almost split calculation is
used as evidence. A redundant injective calculation for a smaller
local attachment was stopped for the same reason.

The next disposable construction uses two old vertices and one top
composition factor at each, so it escapes this particular multiplicity
obstruction. Its global bound has not been proved. Finite tests remain
diagnostic and do not certify a counterexample.

## Canonical implications

Retain AUS-047 as unresolved, now with the simple-quotient reduction
and the local-extension obstruction. Record the latter as a reusable
claim. Allocation 43 and the fresh goal remain active; the number of
union resolutions remains 31.
