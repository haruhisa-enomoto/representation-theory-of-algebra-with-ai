# Canonical coefficient flags by matrix blowup and a bilinear Hom bound

Date: 2026-12-29T12:18:42+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

This strengthens the method in the note [2026-12-06-232422](2026-12-06-232422-generic-pivots-for-the-submodules-at-a-scalar-socle-leaf.md). No finiteness assumption on the lattice of submodules is needed.

Let Γ be a finite-dimensional algebra over an algebraically closed field and E a finite left Γ-module. A configuration X=(V,K) has K⊂E⊗V a Γ-submodule, with V an r-dimensional vector space and only E carrying the action. The morphisms X→Y=(W,L) are the g:V→W satisfying (1⊗g)K⊂L. For a linear subspace U⊂E write K_U=K∩(U⊗V) and d_X(U)=dim K_U. We may simply take Γ=k, or enlarge Γ to all operators on E preserving the configurations under discussion.

## Canonical flag and split limit

For s real maximize d_X(U)−s dim U over all linear subspaces U⊂E. The largest maximizer P(s) exists and is a Γ-submodule. Indeed the function is supermodular because K_U+K_T⊂K_{U+T} and K_U∩K_T=K_{U∩T}, so the sum and intersection of maximizers are maximizers. Every unit of Γ preserves the largest one. Since the field is infinite the units span Γ, by considering 1+ta. If s<t, each maximizer Q at t lies in each maximizer P at s. Comparing P,Q with P+Q,P∩Q improves the sum by at least (t−s)dim Q/(P∩Q), which must vanish. There are only finitely many dimension tuples. Thus except at rational breakpoints we get a unique maximizer from a chain

    0=P_0<P_1<⋯<P_h=E.

The value changes from P_{i−1} to P_i at slope λ_i as s decreases, with r≥λ_1>⋯>λ_h≥0. Both are maximizers there. Write λ_0=r, λ_{h+1}=0 and μ_i=λ_i−λ_{i+1} for 0≤i≤h. Zero-width endpoint plateaux cause no problem. Then

    d_X(P_i)−d_X(P_{i−1})=λ_i dim(P_i/P_{i−1}),
    d_X(P_j)=Σ_i μ_i dim(P_i∩P_j).

The second formula follows by telescoping dimensions and using nestedness.

We use the rectangular blowup theorem in the same way as [2026-11-18-182219](2026-11-18-182219-maps-from-a-fixed-module-to-variable-targets-on-two-corners.md), including its argument adjoining arbitrary rows to remove a prescribed maximum excess. For a rational s∈[0,r], a sufficiently divisible m admits a coefficient projection π:V^m→k^(ms) such that

    dim ker[(1⊗π)|K^m]=m max_U(d_X(U)−s dim U).                 (1)

To verify this first clear denominators by b. In the matrix space on K^b with projections π:V^b→k^(bs), any input subspace T has joint image U⊗k^(bs), where U is the span of all coefficient contractions of T. Then T⊂(K_U)^b. Conversely (K_U)^b gives excess at least b(d_X(U)−s dim U). This proves the maximum excess formula, hence (1) by tensor blowup. A further multiple works by repeating, because the upper rank bound is attained on a block diagonal. Full projection rank and minimum kernel rank are open conditions. Formula (1) also holds at s=0 directly. The tensor blowup theorem used here is Ivanyos–Qiao–Subrahmanyam, arXiv:1512.03531v6, as filed in the cited note.

Choose one m for all breakpoints. On a general coefficient flag 0=F_0⊂F_1⊂⋯⊂F_{h+1}=V^m with codim F_i=mλ_i, all quotient projections π_i attain (1). The flags with each condition are nonempty opens, since any projection kernel occurs in a flag of these dimensions. For any maximizing U at λ_i, the kernel of π_i on K^m lies in (K_U)^m and π_i maps (K_U)^m onto U⊗(V^m/F_i). Indeed that restricted kernel alone is at least the number in (1), forcing both assertions.

