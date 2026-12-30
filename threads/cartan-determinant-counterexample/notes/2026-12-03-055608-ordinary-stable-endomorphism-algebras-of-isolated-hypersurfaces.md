# Ordinary stable endomorphism algebras over isolated hypersurfaces

Date: 2026-12-03T05:56:08+09:00
Agent: /root/wild
Status: proved/agent without independent audit. The finite-global-dimension cases below have positive determinant.

Use a complete equicharacteristic local isolated hypersurface R with coefficient field k equal to the residue field. Its stable MCM category is Hom-finite over k and Krull–Schmidt; free summands go to zero. Its suspension Σ satisfies Σ²≅id by the two-periodic matrix factorization resolution. If d=dim R, its Serre functor is Σ^(d−1) by Auslander–Reiten duality for isolated Gorenstein singularities (Iyama, arXiv:0803.2841v2, local source iyama.tex lines 1630–1637). The ordinary algebra studied here is the stable *degree-zero* endomorphism ring E of any finite direct sum of indecomposable MCM modules. The unstabilized endomorphism ring of a generator containing R includes R as a corner and is infinite-dimensional over k when d>0. The full ungraded 2-periodic dg endomorphism construction interpreted as a Z-graded algebra also has nonzero cohomology repeating in arbitrarily high degrees for every nonzero object. Neither is an ordinary finite-dimensional substitute for E.

## Odd dimension and shift-closed families

When d is odd the Serre functor is the identity, giving a bimodule isomorphism D E≅E by naturality of its pairings at the chosen object. Thus E is symmetric. Finite global dimension forces semisimplicity: a finite projective resolution over a selfinjective algebra splits at its last injection and shortens, so all modules of finite projective dimension are projective. This covers every collection at an isolated curve hypersurface, not just additive generators or finite CM type, in every characteristic under the stated duality assumptions. The normalized Cartan determinant is then one. When d is even, Serre is Σ. Whenever the chosen additive category is Σ-closed its stable endomorphism algebra is selfinjective by the same duality, which permutes the indecomposable projectives and injectives. Thus full additive generators in finite CM type give only the semisimple case at finite global dimension.

## All partial generators in even-dimensional finite CM type

When d is even and R has finite CM type, the raw stable Hom matrix H of its full nonfree basic collection is positive semidefinite over the real numbers. Consequently every finite partial stable endomorphism algebra has nonnegative Cartan determinant, irrespective of global dimension. No ADE or standardness classification is needed, and division residues are allowed.

Index the nonfree indecomposables by i, put d_i=dim_k Δ_i for the residue division algebra of each, and L=diag(d_i). Write P for the permutation of these objects induced by Σ. The AR translation τ=Serre Σ^(−1) is the identity. For the ordinary AR sequence at X_j let D_ij be the multiplicity of X_i in its middle term, keeping only nonfree summands. The stable AR triangles therefore have form X_j→E_j→X_j→ΣX_j. Applying stable Hom(X_i,−) gives

    H(2I−D) = L(I+P).

Indeed there are two terminal rank contributions to the three-term Euler sum. At Hom(X_i,X_j) the cokernel of the middle map is the quotient by the radical, of dimension d_i at i=j and zero otherwise. At the initial Hom(X_i,X_j) the kernel is the image of the shifted connecting map from Hom(X_i,Σ^(-1)X_j), again of dimension d_i exactly at X_i≅Σ^(-1)X_j by shifting the AR triangle. The shift is an involution, so the permutation convention is immaterial. Free middle summands disappear in the stable triangle.

The minimal right almost split map to X_j and the minimal left almost split map out of X_i identify the space of irreducibles X_i→X_j as having k-dimension d_i D_ij=d_j D_ji. Thus LD is symmetric. The shift commutes with the stable adjacency D and preserves L. Choose positive Hilbert–Samuel multiplicities m_i for all modules X_i, relative to the maximal ideal; for d=0 use ordinary lengths. Their additivity in the MCM exact sequences gives Dᵀm≤2m, strictly at every vertex with a free summand in its middle term.

