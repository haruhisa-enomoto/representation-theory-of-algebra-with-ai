# Finite-field uniserial symmetry and stable lifts

Date: 2026-09-08T16:04:10+09:00
Agent: codex
Evidence: proved/agent for the deductions and lifting obstruction; proved/literature for the explicitly identified Fuller–Haack–Hullinger statements.
Scope: finite-dimensional algebras over a finite field, finite left modules, and additive stable equivalence modulo projectives.

## Result and problem boundary

Let k=F_q. Among nonsemisimple local uniserial k-algebras, symmetry can
change under additive stable equivalence only at Loewy length two.
It does change there, already for two four-dimensional F_2-algebras.
At Loewy length at least four, additive stable equivalence in this class
even forces isomorphism as k-algebras. The length-three argument below
detects the order of the coefficient-field twist.

For length two there is an explicit half-exact, projective-preserving
module functor inducing the stable equivalence. When the twists differ,
no exact, projective-preserving module functor can induce any stable
equivalence, and the stable categories are not triangle equivalent.

ARS P11, printed p. 412, asks when a self-injective algebra stably
equivalent to a symmetric algebra is itself symmetric. It is a
classification question. These results describe a proper algebra class
and give an obstruction to an unconditional positive assertion; they
do not resolve general P11. The lifting result supplies a distinction
among the alternatives in P7(b).

## Checked source and canonical intake

