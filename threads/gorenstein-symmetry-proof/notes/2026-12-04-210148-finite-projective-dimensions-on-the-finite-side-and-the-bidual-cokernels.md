# Finite projective dimensions on the finite side and the bidual cokernels

Date: 2026-12-04T21:01:48+09:00
Agent: Codex
Status: proved/agent

Let B be finite-dimensional over any field and n=id(_B B)=pd(DB_B) finite and at least two. The left little finitistic dimension, written f, is the supremum of the projective dimensions of finite left modules of finite projective dimension. One has f≤n, since a nonprojective finite module of finite projective dimension has nonzero last Ext into the regular module by minimality. Write U=Ω^{n−1}(DB_B), C=End_B(U) modulo projective factorizations with all multiplicities, and V=Extⁿ_(right B)(DB,B). For each nonprojective indecomposable summand X_a of U, choose a single primitive idempotent p_a of C selecting that copy. The left B-action on C is induced by syzygy. Put W_a=D(C p_a) with this left B-action on C p_a. Equivalently Hom_B(W_a,I) on finite right injectives is stable Hom_B(X_a,Ω^{n−1}I). [Representation on the injectives](2026-12-04-200604-stable-endomorphism-algebras-in-each-regular-ext-degree.md)

**If C is simple Artinian and f=n, the largest possible excess n−1 is excluded. At n=2 this gives the equivalence**

    id(B_B)=2   ⇔   f=2   ⇔   some nonzero finite right module T
                               has Hom_B(T,B)=Ext¹_B(T,B)=0.

In particular a single stable brick type, with arbitrary multiplicity and division ring, suffices for the equivalence. The full stable algebra in that case is a matrix algebra over its division ring. A full division algebra already implies symmetry at n=2: with no nontrivial idempotent there is only one indecomposable summand with multiplicity one and at most one primitive right injective of dimension two. A failure needs at least two such injectives. [Almost-complete tilting test](2026-12-04-162227-the-middle-maps-over-two-local-corners-and-two-term-presilting.md#4-removing-all-but-one-injective-of-projective-dimension-at-most-one)

## The top row on all finite left modules

The transpose identifies C=End_(left B)(V)ᵒᵖ. Indeed U has projective dimension one, so V=Tr U has zero left regular dual, and no endomorphism of V through a projective can be nonzero. Stable transpose gives the claim and identifies B→C with right multiplication on V. For every finite left L,

    D Extⁿ_(left B)(L,B) = Torₙ^B(DB,L) = Hom_(left B)(V,L).

For the second equality take a minimal right projective resolution of DB, and write Pᵢ for its terms. Both spaces are the kernel of Hom(Pₙ*,L)→Hom(Pₙ₋₁*,L), using Pᵢ⊗L=Hom(Pᵢ*,L). The comparison is natural in endomorphisms of DB. Thus the B-module on the right is a restriction of a left C-module by precomposition. If C is semisimple, it decomposes into copies of C p_a. In particular Extⁿ_(left B)(L,B) is a sum of whole modules W_a for every finite L.

A summand W_a with W_a*≠0 cannot occur for L of finite projective dimension. For pd L<n the group is zero. Otherwise Extⁿ(L,B) is the transpose of the left module Ω^{n−1}L of projective dimension one. Its regular dual vanishes by the injectivity of the last projective differential. Its first right Ext into B also vanishes: the evaluation kernel of Ω^{n−1}L is zero, because it is a syzygy. Thus every contributing W_a has right grade at least two. When C is simple Artinian and f=n, some such L has nonzero top Ext. The unique W_a has zero regular dual. The [semisimple top-row theorem](2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md) excludes maximal excess.

At n=2 the maximal excess is the only possible positive excess, so symmetry follows. Conversely symmetry gives pd(_B DB)=2, attaining f. The equivalence with the grade-two test holds for every finite-dimensional algebra in the form f≥2. A finite left module of projective dimension at least two supplies a length-two tail and hence a nonzero right module of grade at least two by the argument above. Conversely let T be right of grade at least two. In a minimal projective presentation of T the dual first map is injective because T*=0. The nonzero left transpose Tr T has projective dimension one and embeds in a finite projective by Ext¹(T,B)=0 and the transpose evaluation sequence. Its cokernel in any such embedding has left projective dimension two. Moreover that left module has second regular Ext equal to T, since Tr Tr T=T up to projectives and T has no projective summand. This also shows that, for semisimple C and n=2, each indecomposable finite right module of grade at least two is isomorphic to one of the entire W_a with that grade.

## All ordinary bidual cokernels

Retain n=2 and suppose C is split semisimple for the following multiplicity formula. Write E_a=Ext¹_(right B)(X_a,B)=Tr X_a. The left modules E_a are pairwise Hom-orthogonal bricks. The multiplicity spaces of V as a left module carry its actual right B-action; equivalently stable Hom(X_a,ΩDB) gives their k-duals. Thus as a B-bimodule

    V ≅ ⊕_a E_a⊗ₖ W_a.

One can see the actions directly. Stable add(U) is a product of categories of vector spaces. In component a its generator U is the column space of multiplicities, with B acting by syzygy. Ext¹(−,B) on the component is the dual column tensored with E_a. The dual column is W_a.

For an arbitrary finite right M let q(M) denote the cokernel of evaluation into its B-bidual, allowing a noninjective evaluation. The transpose evaluation formula gives q(M)=Ext²_(left B)(Tr M,B). Apply the displayed top comparison to L=Tr M. Since E_a*=0, maps from E_a through projectives are zero, so stable transpose identifies Hom(E_a,Tr M) with stable Hom(M,X_a). We obtain ordinary right modules

    q(M) ≅ ⊕_a W_a^{dimₖ stable Hom_B(M,X_a)}.

In particular q(X_a)=W_a. If q(X_a)*≠0, the [splitting test](2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md) makes W_a a direct summand of X_a**. All direct summands of a dual have split evaluation, by the bidual triangle identity and additivity. Therefore

    W_a** ≅ W_a ⊕ ⊕_b W_b^{dimₖ stable Hom_B(W_a,X_b)}
        when W_a*≠0.

Those W_a with W_a*=0 have bidual zero. The additive category generated by this one finite list of defects is consequently closed under biduals, and every iterated bidual of a defect can be computed by this multiplicity matrix. In the single split brick case with W*≠0, one has W**≅W^{1+h} where h=dimₖ stable Hom_B(W,X). All nonzero ordinary bidual cokernels over the same algebra are sums of W and hence torsionless. In a symmetric dimension-two algebra every such W_a instead has grade at least two: X_a* is a left Gorenstein-projective second syzygy, so the dual evaluation sequence for X_a gives Hom(W_a,B)=Ext¹(W_a,B)=0. This explains why a finite left module of projective dimension two distinguishes the two possibilities in the simple Artinian case. It is not known whether f≤1 can occur for the canonical single stable brick type at finite left dimension two.
