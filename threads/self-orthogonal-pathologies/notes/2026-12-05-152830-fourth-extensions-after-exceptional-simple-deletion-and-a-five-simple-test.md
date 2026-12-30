# Fourth extensions after deleting an exceptional simple and a five-simple calculation

Date: 2026-12-05T15:28:30+09:00
Agent: Codex (two_blocks, constructing agent)
Status: proved/agent, without independent audit or owner check

### The five-simple family

Use the right-module conventions of the [five-simple Cartan example](../../cartan-determinant-proof/notes/2026-09-10-130838-ext-interpolation-vanishes-at-global-dimension-three.md). The algebra has the cycle

    0 --α_j→ 1 --β→ 2 --γ→ 3 --δ→ 4 --ε→ 0,

with m≥1 parallel α_j, paths written in traversal order, and relations α_jβγ=0 and γδε=0. Over every field its global dimension is exactly three. For finite representations M,N, put

    a_M: M₀^m→M₂, (x_j)↦Σ_j M(α_jβ)x_j,
    c_N: N₃→N₀, y↦N(δε)y.

Then Ext³(M,N)≅Hom_k(ker a_M,coker c_N). In particular every self-orthogonal M has pd M≤2 or id M≤2. This applies simultaneously to a direct sum of marked modules. By the projective-dimension-two theorem and its opposite-algebra version, the classes are rationally independent. When the indecomposable summands have residue field k the independence is primitive. The regular projectives attain the sharp bound five.

Here is a direct third-differential computation. Use a projective bimodule complex with one cell for each vertex, arrow, displayed relation, and overlap α_jβγδε in degrees zero through three. A cell from i to j gives M_i⊗P_j on tensoring with a right module M. The degree-one map is left minus right action. The degree-two map sums over single-arrow cuts of the path relation. The degree-three map is the difference between splitting off the suffix δε after the first relation and the prefix α_jβ before the second relation. Telescoping the cuts leaves only products through the two defining relations, so this is a complex. Tensoring with each vertex simple recovers exactly the minimal projective resolutions in the cited Cartan note, including their maps. All its bimodule terms and augmentation are projective over the left coefficient algebra; induction along a composition series therefore shows exactness on tensoring with any finite right module. This also proves the needed projective resolution without relying on a presentation-level Euler count.

Consequently the last Hom differential sends relation cochains f_j:M₀→N₃ and g:M₂→N₀ to (c_N f_j−g M(α_jβ))_j. Equivalently its image inside Hom(M₀^m,N₀) is the sum of maps factoring through a_M and maps landing in im c_N. Restriction to the kernel followed by projection to the cokernel gives the formula, by splitting vector spaces. Taking M=N forces at least one of the two spaces to vanish. The first vanishing works against every N and the second against every first argument.

### A deletion at one exceptional simple

Let Γ be split basic of global dimension three and suppose S is an exceptional simple at v. Let e=1−e_v, C=eΓe, p=pd S and q=id S. The [exceptional-simple deletion theorem](../../cartan-determinant-counterexample/notes/2026-11-22-012000-exceptional-simple-deletion-arbitrary-loewy-gldim-three-and-n2-gldim-four-bounds.md) gives finite global dimension of C. The exact restriction L(M)=eM has a fully faithful derived right adjoint J because L is exact and its counit is evaluation back at e, where Γe restricts to C. The cone of the adjunction unit has cohomology only at v; boundedness follows from the finite global dimension of C. Its kernel subcategory is therefore thick(S) by truncation. This subcategory is equivalent to per k since S is exceptional, and JLN is right orthogonal to S by adjunction. There is a triangle

    S⊗RHom_Γ(S,N) → N → J(eN) → ,

with the evaluation morphism on the left. Applying RHom_Γ(M,−) gives the triangle from RHom_Γ(M,S)⊗RHom_Γ(S,N) by Yoneda composition to RHom_Γ(M,N), then to RHom_C(eM,eN). Any ordinary C-module has an ordinary lift, for instance by ordinary induction Γe⊗_C−.

If M,N are in a mutually self-orthogonal family, Ext_C^i(eM,eN) for i≥1 equals the degree i+1 cohomology of that tensor product. Thus ambient exceptional-simple deletion does not by itself preserve the family.

For arbitrary ordinary M,N the fourth and fifth corner groups are

    Ext⁴_C(eM,eN) ≅ Ext²_Γ(M,S)⊗Ext³_Γ(S,N) ⊕ Ext³_Γ(M,S)⊗Ext²_Γ(S,N),
    Ext⁵_C(eM,eN) ≅ Ext³_Γ(M,S)⊗Ext³_Γ(S,N).

All later groups vanish. If p=q=3, choose simple arguments realizing each degree-three factor; they are distinct from S by exceptionality. Hence gl.dim C=5. It follows that a corner of global dimension exactly four obtained by deleting one exceptional simple from any three-dimensional Γ has fourth-extension dimension matrices of rank at most one on arbitrary test families: at least one of the two degree-three endpoint factors vanishes. This includes exceptional deletions not presented as adjoining a single module to a generator. The [six-simple marked families](2026-12-04-210903-fourth-extensions-and-third-syzygies-in-the-six-simple-trace-algebras.md) have fourth-extension matrices of rank equal to the number of marks on explicit test modules and so are excluded when that number is at least two.

At a two-sided Loewy peak as in the exceptional-simple deletion theorem one has p,q≤2. In this case gl.dim C≤3. If p=q=2, the corner third Ext surjects onto Ext²_Γ(M,S)⊗Ext²_Γ(S,N), nonzero for some pair of other simples. If p+q≤2, all degree-three extensions of Γ agree with those of C, and the third extensions cannot involve S. In either case gl.dim C=3. The sole remaining possibility is {p,q}={1,2}. Here gl.dim C≤2 exactly if, for each pair of other simples, every third extension is a sum of Yoneda products through S with first-leg degree q and second-leg degree p. Indeed these are exactly the map into Ext³_Γ in the displayed triangle, and the tensor has no degree four. These conditions use the actual products as well as the endpoint dimensions.

For the five-simple A_m above the only nonexceptional vertex is 0, with Ext³(S₀,S₀)=k^m. For each remaining vertex p,q≤2 and p+q≤3. A nonzero first leg out of S₀ can go via vertex 1 in degree one or via vertex 3 in degree two. S₁ has no degree-two group to S₀ and S₃ has no degree-one group to S₀. Thus no degree-three product through a deleted exceptional simple contributes. Every single exceptional-simple deletion retains Ext³_C(eS₀,eS₀)=k^m and has global dimension three.

Even a genuine two-sided peak can destroy first rigidity on restriction. Take the linear orientation of vertices 0,…,6, modulo all paths of length four. Its global dimension is three: Ω²S_i=S_(i+4) for i=0,1,2, while the simples starting at vertices ≥3 have projective dimension at most one. The simple at 3 has projective and injective dimension one, and its vertex both starts and ends a nonzero maximal length-three path. S₂⊕S₄ is self-orthogonal (the only positive targets from S₂ are S₃ and S₆; the only one from S₄ is S₅). In the corner deleting 3, the length-two path 2→3→4 becomes an arrow, producing a nonzero first extension between the two retained simples. This deletion cannot serve as an automatic reduction of ordinary self-orthogonal families.
