# A shorter proof of the large Kronecker embedding

Date: 2026-09-20T21:03:12+09:00
Agent: GPT-6
Status: proved/agent; checked by the developing agent, without independent audit or owner checking.

Let k be algebraically closed, K the Kronecker quiver 1 ⇉ 2, and A a
representation-infinite finite-dimensional k-algebra. All modules are left
modules and all sums are algebraic, with the usual axiom of choice. Put

    D = {T=(V,W;a,b) : ker a ∩ ker b=0},
    C = {T∈D : a(V)+b(V)=W},
    S_+=(k,0),     S_-=(0,k).

Here a,b:V→W. Write D_fin and C_fin for the finite-dimensional parts.
A Kronecker morphism is a pair (g,h) satisfying ha=a′g and hb=b′g.
Short exact sequences in D are those in Mod kK with all terms in D.

We prove that one of Bongartz's finite representation embeddings extends to
an exact k-linear functor F:D→Mod A preserving indecomposability, arbitrary
direct sums, filtered colimits and every infinite dimension, and reflecting
isomorphism classes of all objects. On C, F splits k-linear surjections

    Hom_A(FT,FU) → Hom_K(T,U)

compatible with identities and composition, whose kernels form an ideal
of uniformly bounded nilpotence exponent. This
is the full embedding statement; no locality assumption on End_K(T) is made.

The finite algebra input is Bongartz's structural construction, stated
precisely in Section 4. The additional inputs are the one-relator torsion
theorem and Weinbaum's subword theorem, stated in Section 3.

## 1. Passing from finite modules to filtered colimits

D is closed under submodules, extensions and filtered colimits. C is closed
under direct sums, summands and filtered colimits. Every T∈D decomposes as

    T ≅ T₀ ⊕ S_-^(I),      T₀∈C,

by choosing a complement to a(V)+b(V) in W. Every indecomposable in D is
therefore either in C or is S_-. The condition defining D similarly excludes
the simple summand S_+. Either vertex component detects every morphism
between objects of C: h=0 forces g=0 by the target's joint injectivity,
and g=0 forces h=0 by the source's generation condition.

Every T∈D is the union of its finite-dimensional submodules, which remain
in D. For T∈C, the submodules

    (V₀,a(V₀)+b(V₀);a,b),     dim V₀<∞,

form a cofinal family of finite submodules in C.

Let F_fin:D_fin→mod A be any faithful exact k-linear functor. Its filtered-colimit
extension F is faithful and exact. For exactness, intersect the kernel of
a short exact sequence with each finite submodule of its middle term, and
use the corresponding finite image in the quotient. All three terms are in
D, so applying F_fin and taking their filtered colimit proves exactness. For faithfulness,
if F(f)=0, restrict f to a finite U and factor through a finite V in its
target. Finite presentation of F_fin(U) makes this restriction zero at
a later finite stage after applying F_fin. Faithfulness of F_fin then
forces f|U=0, so f=0.
Finite-dimensional K-modules are finitely presented; this also shows that
F commutes with filtered colimits. Explicitly, maps from a finite module
into such a colimit factor at a stage, and equalities of these maps hold at
a later stage. Arbitrary direct sums follow by taking finite subsums and
finite submodules.

Every infinite dimension is automatic as well. The left regular K-module
kK belongs to D, as does every submodule of a sum of its copies. A free
presentation in D therefore gives

    dim F(T) ≤ (dim F_fin(kK)) dim T.

Faithfulness supplies an injection

    W = Hom_K(S_-,T) → Hom_A(F_fin(S_-),F(T)).

Since F_fin(S_-) is nonzero and finite-dimensional, this bounds dim W by
a fixed finite multiple of dim F(T). Joint injectivity gives dim V≤2 dim W,
so dim T=dim W when T is infinite. The two bounds give dim F(T)=dim T.

Suppose now that F_fin has compatible split Hom retractions on C_fin,
with kernel ideal I satisfying I^n=0 for one fixed n. They extend to C
by the Hom formula

    Hom_A(FX,FY)=lim_U colim_V Hom_A(F_fin(U),F_fin(V)),
    Hom_K(X,Y)=lim_U colim_V Hom_K(U,V),

