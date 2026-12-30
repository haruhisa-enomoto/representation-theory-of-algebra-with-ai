# Asai in representation dimension three over the original field

Date: 2026-11-18T17:14:50+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** Let A be a finite-dimensional algebra over any field k. If A admits a finite generator-cogenerator G over k with gl.dim End_A(G)≤3, every bicompact torsion class in mod A is functorially finite. This covers native representation dimension at most three, including imperfect k and inseparable simple endomorphism algebras. Geometric representation dimension at most three still suffices by scalar extension and reflection. In particular torsionless-finite algebras over the original field satisfy the conjecture. For representation dimension and the torsionless-finite bound, see Ringel, arxiv-source.tex lines 96–105 and Corollary 4.2. [On the representation dimension of artin algebras](https://arxiv.org/abs/1107.1861v1)

There is a quantitative consequence in any representation dimension. Fix finite tests M,N and a finite generator G. Unless there is a witness through a bound depending only on dim A, dim M, dim N and dim G (with a field-size factor over a finite starting field), every finite witness W has second Betti number relative to G at least a fixed positive multiple of dim W. The Betti number here is dim Tor₂^Γ(Hom_A(G,W),Γ/rad Γ), with Γ=End_A(G). An explicit bound and multiple are given below. This also applies to the opposite algebra. All modules in the proof are left A-modules, and Hom_A(G,X) is a right Γ-module by precomposition.

## A finite list of possible kernel summands

Write Dₖ for the field dual, and use witness to mean W≠0 with Hom_A(M,W)=Hom_A(W,N)=0. Suppose B is a nonzero unital von Neumann regular k-algebra with a faithful normalized rank on finite matrices. Denote by dim_B the dimension of finitely generated projective right B-modules obtained by taking ranks of their idempotent matrices. Every finitely presented B-module is projective, and kernels and images of maps between finitely generated projectives are finitely generated projective. The resulting dimensions are additive on these exact sequences, monotone under injections and positive on a nonzero such module. For the application B is the matrix rank ultraproduct in [the arbitrary-witness theorem](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md).

Let V be a nonzero (A,B)-bimodule, finitely generated projective over B, that satisfies the two witness vanishings. Suppose that, for a finite A-module P, we have an exact sequence of bimodules

    0 → K → P⊗ₖ B → V → 0,             K∈Add G as an A-module.           (1)

Here Add G consists of direct summands of arbitrary sums of copies of a finite module G. The inclusion in this additive class concerns only the A-action. We prove that (1) gives a finite witness over k. Write G₁,…,Gᵣ for the different indecomposable summands of G. Replace G by its basic version in this part, keeping the same additive class, and write Γ=End_A(G). Let eᵢ∈Γ be the summand idempotents, Sᵢ=Γeᵢ/(rad Γ)eᵢ the corresponding simple left modules, and δᵢ=dimₖ eᵢSᵢ>0.

Set Y=Hom_A(G,K). It is a projective right Γ-module because K∈Add G and G is finite. It carries a commuting right B-action and is finitely generated projective over B. Indeed K has this property over B by (1), and Y is a kernel of finitely many B-linear equations in a finite power of K. If T is a finite left Γ-module, Y⊗_Γ T is finitely generated projective over B by a finite Γ-presentation of T. Tensoring with Y is exact over Γ. Consequently, for every such T,

    dim_B(Y⊗_Γ T) = Σᵢ xᵢ dimₖ eᵢT,
    xᵢ = dim_B(Y⊗_Γ Sᵢ) / δᵢ ≥ 0.                                     (2)

Indeed the number of Sᵢ factors is dimₖ eᵢT/δᵢ. This ordinary composition-series calculation includes noncommutative division endomorphism rings.

For a k-linear additive functor F on A-modules that preserves arbitrary sums and is finite-dimensional on G, evaluation gives a natural isomorphism

    Y⊗_Γ F(G) → F(K),             y⊗v ↦ F(y)v.                           (3)

This is an isomorphism for G, for sums of copies of G, and hence for their split summands. It respects the right B-action induced by the endomorphisms of K. Also eᵢF(G)=F(Gᵢ). Thus the same nonnegative weights xᵢ calculate the B-dimension of every F(K) used below.

## The weights satisfy the quotient inequalities

Use the notation aᵢ(L),eᵢ(J),cᵢ(U),hᵢ,h₀ of the [finite quotient criterion](2026-11-18-171309-bounded-first-syzygy-summands-give-uniform-witnesses-over-every-characteristic.md#quotients-of-a-fixed-module) with allowed kernels Gᵢ and P as in (1). Initially take all vector subspaces over k. We prove

    Σ xᵢ aᵢ(L) ≤ dim L,                 Σ xᵢ eᵢ(J) ≤ dim J,
    Σ xᵢ cᵢ(U) ≥ dim U,                 Σ xᵢ hᵢ = h₀,
    Σ xᵢ dim Gᵢ = dim P − dim_B V < dim P.                              (4)

For the first inequality apply (3) to the subfunctor of the underlying k-space consisting of all v∈X that every A-map X→P takes into L. It is covariant by composition. On a direct sum it is the sum of the subspaces on the summands, by taking maps supported on each coordinate and using the finite support of every vector. The image of this functor on K under (1) lies in L⊗B. Indeed compose K→P⊗B with 1⊗φ for all k-functionals φ on B. Taking B-dimensions gives the first inequality.

The identical inverse-image construction on Ext¹_A(M,X), using all maps X→P, is a covariant subfunctor preserving direct sums: Ext¹ from finite M commutes with direct sums by a resolution with finite projectives in the first three terms. The map Ext¹(M,K)→Ext¹(M,P)⊗B is injective because Hom(M,V)=0. The subfunctor on K lands in J⊗B, again by the coefficient functionals. This proves the second inequality. The same exact sequence gives Hom(M,K)≅Hom(M,P)⊗B and hence the Hom equality. The underlying-space functor in (3) together with (1) gives the last equation.

For the third inequality start with T(X)=DₖN⊗_A X. Its dual on every X is Hom_A(X,N), since N is finite-dimensional. Identify T(P)=Hom_A(P,N)*. For a subspace U⊆Hom_A(P,N), let F_U(X) be the quotient of T(X) by the common kernel of all maps

    T(X) → T(P) → U*,           induced by A-maps X→P.

Composition makes this kernel a subfunctor. It preserves direct sums by the coordinate argument, hence so does the quotient. On Gᵢ its dimension is cᵢ(U), as follows by dualizing the family of maps out of the finite-dimensional T(Gᵢ). Since T(V)=0, the map T(K)→T(P)⊗B is onto. After projection to U*⊗B it factors through F_U(K): composing with all coefficient functionals on B kills the defining common kernel. The induced B-map is still surjective, proving the remaining inequality.

For the fixed list of types and finite tests only finitely many distinct integer rows occur in (4). Impose the first four conditions and nonnegativity as rational linear constraints. The strictly positive quotient dimension in (4) permits a rational solution with the same strict inequality. For instance minimize the total kernel dimension on this rational polytope, which is compact by the condition at L=P. Take a rational vertex.

For the resulting integral copy counts, the three scalar matrix spaces have no shrunk subspace over k by the block proof of the finite quotient criterion. This remains true geometrically even if k is imperfect. In detail, if a space of operators is nonshrinking on all native subspaces, the diagonal action of the same operators on an arbitrary finite direct sum of copies is nonshrinking. For a subspace in a sum, project to one coordinate and intersect with the complementary coordinates. The image span projects onto the image span of that projection and contains that of the intersection in its kernel. Induction gives the dimension inequality. A shrinking subspace defined over a finite extension would give a shrinking native subspace for this diagonal action after restriction of scalars. A geometric shrinking subspace and its image span are defined over some finite extension. The finite quotient criterion now constructs a finite witness, over the original field by density or finite restriction. With bounds on dim P and on the kernel summands it gives its explicit finite dimension bound as well. This proves the assertion from (1).

## Proper presentations over the original field

For finite M,N with Hom(M,N)=0, any witness of arbitrary dimension gives a unital map A→B as above, with V=B a witness and k acting centrally. For left modules apply the rank theorem in the opposite convention. It gives B⊗_A M=0=DₖN⊗_A B, and adjunction and duality give the two Hom vanishings. This input uses the known finite-field case. [Normalized matrix ranks](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md#finite-fibres-and-the-ring-of-matrices)

Let G be a finite generator, meaning A∈add G, and put g=dim G. The right B-module Hom_A(G,V) is a direct summand of Bᵍ, by its finite matrix equations and regularity. Choose at most g generators, padding with zeros, and evaluate them to get a bimodule map

    Gᵍ⊗ₖB → V,          (gⱼ⊗bⱼ)ⱼ ↦ Σ φⱼ(gⱼ)bⱼ.

It induces a surjection on Hom_A(G,−): the coefficients bⱼ of any map G→V define the lift to the displayed domain. Because A∈add G the map itself is surjective. Let K be its kernel. If pd_Γ Hom_A(G,V)≤1, then Hom_A(G,K) is projective as a right Γ-module, by its exact sequence with middle term a direct sum of regular right Γ-modules. It follows that K∈Add G. To see this, realize that projective module as Hom_A(G,J) for J∈Add G by splitting its idempotent in a free sum. Every Γ-map from Hom_A(G,J) to Hom_A(G,K) comes from an A-map J→K, first for free sums of G and then for split summands. The map realizing the isomorphism induces an isomorphism on Hom_A(A,−), hence is itself an isomorphism. Condition (1) now applies with P=Gᵍ.

Suppose G also cogenerates, so DₖA∈add G, and gl.dim Γ≤3. Every A-module X embeds in Homₖ(A,X), a sum of copies of DₖA. Embed its cokernel in another such sum. This gives 0→X→I₀→I₁ exact at X and I₀, with I₀,I₁∈Add G. Applying Hom_A(G,−) exhibits Hom_A(G,X) as a second syzygy over Γ. Global dimension at most three implies pd_Γ Hom_A(G,X)≤1, also for arbitrary X. Indeed arbitrary Γ-modules have a finite radical filtration, with each layer a direct sum of simples. Bounds for the projective dimensions of the finite simples hold for their sums and for the successive extensions. Apply this to X=V. The resulting finite witness has a dimension bound in the four integers d,m,n,g because dim P=g² and every Gᵢ has dimension at most g. Over a finite ground field the finite-field version of that bound applies.

A bicompact pair lacks finite witnesses. If it were not functorially finite it would have a witness of arbitrary dimension. The result just proved excludes that possibility, proving the theorem. [The common-orthogonal characterization](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#2-the-criterion)

## A quantitative obstruction in relative degree two

Here G can be any finite generator over k. Put Γ=End_A(G), J=rad Γ and g=dim G. For a finite witness W of dimension w set

    t = dimₖ Tor₂^Γ(Hom_A(G,W),Γ/J),      P=Gᵍ,        a=g².

No cogenerator or global dimension hypothesis is imposed. Choose a k-basis of Hom_A(G,W), of size at most gw, to obtain an epimorphism Pʷ→W inducing a surjection on Hom_A(G,−). With K its kernel and Y=Hom_A(G,K), dimension shifting gives t=dim Tor₁^Γ(Y,Γ/J). Take a minimal right Γ-projective presentation of Y. Its two terms have the form Hom_A(G,J₁)→Hom_A(G,J₀) with J₁,J₀∈add G. The top of its first projective term Hom_A(G,J₁) has dimension t since tensoring the minimal resolution with Γ/J kills all its differentials. Hence J₁ has at most t indecomposable summands counting multiplicities, and dim J₁≤gt. Realize the presentation by J₁→J₀→K. It is exact at J₀ and K since it is so under Hom_A(G,−) and A∈add G.

The composite j:J₀→Pʷ has cokernel W and kernel H′ of dimension at most gt. Write J₀=⊕Gᵢ^(w xᵢ) with normalized rational xᵢ≥0. These multiplicities satisfy the following relaxed quotient inequalities at λ=g max(1,m,dm)t/w, with the same notation as in (4):

    Σ xᵢ aᵢ(L) ≤ dim L+λ,                  Σ xᵢ eᵢ(J′) ≤ dim J′+λ,
    Σ xᵢ cᵢ(U) ≥ dim U,                   |Σ xᵢ hᵢ−h₀| ≤ λ,
    Σ xᵢ dim Gᵢ ≤ a−1+λ.                                                   (5)

Indeed j takes all the defining inverse-image spaces for L into Lʷ, with kernel of dimension at most gt. On Ext¹(M,J₀) the kernel of the induced map lies in the image of Ext¹(M,H′), since Ext¹(M,K)→Ext¹(M,Pʷ) is injective. This costs at most dmgt dimensions, using a projective epimorphism Aᵐ→M. The difference of the two Hom dimensions at J₀ and K lies between −dim Ext¹(M,H′) and dim Hom(M,H′). The actual outgoing restriction to J₀ is injective because its kernel is Hom(W,N). Finally dim J₀=(a−1)w+dim H′. These arguments work for all geometric subspaces after extension of the entire sequence, or just for native subspaces followed by the diagonal descent argument.

Minimize λ≥0 subject to (5) and x≥0. There are finitely many distinct rows. The minimum is attained at a vertex, by the bound on Σ xᵢ dim Gᵢ at bounded λ. If it is zero, the exact quotient criterion gives a witness through the dimension bound for P and the list of Gᵢ. More explicitly take B₀=aCS from the [bound on kernel types and multiplicities](2026-11-18-171309-bounded-first-syzygy-summands-give-uniform-witnesses-over-every-characteristic.md#how-many-kernel-types-are-needed) with b=g and with the indicated field-size factor in the finite-field case. If the minimum is positive, at most g+1 variables are positive including λ. With e=dim Ext¹(M,P), h=dim Hom(P,N), h₀=dim Hom(M,P), the absolute values of every coefficient and right side are bounded by

    F=max(1,a,e,h,h₀,g(1+m+dm+n)).

By Cramer's rule the positive minimizing λ is at least 1/((g+1)!F^(g+1)). Therefore in the absence of a witness through the stated bound, every finite witness satisfies

    t / dim W ≥ 1 / (g max(1,m,dm) (g+1)! F^(g+1)).

The constants are uniform for fixed input dimensions and dim G, since e≤dma, h≤an and h₀≤am. One may choose different generators of the bounded dimension on different fibres. Taking G=A gives the ordinary second Betti obstruction, and applying the same statement over the opposite algebra gives its injective counterpart.

## Canonical implications

A failure over any field must have native representation dimension at least four. More locally, each matrix rank witness V=B for such a failure has pd over End_A(G) of Hom_A(G,V) at least two for every finite generator G. In an unbounded sequence of the reduced finite-field tests, all finite witnesses have uniformly positive normalized second Betti numbers for every choice of generator of bounded dimension, on both sides. Excluding this simultaneous relative degree-two obstruction in higher representation dimension remains open.