Consequently the image of K^m∩(E⊗F_{i+1}) in E⊗(F_{i+1}/F_i) is precisely P_i⊗(F_{i+1}/F_i). The upper bound uses P_i maximizing at λ_{i+1}, and the lower bound uses P_i maximizing at λ_i. Also at λ_i the induced map

    (K_{P_i}/K_{P_{i−1}})^m → (P_i/P_{i−1})⊗(V^m/F_i)

is a Γ-isomorphism. Its inclusion in (P_i/P_{i−1})⊗V^m thus splits, and the splitting descends to one copy by composing the inclusion and projection on a single direct summand.

Weight the blocks of a splitting of F increasingly strongly toward lower indices, so the limit of K^m is its initial subspace with leading terms in the largest nonzero block. Explicitly use the diagonal multiplication t^(h−i) on F_{i+1}/F_i, and rescale each adapted basis vector individually by t^(i−h) for its leading index i before taking t=0. The flat Grassmannian limit is

    K^0=⊕_{i=0}^h P_i⊗k^(mμ_i).                                   (2)

It follows by upper semicontinuity of intersection dimensions that

    d_X(U)≤Σ_i μ_i dim(U∩P_i)

for all linear U. Call U saturated when equality holds. This includes the whole chain by the telescoping formula. On saturated subspaces, both K_U^m and the image of U⊗V^m in the quotient by K^m specialize to precisely the corresponding spaces for (2), by constant dimension.

## Bilinear estimate

Suppose X and Y have a common flag P_i, allowing insertion of additional zero-width indices for which the corresponding subspaces are saturated for both. Write μ_i for X and ν_i for Y. Fix any collection S of subspaces saturated for both, including the flag. For i<j define e_{ij} as the dimension of the space of Γ-endomorphisms of P_j/P_i preserving all

    ((U∩P_j)+P_i)/P_i,    U∈S.

Then

    dim Hom(X,Y) ≥ (dim V)(dim W) − Σ_{i<j} e_{ij} ν_i μ_j.          (3)

Indeed take one common m for (2) on both sides. The map Hom_k(V^m,W^m)→Hom_Γ(K^m,(E⊗W^m)/L^m) defining morphisms lands in the space of maps preserving the constraints from S, meaning that (K_U)^m maps into the image of U⊗W^m. This space has upper semicontinuous dimension along the simultaneous degenerations because the relevant subspaces vary with constant dimensions. One may retain finitely many U, since finitely many already define the limiting space by linear equations. At the split limit a block is a Γ-map P_j→E/P_i. The constraints for U=P_i and U=P_j say it factors through an endomorphism of P_j/P_i if i<j and is zero otherwise. The remaining constraints give exactly e_{ij}. Counting multiplicities and dividing by m² proves (3).

For X=Y the theorem in particular gives the exact bound

    dim End(X) ≥ Σ_i μ_i² + Σ_{i<j}(2−e_{ij})μ_i μ_j.

It is enough to use the flag for S. Further saturated subspaces can strengthen the bound. In a socle-cut configuration all these dimensions of morphism spaces are the ordinary ones by the [2026-11-18-124844](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md) note. For example, if every section of E has endomorphism space of dimension at most two, every brick has rank at most √(dim E+1) by Cauchy–Schwarz. This last sufficient condition does not follow from brick-discreteness alone.

## An elementary version before blowup

For the generic pivots of a single configuration, the inclusions P_i⊂P_{i+1} still hold if the submodule lattice is infinite. Fix an otherwise general partial flag and vary just the intermediate line L inside a two-dimensional quotient. For distinct lines L,M in the generic open one has P_i(L)⊂P_{i+1}(M) by contraction from L to the quotient by M. On the generic open where both Grassmannian-valued maps are regular, closed incidence gives the same inclusion at M=L. If their dimensions agree, both maps are constant on that open. Any repeated plateau is then constant on the entire general flag locus. Changing the flag at just one position either leaves one of the repeated pivots unchanged, or is a change between the two equal pivots just considered. Invariance under all these elementary modifications on the general locus implies constancy, since the corresponding minimal parabolics generate GL(V). The blowup proof avoids any need to track variable singleton pivots.

