# The integer lower triangular matrix of all crossings on one line

Date: 2026-12-29T15:36:20+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Given a finite transverse list of true facet crossings and the interval-operator formula. This uses no curve argument.

Let B be split basic, let r be an integral weight strictly positive on all simples, and suppose that as t increases the line g−t r goes successively through full two-term silting chambers D₀,…,D_m, crossing one relative-interior facet at each distinct value

    s₁<…<s_m.

Assume these chambers and facets cover the line. Write X_i for the stable label of the ith facet and α_i for its primitive ordinary dimension column. Put n_i=rᵀα_i and a_i=α_i/n_i. For 1≤i≤j≤m let L_{ij} denote the corner-dimension matrix of the interval operator algebra on modules with HN slopes among s_i,…,s_j. Put L_{ij}=0 if i>j. In particular L_{1m}=C_B is the Cartan matrix in our conventions. We assume the usual mixed formula

    E(v,u)=−vᵀ L_{ij} u         for u∈D_{i−1}, v∈D_j.

The formula for adjacent chambers, and the analogous one for a single chamber interpreted as zero, are included.

## Matrix and reconstruction

There is an integer lower triangular m-by-m matrix H=(h_{pq}) with

    L_{ij}=Σ_{i≤q≤p≤j} h_{pq} α_p α_qᵀ.                         (1)

The diagonal h_{ii} is the dimension of the basic local algebra of the semistable category at that facet. In particular h_{ii}≥1. Every contiguous block of H therefore gives a nonnegative matrix after substitution of the dimension columns.

For the proof fix p≥q. The second difference

    L_{qp}−L_{q+1,p}−L_{q,p−1}+L_{q+1,p−1}

has image in the line through α_p, by continuity of E across the pth facet in its first argument, and transpose image in the line through α_q by the analogous statement for its second argument. In this application continuity follows already from the common direct sums on a face and bilinearity inside each chamber pair. For terms on the diagonal one just uses zero inside a single chamber. Primitivity gives the integer h_{pq}. Telescoping proves (1). For a single crossing the interval is the semistable category at that facet. Its projective generator is a repeated single indecomposable projective and the interval evaluation functor at each old vertex is a sum of copies of the corresponding exact vertex functor on the local algebra. The number of copies is the dimension at that vertex of the unique simple. The corner formula gives the assertion on the diagonal.

Writing z_+=max(z,0), for any a≤b this yields

    E(g−b r,g−a r)
      = Σ_{p≥q} h_{pq} n_p n_q (b−s_p)_+ (s_q−a)_+.                (2)

Full matrix substitution recovers every two-chamber bilinear form, not only this scalar function.

## HN factors and finite boundary supports

Let M(a) be the cokernel of the open presentation at g−a r, normalized by division by a common denominator for rational weights. Similarly let N(b) be the kernel of its Nakayama map at g−b r. The HN dimensions below use r-length and the same normalization. The ordinary HN slope-s_p factor of M(a) has r-length

    n_p Σ_{q≤p} h_{pq} n_q (s_q−a)_+.                             (3)

Dually the slope-s_q factor of N(b) has r-length

    n_q Σ_{p≥q} h_{pq} n_p (b−s_p)_+.                             (4)

Indeed the maximum over quotients of M(a) of the opposite (g−b r)-weight is the sum over its HN factors of r-length times (b−s_p)_+. This follows from the HN truncation and ordinary sign tests, and the open-presentation formula identifies this maximum with E. Comparing derivative jumps in b gives (3). The dual argument with submodules of N(b) gives (4).

More generally define two boundary columns

    β_p = Σ_{q≤p} h_{pq} α_q,                 γ_q = Σ_{p≥q} h_{pq} α_p.

Both are coordinatewise nonnegative. The kth entry of β_p is the composition length in the slope-s_p semistable category of the corresponding HN factor of B e_k. The kth entry of γ_q is the analogous length in D(e_k B). To see the first, take u arbitrary strictly positive integral in D₀ and evaluate E(g−b r,u) by the quotient formula for ⊕(B e_k)^{u_k}. The derivative jump at b=s_p is n_p β_pᵀ u by (1), giving the claim for each entry. Apply the dual argument in the last chamber for γ_q. Consequently

    C_B=Σ_p α_p β_pᵀ=Σ_q γ_q α_qᵀ.

If |X_p| exceeds the largest ordinary length of the original indecomposable projectives, β_p=0. Dually if it exceeds the largest injective length, γ_p=0. For a label above both thresholds this gives simultaneous integral relations

    h_{pp}α_p = −Σ_{q<p} h_{pq}α_q = −Σ_{j>p} h_{jp} α_j.

In either sum nonzero entries of both signs are necessary. For example pairing the first relation with g−s_p r gives a zero combination of the strictly negative numbers (s_q−s_p)n_q. The HN formulas (3),(4) also require nonnegativity for every partial hinge sum. These conclusions do not bound the lengths of the interior labels.
