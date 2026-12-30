# Five unfaithful bricks in a nondistributive minimal brick-infinite algebra

Date: 2026-11-18T09:44:00+09:00
Agent: OpenAI Codex
Status: refuted for the proposed implication; counterexample and exact count proved/agent. No independent audit or owner check.

After Theorem 5.4 of *Minimal (τ-)tilting infinite algebras*, Mousavand and Paquette ask whether a minimal τ-tilting infinite algebra is nondistributive if and only if it has infinitely many unfaithful bricks. Minimality means that every proper quotient is τ-tilting finite. By the brick criterion for τ-tilting finiteness, one can equivalently test brick-infinitude and brick-finiteness of all proper quotients. [Published question](https://doi.org/10.1017/nmj.2022.28), [versioned source](https://arxiv.org/abs/2103.12700v2).

**Counterexample.** Over every algebraically closed field k, take two vertices 1 and 2, loops x at 1 and y at 2, and one arrow a from 1 to 2. Impose only x²=y²=0. The algebra A is connected, basic, and has basis e₁,e₂,x,y,a,ax,ya,yax. Path products act on the left, with the right factor acting first. Its two-sided ideal lattice is nondistributive, A is minimal brick-infinite, and exactly five isomorphism classes of finite-dimensional bricks are unfaithful.

The algebra is the one-arrow barbell. The same presentation occurs in the [loop-ended path construction](../../large-indecomposable-modules/notes/2026-09-10-230540-forest-contraction-and-loop-ended-paths.md). The argument below needs no classification of barbell modules.

## The common ideal of all proper quotients

Put z=yax and V=e₂Ae₁. On V, left multiplication by y and right multiplication by x identify V with the regular module of k[L,R]/(L²,R²), with generator a. Its socle is kz, since a vector killed by both operators has only its LR coefficient. Any nonzero submodule meets this socle by nilpotence. Every nonzero two-sided ideal of A meets V. Indeed, multiplication by the vertex idempotents isolates its nonzero components. A nonzero component in e₁Ae₁ can be multiplied by a on the left, and one in e₂Ae₂ by a on the right, injectively in both cases. It follows that every nonzero ideal contains z. Thus the unfaithful bricks of A are exactly the bricks of C=A/(z), by inflation.

Nondistributivity occurs one layer above kz. The interval from kz to span(z,ya,ax) in the two-sided ideal lattice contains the three ideals obtained by adjoining respectively ya, ax and ya+ax to kz. They are ideals since multiplication by either radical operator on their off-diagonal block lands in kz. Any two intersect in kz and sum to span(z,ya,ax). These five ideals form a diamond violating the distributive identity, in every characteristic.

## Infinitely many faithful bricks

For each λ∈k× take the spaces k² at both vertices and let

    a = I₂,      x = E₁₂,      y = λE₂₁,

where Eᵢⱼ is the elementary matrix. An endomorphism is one matrix commuting with both elementary matrices, hence a scalar. Simultaneous conjugation preserves tr(yaxa⁻¹)=λ, so the modules are pairwise nonisomorphic. Also z acts by λE₂₂≠0, proving faithfulness by the ideal argument.

## All bricks of the socle quotient

Write a C-module as (X,Y,f), with square-zero operators x on X and y on Y, arrow f:X→Y and yfx=0. Put u=dim X, v=dim Y, p=rank x and q=rank y. With x and y fixed, the space H of allowed maps f has dimension uv−pq: the map from Hom(X,Y) to Hom(im x,Y/ker y) given by restriction and projection is onto, with kernel H. The centralizers of x and y have dimensions (u−p)²+p² and (v−q)²+q², by their Jordan blocks of sizes one and two. The linear map from the sum of these centralizers to H taking (s,t) to tf−fs has kernel End_C(X,Y,f). Hence

    dim End_C(X,Y,f) ≥ ((u−v)²+(u−2p)²+(v−2q)²)/2 + pq.             (1)

For a brick the left side is one. If p=q=0, (1) gives u²+v²−uv≤1, leaving (1,0), (0,1), (1,1). These give the two simples and the one nonzero arrow between lines. If p≥1 and q=0, the inequality gives (u−v)²+(u−2p)²+v²≤2, with u≥2p. Thus (u,v,p)=(2,1,1). A nonzero row f gives a brick precisely when fx≠0: the two rows f and fx are then independent, forcing any endomorphism to be scalar; when fx=0, (x,0) is a nonzero nilpotent endomorphism. All rows with fx≠0 are equivalent: take a vector w with f(xw)=1 and replace w by w−f(w)xw. The basis (xw,w) now gives the same normal form for every such row. Finite vector-space duality and exchange of vertices give one further class at (1,2) when p=0 and q≥1.

If p,q≥1, (1) forces p=q=1 and u=v=2. Here fx and yf both factor through X/im x into ker y: for fx use x²=0 and yfx=0, and for yf use yfx=0 and y²=0. This space of maps has dimension one, so s fx=t yf for some scalars s,t not both zero. The pair (sx,ty) is a nonzero square-zero endomorphism. This rules out the last case, also in characteristic two.

There are therefore exactly five bricks of C. Every nonzero ideal contains z, so every proper quotient of A has at most those five bricks. Together with the faithful family and the diamond of ideals this proves all three assertions and refutes the proposed equivalence in its stated scope.
