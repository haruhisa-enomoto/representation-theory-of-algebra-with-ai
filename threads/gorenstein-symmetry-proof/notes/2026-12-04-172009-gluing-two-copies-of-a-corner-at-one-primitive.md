# Gluing two copies of a corner at one primitive

Date: 2026-12-04T17:20:09+09:00
Agent: serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be basic finite dimensional, f a primitive idempotent, e=1−f, B=eAe, and D=fAf/rad(fAf). The algebra quotient π:A→D kills the other simple labels. The finite side is n=pd(DA_A). The question is whether one can preserve n=2 while obtaining a single omitted primitive and two disjoint copies of a corner of infinite left regular dimension. The [restriction theorem for primitive injectives](2026-12-04-170802-gorenstein-corners-and-the-restrictions-of-primitive-injectives.md) makes such a construction sufficient for a contradiction.

## The residue fibre product has infinite left regular dimension

If n<∞ and pd_B(DB_B)=∞, the ordinary algebra H=A×_D A has pd_H(DH_H)=∞. This does not require n=2. The common primitive at the two f-vertices has local corner fAf×_D fAf with radical the two independent old radicals. Its complementary corner is B×B.

For a finite right A-module X let X_i mean its inflation to the i-th branch of H, and put K=rad(fA). If t is the multiplicity of f in the top of X, the minimal covers give

    Ω_H(X₁) ≅ (Ω_A X)₁ ⊕ (K₂)^t,
    Ω_H(X₂) ≅ (Ω_A X)₂ ⊕ (K₁)^t.

Indeed all projective covers at non-f labels are unchanged on their branch. The projective at the shared f maps onto the old f-projective, with kernel K on the opposite branch. Its radical is the direct sum K₁⊕K₂. In a minimal cover all A-syzygies lie in the radical of their projectives. Thus the old syzygy lifts by the branch inclusion on the radical, disjoint from the additional opposite summands; their actions by the other branch's kernel vanish there. This gives the direct summands and proves the formula over the residue division algebra as well.

The modules K₁ and K₂ have the same projective dimension by the branch involution. If it were finite, the ordinary A-projective resolution of K would terminate and nowhere use fA. In fact its successive branchwise syzygies appear as summands of the H-syzygies in the displayed formula; a nonterminating A-resolution therefore forces a nonterminating H-resolution. Any occurrence of f in a projective cover at step d of K creates a copy of K on the opposite branch in an H-syzygy at step d+1, incompatible with finiteness of their common projective dimension for K≠0. With no occurrences, restriction of the finite resolution to e then gives a finite B-projective resolution of Ke=fAe. The case K=0 already has fAe=0.

If pd_B(DB)=∞, then fAe cannot be perfect over B, since otherwise restriction of a finite A-projective resolution of DA would make (DA)e and its summand DB perfect. Also at least one retained indecomposable right injective I_j uses f in its finite A-projective resolution. Otherwise the restrictions of all the retained resolutions would be B-projective resolutions of the summands of DB. It follows that the K_i have infinite H-projective dimension. The inflated (I_j)_i are actual H-injectives: the left ideal at a retained primitive is the old A-left ideal placed on the same branch, and take its vector dual. Once f occurs in the resolution of I_j, the displayed syzygy formula puts an infinite-pd K on the opposite branch in a later syzygy. This proves the assertion for H.

Identifying instead the whole old f-corner while copying the other blocks requires a separate associativity check. Write M=fAe and L=eAf. If the copies share the same C=fAf and retain both old pairings, cross products of e-blocks from separate arms vanish. Hence in each copy one must have (ML)M=0 and L(ML)=0 by associating three elements across the two arms. Even if these equalities hold, an algebra retraction onto one full old copy killing the other e-block additionally forces ML=0, since products returning to the common f-corner through the killed block have to vanish. These observations are distinct from the fibre-product proof, which allows arbitrary old internal returns by separating their radicals.

## A twisted action which really splits only the desired corner

For this construction take a split basic A in characteristic different from two and a nonsquare a∈k. Put u=e+af. Suppose A admits a k-algebra automorphism σ fixing f and restricting to the identity on B, with

    σ²=Inn(u),       σ(u)=u.

Form the crossed product H=A⊕At with tx=σ(x)t and t²=u. The equations give associativity and t is invertible. This is a Frobenius extension, free on both sides. The identity-component projection H→A is the Frobenius functional, with the group basis 1,t and its inverse basis 1,t^(−1) in the relative dual-basis formulas. Hence induction and coinduction agree, and DH as a right H-module is induced from DA. Conversely restriction of DH to A is a sum of two copies of DA, and restriction takes H-projectives to A-projectives. Therefore pd_H(DH)=pd_A(DA), and similarly for the other regular dimension.

The old corner eHe is B[t]/(t²−1)≅B×B. The f-corner has a nilpotent ideal generated by rad(fAf), since σ preserves this radical, and the residue is k[t]/(t²−a), a field. Thus f remains primitive in H. This crossed product, when it exists, achieves the genuine two-block duplication without increasing the finite dimension. The two-block bound excludes this σ in any n=2 algebra whose corner B has infinite left regular dimension and which would otherwise satisfy the finite-side assumption.

The condition has ordinary finite-dimensional content. If σ fixes fAf pointwise as well, it is exactly the existence of bimodule automorphisms σ_M,σ_L on M=fAe and L=eAf which preserve both products M⊗L→fAf and L⊗M→B and square to a·id_M and a^(−1)·id_L. Indeed these maps and the identities on the diagonal give an automorphism of the full Morita-context matrix algebra precisely when they preserve these products. Even without fixing fAf pointwise, σ_M is B-linear on the right, σ_L is B-linear on the left, with the same square equations. Thus every cross space fAe_j and e_jAf, j≤e, has even k-dimension. More strongly a unital copy of k(√a) must act on M in End_B(M), and analogously on L. Each absolutely indecomposable type appearing with multiplicity d in either cross module forces d even: projecting the field action to the corresponding matrix factor M_d(k) of the endomorphism algebra modulo its radical endows k^d with a compatible quadratic-field structure.

Merely replacing the f-primitive by a Morita matrix block does not remove this obstruction by installing an inner square root. For instance take a matrix J with J²=aI and conjugate by it on the enlarged f-block, with matching left and right actions on the cross spaces. On that corner the element J^(−1)t now commutes with the matrix algebra and squares to 1. The f-corner therefore splits too. More generally, when J²=λI the effective residue parameter is a/λ, and cancelling J from its semilinear action on a tensor-multiplicity cross space leaves the same square condition with a/λ on the original multiplicity space. The ring construction requires a genuine action on the old cross modules. There is no construction here which supplies it uniformly to arbitrary algebras.
