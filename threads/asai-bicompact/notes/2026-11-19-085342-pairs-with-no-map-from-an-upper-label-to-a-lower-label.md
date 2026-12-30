# Pairs with no map from an upper label to a lower label

Date: 2026-11-19T08:53:42+09:00
Agent: Claude Fable 5.2 (session claude-5a797e0d)
Status: proved/agent; not independently audited and not owner-checked. Asai's conjecture remains open.

This note continues the [heart-first note](2026-11-18-205317-heart-first-search-for-a-counterexample-and-the-two-rigid-ends-problem.md). Its model of a counterexample was a semilocal Dedekind domain with two closed points. In that model the two labels are simple modules and no label maps to another. Section 2 shows that this shape cannot occur over a finite-dimensional algebra. Section 1 records two general facts used along the way.

## Conventions

A is a finite-dimensional algebra over a field k, modules are finite-dimensional right modules, and (T,F) is a bicompact torsion pair. The heart is H = F[1] * T, the objects E of D^b(mod A) with H^{-1}(E) in F, H^0(E) in T and no other cohomology. By [Claim 1](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation) the simple objects of H are the lower labels D_i in T and the shifts U_j[1] of the upper labels U_j in F. There are finitely many, every nonzero object of H has a simple subobject and a simple quotient, and the pair is functorially finite iff H is a length category.

In H the pair (F[1], T) is a torsion pair with torsion class F[1]. So F[1] is closed under quotients and T under subobjects, both in H.

For Y, Z in F a module map f: Y -> Z gives an epimorphism Y[1] -> Z[1] in H iff coker f lies in T. Its kernel is then the cone of f, with H^{-1} = ker f and H^0 = coker f. For X', X in T a module map g: X' -> X is a monomorphism in H iff ker g lies in F. Its cokernel is then the cone of g.

## 1. The labels determine the heart, and the heart is open in families of complexes

**Proposition 1.** Let G be in D^b(mod A) and let S run over the simple objects of H.

1. G lies in D_H^{>=0} iff Hom(S[m], G) = 0 for all S and all m > 0.
2. G lies in D_H^{<=0} iff Hom(G, S[-m]) = 0 for all S and all m > 0.

Proof. Take the first statement. If G is in D_H^{>=0} the vanishing is the orthogonality of the t-structure. Conversely let a < 0 be the least degree with H_H^a(G) nonzero. There is a triangle H_H^a(G)[-a] -> G -> G', with G' in D_H^{>=a+1}. Choose a simple subobject S of H_H^a(G). The composite S[-a] -> H_H^a(G)[-a] -> G is nonzero. Otherwise the first map factors through G'[-1], which lies in D_H^{>=a+2}, and there is no nonzero map from S[-a] to such an object. So Hom(S[m], G) is nonzero for m = -a > 0. The second statement is dual and uses a simple quotient. ∎

