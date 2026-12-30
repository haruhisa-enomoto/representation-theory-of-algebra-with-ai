# Radical traces, iterated maps to syzygies and a two-simple classification

Date: 2026-12-13T03:48:03+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let A be split basic and finite-dimensional over an arbitrary field k,
of finite global dimension. We work with right modules. In particular
the Cartan matrix used below has the dimensions of eᵢ A eⱼ as entries,
the same matrix as for the left projective columns.

**Theorem.** Suppose A is connected and has two simples. If one
indecomposable projective is injective with the same top and socle,
then A is the endomorphism algebra of the direct sum of the dual
numbers and their simple module over the dual numbers. Its Cartan
matrix in a suitable order is

    [ 2  1 ]
    [ 1  1 ].

We first prove a trace obstruction that does not require such a
projective-injective. It uses the linear parts of all differentials
of a minimal resolution. Throughout, Ω means a kernel of a projective
cover.

## A trace on a map to a syzygy

Let O be any split local finite-dimensional algebra, J its radical,
and M a finite right module. Fix a minimal projective resolution

    ⋯ → P₂ → P₁ → P₀ → M → 0

with differentials dᵣ:Pᵣ→Pᵣ₋₁ and augmentation π. For a map
f:M→ΩM⊂P₀ consider the trace

    τ(f) = tr(f π) mod J² ∈ J/J².

Here the trace uses the diagonal sum of a free-module matrix,
intrinsic modulo commutators, which lie in J². For any chain lifts
Fᵣ:Pᵣ→Pᵣ₊₁ of f, with

    d₁ F₀=f π,          dᵣ₊₁ Fᵣ = Fᵣ₋₁ dᵣ    (r≥1),

write fᵣ:ΩʳM→Ωʳ⁺¹M for the induced maps, starting with f₀=f.

**Trace lemma.** If τ(f)≠0 then every composite fₙ₋₁⋯f₁f₀ for n≥1
is nonzero, even on tops.

Indeed fix a linear form λ on J/J² not killing τ(f). Write Tᵣ for
the top of Pᵣ, Bᵣ:Tᵣ→Tᵣ₊₁ for the reduction of Fᵣ, and
Dᵣ:Tᵣ→Tᵣ₋₁ for the matrix obtained by applying λ to the entries
of dᵣ modulo J². Minimality gives

    Dᵣ₊₁ Bᵣ = Bᵣ₋₁ Dᵣ    (r≥1),       tr(D₁ B₀)≠0.

Thus tr(Bₙ₋₁ Dₙ) is the same nonzero scalar for every n≥1, by
cyclicity of trace for rectangular matrices. In particular this
endomorphism is not nilpotent. Moving D past B repeatedly gives

    0 ≠ (Bₙ₋₁ Dₙ)ⁿ = Bₙ₋₁⋯ B₀ D₁⋯ Dₙ.

The free covers identify the Bᵣ with the maps on tops, proving the
lemma.

Suppose now O is Frobenius, M indecomposable nonprojective and the
dimensions of its syzygies bounded. Then a nonzero τ(f) implies
ΩM≅M. Indeed all the syzygies are projective-free (a projective
summand would split off the preceding cover by injectivity), and
are indecomposable. Here one can use the stable equivalence Ω with
inverse cokernel of an injective envelope, by comparing the two
short exact sequences up to projective summands. A nonprojective
indecomposable stays indecomposable in the stable category by locality
of its endomorphism ring. Stable isomorphisms of projective-free
indecomposables are actual isomorphisms, since a map factoring through
a projective is in the endomorphism radical.

We recall the bounded-length argument. A composite of 2^l−1
nonisomorphisms between indecomposables of lengths at most l vanishes.
For l=1 this is immediate. Factor every odd-numbered map through its
image, of length at most l−1, and split each image into indecomposables.
Every induced map between successive image summands is a
nonisomorphism. Otherwise its first inclusion and last projection
would respectively be split monic and split epic into and out of the
two indecomposable middle modules. Both would be isomorphisms,
contradicting the nonisomorphism between those middle modules.
Induction on l proves the assertion. Some fᵣ must therefore be an
isomorphism. Undoing Ωʳ in the stable category proves the claim.

## How the crossing modules give the trace

Return to split A with two simples and primitive idempotents e,p
summing to 1. Put

    O=eAe,    X=pAe,    Y=eAp,    D=pAp,    J=rad O.

Then D=k p+X Y, using products as spans, and as f varies the traces
τ(f) of maps X→ΩX span J/J².

For clarity, the radical of A maps to zero in A/[A,A]. One argument
uses the trace of left multiplication by a radical element on the
regular right module. The trace on a finite module is the alternating
sum of diagonal traces on a lift to a finite projective resolution,
modulo commutators. This is independent of the lift by cancellation
on homotopies and cyclicity, and of the resolution by comparison.
It is additive along a preserved short exact sequence by lifting to
the horseshoe resolution with triangular matrices. Thus the radical
filtration gives zero trace, whereas the regular module itself gives
the original element. Passing to A/AeA gives a split local algebra
with radical contained in its commutator subspace, hence in its
radical square. This proves the assertion about D.

