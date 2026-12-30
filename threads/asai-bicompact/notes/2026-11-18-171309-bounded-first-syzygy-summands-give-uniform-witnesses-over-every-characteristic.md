# Bounded first syzygy summands give uniform finite common orthogonals

Date: 2026-11-18T17:13:09+09:00
Agent: OpenAI Codex
Status: proved/agent using the matrix blow-up theorem. Independent audit and owner check are pending.

Let A be a finite-dimensional algebra over k, with finite test modules M,N. A witness is a nonzero module W satisfying Hom(M,W)=Hom(W,N)=0. Write d=dim A, m=dim M, n=dim N. All dimensions are over the field in use. The first syzygy ΩW is the kernel of a minimal projective cover. The first cosyzygy is the cokernel of an injective envelope.

**Theorem.** Fix b≥d>0. If a nonzero finite geometric witness has all indecomposable summands of ΩW of dimension at most b, then a geometric witness has dimension bounded by an explicit function of d,m,n,b, in every characteristic. For every finite geometric witness, either such a bounded-dimensional witness exists, or the sum of the dimensions of the summands of ΩW of dimension greater than b, counted with multiplicity, is at least ε dim W. Here ε>0 depends only on the same four integers. The dual statement holds for the first cosyzygy. All assertions also hold over an infinite starting field for decompositions defined there. Over a finite starting field the dimension bound for such decompositions has an explicit extension-degree factor.