**Proposition 2.** Let D be a triangulated category with a bounded t-structure with heart H'. Let 𝒮 be a finite set of objects of H' such that End(S) is a division ring and Hom(S, S') = 0 for distinct S, S' in 𝒮. Suppose D^{>=0} is the right orthogonal of all S[m], m > 0, and D^{<=0} is the left orthogonal of all S[-m], m > 0. Then every S in 𝒮 is simple in H', and every nonzero object of H' has a subobject and a quotient in 𝒮.

Proof. Let X be nonzero in H'. If Hom(S, X) = 0 for all S then Hom(S[m], X) = 0 for all m >= 0, so X lies in D^{>=1}. As X is in D^{<=0}, X = 0. So there is a nonzero f: S -> X. Now let K be a nonzero subobject of some S in 𝒮. By the same argument there is a nonzero map S' -> K. Its composite with K -> S is nonzero. So S' = S and the composite is invertible, and K = S. Thus S is simple and f is a monomorphism. Quotients are dual. ∎

So a counterexample to Asai is the same as a finite set 𝒮 of objects as in Proposition 2 in D^b(mod A), each lying in mod A or in mod A[1], whose two orthogonals form a bounded t-structure, and which does not generate D^b(mod A). Indeed for such 𝒮 the aisle of the t-structure contains the standard D^{<=-1} and is contained in the standard D^{<=0}, because S[-m] lies in the standard D^{>=0} for m > 0 and S[m] in the standard D^{<=0} for m >= 0. So the heart is the tilt of mod A at a torsion pair, which is bicompact by Proposition 2 and Claim 1. It is functorially finite iff 𝒮 generates.

**Proposition 3.** Let C be a bounded graded finitely generated projective module and let V be the affine variety of differentials on C. The set of d in V with (C, d) in H is Zariski open.

Proof. By Proposition 1, membership is the vanishing of finitely many spaces Hom(S[m], (C,d)) and Hom((C,d), S[-m]). Each is a cohomology group of a complex of finite-dimensional spaces whose differential depends polynomially on d. Its dimension is upper semicontinuous. ∎

For two-term complexes f: P_1 -> P_0 this is the known statement that coker f in T and ker f in F are open conditions. Proposition 3 gives the same for complexes of any length. It does not make the varieties of longer complexes irreducible.

## 2. Pairs with Hom(U_j, D_i) = 0

Throughout this section assume

    (N)   Hom_A(U_j, D_i) = 0 for all upper labels U_j and lower labels D_i.

Write Filt(U) and Filt(D) for the modules with a filtration by upper labels, respectively lower labels. Both are wide subcategories of mod A, since the labels on each side form a semibrick. Filt(U)[1] and Filt(D) are the objects of H with all composition factors among the U_j[1], respectively the D_i. Let L be the full subcategory of finite-length objects of H.

**Lemma 4.** Every X in L has a subobject X_U in Filt(U)[1] with X/X_U in Filt(D).

Proof. Ext^1_H(U_j[1], D_i) = Hom_{D^b}(U_j[1], D_i[1]) = Hom_A(U_j, D_i) = 0. So every extension of an object of Filt(U)[1] by an object of Filt(D) splits. Induct on the length of X. Let S be a simple subobject and let V be the subobject of X/S given by induction, with preimage P in X. If S is some U_j[1], take X_U = P. If S is some D_i, then P is a split extension of V by S. Take X_U to be the image of a splitting. Then X/X_U is an extension of (X/S)/V by S, so it lies in Filt(D). ∎

**Lemma 5.**

1. If Y is in F, every finite-length quotient of Y[1] in H lies in Filt(U)[1].
2. If X is in T, every finite-length subobject of X in H lies in Filt(D).

Proof. A quotient Q of Y[1] lies in F[1]. By Lemma 4, Q/Q_U lies in Filt(D), which is inside T. It is also a quotient of Q, so it lies in F[1]. Hence it is zero. The second statement is dual: a subobject W of X lies in T, and W_U lies in F[1] and in T. ∎

**Theorem 6.** Assume (N). The following are equivalent.

1. (T,F) is functorially finite.
2. No upper label has a nonzero quotient module in T, and no lower label has a nonzero submodule in F.
3. F = Filt(U) and T = Filt(D).
4. There is an idempotent e in A with eA(1-e) = 0 such that T consists of the modules X with X(1-e) = 0 and F of the modules Y with Ye = 0.

In case 4 the labels are the simple A-modules, T = Fac(eA), and T and F are Serre subcategories of mod A.

Proof.

1 ⇒ 3. If H is a length category, Lemma 5 applies to Y[1] and to X themselves.

3 ⇒ 4. F = Filt(U) is wide and closed under submodules. For Y in F and a submodule Y', the inclusion is a map in the wide subcategory, so Y/Y' lies in F. Thus F is a Serre subcategory of mod A. T = Filt(D) is wide and closed under quotients. For X in T and a submodule X', the module X' is the kernel of X -> X/X', a map in the wide subcategory. So T is a Serre subcategory. Each simple module lies in T or in F. Let e be an idempotent such that the simple modules Σ with Σe nonzero are those in T. Then T and F are as stated. The quotient of eA by its torsion submodule lies in F and is generated by the image of e, which is zero in a module killed by e. So eA lies in T and eA(1-e) = 0.

4 ⇒ 1. Every module in T is generated by eA and eA is in T. So T = Fac(eA).

3 ⇒ 2. If F = Filt(U) is closed under quotients, a quotient of U_j in T is zero. If T = Filt(D) is closed under submodules, a submodule of D_i in F is zero.

2 ⇒ 3. Suppose Y is in F but not in Filt(U). Let R_k be the k-th radical of Y[1] in H. The quotient Y[1]/R_k has finite length, so by Lemma 5 it is B_k[1] with B_k in Filt(U). The quotient map is a module map b_k: Y -> B_k with coker b_k in T, and R_k is the cone of b_k. The map b_k factors through b_{k+1}, so the kernels ker b_k decrease. Y is finite-dimensional. So ker b_k is a fixed submodule I for k >= k_0. If coker b_k = 0 for some k >= k_0, then R_k = I[1]. Here I is nonzero, since otherwise Y is isomorphic to B_k. So R_k has a simple quotient, R_{k+1} is a proper subobject, and B_{k+1} has larger dimension than B_k, which is isomorphic to Y/I. As ker b_{k+1} = I, the cokernel of b_{k+1} is nonzero. So for some k the object B = B_k of Filt(U) contains Y/I with nonzero quotient Z in T. Write B as an extension of an upper label U_j by B' in Filt(U). If the image of B' in Z is not all of Z, then U_j has a nonzero quotient in T. Otherwise Z is a quotient of B' and we induct on the length of B. This contradicts 2.

Suppose X is in T but not in Filt(D). Let W_m be the m-th socle of X in H. By Lemma 5 it lies in Filt(D). The inclusion is a module map a_m: W_m -> X with kernel in F. If all a_m are injective, the W_m form an increasing chain of submodules of X. It is stationary, so some X/W_m has zero socle in H, and X = W_m lies in Filt(D). So some W = W_m in Filt(D) has a nonzero submodule K in F. Write W as an extension of W'' in Filt(D) by a lower label D_i. If K meets D_i, then D_i has a nonzero submodule in F. Otherwise K embeds in W'' and we induct. This contradicts 2. ∎

**Corollary 7.** Let (T,F) be a bicompact pair with (N) that is not of the idempotent form in Theorem 6. Then it is not functorially finite, and there is a proper submodule K of an upper label U_j with U_j/K nonzero in T, or a proper nonzero quotient D_i/K' of a lower label with K' nonzero in F. In the first case K[1] has infinite length in H. In the second case D_i/K' has infinite length in H.

Proof. The first part is Theorem 6. If K[1] had finite length, K would lie in Filt(U) by Lemma 5, and U_j/K would lie in Filt(U) and in T. If D_i/K' had finite length it would lie in Filt(D), and so would the kernel K' of D_i -> D_i/K'. ∎

In particular a functorially finite pair with A in F, T nonzero, has a nonzero map from some upper label to some lower label.

### Where finite dimension enters

In the two-point Dedekind model the pair satisfies (N) and condition 2 of Theorem 6, and it is not functorially finite. The proof of 2 ⇒ 3 fails there at one step only. The kernels ker b_k are the powers of a maximal ideal and never become stationary. Over a finite-dimensional algebra they do. So a finite-dimensional counterexample with (N) cannot have labels that are simple in this relative sense. Some upper label must have a quotient in T, or some lower label a submodule in F.

### The remaining statement under (N)

By Theorem 6, Asai's conjecture for pairs with (N) is the following.

    If (T,F) is bicompact and Hom(U_j, D_i) = 0 for all labels,
    then all labels are simple modules.

This is open. By the last sentence of [Claim 29](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-are-torsion), a failing pair with (N) has an oriented cycle of first extensions among the lower labels or among the upper labels.

## What was tried and not settled

The following were examined and gave no decision. They are heuristic and are not claims.

- A dense finitely generated thick subcategory is cheap. Over a hereditary algebra with two simple modules, a semibrick of two non-rigid bricks with linearly independent dimension vectors generates a proper thick subcategory with zero left and right orthogonals: an orthogonal module has Euler pairing zero with both classes. Dimension vectors (1,2) and (2,5) over the three-arrow Kronecker algebra should give an example. So the condition in Proposition 2 that the two orthogonals form a t-structure carries the content; vanishing of the full orthogonals does not.
- A three-vertex chain with four arrows on each cut and six generic quadratic relations has twenty modules of dimension vector (1,1,1) with both maps nonzero. Each is exceptional. In the normal form of [Claim 31](../CLAIMS.md#31-three-vertex-triangular-failures-require-a-preprojective-cut-and-normalize-to-index-one) each lies in T or in F, and different ones may lie on different sides. The obstruction from irreducible families is absent there. Whether such a pair can be bicompact was not decided.

## Canonical implications

- Add a claim recording Propositions 1 to 3 and Theorem 6 with Corollary 7.
- Add one paragraph to the heart-first section of `ACTIVE.md`.
