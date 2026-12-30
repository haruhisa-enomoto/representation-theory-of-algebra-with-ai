# Which full comparison maps occur on Auslander–Reiten counterexamples?

Date: 2026-12-14T02:37:10+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

Here is a characterization without a local, scalar, split or separability hypothesis. It includes the ordinary endomorphism ring, its action and the complete dg map to singular endomorphisms. Finiteness concerns total cohomology. A bounded cohomology assumption is essential to the finite-model argument used here.

## Theorem

Use unital associative cochain dg algebras over an arbitrary field k. Compare arrows by zigzags of commutative squares with unital quasi-isomorphisms at source and target. Suppose U→E is an arrow with both sides of finite total cohomology. It occurs, up to this equivalence, as

    RHom_Γ(M,M) → S_Γ(M)

for an ordinary finite-dimensional right ARC counterexample M over a finite-dimensional ordinary Γ if and only if

1. H^iU=0 for i≠0,
2. H^{>0}E=0 and H⁰E≠0,
3. H⁰U→H⁰E is onto.

One may take a quotient Γ→S=H⁰U and M the inflated regular S-module, so dim M=dim S. One may require no projective direct summand if and only if the kernel in (3) is contained in rad S. In particular the case S=k realizes exactly the proper connective targets with scalar H⁰ on one-dimensional simples, as in [claim 127](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md).

Ignoring the source, **every** nonzero proper connective dg algebra (nonzero cohomology) occurs as the singular endomorphisms of an ARC counterexample. One may require an indecomposable M if and only if H⁰E is local. This works for any residue division ring and removes the hypotheses on the residue field and augmentation in the singular endomorphism conclusion of claim 25. For any such E, realizability with End(M)→stable End(M) an isomorphism is equivalent to the existence of an arrow U→E' with E'≃E, U≃H⁰E and H⁰U→H⁰E' an isomorphism. In other words, the degree-zero ring must lift to the dg algebra up to quasi-isomorphisms. The [two-stage commutator](2026-12-14-023441-a-commutator-determines-the-minimum-dimension-for-truncated-polynomial-stable-endomorphisms.md) gives a numerical obstruction even with the same graded cohomology.

Necessity follows from the finite-support exact sequence, or the [contracting words](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md). Positive singular Hom of a regular-orthogonal module is its ordinary positive Ext, and singular degree zero is the quotient by projective factorizations. In a finite-dimensional ring an ideal contains a nonzero idempotent iff it is not contained in the radical. Indeed its image in the semisimple quotient contains an idempotent if nonzero, and that idempotent lifts in the ideal, by iterating x↦3x²−2x³ which squares the error x²−x. An idempotent factoring through projectives has projective image, and conversely a projective summand gives such an idempotent. This proves the assertion on summands.

Sufficiency will follow from the [disk construction](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md) as soon as the arrow has the finite form

    S=C⁰ ↪ C,                 C finite-dimensional, C^{>0}=0.               (1)

We establish this in three steps. For E alone the first step already suffices. A finite nonpositive model followed by the disk construction realizes it. To obtain an indecomposable when H⁰E is local, remove every projective summand. The surviving module is indecomposable since a decomposition would give nontrivial orthogonal idempotents in the stable endomorphism ring. Removal leaves the singular dg algebra unchanged by taking a direct sum resolution and observing that every block involving a bounded resolution has finite support. In the other direction the endomorphism ring of an indecomposable is local, hence so is any nonzero quotient.

## 1. An ordinary algebra and a bounded complex of projectives

We use the following stronger form of the finite-model step. Any finite list of objects in a dg category with all mapping complexes of finite total cohomology supported in [−d,0] has the same diagram of mapping complexes with all products, up to dg functors giving quasi-isomorphisms on Hom and preserving the labels, as a list of bounded complexes of finite projectives over a finite-dimensional ordinary algebra F. In particular E is equivalent to K=End_F(P) on one such complex, so good truncation of K above zero gives a finite model.