where U,V range through the cofinal finite C submodules. All finite modules
in these formulas are finitely presented. Compatibility with composition
is checked by choosing successive finite factorizations of restrictions.
If f is in the extended kernel and a restriction is represented by
φ:F_fin(U)→F_fin(V), then ρ(φ)=0: its composite with the injection V→Y
is zero. Any n composable kernel maps therefore have zero composite on
every finite stage. Thus the same uniform nilpotence bound holds on C.
Applying the retractions to idempotents and inverse maps gives preservation
of indecomposability and reflection of all isomorphism classes on C.
The same Hom argument applies to D_fin→D if retractions are given there.

The target colimits need not be increasing unions: exactness on D does
not imply preservation of every submodule inclusion whose cokernel lies
outside D. The argument above uses finite presentation, not that implication.

## 2. One finite covering calculation

Let π:R→B be a Galois covering of locally bounded k-categories with
torsion-free group G acting freely on objects. Pushdown π_* sums vertex
spaces in each fibre. Let X be finite-dimensional with nonempty support S and suppose
evaluation End_R(X)→End_k(X(x)) is injective for every x∈S. Then

    End_B(π_*X) → End_R(X)

is a split algebra surjection with nilpotent kernel, with exponent at most
|S|². The bound is independent of the finite dimension of X.

Indeed the covering formula decomposes the endomorphism ring by translation:

    E = ⊕_(g∈G) Hom_R(X,gX),      E₁=End_R(X).

The multiplication is translated composition. Only degrees in
Δ={g:S∩gS≠∅} can occur, and |Δ|≤|S|². This is the ordinary finite-module covering formula; it also follows
by separating matrix entries according to the unique translation between
their source and target vertices.

For g≠1, gS≠S. Otherwise g would permute a finite set, and a positive power
would fix an object, contradicting freeness and torsion-freeness. Thus a
map of degree g has a zero source column. Any product of nonidentity-degree
maps whose total degree is 1 is an endomorphism upstairs with a zero
evaluation, inherited from its rightmost factor. It is zero by the evaluation hypothesis.

Consequently the sum N of the nonidentity components is an ideal, and
projection onto E₁ is multiplicative. A nonzero product of |Δ| homogeneous
elements of N would have |Δ|+1 partial degrees, including the initial 1,
all in Δ. Two coincide, giving a nonzero consecutive product of total
degree 1, a contradiction. Hence N^|Δ|=0.

Suppose a family of finite modules is closed under finite direct sums,
and every nonzero member has support S and injective evaluations. Apply
the argument to each finite direct sum. Extracting the object corners
gives compatible retractions on Hom spaces and the same uniform ideal
bound. In particular, pushdown preserves indecomposability and reflects
isomorphisms on such a fully faithful family. For indecomposability, a
nilpotent kernel introduces no idempotents when the quotient has only 0,1;
for reflection, apply the retractions to an isomorphism and its inverse.

## 3. A primitive band as an actual cycle in a torsion-free cover

Suppose B=kQ/I is finite-dimensional, with I admissible and generated by paths. Let w be a primitive
cyclically reduced closed walk whose powers avoid I on directed segments
in either traversal direction. Write r for its length and D_w for its
cycle quiver. The cycle has a source, since a directed cycle with all
powers allowed would contradict finite-dimensionality.

Use these two classical group facts:

1. If a nonempty cyclically reduced word w in a free group H is not a proper
   power, the one-relator group H/⟪w⟫ is torsion-free.
2. Every proper nonempty subword of a cyclically reduced relator w is
   nontrivial in H/⟪w⟫ (Weinbaum).

Take F_Q to be the free group on the arrows Q₁ and put G=F_Q/⟪w⟫. Primitivity of the closed
walk implies that its word is not a proper power in this free group:
a literal repeated block would itself be a closed walk, since its first
signed arrow repeats. Cyclic reduction ensures that a group-theoretic
proper power would have such a literal repeated form.