## Maps and endomorphisms in an isolated coefficient configuration



With the notation above suppose X=(V,K) is a configuration with scalar stabilizer algebra and open GL(V)-orbit in its Γ-submodule Grassmannian. It suffices throughout for the orbit to be open in an open set containing K. This is the case for admissible scalar-brick configurations in a socle cut under brick-discreteness. Indeed admissibility on a fixed Grassmannian is open, scalar stabilizer is open by the rank criterion, and each bounded-rank brick locus is a finite union of equal-dimensional orbits. Each orbit is open there since its boundary can only contain strictly smaller dimensional orbits.

Write N for the quotient, ι and π for the two structure maps, and r=dim V. The map

    Ψ: End(V)→Hom_Γ(K,N),       b ↦ π(1⊗b)ι

has kernel k and its image is exactly the space of sums of morphisms through E. To see this, vary ι in Hom_Γ(K,E⊗V). An open set of embeddings has image in the fixed orbit. The group Aut_Γ(K)×GL(V) therefore acts with open orbit on this Hom space and the stabilizer consists of the common scalars. Its derivative is onto, either by dimension and the explicitly one-dimensional kernel or smoothness. Thus every embedding perturbation f is of the form (1⊗b)ι+ιa for some b and a. Dually every quotient perturbation h is π(1⊗c)+dπ. Consequently all πf and hι lie in im Ψ. Moreover im Ψ is stable under precomposition with any a∈End_Γ(K), since π(1⊗b)ιa is of the form πf. The dual conclusion holds as well. Given u:K→E and v:E→N, incorporate them into f,h via one chosen coefficient coordinate. Then vu=hf=h(1⊗b)ι+hιa lies in im Ψ. The reverse containment is immediate. In particular

    dim End_Γ K=1+r(dim Hom_Γ(K,E)−r),
    dim End_Γ N=1+r(dim Hom_Γ(E,N)−r).

### Preservation of the canonical flags

For every linear subspace P⊂E and every f:K→E as above one has

    f(K_P)⊗V ⊂ K+P⊗V.

Indeed ιa+(1⊗b)ι represents any f⊗v, and the second term preserves P. If P is any plateau of the canonical flag, f(K_P)⊂P. This is tautological for P=E. Otherwise P is a maximizer at a slope s<r, except possibly a zero-width endpoint P=0 where the assertion is automatic. If f(K_P) contains y outside P, the enlargement P+ky has d_X increment r by the preceding containment, contradicting maximality. Dually every map E→N preserves this filtration. In more detail the dual configuration on E* has K'=N*, and the identity

    d_{X^*}(P^⊥)=r(dim E−dim P)−dim K+d_X(P)

takes maximizing subspaces at s to maximizing annihilators at r−s. Applying the first assertion at the unique maximizers on open slope intervals gives the dual assertion at each plateau. Consequently all endomorphisms of K and N preserve their respective induced flags, by composing with the canonical coordinate projections and inclusions.

### Removing a simple subobject

Let S⊂E be a simple submodule. Write K_S=S⊗U for U⊂V. Let X' be the configuration over E/S given by the image of K and the same V. Then

    dim End(X')=1+(r−dim U) dim Hom_Γ(K,S).

Indeed the operators preserving the image of K modulo S⊗V are exactly those whose image under Ψ lies in Hom_Γ(K,S⊗(V/U)) as a subspace of Hom_Γ(K,N). All maps in this latter space factor through sums of E by taking coordinate lifts into S⊗V and then composing S→E with the corresponding coordinate inclusion followed by π. This proves the formula. Dually if T is a simple quotient of E and Q its kernel, write the image of K in T⊗V as T⊗U. For the subconfiguration X''=(V,K_Q) over Q one has

    dim End(X'')=1+(dim U) dim Hom_Γ(T,N).

No admissibility hypothesis is used in the two identities. In particular removal of S⊂J may create a pure copy of J/S, so applying the admissible interval estimate afterwards requires a separate argument.