For the unmarked finite-model theorem, see Raedschelders–Stevenson, [Proper connective differential graded algebras and their geometric realizations](https://arxiv.org/abs/1903.02849v4), source section with algebraically closed field assumption at line 744, cor:fd at lines 978–992, and their [Appendix A in Goodbody](https://arxiv.org/abs/2411.09461v3), lines 539–584, thm:cyoneda for arbitrary fields. Their appendix uses A∞ Yoneda. The following proof works with ordinary finite cones and is a multi-object version of the [regular-coefficient shortening](2026-12-08-152024-shortening-a-connective-algebra-preserves-its-entire-regular-orthogonal.md). Compare the [dual-coefficient construction](../../gorenstein-symmetry-counterexample/notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md), proved/agent. No assertion of priority is intended.

Denote the initial objects by u_i. At d=0 use the subcategory of the same objects with mappings truncated above zero, keeping cycles at zero. Inclusion and projection to H⁰ are quasi-isomorphisms on all Hom. Take the endomorphism algebra of the formal direct sum in H⁰. Its indicated projectives give exactly this category by Yoneda.

For d>0 add an object w with

    Hom(w,w)=k,       Hom(w,u_i)=0,
    Hom(u_i,w)=⊕_j Hom(u_i,u_j)[−1].

The last line is a shifted right module by precomposition. Choose maps u_i→w^{m_i}[1] representing a basis of H¹ Hom(u_i,w) and complete each to a triangle

    w^{m_i} → W_i → u_i → w^{m_i}[1].

Here the last arrow is one column with the chosen components, m_i the size of the basis. Use formal sums and cones, or the dg category of right dg modules on the representables, so the triangles are honest cone triangles on Hom.

The list of w and all W_i has cohomology of maps in [1−d,0]. In Hom(W_i,w) the only possible positive group is killed by the chosen basis via k^{m_i}→H¹ Hom(u_i,w). The other mixed group Hom(w,W_i)=k^{m_i} in cohomology. For Hom(W_i,W_j) use the target triangle. We have Hom(W_i,u_j)≃Hom(u_i,u_j). The only problem is the kernel in degree −d of

    H^{−d} Hom(u_i,u_j) → H^{1−d} Hom(W_i,w)^{m_j}.

The components are postcomposition with the attachments of u_j, followed by restriction along W_i→u_i. Before restriction, the component corresponding to the identity of u_j (a linear combination of the basis) is the inclusion in the j-th summand of H^{1−d} Hom(u_i,w). If the identity class is zero, the source itself is zero. Restriction in this degree is injective since H^{−d} Hom(w^{m_i},w)=0. This proves the bound. All cohomologies are still finite.

Apply induction to the new list. Recover each u_i as the cone of w^{m_i}→W_i. This recovery transports through the zigzag. Indeed, along a dg functor that is a quasi-isomorphism on Hom the induced maps on Hom of cones are quasi-isomorphisms by the finite triangular filtration, whose quotients are shifts of the old Hom complexes. Against the direction of a functor, lift the required class in H⁰ to a closed map. A homotopy between the resulting map and the desired one gives a triangular change of basis between the two cones, with diagonal identity. At the original end the map w^{m_i}→W_i is the inclusion of the first block of the twisted sum W_i=w^{m_i}⊕u_i. Its cone is isomorphic to u_i plus the contractible cone of the identity of w^{m_i}, by cancellation of that identity block. Adding a contractible summand to each label does not change Hom up to the required zigzag: use the subcategory of upper triangular maps, included into all maps and projected to the original summands. The other blocks are acyclic. At the ordinary end finite cones of bounded complexes of projectives are again such complexes. This completes the induction.

## 2. Keep the algebra on the left of the arrow

Use step 1 to fix K=End_F(P) with P a bounded complex of finite projective right F-modules. We explain the conversion of the prescribed arrow to one landing in this K. When following a forward quasi-isomorphism of targets, simply compose. For a backward quasi-isomorphism K'→K'' replace it by a surjective one to K'' using the interval algebra J with

    J⁰=k×k,       J¹=k r,         d(a,b)=(b−a)r,
    (a,b) r=b r,           r(a,b)=a r,         r²=0.

The degree-zero product is componentwise. Both endpoints J→k are surjective quasi-isomorphisms. Take pairs in K'×(K''⊗J) whose first endpoint is the given image in K''. Projection to K' is a surjective quasi-isomorphism by its acyclic kernel. Evaluation at the other endpoint gives a surjection to K'' and is also a quasi-isomorphism by the section of constant paths on K'. Pull back the existing source along this last surjection, which changes that source by a quasi-isomorphism. Then project the target to K'. These steps are strictly commuting squares. After the zigzag keep the cycles at zero and negative degrees of the resulting source. We now have

    T→K,        T^{>0}=0,          T→S=H⁰T a quasi-isomorphism.

Thus P has a strict left dg T-action. Write

    P ← P_T=Bar(T,T,P) → P_S=Bar(S,T,P).

Use the direct-sum two-sided unnormalized bar, with a shift by r in length r, the usual multiplication faces and internal differentials. These are maps of left T, right F modules. The first augmentation is a quasi-isomorphism by insertion of the unit. The other is a quasi-isomorphism by the increasing length filtration, using T→S and Künneth on the successive quotients. No completion occurs. The right complex P_S has a strict S-action. All three are bounded above with projective terms on the right over F, since T is nonpositive, and each bar term is a sum of copies of terms of P. The first two-sided action on P_T is by multiplying the first coefficient.

Here is the endomorphism comparison used on these arrows. For a quasi-isomorphism f:X→Y of bounded-above complexes of projective right F-modules, let L_f be the dg algebra of upper triangular endomorphisms of the cone Y⊕X[1]. Both diagonal projections to End_F(Y) and End_F(X[1])≅End_F(X) are quasi-isomorphisms. Indeed f is a homotopy equivalence, so the two kernels are shifted cones of post- and precomposition by f, both acyclic. The shift on homogeneous endomorphisms uses the factor (−1)^{degree}. If the map f is linear for a dg algebra on the left then its action is diagonal on the cone with this sign, so both projections commute with the action. Apply this first over T to the displayed bar arrows and then change source along T→S for P_S. Thus the resulting S→End_F(P_S) represents our arrow.

Although P_S can be large, it has finite-dimensional total cohomology. Over the finite-dimensional algebra S^{op}⊗F choose a bounded-above resolution L→P_S by finite projectives. To construct it, add finite free generators in decreasing degrees representing a basis in the highest remaining cohomology of the mapping cone, using the cycle components for the maps and differentials. After each step cohomology in that degree vanishes, the higher groups are unchanged, and the next cohomology is still finite by the long exact sequence. In each degree only finitely many steps affect the result. This gives the stated quasi-isomorphism of left S, right F complexes. On forgetting S, L has projective terms and is homotopy equivalent to P. Hence a good truncation L→L' far enough on the left has projective terms over F. Indeed in degrees below the support of P a homotopy from the identity to the factorization through P contracts the tail, splitting each inclusion of cycles into a term there. The truncation cokernel identifies with a cycle module one step higher. It is enough to cut below all cohomology and at least two steps below P. The good truncation preserves S. Applying the comparison L_f to these two maps over S proves that the finite arrow

    S → End_F(L')

still represents the given one. This step does not assume S is separable.

## 3. Make S the whole degree-zero component

Truncate the last target above degree zero, keeping all cycles at zero, to obtain a finite nonpositive dg algebra K' and a strict map α:S→K' inducing a surjection on H⁰. Set

    C⁰=S,         C⁻¹={(s,y)∈S⊕(K')⁻¹ : α(s)=dy},       C^j=(K')^j for j≤−2.

The differentials immediately adjacent to degree −1 are z↦(0,dz) and (s,y)↦s. Use S multiplication in degree zero and on the first component of degree −1. All other products are induced by α and the second projection. Associativity follows by projection, and the Leibniz rule holds since the first coordinate of the two contributions at a product of degree −1 elements is ss'−ss'=0. Projection to K' is a quasi-isomorphism: negative cycles and boundaries agree under projection and H⁰ is the desired quotient of S by surjectivity. The map S→C is the identity in degree zero. This gives (1).

Composing this comparison with claim 132 proves the theorem including the full unital dg algebra arrow. The argument does not address prescribed targets with unbounded cohomology, nor does the construction minimize the dimension of the ambient algebra.