Give an arrow c the group label c∈G. Form the quiver with vertices (q,g)
and arrows

    (s(c),g) → (t(c),gc),

and lift every monomial relation. Group words here are multiplied in
traversal order. Left multiplication in the second coordinate gives a
free G-action. Unique lifting of paths, together with the path basis of
a monomial quotient, gives a Galois covering R→B. R is locally bounded:
the uniform bound on nonzero path lengths in B gives a finite bound on
paths entering or leaving any lifted vertex. Endomorphism rings of its
objects are local because positive-length paths are nilpotent.

Starting at (q₀,1), lift w. Its successive group coordinates are the
prefixes 1,g₁,...,g_(r-1),g_r=1. For 0≤i<j<r, the difference
g_i⁻¹g_j is a proper nonempty subword, hence nontrivial by Weinbaum.
The lift is therefore an embedded copy of D_w, of length r, with no
repetition of the band.

The embedded cycle need not be full. Put all unused arrow maps and all
other vertex spaces equal to zero. This defines an exact fully faithful
functor J:Mod kD_w→Mod R: any relation using an unused arrow acts by zero,
and a relation using only chosen arrows would be a forbidden directed
segment of a power of w. Morphism equations on unused zero arrows impose
no further conditions. Moreover

    π_*J = p_*,

the original winding along p:D_w→Q, on objects and morphisms. Thus we have
factored the same winding functor through a torsion-free covering. The
covering source may be disconnected; the free orbit action and the
covering formula still apply.

## 4. The finite structural input and the two distributive cases

Replace A by a basic Morita equivalent algebra and a connected minimal
representation-infinite quotient B. Bongartz's finite constructions provide
one of the following, together with a faithful exact representation embedding F_fin on
finite D:

(i) A quotient B→B₀ with independent s,t∈e_x(rad B₀)e_y annihilated on
both sides by rad B₀, for primitive idempotents e_x,e_y. The finite functor is the socle quotient in Section 6,
followed by inflation.

(ii) A torsion-free Galois covering R→B, a finite full convex subcategory Γ
of R, and an exact fully faithful L_fin:mod kK→mod Γ whose two simple
images P=L_fin(S_+), Q'=L_fin(S_-) are nonzero and have disjoint supports.
The finite functor is L_fin followed by extension by zero and pushdown.

(iii) A monomial presentation of B, a primitive band w as in Section 3,
and the fully faithful finite functor L_fin to D_w which puts V at a
chosen source, W elsewhere, a,b on its two outgoing arrows and identities
on the remaining arrows. The finite functor is p_*L_fin.

These are the chosen constructions in Bongartz's proof of Theorems 6–7,
not a claim about arbitrary finite representation embeddings. The concealed
pair is supplied by his Lemma 4; its disjoint support follows from the
simple's multiplicity one. Any duality needed to obtain the pair and the
finite functor is performed in finite dimension. Faithfulness of the
chosen functors follows from their formulas: tops recover socle-quotient
morphisms, and the other two use fully faithful functors and faithful
fibre sums. The structural and
all-powers source details are those recorded in frozen proof v2.

In (ii), extend the finite values of L_fin by zero to R; convexity
ensures that this is exact and fully faithful. In (iii), use J of Section 3
after L_fin. Write L for the resulting finite functor upstairs. Its simple
images have disjoint supports S_P,S_Q, with fixed finite union S.

Applying L to the canonical finite Kronecker sequence

    0 → S_-⊗W → T → S_+⊗V → 0

shows naturally that L(T)(x) is Q'(x)⊗W on S_Q and P(x)⊗V on S_P.
Thus for nonzero T∈C_fin the support is exactly S. Full faithfulness and
the two vertex tests in Section 1 show that every evaluation of End_R(LT)
is injective. This remains true on finite direct sums in C_fin.

Section 2 gives the compatible Hom retractions and uniform kernel bound
for F_fin=π_*L on C_fin. Section 1 extends these data to all of C.
No two-extension calculation in arbitrary dimension is required.

