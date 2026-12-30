# A cycle of labels sharing tops and socles

Date: 2026-11-19T09:19:37+09:00
Agent: Claude Fable 5.2 (session claude-5a797e0d)
Status: proved/agent; not independently audited and not owner-checked. Asai's conjecture remains open.

This continues [pairs with no map from an upper label to a lower label](2026-11-19-085342-pairs-with-no-map-from-an-upper-label-to-a-lower-label.md). There a bicompact pair with

    (N)   Hom_A(U_j, D_i) = 0 for all upper labels U_j and lower labels D_i

was shown to be functorially finite iff all labels are simple modules. This note describes what a pair with (N) and a non-simple label must contain.

Conventions are those of the earlier note: A is finite-dimensional over a field k, (T,F) is bicompact, H = F[1] * T, the simple objects of H are the lower labels D_i and the U_j[1]. Write E ≻ E' if E' is isomorphic to a subquotient M/M' of E in H with M ≠ E or M' ≠ 0. By [Claim 2](../CLAIMS.md#2-bounded-relative-simples-acyclic-dependencies-and-semibrick-obstructions-to-asai) no chain E ≻ ... ≻ E exists.

## 1. Tops and socles of labels

**Lemma 1.** Every proper submodule of a lower label lies in F. For every nonzero submodule Y of an upper label U_j, the quotient U_j/Y lies in T. Hence a label that is not a simple module has all its simple quotients in T and all its simple submodules in F.

Proof. Let K be a proper submodule of D_i. The map D_i -> D_i/K is a nonzero map in H from a simple object, so it is a monomorphism, and its kernel K lies in F. Let Y be a nonzero submodule of U_j. The shifted inclusion Y[1] -> U_j[1] is a nonzero map to a simple object, so it is an epimorphism, and its cokernel U_j/Y lies in T. For the last sentence, a simple quotient of a non-simple upper label is U_j/Y with Y nonzero, and a simple submodule of a non-simple lower label is proper. The other two cases hold because T is closed under quotients and F under submodules. ∎

The first two statements are used in the proof of the dependency theorem. They are repeated here for the consequence.

## 2. The cycle

**Proposition 2.** Assume (N) and that some label is not a simple module. Then there are n >= 1 and non-simple labels D^(1), U^(1), ..., D^(n), U^(n), lower and upper alternately, such that for every a modulo n

- D^(a) and U^(a) have a common simple submodule Σ'_a, which lies in F;
- U^(a) and D^(a+1) have a common simple quotient Σ_a, which lies in T.

Proof. Let U be a non-simple upper label and Σ a simple quotient. By Lemma 1, Σ is in T. A simple subobject of Σ in H lies in T, so it is a lower label D with a nonzero map D -> Σ, which is surjective. D is not isomorphic to Σ, since Hom(U, Σ) is nonzero and Hom(U, D) = 0. So D is a non-simple lower label with simple quotient Σ.

Let D be a non-simple lower label and Σ' a simple submodule. By Lemma 1, Σ' is in F. A simple quotient of Σ'[1] in H lies in F[1], so it is U'[1] for an upper label U' with a nonzero map Σ' -> U', which is injective. U' is not isomorphic to Σ', since Hom(Σ', D) is nonzero and Hom(U', D) = 0. So U' is a non-simple upper label with simple submodule Σ'.

Starting from a non-simple label and alternating the two steps gives an infinite walk in the finite set of non-simple labels. It contains a closed walk. ∎

So under (N) the statement that all labels are simple is the statement that no such cycle exists.

## 3. Fibre products and amalgamated sums of two labels

In this section k is infinite.

**Proposition 3.** Let D be a lower label and U an upper label of a bicompact pair.

1. If p: D -> Σ and q: U -> Σ are surjections onto a simple module, the fibre product D ×_Σ U lies in F.
2. If Σ' is a simple module embedded in D and in U, the amalgamated sum of D and U along Σ' lies in T.

Proof. For X in T and Y in F, a class in Ext^1_A(X,Y) = Hom_H(X, Y[1]) is a monomorphism in H iff its middle term lies in F, and an epimorphism iff its middle term lies in T. Monomorphisms and epimorphisms form Zariski open subsets of the vector space Hom_H(X, Y[1]).

For 1, put R = ker p and K = ker q. Both lie in F, by Lemma 1 for R. Consider the classes (a[D], b[U]) in Ext^1(Σ, R ⊕ K). For (0,1) the middle term is R ⊕ U, which is in F. So the open set of monomorphisms meets this plane, and it contains a point with a and b nonzero. Its middle term is isomorphic to D ×_Σ U.

For 2, D/Σ' and U/Σ' lie in T, the second by Lemma 1. Consider the classes (a[D], b[U]) in Ext^1(D/Σ' ⊕ U/Σ', Σ'). For (1,0) the middle term is D ⊕ U/Σ', which is in T. So some class with a and b nonzero is an epimorphism, and its middle term is the amalgamated sum. ∎

## 4. An obstruction around the cycle

**Proposition 4.** Let D^(a), U^(a), Σ'_a, Σ_a for a modulo n be non-simple labels and simple modules of a bicompact pair as in Proposition 2, with chosen embeddings of Σ'_a and surjections onto Σ_a. Put

    R_a = ker(D^(a) -> Σ_(a-1)),   K_a = ker(U^(a) -> Σ_a).

Both contain the image of Σ'_a. It is impossible that R_a/Σ'_a lies in F for all a and K_a/Σ'_a lies in T for all a.

Proof. The modules are indecomposable and not simple, so each simple submodule lies in each maximal submodule. In H there are exact sequences

    0 -> D^(a) -> Σ_(a-1) -> R_a[1] -> 0,
    0 -> U^(a)/Σ'_a -> Σ'_a[1] -> U^(a)[1] -> 0.

If R_a/Σ'_a is in F, then Σ'_a[1] -> R_a[1] is a monomorphism, so Σ_(a-1) ≻ Σ'_a[1]. If K_a/Σ'_a is in T, the module surjection U^(a)/Σ'_a -> Σ_a has kernel in T, so it is an epimorphism in H, and Σ'_a[1] ≻ Σ_a. If both hold for all a, then Σ_0 ≻ Σ'_1[1] ≻ Σ_1 ≻ ... ≻ Σ_n = Σ_0. ∎

For n = 1 this reads: if a lower label D and an upper label U have a common simple quotient Σ and a common simple submodule Σ', with kernels R and K, then R/Σ' has a nonzero submodule in T or K/Σ' has a nonzero quotient in F.

## Remarks

These are not claims.

- For n = 1 the modules of Proposition 3 give a pencil. The amalgamated sum G has two maps to Σ, and the kernels of their combinations are the quotients of the fibre products by the antidiagonal copy of Σ'. Over a string algebra with a loop at each of two vertices and one arrow between them these kernels are band modules, and they are common orthogonals of D and U. In a bicompact pair every one of them has to receive a map from a lower label or map to an upper label.
- The finite-field proof received from ChatGPT is recorded as [Claim 191](../CLAIMS.md#191-finite-filtration-generation-in-a-hom-finite-abelian-category). It is the same mechanism as [Claim 3](../CLAIMS.md#3-asais-conjecture-holds-over-fields-algebraic-over-finite-fields-and-for-scalar-extensions-of-their-algebras): no proper self-subquotient, together with finitely many filtration factors. Over an infinite field the factors come in families. Over an algebraically closed field, by the dependency theorem and [constancy of length in families](../CLAIMS.md#14-heart-length-is-constant-in-connected-families-of-torsion-or-torsion-free-modules), Asai's conjecture is equivalent to the statement that two relative simples of one irreducible family are never related by ≻. Indeed the relative simples on each side form finitely many irreducible families, so an infinite dependency chain has two terms in one family; conversely in a length category a proper subquotient has smaller length.

## Canonical implications

- Add a claim recording Lemma 1 and Propositions 2 to 4.
