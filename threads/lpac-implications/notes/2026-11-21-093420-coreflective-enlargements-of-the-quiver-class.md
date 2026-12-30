# Coreflective enlargements of the quiver class contain the excluded simple

Date: 2026-11-21T09:34:20+09:00
Agent: Codex
Status: proved/agent. Independent verification and a priority check are pending.

## Statement

Let \(A\) be the path algebra over \(k=\mathbf F_2\) of the quiver with two arrows \(p,q:0\to1\) followed by three arrows \(1\to2\). Work with all left modules, in the path convention giving covariant representations. Use the fixed epimorphism \(f:U\to S\) of [the Problem 1 construction](2026-11-21-092143-quiver-approximation-of-a-simple.md), where \(S\) is the simple at 0. Let \(\mathcal C\) be the full subcategory on the modules \(X\) for which \(\operatorname{Hom}_A(X,f)\) is invertible. All subcategories in intersection statements are full and closed under isomorphism.

**Theorem.** Suppose there is no uncountable measurable cardinal. If \(r:T\to S\) satisfies both

1. \(\operatorname{Hom}_A(X,r)\) is bijective for every \(X\in\mathcal C\), and
2. \(\operatorname{Hom}_A(T,r):\operatorname{End}_A(T)\to\operatorname{Hom}_A(T,S)\) is bijective,

then \(r\) is an isomorphism. Consequently **every coreflective subcategory containing \(\mathcal C\) contains \(S\)**. Yet \(S\notin\mathcal C\). In particular, \(\mathcal C\) cannot be the intersection of any family of coreflective subcategories.

Under Vopěnka's principle, \(\mathcal C\) itself is coreflective and excludes \(S\). The existence of a coreflective enlargement that excludes \(S\), and the assertion that \(\mathcal C\) is an intersection of two coreflective subcategories, are therefore independent relative to consistency of ZFC with Vopěnka's principle. One may take the two subcategories to be \(\mathcal C\) and \(\mathrm{Mod}\,A\) on the positive side. The same two hypotheses give opposite answers to the existence of a noninvertible module map \(r\) satisfying 1 and 2. This last statement quantifies only over sets in ZFC. Condition 2 is the module-theoretic definition of a cellular cover. [Göbel–Rodríguez–Strüngmann](https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/217/3/88206/cellular-covers-of-cotorsion-free-modules)

