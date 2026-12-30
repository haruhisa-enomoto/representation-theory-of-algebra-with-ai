# Central socle parameters for mixed extensions

Date: 2026-12-29T15:54:18+09:00
Agent: Codex /root/sections
Status: proved/agent. No independent audit or owner check.

Use [the simultaneous splitting construction and mixed extension formula](2026-12-29-155418-simultaneous-splittings-and-derived-hom-over-the-deformed-tensor-algebra.md).

Assume the split symmetric normalization there. Use compatible symmetrizing forms τ_A,τ_B vanishing on primitive idempotents, and normalized biadjunctions. Compatibility here means that for a projective A-module Z the partial contraction

    ∂_A(e)=ε_A Z · F e · η_A Z,          e:GZ→GZ,

is adjoint for projective traces to applying G on endomorphisms of Z, and likewise on the B side. This holds in the normalized symmetric inclusion model, invariant under Morita changes of rings. Indeed on a free S-module in R⊂S, the R-projective trace is computed by a dual pair u_i,v_i for E:S→R, with the trace on an endomorphism e of the restricted regular module equal to Σ_i τ_R E(v_i e(u_i))=τ_S(Σ_i e(u_i) v_i). This is the S-trace of the partial contraction by symmetry and exchange of dual bases. Diagonal entries give the free module result, and retracts the general one. Use that both normalizations hold. Write P=ker ε_B, Q=ker ε_A and j,p for inclusion and projection at P. Assume the hypotheses of that calculation ensuring d:FP→F, d=ε_A F·F j, is surjective. Use left modules.

Let α∈soc A, β∈soc B be arbitrary central socle elements. Their coordinates are τ_A(e_i α), τ_B(f_j β) at the vertex idempotents. Write Π_{α,β} for the algebra of simultaneous splittings with relations

    u v = 1+β_Y,             ∂_A(v u)=1+α_X

for a module with components X,Y and maps u:GX→Y, v:Y→GX. Thus we deform the parameter (1,1) of the deformed algebra by (α,β). For projective-free X,Y there are still distinguished modules

    a(X)=(X,GX,1,1+β_{GX}),
    b(Y)=(FY,Y,ε_B Y,G(1+α_{FY}) η_B Y).

Indeed ∂_A(β_{GX}) acts by a central socle element on X and similarly on the other side. This follows directly from projective traces. For any radical endomorphism of a principal projective given by right multiplication by r in a radical diagonal corner, G r is nilpotent. Its product with β on the projective G-image has zero trace by taking the ordinary traces of this nilpotent map on the vertex tops. By compatibility and nondegeneracy this proves that the central contraction kills the radical. In the formula for b(Y), the equation on A follows from the adjunction triangles and the one on B from the same central contraction argument.

## Hyperplanes of mixed lifts

For a projective-free absolutely indecomposable Y put X₀=Σ F₀Y, where F₀Y means the projective-free part of FY. Write

    p(Y) = socle multiplicities of FY over A,
    q(Y) = top multiplicities of GX₀ over B.

A stable map h:X→Σ FY, for any projective-free X, is the class of the A-part of an extension

    0→b(Y)→W→a(X)→0

precisely in the following cases:

* h is not a split epimorphism stably, or
* β·q(Y)−α·p(Y)=0.

In particular all h lift on that hyperplane. For a direct sum of such Y labels the test is applied on each indecomposable target coordinate. More precisely the obstruction for the indecomposable Y is the composite of h with the almost vanishing map Σ FY→FY multiplied by the displayed scalar, with the normalization of that map given by Serre duality and the identity of FY.

## Linear obstruction

Fix the A-extension 0→FY→Z→X→0, with maps i and π. As in the mixed extension formula, the B-component must be L=G Z/G i(j_Y P Y) with quotient u:G Z→L, because ker u is prescribed on the subobject and vanishes on the quotient. The map v is determined by

    v u = 1+β_{G Z} − G i · j_Y r

with r:GZ→PY restricting along G i to r₀:GFY→PY given by

    j_Y r₀=1+β_{GFY} − G(1+α_{FY})η_B Y ε_B Y.

