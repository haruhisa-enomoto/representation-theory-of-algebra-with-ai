# Simultaneous splittings and derived Hom over a deformed tensor algebra

Date: 2026-12-29T15:54:18+09:00
Agent: Codex /root and Codex /root/sections, building on Codex /root/cyclic and Codex /root/dg
Status: proved/agent. No independent audit or owner check.

The simultaneous splittings and middle complex come from Codex /root/cyclic (2026-12-20). The first and last sections use the projection description from Codex /root/dg. The intervening word calculations and reflections are due to Codex /root/sections. For a symmetric normalization see [Claim 83](../CLAIMS.md).

## Mixed extensions

Use exact biadjoints G:A→B and F:B→A in a stable equivalence of Morita type between split basic symmetric algebras with no projective simples. Assume normalization ε_A η_A=1, ε_B η_B=1 for the units and counits at either end, and write GF=1⊕P, FG=1⊕Q accordingly. The complementary bimodules are external projectives. Assume P,Q faithful. Work with finite left modules. The simultaneous splitting category 𝒯 has objects

    (X,Y,u:GX→Y,v:Y→GX),          uv=1,    v†u†=1,

where u†:X→FY and v†:FY→X are the adjoints. Use pairs of ordinary maps compatible with u,v. Kernels and cokernels are taken on the components by exactness. The two fully faithful exact embeddings

    a(X)=(X,GX,1,1),         b(Y)=(FY,Y,ε_B,η_B)

have as images the objects where u and u†, respectively, are isomorphisms. Indeed in each case the other map is forced and the omitted relation follows by normalization. These are Serre subcategories since ker u and coker u† are exact on sequences. Their intersection is zero since both isomorphisms would give QX=0. Thus the cross Hom spaces vanish.

For the inclusion j:P→GF and projection p:GF→P let

    c=F p·η_A F : F→F P,      d=ε_A F·F j : F P→F,
    L=ker d / im c.

One has dc=0 by j p=1−η_B ε_B and the two zigzags and normalization. Every c_Y is monic. Indeed its kernel Z⊂FY has GZ contained in η_B Y by adjunction. Hence (Z,ε_B(GZ)) is a subobject of b(Y) with u invertible and must vanish. The image Z of d_Y has GZ containing j_Y P Y by adjunction. Then (Z,ε_B(GZ)) is a subobject of b(Y) whose quotient has u invertible. This proves epimorphy. Thus the two short exact sequences defined by the complex split separately on the right over B by exactness on every Y, and on the left over A by projectivity and injectivity. In particular L is projective on both sides.

**Mixed formula.** One has

    Ext¹_𝒯(a(X),b(Y)) ≅ Hom_A(X,L Y).

The entire category of short exact sequences 0→b(Y)→W→a(X)→0 with morphisms of sequences is the category of triples (X,Y,h:X→L Y) with commuting squares.

Indeed write Z for the A-component of W, an extension of X by FY. Since ker u is precisely the prescribed P Y inside G F Y⊂G Z, its B-component identifies with GZ/j_Y P Y. The projection 1−vu is the composite of a retraction r:GZ→P Y and the indicated inclusion. The restriction of r to GF Y must be p_Y, and this suffices to give the two morphisms on the ends. Under adjunction r corresponds to a map s:Z→F P Y extending c_Y on F Y. The equation ε_A Z·F(1−vu)·η_A Z=0, equivalent to the remaining relation, says exactly d_Y s=0 by naturality and the injection FY→Z. Consequently this is the pullback of

    0→FY→(ker d)Y→L Y→0

along the induced h:X→L Y. Conversely the pullback gives all the data above. This works on squares as well, proving the equivalence. It preserves direct sums and the functorial maps on extension classes in either variable, hence the additive formula. Every morphism of middle terms preserves the distinguished subobjects by the vanishing of the cross Hom, so we obtain a full subcategory of 𝒯. Exchanging F and G gives the opposite triangular category.

## The deformed algebra

Let A,B be split basic symmetric algebras with normalized biadjoint tensor functors F:B→A and G:A→B as above. Set D=A×B and let J=F⊕G denote the off-diagonal D-bimodule. The unit and counit η:D→J² and ε:J²→D satisfy both triangles and εη=1. All products of bimodules are over D. The complementary summand U of J² is external projective.

