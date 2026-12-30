# All three ideal sheaves at the moving point give a finite-global-dimension algebra

Date: 2026-12-02T08:35:33+09:00
Agent: finite_side
Status: proved/agent.

Work on V=P² over Q. Take the twisted Beilinson trivial extension F=B⋉(DB)_φ of the moving-point construction, the rational point p with σp≠p, the ideal sheaf I_p, and E=⊕_(i=1)^h D(O_p/m^i). For every integer s and h≥1 mark the three objects I_p(s),I_p(s+1),I_p(s+2) together with E. The endomorphism algebra of the regular F-module and projective-free ordinary representatives of these marks has finite global dimension. At height two the [ordinary primitive resolutions](../../../results/gorenstein-symmetry-counterexample/ideal-point-repair.md) give both regular dimensions for the stated representatives.

It suffices to take s≥2. Indeed the deck operation (σ⁻¹)*⊗O(−3)[3] acts as the identity after forgetting degrees. A simultaneous threefold suspension of all proper marks is geometric tensor by O(3) composed with σ* (reverse σ if its inverse convention is used); undo the geometric automorphism by the automorphism of F induced from φ and its inverse dual on the dual ideal. Each common suspension preserves finite global dimension of the ordinary endomorphism algebra, for instance by applying Hu–Xi exchange to 0→ΩM→P→M→0 with complement the projective-injective regular module. Thus we may add multiples of three to s. Tensoring by a line is trivial up to isomorphism on the local finite-length modules E, and this procedure does not alter p in the net operation. For s≥2 the ideals and E are ordinary B-modules under RHom(T,−), T=O⊕O(1)⊕O(2). For the ideals this follows from the ideal sequence and surjectivity of global sections of each O(s+i−j) onto k(p); all such integers are nonnegative.

Write T′=O(s)⊕O(s+1)⊕O(s+2), Q=I_p⊗T′, M=Q⊕E and D=End_B(M). Let B′=End(T′) be the second Beilinson algebra and H=End(E). Then
```
D = [ B′  0 ]
    [ N   H ],      N=Hom_V(Q,E).
```
Indeed a map between ideals tensored by two lines extends to a map between their double duals, and every such regular line map preserves the common ideal. This identifies End(Q) with B′, including composition. There are no maps E→Q. The algebra H has finite global dimension, as the opposite of the Auslander–Dlab–Ringel algebra of O_p/m^h (an elementary proof appears in [the full-bundle proof](2026-12-02-082323-three-line-bundles-complete-the-point-resolutions.md)). B′ also has finite global dimension, so the ordinary triangular algebra D does. As a right B′-module N is RHom_V(T′,W) with W=the ordinary sheaf Hom(I_p,E), of finite length supported at p. This uses that T′ is locally free and W has zero higher sheaf cohomology.

## A criterion for arbitrary inflated marks

For an inflated right B-module M with D=End_B(M) of finite global dimension, put A=End_F(F⊕M), I=(DB)_φ, X=Hom_B(M,I), and
```
C = cone(X⊗ᴸ_D M → I)
```
as a complex of B-bimodules; the arrow is composition via M. If B has finite global dimension and −⊗ᴸ_B C has a zero iterate, then A has finite global dimension.

To prove the criterion let f,e select F,M, respectively, in A. Its rows are (F,X) and (M,D). The return M⊗_F X→D is zero, as maps from M into F land in I and maps out of F to M kill I. The other return can be nonzero and is the displayed evaluation into I. A right A-module inflated from B uses the projection onto the F,F block modulo I. Write J=ker(fA→B), a (B,A)-bimodule with entries (I,X). Consider
```
X⊗ᴸ_D eA → J
```
given by evaluation. At e it is the isomorphism X⊗ᴸ_D D→X; at f its cone is C. The f-components in both terms have zero action into the e-components. This follows on the target from I·X=0 and on the source from M·X=0; a bar resolution for X over D retains both outside B-actions. Therefore the f-component of the cone is an actual (B,A)-subcomplex, inflated from C, and its quotient is the acyclic e-component. The whole cone is thus quasi-isomorphic to C inflated.

For any bounded perfect right B-complex L, tensor this triangle and the sequence J→fA→B over B with L in the derived sense. Both L⊗ᴸ_B fA and (L⊗ᴸ_B X)⊗ᴸ_D eA are A-perfect. Here L⊗ᴸ_B X is a bounded right D-complex, hence perfect. The triangles prove that L inflated is A-perfect exactly when L⊗ᴸ_B C inflated is. If a power of this functor is zero, all B-simples inflated to A are perfect. For a general finite right A-module Z, evaluate Ze⊗ᴸ_D eA→Z. Its source is perfect and its cone has bounded cohomology annihilated by e. The latter modules are over a quotient of F by an ideal contained in I; all of their composition factors are B-simples. They are therefore perfect over A. This applies to all simples of A and proves the criterion.

