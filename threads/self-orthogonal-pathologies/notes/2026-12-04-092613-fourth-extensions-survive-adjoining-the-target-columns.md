# Fourth extensions survive adjoining the target columns

Date: 2026-12-04T09:26:13+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be the six-simple algebra with r≥2 marked bricks. In its diagram model let U_z=(0,P_z) be the original target column at a vertex z of the three-vertex coefficient algebra B. For every subset J of these vertices, the algebra Γ=End_A(A⊕U), where U is the sum of the U_z for z in J, has global dimension at least four. This includes the two vertices joined by the Kronecker arrows. Each such enlargement preserves the marked modules and their derived Hom. [Six-simple algebra and notation](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) · [Generator enlargement](2026-12-04-090759-adjoining-a-module-to-remove-fourth-extensions.md)

Write V for the sum of the induced source projectives, E=Ext¹_A(⊕U_z,V) for the top cohomology of the crossing bimodule viewed on the target, and Dᵢ=(Xᵢ,0) for the pure source module. We use the known ordinary lifts Nᵢ of the induced source columns on Xᵢ. The earlier calculation gives dim Ext⁴_A(Dᵢ,Nᵢ)=2(r−1). [Fourth extension calculation](2026-12-04-091047-rank-of-the-fourth-extension-obstruction.md)

## The target block of the Auslander–Reiten translate

As a target B-module, E is faithful. Each Xᵢ is a quotient of a finite sum of copies of E by the inverse Serre calculation in the six-simple construction. The sum of the Xᵢ is faithful. Each idempotent acts nontrivially, the aₗ and the paths baₗ are detected in their respective coordinates, and the two arrows b,c are distinguished by their values at two distinct slopes. It follows that no nonzero map between sums of U_z factors through an A-projective. Indeed Ext¹_A(−,V) kills such factorizations and its action on these columns is the faithful action just described.

The ordinary projective presentation of U_z has length one. Write S_A for the Serre functor, D_k for vector-space duality and τU_z=D_k Ext¹_A(U_z,A). Applying the Serre functor to that presentation gives the triangle

    (τU_z)[1] → S_A U_z → D_k Hom_A(U_z,A) → .

For every target column U_w one has Hom_A(U_w,τU_z)=0. Indeed Hom(U_w,S_A U_z[−1]) is dual to Ext¹_A(U_z,U_w)=0, and negative Hom between modules vanishes. In degree zero the same triangle identifies Ext¹_A(U_w,τU_z) with the kernel of the map from D_k Hom_A(U_z,U_w) to Hom_A(U_w,D_k Hom_A(U_z,A)). Its dual is the evaluation map with image the maps U_z→U_w factoring through projectives. That image is zero. These identifications are natural in w. Thus evaluation of τU_z on the original target block has only its first cohomology, the coefficient injective I_z. Its target complex is I_z[−1].

Now Extᵖ_A(Dᵢ,τU_z)=0 for p≥3. In the diagram mapping fiber the only vertex term is RHom_B(Xᵢ,X_{τU_z}), which vanishes above two since the source block is ordinary. The crossing term is the fiber of

    RHom_B(Xᵢ,I_z[−1]) ⊕ RHom_B(σ*Xᵢ,I_z[−1]) → D_k RHom_B(I_z[−1],Xᵢ).

The first two summands are concentrated in degree one. The last complex vanishes above one and in degree one as well, since Hom_B(I_z,Xᵢ)=0 by the injective calculation for the fourth-extension matrix. Hence the crossing has no cohomology in degrees two or higher, giving the assertion.

## Evaluation after adjoining columns

Assume J is nonempty. Put H=Hom_A(A⊕U,−), let L be exact evaluation at the old idempotent, and let i denote inflation from the quotient supported on J. That quotient is C=End_A(U), since the stable and ordinary endomorphism algebras of U coincide. It is the corresponding corner of the coefficient projective category. For a proper J its global dimension is at most one. A two-vertex corner has only parallel arrows in one direction, including the paths from s to v when u is omitted. For full J it is the coefficient algebra in the convention of evaluation on target projectives.

Sum the projective presentations of the columns over J to obtain W→P→U with W,P projective. There is a Γ-projective resolution

    0 → HW → HP → HU → iC → 0.

At the old vertices exactness is the projective presentation. At the new ones the cokernel divides out exactly the maps factoring through projectives. Thus Extᵖ_Γ(iC,iK)=0 for p>0 and every C-module K, by evaluation of this resolution. Since C has finite global dimension, applying this comparison along finite C-projective resolutions gives full faithfulness of derived inflation. Its essential image consists of bounded complexes whose cohomology is supported on J, by ordinary truncation. Its right adjoint i! on these bounded categories is RHom_Γ(iC,−). On an ordinary Γ-module N this has cohomology in degrees zero through two.

Let M be any ordinary lift of Dᵢ under L. The cone of derived old induction of Dᵢ mapping to M belongs to the essential image of i by evaluation at the old vertices. Write it as iK. For t≥2 its degree −t cohomology at the new vertices is Torᴀ_{t−1}(Dᵢ,Hom_A(U,A)), by evaluating the induction there. Dualizing the presentation W→P→U into A exhibits Hom_A(U,A) as a second syzygy of Ext¹_A(U,A) over the opposite algebra. Hence this Tor is dual to Extᴬ^{t+1}(Dᵢ,τU), which vanishes by the preceding section. Old induction has no positive cohomology, so K has cohomology only in degrees −1 and zero.

If J is proper, Hom_C(K,(i!N)[5]) vanishes in the derived category: for cohomology modules of degrees a in {−1,0} and b in {0,1,2}, the comparison group is Ext_C^{5+a−b}, of degree at least two. Derived old induction is left orthogonal to i. The evaluation triangle

    i(i!N) → N → RHom_A(A⊕U,LN) → i(i!N)[1]

therefore gives a surjection Ext⁴_Γ(M,N)→Ext⁴_A(Dᵢ,LN). This triangle follows from old evaluation and the fully faithful right adjoint of L: the fiber of its unit belongs to the supported subcategory, and the right adjoint of L is right orthogonal to that subcategory. Taking M=HDᵢ and N=HNᵢ proves the lower bound.

For full J, applying Hom_Γ(−,HV) to the displayed resolution of iC gives cohomology only in degree two, where it equals Ext¹_A(U,V)=E. Therefore Ext⁴_Γ(iXᵢ,HV)=Ext²_B(Xᵢ,E)≠0, by the surjection argument in the six-simple construction. Empty J gives the original algebra. In every case evaluation of a marked diagram on U is ordinary, so the derived right adjoint of L lifts it to an ordinary Γ-module and preserves its derived Hom.