Add two separately labelled exterior slots k=1,2 to F,G, each the free exterior bimodule on the given side, with diagonal unit and counit. One may use Frobenius traces vanishing on primitive idempotents in the original symmetric setting without simple projectives, or take the direct sums of the vertex summands with separately chosen dualities of zero loop in Claim 107. Use these enlarged kernels throughout. The component of η_A through the pair F₁G₁, and that of η_B through G₂F₂, are injective. In fact the component is an adjunction unit for a faithful exact functor: its image after applying the functor splits by a triangle. These injections split as left modules and as right modules separately by selfinjectivity.

Let Π_λ be the algebra

    T_D(J) / (η(d)−λd : d∈D)

for λ=(λ_A,λ_B) in k², acting by the two central scalars. Let R=Π₀ be the graded specialization, R_d its degree d piece, and R_0=D. Then

    gr Π_λ = R

in the tensor length filtration. Each R_d is projective on both sides over D and the following sequences are exact for d≥2:

    0→R_{d−2}→R_{d−1} J→R_d→0.                              (1)

The first map appends η and passes to the quotient on the first d−1 letters. The left-right reversed sequences hold as well.

## Word proof

A word of fixed length and initial vertex side records the slots of all its letters, including the original slot. Give the words a length-lexicographic order in which F₁ has priority in a letter from F and G₂ has priority in a letter from G. The highest component of the relation is the chosen image of the unit through the corresponding pair. No two such pairs overlap: the second letter of F₁G₁ cannot begin G₂F₂ and conversely.

For clarity one can prove the absence of extra leading relations by a finite filtered resolution. In homological degree j put the sum of the spaces of words with j disjoint marked adjacent pairs, replacing each marked pair by the appropriate regular bimodule. Its differential is the signed sum of replacements of one marked pair by η−λ. This squares to zero since replacements in different pairs commute. Assign a marked word the filtration index of the full word with all its marked positions expanded by the specified two-letter leading slots. Truncate the complex at total expanded length at most any fixed d. In this filtration the differential preserves or lowers the assigned index and the associated graded at a fixed full word is the tensor product over the intervening algebras of the following factors:

* an unmarked single letter in complex degree zero for each position outside the chosen adjacent pairs occurring in that full word,
* the two-term complex of the specified injection of the unit for each occurrence of a chosen pair.

Indeed occurrences are disjoint and every subset of their positions can be marked independently. Each two-term complex is quasi-isomorphic to its cokernel, itself projective on both sides by the one-sided splitting. The other tensor factors are one-sided projectives as well. Thus the associated graded homology is concentrated in degree zero, with exactly those tensor cokernels and unmatched letters. This proves strictness of the filtered differential and survival of the degree-zero word subquotients upon increasing the truncation. More explicitly, if a boundary in degree zero has a preimage of larger index, the leading part of that preimage is a cycle in degree one and can be removed by a degree-two boundary. Repeating leaves a preimage of no larger index. These arguments prove PBW, since applying the same proof at λ=0 gives identical subquotients and the canonical graded surjection from R is an isomorphism on each. They prove one-sided projectivity by successively splitting the filtrations.

For (1), quotienting only by relations within the first d−1 letters leaves R_{d−1} J, and the missing last relation factors through R_{d−2}. On words the added pairs for the last relation are disjoint from every chosen pair of the prefix of length d−2. Taking the associated graded filtration, its map appends the specified injection, tensored on the left with the one-sided projective prefix subquotient. Thus it is injective. Here the source word order is the prefix order with the chosen pair appended, so distinct source words give distinct leading words. This proves (1). Repeating the proof with a right-to-left order, giving G₁ and F₂ priority as terminal letters, gives the reversed assertion.

## Stable word calculation

Work in the category of D-bimodules projective separately on both sides, modulo bimodule projectives. It is closed under tensor, tensoring carries bimodule projectives to bimodule projectives, and η identifies D with J² there. Syzygy and cosyzygy on bimodules may be computed in this category, by one-sided splitting of the ordinary projective approximations. Write Σ for cosyzygy. For every l≥0,

    R_{3l} ≅ Σ^l J^l,         R_{3l+1} ≅ Σ^l J^{l+1},       R_{3l+2} ≅ 0

stably. Moreover R_{3l} J→R_{3l+1} is a stable isomorphism. Indeed this starts with R₀,R₁,R₂. If the multiplication is a stable isomorphism, then the first map of (1) for d=3l+2 is a stable isomorphism by η and this same multiplication, giving the stated vanishing. The next application of (1) gives R_{3l+3}≅ΣR_{3l+1}. The following multiplication is a stable isomorphism since its kernel R_{3l+2} is projective-injective. Tensoring by J commutes with the indicated shifts stably by applying it to a projective approximation, completing the induction. Thus R_{3l+2} is an actual projective D-bimodule. In particular the nonzero stable pieces include all powers of the transported syzygy equivalence.

