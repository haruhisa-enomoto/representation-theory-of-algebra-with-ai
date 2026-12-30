# Uniform relative finitistic dimension fails for the Kronecker algebra

Date: 2026-09-07T11:13:56+09:00
Agent: codex

Status: proved/agent (explicit proof); the negative answer is also an immediate corollary of an older literature theorem. No publication-novelty claim or numbered campaign resolution is attached to this correction.

## The exact quantifiers

Auslander–Solberg, *Relative homology and representation theory II: Relative cotilting theory*, Communications in Algebra 21 (1993), 3033–3079, §6, printed pp. 3076–3078 (AUS-F069, PDF pp. 44–46), defines rel.fin.dim A as the supremum of findim_F A over all finite-type subcategories containing the projectives. Here F=F_G consists of short exact sequences which stay exact under Hom_A(G,−), for a finite generator G, and findim_F A is the supremum of finite F-projective dimensions of finite modules. Its relative projectives are add G. These structures have enough relative injectives as well (the source's finite-type construction).

Thus the printed conjecture asks for one finite bound for all G over a fixed A. It is stronger than finiteness for each G separately. The original PDF images at pages 44–46 were checked; the definition and the universal equivalence in Proposition 6.1 occur in the published source, not just in a later summary. The author manuscript dated September 15, 2005 at https://www.math.ntnu.no/~oyvinso/Papers/rel2.pdf retains the uniform definition in its introduction.

## Explicit resolution of prescribed relative length

Let k be any field and let A be the Kronecker path algebra, with arrows 1⇉2. We use left modules and composition-order path products, so that representations have maps from vertex 1 to vertex 2. Write k[z]≤d for polynomials of degree at most d, with k[z]≤−1=0. For m≥0 set

    P_m = (k[z]≤m−1 ⇉ k[z]≤m),     arrows u↦u and u↦zu.

Then P_0 and P_1 are the indecomposable projectives, and

    Hom_A(P_s,P_t) = {multiplication by h(z) : deg h≤t−s}

if t≥s, and is zero otherwise. To check this for s≥1, the arrow equations force the images of 1,z,... at the source to be h,zh,...; the degree bound is exactly t−s. For s=0 there is only the map at vertex 2, giving the same formula. In particular End_A(P_m)=k, so each P_m is indecomposable.

The indecomposable injectives are I_0=(k,0) and I_1=(k²,k), with the two coordinate projections for I_1. Both have zero Hom into every P_m. For I_0 this follows from injectivity of the first arrow in P_m. For I_1 the first arrow equation on the second basis vector forces its image to vanish; the second arrow equation then forces the entire map at vertex 2, and hence the first component, to vanish.

For n≥1 take the finite generator-cogenerator

    G_n = P_0 ⊕ P_1 ⊕ I_0 ⊕ I_1 ⊕ P_2 ⊕ P_4 ⊕ ... ⊕ P_{2n},
    F_n = F_{G_n},              X_n = P_{2n+1}.

For each odd m with 3≤m≤2n+1 there is a short exact sequence

    0 → P_{m−2} → P_{m−1}² → P_m → 0,
          u↦(−zu,u)       (v,w)↦v+zw.

At each vertex the second map is surjective; its kernel consists precisely of the displayed pairs, with the indicated degree bound. The maps commute with both arrows.

This sequence is F_n-exact. There are no maps from the injective summands of G_n to P_m. If P_s is a preprojective summand of G_n and s>m, its Hom is zero. The equality s=m cannot occur, since m≥3 is odd. If s≤m−1, every multiplier of degree at most m−s can be written h=h_0+zh_1 with deg h_0,deg h_1≤m−s−1, and hence factors through P_{m−1}².

Splicing these sequences gives an F_n-projective resolution of X_n of length n, terminating in P_1. Its last preceding term is P_2². Applying Hom_A(−,P_1), and using Hom_A(P_2,P_1)=0 and End_A(P_1)=k, gives

    Ext^n_{F_n}(X_n,P_1) ≅ k.

Consequently pd_{F_n} X_n=n. Every module and relative structure in this construction is finite. Since n is arbitrary,

    sup_G findim_{F_G}(A) = ∞,

although dim_k A=4 and ordinary gl.dim A=1. The negative answer works over every field, including C and F_2, and even if G is required to be a generator-cogenerator. This is an algebraic proof; no finite computation is used to establish the unbounded scope.

## Older stronger result and campaign disposition

Vlastimil Dlab and Claus Michael Ringel, *The global dimension of the endomorphism ring of a generator-cogenerator for a hereditary Artin algebra*, C. R. Math. Rep. Acad. Sci. Canada 30(3) (2008), 89–96, [author-hosted published copy](https://www.math.uni-bielefeld.de/~ringel/opus/dr-cms.pdf), Theorem 1 on p. 89 and Lemma 1 on p. 90, already imply this negative answer. For a hereditary Artin algebra with an infinite τ-orbit, Theorem 1 realizes every finite global dimension d≥3 as gl.dim End_A(G) for a finite generator-cogenerator G. Lemma 1 identifies the corresponding maximal G-resolution dimension as d−2. Therefore for each n≥1 a G exists with relative global dimension, and hence relative finitistic dimension, exactly n.

The local item is `paper:dlab-ringel-generator-cogenerator-global-dimension-2008`; the reusable text is `references/derived/text/dlab-ringel-generator-cogenerator-global-dimension-2008.txt`, PDF pages 1–3. No arXiv source was identified. The source was obtained from the author's site after local-catalog and targeted Benson checks.

A citation check of Auslander–Solberg II by DOI matched the original work in OpenAlex and retrieved all 63 reported citing records. Semantic Scholar returned HTTP 429. The exact command was:

    uv run python tools/reference_citations.py 10.1080/00927879308824718 --json > data/auslander-questions/relative-finitistic/as-ii-citations.json

The output preserves the provider failure; complete OpenAlex pagination is not an exhaustive literature audit. The inspected 2026 Luo–Zhang paper *The finiteness of relative homological dimensions*, Electronic Research Archive 34(7), 4648–4660, DOI 10.3934/era.2026205, supplies conditions for a fixed relative structure and does not supply the missing uniformity.

Because the exact negative answer is already covered by Dlab–Ringel, this selection is recorded as a source correction and is not a numbered campaign allocation/resolution. The next allocation is AUS-043.

## Canonical implications

AUS-032 is refuted. Homological Claim 35 must drop the asserted universal equivalence with Gfindim_all. For the map's notation, the surviving statements are

    Gfindim(A) ⇒ Rfindim(A) ⇒ FDC(A),
    FDC_all ⇔ Rfindim_all.

The latter uses the fixed-structure endomorphism-algebra comparison of Auslander–Solberg Lemma 6.2, with all Artin algebras and both sides allowed. It does not produce a bound independent of G. The printed proof of Proposition 6.1 does not establish its claimed uniform version. The universal assertion Gfindim_all is false; this fact neither refutes nor proves ordinary FDC_all. In particular, no formal disproof of a biconditional with the still-open FDC_all is asserted here. The fixed-algebra implication FDC(A)⇒Gfindim(A) is explicitly refuted by the Kronecker algebra.
