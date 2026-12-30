# The index-two local inclusion with singular right commutation

Date: 2026-11-27T04:26:22+09:00

Agent: Codex, singularity and ring-epimorphism discovery agent

Status: proved/agent, pending independent audit and owner check.

Let k be a field, R a finite-dimensional split local k-algebra, J its radical, and ε:R→k its residue map. Give S=R⊕uR the algebra structure

    r u = ε(r)u,        u²=0.

This is the split square-zero extension by the bimodule with regular right action and scalar left action. It is split local with radical J⊕uR, and S_R is free on 1,u. It need not be left free. Take the two-vertex tensor algebra A with low ring R, high ring S, and arrow bimodule {}_S S_R. We use left modules, written (U,V,f), where U is an R-module, V an S-module, and f:U→Res_R V is R-linear; the corresponding structural map is S⊗_R U→V.

**Theorem.** A is brick-finite if and only if R≅k[t]/(tᵐ) with m=1,2,3. For an infinite field the negative direction has explicit infinite semibricks. In particular the weighted locally free Euler form can be positive definite on this singular index-two inclusion even when A has a missing integral weight.

## Classification of all sincere bricks

Suppose both U and V are nonzero and X=(U,V,f) is a brick. Then f is injective. Otherwise choose a nonzero map from a simple quotient of U to a simple submodule of ker f, which exists because R is split local. It gives an endomorphism with zero high component, so a nonzero nonunit. Similarly S·f(U)=V: if this failed, map a simple quotient of V/(S·f(U)) to a simple submodule of V. The resulting map on V vanishes on f(U) and gives a nonzero nonunit endomorphism with zero low component.

Identify U with its image. The surjection S⊗_R U→V identifies its source as the k-vector space U⊕uU, where uU denotes the second formal copy. The kernel misses the first copy, hence is the graph

    K={h(l)+u l : l∈L}

for one k-subspace L⊂U and a linear h:L→U. Closure under R is equivalent to Jh(L)=0, since R acts by ε on the second copy. Closure under u is equivalent to h(L)⊂L and h²=0. Conversely every such pair gives a quotient V and an injective f whose S-span is V. A map between two such triples is determined by its R-linear low component p:U→U'; it exists exactly if p(L)⊂L' and p h=h' p on L, by checking when S⊗p sends the first graph into the second.

If h≠0, then JU+h(L) is a proper submodule of U. Otherwise Nakayama's lemma and the semisimplicity of the submodule h(L) give U=h(L), whereas h(L)⊂L and h²=0 forbid surjectivity of a nonzero h. Choose a nonzero k-linear functional vanishing on JU+h(L) and a nonzero vector w∈h(L), and multiply them to define a rank-one endomorphism p of the k-space U. This is R-linear since J kills w and is killed by the functional. It maps L into h(L) and satisfies ph=hp=0 on L. Its square is zero since the functional kills w. It therefore gives a nonzero nonunit endomorphism of the triple. This contradiction proves h=0.

It follows that all sincere A-bricks are among

    X(U,L)=(U, (S⊗_R U)/(uL), natural inclusion).

The category of these triples for arbitrary U,L is fully faithful to the subspace description: its morphisms are exactly the R-maps p:U→U' such that p(L)⊂L'. Thus a pair produces a brick exactly when the algebra of R-endomorphisms preserving L is division. This describes all bricks over a general field as well; one need not replace division by scalars. An A-module supported at a single vertex is a brick exactly when it is the unique simple at that vertex, since a nonsimple module over a split local algebra has a nonzero nonunit map through the residue field.

For comparison let B have a scalar low vertex k, high ring R and arrow bimodule {}_R R_k. Its representations consist of a linear map from the scalar space V₀ to the underlying k-space of U. If U≠0, a B-brick has this map injective, since a vector-space kernel splits off at the source. Consequently its bricks with U≠0 are exactly the division-endomorphism pairs (U,L) above, including L=0. The sole omitted B-brick is the scalar-source simple. We obtain a bijection of the sincere bricks of A with the B-bricks other than that simple, preserving Hom among these objects. The two vertex simples of A are added separately.

## Finiteness and two fixed-vector families

If dim J/J²≥2 and k is infinite, let I run through distinct hyperplanes of J containing J². These are two-sided ideals, and B-pairs (R/I,k·1) have one-dimensional endomorphism ring and no Hom between different choices. Indeed a map preserving the indicated line is determined by a scalar image of 1, which is nonzero only if the source ideal is contained in the target ideal. All ideals chosen have the same codimension. This gives an infinite semibrick of sincere A-modules of vector (2,3). Each is stable for weight (3,−2): every nonzero proper low submodule of R/I is its one-dimensional radical, disjoint from k·1. Its S-span in the high vertex has dimension two. A submodule with full low vertex has the full high vertex, and a submodule supported at the high vertex has negative weight.

