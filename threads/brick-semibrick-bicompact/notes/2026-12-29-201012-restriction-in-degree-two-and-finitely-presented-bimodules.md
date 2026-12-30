# The kernel of restriction in degree two at an elementary step

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use an elementary step A ↪ W ↠ S of 2026-12-12-215101 in the simple target F, allowing finite sums of the supplier tensor as in 2026-12-13-061221. Write I=ker(W→S) and W/A≅(T⊗DₖU)^m as A-bimodules. Thus I²=0, T∈t and U∈f. Write Dₖ for vector space duality.

For any S-modules Y,X satisfying Hom_A(Y,U)=0 and Hom_A(T,X)=0 there is an exact sequence

    0→Ext¹_S(Y,X)→Ext¹_A(Y,X)→Hom_{Sᵉ}(I,Homₖ(Y,X))
      →Ext²_S(Y,X)→Ext²_A(Y,X).                                  (1)

The middle arrow measures the action of I on lifts to W. Every A-extension of these ends has a W-lift, unique up to extension equivalence. The next map is induced by the multiplication cocycle of W→S. The statement holds in arbitrary dimensions. It applies to all S-modules Y∈t,X∈f, and also all pairs of modules over any sufficiently late stage or any two F-modules.

Indeed W⊗_A Y→Y is an isomorphism since (W/A)⊗_A Y=0. The sequence A→W→W/A gives a natural isomorphism

    Tor₁^A(W,Y) ≅ (T⊗Tor₁^A(DₖU,Y))^m

on restriction to A. Thus Hom_W(Tor₁^A(W,Y),X)=0 by hypothesis. The triangle from negative truncation of W⊗ᴸ_A Y to W⊗ᴸ_A Y and then to Y gives Ext¹_W(Y,X)≅Ext¹_A(Y,X), and injective restriction in degree two, by adjunction. For W→S the corresponding low degree sequence uses Tor₁^W(S,Y)=I⊗_S Y since I kills Y. This proves (1). To check the description of the maps take a vector-space section S→W carrying 1 to 1, and write λ:I→Homₖ(Y,X) for the prescribed action. On an extension X⊕Y the equation for the off-diagonal block acting on the section is the coboundary equation for the multiplication cocycle followed by λ. The remaining products are automatic by bimodule linearity and I²=0. This agrees up to sign with the low-degree boundary, or proves exactness directly by the same argument as 2026-12-16-081240.

For the tests on late stages use that all sufficiently long simples of both signs have no maps to U and receive no maps from T. For F-modules use the two perpendicular tests. All of this is unchanged over any sufficiently late initial A.

## Exact kernel on the labels

For Y a positive S-label and X a negative S-label, (1) identifies the degree-two kernel precisely with

    Hom_{Sᵉ}(I,X⊗Dₖ Y).

Indeed restriction in degree one is already an isomorphism by 2026-12-12-222204. The formula holds also for arbitrary finite X,DₖY embedding in finite powers of F on their respective sides. In that case X,Y automatically have the required signs by the finite perpendicular tests.

## When a kernel is visible on opposite labels

Take an arbitrary S-bimodule J and use the induced torsion pair (t_S,f_S) in S-mod. The following are equivalent.

* Hom_{Sᵉ}(J,N⊗DₖP)=0 for all positive S-labels P and negative S-labels N.
* J⊗_S t_S ⊆ t_S.
* Hom_S(J,f_S) ⊆ f_S, using the left action by precomposition with the right action of J.

In fact the first condition is equivalent to Hom_{Sᵉ}(J,X⊗DₖY)=0 for all X∈f_S and Y∈t_S. Filter both X,Y by their respective labels using ordinary submodule filtrations, and use left exactness. Apply tensor-Hom adjunction twice.

When the conditions fail for J=I, the kernel of degree-two restriction has dimension at least c|Y||X| at *all* sufficiently long positive and negative S-labels Y,X respectively, and also for arbitrary pairs of modules over sufficiently late stages. For the latter assertion in this generality a correction by ext¹_A(Y,X) is permitted and negligible on the tail.

