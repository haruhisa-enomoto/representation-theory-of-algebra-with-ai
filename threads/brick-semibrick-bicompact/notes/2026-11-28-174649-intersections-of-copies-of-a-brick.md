# Intersections of copies of a brick

Date: 2026-11-28T17:46:49+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional basic algebra over an algebraically closed field. Use finite left modules, write [X] for the ordinary composition vector, and put |X|=dimₖ X. Let U be a brick and M a module such that H=Hom(U,M) is nonzero and every nonzero member of H is monic. Equivalently U embeds in M and no proper quotient of U admits a nonzero map to M.

**Theorem.** If A is E-finite, distinct copies of U in M have zero intersection. For a rigid brick U the entire evaluation U⊗ₖH→M is injective. The latter conclusion also holds if U is rigid over its image algebra A/ann U.

A is E-infinite if and only if there are two bricks U,M satisfying the stated monomorphism hypothesis with dim H≥2 and |M|<2|U|. In E-infinite type one can take dim H=2 and |M|/|U| arbitrarily close to one from above. All assertions have duals for epimorphisms.

## Two copies

In E-finite type every submodule N⊂M of class [U] receives a nonzero map from U, by the equal-class Hom criterion. This map is monic, hence an isomorphism onto N. Consequently

    Gr_[U](M)_red = ℙ(H).

Indeed the universal monomorphism U⊗O(−1)→M⊗O defines a closed immersion of the projective space. Two maps with the same subbundle image differ locally by an automorphism of the constant U, which is a scalar unit after any commutative base change by the linear endomorphism equations. This proves the monomorphism of schemes, and properness gives a closed immersion. The preceding argument on geometric points identifies its reduction. The total Plücker line bundle pulls back to O(|U|).

For two distinct images X,Y the shortest rational chain theorem supplies a chain of total Plücker degree |U|−dim(X∩Y). Each curve factors through the reduction. Its positive degree is therefore a multiple of |U|. This forces X∩Y=0. In particular [M]≥2[U] coordinatewise as soon as dim H≥2. If M is a brick, equality of the total lengths would give M≅U², so the total inequality is strict. [The equal-class Hom criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md), [shortest chains](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md).

Conversely, in E-infinite type take the exact functor F from two-arrow Kronecker modules which is full and faithful on the preprojectives. For Pₙ of vector (n,n+1), all nonzero maps Pₙ→Pₙ₊₁ are multiplication by a nonzero linear binary form and their Hom space is two-dimensional. Thus U=FPₙ and M=FPₙ₊₁ have the stated property. Their lengths have the form cn+b and c(n+1)+b for constants c,b>0 by exactness and the nonzero images of the two ordinary simples in this functor. For n≥1 the ratio is strictly between one and two and it tends to one. [The simultaneous Kronecker functor](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md).

## The first linear dependence

If evaluation has a kernel, let s be the least dimension of a subspace W⊂H for which U⊗W→M has a kernel. The first part gives s≥3. Every subspace of smaller dimension evaluates injectively. For any (s−2)-plane L in such a W, quotient M by the embedded U⊗L, obtaining M_L. Two independent remaining directions modulo L give distinct embeddings U→M_L. They are independent because every map with coefficient outside L embeds even after taking this quotient. Their images intersect. Indeed a relation in U⊗W drops to a nonzero relation on the last two summands modulo U⊗L, and neither summand has a kernel.

By the two-copy result there is a nonzero nonmonomorphism U→M_L. It cannot lift to M. A lift would belong to H, and a map from H induces either zero or a monomorphism after quotienting by U⊗L. The connecting homomorphism therefore proves, for every such L,

    ker[L⊗Ext¹(U,U) → Ext¹(U,M)] ≠ 0.

The arrow is pushout along evaluation. In particular rigidity excludes any dependence. For the image algebra put I=ann U and replace M by its submodule killed by I. All maps and their evaluations are unchanged. The quotient A/I is E-finite by descent, so its ordinary rigidity suffices. Also, if Ext¹(U,U) is one-dimensional, then at least three independent members of W kill that same self-extension on pushout. Indeed the kernel in W meets every (s−2)-plane, so it has dimension at least three.

For any ordinary simple S the composition map Hom(U,M)⊗Hom(S,U)→Hom(S,M) has no nonzero tensor of rank at most two in its kernel. A rank-one relation would contradict monicity, and a rank-two relation would give intersecting copies. Thus with h=dim Hom(U,M) and b=dim Hom(S,U) both at least two, the rank of the composition map is at least 2(h+b−2). The projective variety of matrices of rank at most two has dimension 2(h+b−2)−1 and misses the projective kernel. The projective dimension inequality gives the assertion. In particular the family of simple submodules obtained by going through a copy of U is an embedded Segre variety in ℙHom(S,M). Its linear projection from the Segre embedding separates pairs and tangent directions since both secants and tangent lines consist of tensors of rank at most two.

Consequently the entire evaluation is also injective, even for a nonrigid U, if each ordinary simple occurs at most twice in soc U. Otherwise choose a simple in the kernel of evaluation. Its inclusion would give a nonzero tensor in the kernel of the composition map at that simple, of rank bounded by its multiplicity in soc U.

There is a corresponding consequence inside torsion classes. Write T for the torsion class generated by the proper quotients of U. For two independent vectors x,y∈U one has U²/A(x,y)∈T. In fact membership is tested by Hom to T^⊥, precisely the modules which receive only monomorphisms and zero from U. A map from the displayed quotient to such an M would give f,g:U→M with f(x)+g(y)=0. Dependent coefficients must both vanish by monicity and independence of x,y. Independent coefficients have disjoint images. This proves the assertion. If whole evaluation is monic for every M in T^⊥, the same proof applies to any linearly independent tuple of vectors of U.

## Application at a torsion cut

If U is a relative simple of the torsion-free class f of a torsion pair (t,f), meaning that every proper quotient of U lies in t, then its nonzero maps into every member of f are monic. Thus in E-finite type two independent maps between relative simples already double the composition vector coordinatewise. For rigid U the number of copies that embed as a direct sum in any member M of f is exactly dim Hom(U,M). This removes the multiplicity-free socle hypothesis from the rigid-relative-simple argument for removing several copies. The proof there applies verbatim once evaluation is monic. [Removing several copies](2026-11-18-165339-torsion-submodules-after-removing-several-copies-of-a-relative-simple.md#rigid-relative-simples-and-projectives).

For the binary chain E₀,E₁,… at a hypothetical counterexample, the two arrows at each step now give a monic row Eᵢ²→Eᵢ₊₁ as well as the original monic column Eᵢ→Eᵢ₊₁² with torsion cokernel. Iterating, all r=2ⁿ word maps embed E₀ʳ as a direct sum in Eₙ. In the transposed arrangement the column E₀→Eₙʳ has torsion cokernel T by iteration of the original columns and extension closure. Also Q=Eₙ/E₀ʳ is torsion by relative simplicity of Eₙ. In Eₙʳ the embedded (E₀ʳ)ʳ contains the column, which in these coordinates is a scalar diagonal copy. Its quotient gives an exact sequence 0→E₀^{r²−1}→T→Qʳ→0. The existence theorem for chains gives no upper bound below two on the ratio at any branching step. This is the outstanding issue in applying the numerical test to these chains. [The construction of the chains](../../lpac-implications/notes/2026-11-21-184155-independent-audit-of-single-generation.md#two-orthogonal-paths-over-any-algebraically-closed-field).