Otherwise R≅k[t]/(tᵐ) for some m≥1: when dim J/J²=1 a lift of the generator generates J as an algebra without unit by the successive radical powers, hence R is a quotient of the polynomial algebra by (tᵐ). For m≤3 the scalar-arrow algebra B is brick-finite by [the local Nakayama Euler classification](2026-11-27-040024-quadratic-classification-for-acyclic-tensor-algebras-over-local-nakayama-algebras.md), since its quadratic form r²+m s²−m r s is positive definite. The preceding bijection proves finiteness for A.

For m≥4 regard U=k[x]/(x⁴) as an R-module by t↦x. For each λ∈k set

    L_λ=spanₖ{1, x+λx³} ⊂ U.

An R-map U→U is multiplication by r. To send L_λ into L_μ it must have r=c+d(x+μx³). The x² coefficient in r(x+λx³) forces d=0; the x³ coefficient then gives (λ−μ)c=0. Thus the X(U,L_λ) are bricks and are mutually Hom-orthogonal when the parameters differ, all of dimension vector (4,6). Again they are stable for (3,−2). For a low ideal I=xʲU, 1≤j≤3, its S-span in the high vertex has dimension 2 dim I−dim(I∩L_λ), namely 5,4,2 for j=1,2,3. The resulting weights are −1,−2,−1. The other proper nonzero submodules have larger high space at a fixed low space, or have zero low space.

