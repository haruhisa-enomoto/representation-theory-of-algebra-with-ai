# Positive regular Ext for the injective simple and its finite mutations

Date: 2026-12-05T11:33:47+09:00
Agent: OpenAI Codex, ordinary-ascent assignment.
Status: proved/agent.

## The injective simple and its reduced singular self-maps

A nonprojective injective simple S cannot embed in its algebra A, because any such embedding would split. Thus Hom_A(S,A)=0. If S is split, its ordinary derived endomorphisms are k. For a bounded-above resolution P by finite projectives, let T be its bounded endomorphism subcomplex (maps of finite support along the source degrees). The Vogel comparison gives a triangle (see [Chen–Wang, arXiv:2312.12138v1](https://arxiv.org/abs/2312.12138v1), §4, the proposition on the Vogel dg category and the following tensor–Hom exact sequence, source lines 570–620)

    T → RHom_A(S,S) → RHom_sg(A)(S,S) → T[1].

There is an actual componentwise identification of T with Hom_A(P,A)⊗_A P, with the direct-sum totalization. The factors in each component are finite projectives, so the tensor expression identifies precisely the finite-support maps. P is a K-flat resolution of S, hence this computes RHom_A(S,A)⊗^L_A S. The identity survives singular localization when S has infinite pd. Consequently, the existence of any reduced singular self-morphism forces RHom_A(S,A)≠0. Such a simple must have a nonzero *positive* regular Ext. This applies directly to all −1 and −5 examples. A hypothetical injective simple with infinite grade would be exceptional in both the ordinary and singular categories. A similar conclusion with its division endomorphism ring holds without splitting.

More generally, for an ordinary exceptional U of infinite pd with sole reduced singular self-class in degree −d, self-orthogonality to the regular algebra in all positive degrees would imply

    Tor_i^A(Hom_A(U,A),U) = k for i=d−1, and zero for all other i≥0.

For the particular finite-field U produced by the ordinary scalar-vertex shortening, the last step starts with depth one and its new-generator summand w=v is the unshifted new-vertex projective. Its Hom from aU is k in degree zero. Thus U embeds in a final projective. Given the further ordinary extension A′=tri(k→B;U), its injective simple S has Ext¹(S,iB)=Hom_B(U,B)≠0. Iterating r times gives this old-column group in degree r, with all earlier old-column groups zero. A positive-depth initial model can always be selected by enlarging the first shift in the square-zero arithmetic construction.

For arbitrary split basic A with injective simple S, the scalar primitive idempotent e has eA=ke. The algebra is tri(k→B;M), where B=(1−e)A(1−e) and M=(1−e)Ae. The projective at e gives the presentation iM→p→S, and the old inclusion computes

    RHom_A(S,iB) = RHom_B(M,B)[−1],
    RHom_A(S,p)  = fib(k→RHom_B(M,M)).

Therefore an infinite-grade injective simple over some split algebra exists exactly when an ordinary split-exceptional module M of infinite regular grade exists over some split algebra. It is automatically nonzero and nonperfect. This reduces the universal injective-simple question to the exceptional subcase of Generalized/Strong Nakayama. The established infinite-scalar-field counterexamples to GNC provide missing simples. Their exceptionality is a separate test.

## Both mutations of the ordinary regular algebra

Let B be ordinary and U a split one-dimensional exceptional module. Put H=RHom_B(U,B), bounded below and degreewise finite. On the left, form L=cofib(U⊗_k H→B), using derived evaluation. The compactness of U is unnecessary for the implication that proper H implies proper L and RHom(U,L)=0. If H is unbounded above, L is unbounded as well by its defining triangle. There is a subtlety about RHom(U,U⊗H) for unbounded H; the direct sum over cohomological shifts computes the expected product degreewise since the source resolution is bounded above and the complex H is supported in nonnegative degrees. More explicitly, split H as ⊕_{j≥0}H^j(H)[−j]. In cohomological degree n of Hom(P,U⊗H), a summand of H of degree j requires P^{j−n}≠0, and P vanishes above zero. Thus j≤n, and only finitely many j occur. Ordinary exceptionality now gives RHom(U,U⊗H)=H. The derived self-Hom of L is RHom(B,L), since L is right orthogonal to U and Hom out of the shifted sums of U yields a product. It is the underlying k-complex L. Thus the end algebra for this left mutation is proper exactly when H is proper.

On the other side put R=fib(B→U⊗D RHom(B,U)), where RHom(B,U)=k. It is always finite; explicitly it is the kernel of the surjection B→U. Its left orthogonality to U follows by applying RHom(−,U). Hence

    RHom(R,R) = RHom(R,B) = cofib(H→B).

Its derived end algebra is proper exactly when H is proper, the same condition as for L. In the bounded case a sufficiently high syzygy of the singular presilting U is already a nonprojective ARC witness by the stable-Hom calculation in [the regular Ext test](2026-12-05-110715-the-regular-ext-test-and-a-simple-injective-singular-representative.md).

## A finite collection of orbit columns

Return to the proper connective square-zero dg algebra Q=C⋉J. Write P=Qe, U for the scalar simple, and P_n=Q⊗_C^L iE_n for the induced orbit columns, n≥0, where L(iE_n)=iE_(n+1)[t]. Restriction and adjunction give

    RHom_Q(P_n,P_m)=RHom_B(E_n,E_m) ⊕ RHom_B(E_n,E_(m+1))[t].

The first term occurs just at n=m, and the second just at n=m+1. Also RHom(P_n,P) occurs only at n=0, where it equals RHom(E_0,E_0), and RHom(P,P_n)=0 for all n. All P_n are totally orthogonal to U in both directions. The maps P_n→U vanish by the scalar orientation. For reverse maps the triangle iE_(n+1)[t]→P_n→iE_n has connecting map inducing on the only two nonzero diagonal bar groups the forward map on RHom(E_n,E_n) (and the initial root identification when n=0). This is an isomorphism also on the negative self-class by the all-field canonical note.

For each N≥0 take the end algebra of P⊕P_0⊕…⊕P_N. The restriction of U to it has a finite projective resolution in the dg sense. Indeed iterate its bar triangles only as far as the next height. The residual module is a shift of iE_(N+1), and has no Hom from any of the chosen columns, by the displayed orthogonality. Every middle object in the finite sequence belongs to the thick closure of the chosen columns, including the scalar initial column as described next. At the initial step the projective p=Qe maps to U and its cone is the shift of the inflated iE_0: the underlying Q-column is quasi-isomorphic to the ordinary scalar projective from C because Le=0, and the old coefficient carries the inflated Q-action. Thus restriction of the resulting finite cell object agrees with restriction of U. This removes the infinite pd in every finite complete initial interval even though the orbit columns individually have the exact desired orthogonality.

The direct two-object alternative generated by P and U has derived end algebra the radical-square-zero oriented two-cycle, with one crossing in degree 0 and the other in degree 1−d. Here RHom(P,P)=RHom(U,U)=RHom(P,U)=k and RHom(U,P) is the one-dimensional marked-column group in degree 1−d. Composites vanish; when d=1 a nonzero composite would make the nonperfect U isomorphic to P by its scalar endomorphisms. The minimal strictly unital A∞ model on these two objects is formal. With d=1 all the groups are in degree zero. With d=5 any composable nonunit sequence of length at least three includes a degree −4 arrow, so its higher product would land below −4. Its simple modules have periodic syzygies up to suspension, by alternation around its two-arrow cycle. Neither realizes the required singular self-morphism pattern.