Indeed fix P,N and nonzero λ:I→N⊗DₖP. For sufficiently long labels of either sign on each side there are joint ordinary surjections Y→P^a and joint monomorphisms N^b→X with a≥c₁|Y| and b≥c₂|X| by the one-sided growth, composition and joint evaluation tests. These maps are S-linear by the automatic linearity at fixed stages since both labels are sufficiently long. The resulting ab maps by composing λ are independent. The same bounds for general modules on a sufficiently late stage follow as follows. Use the B-map growth argument with normalized Hom dimensions on a sequence of arbitrary modules over later stages, as in 2026-12-16-171203. The two eventual vanishings there hold on their simples, hence on the modules. All nonzero Y→P are epic since every proper submodule of P belongs to f, and all nonzero N→X monic by the opposite test, as all proper quotient or submodule dimensions are bounded and the strict weight tests are uniform there. Explicitly, any nonzero map from Y to an f-module of size ≤|P| would be nonzero on a simple subquotient of Y from the chosen stage, impossible by the size of its simple restrictions and the negative relative simple test. Argue dually. Now use the elementary incidence bound on disjoint images as in the same note. The ext¹_A term of (1) is negligible by the uniform subquadratic estimate, 2026-12-20-045701. It suffices also to compare this term to ext¹_B by automatic A-linearity of B-splittings on sufficiently late stages.

For sufficiently late elementary steps the following numerical **sufficient criterion** ensures failure of the three conditions for J=I≠0. In original coordinates let C_I=(dim e_i I e_j). Then

    θᵀ C_I θ < 0    suffices.

To prove this take a lower integral sequence g/s approaching θ strictly from below, with g in full chambers. The induced modules M_g^S are in t_S. Induce the projective resolution of M_g to W and S. The duals of the right regular modules lie in t, also for W by the two signs on I of 2026-12-20-051413. Consequently both induced complexes are projective resolutions by the strict tests. The tensor of the same resolution by I is exact in degree −1 and gives

    [I⊗_S M_g^S]=C_I g,        |I⊗_S M_g^S|=g[Dₖ I]>0

using the right module structure on I. Thus if the three conditions held, θᵀ C_I g would be positive eventually. A strictly negative value at θ makes this impossible. This argument permits equality at θ, since θᵀ C_I has nonpositive coordinates.


The side signs alone do not give a simultaneous tensor quotient for an arbitrary J. For example J=S satisfies the three conditions by torsion orthogonality.

## A bimodule test intrinsic to F

The three conditions for J are also equivalent to each of

* Hom_{Sᵉ}(J,F⊗ₖF)=0 for the outer actions.
* F⊗_S J⊗_S F is finitely generated as a left F-module.
* F⊗_S J⊗_S F is finitely generated as a right F-module.

If J preserves t_S, then F⊗_S J⊗_S(F/S)=0, since F/S is a directed union of t_S-modules and extension of scalars to F kills all such modules. Hence F⊗_S J already maps onto the displayed bimodule. This gives finite generation on the left. Use the equivalent opposite condition on Dₖ f_S for the right statement. Indeed Dₖ(DₖX⊗_S J)=Hom_S(J,X) for X∈f_S.

Conversely, if the first condition of the preceding section fails, choose a nonzero map J→N⊗DₖP as there. Embedding the two labels on their respective sides of F gives a nonzero map J→F⊗ₖF. Any such map extends by adjunction to a nonzero F-bimodule map from F⊗_S J⊗_S F to F⊗ₖF. Finite sums of this map followed by right multiplications in Fᵉ give a surjection from finitely many copies onto Fᵉ, since Fᵉ is simple over the algebraically closed field as proved in 2026-12-16-081240. This precludes finite generation on either side.

In particular the following dichotomy is unconditional for the elementary step.

