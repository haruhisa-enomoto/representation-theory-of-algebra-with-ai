# Multiplication by the degree-two class computes every coefficient after the central extension

Date: 2026-12-08T14:49:24+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent for the coefficient theorem, realization of intervals and periodicity obstruction. The persistence-module decomposition and Gysin sequence have the sources given below.

Let B be a finite-dimensional augmented algebra over a field and S its augmentation line. Suppose its Yoneda algebra is the free associative algebra T(V) on a finite-dimensional space V in degree two. Let A=k⊕(I⊗_B I), I=ker(B→k), and write M for the scalar over A. The [universal central extension](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) gives a surjection A→B with annihilating kernel Vᵛ and self-extension algebra k for M.

**Coefficient theorem.** For a bounded finite B-complex Y, inflated to A, set F_Y=RHom_B(S,Y). There is a triangle of complexes of vector spaces

    (F_Y⊗V)[−2]  →  F_Y  →  RHom_A(M,Y)  →  (F_Y⊗V)[−1].

The first map on cohomology sends f⊗x to the Yoneda composite f x. Equivalently the third term is derived reduction of the right T(V)-module F_Y along T(V)→k. With r=dim V>0 the following are equivalent:

1. M is an ordinary scalar ARC counterexample over A.
2. Ext*_B(S,B) is free as a graded right T(V)-module on its vector space in degree zero.
3. The quotient of the right regular B-module by its S-isotypic socle receives no derived maps from S.

When these conditions hold, Hom_A(M,A) has dimension r+dim Hom_B(S,B), and M has infinite projective dimension. Thus infinite grade of S is the special case in which the regular coefficient has no generators at all.

## Proof and a necessary failure of periodicity

Put Z=M⊗ᴸ_A B. The scalar self-orthogonality of M and field duality give M⊗ᴸ_A M=k. The truncation triangle computed from the annihilating kernel is

    Vᵛ⊗S[1] → Z → S → Vᵛ⊗S[2].

In a basis the components of the last arrow form the basis of Ext²_B(S,S) dual to the kernel. This follows by adjunction from RHom_B(Z,S)=k in precisely the same way as the universal central extension criterion. Applying RHom_B(−,Y) proves the displayed triangle. Choosing cycle representatives of a basis of V gives an augmented quasi-isomorphism T(V)→REnd_B(S), since all of its words freely form the Yoneda algebra. The two-term free left T(V)-resolution of k has multiplication T(V)⊗V→T(V) with its two-extension degree; as a dg resolution the added free summands carry the cochain shift by one. Tensoring by the right module F_Y gives exactly the displayed cone. No formality of F_Y is needed for the triangle.

For Y=B use 0→Vᵛ⊗M→A→B→0. Since M has no positive self-extensions, Ext^i_A(M,A)≅Ext^i_A(M,B) for i>0, and the degree-zero sequence is short exact with kernel Vᵛ. In the coefficient triangle all positive cohomology vanishes precisely when right multiplication is an isomorphism from H^{i−2}(F_B)⊗V to H^i(F_B) for i≥1 (the case i=1 requires H¹=0). Surjectivity follows from the degree-i sequence. For injectivity, a kernel of H^j(F_B)⊗V→H^{j+2}(F_B) contributes in degree j+1 of the cone. Induction in degree gives condition 2. The evaluation Hom_B(S,B)⊗S→B includes the sum of all simple right submodules of type S, since S is scalar. Applying RHom_B(S,−) to that inclusion gives the same free-module comparison on cohomology. This proves the third condition.

If the augmentation of A split as a map of right modules, its splitting element a with augmentation one would annihilate the augmentation ideal on the right. But for any nonzero h in the kernel of A→B one has ah=h, a contradiction. A nonprojective module of finite positive projective dimension over a finite-dimensional algebra has a nonzero top-degree Ext into the regular module, by minimality of its resolution. This proves the assertion on projective dimension.

