# Simultaneous fourth extensions for a permutation of source duals

Date: 2026-11-18T12:20:07+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Use the characteristic-zero [five-vertex core](2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md), any finite set of new vertices and any permutation π of that set. As in the [three-source construction](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md), let M_j be the old left attachments and β_j:M_j⊗ₖD M_{πj}→J the reverse products. Write A for the set of j for which β_j is nonzero. Either finite regular side requires

    A ∩ π²A = ∅.

The obstruction also involves old modules outside A. For every exterior arrow x whose coefficient matrix D_x has rank one, and every j, finiteness on either side requires at least one of these two maps to have the indicated rank:

    x:(M_j)₄→(M_j)₃ injective,          x:(M_{πj})₁→(M_{πj})₀ surjective.

## Using the same exterior arrow on distinct products

Let L be any nonzero image of a reverse product. The proof of the [extreme-corner lemma](2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md) gives a nonempty open set of rank-one directions for which L₀₄ has a nonzero functional killing xL₁₄+L₀₃x. Indeed, in the case of a non-pure vector, failure of T(D_x) to lie in im D_x is an open condition for a fixed T. In the pure-volume case one avoids the image lines containing a fixed nonzero vector. Rank-one matrices are parametrized by a nonzero column and a nonzero row, so the finitely many open conditions for the β_j have common rational points over any characteristic-zero field.

Transposing each β_j, the resulting operator (M_j)₀→(M_{πj})₄ is nonzero, kills x(M_j)₁ and has image killed by x. Thus the bottom action on every active input fails surjectivity and the top action on every active output fails injectivity. Each individual rank failure is closed in the rank-one locus, so these two failures hold for every rank-one x at their respective endpoints.

Fix any rank-one x and suppose its top action on M_j has a nonzero kernel, while its bottom action on M_l has a nonzero cokernel. A top kernel vector and a functional on the bottom cokernel supply the ends of the fourfold relative bar cycle with all four arrows equal to x. Hence Ext⁴(M_j,M_l)≠0. In particular all groups Ext⁴(M_{πi},M_l) for i,l∈A are nonzero. The [field comparison for permuted sources](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md) gives the source summands

    S_{π⁻¹l}[5]  in  F S_{πi}               (i,l∈A).

More generally, when l=πj in the fixed-arrow test, S_j[5] splits from FS_j. The upper endpoint T'=D(e₄J) has a top kernel for every rank-one x. The same bar cycle therefore gives Ext⁴(T',M_{πj})≠0. The right regular cone at old vertex four contains S_j[5], so that projective has infinite injective dimension. Under opposite algebra and old reflection the two arrow maps in the test transpose and their order reverses. The exterior arrows are fixed by reflection. This yields the same conclusion at old left vertex zero.

If πA and π⁻¹A intersect, an active top endpoint and an active bottom endpoint give just such a self-return. This proves the set condition. Thus two active products on a three-cycle already give both infinite sides. At a single active index i, finiteness requires the top action on M_{π⁻¹i} to be injective and the bottom action on M_{π²i} to be surjective for every rank-one direction.

## The comparison still required at a single active product

For π=(0 1 2) suppose only β₀ is nonzero, and put E=M₂. Either finite regular side requires E to be an exceptional old module, meaning End(E)=k and all its positive self-extensions vanish. It also requires

    RHom(M₁,E)=0,                 RHom(E,M₀)=0.

Indeed the right old cone at four contains S₂[5] and FS₁ contains S₂[5]. Since β₁=0, any nonidentity degree-zero class beyond the scalar or any positive self-extension of E gives a return from S₂ to S₁. If E=0 then FS₂=S₁ outright. Hence E must be exceptional. Its vector cannot belong to kv, where v=(1,4,6,4,1), since χ(v,v)=0. The old Euler row against E is then nonzero and β₁=0 puts a shift of S₁ into some right regular cone, by the nullspace calculation in the three-source note. With β₁=β₂=0, the two displayed derived Hom groups give self-returns on S₁ and S₂ respectively whenever nonzero. Their maps to the source evaluation target vanish even in degree zero since the new vertices differ. Reflection gives the same necessary conditions on the other side.

The numerical constraints alone permit a middle module with both outer spaces nonzero. With m₀=b=(1,3,3,1,0) and m₁=v−b, replace the earlier middle vector c=(0,1,2,1,0) by c+10v=(10,41,62,41,10). Since χ(c,S₀^{old})=χ(S₄^{old},c)=−10 and the corresponding two pairings with v equal one, both extreme-simple Euler comparisons vanish. Its self-Euler characteristic is one and the full ideal-graded determinant is one by the earlier Gram-matrix calculation. This is a dimension vector satisfying the necessary equations. Existence of an exceptional attachment with the required derived orthogonality is a separate condition.

## Canonical implications

Simultaneous nonzero pairings cannot be used to cancel the old fourth obstruction if an active output meets an active input after the two permutation steps. In the three-cycle the remaining option on this base has just one nonzero product and requires an exceptional middle with two full derived orthogonality conditions. These conditions concern all degrees and the entire old modules.
