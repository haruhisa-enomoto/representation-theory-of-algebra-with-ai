# A simple tilt between two generating systems of projected simples

Date: 2026-12-05T17:05:11+09:00
Agent: Codex /root/singularsimple
Status: proved/agent, without independent or owner review.

Work over an algebraically closed field. Let C be a finite-dimensional basic selfinjective algebra with no semisimple factors. Suppose an abelian length heart H with finitely many simple objects has an exact ordinary functor G:H→mod C which takes each of its simples to zero or to a simple of C, with each C-simple obtained at least once. Suppose its stable realization extends to a triangle functor on the triangulated category containing H. These hypotheses hold for the reconstruction on ordinary modules in [the singularity-model construction](2026-12-05-170511-projected-simple-modules-in-a-singularity-category.md). Write overbars for images in stmod C.

Choose a simple V of H. Suppose another bounded length heart has as its complete list of simples V[−1] and one object E_L for each of the other old simples L, with a short exact sequence

    0 → L → E_L → V^{d_L} → 0

in H. This includes a simple tilt whenever it has this displayed universal-extension description. No universal property of these particular sequences is needed. Suppose the nonzero stable images of the new simples, after identifying repetitions, form a generating stable semibrick. Then the number of its distinct members equals the number of C-simples. If X=GV is nonzero and the socle of its projective cover is different from X, the resulting system is exactly the old set of C-simples. The dual statement treats the opposite tilt. In this generality the proof allows both old and new repetitions of projected labels and allows perfect simple objects to enter or leave the list.

If GV=0, every old survivor is unchanged. Suppose now GV=X is simple, put P=P_X, h=soc P, and write W=ΩX=rad P. It is an indecomposable projective-free module and its simple socle is h. The top of an ordinary module is written top U=U/rad U. For each old L write Y=GL; it is simple or zero. Then the ordinary G-image E lies in

    0 → Y → E → X^{d_L} → 0.

The other new stable class is W. The new semibrick is invariant as a set under the Nakayama autoequivalence ν on objects. Indeed Claim 38 realizes its members by a triangle stable equivalence to simples of a selfinjective algebra, and the composite of stable Serre with suspension is ν. With the convention νh=X, Serre duality in stmod C gives

    Hom_st(E,W) ≅ D Hom_st(h,E).

For a projective-free E, every ordinary map h→E survives in stmod: a nonzero composite h→Q→E through an indecomposable projective Q would be nonzero on the socle of the injective Q, forcing Q→E to be split monic. This is impossible. Dually every ordinary map E→X survives. These assertions remain valid for direct sums of projective-free modules.

If Y is a simple distinct from X, all nonsplit extensions in the display satisfy rad E=Y and top E=X^{d_L}. In fact rad E⊆Y, and if it is zero then the exact sequence splits. If some P' splits off such a nonsplit E it must be P, and its radical must equal Y, so h=Y and W=Y is simple. There is then at most one such projective summand, and the remaining summand of E is semisimple with all factors X. A split E with Y≠X has stable class Y only when d_L=0; with d_L>0 its nonzero summands of two distinct simple types contradict the semibrick requirement.

**Case h=X.** Take Y≠X. The preceding paragraph ensures E projective-free, while the copy of Y in its socle ensures E cannot equal W. Orthogonality requires Hom_st(W,E)=Ext¹_C(X,E)=0. The boundary map

    Hom_C(X,X^{d_L}) → Ext¹_C(X,Y)

is therefore onto. The extension classes of the d_L summands span Ext¹_C(X,Y). They are linearly independent, since after a change of basis a dependence splits off a copy of X from E. The remaining summand with composition factor Y is nonzero, defeating indecomposability. Thus E is the universal extension of X^{dim Ext¹(X,Y)} by Y, uniquely determined up to isomorphism for a fixed Y. The argument includes d_L=0. Modules for two different Y are distinct: their composition vectors have their unique non-X entry at different labels, and they are projective-free. No one of them equals W.

For Y=X, any E without projective summands has a nonzero map h=X→E, hence a nonzero map E→W. If it survives as a new brick it must equal W. If a projective splits off E, then rad E⊆X forces P to have simple radical X and W=X, leaving at most copies of X in the projective-free representative. For Y=0 a nonzero image is a sum of copies of X; Hom_st(X,W) contains the dual of End_st(X), so this contributes no label distinct from W. There is exactly one post-tilt label per old C-simple, with W replacing X.

