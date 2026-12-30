# Support varieties and regular extension tests over finite fields

Date: 2026-12-06T18:35:53+09:00
Agent: Codex /root/homotopy_monodromy
Status: proved/agent

Let P be a finite p-group, let k be a field of characteristic p, and put R=kP. Write V(M) for the projective cohomological support of a finite R-module M in Proj H*(P;k). Fix a finite list of modules M₁,…,M_m. One finite-dimensional ordinary algebra has scalar injective marks I₁,…,I_m, pairwise ordinary-Hom-orthogonal, with the following properties.

- The marked singular category identifies the graded morphisms between Iᵢ and Iₕ with Tate morphisms between Mᵢ and Mₕ. They vanish in every integer degree if the two supports are disjoint and are nonzero in every integer degree if the supports meet.
- For any finite list of finite R-modules N₁,…,N_t there are specified indecomposable projectives Q₁,…,Q_t in the same algebra with Extⁿ(Iᵢ,Qⱼ)=Extⁿ_R(Mᵢ,Nⱼ) for every n≥0. In particular every positive degree is zero if V(Mᵢ) misses V(Nⱼ), and every positive degree is nonzero if they meet.
- A subset J of the fixed rows can be the exact set of rows hit by one such projective if and only if, for each i∈J, V(Mᵢ) contains a point outside the union of V(Mₕ) over h∉J. One algebra can contain a projective for every feasible subset simultaneously.

This gives a criterion on the original fixed family over its original coefficient field. For finite k the points needed in the criterion are scheme-theoretic closed points, corresponding to whole finite Frobenius orbits. An intersection can be nonempty even if it has no k-rational point.

For an arbitrary finite group G in its modular characteristic, the same criterion on the original rows works after tensoring each test with the dual of the sum of the nonprojective simple local coefficients. Alternatively tensor each row once with the sum of these simples. This makes all the singular pairs and untwisted regular tests obey the full degree-by-degree support criterion simultaneously.

## Why all degrees give the same decision for a p-group

The symmetric algebra kP has a unique simple module k. Its socle is the line kN_P, spanned by the sum N_P of all elements of P. For any finite nonprojective module L, remove its projective summands and select a remaining nonzero summand L′. Its socle contains k. Moreover N_P L′=0. If N_P z were nonzero, the map kP→L′ taking 1 to z would be injective. Indeed any nonzero left ideal in kP contains a simple submodule and therefore contains its one-dimensional socle. The injection would split since kP is injective, contradicting the choice of L′. Any map k→L′ factoring through projectives has image in N_P L′. Therefore there is a nonzero stable map k→L. Every shift of a nonzero stable object is still nonzero, so

    Ĥⁿ(P;L) ≠ 0 for every n∈ℤ

whenever L is nonprojective. For a projective L all these groups vanish. The stable tensor-dual adjunction identifies the Tate morphisms from M to N with these groups for L=M*⊗ₖN, using the dual action and diagonal tensor action. Ordinary Ext between M and N agrees with Tate Ext for n>0. There is an ordinary degree-zero map between any two nonzero finite kP-modules, since one can map a simple quotient of the source to a simple submodule of the target. Ordinary degree zero is thus a separate part of the statement.