In particular the uniform bound in the [every-field specialization test](../CLAIMS.md#48-a-uniform-bound-for-faithful-bricks-with-nonzero-second-self-extension-tests-full-asai) is equivalent to a uniform bound on the largest indecomposable first syzygy summand of some witness on each of its nonempty tests. The summand types may vary with the algebra, the point of specialization and the witness. On any sequence of those tests with bounded input dimensions and diverging least witness dimension, both the first syzygy and the first cosyzygy of every witness carry a positive proportion of its dimension on summands above any fixed cutoff.

## Quotients of a fixed module

Fix a finite module P of dimension a>0 and finite nonzero modules K₁,…,Kᵣ. These will be the permitted kernel summands. Set

    E=Ext¹(M,P),      e=dim E,      H=Hom(P,N),      h=dim H,
    h₀=dim Hom(M,P),               hᵢ=dim Hom(M,Kᵢ),     Dᵢ=Hom(Kᵢ,P).

Each f∈Dᵢ gives three linear maps on ordinary vector spaces,

    f:Kᵢ→P,      Ext¹(M,f):Ext¹(M,Kᵢ)→E,      f*:H→Hom(Kᵢ,N).

For L⊆P, J⊆E, U⊆H define three integers

    aᵢ(L)=dim {v∈Kᵢ : fv∈L for every f∈Dᵢ},
    eᵢ(J)=dim {v∈Ext¹(M,Kᵢ) : Ext¹(M,f)v∈J for every f∈Dᵢ},
    cᵢ(U)=dim span{γ f : γ∈U, f∈Dᵢ}.

The inequalities below use geometric subspaces, including the zero and full spaces. Choose nonnegative rational multiplicities xᵢ=pᵢ/q with common positive denominator q. There is a witness in an exact sequence

    0 → ⊕ Kᵢ^(s pᵢ) → P^(s q) → W → 0                                (1)

for some s≥1 precisely under the following conditions:

    Σ xᵢ aᵢ(L) ≤ dim L for every L⊆P,
    Σ xᵢ eᵢ(J) ≤ dim J for every J⊆E,
    Σ xᵢ cᵢ(U) ≥ dim U for every U⊆H,
    Σ xᵢ hᵢ = h₀,                     Σ xᵢ dim Kᵢ < a.                (2)

The criterion applies with any chosen subspaces of allowed maps Dᵢ⊆Hom(Kᵢ,P), if the entries in (1) are required to belong to these subspaces. Over any k the assertion about some s uses base-defined terms and allowed spaces.

Indeed, for a monomorphism j:K→P′ with cokernel W, applying Hom(M,−) gives

    0 → Hom(M,K) → Hom(M,P′) → Hom(M,W) → Ext¹(M,K) → Ext¹(M,P′).

Thus incoming vanishing is equivalent to equality of the first two dimensions and injectivity of the last map. Outgoing vanishing says that Hom(P′,N)→Hom(K,N) is injective. These are the two original Hom conditions.

For a scalar matrix space S⊆Hom(V,V′), some equal amplification is injective precisely when dim S(V₀)≥dim V₀ for every V₀⊆V, where S(V₀) is the span of its images. For a larger codomain, pad by unrelated free columns to square size. A subspace projecting nontrivially to the added columns has full image span. The square full-rank theorem, applied over the algebraic closure, gives an injective substitution of size at most dim V′+1 when the condition holds. Zero domains need size one. [Ivanyos, Qiao and Subrahmanyam, version 6, witness_accepted.tex lines 147–161 and 528–540](https://arxiv.org/abs/1512.03531v6)

For the independent q-by-pᵢ blocks on Kᵢ→P, take the projection spans Vᵢ of any subspace of ⊕Kᵢ^pᵢ over all the coordinates of type i. Its dimension is at most Σ pᵢ dim Vᵢ. Its image span is Lᑫ where L=Σ Dᵢ(Vᵢ). The first inequalities imply q dim L≥Σ pᵢ dim Vᵢ. Conversely, for each L take all the displayed inverse-image spaces defining aᵢ(L) in their respective copies. Their images lie in Lᑫ, giving necessity. The same argument gives the second inequalities using Ext¹(M,−). For the outgoing blocks the source is Hᑫ. If the sum of the projections of a subspace is U⊆H, the image span in the copies of Hom(Kᵢ,N) has dimension Σ pᵢ cᵢ(U), and the subspace has dimension at most q dim U. The subspace Uᑫ yields the converse.

Each of the three conditions therefore yields a nonempty open of full-column matrices at one amplification. Pass to a common multiple of the sizes by direct sums. The three opens then live in the same affine space of allowed entries. Transposition of the copy indices for the outgoing operator still ranges over all substitutions for that operator. The opens intersect over the algebraic closure, and over the original field if it is infinite, since one can multiply three nonzero minors in affine coordinates over k. Finally (2) enforces the Hom equality and the strictly positive quotient dimension. Over a finite field, choose entries in a finite extension and restrict the sequence. Each base-defined term gains the same multiplicity factor. Adjunction and its coinduction dual preserve both Hom vanishings. This proves the criterion.

In particular the endpoint subspaces in the [resolution pencil](2026-11-18-171110-common-second-syzygy-pencils-detect-witnesses-in-overlapping-dimension-cones.md) can also be tested after taking copies. At endpoint i use Kᵢ=coker aᵢ and take for the allowed Kᵢ→P the subspace of maps Q→P that kill aᵢ and lift along the pencil. At the first endpoint require injectivity of the underlying map and outgoing restriction. At the second require injectivity of the underlying and the Ext¹ map and the Hom equality. With one copy of Kᵢ per copy of P in the unamplified shape, these one-sided versions of (2) characterize simultaneous exact endpoints with their respective vanishings after a common amplification. Lift their entries individually and combine the two polynomial sections as in the pencil proof. This gives a finite witness along that pencil whenever the one-sided tests hold and a−dim Kᵢ>0.

## How many kernel types are needed

For a witness of shape (1), some witness with the same P uses at most

    D=a+e+h+1

of the original kernel types. The argument also gives a scalar bound for their multiplicities when dim Kᵢ≤b.

For the given finite list keep the first three systems and the Hom equality of (2), allowing xᵢ to be real and nonnegative. This is a polytope. For each system only finitely many integer rows occur, and L=P implies Σ xᵢ dim Kᵢ≤a. Minimize Σ xᵢ dim Kᵢ and take a vertex of the minimizing face. The stated witness makes the minimum strictly less than a. Restrict all row vectors to the positive support of this vertex.

The tight rows in the three systems span spaces of dimension at most a, e and h, respectively. Here are the details. For an inverse-image system, the spaces defining each coordinate intersect exactly at the intersection of their arguments, and their sum lies in the space for the sum. Their dimensions are supermodular. For an image-span system the dimensions are submodular. With the directions in (2), the nonnegative slack is submodular in each of the three systems. Tight subspaces accordingly form a lattice under sum and intersection. On this lattice the vector of left side coefficients is modular on the positive support, since tightness forces equality in each positive coordinate. Zero is tight, including in the inverse-image systems by the inequality at zero.

Choose a maximal chain of tight spaces starting at zero. The last element contains all tight spaces. For any tight U and successive chain members V⊊V′, the tight space V+(U∩V′) is either V or V′. Modularity then writes the row at U∩V′ minus the row at U∩V as zero or the chain increment from V to V′. Adding along the chain expresses the row at U in the span of its increments. The three chain lengths are bounded by a,e,h. The Hom equality contributes at most one further row. All tight rows together span the coordinate space on the support because the point is a vertex of the original polytope. This proves the bound D. The same tight-lattice argument on two spaces gives the earlier support bound for attachments on a one-point extension. [Chains of tight subspaces](2026-11-18-124715-bounding-old-summand-types-and-source-multiplicities.md#a-vertex-uses-few-old-types)

Suppose every retained type has dimension at most b. We have hᵢ≤mb, dim Hom(Kᵢ,N)≤bn, and dim Ext¹(M,Kᵢ)≤dmb. For the last bound use an epimorphism Aᵐ→M and Hom from its kernel. Set

    F=max(1,a,e,h,h₀,b(1+m+dm+n)),              C=D! Fᴰ,
    S=(Ca+1)(Ce+1)(DCbn+1),                    B=aCS.

Choose a square independent system of tight equations on the support. Every entry including each right side is bounded by F. Cramer's rule gives a single denominator q and nonnegative numerators pᵢ all at most C. For empty support use q=1. The three codomain dimensions for the block tests are at most Ca, Ce and DCbn. Take a common amplification s by multiplying the three separate size bounds. Thus s≤S, and the constructed witness has dimension at most B. Over a finite starting field of size Q₀ and for a base-defined original list, multiply B by the least ℓ≥1 with

    Q₀^ℓ > SC(Db(1+dm)+h).

Indeed the chosen full-column minors in the three systems have total degree at most the sum of their domain dimensions, bounded by the right side. They give a nonzero polynomial over the original field. Such a polynomial has a nonzero value over a field larger than its total degree, by successive univariate specialization. For a merely geometric original witness B is the geometric bound.

## A positive fraction above every cutoff

Take P=A so a=d. For a witness W of dimension w choose a surjection Aʷ→W. Its kernel is ΩW plus a projective summand. Indeed a projective cover lifts to Aʷ, and the map Aʷ→W lifts back to the cover. Their composite on the cover induces the identity over W and is invertible by minimality, giving a splitting and the asserted kernel. Each indecomposable projective has dimension at most d. Thus the sum of the dimensions of the kernel summands greater than b is the corresponding sum for ΩW when b≥d.

Write β for this sum divided by w. For the small types normalize their original multiplicities by w, use a slack variable λ≥0, and consider the following polyhedron. Retain the first two systems of (2), and replace the remaining constraints by

    Σ xᵢ cᵢ(U)+λ dim U ≥ dim U  for all U⊆H,
    h₀−λ ≤ Σ xᵢ hᵢ ≤ h₀,         Σ xᵢ dim Kᵢ ≤ d−1.               (3)

There is a feasible point with λ=max(1,m,n)β. Removing the large types preserves the upper inequalities. Their contribution to an outgoing row is at most nβ and to the Hom equality at most mβ. Every nonzero U has dimension at least one. Before removal the normalized total kernel dimension is precisely d−1. Thus all bounds in (3) hold.

Minimize λ at a vertex. Such a vertex exists since the coordinates x are bounded, there are only finitely many distinct rows and the minimum is attained on a compact face. If the minimum is zero, (2) holds on the small types with positive quotient dimension. Its preceding bound gives a witness through B, with the stated extension-degree factor for a finite starting field. If the minimum is positive, the positive variables including λ number at most

    D′=d+e+h+3.

Indeed at fixed λ the tight outgoing lattice has the same modularity proof, since the term λ dim U is modular. Its augmented row (cᵢ(U),dim U) is therefore spanned by at most h increments. The other two chain bounds persist. The Hom upper and lower rows and the bound d−1 give at most three additional rows. As before, the tight rows span on the positive variables at a vertex. All coefficients and right sides are bounded by F. A positive λ at such a vertex is at least 1/(D′! Fᴰ′) by Cramer's rule. We have proved that absence of a witness through the stated bound implies

    β ≥ ε = 1 / (max(1,m,n) D′! Fᴰ′).

Here e≤d²m, h≤dn and h₀≤dm, so B and ε may be taken uniformly in d,m,n,b. This argument applies to every finite geometric witness and to native witnesses using native summands and the appropriate field-size bound. Apply it to the k-dual modules over the opposite algebra with the incoming and outgoing tests exchanged to obtain the cosyzygy assertion.

## Consequences for the conjecture

In the reduced finite-field test a bound w on the dimension of a witness implies dim ΩW≤dw by its projective presentation. Conversely a bound on all the indecomposable first syzygy summands of one witness yields the dimension bound above after increasing b to d. This proves the asserted equivalence to unrestricted Asai, with the same fixed three input dimensions as in the specialization theorem. The dual criterion follows in the same fields. [The reduced specialization test](2026-11-18-113505-faithful-bricks-in-the-finite-field-test-for-asai.md)

On a split acyclic three-layer algebra with radical cube zero, ΩW embeds in the radical of its projective cover. It is supported on the middle and last layers and is a module over the hereditary quiver between them. Dually the large cosyzygy summands arise on the first two layers. Thus a family violating uniform finite detection must exhibit simultaneous growth on these two specific hereditary restrictions. The argument supplies the lower proportion inside both resolutions. A uniform upper bound on the necessary first syzygy sizes is open.