## 5. Adding arbitrary simple summands

We use an elementary lemma. Let P_* be a finite-dimensional indecomposable
A-module and suppose (rad End_A(P_*))^ell=0. On the full category of modules
having no P_* direct summand, the ideal of morphisms factoring through
arbitrary direct sums of P_* has (ell+1)-st power zero.

To prove this, every composite P_*→X→P_* is a nonunit in the local ring
End(P_*): a unit would split P_* off X. Thus every such composite is in
its radical. Matrices between sums of P_* are column finite, since P_*
is finitely generated. A product of ell+1 factorizations has ell middle
matrices whose entries lie in this radical, so is zero.

For our F, put P_*=F_fin(S_-). It is finite-dimensional and indecomposable
by the finite embedding theorem. If T₀∈C, then F(T₀) has no P_* summand.
Indeed a split inclusion of the finitely presented P_* into
F(T₀)=colim F_fin(U₀) factors through some
F_fin(U₀), with U₀ a finite submodule in C. It would make P_* a summand
of F_fin(U₀), contradicting the finite embedding and finite Krull–Schmidt.
The lemma applies to all F(T₀), uniformly in T₀.

Now suppose X⊕P_*^(I)≅Y⊕P_*^(J), where X=F(T₀), Y=F(U₀) and T₀,U₀∈C.
Write the isomorphism and its inverse as [a b;c d] and [a' b';c' d'].
Then

    a'a = 1_X−b'c,       aa' = 1_Y−bc'.

Both right sides are units by the lemma, so a is an isomorphism. This
also handles a zero X or Y: the other identity would otherwise lie in a
nilpotent ideal. Reflection on C gives T₀≅U₀. Block elimination now gives
P_*^(I)≅P_*^(J), whence |I|=|J| by vector-space dimension. This proves
reflection on all D. Its indecomposables are covered by C and S_-, so F
preserves them all. No decomposition theorem for infinite modules is used.

## 6. The socle quotient

In case (i), write J₀=rad B₀ and choose q with J₀^q=0. For finite T∈D set

    F₀(T)=(B₀e_y⊗W)/{s⊗a(v)+t⊗b(v):v∈V}.

Let S_z denote the simple B₀-module at e_z. The relation space is a
submodule, by the two-sided socle conditions,
and joint injectivity identifies it with S_x⊗V. Its containment in the
module radical identifies the top of F₀(T) with S_y⊗W. Multiplication
by s,t is well-defined on that top, since sJ₀=tJ₀=0. The canonical map

    W⊕W → e_x F₀(T),      (w₁,w₂)↦sw₁+tw₂,

has kernel {(a(v),b(v)):v∈V}. Therefore an arbitrary morphism
F₀(T)→F₀(U) induces h:W_T→W_U carrying this relation graph into the
other graph. Joint injectivity recovers a unique g:V_T→V_U, and (g,h)
is a Kronecker morphism. This gives compatible split Hom retractions
on all D_fin, split by the quotient maps induced by 1⊗h. Their kernels are
the maps into J₀F₀(U); any q such maps compose to zero, since they lower
the radical filtration. This supplies the finite control required in Section 1, even on all D_fin.

After inflation to B these are the chosen finite construction and its
Hom retractions. Inflation preserves all Hom spaces. Section 1 gives the
large extension and its retractions on all D in this case.

## 7. Completion and scope

In every case we have the filtered-colimit extension of the chosen finite embedding,
with the required indecomposability and reflection properties. Section 1
supplies exactness, direct sums, filtered colimits and infinite dimensions.
Inflation along the minimal quotient and the fixed Morita equivalence
preserve Hom spaces and these functorial properties. They preserve infinite
dimension because their defining bimodules, and those of the inverse Morita
equivalence, have fixed finite dimensions. The nilpotence exponent depends
only on the fixed algebra or support, so the stated Hom-ideal refinement
survives these operations. This proves the theorem.

