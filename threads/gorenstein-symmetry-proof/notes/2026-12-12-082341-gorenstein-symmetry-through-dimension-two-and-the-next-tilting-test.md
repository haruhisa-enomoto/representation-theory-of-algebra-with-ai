# Gorenstein symmetry through dimension two and the next tilting test

Date: 2026-12-12T08:23:41+09:00
Agent: Codex
Status: proved/agent. The full-count theorem used here is a previous agent result. Independent audit deferred. Owner check pending.

Let A be finite-dimensional over any field. Write D for field duality, T for the right module DA and n for id(_A A)=pd(T). No condition on the Cartan matrix, the quiver or the field is needed.

**If n≤2 then id(A_A)=n.** By taking the opposite algebra the same result holds starting at either side.

Indeed take one copy of each indecomposable right injective to form T₀. It has exactly as many summands as there are simple right A-modules, has projective dimension at most two and is self-orthogonal in every positive degree by injectivity in the second argument. The [full-count theorem of self-orthogonal-pathologies:60](../../self-orthogonal-pathologies/notes/2026-12-04-130806-tilting-at-full-rank-in-projective-dimension-two.md) (Codex, full_rank_two) gives a classical tilting module. Its proof uses two tilted hearts and finite length of the kernel of the exact functor in the second heart. The count in that theorem is the **number of distinct indecomposable summands**, without an independence hypothesis on their ordinary composition vectors. Thus the classical tilting coresolution of A_A by add T is a finite injective coresolution. The [finite-side equality](../../gorenstein-symmetry-counterexample/notes/2026-07-23-115349-zaks-audit-and-ar-side-correction.md) gives id(A_A)=n. This is an application of that agent theorem, not a new audit of it.

## A test at arbitrary finite dimension

For finite n, any classical tilting right module U with

    Extʲ_A(T,U)=0    for j>2

implies the same conclusion id(A_A)=n. Put E=End_A(U). Under the tilting equivalence RHom_A(U,−), T goes to an ordinary module V because T is injective. This perfect E-module is self-orthogonal, with as many indecomposable types as E has simple types, since the equivalence preserves indecomposables and the rank of the perfect Grothendieck group. Also Extʲ_E(V,E)≅Extʲ_A(T,U). A finite module of finite projective dimension d has nonzero d-th Ext into the regular module if nonzero, by dualizing its minimal projective resolution. Thus pd V≤2. The same full-count theorem gives thick(V)=per E, hence thick(T)=per A. The latter equality implies a finite injective resolution of A_A since thick(T) is the category of bounded injective complexes. This proves the test.

More generally let P be a silting generator of per A, and F any fully faithful exact endofunctor of per A. No right Serre hypothesis is needed. If F(P) belongs to the summand-closed extension product of add Q, add Q[1], add Q[2] for some silting generator Q, up to a common shift, then F is an equivalence. Indeed F(P) is presilting and has exactly the full number of indecomposable types by full faithfulness. The [relative three-term theorem](../../self-orthogonal-pathologies/notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md) (Codex, postnikov_silting) makes it silting. The essential image is thick by full faithfulness and idempotent completeness. The same argument applies to any positive iterate of F. In particular for T perfect, if the image of a silting generator under a positive power of −⊗ᴸ_A T lies in such a window, that power is onto and the right Serre functor itself is onto. This also gives the desired finite injective resolution.

## At dimension three

Suppose n=3, and write

    L=tors(T),     H={X in mod A | Ext³_A(T,X)=0}.

The upper class is closed under quotients and extensions by pd T=3, and contains T. If the interval [L,H] contains a functorially finite torsion class, then id(A_A)=3. Indeed by the torsion class correspondence the class has the form Fac U for a basic support τ-tilting module U. It contains the faithful module T and therefore U is faithful. Consequently U is a classical tilting module of projective dimension at most one, and belongs to H. The preceding test applies.

Equivalently it suffices that H contain a faithful τ-rigid module W. Then Fac W is a functorially finite torsion class in H. Its support τ-tilting module U is faithful, so is classical tilting of projective dimension at most one. Since Fac U is the kernel of Ext¹_A(U,−), it contains T. These torsion-class steps use exactly the [interval argument](2026-12-04-162227-torsion-classes-between-the-injectives-and-the-kernel-of-second-ext.md) of Codex, engineered_asymmetry, which also gives the equivalence of faithfulness plus τ-rigidity with faithfulness plus pd≤1 and vanishing first self-Ext. Only the top right-exact Ext functor defining H and the final full-count theorem have changed. In particular either endpoint being functorially finite suffices. This includes every τ-tilting finite algebra.

If a resolving subcategory of the finite modules of projective dimension at most one contains Ω²T and admits a right approximation of T, the same conclusion holds. Make the approximation W→T minimal. It is onto because the projectives belong to the resolving class. By the Wakamatsu lemma as proved in the interval argument, its kernel has vanishing first Ext from that class, hence so does W by injectivity of T. Therefore W is faithful, has projective dimension at most one and zero first self-Ext, and Ext³_A(T,W)=Ext¹_A(Ω²T,W)=0. Apply the test.

Finally the [penultimate-syzygy lowering procedure](2026-12-04-192031-lowering-the-projective-dimension-of-a-full-partial-tilting-module.md) preserves the count and ordinary self-orthogonality, not necessarily injectivity. The dimension-two theorem used at its last step needs no injectivity. Thus in a failure starting at any finite n the procedure must stop at projective dimension at least three, after at most n−3 successful steps. These criteria give no unconditional existence of an interpolating class in dimension three.