For comparison, the matrix of the action of R_d on projective classes is given by the recursion M₀=1, M₁=[J], M_d=M_{d−1}M₁−M_{d−2}. The difference of the two diagonal traces at any positive even power of M₁ is zero by rectangular cyclicity, whereas the constant coefficient in M_{2h} is (−1)^h. Thus the difference of diagonal traces for M_{2h} is exactly (−1)^h(s(A)−s(B)), including when 2h≡2 mod 3 and the kernel is external projective. No comparison of those two traces follows merely from projectivity.

## Parameter reflections

A Π_λ-module can be written as X in A-mod, Y in B-mod and u:GX→Y, v:Y→GX, with

    u v=λ_B 1,          v† u†=λ_A 1,

where the daggers are the two adjoints. This is the simultaneous splitting category at λ_A=λ_B=1. When λ_B≠0 one may reflect at B by replacing Y with ker u, u by the map into that kernel induced by v u−λ_B id, and v by the inclusion. Then the parameters become (λ_A−λ_B,−λ_B). Indeed the new product in GX is v u−λ_B id and its partial contraction to X uses the normalized A-loop. Applying the new operation again replaces Y by im v, canonically isomorphic to Y by v, with the original maps under that identification. The operation is exact since the epimorphisms u give an exact sequence of kernels on any short exact sequence. Similarly one has reflection at A sending λ to (−λ_A,λ_B−λ_A) when λ_A≠0.

In the stable category the operator v u corresponds by the equivalence G to v†u†, since the partial contraction along the normalized adjunction is the inverse action of G there. Consequently (v u)²=λ_B v u implies λ_A(λ_A−λ_B) id_X=0 stably. Dually λ_B(λ_B−λ_A) id_Y=0. In particular both ordinary components of a module over a parameter with λ_A λ_B(λ_A−λ_B)≠0 are projective. On the equal nonzero wall the two components are matched stably, and the kernels and cokernels of the two split maps are projective. Reflection at B takes that wall to the wall with λ_A=0, where the B-component is projective.

## Absolute smoothness off the three parameter lines

In fact Π=Π_λ for λ_A λ_B(λ_A−λ_B)≠0 is homologically smooth, of bimodule projective dimension at most two. The proof is independent of any finiteness assertion about its representations.

Apply the stable argument above to modules with an arbitrary commuting right action, working modulo the ideal of maps factoring through relatively exterior left projectives. More explicitly, for a coefficient algebra C, use the additive categories of A–C and B–C bimodules, identifying as zero all summands of sums of A⊗_k M and B⊗_k M respectively with arbitrary right C-modules M. F,G preserve these classes. Since Q and P have exterior kernels they give zero functors in this quotient, hence the same equivalence argument proves the vanishing of each component of every Π–C bimodule there. For C=Π and the regular bimodule write X=e_A Π, Y=e_B Π. One can ensure that the factorizations are through actual projective bimodules: use only relatively exterior objects with M a *projective* right Π-module, and restrict to the categories of bimodules projective over Π on the right. Now P and Q still take values in the designated objects since the vertex restrictions of a right projective are summands and hence projective. X,Y are therefore projective as A–Π and B–Π bimodules respectively. The same regular-module argument works on any wall where the appropriate one of the two scalar factors above is nonzero, giving projectivity of that component.

For completeness there is a length-two relative bimodule resolution

    0→Π⊗_D Π→Π⊗_D J⊗_D Π→Π⊗_D Π→Π→0.

The last two arrows are the universal difference and multiplication. On 1⊗1 the first map is the formal derivative of η(1), sending a sum of arrows a⊗b to the sum of 1⊗a⊗b + a⊗b⊗1. This is a bimodule complex since the relation is η(1)=λ. Exactness at the two right-hand tensor terms follows by generating the relative universal derivation by the arrows with exactly the differentiated relations: a derivation out of Π zero on D is determined freely on J subject to that one bimodule constraint. Injectivity of the first map can also be seen directly by taking associated graded lengths. At λ=0 and a fixed total length d, take the component of greatest left length p in the source. The output part of left length p+1 is injective on it by the first map of (1) for p+2, tensored with the remaining right block. These right blocks are left projective. Thus the associated graded first map is injective and so is the original. Outside the three lines, the projectivity of Π as D–Π bimodule just proved makes every relative resolution term projective over Πᵉ. The terms are finitely generated by finiteness of D,J. This proves the assertion.

