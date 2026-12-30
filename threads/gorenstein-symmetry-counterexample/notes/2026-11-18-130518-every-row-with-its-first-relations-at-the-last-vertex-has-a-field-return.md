# Every row with its first relations at the last vertex has a field return

Date: 2026-11-18T13:05:18+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Work in characteristic zero with the [coupled triangular algebra](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md). Let P be any nonzero old projective, take any triangular action h:P⊗ₖ B→J and assume the first product f:M′→JP is nonzero. Suppose the ordinary right coefficient B≠0 has a projective presentation

    0 → G₄ᵐ → ⨁_{i=0}⁴ G_i^{n_i} → B → 0,       G_i=e_iΓ.

Then its right regular injective dimension is infinite. More precisely, if the graded regular-module test permits finiteness on either side, the graded determinant is one, dim M′=ℓv, and each of the five original right projectives and the intermediate right projective has infinite injective dimension. For each such algebra the p component of any input returns in a fixed positive shift after at most five signed tensors. The position of the relations, independently of the choice of the maps h and f, is enough for this conclusion.

## The graded determinant forces the first-arm vector

Write c=dim B, u=dim M′ as columns, G for the old Cartan matrix and J_c=2AG for that of the bimodule. The matrix G has entries G_{ij}=binom(5,j−i) for 0≤j−i≤4 and zero below the diagonal. The nilpotent A has one block of size five and sends a column y to the column with entries y_i+y_{i−1}−binom(5,i)y₄, where y_{−1}=0. Set

    v=(1,4,6,4,1)ᵀ,        q=(1,3,3,1,0)ᵀ,        w=(1,−1,1,−1,1)ᵀ.

Then ker A=kv, Aq=v and G⁻¹v=G⁻ᵀv=w. The [graded kernel comparison](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) already excludes wᵀc≠0. Suppose wᵀc=0. With r=cᵀG⁻¹ this means rv=0, and the presentation gives

    r = Σ_{i=0}³ n_i(e_iᵀ−v_i e₄ᵀ),        rq = Σ_{i=0}³ n_i q_i > 0.

The positivity follows because a nonzero module presented entirely at vertex four would have wᵀc≠0. In particular r annihilates the first vector of the Jordan chain but not the second. The determinant is p(y)=1+y²r(I+2yA)⁻¹u. Finite regular id on either side forces its leading coefficient to be ±1. All coefficients of degree at least three are even, hence rA^j u=0 for j≥1. The four covectors r,rA,rA²,rA³ span the annihilator of v, as is seen on a single Jordan chain beginning with v,q. Thus Au∈kv and u∈span(v,q).

If r u≠0, then p(y)=1+σ y² with σ=±1. Its two complex roots ζ are nonzero and reciprocal as a set, and the graded Cartan matrix has corank one at both. Put a for the multiplicity vector of P. The right kernel normalized to p coordinate one has original coordinates x=−a+ζG⁻¹(I+2ζA)⁻¹u and last cyclic-source coordinate −ζ(uᵀx−ζ). Every left kernel vector at the reciprocal root has last source coordinate zero, by the g and last source columns. For u∈span(v,q) the scalar uᵀG⁻¹(I+2ζA)⁻¹u vanishes identically. In fact vᵀw=qᵀw=0, and G⁻¹q=(−4,3,−2,1,0)ᵀ has zero pairing with q. Also A²u=0 and Au is a multiple of v. Equality of the kernel lines therefore requires uᵀa+ζ=0 at both roots. This is impossible. Consequently r u=0 and the independence rq≠0 now gives u=ℓv. Since f≠0, ℓ is a positive integer.

## Which dimensions the first-product image must occupy

Let I=im f and t its highest occupied vertex. A nonzero submodule of JP has nonzero components down to vertex zero by the [socle and corner calculation](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md). If t≤3, J applied to any left input supported through t is an ordinary module with highest vertex t+1. Its value at each row j is twice the sum of the two neighboring input dimensions j−1 and j, with zero below row zero. This follows from the original projective presentation of J, whose relations tensor to zero on such inputs.

