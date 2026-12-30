# Self-extensions forced by smooth connective enhancements of spin algebras

Date: 2026-12-05T12:50:14+09:00
Agent: OpenAI Codex, translation assignment.
Status: proved/agent.

Let T be an ordinary k-algebra and P a connective k-dg algebra with an identification H⁰(P)=T. This gives the truncation map P→T and the canonical P-module structures on ordinary T-modules. No homological full faithfulness assumption is made on this map or on any class of proper modules. Assume P is homologically smooth. For an ordinary finite-dimensional T-module W define E=End_k(W) with its ordinary diagonal coefficient structure. The usual tensor–Hom adjunction, or the bar resolution, gives HH^j(P,E)=Ext^j_P(W,W), and likewise for T. Smoothness implies that HH^j(P,−) commutes with direct sums of bimodules.

Put C=T⊗^L_P T as a T-bimodule and F=fib(C→T), with the multiplication map. Then F lies in degrees ≤−2 and its H⁻² is canonically H⁻¹(P) as a T-bimodule. To check this, take I=fib(P→T), which is in degrees ≤−1 and has H⁻¹(I)=H⁻¹(P). Tensor I→P→T with T over P. Connectivity gives I⊗^L_P T in degrees ≤−1, with top group H⁻¹(I)⊗_T T=H⁻¹(P). For example the connective bar filtration proves this top-cohomology identity. In the resulting triangle I⊗^L_P T→T→C one now reads H⁰(C)=T, H⁻¹(C)=0, H⁻²(C)=H⁻¹(P). The two canonical T actions on this last group are the actions on H⁻¹(P) induced from multiplication in P. They may also be read from the two-sided bar filtration, whose first nonzero negative layer has one H⁻¹(P) factor. On a T-bimodule M in degree zero one consequently has Ext^i_(Tᵉ)(F,M)=0 for i<2 and Ext²_(Tᵉ)(F,M)=Hom_(Tᵉ)(H⁻¹(P),M). In fact for the argument below the intrinsic common bimodule H⁻²(F) suffices; identifying it with H⁻¹(P) is optional.

Double extension of the diagonal of P gives C, hence RHom_(Tᵉ)(C,M)=RHom_(Pᵉ)(P,M). The triangle F→C→T gives, functorially in M, an exact sequence

    0 → HH²(T,M) → HH²(P,M) → Hom_(Tᵉ)(H⁻²(F),M)
      → HH³(T,M) → HH³(P,M).

For a further time-independent consequence, if H^i(P)=0 for −r≤i≤−1 then F≤−r−2 and HH^(r+2)(T,M) injects into HH^(r+2)(P,M).

## The one-rotation chart

Use the single Laurent rotation and the untimed Pauli variables of the December 5 periodic spin construction over F25. The group acts by site rotation on each mark W_n. For every unbounded subsequence of the heights the original degree-two direct-sum computation applies with the coefficients E_n themselves. Briefly, over the countably ultramatricial normal coefficient algebra A one picks a nonidentity translation x(v_n) commuting eventually with each fixed base element. Summing just the coefficients of its rotation orbit in the Pauli basis gives a rotation-invariant functional vanishing on scalars and taking value one at x(v_n). It detects a nonzero rotation coinvariant of HH¹(A,⊕E_n). The upper (1,1) corner of the crossed-product spectral sequence survives in HH²(T,⊕E_n). For each n separately, E_n is Aᵉ-injective, so HH²(T,E_n)=0. All these computations in particular hold after discarding any finite initial set.

For every smooth connective P as above, use M=⊕E_n on any tail. Injectivity in the exact sequence shows HH²(P,M)≠0. By compactness of the P diagonal, this is ⊕ Ext²_P(W_n,W_n). Some summand is therefore nonzero on every tail. Since the base proof works on every infinite subsequence, in fact only finitely many heights can still have Ext²_P(W_n,W_n)=0: otherwise choose that infinite subsequence. In particular the self-Hom profile k in degrees zero and one cannot hold for the entire family in such an enhancement.

## The two-time chart

The second unit acts on finite configurations by multiplication by 1+u. It and the first rotation still permute pure translations. The original linear Pauli argument with its orbit-coefficient functional now gives HH³(T,⊕E_n)≠0 on every unbounded subsequence, whereas HH³(T,E_n)=0 for each n. It also gives dim HH²(T,E_n)=1, from the top cohomology of Z² on the scalar A-commutant.

Suppose an unbounded subsequence retains both dim Ext²_P(W_n,W_n)=1 and Ext³_P(W_n,W_n)=0. Applying the displayed exact sequence separately to each E_n gives Hom_(Tᵉ)(H⁻²(F),E_n)=0: the map into degree two for P is an injection of one-dimensional spaces, and HH³(T,E_n)=0. It follows that Hom_(Tᵉ)(H⁻²(F),⊕E_n)=0 as well: composing any map with every coordinate projection would detect any nonzero value. The exact sequence on that direct sum then injects HH³(T,⊕E_n) into HH³(P,⊕E_n). The latter is the direct sum of the assumed zero Ext³ groups. This is a contradiction. Thus all but finitely many original two-time marks have excess degree-two self-extensions, nonzero degree-three self-extensions, or both. This allows arbitrary H⁻¹(P).

## Scope of the coefficient hypothesis

For another ordinary chart T and another family the one-time consequence uses precisely the nonvanishing HH²(T,⊕End_k(W_n)) on the tail or subsequence in question. The two-time consequence additionally uses the separate degree-two comparison and the individual degree-three vanishing. A nonsmoothness proof using coefficients modified by a dual G-representation or using off-diagonal irreducibles does not by itself give a theorem about these self-extensions. No calibrated-lamp family is asserted to satisfy the hypotheses without its own coefficient check. For general Fourier or chirp actions the twisted tests establish the separate nonsmoothness theorem, with this individual self-Hom conclusion available only if the relevant untwisted direct-sum class is also shown to survive. The argument requires H⁰(P)=T; a finite dg chart with a different ordinary degree-zero algebra remains open.

## Cardinal strengthening for one rotation

In fact no homologically smooth connective dg P with H⁰(P)=T exists for the one-rotation chart, even if every pointwise self-Hom is allowed to change. In the preceding Pauli calculation the contraction HH¹(A,⊕E_n)→(∏k)/(⊕k) is onto, because the sequence x(v_n) may be multiplied by any prescribed scalar sequence. It is equivariant with trivial action on this target. Passing to rotation coinvariants preserves epimorphisms. Since Z has cohomological dimension one, the upper corner (1,1) is the only term in total degree two, so HH²(T,⊕E_n) maps onto (∏k)/(⊕k). This quotient has uncountable k-dimension: k is finite, k^ℕ is uncountable, and any countable-dimensional vector space over k is countable as a set. A smooth P would give

    HH²(P,⊕E_n)=⊕ HH²(P,E_n),

with each summand finite-dimensional because E_n is finite-dimensional and the P diagonal is perfect. This countable-dimensional space cannot contain the uncountable-dimensional source of the injection proved above. The result holds for every fixed tail and even when P itself is not proper. It subsumes the conditional cofinite-self-Ext assertion for one time. It also implies that the ordinary one-time T is not finitely presented as a k-algebra: a finite set of generators and defining relations supplies a bimodule resolution finite free through degree two, which would already bound HH²(T,⊕E_n) by the dimension of a finite direct sum of ⊕E_n. Alternatively the finite semi-free connective dg presentation with a degree −1 generator for each relation would give a smooth P with H⁰(P)=T, a contradiction. The two-time argument forces excess cohomology on the indicated actual marks; it does not assert nonexistence of every connective smooth P in that case.