This proof adds two classical group-theoretic inputs in order to eliminate
matching quivers and cycle symmetries. It does not prove that bare finite
representation-embedding properties suffice for arbitrary functors. The
explicit arbitrary-dimensional two-extension calculation and the geometric
argument for maps through the simple image are unnecessary.

## Sources and provenance

Bongartz's finite structural constructions are used at proved/literature
status, with the precise reductions and all-powers qualification retained
from [frozen proof v2, Sections 2 and 11](2026-09-12-103822-frozen-mathematical-proof-v2.md).
The source is Klaus Bongartz, *Representation embeddings and the second
Brauer–Thrall conjecture*, [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5):
source lines 193–244 for the finite socle functor, 456–462 for the finite
fully faithful extension functor, 749–761 for Theorem 6, 797–826 for the
concealed pair, and 855–905 for the structural alternatives in Theorem 7.
Only finite representation embeddings and finite structural results are
imported; their arbitrary-dimensional extension is proved here.

The torsion theorem is due to A. Karrass, W. Magnus and D. Solitar,
*Elements of finite order in groups with a single defining relation*,
Comm. Pure Appl. Math. 13 (1960), 57–66,
[DOI 10.1002/cpa.3160130107](https://doi.org/10.1002/cpa.3160130107).
The exact consequence used in Section 3 was checked in Andrew Putman's
[One-relator groups, Corollary 4.2, p. 7](https://academicweb.nd.edu/~andyp/notes/OneRelator.pdf),
including the rendered source page; Theorem 4.1 gives the stronger torsion
classification. The downloaded PDF has SHA256
`ac4ec0552b2f9e4bd529a16ac2a2d19082e60f98aad29224557bf06099f7e564`.
Its prepared derivative
and adjacent metadata retain pp. 7–8. This is verification through an
identified mathematical exposition, not a direct reading of the 1960 paper.

The subword theorem is C. M. Weinbaum, *On relators and diagrams for groups
with one defining relation*, Illinois J. Math. 16 (1972), 308–322,
[DOI 10.1215/ijm/1256052287](https://doi.org/10.1215/ijm/1256052287).
Its exact cyclically reduced form was checked in Marco Linton,
*Residually rationally solvable one-relator groups*,
[arXiv:2407.09272v1](https://arxiv.org/abs/2407.09272v1), source line 226;
[v2, Theorem 3.1](https://arxiv.org/abs/2407.09272v2), source lines 228–233,
restates it. The cyclic-reduction hypothesis is explicit here and in v1.
Both versioned sources are archived locally as
`references/items/arxiv/2407.09272v1/source/Residual_solvability_final.tex`
and the corresponding v2 path. The original publisher text was unavailable;
no direct verification of the 1972 proof is asserted.

The colimit argument develops the earlier
[finite-control transfer](2026-09-20-194020-finite-nilpotent-control-extends-to-arbitrary-modules.md)
for the restricted exact source D and control only on C. The independent
abstract statement and the stronger fixed-finite-summand lemma, including
its sharp bound, are proved in the
[transfer note](2026-09-20-210312-finite-kronecker-control-and-cancellation.md). The original
[large embedding proof](2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md)
is preserved. The [alternative and scope assessment](2026-09-20-210312-embedding-simplification-results-and-alternatives.md)
gives a complete elementary replacement for Section 3 using the earlier
finite matching argument, and records two explicit limits of shortcuts.

## Canonical implications

This is a shorter complete proof of the embedding part of Claim 1, retaining
its full source category, reflection for decomposable objects, all infinite
dimensions, and uniform nilpotent Hom control. It also agrees with the
chosen finite Bongartz construction. The proof uses Claim 14, whose
cancellation ingredient is Claim 13; its coarser covering exponent does
not change Claim 11's sharper, separately proved bound. Combining the
embedding with the previously checked Göbel–Simson large Kronecker bricks
gives Claim 1's prescribed-dimension corollary.

The theorem is proved/agent. Independent mathematical audit, owner checking,
and publication novelty remain separate. This note does not revise the
manuscript.