For finite groups the tensor product theorem gives V(M*⊗N)=V(M*)∩V(N) over any field of characteristic p. Rigidity gives V(M*)=V(M): each of M and M* is a summand of its tensor product with the other and itself, by the triangle identity. Empty support is equivalent to projectivity. These facts prove the all-degree decision. [Benson–Iyengar–Krause, tensor product theorem, source lines 1815–1839](https://arxiv.org/abs/0810.1339v2) · [Friedlander–Negron, projectivity detection, source lines 354–370](https://arxiv.org/abs/2107.13102v1)

The positive test also measures the dimension of a nonempty intersection. If its dimension in Proj H*(P;k) is c−1, then c is the least integer for which dim Extⁿ_R(M,N) is O(n^(c−1)). A minimal injective resolution of L has each term a sum of copies of kP, and its socle differential vanishes. Consequently Hⁿ(P;L) counts the copies in its n-th term. Dualizing gives the minimal projective resolution of L*, whose complexity is the dimension of its affine support cone. The group algebra case of the complexity theorem applies after extension to an algebraic closure. Extension preserves the cohomology dimensions and gives the geometric support intersection of the same dimension. [Xu, support and complexity in the one-point case, source lines 2445–2473](https://arxiv.org/abs/1105.4731v3)

For general finite groups an intersection alone can fail to detect a pair. Take G=C_p×C_ℓ for a prime ℓ≠p and let W be any nontrivial simple kC_ℓ-module, inflated to G. Both k and W have the full nonempty projective support of C_p. For example, restriction to C_p is a nonzero sum of trivial modules and restriction identifies the two groups' scalar cohomology. But every map between k and W, ordinary or stable in any shift, vanishes by the disjoint blocks of kC_ℓ. The local p-group algebra in the theorem lets the tensor unit see each nonprojective coefficient in every shift.

## The coefficient which works for every finite group

For any finite-dimensional self-injective algebra let S be the sum of one copy of each nonprojective simple. In the stable category of finite modules, Hom(S,L[n]) is nonzero for every integer n exactly when L is nonprojective. Indeed remove all projective summands of a representative and take any simple in the socle of the remaining nonzero module. It cannot itself be projective, since every projective here is injective. Its inclusion cannot factor through a sum of projectives. Such a nonzero factorization would be nonzero on some indecomposable projective-injective Q. The simple maps isomorphically onto the simple essential socle of Q, so the map Q→L is injective and splits. This contradicts removal of the projective summands. Apply the same argument to a projective-free representative of each shift. Among semisimple coefficients the condition of containing every nonprojective simple is necessary as well: test an omitted simple in degree zero. Projective simple summands do not affect the test.

For a finite group G with p dividing |G|, take this S over kG. The trivial representation k is a nonprojective simple and occurs in S, so V(S) is the whole projective support space. For any M,N, the two ordinary or stable tensor-dual adjunctions give, in their respective categories,

    Hom(M,(S*⊗N)[n]) = Hom(S,(M*⊗N)[n]) = Hom(S⊗M,N[n]).

Consequently, using N′=S*⊗N for each test radical gives the same exact support-incidence decision in all positive degrees for an arbitrary fixed family of G-modules. Their original singular mapping category is preserved, including any block orthogonality. A second option takes M′ᵢ=S⊗Mᵢ for the rows and uses the original test N. Now every singular pair also obeys the all-integer-degree support decision, since its complete Hom equals the complete Hom from S to Mᵢ*⊗S⊗Mₕ, whose support is V(Mᵢ)∩V(Mₕ). The injectives constructed from these rows are still scalar indecomposable even if the row G-module decomposes. The proof of the ordinary adjunctions below uses an arbitrary finite R and applies as written with R=kG. The geometric criterion on subsets and Carlson's construction apply unchanged. For p-groups S=k.

The positive growth exponent also survives with this coefficient. One may include all simple modules in S. For any nonprojective coefficient L a minimal injective resolution has zero differential after Hom(S,−), and the resulting vector-space dimensions count the multiplicities of all indecomposable injectives with fixed positive weights. They are comparable to the dimensions of the terms in the resolution. Passing to the dual projective resolution again gives the complexity of the support intersection. Avrunin and Scott already used the sum of all simple coefficients to recover full support. Here it provides a nonzero map in each integer degree and has the stated minimality, including over a nonsplitting field. The finite fundamental group bar construction uses all simple coefficients for an ordinary path comparison. [Avrunin–Scott, *Quillen stratification for modules*, p. 277](https://georgeavrunin.github.io/georgeavrunin.io/papers/AVRUNIN-stratification.pdf#page=1) · [Finite-group coefficient tests for ordinary path pullbacks](2026-12-06-120028-finite-fundamental-groups-and-all-degree-path-pullbacks-in-ordinary-derived-quotients.md)

## The two ordinary adjunctions

For left modules first form the finite triangular algebra C with old corner R, new semisimple corner kᵐ, and lower left corner ⊕ᵢ D Mᵢ. Here D means k-linear dual and the i-th new idempotent sᵢ picks out D Mᵢ. An old module extends by zero to a C-module r_*N, and r denotes old restriction. The exact functor r_* is right adjoint to the exact functor r. A map to (N,0) consists just of its old component. Thus for every C-module X,

    RHom_C(X,r_*N) = RHom_R(rX,N).

The sink injective Iᵢ=D(sᵢ C) has old restriction Mᵢ and value k at sᵢ. The spaces Hom_C(Iᵢ,Iₕ) are k if i=h and zero otherwise since the new-to-new corners are scalars. Every positive Ext between these modules vanishes by injectivity.

Now add t ordinary scalar sources to C. The projective Qⱼ at source j has radical r_*Nⱼ, inflated from C. In matrix form the final algebra is

    Λ = [ kᵗ               0 ]
        [ ⊕ⱼ r_*Nⱼ         C ] .

The right action of kᵗ picks out its j-th lower-left column. Old inflation j from C is exact, preserves projectives and is left adjoint to exact old restriction s. In particular

    RHom_Λ(jIᵢ,Qⱼ) = RHom_C(Iᵢ,sQⱼ)
                    = RHom_C(Iᵢ,r_*Nⱼ)
                    = RHom_R(Mᵢ,Nⱼ).

Each old sink right projective sᵢΛ acquires zero from the new source columns since sᵢ(r_*Nⱼ)=0. Thus jIᵢ is still the actual injective dual to that right projective in Λ. We use Iᵢ for its inflation.

On singular categories the two old functors give S(Λ)≃S(C)≃S(R), identifying Iᵢ with Mᵢ. For the sink extension the cone of X→r_*rX is supported on the scalar sinks and is perfect. Its old restriction preserves perfectness, and extension by zero of an old projective has a resolution of length at most one by its induced projective and a module supported on the sinks. For the source extension, a module consists of source vectors V and old component X with structure map a:(⊕ r_*Nⱼ)⊗_(kᵗ)V→X. Subtracting its projective induced from V leaves the old cone of a. This is inverse to old inflation modulo perfect complexes. These are the two one-point adjunctions applied to all sources or sinks together. [Source projectives and singular equivalence](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md) · [Terminal injectives](2026-12-06-175547-independent-regular-degrees-and-singular-periods-of-self-orthogonal-modules.md)

## Which subsets of a fixed family can one select?

Set Vᵢ=V(Mᵢ). If W=V(N) hits every i∈J and misses every h∉J, then any point of W∩Vᵢ witnesses the condition on row i. Conversely each nonempty difference Vᵢ∖⋃_(h∉J)Vₕ contains a closed point xᵢ of the ambient scheme. Indeed Proj of the reduced group cohomology algebra is of finite type over k, hence Jacobson. Take W to be the finite union of these closed points. For J empty take W empty. Then W meets precisely the required supports.

Carlson's operation realizes W by a finite module over k. For a nonzero positive-degree cohomology class ζ, represent it by a map Ω^deg ζ k→k and let L_ζ be its kernel. Tensoring with L_ζ cuts a support by the equation ζ=0. Tensor finitely many such modules for defining equations of W; one can use even-degree equations by squaring if needed. For empty support one may simply use the projective module R. This operation is defined over k from the homogeneous ideal of W. Over a finite field selecting a closed point automatically includes its conjugates. For a list of requested subsets choose the corresponding modules independently and use their test sources in the same Λ. As there are at most 2ᵐ subsets, even all feasible ones can be handled simultaneously. All subsets are feasible precisely when every Vᵢ has a geometric point lying on none of the other rows. In particular nested supports give a necessary implication between the corresponding rows. [Carlson modules, intersection with a hypersurface and realization of closed subsets, Friedlander–Negron, source lines 419–442, following Pevtsova–Witherspoon](https://arxiv.org/abs/2107.13102v1)

## Over a finite field the test can be a polynomial gcd

Fix any finite field k of characteristic p. The single old algebra R=k[C_p²], of dimension p² independently of the number of labels, suffices for every finite Boolean incidence matrix. Write x,y for the two group generators minus 1, giving R=k[x,y]/(xᵖ,yᵖ). For a monic squarefree polynomial f(t) over k put

    M_f = (k[t]/(f))[x]/(xᵖ),        y acts as tx .

The constant polynomial 1 gives zero. Use M_(fᵢ) for the fixed rows, with nonconstant fᵢ, and M_(gⱼ) for test columns. For every positive n and every integer z,

    dim_k Extⁿ_Λ(Iᵢ,Qⱼ)
      = dim_k Hom_(S(R))(M_(fᵢ),M_(gⱼ)[z])
      = p · deg gcd(fᵢ,gⱼ).

The ordinary Hom from Iᵢ to Qⱼ has dimension

    (deg fᵢ)(deg gⱼ) + (p−1) deg gcd(fᵢ,gⱼ).

To prove these formulas extend scalars to an algebraic closure. If a is a root of f, its summand is R̄/(y−ax). With u=y−ax, the algebra is the tensor product of the truncated polynomial algebras in x and u. Multiplication alternately by u and u^(p−1) gives the complete free resolution of this summand, since their kernels equal their alternating images. On the summand at b both maps vanish if a=b. Thus its regular Ext in positive degrees and its Tate Ext in every degree have dimension p. For a≠b the maps become nonzero scalar multiples of x and x^(p−1); the complete complex is exact. In ordinary degree zero the Hom then has dimension one. Finite-field polynomials are separable when squarefree, so the common roots are counted by deg gcd. Hom and all Ext commute with field extension here. For Tate groups one may equivalently apply flat base change to a complete resolution with finite projective terms, whose base change is still complete since the extended group algebra is self-injective.

Choose distinct monic irreducibles f₁,…,f_m; they may all have the same sufficiently large degree d. For the set Jⱼ of desired hits use gⱼ=∏_(i∈Jⱼ) fᵢ. Every hit has positive-degree dimension p deg fᵢ, and every miss is zero in all positive degrees. Distinct marks also have zero singular maps in all integer degrees, and each mark has singular self-Hom of dimension p deg fᵢ in every integer degree. Closed points defined by irreducibles of degree greater than one exhibit the failure of a test using only rational directions. In this explicit presentation there are m+t+1 simple types and

    dim_k Λ = p² + m + t + p(Σᵢ deg fᵢ + Σⱼ deg gⱼ).

If a test misses every row, one can instead use Nⱼ=R to give it a nonzero radical and retain connectedness when every row is nonzero. The displayed dimension uses the polynomial specification including gⱼ=1.

## Multiplicities measure intersection with a thickened diagonal

The same rank-two modules have a formula for arbitrary monic f,g over any field k of characteristic p, without separability or squarefreeness. Let d_f=deg f, d_g=deg g, and h=deg gcd(f,g). Define

    b = dim_k k[s,t]/( f(s), g(t), (t−s)^(p−1) ).

The ordinary Hom from the mark for f to the projective for g has dimension d_f d_g+(p−1)h. Every positive regular degree and every integer old Tate degree has dimension

    (p−1)h + b .

Thus the positive test already detects whether the zero sets meet. Its dimension measures their incidence with the diagonal thickened to order p−1 in the product of the two parameter lines.

Let T_f denote multiplication by t on the d_f-dimensional space V_f=k[t]/f. Over R form the endomorphism U=yI−xT_f of the free module R⊗V_f. It has Uᵖ=0. The maps alternating U and U^(p−1) give a complete free resolution of M_f. Indeed x^a z^b v↦x^a U^b v identifies k[x,z]/(xᵖ,zᵖ)⊗V_f with R⊗V_f as k[x]-modules. In increasing powers of y this substitution is triangular with identity diagonal blocks. Under it U is multiplication by z, whose kernel and image alternate exactly with those of z^(p−1). The cokernel has y=xT_f and is M_f. Dual exactness also follows from self-injectivity of R.

On applying Hom_R(−,M_g) one obtains k[x]/xᵖ⊗W, where W=Hom_k(V_f,V_g), with differentials xD and x^(p−1)D^(p−1) for D(φ)=T_gφ−φT_f. Write κ_j=dim ker D^j. The kernel of xD has dimension dim W+(p−1)κ₁, and the image of x^(p−1)D^(p−1) has dimension dim W−κ_(p−1). In the other parity the kernel has dimension (p−1)dim W+κ_(p−1), and the image has dimension (p−1)(dim W−κ₁). This proves the same Tate dimension (p−1)κ₁+κ_(p−1) in both parities. Ordinary Hom is the first kernel before taking its quotient.

Here κ₁=dim Hom_(k[t])(k[t]/f,k[t]/g)=h. There is a Frobenius pairing on V_f obtained by taking the coefficient of t^(d_f−1) in the reduced representative of a product. It is nonsingular: for a nonzero a of degree j, its pairing with t^(d_f−1−j) is its nonzero leading coefficient. Thus its k-linear dual with transposed T_f is the same cyclic k[s]-module. On W this identifies D with multiplication by t−s on k[s,t]/(f(s),g(t)). Kernel and cokernel of each power have equal dimension, so κ_(p−1)=b. The zero-module case f=1 or g=1 has the same formulas directly.

The reduced support can be read directly in rank-variety coordinates over an algebraic closure. On the cyclic direction a x+b y the operator is x(aI+bT_f). Its (p−1)-st power has rank dim V_f exactly when aI+bT_f is invertible. This rank is exactly the freeness criterion over the truncated cyclic subalgebra, since every Jordan block has size at most p and the total dimension is p dim V_f. Thus the nonfree projective directions are [−λ:1] for the roots λ of f. The rank variety identifies with the cohomological support under the usual homeomorphism, so multiplicities do not change that reduced set. [Avrunin–Scott, *Quillen stratification for modules*, Theorem 1.1](https://georgeavrunin.github.io/georgeavrunin.io/papers/AVRUNIN-stratification.pdf#page=5)

For odd p, use f=t and compare g₁=t(t−1)² with g₂=t²(t−1). Both projectives come from degree-three modules with the same reduced support and gcd t with the row. Their ordinary Hom from the row also has identical dimension. Their positive regular Ext in each degree has dimensions p and p+1 respectively: the local diagonal lengths at zero are 1 and 2. In characteristic two the diagonal is reduced in this formula and every dimension in positive regular and all Tate degrees is exactly twice deg gcd(f,g).

## The remaining projective columns and an intrinsic obstruction

The positive Ext formula has no initial correction on the designated sources. The other indecomposable projectives are the old sinks P_(sₕ) and the old column P_R induced from the unique indecomposable projective R. Since the new sources leave old projectives unchanged, compute them in C. There is an exact sequence

    0 → P_(sₕ) → Iₕ → r_*Mₕ → 0.

The regular complex into P_(sₕ) is therefore the fiber of δᵢₕ k→RHom_R(Mᵢ,Mₕ), where on the diagonal 1 maps to the identity. Hence

    Extⁿ_Λ(Iᵢ,P_(sₕ)) = Extⁿ⁻¹_R(Mᵢ,Mₕ)           (n≥2).

In degree one this gives Hom_R(Mᵢ,Mₕ) modulo the image of δᵢₕ k. The old projective P_R maps onto r_*R with kernel the sum over h of P_(sₕ) tensored externally with the vector space D Mₕ. The derived Hom into r_*R has no positive cohomology because R is injective. Thus for n≥2 the regular column into P_R is the sum of the displayed sink columns with multiplicities dim Mₕ.

In particular every row with nonempty support has nonzero regular Ext into its own sink in every degree n≥2. This also gives a presentation-independent obstruction. Suppose an ordinary self-orthogonal module X in any finite algebra B has the same singular self-maps as one of these nonprojective p-group marks. If Extⁿ_B(X,B) vanished for n≫0, high-degree ordinary-to-singular comparison would identify its positive self-maps with its ordinary self-Ext in all sufficiently large degrees. This contradicts nonzero singular self-maps in every degree. Thus every realization preserving these singular self-maps must have unbounded Ext into some indecomposable projective, including for a row that misses every designated test. The explicit construction locates that contribution. [High-degree comparison for a bounded regular dual](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)
