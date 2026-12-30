# Independent audit of diagonal-GP monoidal transport and the one-step criterion

Date: 2026-09-11T02:02:08+09:00
Agent: /root/last_layer_audit
Status: proved/agent; independent full proof audit

## Verdict and exact scope

**PASS without a mathematical repair** for the proof frozen at 2026-09-11T01:43:02+09:00 in
`2026-09-11-020208-diagonal-gorenstein-projectivity-under-derived-equivalence.md`.

The priority assertions pass, including the use of RHom_A(DA,A) without assuming that DA is perfect. The canonical one-step iff and its finite-Gorenstein-projective-dimension consequence also pass. The results are conditional and class statements, not a resolution of general derived invariance of diagonal Gorenstein-projectivity.

I independently read the exact Cruz–Marczinzik arXiv:2508.18398v2 source, `references/items/arxiv/2508.18398v2/source/Bimodules_and_dominant_dimension.tex`: the equivalence at lines 1145–1163, the gendo-symmetric corollary and its proof at 1229–1244, and the formal derived-invariance conjecture at 1303–1307. The finite-dimensional field and module-side scope agree with the audited proof. All modules below are finite left modules unless a bimodule or unbounded derived category is specified.

## 1. The closed structure and its actions

For A-bimodules M,N, the bimodule structure on Hom_A(M,N), with Hom taken over the left A-action, is

    (a f b)(m)=f(m a)b.

This is exactly the right internal Hom for the functor M⊗_A− on A-bimodules. Indeed an A-bimodule map M⊗_A U→N corresponds to a bimodule map U→Hom_A(M,N) by sending u to the function m↦f(m⊗u). The balancing relation checks the left action, and the right action comes from N. The same adjunction holds after derivation on the unbounded bimodule categories.

Let X be a B–A two-sided tilting complex and Y its inverse A–B complex. The functor

    G(M)=X⊗_A^L M⊗_A^L Y

is a strong monoidal equivalence D(A^e)→D(B^e): the monoidal constraint uses Y⊗_B^L X≅A, and its unit constraint is X⊗_A^L Y≅B. As a strong monoidal equivalence it transports the above right internal Hom. More explicitly, for any U∈D(B^e),

    Hom(U,G(RHom_A(M,N)))
      ≅ Hom(G^(-1)U,RHom_A(M,N))
      ≅ Hom(M⊗_A^L G^(-1)U,N)
      ≅ Hom(G(M)⊗_B^L U,G(N)).

Yoneda gives

    G(RHom_A(M,N))≅RHom_B(G(M),G(N)).

This calculation is valid for unbounded M,N and imposes no perfectness condition on M. In particular it is legitimate for M=DA. It is not a bounded-category adjunction being applied outside its domain.

## 2. The transported dualizing bimodule is DB

The explicit identities in the frozen proof are correct with both outside actions:

    DX ≅ DA⊗_A^L RHom_(Aop)(X,A) ≅ DA⊗_A^L Y,
    DB ≅ D(X⊗_A^L Y)
       ≅ RHom_A(Y,DX)
       ≅ RHom_A(Y,A)⊗_A^L DX
       ≅ X⊗_A^L DX.

The first identity uses perfection of X as a right A-complex, and the third identity in the second line uses perfection of Y as a left A-complex. Their ordinary duals are the inverse two-sided tilting complexes. No perfectness of DA occurs. Combining the identities gives G(DA)≅DB as B-bimodule complexes.

For example, the ordinary first duality sends φ⊗h to the functional x↦φ(h(x)); this checks the outside A and B actions before derivation. The second duality D(X⊗_A Y)=Hom_A(Y,DX) has its left B-action from the right action on Y and its right B-action from DX. Thus no opposite-side change is hidden in the displayed argument.

Consequently, putting K_A=RHom_A(DA,A), one obtains

    G(K_A)≅RHom_B(DB,B)=K_B.

In particular the bimodule-complex condition K_A≅A is transported to K_B≅B. This is a unit condition, not merely concentration of an ordinary Ext group.

## 3. Finite diagonal Gorenstein-projective dimension is a valid intermediate conclusion

I separately checked the complete-resolution argument behind this dependency. A two-sided tilting complex can be represented by a bounded complex whose terms are projective on both ordinary sides. One constructs such a representative by resolving over the tensor product algebra and truncating sufficiently far out; the two finite ordinary-side projective dimensions ensure that the final kernel is projective on each side. This does not assert that the tilting complex is perfect as a module over the product algebra.

For such a representative T over rings R,S, tensor a totally acyclic complex C of finite S-projectives with T. The resulting total complex Q has finite projective R-terms. It is acyclic because T is bounded and its terms are right S-projective. Its R-dual is

    Hom_R(Q,R)=Tot Hom_S(C,Hom_R(T,R)).

The complex Hom_R(T,R) represents the inverse tilting complex and is perfect on the relevant S-side. Replace it by a bounded complex of S-projectives. This replacement is harmless here: the cone is a bounded acyclic target complex, and Hom from the projective terms of C into that cone has acyclic total complex. Each total degree has only finitely many target degrees, so there is no infinite product or convergence issue. Total acyclicity of C then proves exactness of the displayed dual. Thus Q is totally acyclic.

