# Cyclic covers and simultaneous Tachikawa witnesses

Date: 2026-11-28T14:19:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. Independent and owner checks are outstanding.

The Grothendieck group criterion for [relative almost split maps](2026-11-28-141723-which-almost-split-maps-come-from-bimodules.md) predicts which cyclic covers admit the two untwisted induction lifts. In the rational family below the answer is exactly the even covers. In each even cover, one connecting bimodule works simultaneously for all lifted marked simples. They give mutually orthogonal modules in one connected symmetric algebra.

## Simultaneous gluing

Let B be a finite-dimensional split basic Iwanaga–Gorenstein algebra over a field k containing an element q of infinite multiplicative order. Suppose S₁,…,S_m are distinct simple left modules with the following properties.

1. Ext_B^n(S_i,S_j)=0 for every n>0 and all i,j.
2. Ext_B^n(S_i,B)=0 for n≥0 other than 4, and Ext_B^4(S_i,B)≅DS_i as right modules.
3. Each [S_i] is nonzero in K₀(D_sg(B))⊗_ℤ k.

**Theorem.** There is a finite-dimensional symmetric algebra A with nonprojective indecomposable modules M₁,…,M_m such that:

- Ext_A^n(M_i,M_i)=0 for every n>0 and stable End_A(M_i)≅k[ε]/ε².
- Stable Hom_A(M_i,M_j[n])=0 for every integer n if i≠j.
- If B is connected, A can be chosen connected. The two branch automorphisms of the intermediate trivial extension fix B pointwise.