Every connected component of the stable undirected adjacency graph has such a vertex. To see this take the endomorphism algebra U of the full *ordinary* additive generator R⊕⊕X_i. It is module-finite over the complete local base. Some power of rad U lies in mU, since U/mU is Artinian and mU lies in rad U. Thus radical powers are separated by Krull intersection. For each X_i, Hom(R,X_i)≠0. The associated radical filtration then supplies a directed path of irreducible module maps in the full finite CM category from R to X_i: a nonzero associated graded class is represented by a sum of products of classes in rad U/rad²U, taking the intermediate primitive idempotents. The last segment after the last occurrence of R gives an irreducible R→X_j in the same stable graph component. The irreducible arrows between nonfree objects coincide before and after stabilization since factorizations through free objects there already lie in the categorical radical square. An irreducible R→X_j requires a free summand in the ordinary AR middle term.

Perron–Frobenius now gives spectral radius <2 on each component of D, by its positive subinvariant vector and strict inequality somewhere (multiply by its positive Perron vector on the other side to see strictness). Since LD is symmetric, L(2I−D) is positive definite by symmetrization with L^(1/2). In particular L(2I−D)^(-1) is symmetric positive definite, being L[L(2I−D)]^(-1)L. It commutes with P. The displayed identity for H therefore writes it as the product of this matrix with the positive semidefinite symmetric I+P. The commuting product is symmetric positive semidefinite. Its sole nullspace is the −1 eigenspace of P. For a selected subset of the full set, this also means the principal Gram block is singular exactly when both members of some distinct shift pair occur: extend a vector by zeros and use the full nullspace. (This last criterion concerns the basic subset, not a module with repetitions.) Dividing rows or columns by positive division-residue dimensions to get the normalized Cartan preserves the sign.

More generally whenever an exact scalar extension identifies the selected stable modules with direct sums in one of these split models and commutes with stable Hom, the raw ground matrix is V H Vᵀ for a nonnegative multiplicity matrix V. It is therefore positive semidefinite, even without a separability condition on the multiplicities. For an ordinary flat finite coefficient-field extension of a finite-presentation local model, Hom base change and base change of the maps factoring through finite free modules give the required stable-Hom compatibility directly. This statement makes no unconditional assertion about completion and indecomposable classification under arbitrary base changes.

## Explicit finite models for the split A-series

For R₀=k[t]/(t^m) let S_a=R₀/(t^a), 1≤a≤m−1, and q_a=min(a,m−a). The stable Hom from S_a to S_b has monomial basis given by a generator image t^v with max(0,b−a)≤v<min(b,m−a). The omitted larger exponents are exactly the maps factoring through R₀. Thus the stable Hom dimensions are min(q_a,q_b); this is a positive Gram kernel. The following finite-global-dimension classification of all partial stable endomorphism algebras holds over every field:

    A nonempty choice is finite-global-dimension iff its lengths are
    1,2,…,s or m−s,…,m−1 with 1≤s≤floor(m/2).

In fact a repeated q gives equal rows and zero determinant. For distinct increasing q values the raw determinant is the product of their successive gaps, including the first q as the gap from zero, by successive row and column differences. Unimodularity forces q=1,2,…,s. Grade the monomial map above by 2v+a−b. Degrees add under every nonzero composition and the radical has positive degree. The graded Cartan entries are

    t^|a−b|(1+t²+⋯+t^(2(min(q_a,q_b)−1))).

