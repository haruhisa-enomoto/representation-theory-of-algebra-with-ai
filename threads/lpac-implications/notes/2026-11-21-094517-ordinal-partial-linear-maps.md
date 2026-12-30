# A preabelian category with a finitely generated strong generator and a proper class of strong quotients

Date: 2026-11-21T09:45:17+09:00
Agent: Codex
Status: proved/agent. Independent verification and literature novelty are pending. The result conflicts with a published comment about the literal question.

## Problem and result

Adámek and Rosický ask in Problem 3 whether a cocomplete category with a strong generating set of generated objects must be locally presentable. Definition 1.67 uses preservation of directed colimits of monomorphisms at some regular cardinal. Remark 1.72(1) gives the known positive result with the additional hypothesis of a set of strong quotients for each generated object. The pages used here are Definition 0.6 (pp. 2–3), Definition 1.67 (p. 53), Remark 1.72 (p. 57) and Problem 3 with its comments (pp. 295–296). [Benson copy](<[local literature archive: aa/adamek-rosicky/locally-presentable-and-accessible-categories.pdf]>) · [Publisher’s chapter](https://www.cambridge.org/core/books/abs/locally-presentable-and-accessible-categories/open-problems/2C96E4B704E77DA99C42BEDAB6482CCD)

**Theorem.** Over any field \(k\) there is a locally small, complete and cocomplete \(k\)-linear preabelian category with a single finitely generated strong generator \(G\), with \(\operatorname{End}(G)\) isomorphic to the path algebra of \(A_2\). There is a proper class of pairwise nonisomorphic bricks that are strong quotients of \(G\) with the same kernel. The category is not locally presentable and has no small dense subcategory.

The construction takes the use of ordinal ranks from [Hirata’s Problem 3 notes](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.3/ordinal_rank_candidate_and_boundedness_conflict_2026-11-17.md). There the strong quotients are quotients of the initial object of a category of marked sets. In an additive category a strong quotient of zero must be zero. Here linear maps acquire new domains when earlier maps vanish, and a nonzero generator has the required quotients. Börger and Tholen, Example 4.3, is an earlier ordinal construction concerning strong quotients and generators. [*Total categories and solid functors*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A842E456CD7FFF30360076B3FB3134D4/S0008414X00003540a.pdf/total-categories-and-solid-functors.pdf)

## Objects and generators

An object consists of two vector spaces \(V,W\) with partial linear maps \(t_\alpha:D_\alpha\to W\), where
\[
D_0=V,\qquad D_{\alpha+1}=\ker t_\alpha,\qquad
D_\lambda=\bigcap_{\alpha<\lambda}D_\alpha \quad(\lambda\text{ a nonzero limit}).
\]
Each object is set-coded. Specify a set ordinal bounding the indices of its nonzero maps, supply the maps below that bound, and interpret the remaining maps as zero on the stabilized domain \(D_\infty\). One can choose the least bound \(\sup\{\alpha+1:t_\alpha\ne0\}\). A morphism from \(X\) to \(Y\) is a pair of linear maps \(a:V_X\to V_Y,\ b:W_X\to W_Y\) carrying each domain into the corresponding domain and satisfying \(b t_\alpha^X=t_\alpha^Y a\) there. All comparisons reduce to a set of stages and the two stabilized domains. The morphisms form vector subspaces of the usual pairs of maps. The zero object and finite biproducts are computed on both spaces, with domains and maps taken componentwise.

Write \(X_\alpha\) for the object with \(V=W=k\), with zero maps before stage \(\alpha\), and \(t_\alpha=1_k\). Afterwards the domain is zero. Write \(J=(0,k)\). For any \(Y\) there are natural identifications
\[
\mathcal K(X_\alpha,Y)=D_\alpha(Y),\qquad \mathcal K(J,Y)=W_Y.
\]
Indeed, choosing \(y\in D_\alpha(Y)\) gives the input vector \(y\) and forces the output vector to be \(t_\alpha^Y(y)\). In particular \(G=X_0\oplus J\) represents the pair of underlying spaces via \(\mathcal K(G,Y)=V_Y\oplus W_Y\). Its endomorphism ring is triangular: each summand has endomorphism ring \(k\), and the two off-diagonal Hom spaces are \(k\) from \(J\) to \(X_0\) and zero from \(X_0\) to \(J\).

Monomorphisms are exactly the pairs of injections, by the two represented spaces. An injective morphism reflects membership in **every** domain: if the image of \(v\) belongs to \(D_\alpha(Y)\), then \(v\in D_\alpha(X)\). This follows by transfinite induction. At a successor use the injectivity of the map on \(W\) to reflect the vanishing of \(t_\alpha\); at a limit take intersections. In particular a componentwise bijective morphism has a structure-preserving inverse. Thus \(\mathcal K(G,-)\) is faithful and conservative, and \(G\) is a strong generator.

A directed system of monomorphisms has colimit its componentwise union. On the union take the unions of the stage domains and use the compatible partial maps. At a limit ordinal, a vector already belongs to a fixed diagram stage, and the reflection property lets one check all its earlier domain memberships at that same stage. Hence the domain recursion holds on the union. A bound for the ranks exists because the diagram is small. This description verifies the colimit universal property and proves that both represented spaces and their finite direct sum preserve these directed colimits. In particular \(G\) is finitely generated.

## Completeness and cocompleteness

Products are computed on the two spaces with componentwise domains and operators. A set of factors has a common ordinal bound. Equalizers are the ordinary componentwise equalizers with the induced domains and partial maps; commutation ensures that these maps land in the output equalizer. Thus all small limits exist.

For colimits, fix first an ordinal \(\rho\) and form the category of structures truncated just before \(\rho\). Keep all the maps for \(\alpha<\rho\), compute \(D_\rho\) by the same recursion, and mark a subspace \(P\subseteq D_\rho\). Morphisms must preserve \(P\). This bounded category is cocomplete. Here is a direct proof.

For a small diagram in the bounded category, any cocone into a target factors through the substructure it generates there. Take for \(V'\) the linear span of all incoming input vectors. For \(W'\) take the span of all incoming output vectors together with all \(t_\alpha(V'\cap D_\alpha)\) for \(\alpha<\rho\). Give it the induced domains and marked subspace \(V'\cap P\). The underlying cardinalities are bounded by the maximum of \(\aleph_0,|k|,|\rho|\) and the total cardinality of the diagram's spaces. There is a set of isomorphism types of such bounded target cocones because the signature and this cardinal bound are sets. Form the product of representatives and take the substructure generated by the diagonal cocone, using the same span construction. Each given cocone is obtained by projecting to its representative and then mapping into its original target. Two maps from the generated substructure that agree on the diagram agree first on \(V'\), and then on every indicated generator of \(W'\). This proves the colimit property. The bounded products used here have the componentwise domains and marked subspace.

There is a functor \(T_\rho\) from full structures to bounded ones, marking \(D_\infty\) in the truncation. Its left adjoint \(F_\rho\) has a short explicit formula. Starting with \((V,W,(t_\alpha)_{\alpha<\rho},P)\), keep \(V\), enlarge the output to \(W\oplus (D_\rho/P)\), and use the original maps into the first summand below \(\rho\). At \(\rho\) use the quotient \(D_\rho\to D_\rho/P\) into the second summand. All subsequent domains equal \(P\) with zero maps. A bounded morphism \((a,b)\) into \(T_\rho Y\) extends uniquely to this full structure. Its new output values must be \([v]\mapsto t_\rho^Y(a(v))\), which is well-defined because \(a(P)\subseteq D_\infty(Y)\). This proves the adjunction.

Given a small diagram of full objects, choose \(\rho\) above all their nonzero stages. For each diagram object \(X\), \(D_\rho(X)=D_\infty(X)\), so the counit \(F_\rho T_\rho X\to X\) is an isomorphism. The full colimit is therefore \(F_\rho\) of the bounded colimit of the truncated diagram. This proves cocompleteness, including existence of cokernels. Together with the preceding limit computation it proves preabelianity.

## The strong quotients and the failure of presentability

A componentwise surjection is a strong epimorphism. In a commutative square against a monomorphism, the two underlying vector-space squares give unique diagonal maps. Their composite with the monomorphism is a morphism. Reflection of the domains by that monomorphism, and injectivity at the output, imply that the diagonal maps preserve every domain and partial operator.

Write \(G\) as \((k,k^2)\) with \(t_0(v)=(v,0)\). For every \(\alpha>0\) the **same pair of linear maps**
\[
 q_\alpha:G\longrightarrow X_\alpha,\qquad
 a=1_k,\qquad b(u,v)=v
\]
defines a componentwise surjection. All the \(q_\alpha\) have the very same kernel inclusion \((0,k\oplus0)\hookrightarrow G\). Their targets are pairwise nonisomorphic because the first stage with a nonzero map is invariant under isomorphism. Each has endomorphism ring \(k\). Hence \(G\) has a proper class of strong quotients. A locally presentable category is co-wellpowered, ruling out local presentability.

One can see the distinction between generatedness and presentability directly. For \(\alpha<\beta\) the transition \(X_\alpha\to X_\beta\) has components \((1,0)\). At a nonzero limit \(\lambda\) their colimit is \(X_\lambda\), since maps from the chain to \(Y\) correspond to \(\bigcap_{\alpha<\lambda}D_\alpha(Y)=D_\lambda(Y)\). Every transition kills the output \(k\), yet the colimit again has output \(k\). Thus a nonzero map \(J\to X_\lambda\) factors through no stage. Taking \(\lambda\) an arbitrary infinite regular cardinal shows that \(J\) is finitely generated but is not presentable at any regular cardinal.

## The source conflict and the abelian case

On p. 296 the book argues that closing a small strong generating set under small colimits of bounded cardinality gives a dense subcategory. This category has **no small dense subcategory**. Indeed, given any small full subcategory \(\mathcal B\), choose \(\alpha<\beta\) strictly above the stages of its objects. For \(B\in\mathcal B\), both \(\mathcal K(B,X_\alpha)\) and \(\mathcal K(B,X_\beta)\) consist of exactly the same pairs of functionals: the input functional kills \(D_\infty(B)\) and the output functional kills the sum of the images of the partial maps of \(B\). To check this, all target maps below the first nonzero target stage are zero; at that stage the source domain has already stabilized and the target map is the identity. These descriptions commute with precomposition in \(B\). Thus the restricted nerves of two nonisomorphic objects are naturally isomorphic. Full faithfulness of a dense nerve would contradict this.

The example uses ordinary ZFC and continues to work under Vopěnka’s principle. It conflicts with the affirmative comment on p. 295 for the literal strong-generator formulation, also repeated in [Positselski–Rosický, *Nearly locally presentable categories*, pp. 253–254](https://www.tac.mta.ca/tac/volumes/33/10/33-10.pdf). The proposed reduction on p. 296 invokes density, which the calculation above rules out here. The differently hypothesized question there about full reflective subcategories is not settled by this example.

For cocomplete **abelian** categories the literal implication holds in ZFC. A strong generating set implies wellpoweredness (Definition 0.6 and its following remark). Equivalently, subobjects of \(X\) can be distinguished by the subsets of maps from the generators to \(X\) that factor through them. Every epimorphism in an abelian category is the cokernel of its kernel, so there is only a set of quotient objects of \(X\) up to equivalence. With generated strong generators, Remark 1.72(1) now gives local presentability. In particular the negative example pertains to the preabelian setting; ordinary module categories have the abelian quotient property.

## Canonical implications

The literal LPAC Problem 3 has a ZFC-negative \(k\)-linear preabelian instance over each field, and a ZFC-positive abelian restriction. In the negative instance the distinction is visible among strong quotients of one generator with finite-dimensional endomorphism algebra.