The proof uses the ordinary triangular cone and symmetric transfer of OpenAI and Chen. The new inputs are the ordinary singular Grothendieck classes, the simultaneous choice of maps, and the mixed morphism calculation. For the original single-object results see [Chen, §2](https://arxiv.org/abs/2611.12176v1), especially the propositions on two normalized lifts and on the cone, and the proof record. The positive-degree induction and trace calculations also appear in the [structural lifting criterion](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md).

Put E=B⋉DB and inflate S_i to E. In Dᵇ(E) there are triangles

    S_i[4] → J_i=E⊗ᴸ_B S_i → S_i → S_i[5].

Write t_i for the last map. Indeed DB⊗ᴸ_B S_i≅S_i[4] by assumption 2 and k-duality. Both outside E-actions in the triangle of the square-zero ideal factor through B. Applying Hom(−,S_j[n]) and using adjunction for J_i gives Ext_E^*(S_i,S_i)=k[t_i] in nonnegative degrees, |t_i|=5. In degree zero the augmentation induces the identity under adjunction. For i≠j the groups from J_i vanish in all degrees, and the five-step isomorphism starting from negative ordinary derived Hom gives zero in every degree.

E is symmetric. Its stable duality with Serre functor [−1] gives zero mixed stable groups in every degree. The group H_i^a=stable Hom_E(S_i,S_i[a]) is k for a=5j or −5j−1, j≥0, and zero otherwise. Multiplication by t_i is an isomorphism along each of the two strings up to the last negative entry, by duality. Let I=E⊗ᴸ_B E and take a finite separately projective representative Y of I[−1] in the bimodule singularity category. Evaluating at S_i gives J_i[−1] in the stable category. From the triangle the groups W_i^a=stable Hom_E(S_i,(YS_i)[a]) are k for a=0,−3 only. Indeed the kernel of multiplication on H_i^(a−1) contributes at a=0 and its cokernel from H_i^(a−2) contributes at a=−3. Composition with the shifted counit induces an isomorphism W_i^0→H_i^(−1). All mixed W groups vanish.

Let σ_h scale DB by h and fix B. For each h=1,q take U_h=E_{σ_h}. In the dual of K₀(D_sg(B))⊗k each [S_i] defines a proper vanishing hyperplane by assumption 3. Since k is infinite, there is a functional ℓ outside their union. If λ_p are its weights on the vertex simples, put a=Σ λ_p e_p. Use g_h=g_{h,a} from the [stable Hochschild homology of B](2026-11-28-141723-which-almost-split-maps-come-from-bimodules.md#stable-hochschild-homology-supplies-the-maps) and take ordinary representatives. Both maps evaluate nontrivially at every S_i. For each i adjust the identifications U_h S_i≅S_i by scalars to make the two evaluations equal. These choices leave the action of U_h on self-extensions unchanged.

Here the action is h^(−j) on H_i^(5j) and h^(j+1) on H_i^(−5j−1). For the first assertion compare the twisted induction triangle with the original by σ_h on the outer E factor in J_i. Its restriction to the dual ideal multiplies by h, giving t_i↦h⁻¹t_i. For the second, the stable class S_i→ΩS_i given by the socle inclusion in the kernel of the projective cover Ep_i→S_i spans H_i^(−1). Ordinary Hom into that kernel is one-dimensional since Ep_i has socle S_i, and its stable quotient is one-dimensional by duality. The socle generator (0,χ_i), with χ_i the vertex character, is scaled by h. Multiplying along the negative string gives the stated scalars. Thus the two actions differ at every nonzero degree in the support.

Form F as the kernel of (g₁,−g_q,π):U₁⊕U_q⊕P→Y, with π a projective bimodule surjection. The sequence splits on each side. For each i there is a stable v_i:S_i→FS_i with both normalized projections the identity. The associated cone Z_i is a finite Gorenstein-projective module over Λ with diagonal blocks E,E and lower block F. In the complete self-Hom sequence the comparison Δ_i^a is bijective outside a=0,−2, surjective with one-dimensional kernel at 0, and injective with one-dimensional cokernel at −2. These are exactly the consequences of the two normalized lifts proposition cited above. Hence the complete endomorphisms of Z_i are k in degrees 0 and −1 and zero elsewhere. For i≠j the mixed diagonal groups vanish, and the defining triangle for F and the mixed H and W groups give stable Hom_E(S_i,(FS_j)[a])=0. Applying the same two-column Hom calculation between the two cones therefore gives zero in every degree. Equivalently the two column objects used for Z_i are orthogonal in all degrees to both column objects used for Z_j.

Put A=Λ⋉DΛ and M'_i=A⊗_Λ Z_i. For finite Gorenstein-projective Λ-modules U,V choose complete resolutions by finitely generated projectives. Induction gives in all degrees a vector-space decomposition

    stable Hom_A(A⊗U,(A⊗V)[n])
       ≅ TateExt_Λ^n(U,V) ⊕ D TateExt_Λ^(−1−n)(V,U).

For n>0, tensoring the resolution of U with A remains exact, since its two summands upon restriction are a totally acyclic complex and its Nakayama image. Use adjunction with V⊕(DΛ⊗V). The injective coresolution of DΛ⊗V given by the negative Nakayama tail of V's complete resolution computes the second summand by termwise duality. This is the two-object proof of the trivial extension transfer. Induction is exact on Gorenstein-projectives by the same tensor exactness, and preserves projectives, so shifting the source proves the formula for arbitrary n.

In particular stable End_A(M'_i) has dimension two. Reduction modulo DΛ maps it onto stable End_Λ(Z_i)=k, split by induction. To see that its kernel has square zero, take an endomorphism whose reduction factors through a projective and subtract the induction of that factorization. The resulting map lands in DΛ·M'_i and kills that submodule. Thus the stable endomorphism algebra is the dual numbers. Remove projective summands from M'_i to obtain a single indecomposable M_i. The mixed and positive vanishing assertions follow from the displayed decomposition. The trivial extension preserves connectedness because its simple vertices are the same and the original algebra sits inside it. With connected E the triangular algebra Λ is connected since F≠0 links its two copies of E. This proves the theorem.

## What a cyclic cover detects

Let D be split basic Iwanaga–Gorenstein with a finite ℤ-grading, homogeneous radical, degree-zero primitive idempotents, and all simples concentrated in degree zero. Its n-fold grading cover D_n is the finite-dimensional algebra of ℤ/n-graded D-modules with degree-zero morphisms. Its corner from (j,b) to (i,a) is e_i D_{a−b mod n} e_j, with multiplication induced by D. Here D_{c mod n} sums the integer components in that residue class. Its primitive vertices are precisely these pairs because the lifted radical ideal is nilpotent and the quotient is a product of copies of k. It is again Iwanaga–Gorenstein. Each vertex projective forgets to a D-projective, so graded projective resolutions forget to projective resolutions. Graded Hom and Ext are homogeneous components of ungraded Hom and Ext (split the cochain maps by the finite grading). This bounds the injective dimensions of the vertex projectives by the old bound on either side.

Form the matrix H_D(z) with entries Σ_j dim(e_uD_j e_v)z^j indexed by u,v. In characteristic zero, for a simple at p and any of its lifts p_i,

    [S_{p_i}] ≠ 0 in K₀(D_sg(D_n))⊗ k
    ⇔ e_p is outside the row space of H_D(ζ) for some ζⁿ=1.

In this display e_p on the right is a standard row and roots are taken in an algebraic closure. To see the formula take the dimension vectors of the left injectives in the cover, the rows of its Cartan matrix. Fourier transformation in the grade coordinate sends a row at grade a to the corresponding row of H_D(ζ⁻¹) times ζ^a. The n Fourier blocks are independent by invertibility of the Fourier matrix. The marked vector becomes a nonzero scalar multiple of e_p in each block. Inverting ζ permutes the blocks, and extending scalars reflects membership in a subspace. Projectives and injectives give the same span by the Gorenstein assumption. This proves the criterion. For instance, whenever det H_D(z) is not identically zero, the cover degrees detecting a fixed simple form a union of sets of multiples, indexed by the orders of the finitely many roots of unity passing this row test. Thus one can predict detection before considering the stable bimodule maps.

## An even and odd distinction over the rationals

Take the quantum exterior algebra H=k⟨x,y⟩/(x²,y²,yx+qxy) over k=ℚ with q=2. Use the right module N=H/(x+y)H. Set C=End_H(H⊕N), and let S be its marked left simple at N. By the [Frobenius seed construction](2026-10-19-234916-quantum-orbits-and-endomorphism-seeds.md), C is Iwanaga–Gorenstein, Ext_C^{>0}(S,S)=0, and the only regular Ext is DS in degree two.

Give x,y degree one and the top of N degree zero. Grade the endomorphism algebra by the degrees of module maps. In the order H,N its corner dimension polynomials are

    H_C(z) = (( (1+z)², z(1+z) ),
              (   1+z,     1+z )).

Indeed evaluation at 1 computes the first column. A map N→H can send its generator to one basis vector in degree one or one in degree two; End(N) has the identity and the map from top to radical in degree one. The radical is homogeneous since each local diagonal corner has homogeneous radical and the off-diagonal corners lie in the radical. In particular det H_C(z)=(1+z)² and H_C(−1)=0.

Take D=C⊗C with the grading deg(a⊗b)=deg(a)−deg(b), and mark X=S⊗S. Its graded Cartan matrix is H_C(z)⊗H_C(z⁻¹). The regular Ext from X is DX in degree four with **internal degree zero** because the internal degrees in the two one-dimensional regular Ext groups from S cancel under the opposite gradings. This follows by tensoring homogeneous projective resolutions over k. The same resolutions give Ext_D^{>0}(X,X)=0. The tensor of the finite injective coresolutions on each side bounds the two regular injective dimensions of D by four. The quotient by the sum of the two extended radicals is k⁴, so the radical is homogeneous and the graded-cover hypotheses hold.

In the n-fold cover B=D_n take the n simple lifts S_i of X. The homogeneous components of the Ext calculations give assumptions 1 and 2 of the theorem for all n. In detail, maps between different lifts have distinct internal degrees and the only degree-zero self-endomorphism of X is its scalar identity. For the regular target, testing the individual lifted projectives gives one-dimensional regular Ext at the marked vertex in the same grade as the source, because its internal degree before lifting was zero. Its right module is therefore DS_i.

For odd n, every Fourier block of the Cartan matrix of B is invertible. Thus L_B=0. For either dual scaling and each S_i every map U_h→I[−1] evaluates to zero because the relative theorem kills its composite with the counit and W_i^0→H_i^(−1) is an isomorphism. This conclusion concerns this choice of induction target and branches.

For even n all blocks except ζ=−1 are invertible and that block is the four-by-four zero matrix. In particular dim_ℚ L_B=4. Write p for the marked vertex and take a=Σ_j(−1)^j e_{p,j}. Its trace on a module is the sum of its dimensions at the marked vertex in even grades minus the sum in odd grades. It vanishes on all projectives because H_D(−1)=0, and takes value (−1)^i on S_i. Thus the two bimodule classes g_{1,a}, g_{q,a} from this single element give n nonprojective witnesses with the stated mutual orthogonality and stable endomorphism algebras. The grading enters on the coefficient algebra before forming its symmetric extension. Both branch automorphisms fix B pointwise.

The covers are connected. The degree-one radical endomorphism of N tensored with the identity on the second N gives a nonzero corner between consecutive grade lifts of the marked vertex. All those lifts therefore belong to the same block. The ungraded D is connected (both factors are connected split basic and the corners connect in each coordinate). Any undirected chain of nonzero corners in D lifts from a chosen starting vertex by choosing a nonzero homogeneous component at each step. Every vertex of the cover is consequently connected to a lift of the marked vertex. B has 4n simples, E has the same 4n, and Λ and its symmetric trivial extension A have 8n. No estimate on the minimum size of a counterexample is used.