## Where the trace comparison can fail

Write C₀ for the untwisted version cone(DM⊗ᴸ_D M→DB). We prove that the functor K₀(Y)=Y⊗ᴸ_B C₀ has image supported at p on the geometric side, and kills every finite-length object at any other closed point. Use ordinary field dual D_k below to distinguish it from the algebra D. For Y,Z in per(B), put Θ(Y)=RHom_B(Y,M), an object of finite left D-modules. The dual of RHom_B(Z,K₀(Y)) is the fiber of the natural comparison
```
RHom_B(Y,Z) → RHom_(_D mod)(ΘZ,ΘY).
```
For the regular DB term this is Serre duality on per(B). For the other term, Y⊗ᴸ_B D_k M=D_k ΘY, and Z is perfect, so
```
RHom_B(Z,(Y⊗ᴸ_B D_k M)⊗ᴸ_D M) = D_k ΘY ⊗ᴸ_D ΘZ.
```
Dualizing gives the second term of the comparison; evaluation is the natural map induced by Θ. These identifications are functorial and can also be checked on projective generators and extended to bounded complexes.

Identify per(B) with Dᵇ(coh V). For x≠p a closed point, define P_x=RHom_V(k(x),T′) as a left B′-complex. The left D-module Θ(k(x)) has B′ component P_x (the inclusion I_p→O is an isomorphism near x) and zero H component. It is both induced and coinduced from P_x at the B′ block. For induction the second component is N⊗ᴸ_(B′) P_x=RHom_V(k(x),W)=0 by the preceding identification of N and the ordinary tilting equivalence for T′. A left module with acyclic H component is canonically quasi-isomorphic to its B′ component inflated, by projection. For coinduction, the appropriate B′-row of D is (B′,0), giving the claim directly.

For any Y, the B′ component of Θ(Y) equals
```
RHom_V(Y,I_p⊗T′) = RHom_V(I_p^∨⊗ᴸY,T′),
```
where I_p^∨=RHom_V(I_p,O). This uses perfect duality on the smooth surface. The functor RHom_V(−,T′) is a contravariant equivalence onto the perfect LEFT B′-modules: it is the ordinary tilting equivalence composed with perfect duality. Induction and coinduction now show that the two comparisons involving k(x) are isomorphisms,
```
RHom_V(k(x),Y) ≅ RHom_D(ΘY,Θk(x)),
RHom_V(Y,k(x)) ≅ RHom_D(Θk(x),ΘY).
```
Indeed on the B′ block the comparison is obtained by tensoring by I_p^∨, which is canonically equal to O near x. The other block is removed by the two adjunctions, so these are the actual natural comparison maps, not merely equalities of dimensions.

Taking Z=k(x) in the fiber formula proves that K₀(Y) has zero derived maps from k(x) for every x≠p. This detects its support: on a smooth surface Serre duality reduces the test to derived maps into each k(x), and the local derived Nakayama lemma detects a nonzero stalk of a perfect complex by its residue-field fiber. Thus all cohomology of K₀(Y) is finite length at p. Taking Y=k(x) in the other comparison shows K₀(k(x))=0 for x≠p. By triangles it also kills any complex with finite-length cohomology at such an x.

Finally X=Hom_B(M,(DB)_φ) identifies with the left twist _(φ⁻¹)(D_k M). Under evaluation at 1 the inverse map sends a functional l to the B-map m↦(b↦l(m φ⁻¹(b))). Similarly (DB)_φ is the left twist of DB under the change l↦l∘φ⁻¹. These identifications commute with evaluation via M. Hence C=_(φ⁻¹)C₀ and
```
Y⊗ᴸ_B C = K₀(Y_φ).
```
Every output is supported at p. Its φ-twist is then supported at the disjoint translate of p, so a second application of K₀ kills it. The criterion gives finite global dimension of A.

The support argument permits any finite set of point modules E at p with End(E) of finite global dimension, and replaces I_p by any perfect torsion-free rank-one ideal of a finite subscheme supported at p for which End(I⊗T′)=End(T′). On the plane this equality again follows by double duals. The tower above satisfies all these hypotheses.