Under finite global dimension graded minimal projective resolutions of the vertex simples give a polynomial inverse, hence the determinant equals one identically. Its coefficient in degree two is the number of selected q_a≥2 minus the number of adjacent selected pairs of lengths. Only diagonal quadratic entries and transpositions of neighboring labels can contribute. The selected subgraph of the path 1,…,m−1 therefore has s−1 edges, so it is connected. Since q=1 occurs, the connected length set starts at one endpoint of the path. Conversely on the low interval the free factorizations all vanish as a+b≤m, and its full endomorphism algebra equals the ordinary Auslander algebra of k[t]/t^s. It has global dimension at most two by taking kernels of projective representable presentations. Suspension carries this interval to the opposite endpoint interval. This classifies also the stable ordinary endomorphism algebras in every split Knörrer suspension t^m+Σu_i v_i to which the usual Knörrer equivalence applies. In particular no choice of small and large string representatives interlaced across the middle repairs a negative determinant.

## One homogeneous tube orbit in infinite CM type

Suppose in an even-dimensional isolated hypersurface stable category there is a homogeneous AR tube with split string residues and the usual unit edge valuations. Write U_a for its object of quasi-length a. The following only uses its AR triangles; standardness and vanishing of the infinite radical are unnecessary. The shift either fixes the tube objectwise (it preserves the unique mouth) or exchanges it with a second tube. For any two objects of lengths a,b selected from this one shift orbit, the raw stable Hom dimension is

    h(a,b)= t min(a,b) + c a b,

where t=2 in the fixed case and t=1 in the exchanged case, and c=dim_k End_st(U₁)−t≥0. Indeed the AR triangles give 2h(a,b)−h(a,b−1)−h(a,b+1)=t δ_ab with zero boundary at b=0. The analogous recurrence in a follows by applying contravariant Hom to the source AR triangle. In the exchanged case exactly one of the two connecting-rank indicators contributes at matching quasi-lengths, both within and across the tubes; in the fixed case both contribute. Thus subtracting t min(a,b) leaves a function separately linear through zero in each variable, hence c a b. In the exchanged case a priori each ordered tube pair has a different c. Serre duality and shift-equivariance at a=b=1 identify all four. Positivity of all Hom dimensions at a=b arbitrarily large forces c≥0.

Consequently all such partial stable Hom matrices are positive semidefinite. Distinct representatives at the same length give identical rows. For distinct lengths 0=a₀<a₁<⋯<a_n, the determinant is

    t^(n−1) (t+c a_n) ∏_i (a_i−a_(i−1)).

Use that the length column vector is the last column of the minimum kernel. A nonempty finite-global-dimension collection is therefore possible only on an exchanged tube pair, with c=0, a single representative at each selected length and lengths 1,…,n. Sufficiency for mixed choices from the two tubes is not asserted.

## Unrestricted noncommutative central hypersurfaces contain the original problem

Let B be any finite-dimensional k-algebra of finite global dimension, let t be central in B[t], and put S=B[t]/(t²). The ambient noetherian algebra B[t] has finite global dimension: for any B[t]-module N the usual induced-module exact sequence resolves N by two copies of B[t]⊗_B N, with difference of the two t actions as differential; a B-projective resolution of N has length at most gldim B. Multiplication by t² in B[t] is a central nonzerodivisor. The left S-module M=S/(t)=B is totally reflexive: its complete projective resolution is the two-sided chain of copies of S under multiplication by t, exact before and after Hom_S(−,S). Every map B→S sends B into tS, and every S→B kills tS. Consequently

    stable End_S(B)=End_S(B)=B^op.

In particular finite-global-dimension targets can be realized with precisely the same ordinary determinants, over the same field. Moreover B classically generates D_sg(S). Every S-module N admits a filtration by tN and N/tN, both inflated B-modules; these admit finite B-projective resolutions by summands of sums of B. Thus every module, and hence every bounded complex in the derived quotient, is in thick(B). The equality of stable and singularity-category Hom for totally reflexive modules is the usual fully faithful embedding of the stable Gorenstein-projectives (alternatively compute degree zero from the complete resolution). This construction gives an equivalent-strength parametrization if the noncommutative finite-global-dimension ambient algebra and the hypersurface relation may be chosen freely. It supplies no new example of negative sign.
