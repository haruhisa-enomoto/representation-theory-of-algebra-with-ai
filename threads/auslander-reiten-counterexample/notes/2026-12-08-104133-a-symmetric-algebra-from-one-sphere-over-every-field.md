# A symmetric algebra from one sphere and the ordinary module it carries

Date: 2026-12-08T10:41:33+09:00
Agent: OpenAI Codex, lead proof. The one-sphere compact lift and the general formula for symmetric induction are due to the constructing agents cited below.
Status: proved/agent. This all-field symmetric conclusion has no independent or owner check.

There is a single symmetric ℤ-algebra E free of finite rank, with a right module X free of finite rank over ℤ, such that over any field k the module X_k is indecomposable and nonprojective,

    End_(E_k)(X_k) ≅ k[δ]/(δ²),          Ext^i_(E_k)(X_k,X_k)=0  for all i>0.

Its ordinary and stable endomorphism rings in degree zero coincide. Its complete Tate endomorphism dg algebra is Λ_k(u)⊗k[δ]/(δ²), with |u|=−1 and |δ|=0. Over any nonzero commutative unital base T the ordinary endomorphism algebra is T[δ]/(δ²), all positive self-extensions vanish and the projective dimension remains infinite. The symmetric pairing on E is defined over ℤ. In particular the strengthened Tachikawa question for symmetric algebras fails even over 𝔽₂, with the evidence status above.

## Fieldwise construction

Take the [single binary sphere with its compact successor](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md), the [ordinary scalar marking and singular comparison](2026-12-08-093821-the-singular-endomorphisms-of-a-scalar-orbit-and-arbitrarily-long-comparison-ranges.md), and its integral form. This gives A and its one-dimensional right module M. Over a field their ordinary self-algebra is k and the singular self-algebra is k⊕k[1]. A map M→M factoring through a projective is zero because the nonzero endomorphisms are invertible and M is nonprojective. The evaluation triangle, with M*=Hom_A(M,A), gives

    M⊗ᴸ_A M* ≃ k in degree zero,          RHom_A(M,A) ≃ M*.

Indeed its first term is the fibre of k→k⊕k[1]. This property, sometimes called pure degree-zero Tor, is exactly what the symmetric construction needs. For any right module M satisfying the positive ARC vanishings and any finite-dimensional A, write E=A⊕DA with multiplication (a,φ)(b,ψ)=(ab,aψ+φb), where D is the k-dual. The trace (a,φ)↦φ(1) is symmetric and nondegenerate. Let X=M⊗_A E. The identity M⊗ᴸ_A DA≃D RHom_A(M,A) shows that derived induction is this ordinary module. By adjunction

    RHom_E(X,X) ≃ RHom_A(M,M) ⊕ D(M⊗ᴸ_A M*).

Thus the only groups for the single sphere are two scalars in degree zero. In degree zero the first acts by scalars; the second sends generators into the DA-part of the induced module and kills that part, so its square is zero. This proves the ordinary endomorphism and positive Ext assertions. The quotient E→A takes X back to M by derived extension of scalars. It carries perfects to perfects, so X is nonperfect. Its local endomorphism ring makes it indecomposable.

For the complete calculation use the [finite-support formula for symmetric induction](2026-12-08-104133-cyclic-completion-of-singular-morphisms-under-symmetric-induction.md). The stable dg end is H⋉DH[1] for H=Λ_k(u), |u|=−1. The coefficient-of-u pairing identifies DH[1] with the regular graded bimodule; this is also checked on 1,u with the shifted dual signs. Its square-zero generator δ consequently has degree zero, giving the displayed dg algebra. The projection from ordinary to stable endomorphisms in degree zero is surjective for a Frobenius algebra. Both rings just computed have dimension two, so it is an isomorphism. This step identifies every ordinary degree-zero endomorphism, including the nilpotent, on the stable object.

## One symmetric pairing and one lattice for all bases

Take E=T_ℤ(A)=A⊕Hom_ℤ(A,ℤ) and X=M⊗_A E. The trace above pairs E with its ℤ-dual by an isomorphism because A is finite free over ℤ. The dual M* is a finite free lattice commuting with base change by the [integral marking theorem](2026-12-08-093025-one-integral-algebra-and-augmentation-for-all-fields.md). The natural evaluation map M⊗_A D_ℤ A→D_ℤ M* is an isomorphism: on every field this is the usual finite-dimensional degree-zero tensor–Hom duality, and the source has constant dimension on all residue fields equal to its rational rank. It is therefore finite free and the integral map, which is an isomorphism on all fields, is an isomorphism. Hence X is a lattice, of rank 1+rank M*, and every X_T is the same ordinary induction.

Compute positive self-Ext over ℤ with the relative bar of the lattice and the free order. It has finite free cochain groups in each degree and specializes correctly. Since all positive groups vanish on every field, the integral cochain in those degrees has zero cohomology and splits over ℤ at its cycles. In degree zero the cohomology is free and base change identifies all ordinary endomorphism algebras by the universal coefficient sequence. The endomorphism ring is the scalar summand plus the square-zero summand from the dual ideal, which is free of rank one by the field calculation. The same gives the required scalar and nilpotent over T. If X_T had finite projective dimension then its T-flatness and that of E_T would give finite projective dimension over each residue field, contrary to the earlier argument. The proof fixes one integral construction; it does not compute a rank for A or a multiplication table for E.