The right-hand side lands in PY by the relation for b(Y). Its restriction to j_Y PY is (1+β)j_Y. Hence the displayed v u indeed descends to v and gives the required subobject and quotient maps and B-relation.

Under adjunction r corresponds to s:Z→FPY extending c, the adjoint of r₀. Such an extension exists by injectivity of FPY. Put θ_Z=∂_A(β_{G Z})−α_Z. The remaining A-relation is

    i d_Y s=θ_Z.

By the relation on the subobject and θ_X=0, any such s extending c determines f:X→FY uniquely by

    i f π=θ_Z−i d_Y s.

Changing s changes f by an arbitrary morphism through d_Y. These are exactly the projective factors since FPY is projective and d_Y surjective. Thus the obstruction is the stable class of f. This construction commutes with pulling back the extension along maps of X, using the composite of s with the map of middle terms. For direct sums of targets use additivity of Ext¹ and of the forgetful map on extension classes, since b preserves direct sums.

## Trace of the universal obstruction

Take Z to be the injective envelope of FY, X=X₀ its cokernel, so h is the identity up to the chosen suspension comparison. Then both Z and L are projective, since PY is injective and GZ projective. Their multiplicities are exactly p(Y) and q(Y). The first follows from the injective hull. For the second use the induced short exact sequence 0→Y→L→GX₀→0 and the absence of projective summands in Y.

Let a∈End_B(Y). Extend F a on FY to an endomorphism ã of Z by injectivity. Then Gã induces an endomorphism ā of L since it restricts to GF a on GFY and to P a on PY. The trace pairing gives

    τ_Z(ã i f π) = τ_L(ā (1+β_L)) − τ_Z(ã (1+α_Z)).

Indeed i f π=∂_A(v u)−1−α_Z, and cyclicity together with u Gã=ā u and u v=1+β_L gives the formula. The two terms without α and β cancel: τ_{G Z}(Gã)=τ_Z(ã) by compatibility and normalization, and τ_{G Z}(Gã)=τ_L(ā)+τ_{P Y}(P a) by the split projective sequence. The latter summand vanishes since P is exterior projective and τ_B vanishes on primitive idempotents.

For a=1 choose ã=1. The value is exactly β·q(Y)−α·p(Y). For a in the radical, F a is nilpotent, hence the chosen extension acts nilpotently on the socle of Z by essentiality of FY in Z. Thus ã itself is nilpotent: its eventual invertible summand would have nonzero socle. So ā is nilpotent too. Both traces with socle elements are zero by the ordinary trace on the vertex tops.

These are all the values needed: F induces an isomorphism of stable endomorphism rings and the residue is k. The displayed trace is the stable Serre pairing of f:Σ FY→FY with F a. This follows from the projective-injective presentation of Σ FY: the pairing of f with an endomorphism b of FY is the trace on Z of i b f π. For an elementary check, projective traces identify Hom_A(Z,FY) with the dual of Hom_A(FY,Z). Restriction from the latter dual to the subspace i End(FY) is surjective. A map t:Z→FY gives a functional annihilating the projective factors in End(FY) exactly if t i=0, by testing against pairs FY→P→FY with P projective and cyclicity. Thus every stable functional arises from some f π. Conversely the pairing kills f through any projective by cyclicity and π i=0. If f gives zero on i End(FY), the functional on Hom_A(FY,Z) given by f π descends to the image of b↦j′ π b in Hom_A(FY,Z′), where j′ embeds X₀ into a projective Z′. Extending it linearly gives t:Z′→FY by projective traces. Thus for every b:FY→Z,

    τ_Z(b f π) = τ_{Z′}(j′ π b t) = τ_Z(b t j′ π),

so f=t j′ by nondegeneracy. This proves the pairing directly. For any h into Σ FY, precomposition with h gives zero against the entire dual test space if h is not split epic, since every composite back is radical in the stable endomorphism ring. If h is split epic the nonzero obstruction stays nonzero. This proves the test.