In both negative cases, when k is infinite these stable families force the integral weight (3,−2) to be missing: a weight in the two-term silting fan has only finitely many stable simple objects in its semistable category. For finite k apply this argument over k(z). The split radical and its embedding dimension are unchanged by scalar extension; if the integral weight were covered over k, scalar extension of a witnessing presilting complex and its completion would cover the same weight over k(z), even if summands split. This is also the [purely transcendental comparison](../../../threads/brick-semibrick-bicompact/CLAIMS.md#1-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity). Brick-finiteness has complete fan, giving the asserted failure of brick-finiteness also in finite characteristic and over finite fields.

For every R above, the quadratic form for the actual inclusion algebra A is

    (dim R)·(r²+2s²−2rs)=(dim R)·((r−s)²+s²).

It is positive definite independently of R. The example R=k[x]/(x⁴) therefore disproves sufficiency of that form for general one-sided free index-two inclusions, even though the arrow bimodule {}_S S_R is projective on both indicated sides. Every path extension containing this arrow and its vertex algebras has the corresponding E-infinite quotient by the remaining vertices (on a tree); inflated stable modules give the same obstruction.

## A canonical quotient test for other singular quadratic inclusions

Suppose S is split local and is right free over its split local subalgebra R on 1,u with u∈rad S. Assume its products are written

    r u=u σ(r)+δ(r),      u²=u a+b,

where σ:R→R is a unital k-algebra endomorphism, σ(J)⊂J, δ(R)⊂J and a,b∈J. These are explicit hypotheses for the statement. Form the two-sided ideal I of R generated by σ(J), δ(R), a and b. It is contained in J, with σ(I)⊂I and δ(I)⊂I. Then I⊕uI is an ideal of S. Right multiplication by elements of R is immediate. Left multiplication by r∈R preserves uI by the displayed rule, and left multiplication by u preserves uI by its quadratic rule. Right multiplication of I by u stays in I⊕uI by σ,δ-stability; for uI the same follows after applying u once more. The quotient inclusion is exactly

    R/I ⊂ (R/I)⊕ū(R/I),       r̄ū=ε(r̄)ū,       ū²=0.

It induces an algebra quotient of the associated two-vertex tensor algebras. Therefore any R/I other than k[t]/(tᵐ) for m≤3 forces a missing integral weight for the original inclusion algebra: the same finite modules can be inflated, preserving Hom and all submodules, and the same base-extension argument handles finite fields. This gives a checkable sufficient obstruction. When R/I has one of the three small forms, the conclusion about the original inclusion remains open absent additional hypotheses.

## Exact reduction for an arbitrary skew square-zero generator

Let σ:R→R be any unital k-algebra endomorphism and let S=R⊕uR with r u=uσ(r) and u²=0. The algebra is again the split square-zero extension by the indicated bimodule. Put T=σ(R), itself split local. The same graph description classifies every sincere brick by a pair (U,L), with U a finite left R-module and L a T-submodule of its restriction. Consequently the sincere bricks of the inclusion R⊂S correspond, preserving Hom, to the bricks of the smaller inclusion T⊂R with arrow {}_R R_T, excluding just its pure low simple. There is no rank-two freeness requirement on this smaller inclusion.

To prove this, retain the preceding injection and spanning arguments. Closure of the graph under r∈R now says that L is invariant under σ(r) and h(σ(r)l)=r h(l). In particular h(L) is an R-submodule. Closure under u gives h(L)⊂L and h²=0 as before. If h≠0 then JU+h(L) is proper by Nakayama and nilpotence. Choose any nonzero w in the R-socle of h(L), and a nonzero functional on U/(JU+h(L)). Their product p is a nonzero square-zero R-endomorphism preserving L with ph=hp=0. It cannot occur in a brick. Taking h=0 imposes only T-invariance of L. Morphisms are the R-maps preserving these T-submodules. A brick of the smaller inclusion with nonzero high module U has injective low map: a simple quotient of the low module mapping into a simple submodule of its kernel would otherwise give a nonunit endomorphism. Its data thus give exactly the indicated pairs. The comparison includes a simple at the smaller high vertex as the pair with L=0.

More generally assume S is split local, has basis 1,u on the right with u∈rad S, satisfies r u=uσ(r) and u²=u a+b with a∈T∩J and b∈J. Then each sincere brick is still given by such a pair with the additional constraint bL=0; conversely every such division-stabilizer pair gives a sincere brick. In fact stability of the graph under u requires h(l)+al∈L and h(h(l)+al)=b l. As a∈T, L is invariant under a and h(L)⊂L. On the embedded copy of L in the module V, u acts as −h, so h is nilpotent. On the socle of h(L), h remains an endomorphism of that vector space: σ(J)⊂J and r h(v)=h(σ(r)v). If h≠0, choose nonzero w in that socle killed by h and repeat the same square-zero endomorphism argument using a functional on U/(JU+h(L)). With h=0 the remaining graph conditions say exactly bL=0. This statement is conditional on the existence of an associative inclusion with the stated parameters.

## Adding a vertex with the same local ring

There is a three-vertex example in which the two-vertex inclusion is brick-finite and adding only a regular edge between isomorphic local rings makes the algebra E-infinite. Work first over an algebraically closed field. Use R=k[x]/(x³), its singular canonical extension S as in the first section, and a path R₁—R₂→S with the regular bimodule on the first edge (in either orientation) and {}_S S_R on the second. Its locally free form is positive definite, corresponding to an ordinary single edge followed by a double Dynkin edge. For instance after rescaling by dim R=3 it is x²+y²+2z²−xy−2yz, whose first principal minors are 1, 3/4 and 1/2.

Replace the leaf S by a scalar source k pointing to R₂ with arrow module {}_R R_k, without changing the first edge. Every brick with nonzero support off that leaf has injective leaf map L↪U₂: its kernel would give a summand at the scalar source. On all modules with this leaf map injective send the scalar subspace L to the S-module (S⊗_R U₂)/uL and use its natural structural map from U₂. This leaves the R₁ and R₂ modules and their arrow map untouched. Morphisms of the image leaf components are uniquely specified by the morphism on U₂ carrying L into L', as proved for X(U,L). Hence the functor is fully faithful on the entire stated subcategory, including when U₂=0; it preserves bricks and pairwise Hom vanishing.

The replacement has local Nakayama vertices and locally free form

    3r₁²+3r₂²+s²−3r₁r₂−3r₂s,

which vanishes at (1,2,3). [The explicit missing-weight theorem for locally free modules](2026-11-27-040024-quadratic-classification-for-acyclic-tensor-algebras-over-local-nakayama-algebras.md) gives E-infinitude. An infinite semibrick therefore exists, and removing the scalar-source simple if present leaves infinitely many objects in the fully faithful subcategory. Its image gives E-infinitude of the original path. This argument also works over any field using the all-fields equivalence between an infinite semibrick and E-infinitude [Claim 9](../../../threads/brick-semibrick-bicompact/CLAIMS.md#9-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse). The originals with additional vertices containing this three-vertex path as a full subquiver of a tree inherit the obstruction by inflation.

## Classification for any endomorphism of a split local Nakayama low ring

Assume the skew square-zero hypothesis, R=k[x]/(xᵐ), and let q be the x-adic order of σ(x), taking q=m if σ(x)=0. Then the inclusion R⊂S is brick-finite exactly when q≤3. If q≥4 the integral weight (3,−2) is missing over every field. Indeed on U=R/(x⁴) the image T=σ(R) acts by scalars. Thus all L_λ from the preceding construction are T-submodules. The formula for the high dimensions of the S-span of each xʲU is unchanged. Over finite k use the same scalar-extension argument.

For q≤3 use the exact reduction to T⊂R. For σ(x)=0 this is already proved. Otherwise represent f=σ(x) by a polynomial of order q and set m'=q⌈m/q⌉. In R'=k[x]/(x^{m'}), put T'=k[f]. The elements xʲfⁱ for 0≤j<q and 0≤i<m'/q have mutually distinct lowest orders qi+j and nonzero leading coefficients; hence they form a k-basis. Thus R' is free of rank q over T'; both are local Nakayama rings. The two-vertex regular inclusion T'⊂R' has positive definite form, because after rescaling by dim T' its form is r²+q s²−q r s and q≤3. By the local Nakayama classification it is brick-finite. Reduction modulo xᵐ surjects on the two vertex rings and the high regular arrow and therefore realizes the inclusion algebra T⊂R as a quotient. This proves the positive direction, including when q does not divide m.