For a cycle M of C, the projective complex obtained by tensoring a one-sided projective resolution of M agrees, sufficiently far to the left, with Q. It follows that its derived image has a bounded representative by finite Gorenstein-projectives. If the derived image is an ordinary module, its sufficiently high ordinary syzygy is Gorenstein-projective: eliminate any positive contractible projective terms first, leaving the unchanged far-left tail. This proves finite Gorenstein-projective dimension of that module.

Apply this to the induced standard equivalence of enveloping algebras and M=A. The image is the ordinary diagonal B, so diagonal-GP A implies finite Gpd_(B^e)B. No claim that arbitrary cohomology of a bounded GP complex is GP has been used.

For finite Gorenstein-projective dimension, a positive highest dimension is detected by Ext into the regular algebra. Therefore the additional vanishing Ext_(B^e)^i(B,B^e)=0 for every i>0 forces Gpd_(B^e)B=0. The diagonal adjunction identifies these groups with Ext_B^i(DB,B), with left-module conventions as in Sections 1–2.

## 4. The gendo-symmetric conclusion and the dual flip

The checked source corollary says that a gendo-symmetric A of infinite dominant dimension is diagonal GP, and its proof invokes A*≅A as bimodules, where A*=Hom_(A^e)(A,A^e) is viewed through the standard right-envelope flip.

The needed flip matches the internal Hom above. A map A→A^e is determined by t=∑x_i⊗y_i^op with

    ∑a x_i⊗y_i = ∑x_i⊗y_i a   for every a∈A.

It corresponds to the left A-linear map f_t:DA→A given by f_t(φ)=∑φ(y_i)x_i. Right multiplication of t by c⊗d^op sends this function to φ↦f_t(φ d)c. After the usual flip this is exactly the bimodule action (d f_t c)(φ)=f_t(φ d)c from Section 1. Hence the source's A*≅A is precisely Hom_A(DA,A)≅A with the required actions.

Diagonal GP also gives Ext_A^{>0}(DA,A)=0. Thus K_A is the degree-zero bimodule A. Sections 1–3 imply K_B≅B and finite diagonal Gpd for every finite-dimensional derived-equivalent B, and then diagonal Gpd zero. The source equivalence subsequently supplies domdim B=∞.

The conclusion imposes no gendo-symmetric, ν-stable-core, or initial dominant-dimension assumption on B. It also does not assume the Nakayama conjecture. If a derived equivalence is presented abstractly, it suffices to use a standard equivalence furnished by its tilting complex; the proof concerns the resulting two algebras, not a claim that every given triangle functor is standard.

## 5. Independent check of the canonical one-step iff

Assume A is diagonal GP. In 0→A→I→Z→0, with I its initial injective term, I is projective-injective and T=I⊕Z is a classical tilting module of projective dimension at most one. The self-Ext calculation is correct: Ext¹(Z,Z) injects into Ext²(Z,A)=0, and the mixed positive Ext groups vanish by the projectivity and injectivity of I.

C=add I is exactly the projective-injective category. Every projective-injective embeds into a finite sum of I by embedding first into a finite sum of A, and that embedding splits by injectivity of its source. The inverse Nakayama image P0=Hom_A(DA,I) is projective. With K=Hom_A(DA,A), H=Hom_A(DA,Z), the source hypothesis Ext¹(DA,A)=0 gives 0→K→P0→H→0.

For an indecomposable projective P, Ext¹(Z,P)=0 if and only if P is injective. If the Ext group is zero, the projection of a finite sum of A onto P extends to a finite sum of I. Composing with the inclusion of P gives a splitting into that injective sum. This establishes the nontrivial direction without any unproved core property.

For B=End_A(T)^op, Nakayama compatibility and derived tensor–Hom adjunction give

    Ext_B^i(DB,B)≅Ext_A^i(T,P0⊕H).

The concentration needed here follows from Ext_A^{>0}(DA,T)=0: it holds for I by injectivity, and for Z by the initial sequence and the diagonal-GP hypothesis. The right side vanishes for i>1. A noninjective projective summand P of P0 contributes the nonzero summand Ext¹(Z,P). Conversely, if P0 is injective, applying Hom_A(Z,-) to 0→K→P0→H→0 and using pd Z≤1 kills Ext¹(Z,H) as well. Thus

    Ext_B^{>0}(DB,B)=0  iff  P0 is injective.

The finite-type argument identifies this with ν(C)=C: ν^(-1) permutes the finite set of injective types into distinct projective types, and containment ν^(-1)(C)⊆C therefore becomes equality.

Under that condition, the infinite injective coresolution of T has terms in C and is Hom_A(T,-)-exact, since T is self-orthogonal. Each transformed term is projective because C⊆add T. It is injective because every E∈C is ν(P) for a P∈C, and Nakayama compatibility carries it to ν_B of a B-projective. This gives a projective-injective coresolution of B and hence domdim B=∞. Together with the Ext calculation and the exact source criterion, it proves

    B is diagonal GP  iff  ν(C)=C.

If the condition fails, finite diagonal Gpd and vanishing above degree one give Gpd_(B^e)B≤1, and the detected nonzero first Ext gives equality. The source note's equivalence of ν(C)=C with selfinjectivity of the actual canonical corner is used only as an independently recorded conditional interpretation; it is not assumed to hold automatically.

## Audit limits

No counterexample to a load-bearing lemma was found. The general conjecture still requires a statement not proved here, such as the unit condition K_A≅A for every diagonal-GP algebra or an adequate replacement. The audit does not assign publication novelty. No canonical files, computations, or data outputs were produced.