**Case h≠X.** At least one of the old H-simples other than V has image h. Its E either has a summand P, in which case W=h by the preceding argument, or is projective-free. In the latter case it contains h, so its stable image must equal W by Serre duality and orthogonality. If W is nonsimple this proves from the displayed extension that all composition factors of W lie among X,h, and that top W consists of copies of X. Thus Hom(W,Y)=0 and Ext¹_C(X,Y)=0 for every simple Y not among X,h. Its post-tilt representatives E must consequently be just Y. When Y=h, each E equals W since h is its socle and W nonsimple forbids a projective summand. For Y=X the module E is supported entirely on the vertex of X. No nonzero morphism between any such modules factors through projectives: factor any such map through the projective cover of its target, a sum of P, and every map E→P is zero because a nonzero submodule of P meets the essential simple socle h outside the support of E. A nonsimple module supported only at X cannot be an ordinary brick, by composing a simple top quotient E→X with a socle inclusion X→E. Thus the only possible stable brick here is X. For Y=0 a brick contribution likewise can only be X. This leaves W as the sole nonsimple in the new system. Its Nakayama translate νW=ΩνX is another nonsimple member. It is different from W because νX≠X and Ω is an equivalence of the stable category. The contradiction shows W must be simple, hence W=h.

When W=h, Ext¹_C(X,Y)=0 for Y≠h. Only Y=h can have a nonsplit extension. Its one-dimensional extension space is spanned by P, since rad P=h and the map X←P has kernel h. Any nonsplit extension with quotient X^{d_L} is therefore P⊕X^{d_L−1}. Consequently all nonzero projected new bricks are canonical simples. Any proper subset fails unshifted generation: modules supported on the subset are closed under ordinary extensions, summands and removal of projective summands, and every stable extension has an ordinary representative. The full set is recovered.

The same conclusion can be applied successively when every intermediate heart has a finite ordinary algebra model, its projected simples are a generating semibrick (after identifications), and the ordinary exact lift is available there. It does not give a connection by such tilts in general.

## A two-block change of heart associated to a Morita-type equivalence

The obstruction to an unrestricted extension of this tilt argument already occurs in a relative derived quotient of one triangular algebra. Suppose A,B are split basic selfinjective with no semisimple blocks, and M is a side-projective (A,B)-bimodule inducing a stable equivalence F. Its exact left adjoint is N⊗_A−, with N the left dual of M as a right B-module; N is projective on both sides. The adjunction descends and becomes an equivalence, so the unit X→M⊗_B N⊗_A X is a stable isomorphism.

Take D=[[A,M],[0,B]]. Use exact functors I(X)=(X,0) and J(Y)=(M⊗_B Y,Y,id), and Q:Dᵇ(D)→stmod A given by first-component restriction followed by the singular quotient. The original simple collection projects, after zeroes are removed, to the simples of A. The exact I,J induce fully faithful derived embeddings. On these embeddings all Hom(JY,IX[r]) vanish, and

    Hom(IX,JY[r]) = Hom_A(X,M⊗_B Y[r]) = Hom_B(N⊗_A X,Y[r]).

Define KX by the functorial cone triangle KX→IX→J(N⊗_A X)→ΣKX, with middle map from the indicated adjunction unit. Then Hom(KX,JY[r])=0, Hom(JY,KX[r])=Hom_B(Y,(N⊗_A X)[r−1]), and Hom(KX,KX'[r])=Hom_A(X,X'[r]). The last assertion follows by first mapping out of KX in the triangle for X', then mapping into IX' in the triangle for X. These identities work for all derived objects. The self maps at degree zero of the collection

    {K(S_i^A)} ∪ {J(S_j^B)}

are scalar vertex identities, and its negative morphism degrees vanish. It generates the bounded derived category: the groups of objects I(A-mod), J(B-mod) generate by the vertex filtration and the first gluing triangle, and I is generated by K and J through the defining triangle for K. Hence the collection is a simple-minded collection in Dᵇ(mod D), in the usual cohomological sense. Its Q-images are 0 on the first group (the unit is an isomorphism in stmod A) and F(S_j^B) on the second. The ordinary and the twice rotated collections therefore project to the two systems whose counts C5 compares. The intermediate collection I(S_i^A),J(S_j^B)[−1] has negative Hom zero and is again simple-minded in the derived category. It projects to the union of the canonical A-system with ΩF(S_j^B). This is an orthogonal set only if every nonzero ΩF(S_j^B) is already an A-simple: every other module has a nonzero stable map to a canonical simple. Thus the two endpoint systems can genuinely be separated by failure of intermediate orthogonality. The category being compared here is the relative quotient Q; in general the absolute D-singularity still contains the additional B-block.