1. Either the bimodule F⊗_S I⊗_S F is finitely generated on both sides, and restriction in degree one is bijective and in degree two injective on t_S×f_S.
2. Or a finite sum of copies of the bimodule has Fᵉ as a direct summand, and the kernel in degree two has a uniform quadratic lower bound on all modules over sufficiently late genuine stages.


In the first alternative the degree-two kernel is **uniformly subquadratic** on modules over sufficiently late stages. More generally for every finite S-bimodule J preserving t_S the quotient

    dim Hom_{Sᵉ}(J,Homₖ(Y,X)) / (|X| |Y|)

tends uniformly to zero on pairs X,Y of nonzero modules over late stages.

Indeed for a fixed A⊇S there is a stage A'⊇A such that every tensor 1⊗j⊗a, j∈J and a∈A, belongs to the left A'-span of 1⊗J⊗1 in A'⊗_S J⊗_S A'. The asserted membership holds over F by the surjection from F⊗_S J above. Descend the finite coefficients and finite number of tensor equalities for bases. For X,Y over A' evaluate these relations under the A'ᵉ-map induced by any Sᵉ-map u:J→Homₖ(Y,X). They show u(j)(a y) is a sum of vectors b u(j')(y) with b∈A'. Thus u is determined by the values of a basis of J on a list of A-generators of Y. Such a list can be chosen with at most |Y|/d(A) elements where d(A) is the least dimension of an A-simple, by taking one lift of a generator per composition factor. The normalized dimension above is therefore ≤|J|/d(A) on this whole tail. Let d(A) tend to infinity.

Conversely, if J fails to preserve t_S, the joint compositions with λ used earlier show the same normalized dimension is bounded below by a strictly positive constant on the tail. This argument works for all J, independently of an elementary step.

### Arbitrary finitely presented F-bimodules

Every finitely presented module over Fᵉ is either finitely generated on both sides separately, or a generator over Fᵉ, and the two possibilities are exclusive. Indeed descend a finite presentation matrix to some Sᵉ and call its cokernel J. The module is F⊗_S J⊗_S F by right exactness. Apply the dichotomy just proved. The associated test on all sufficiently late modules, using any one descended matrix, is independent of this choice by the intrinsic formulations.

### Finiteness on one side

Any F-bimodule finitely presented on either side is finitely generated on the other. Suppose L is finitely presented on the right, and restrict the left action to B. Then L is finitely presented as a B–F bimodule. Explicitly use the right presentation and the finitely many equations expressing the B-action on the right generators via the same generators. The quotient is generated over the right by the same generators and has inverse via the right presentation. Now F⊗_B L→L is invertible by ring epimorphy. Consequently L is a finitely presented Fᵉ-module and the dichotomy gives finite generation on the other side.

In particular for every unital k-algebra map φ:F→Mat_m(F), the left module of columns F^m with action via φ is finitely generated over F. It is free of finite rank on the right, with commuting actions. This applies to every unital endomorphism as a special case.

The centralizer Z of φ(F) in Mat_m(F) is finite dimensional over k. In fact view Mat_m(F) as a left F-module through φ and let r be any finite number of left generators, which exists by the preceding paragraph. Then dim Z≤r. Multiplication F⊗ₖ Z→Mat_m(F), with F acting via φ, is injective. Otherwise choose a nonzero relation Σ φ(x_i)z_i=0 involving as few independent z_i as possible. Normalize a nonzero x₁ to 1 by taking a finite sum of left and right multiples from F, possible by simplicity. Commutation with φ(F) then gives shorter relations, so every other coefficient is central in F, hence scalar. This contradicts independence. Thus each independent list in Z yields an injection of a left free module of that rank into Mat_m(F). Lift it through F^r→Mat_m(F) by projectivity. The resulting injection is given by a matrix at a finite stage. Restricting it to the free modules over that finite stage gives the claimed bound by ordinary dimension.