K. R. Fuller, J. Haack and H. Hullinger, *Stable Equivalence of Uniserial
Rings*, Proceedings of the American Mathematical Society 68(2) (1978),
153–158, DOI 10.1090/S0002-9939-1978-0463231-9,
[JSTOR published scan](https://www.jstor.org/stable/2041761).

The owner supplied references/fuller1978.pdf. Its unchanged bytes are now
filed at:

- PDF: references/items/papers/fuller-haack-hullinger-stable-equivalence-uniserial-1978/original/paper.pdf
- Item metadata: references/items/papers/fuller-haack-hullinger-stable-equivalence-uniserial-1978/item.json
- Text and extraction metadata: references/derived/text/fuller-haack-hullinger-stable-equivalence-uniserial-1978.txt and the adjacent .metadata.json
- Checked page images: references/derived/pages/fuller-haack-hullinger-stable-equivalence-uniserial-1978/paper_pN.png for N=2,3,4,5,6.

The PDF has a JSTOR cover followed by six journal pages: PDF pages 2–7
are printed pages 153–158. The item records the owner-supplied
provenance, exact published version, identifiers, and source hash.
The repository preparation tool extracted all seven pages; the selected
item was refreshed with reference_metadata.py and is returned by the
author/title catalog lookup.

The following statements were checked against the source images.

1. The paper uses finite left modules and additive stable equivalence
   modulo projectives (p. 153). Its local uniserial rings are uniserial
   on both sides.
2. Theorem 1(1), p. 154: stably equivalent local uniserial rings have
   the same Loewy length n, and their quotients modulo J^floor(n/2)
   are isomorphic.
3. Theorem 1(2), p. 154: equal Loewy lengths and isomorphic quotients
   modulo J^(n−1) suffice for stable equivalence.
4. Theorem 4, pp. 155–156: for commutative local uniserial rings,
   equal Loewy lengths and isomorphic quotients modulo J^floor(n/2)
   are necessary and sufficient.
5. The paragraph before Corollary 5 on p. 156 explicitly attributes
   the length-two common-residue-ring result to Auslander–Reiten,
   *Stable equivalence of artin algebras*, Lecture Notes in Mathematics
   353 (1973), the paper's reference [2].
6. Example 6(1), p. 157, distinguishes the length-three complex
   conjugation skew-polynomial ring from the untwisted ring by the
   centers of stable endomorphism rings. Example 6(2) states that
   Z/(p^n) and F_p[x]/(x^n) are stably equivalent exactly for n=1,2,3.

Thus the additive stable equivalence in our length-two construction is
classical. Example 6(2) also directly supplies the stable-equivalence
ingredient of [Claim 7's earlier proof](2026-09-06-232613-stable-equivalence-without-additive-lift.md).
That claim's additive nonlifting argument remains a separately recorded
agent argument. The present length-three method is a finite-field
adaptation of the center method in Example 6(1).

## Normal forms over a finite field

Every nonsemisimple local uniserial k-algebra has the form

    A(σ,n)=K[x;σ]/(x^n),    xa=σ(a)x for a in K,

where K=F_(q^d), n≥2, and σ is a k-automorphism of K.

Here is a proof to make the field scope explicit. The residue division
ring is a finite field K. It has a coefficient-field lift inside A:
lift a primitive generator with separable minimal polynomial f, then
apply z ↦ z−f(z)f'(z)^−1 inside the commutative subalgebra k[z].
The derivative is a unit, and each step squares the ideal containing
f(z), so nilpotence of J makes the process terminate.

The bimodule J/J² is one-dimensional on the left over K. Its right
action is therefore a k-automorphism σ of K. Since K/k is separable,
K⊗_k K^op is semisimple; the surjection J→J/J² splits as a K-bimodule
map. Choose x in this splitting so that xa=σ(a)x exactly.
Nakayama's lemma gives J=Ax. Since A=K+J, iteration gives

    A=K+Kx+⋯+Kx^(n−1).

Each radical layer has left K-dimension one, so this is a direct sum
and the displayed skew-polynomial presentation is an isomorphism.
Conversely these presentations are local uniserial rings on both sides.

For n≥2, an isomorphism between two such rings induces an isomorphism
α of residue fields and an isomorphism of the J/J² bimodules.
Consequently ασ=τα. Once finite residue fields are identified,
all their automorphisms commute, so σ=τ. In particular, a ring
isomorphism of radical-square-zero quotients already determines σ.
This conclusion also applies when the given isomorphism is not
k-linear; the canonical presentations then give a k-linear isomorphism.

## Frobenius property and symmetry

For A=A(σ,n), set

    λ(Σ a_i x^i)=Tr_(K/k)(a_(n−1)).

This is a Frobenius functional. Indeed, if r is the least index of a
nonzero coefficient of an element z, multiplication by b x^(n−1−r)
gives top coefficient a_r σ^r(b). The trace pairing is nondegenerate,
so some b gives λ(z b x^(n−1−r))≠0. Finite dimensionality gives the
required nondegenerate associative pairing. Thus A is self-injective.

Precisely,

    A(σ,n) is symmetric  ⇔  σ^(n−1)=id.

If σ^(n−1)=id, trace invariance shows, for i+j=n−1, that

    Tr(a σ^i(b))=Tr(b σ^j(a)).

The other total degrees contribute zero to λ, so λ(uv)=λ(vu).

If σ^(n−1)≠id, choose a with a−σ^(n−1)(a)≠0. Then

    [a,bx^(n−1)]=b(a−σ^(n−1)(a))x^(n−1).

As b varies these commutators fill the nonzero socle ideal Kx^(n−1).
Every symmetric functional therefore vanishes on that ideal, making
its associative pairing degenerate. No symmetrizing functional exists.

## What additive stable equivalence remembers

The nonprojective indecomposables of A(σ,n) are A/J^i for 1≤i<n;
this standard description is also recorded on p. 153 of the source.
Their stable endomorphism rings are nonzero local rings. Hence their
number n−1, and therefore n, is preserved by stable equivalence.

### Length at least four

By Fuller–Haack–Hullinger Theorem 1(1), a stable equivalence gives
isomorphic quotients modulo J^m, where m=floor(n/2)≥2.
Reducing further modulo the square of the radical recovers the
coefficient field and σ by the bimodule argument above. The complete
normal forms are therefore isomorphic. Symmetry is preserved.

### Length three

Write S=A/J and T=A/J². Both stable endomorphism rings are K.
For T, the ordinary endomorphisms with image in JT are exactly the
maps factoring through A, so passing to stable endomorphisms removes
its radical. Maps involving S factor through a projective only when
they are zero.

Let p:T→S be the quotient, and let i:S→T send 1 to x modulo J².
Each of the two stable Hom spaces between S and T is one-dimensional
over K. The two composites are zero in the stable category:
pi=0 ordinarily, while ip is right multiplication by x on T and
factors through A.

For c in K, let f_c denote right multiplication by c on the appropriate
quotient. Then

    p f_c^T=f_c^S p,
    f_c^T i=i f_(σ(c))^S.

An element central in the stable endomorphism ring of S⊕T must
commute with the two summand idempotents, so is diagonal, with entries
c_S,c_T in K. Commutation with p forces c_S=c_T; commutation with i
then forces σ(c_S)=c_S. Thus

    Z(underline End_A(S⊕T)) ≅ K^σ.

A stable equivalence preserves the isomorphism type of this stable
endomorphism ring, since S⊕T is the sum of all nonprojective
indecomposable types. It also recovers K as the endomorphism ring of
either indecomposable. Consequently it recovers

    ord(σ)=[K:K^σ].

Symmetry in length three is the condition ord(σ) dividing two, so it
is preserved. No classification of all length-three stable
equivalences is required for this implication.

### Length two

An A(σ,2)-module is a finite K-vector space M with a σ-semilinear
operator X satisfying X²=0. Choose a basis v_i of im X, extend it by
w_j to a basis of ker X, and choose u_i with Xu_i=v_i. The resulting
decomposition into pairs (u_i,v_i) and singletons w_j is a module
decomposition into copies of A and S.

Every S→A has image in J, and every A→S kills J. No nonzero map
between sums of S factors through projectives. Hence

    underline mod A(σ,2) ≃ mod K,

k-linearly and independently of σ. This independently reproduces
the length-two instance of Theorem 1(2), with the stronger explicit
k-linearity needed here. Symmetry nevertheless holds exactly when
σ=id. For each d≥2 this gives a symmetric and a nonsymmetric algebra
inside the same additive stable-equivalence class.

Together these three cases prove that symmetry loss within the stated
local uniserial finite-field class is confined exactly to length two.
Both algebras in this conclusion belong to that class; no assertion
about an arbitrary self-injective algebra stably equivalent to one
of them is being made.

## Half-exact lifts and the exact-lifting obstruction

Fix K/k and σ,τ in Aut_k(K), and now take n=2. Define

    H_σ(M)=soc M/JM=ker X/im X,

regarded as a semisimple A(τ,2)-module. This is a k-linear additive
functor, kills projectives, and induces the stable equivalence above.

It is half-exact, meaning exact at the middle term of the image of
every short exact sequence. Indeed, for 0→L→M→N→0, let y in ker X_M
represent a class whose image in H_σ(N) is zero. Its image in N has
the form X_N(z). Lift z to M; then y−X_M(z̃) belongs to L and is killed
by X. Its class maps to the original class of y. This proves exactness
at H_σ(M).

This particular functor is neither left nor right exact: it sends the
nonsplit sequence 0→S→A→S→0 to S→0→S.

For the obstruction to any exact lift, use A→S as the projective cover.
Identify its kernel J=Kx with S by bx↦b. The endomorphism f_c of S
lifts to right multiplication by c on A, whose restriction is

    bx ↦ bxc=bσ(c)x.

Thus, under the stable equivalence with mod K,

    Ω(S)≅S,    Ω(f_c)=f_(σ(c)).

Suppose an additive equivalence F between the stable categories
commutes with Ω up to natural isomorphism. It induces a field
automorphism α on End(S)=K. Naturality of that isomorphism forces

    ασ=τα.

The nonzero scalar giving its component at S cannot alter this
identity because K is commutative. Finite-field automorphisms commute,
so σ=τ. Conversely, equality of twists gives an exact equivalence.

An exact functor preserving projectives commutes with syzygies in
the stable category: apply it to projective presentations and compare
with target projective presentations. Therefore, if σ≠τ, no such
functor can induce any stable equivalence. A triangle equivalence
would also commute with Ω, so is impossible. These nonexistence
statements do not require k-linearity of the proposed functor.

## A four-dimensional F_2 witness

Put K=F_4=F_2[u]/(u²+u+1) and σ(u)=u²=u+1. Set

    A=F_2⟨u,x⟩/(u²+u+1, x², xu−u²x),
    B=F_4[x]/(x²).

Both are connected local self-injective algebras of dimension four
over F_2, and both have stable category mod F_4. The algebra B is
symmetric and A is not: [u,x]=x and the commutators fill its socle.
The displayed half-exact lifts exist in both directions, but no
exact projective-preserving lift of a stable equivalence exists
in either direction.

All evidence here is analytic. No numerical algebra computation or
computational counterexample certificate is used.

## Literature boundary and search provenance

The source's stable-equivalence results predate this campaign. Neither
symmetry nor an exact-versus-half-exact lifting claim is stated in the
six-page paper. The deductions above are recorded as agent proofs
using classical ingredients, without a publication-novelty claim.
The independent length-two argument was developed before the owner
supplied this scan; the length-at-least-four consequence and the
length-three center calculation were developed after reading it.

Zhou–Zimmermann, *Auslander–Reiten conjecture for symmetric algebras
of polynomial growth*, arXiv:1005.1150v1, assumes an algebraically
closed field whenever using representation type (source lines
191–192). Its domestic symmetric closure statement, lines 798–810,
has the representation-infinite context used in its proof at
lines 826–841. Our finite-field representation-finite examples
do not contradict it. The former P11 status row omitted these scope
qualifications and is corrected at this checkpoint.

The earlier targeted citation checks in this continuing session are
preserved in:

- data/auslander-reiten-smalo-book-problems/symmetry-stable-equivalence/ars-citations.json
- data/auslander-reiten-smalo-book-problems/symmetry-stable-equivalence/zhou-zimmermann-citations.json

Their generation commands, from the repository root, were:

~~~bash
uv run python tools/reference_citations.py doi:10.1017/CBO9780511623608 --json > data/auslander-reiten-smalo-book-problems/symmetry-stable-equivalence/ars-citations.json
uv run python tools/reference_citations.py arxiv:1005.1150v1 --json > data/auslander-reiten-smalo-book-problems/symmetry-stable-equivalence/zhou-zimmermann-citations.json
~~~

OpenAlex completed pagination, returning 2502 records for the book
and nine for Zhou–Zimmermann, merged to 2462 and nine works respectively.
Semantic Scholar returned HTTP 429 in both checks, so both combined
reports are incomplete. Relevant titles were screened; the whole
citation corpus was not read. The published Fuller–Haack–Hullinger
source is now checked directly. No exhaustive novelty conclusion follows.

## Canonical implications

- ARS Claim 8 records symmetry preservation at Loewy length at least
  three within the local uniserial finite-field class, together with
  the exact length-two failure.
- ARS Claim 9 records the half-exact lifts and the obstruction to
  exact lifts and triangle equivalences.
- Claim 7 gains the direct 1978 source for its already known stable
  equivalence; its independently recorded nonlifting proof is retained.
- Allocation 38 is partial progress on P11, with a P7(b) consequence.
  The campaign has 38 allocations and 29 resolutions, 16 positive
  and 13 negative. General P11 and the general lifting criteria remain
  unresolved.