There is a useful intrinsic obstruction even when the algebra of self-extensions is free. Under the three conditions, the displayed arrow S→Vᵛ⊗S[2] cannot be an isomorphism in the singularity category D_sg(B). Otherwise its shifted cone Z would be perfect. Its B-dual is then perfect and concentrated in degree zero by the coefficient theorem, hence is an ordinary left module L of finite projective dimension (or zero). Perfect biduality gives Z=RHom_{Bᵒᵖ}(L,B), which has no negative cohomology. This contradicts H⁻¹(Z)=Vᵛ⊗S. In particular a genuinely periodic simple with Yoneda k[x₂] cannot work. Its period would be even and the stable isomorphism given by the periodic resolution would represent a nonzero scalar multiple of a power of x, making x invertible in D_sg(B). For example the radical-square-zero oriented two-cycle has the correct polynomial self-extensions, but its regular coefficient is k in degree zero with x acting by zero. Its central extension has an extra regular Ext¹.

## Birth and death of a coefficient class

For one generator x of degree two, multiplication by x on H*(F_Y) gives two ordinary persistence modules, on the even and the odd degrees. When Y is an ordinary finite module they start in nonnegative degrees and every individual space is finite dimensional. The interval decomposition therefore applies, including to infinite families of locally finite bars. On an interval beginning in degree d and lasting b successive powers of x, derived reduction contributes one class in degree d and one in degree d+2b−1. For an interval lasting forever it contributes only the degree-d class. This follows directly from the cokernel and kernel of x in the long exact sequence. In the regular coefficient the ARC condition says exactly that every interval starts in degree zero and lasts forever; the empty collection is allowed. Zomorodian and Carlsson use modules over a polynomial ring to describe finite persistence, and Crawley-Boevey proves interval decomposition in the pointwise finite-dimensional case (Theorem 1.1, local arxiv-source.tex lines 86–128). [Computing Persistent Homology](https://doi.org/10.1007/s00454-004-1146-y) · [Decomposition of pointwise finite-dimensional persistence modules](https://arxiv.org/abs/1210.0819v3).

Every finite choice of these bars occurs over one fixed all-field polynomial seed B whose scalar has infinite grade. For the infinite interval starting in degree zero take Y=S. Replacing any coefficient Y by Ω^dY shifts the entire answer by d, since the intervening projectives have zero derived maps from S. For the interval starting in degree zero of length b≥1, choose a map Ω^{2b}S→S representing x^b and push out the defining syzygy sequence. This gives an ordinary finite module Y_b sitting in

    0 → S → Y_b → Ω^{2b−1}S → 0.

Upon applying RHom_B(S,−), the connecting morphism is x^b, by the Yoneda definition of this pushout and dimension shifting. Thus H*(F_{Y_b})=k[x]/(x^b). More precisely F_{Y_b} is the cone of multiplication by x^b and is quasi-isomorphic as a k[x]-module to that cyclic quotient. Direct sums of the shifted Y_b and shifted S give any prescribed finite collection. Inflating them to the same A computes all the indicated coefficient groups against the one scalar M.

There is an equivalent geometric description of the unshifted length-b case. Choose a degree-two cocycle on ℂP∞. Sending x to it is an associative quasi-isomorphism from k[x] to the cochains of ℂP∞. Restricted to ℂP^(b−1), its cochains form the module k[x]/x^b in the derived category: the generator is the constant cochain, its bth power is a coboundary and the two-term free resolution of the cyclic module maps to these cochains by choosing that cobounding cochain. The cone of multiplication by x is the Gysin triangle of the tautological complex line bundle by the Thom isomorphism. Its sphere bundle is the Hopf circle bundle with total space S^(2b−1). Thus the two classes at 0 and 2b−1 are computed by the same multiplication map in the two constructions. For b=1 the total space is the circle over a point. The identification concerns complexes and their coefficient exact sequences. Hatcher's local Benson edition gives the projective-space cup ring in Theorem 3.12, printed pp. 210–212, and the Gysin sequence of an oriented sphere bundle in §4.D, printed pp. 435–437. [Hatcher, Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html).

One may also make any chosen finite barcode the extra regular coefficient. Take the triangular algebra B'= [[k,Y],[0,B]] with S supported at the lower corner. This simple has a resolution on lower-corner projectives alone. Its self-extensions are still k[x]. Its two regular coefficient blocks restrict on that resolution to Y and to the regular B, respectively. With the infinite-grade seed this gives precisely F_Y. Applying the universal central extension to B' therefore realizes the indicated births and deaths as its positive regular Ext, while its scalar has no positive self-Ext. In particular arbitrary finite multisets of positive failure degrees are realized using only the infinite bars shifted to these degrees. Infinite bars starting at zero give genuine ordinary ARC counterexamples with any prescribed positive dimension of Hom(M,A) by adding copies of the unshifted scalar to Y.