Taking diagonal blocks of commutators, any element of J modulo J²
can be written as

    ∑ yᵣ xᵣ mod J²,      ∑ xᵣ yᵣ ∈ [D,D],        xᵣ∈X, yᵣ∈Y.

In fact we may take ∑ xᵣ yᵣ=0. A commutator [x y,x' y'] in D is
a difference of products x·(y x' y') and x'·(y' x y). Their reverse
products are both in J². Such commutators span [D,D]. This is the
[reverse trace of a crossing relation](../../cartan-determinant-counterexample/notes/2026-12-03-011340-crossing-module-lengths-and-stable-bricks-over-frobenius-corners.md).

Lift each xᵣ to a vector wᵣ in the free cover P₀ of X and put

    f(z)=∑ wᵣ (yᵣ z)        for z∈X.

Then π f=0 and the trace of f π is ∑ yᵣ xᵣ modulo commutators,
by rectangular cyclicity again. This gives all the asserted traces.

In particular if O is nonsemisimple Frobenius and X has bounded
syzygy dimensions, X has an indecomposable summand U≅ΩU. Indeed
choose direct sums of minimal resolutions and take a diagonal
component of f with nonzero trace. The trace lemma applies to it,
and projective summands have zero first syzygy. The same statement
holds on the opposite side.

## A matched projective-injective

Assume now eA≅Dₖ(Ae), with Dₖ the k-dual. Thus Sₑ, the simple top of
eA, is its socle. Restricting by e shows O is Frobenius, and
X≅Dₖ(Y) as vector spaces. The algebra O is nonsemisimple. Otherwise
eA has just one occurrence of Sₑ, so must be simple by its top and
socle. Being also injective, this would isolate the vertex.

Write S for the simple top of pA and g for the global dimension.
The embedding Sₑ→eA gives pd Sₑ≤g−1 when g>0, so pd S=g.
Here g≥2 since Sₑ is not projective. In the minimal projective
resolution of S the final term is (pA)^b with b≥1, since a copy of
the injective eA there would split off.

We claim that

    Extⁱ_A(S,pA)=0  (i<g),     dim Extᵍ_A(S,pA)=1.               (1)

All Ext groups from S to eA, including Hom, vanish. Any radical map
between indecomposable projectives induces zero on Ext from S,
since the radical maps pA→pA factor through sums of eA by D=k p+XY.
Let r be the first index with Extʳ(S,pA)≠0. Such an index exists
since Extᵍ(S,pA)≠0, by projecting the last term of the resolution
to a summand and using minimality. We have r>0 since the last term
embeds in the preceding one by a radical map. The long exact sequence
for this embedding gives

    Extʳ⁻¹(S,Ωᵍ⁻¹S) ≅ Extʳ(S,pA)^b.

Continuing down the resolution, using vanishing on projectives in
degrees below r, gives Hom(S,Ωᵍ⁻ʳS) on the left. This is zero for
r<g because a positive syzygy embeds in a projective. Hence r=g,
and Hom(S,S)=k proves (1) and b=1.

The minimal injective resolution of pA therefore has form

    0 → pA → I⁰ → ⋯ → Iᵍ⁻¹ → Dₖ(Ap) → 0,                     (2)

with all Iᵗ sums of eA. Indeed the multiplicities of Dₖ(Ap) are
given by (1), and Dₖ(Ap) is the only nonprojective indecomposable
injective. There can be no eA in the last term, since its projectivity
would split the final epimorphism on that summand.

Restriction to O is fully faithful on projectives. For any right
module M the restriction

    Hom_A(M,eA) → Hom_O(Me,O)

is an isomorphism. This follows by using the same identification
eA≅Dₖ(Ae) before and after restricting. Both sides then identify
naturally with Dₖ(Me). Taking kernels with the first two injective
terms in (2) gives the same statement for target pA. In particular
End_O(X)≅D is local and X is indecomposable.

Restrict (2) to O. It gives an exact sequence from X through g free
terms to Dₖ(Y), the latter as a right O-module. This last module is
X twisted by an automorphism of O. Indeed an isomorphism of right
A-modules eA→Dₖ(Ae) intertwines left multiplication by O with the
natural left O-action on Dₖ(Ae) up to an automorphism, since both
action maps identify O with the respective endomorphism rings.
Restricting on the right by p and dualizing gives the assertion.
Consequently Ωᵍ of a twist of X is X up to projective summands.
Writing a=dim O and b'=dim X, unimodularity gives gcd(a,b')=1.
As a>1, the indecomposable X is nonprojective. Thus the stable
isomorphism is an actual isomorphism. Twists preserve dimensions
and commute with syzygies, so the dimensions are bounded.

The trace lemma now gives X≅ΩX. Hence a divides 2b', and so a=2.
The split local O is the dual numbers and X is its simple module
by indecomposability and nonprojectivity (use the Jordan blocks
of the square-zero generator). Full faithfulness gives
A≅End_O(O⊕X), proving the theorem.

## Canonical implications

The sign is positive under the matched projective-injective hypothesis
in split rank two, without a global dimension bound. The trace test
itself applies at either split local corner and detects a map whose
successive lifts never have zero composite on tops whenever that
corner is nonsemisimple. No such boundedness or classification is
asserted for general corners.