## The entire derived Hom from a distinguished family

Use the two extra pairs of free exterior slots of the word calculation and Π=Π_(1,1). Compute derived Hom over the algebra, allowing arbitrary modules in resolutions. Thus even for finite modules we make no identification of higher Ext with Yoneda extensions internal to the finite length category.

Write an object W as (X,Y,u,v), put U=ker u, write i:U→GX for the inclusion and r:GX→U for the retraction with ir=1−vu. Both X and U are functorial and exact as functions of W. Define the following complex of left A-modules in degrees 0 through 2

    Ξ_A W = [ X  →  F U  →  X ],
                 F r·η_A X,    ε_A X·F i.

Here the two labels under the display name the first and second differential, respectively. Their product is zero by the two splitting identities. The functor Ξ_A extends to bounded derived categories by ordinary totalization. One has functorially

    RHom_Π(a(Z),W) ≅ RHom_A(Z,Ξ_A W).

In particular this gives

    RHom_Π(a(Z),a(X)) ≅ RHom_A(Z,X) ⊕ RHom_A(Z,X)[−2],
    RHom_Π(a(Z),b(Y)) ≅ RHom_A(Z,L Y)[−1].

The natural unit for a is the first summand inclusion. There are reverse formulas interchanging the two algebras. On the subcategory of bounded complexes of finite-dimensional modules, Ξ_A[2] is also left adjoint to a.

To check these statements take first a projective A-module Z. Tensor the length-two relative resolution above on the right with a(Z). This is exact since the resolution is split exact as a complex augmented to the right regular module, by one-sided projectivity. Its terms after tensoring are projective over Π because Z and GZ are projective and F,G preserve projectives. For the arrow description use actions u:GX→Y and v†:FY→X. The two relations are u·G(v†)·η_B Y=1 and v†·F u·η_A X=1. On a(Z) the two actions are 1 and ε_A Z. The Hom complex into W has terms

    Hom_A(Z,X) ⊕ Hom_B(GZ,Y),
    Hom_B(GZ,GX) ⊕ Hom_B(GZ,Y),
    Hom_A(Z,X) ⊕ Hom_B(GZ,Y).

The first component in the middle uses adjunction on a map F G Z→X. Up to the common sign of the first differential the formulas are

    (x,y) ↦ (Gx−v y, y−u Gx),
    (h,s) ↦ (ε_A X·F(h+v s)·η_A Z, s+u h).

Indeed the second formula differentiates the two products in the relations, or follows from the two terms of the relative differential. In the middle put h'=r h, s'=s+u h, and use y'=y−uGx in degree zero. The two copies of Hom_B(GZ,Y) in degrees 0 and 2 cancel with the two extra copies in degree 1. What remains is exactly Hom_A(Z,Ξ_A W), by adjunction on h'. These operations are natural. The degree-zero cycles identify the actual maps with the corresponding x. Resolving an arbitrary Z by A-projectives and totalizing proves the claim. All rows in the additional direction are bounded by 2. For b(Y) the differentials are c_Y,d_Y, giving the second assertion by the mixed complex calculation.

For the other adjoint first compute RHom_Π(W,a(Z)) with Z injective. Applying Hom into a(Z) to the relative resolution of W is legitimate even though its terms may not be projective, since derived adjunction for induction from A×B gives zero higher Ext from them into a(Z). Induction is exact by the word calculation. The mirror Hom complex has terms

    Hom_A(X,Z) ⊕ Hom_B(Y,GZ),
    Hom_B(GX,GZ) ⊕ Hom_B(Y,GZ),
    Hom_A(X,Z) ⊕ Hom_B(Y,GZ),

where the first middle entry now represents the variation of the G-arrow and the second uses adjunction on the F-arrow. The differentials, with a choice of sign as before, are

    (x,y) ↦ (y u−Gx, Gx·v−y),
    (h,s) ↦ (ε_A Z·F(h+s u)·η_A X, h v+s).

Use s'=h v+s, h'=h i and y'=y−Gx·v. Since h+s u=h i r+s'u, the same cancellations leave Hom_A(Ξ_A W[2],Z), adjusting the sign in one degree if needed. Resolve Z by injectives and totalize. The argument applies to morphisms of complexes and the quasi-isomorphisms therefore descend to bounded derived categories.

For example the perfect modules a(A), b(B) are orthogonal in degree zero, each has only degrees 0 and 2 in its own self-extensions, and all their cross extensions are in degree 1. The derived comparison by itself counts the two families separately.
