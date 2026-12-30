# FDA23-045: actual mutation orbits and all complements of an almost complete tilting complex

Date: 2026-11-21T06:56:41+09:00
Agent: Codex

## Scope

Schröer, [§13.5, Question 13.41, p. 247](../QUESTIONS.md#fda23-045-bounded-spread-in-a-derived-equivalence-class), asks for bounded global-dimension spread within each derived class. We work in the finite-global-dimension case, which is preserved by derived equivalence. This note treats all tilting completions of a fixed almost complete tilting complex and gives an exact test for indefinitely repeating a block mutation. A finite-field example has five simples and nonzero signed area in the three-arrow pencil calculation of [Claim 73](2026-11-21-062855-generator-quotient-and-wild-corner.md). All equivalences below come from actual tilting complexes. These are agent proofs, pending independent audit.

Let A be finite-dimensional over a field, basic up to Morita equivalence, d=gldim A<∞, and D=Dᵇ(mod A) for right modules. Write ν for the Serre functor. Start at A=W⊕P in D, partitioning the indecomposable projectives into two nonempty sets. Starting at a different tilting object amounts to taking its endomorphism algebra as A. Write U=thick(W), and S_j for the simples at the omitted projectives. In D every object is perfect. The following two elementary tests will be used repeatedly.

* Z∈U iff Hom(Z,S_j[i])=0 for all j,i: taking maps from a minimal projective complex to a simple kills every differential and detects each occurrence of its projective cover.
* W-perpendicular objects (Hom(W,Z[i])=0 for all i) are exactly those whose cohomology has only omitted composition factors; this follows by projectivity. Their category is N=thick(S_j: all j).

## An exact test for an iterated block mutation

For each moving summand P_{j,n}, complete a minimal left add W approximation to a triangle
```
P_{j,n} → W_{j,n} → P_{j,n+1} → P_{j,n}[1].
```
Set T_n=W⊕⊕_j P_{j,n}. Take the basic version as usual. These are the successive left silting mutations and are silting by [Aihara–Iyama](https://doi.org/10.1112/jlms/jdr055). We distinguish tilting, which also needs negative Hom vanishing.

**Theorem.** The following conditions are equivalent: (i) some T_n with n>d is tilting, (ii) νW∈U, (iii) every T_n is tilting. In case (iii), exactly one of the following applies:

1. If νU=U, every endomorphism algebra End(T_n) has global dimension exactly d.
2. If νU is properly contained in U, there is a fixed integer a≥0 such that gldim End(T_n)≥n+a for every n. Such an example would refute the original question. Its corner E=End(W) must have pd(DE)_E finite but id E_E infinite, i.e. it would also violate Gorenstein symmetry. We have no example of that asymmetry.

**Proof of the test.** The triangles give Hom(P_{i,n},S_j[l])=Hom(P_{i,0},S_j[l−n]) for all l. If T_n is tilting, its omitted simples in the transported module heart are exactly S_j[n]. Indeed their Hom from T_n is concentrated in degree zero and supported at the indicated single projective, of dimension dim_k End(S_j). To justify simplicity without assuming split residues, the descended module is supported at one vertex and has division endomorphism ring End(S_j); over a finite-dimensional local quotient any nonsimple module with only that simple composition factor has a nonzero noninvertible endomorphism via its top and socle. The supported vertex identifications remain distinct: in the triangles the summands correspond under the usual silting mutation bijection, and the displayed Hom spaces detect them individually.

In that heart νW is a sum of injectives. Therefore Hom(νW,S_j[l])=0 for l<n (negative degrees between heart objects). In the original heart νW is also a module and all these Hom vanish outside [0,d]. Thus n>d forces νW∈U. Conversely assume νW∈U. Its original minimal projective resolution has terms in add W in degrees [−d,0]. For any silting T containing W, Serre duality gives Hom(W,T[−i])=D Hom(T,νW[i])=0 for i>0, since νW is built from nonnegative shifts of W. Induct from a tilting T_n. Its next mutation is a two-term complex [P_n→W_n] in degrees −1,0 over End(T_n), together with W in degree zero. The just-proved vanishing Hom(W,[P_n→W_n][−1]) says Hom(W,P_n)→Hom(W,W_n) is injective. A degree −1 self-map of the two-term complex would have to be a map W_n→P_n killed by the differential into W_n; injectivity makes it zero. Maps from the cone to W in negative degree vanish by support, and lower negative degrees are empty. This proves tilting. In particular all the derived equivalences in the theorem are ordinary derived Morita equivalences.

If νU⊊U then ν⁻¹W∉U. Thus Hom(ν⁻¹W,S_j[l])≠0 for some j,l, and by Serre duality Ext_A^a(S_j,W)≠0 for a=−l≥0. For the n-th heart this is a nonzero Ext^{n+a}(S_j[n],W), proving the growth assertion. Under U≃Kᵇ(proj E), νW corresponds to DE in degree zero: Hom(W,νW[i])=D Hom(W,W[−i]). It follows that DE has finite right projective dimension. If id E_E were finite then E would belong to thick(DE) by its finite injective coresolution, forcing U=νU. This is a necessary obstruction, with no assertion that an arbitrary hypothetical asymmetric corner has such a realization.

For νU=U, also νN=N. In both hearts N has a finite-length heart generated by the omitted simples. The shift [n] identifies their old extension closure with the new one and hence identifies their restricted bounded t-structures by truncation. In particular all cohomological degrees of ν⁻¹S_j, an object in N, transfer unchanged for ν⁻¹S_j[n]. The injective dimension of a module Y over a finite-global-dimension algebra equals the highest nonzero cohomological degree of ν⁻¹Y: apply ν⁻¹ to its minimal injective coresolution, obtaining a minimal projective complex in nonnegative degrees whose last cokernel is nonzero. Thus the injective dimensions of the omitted simples are unchanged. The injective dimensions of the projective summands of W also stay unchanged. Their minimal injective coresolutions are ν of complexes in add W, since ν⁻¹W∈U. Over the new heart these same complexes of νW are still injective, still minimal (the radical maps between fixed summands have not changed), and still resolve W.

Finally for any finite-global-dimension algebra and any partition of its indecomposable projectives, its global dimension equals the maximum of the injective dimensions of the retained projectives and of the omitted simples. Indeed if a minimal projective resolution has maximal length g and its last term contains Q_i, then Ext^g to the top of Q_i is nonzero, and Ext^g to Q_i is also nonzero (projection to Q_i cannot factor across the radical last differential). Use the appropriate one for the partition. This proves equality of global dimensions. The same argument establishes equality for *any* two tilting hearts retaining W and simultaneously shifting the omitted simples when νU=U. Right mutations follow by passage to opposite categories.

## One moving summand, including arbitrary tilting complements

Suppose P is indecomposable, with simple S. The global dimensions of End(W⊕X) for **all** basic tilting completions are bounded. More precisely, either there are at most 2d+1 basic completions, or all completions have global dimension d. The alternatives can be read as disjoint cases by testing νU=U.

Indeed N is the full subcategory supported at S. Any object of N with division endomorphism ring and zero negative self-Hom is a shift of S. If its highest and lowest nonzero cohomology degrees are b>a, the canonical top projection, a nonzero map from the top cohomology to the bottom cohomology through S, and the shifted bottom inclusion compose to a nonzero map in degree a−b (check it on Hᵇ). If there is just one cohomology degree, the top-to-socle argument excludes any nonsimple module. The new omitted simple is therefore S[t] for some t, *without* assuming the completion was reached by mutations.

If νW∈U then ν⁻¹S∈N by the two tests and is a shift of S by the preceding paragraph. Thus νS is a shift of S too and ν⁻¹W∈U. Conversely ν⁻¹W∈U implies νW∈U, by the same argument with νS. In the stable case νU=U the proof above applies to every t and yields equality d. Both left and right mutations can be iterated indefinitely and realize every t.

In the other case there are integers i,j in [0,d] with Hom(νW,S[i])≠0 and Ext^j(S,W)≠0. This follows from the first test for νW and ν⁻¹W and Serre duality. Negative Hom vanishing between new modules (including νW and W) gives −j≤t≤i. Each t specifies at most one basic completion: the new nonpositive aisle consists exactly of objects Y satisfying
```
Hom(W,Y[l])=0 for l>0,     Hom(Y,S[t][l])=0 for l<0.
```
One direction is t-structure orthogonality and projectivity of W. Conversely, if Y has nonzero positive cohomology in the new heart, its highest such cohomology is supported at the omitted simple by the first condition. Its quotient onto S[t] then gives a nonzero map from Y to a negative shift of S[t]. The aisle determines the heart and its basic projective generator, proving the finite assertion. This settles every corank-one completion family irrespective of connectedness of the full tilting graph.

## An infinite family in one derived class, with a signed-area check

Fix k=𝔽₅. Use the symmetric five-dimensional local algebra R with basis 1,x,y,z,u, squares x²=y²=z²=u, mixed products among x,y,z zero and Ju=uJ=0. Let G=R⊕S⊕J⊕X⊕Y. Here S is simple, J the radical, and X,Y are the pencils from one top generator with respective bottom spaces k,k² and three images (0,0,1), (e₁,e₂,0). Each pencil is a brick and the two pencil Hom spaces between them are zero by the displayed matrices. The input quotient of [Claim 73](2026-11-21-062855-generator-quotient-and-wild-corner.md) is k×k, so B=End_R(G) has finite global dimension (the explicit semibrick and approximation proof works over this field). The area δ=pw−qv for the two extra pencils is −1, and the off-diagonal Cartan difference of the quotient is zero.

Retain only the projective from R. It is ν-fixed since R is symmetric: ν_B Hom_R(G,R)=D Hom_R(R,G)≅Hom_R(G,DR)≅Hom_R(G,R). An explicit right-mutation sequence yields
```
B_n = End_R(R ⊕ ΩⁿS ⊕ ΩⁿJ ⊕ ΩⁿX ⊕ ΩⁿY).
```
At each step take projective covers of the moving modules. Their kernels embed in projectives and these inclusions are left add R approximations since R is injective; the covers are right approximations. This gives actual [Hu–Xi add-split derived equivalences](https://doi.org/10.1016/j.aim.2011.01.023). Equivalently take the complementary right mutation complex from the arrows Hom(G,R^a)→Hom(G,Z) and retain Hom(G,R). The stable category syzygy is an equivalence, so all moving summands stay indecomposable, mutually distinct, and nonprojective.

For a nonsimple summand with top v and bottom w, Ω changes these to (3v−w,v). The socle of the projective cover is contained in its kernel, giving socle dimension v; total kernel dimension is 5v−(v+w). The same formula starts at S=(1,0); no term in the listed forward orbits is the simple again, by the recurrence (for X,Y their negative Kronecker quadratic norms are preserved). Syzygies of S have unbounded dimensions (starting (1,0),(3,1),(8,3),...). Thus the basic endomorphism algebra dimensions are unbounded already on the R-to-summand Hom entries, and there are infinitely many Morita classes. The matrix of the simultaneous change has determinant one, preserving δ. The global dimension is exactly **3 throughout**, by the ν-stable case and the seed check below.

[Reproducible QPA check](2026-11-21-fixed-summand-mutation-check.py) verifies the finite field, the complete endomorphism presentations, and the global dimensions of the first two algebras. Their dimensions are 61 and 141. Run with the repository's .venv/bin/python. The triangles and the coresolution argument give the infinite conclusion.

## Alternating two different mutation vertices

There is a second infinite orbit from the very same seed which genuinely changes global dimension. Keep the regular pencils X,Y and the summand R fixed, and use
```
G̃_n=R⊕I_n⊕I_{n+1}⊕X⊕Y,    I_j=Ω^j S,    B̃_n=End_R(G̃_n).
```
Starting at the 61-dimensional B, replace I_n by I_{n+2} and then move the other transjective vertex on the following step. The preinjective three-arrow Kronecker mesh, as a short exact sequence of R-modules, is
```
0 → I_{n+2} → I_{n+1}³ → I_n → 0.
```
Here I_0 is represented by the source simple (k,0). The kernel-of-V³→W reflection followed by exchange of vertices is exactly the pencil of Ω for R: the kernel in the radical of the projective cover has that top, bottom V, and coordinate projections supplied by x_i x_j=δ_ij u. This identifies the usual consecutive preinjectives and their mesh for every n (also obtained by reflecting the injective-end mesh starting at I_0). The regular pencils X,Y, of quadratic norm −1, are never among these endpoints.

We verify the two approximation conditions over R. Pencil morphisms from retained pencil summands to I_n and from I_{n+2} to retained pencil summands factor by the corresponding almost split morphisms in the Kronecker category, since these sources and targets are distinct from the relevant endpoints. Additional R-morphisms are the arbitrary top-to-socle maps. On the right they lift because the epimorphism is onto on the bottom space; at I_0 the pencil Hom already accounts for every map to S. On the left they extend because the first map is injective on the top space. Maps out of R lift and maps into R extend, by projectivity and injectivity. Thus this is an add-split sequence with all the retained summands. Hu–Xi gives the derived equivalence at every step, or explicitly one retains their projectives and takes the cone/shift of the map of projectives corresponding to I_{n+1}³→I_n for the right mutation.

**The set of global dimensions attained by this alternating sequence is exactly {3,4}.** To bound it apply n simultaneous cosyzygies to all nonprojective summands of each G̃_n. The R-only retained projective is ν-fixed, and the same projective-injective add-split construction as above goes in either direction. Finiteness and equality of global dimensions hold by the block theorem. The normalized generator is R⊕S⊕J⊕Ω^{−n}X⊕Ω^{−n}Y. The last two pencils are the same inverse reflection applied n times to X,Y; its cokernel construction is inverse on these nonsimple regular pencils, so their pencil endomorphism algebra remains k×k. Claim 73 now gives global dimension ≤4. This argument is noncircular: finite global dimension of each G̃_n already follows from the add-split equivalences to the seed. Every such generator-cogenerator has endomorphism global dimension ≥3 since an upper bound of 2 would put every module in its additive closure by Auslander's lemma, whereas the I_j already give infinite representation type. The script independently computes gldim B̃_0=3 and gldim B̃_1=4, with dimensions 61 and 153. The theoretical bounds cover every index. No claim is made here about all tilting hearts of this five-simple category.

More generally use a fixed finite list of regular pencils instead of X,Y, at the same symmetric corner (over an algebraically closed field, or for split pencils as here). If the pencil endomorphism algebra C has finite global dimension, the same two approximation checks, common reflection and Claim 73 give one ordinary derived class and
```
gldim C ≤ gldim B̃_n ≤ gldim C+4
```
for every n. Thus merely separating the starting index of the transjective pair from a fixed regular configuration cannot yield unbounded spread.

## Leaving the alternating sequence at its dimension-four representative

Here is a reusable extremal Ext test. Use the path-order algebra and right modules. At a split vertex x with no loop, suppose the minimal left approximation of its projective by the other projectives is monic. The associated two-term mutation is tilting: positive Hom vanishes by silting mutation and degree −1 maps vanish by injectivity. Write its simple objects back in the original category. They are S_x[1] and, for i≠x, the ordinary modules E_i with one coordinate at i and one coordinate at x for each arrow i→x. Such an arrow takes the generator at i to its corresponding basis vector at x; all remaining arrows act as zero. This description assumes a split basic admissible quiver presentation. The left approximation has precisely the maps P_x→P_i from those arrows, since every positive-length path ending at x factors through its last arrow. On E_i, evaluation of the approximation gives an isomorphism from the space of maps out of its middle term to the space of maps out of P_x. Hence all shifted Hom from the moving cone to E_i vanish, and the retained projectives detect the single coordinate i. The analogous calculation for S_x[1] detects just the moving summand. These tests identify the new simples under the equivalence.

If the old global dimension is d, all new simple-to-simple Ext vanish above d+1. In degree d+1 the only possibly nonzero groups are
```
Ext_new^{d+1}(S_x[1],E_i) = Ext_old^d(S_x,E_i),   i≠x.
```
This follows directly by subtracting the shift of the source from the shift of the target in derived Hom.

For the 153-dimensional algebra use the QPA path-order presentation, with vertices 1,...,5 corresponding to R,J,I₂,X,Y (opposite to endomorphisms written in functional composition; dualizing complexes transfers all conclusions back). All four vertices other than the R-summand, namely x=2,3,4,5, have no loop (vertex 1 is the regular module R). Here the joint incoming map from retained modules onto G_x is epic: every map R→G_x is in the categorical radical and factors through the tuple of incoming arrows, and R generates. Precomposition therefore makes the required projective approximation monic. For x=4 and x=5 the four old degree-four groups in the displayed test have dimensions (0,0,0,0) over the prime field of order five. In both new hearts Ext⁴(E₃,E₂) has dimension **23**. These are exact syzygy and Hom computations over the finite field from the linked script. Thus both off-sequence neighbors also have global dimension exactly **4**.

### A path from dimension three to four to five

At the same 153-dimensional representative choose x=3, the summand I₂. The arrows ending at 3 come from 1 once, 4 twice and 5 five times. Thus the tilting complex is the sum of the four retained projectives and
```
[P₃ → P₁ ⊕ P₄² ⊕ P₅⁵]     (degrees −1,0),
```
with the indicated arrow maps as components. The monicity argument above applies. Vertex 2 has no arrow to 3, so its new simple E₂ is just the old S₂. In the retained order 1,2,4,5 the script gives the four dimensions in the degree-five test as (0,23,0,0). In particular
```
dim Ext_new⁵(S₃[1],S₂) = dim Ext_old⁴(S₃,S₂) = 23.
```
This proves that this third representative has global dimension exactly 5. The check does not require reconstructing its bound quiver. The same script tests the remaining move x=2 and gives four zero degree-five groups. The alternative x=3 step moves the *newer* transjective vertex, whereas continuing the positive alternating mesh at this member would replace the older one. Thus the whole class contains at least {3,4,5}, while the specified forward alternating sequence has spectrum exactly {3,4}.

There is a general obstruction to iterating strict increases without a pause. At a left single-vertex tilting mutation of a split loop-free presentation from dimension d to d+1, only the moved simple can have projective dimension d+1. Indeed the displayed shift test vanishes for every other simple source in degree d+1 against every simple target, hence against every module by finite length. Another strict increase at the next **left** mutation must therefore move the same vertex: its source before shifting must already have nonzero degree-(d+1) Ext to a module. Inductively a strictly increasing sequence of such steps has a single moving vertex. The corank-one theorem bounds its length by the starting d, since in the unstable case its omitted simple is S[n] with n≤d and in the stable case there is no increase. An unbounded construction by left mutations must include steps that do not increase global dimension or leave these hypotheses. The argument makes no assumption on a next right mutation.

### The next right mutation reaches six

Use the path-order convention above. Write G_i for the five modules of the 153-dimensional representative, x=3, y=2, and H(Z)=Hom_R(Z,⊕G_i), so P_i=H(G_i) and Hom(P_i,P_j)=Hom_R(G_j,G_i). Let β:D→G_x be the joint incoming arrow map producing the preceding monic differential H(β):P_x→H(D). It is onto as an R-map since R generates. Write C=coker H(β); this ordinary module is the moving projective in the new tilting heart. Let T=C⊕(⊕_{i≠x}P_i).

**Right mutation is tilting.** Embed G_y into R^q by a map u (R is an injective cogenerator). The induced map h=H(u):P₁^q→P_y has the following property in add T: precomposition with h detects maps from P_y into every retained projective V of the right mutation at y. For V=P_j this is injectivity of composition with u on Hom_R(G_j,G_y). For V=C use projectivity of P_y in the original heart to identify Hom(P_y,C) with
```
Hom_R(D,G_y) / {aβ : a:G_x→G_y}.
```
If u f factors through β, then f kills ker β since u is monic, so f also factors through the epimorphism β. This proves detection for V=C, hence for sums and summands. A minimal right approximation g:L→P_y by the retained projectives now detects the same maps because h factors through it. The right mutation replaces P_y by [L→P_y] in degrees 0,1. Negative maps from this complex to a retained projective are maps P_y→V vanishing on g, all zero. A degree −1 self-map would give such a map into L and is likewise zero. The reverse negative Hom and lower degrees vanish by support. Silting mutation gives the positive vanishings, hence this is an ordinary tilting equivalence.

**Its size and extremal Ext.** In the dimension-five heart write A=S₃[1], B=S₂. Its only fifth Ext between simples is Ext⁵(A,B) of dimension 23. Its arrows out of vertex 2 have multiplicities (0,0,28,0,0): these are the old Ext¹(S₂,E_i) for i≠3 and old Ext²(S₂,S₃) for i=3. They are verified in the script. In particular B has no loop, and the right approximation above is exactly C²⁸→P₂ with the 28 irreducible maps as components. The new simple at 2 is B[−1]. The new simple at 3 is the universal extension F given by 0→A→F→B²⁸→0 in the dimension-five heart (the right-hand dual of the left-mutation simple calculation). All other simples stay unchanged. The long exact sequence gives an isomorphism
```
Ext_new⁶(F,B[−1]) ≅ Ext_old⁵(F,B) ≅ Ext_old⁵(A,B),
```
because Ext_old⁵(B,B)=Ext_old⁶(B,B)=0. Its dimension is 23. All higher Ext vanish by the shifts, so the global dimension is exactly **6**. This is the only nonzero sixth Ext among simple pairs. More generally such a right tilt at a loop-free simple target of a nonzero maximal Ext from a *different* simple raises global dimension whenever the tilt is ordinary tilting: the last map onto that maximal Ext is surjective since the next Ext vanishes. The dual assertion applies to left tilts. No presentation of the dimension-six heart is needed for this proof.

**再開点。** 大域次元 3→4→5→6 は同じ導来同値類内の確定した有限列である。最後の二段は頂点 3 の左変異と頂点 2 の右変異で、六次の単純間 Ext は (F,B[−1]) の一対のみ、次元は 23。直ちに 7 を取るには頂点 3 の左変異か頂点 2 の右変異に限られ、tilting でさえあればこの最高次 Ext は残る。次は C²⁸→P₂ と P₃→P₁⊕P₄²⊕P₅⁵ を同じ元の複体圏に展開し、負次数 Hom が消えるかを調べる。一般化には、この二つの向きを交互に選ぶ際、評価写像の単射性を帰納的に保つ条件が必要である。単向きの一頂点変異の反復だけでは非有界列は得られない。一般の FDA23-045 は未解決である。