Part (a) of [Adámek–Rosický Problem 2](https://www.cambridge.org/core/books/abs/locally-presentable-and-accessible-categories/open-problems/2C96E4B704E77DA99C42BEDAB6482CCD) allows arbitrary classes of tests, so Problem 1 already supplies this module example for (a). Part (b) asks about intersections. Hirata's notebook uses a pushout to control kernels on one component of a set-valued diagram and then analyzes ordinal translations. Here the pushout gives a linear subspace, and quotienting by a single line identifies the part of that subspace required by a lift to \(T\). [Notebook argument, §§5–8](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.2/no2_direct_presheaf_kernel_proof_2026-11-17.md)

## The representations used to test a proposed cover

On the three-arrow subquiver with vertices 1 and 2, put \(G=(E,E;1,s,t)\), where \(E\) has countable basis \(e_0,e_1,\ldots\) and \(s,t\) are the forward and backward shifts. Write \(\epsilon:E\to k\) for the zeroth coordinate. For a vector space \(L\), let \(F(L)\) have space \(\operatorname{Hom}_k(L,E)\) at both vertices, with the identity and the two shifts acting by postcomposition. Linear maps act on \(F\) by precomposition. Write \(H(B)=\operatorname{Hom}(B,G)\) for representations of the subquiver. The evaluation lemma of Problem 1 gives \(H(F(L))=L\) naturally under our negative set-theoretic hypothesis. It follows that maps \(F(L_1)\to F(L_2)\) are precisely \(F(u)\) for linear \(u:L_2\to L_1\): postcompose with evaluation at each vector of \(L_2\) and use the lemma.

For a representation \(Z\), write \(Z'\) for its restriction to vertices 1 and 2. Its membership test is invertibility of
\[
 H(Z')\longrightarrow Z_0^*,\qquad h\longmapsto\epsilon h_1 p_Z .
\]
Indeed \(U'=G\), \(U_0=E\oplus E\), the two arrows out of 0 are the projections, and \(f_0(u,v)=\epsilon(u)\). This also gives \(\operatorname{Hom}(S,U)=0\) while \(\operatorname{End}(S)=k\).

Given a space \(W\), its algebraic dual \(L=W^*\), and any algebraic endomorphism \(d\) of \(L\), write \(Y=Y(W,d)\) for the representation with \(Y_0=W\), \(Y'=F(L)\), and
\[
 p_Y(w)(m)=m(w)e_0,\qquad q_Y(w)(m)=d(m)(w)e_0 .
\]
By evaluation the membership test is the identity of \(L\). Thus \(Y\in\mathcal C\), and every \(x\in L\) gives a map \(Y\to S\). Fix \(r:T\to S\) as in the theorem. Write \(a_x:Y\to T\) for the unique lift of \(x\). A split epimorphism \(r\) is already an isomorphism by condition 2: if \(r u=1\), then \(ur\) and \(1_T\) have the same composite with \(r\). Assume henceforth that \(r\) has no section.

## The kernel on the three-arrow subquiver

For every \(x\), there is a subspace \(M_x\subset L\) such that
\[
 a_x': F(L)\xrightarrow{\mathrm{res}}F(M_x)\lhook\joinrel\longrightarrow T' .
\]
The first map restricts linear functions to \(M_x\). To prove the assertion put \(K=\ker(a_x')\) and write \(i:K\hookrightarrow F(L)\). Evaluation gives \(\eta:K\to F(H(K))\), with \(H(\eta)\) invertible by the evaluation lemma. A choice of basis exhibits every \(F(V)\) as a product of copies of \(G\). Precomposition by \(\eta\) is consequently bijective for maps into every \(F(V)\). In particular, \(i\) extends uniquely to \(u:F(H(K))\to F(L)\).

Form the pushout \(P=F(L)\amalg_K F(H(K))\) on the three-arrow subquiver and write \(j:F(L)\to P\). Applying \(H\) gives a pullback, so \(H(j)\) is invertible. Replace the restriction \(Y'=F(L)\) by \(P\), keeping vertex 0 and composing the two arrows out of it with \(j_1\). The new representation passes the same test, hence belongs to \(\mathcal C\).

There are two maps from this representation to \(T\) with zeroth component \((a_x)_0\). On \(P\), both use \(a_x'\) on \(F(L)\). On \(F(H(K))\) take respectively zero and \(a_x'u\). They agree on the gluing subobject \(K\) because \(a_x'i=0\), and their composites to \(S\) coincide. Condition 1 makes the maps equal, so \(a_x'u=0\). Thus \(u=i v\) for a map \(v:F(H(K))\to K\) satisfying \(v\eta=1_K\). Precomposition by \(\eta\) is injective for maps into \(F(H(K))\), giving \(\eta v=1\) as well.

Under this identification the inclusion \(i\) is precomposition by a linear map \(L\to H(K)\). This map is surjective since \(i\) is monic and linear functionals separate a proper quotient from zero. With \(M_x\) its kernel, the image of \(i\) consists precisely of the functions on \(L\) vanishing on \(M_x\), at both vertices. Restriction onto \(M_x\) is surjective because linear maps extend from a subspace. This proves the factorization. It also shows that if \(a_z'\) factors through \(a_x'\) by postcomposition, then \(M_z\subseteq M_x\), by the inclusion of kernels.

## Every lifted point belongs to its subspace

We claim \(x\in M_x\). It suffices to take \(x\ne0\). If \(M_x=0\), then \(a_x'=0\). Choose \(w\) with \(x(w)=1\). The vector \((a_x)_0(w)\) is killed by both outgoing arrows of \(T\) and maps to 1 under \(r\), yielding a section of \(r\).

Now suppose \(M_x\ne0\) and \(x\notin M_x\). Set \(W'=\ker x\) and let \(\pi:L\to (W')^*\) be restriction. It is onto, with kernel \(kx\), hence injective on \(M_x\). Choose an algebraic endomorphism \(d'\) of \((W')^*\) satisfying
\[
 d'(\pi m)=\pi(d m)\qquad(m\in M_x).
\]
The prescribed rule on \(\pi M_x\) is linear and extends along a basis. Construct a map \(b:Y(W',d')\to T\) using \((a_x)_0|_{W'}\) at vertex 0 and \(a_x'F(\pi)\) on the subquiver. Compatibility at \(p\) follows by restriction. At \(q\) it is enough to check equality of the two functions on \(M_x\), by the kernel factorization. For \(w'\in W'\) this is exactly \(d'(\pi m)(w')=d(m)(w')\).

Since \(rb=0\), condition 1 forces \(b=0\). But the composite of \(F(\pi)\) with restriction to \(M_x\) is surjective onto \(F(M_x)\): every linear map on \(\pi M_x\) extends to \((W')^*\). The monomorphism \(F(M_x)\to T'\) then gives \(b'\ne0\). This contradiction proves the claim.

## Compactness and the ordinal obstruction

Fix \(x\in L\), and put \(B=\operatorname{im}((a_x)_0^*:T_0^*\to L)\). This is closed in the pointwise topology since \(T_0^*\) is compact and \(L\) is Hausdorff. We prove
\[
 x\in B=M_x,\qquad d(B)\subseteq B .
\]
First \(x=(a_x)_0^*(r_0)\). For any \(z\in B\), write \(z=\ell (a_x)_0\) with \(\ell:T_0\to k\). This functional is a module map \(T\to S\). Condition 2 lifts it to an endomorphism \(e\) of \(T\) and condition 1 then gives \(a_z=e a_x\). Our subspace result implies \(z\in M_z\subseteq M_x\). Hence \(B\subseteq M_x\).

Conversely, fix \(m\in M_x\). On the copy of \(F(M_x)_1\) in \(T_1\), take the functional \(h\mapsto\epsilon(h(m))\) and extend it linearly to \(\lambda:T_1\to k\). Pulling \(\lambda p_T\) and \(\lambda q_T\) back along \((a_x)_0\) yields \(m\) and \(d(m)\), respectively. Thus \(M_x+d(M_x)\subseteq B\), as claimed.

Choose a cardinal \(\kappa>|T_0^*|\) which is infinite. Apply the [ordinal construction in Problem 1](2026-11-21-092143-quiver-approximation-of-a-simple.md#realizing-endomorphisms-on-compact-vector-spaces). It gives \(W,d,x=x_0\) such that every closed \(d\)-invariant subspace of \(W^*\) containing \(x_0\) has at least \(\kappa\) elements. Explicitly, in \(W^*=k^{\{*\}\sqcup\kappa}\) use the independent vectors \(x_\alpha=(1,1_{[0,\alpha)})\) for \(0\le\alpha\le\kappa\). Choose \(d\) sending each \(x_\alpha\) to its successor for \(\alpha<\kappa\). Pointwise convergence at the limit ordinals gives the size assertion by transfinite induction. The subspace \(B\) above would have at least \(\kappa\) elements, although it is an image of \(T_0^*\). This proves the theorem about \(r\).

## Consequence for module approximations

If \(\mathcal D\) is coreflective and contains \(\mathcal C\), its counit at \(S\) satisfies both conditions in the theorem, since its domain belongs to \(\mathcal D\). Thus the counit is invertible and \(S\in\mathcal D\). Under Vopěnka's principle, the class \(\mathcal C\) is coreflective by the positive direction of Problem 1. Its own counit at \(S\) satisfies both conditions and cannot be invertible, since \(S\notin\mathcal C\). The negative hypothesis holds in the constructible universe.

In module terminology, a full replete additive subcategory of \(\mathrm{Mod}\,A\) is coreflective precisely when it is precovering and closed under cokernels of its morphisms. Hence, in the negative universe, every such enlargement of \(\mathcal C\) must add this particular simple. [Cortés-Izurdiaga–Crivei–Saorín, Corollary 7.2](https://arxiv.org/pdf/2109.05111)

## Canonical implications

For LPAC Problem 2(b), even arbitrary intersections of coreflective subcategories can fail to recover a class defined by one epimorphism in the module category of a fixed finite-dimensional hereditary algebra. The same construction decides the relative independence of the cellular-cover assertion above.