For t=4 put b=dim I₄>0. In each column of JP with a top space at four, the left projective presentation has all relations at zero. The b independent top vectors therefore generate at least 5b,10b,10b dimensions at vertices three, two and one. There are also at least 2b independent dimensions at zero. Here is a common pair of paths proving the last bound, including arbitrary subspaces of the top of a sum of columns. The columns with nonzero top are J e₄ and J e₃. Reflect them to the right rows R₀,R₁ and set η=efz, τ=s−2z. On the generating top of R₀ at vertex zero the words ω and ητ act into independent two-dimensional subspaces at four. The first is pure volume and the second has an injective τ coefficient since η is divisible by z and F(u)z=−ωu. On the w₁ generators of R₁ the word ω gives the pure, injective F(U) in the free b₁ space at four. For ητ, elimination of the w₁ component gives ΔΦ⁻¹(ητ u), whose s coefficient is δ(η)u. The coefficient on ef in δ(η)u is D_z u=u. Thus this second word too is injective and its image is disjoint from the first. On a direct sum of the two row types these same two maps remain injective with disjoint images. Reflection now proves the stated bound for I₀. In particular

    dim I_i > v_i dim I₄       for every i<4 when I₄≠0.

## Recurrence over the field at the intermediate vertex

Let F_j(Z)=B⊗_Γ^L J^{⊗(j−1)}⊗_Γ^L Z for j≥1. Since r v=0 and Av=0, χ(F_j(M′))=0 at every j. The [field-component formula](2026-11-18-124742-a-field-component-returns-through-every-nonzero-product-over-full-coinduction.md) needs only the p row B of the signed tensor. If F_l(M′)=0 for all l<j, then (Q^{j+1}X)_p is the field cone of F_j(M′)⊗X_p→F_{j+1}(X_Γ), with this map factoring through F_j(I)⊗X_p. Any cohomological kernel of F_j(M′)→F_j(I) therefore yields a fixed positive shift of X_p as a direct summand for every X.

If I₄≠0, the last inequality gives χ(B⊗^L I)=Σ n_i(dim I_i−v_i dim I₄)>0. The presentation limits the field complexes for M′ and I to degrees zero and one, and the surjection M′→I gives a surjection on ordinary tensors. Since the first Euler characteristic is zero and the second positive, the map on first Tor must have a nonzero kernel. This is a return in two signed tensors.

If t≤3 let i₀ be the smallest i<4 with n_i>0 and put j=max(1,1+i₀−t). Then j≤4. The tensors of I through J^{j−1} are ordinary and are supported through vertex at most three, so the relation term G₄ contributes nothing to F_l(I) for l≤j. For l<j all its generator terms also vanish. At l=j at least one generator sees a nonzero vertex. Thus F_j(I) is a nonzero field space in degree zero. If F_l(M′) is already nonzero at an earlier l, its entire cohomology maps to zero and gives the return at the earliest such l. Otherwise the degree-zero map F_j(M′)→F_j(I) is onto by right exactness of the iterated ordinary tensor. Euler characteristic zero forces a positive-degree kernel, giving the return after j+1 tensors.

At each original vertex d put Z_d=D(e_dJ). Its right regular cone has p Euler characteristic dim e_dP−r dim Z_d. For each d and i<4 one has dim R_de_i<v_i dim R_de₄. This follows directly from the five old row vectors

    (2,10,20,20,8), (2,12,30,40,20), (0,2,12,30,20),
    (0,0,2,12,10), (0,0,0,2,2).

Hence r dim Z_d<0 at all five d. At p itself the characteristic is 1−χ(B,B)=1−rc. Each of the four rows (e_iᵀ−v_i e₄ᵀ)G contributing to cᵀ has coordinate j strictly less than v_j times its fourth coordinate for j<4. Explicitly those rows are (1,5,10,10,4), (0,1,5,10,6), (0,0,1,5,4), (0,0,0,1,1). Hence rc<0 also. Each of the six cones therefore has nonzero p component. The uniform return forces an infinite signed orbit and hence infinite ordinary right injective dimension at each of the six primitives.

## Canonical implications

In this construction a first product that successfully kills the right regular orbit requires a row outside the class presented with all first relations at the last vertex. The [520-dimensional example](2026-11-18-130504-a-proper-row-inclusion-covers-every-regular-hom-and-extension-test.md) has all preliminary Hom and Ext maps surjective and lies precisely in this excluded class. The obstruction comes from the compulsory size of a submodule of JP compared with the Euler characteristic of the proposed lift M′.
