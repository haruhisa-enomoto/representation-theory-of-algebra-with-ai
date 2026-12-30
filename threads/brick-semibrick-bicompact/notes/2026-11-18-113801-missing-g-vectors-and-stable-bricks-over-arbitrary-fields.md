# Missing integral g-vectors and stable bricks over arbitrary fields

Date: 2026-11-18T11:38:01+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit deferred, no owner check recorded.

## Theorem

Let A be a finite-dimensional algebra over any field k. Write Σ(A) for the support of the two-term silting fan in the real vector space of projective classes. Its cones are spanned by the classes of the indecomposable summands of two-term presilting complexes of finite projective right modules. For an integral projective class θ, use the pairing ⟨[P],M⟩ = dim_k Hom_A(P,M). A nonzero module M is θ-stable if θ(M) = 0 and θ(L) < 0 for each nonzero proper submodule L. For a brick B, its endolength is its dimension over the division ring End_A(B) acting by evaluation.

The following conditions are equivalent.

1. Some integral g in K₀(proj A) lies outside Σ(A).
2. One integral weight θ has infinitely many pairwise nonisomorphic finite-dimensional θ-stable A-modules over k.
3. For one integral θ there are infinitely many such modules of one endolength.

If k is infinite, one can also require that these modules have one common class in K₀(mod A), hence one common ordinary dimension and composition length. For any given missing g, the weight in the forward implication can be chosen in the form d g − e[A] with d > 0 and e integral.

Mousavand and Paquette prove the fixed-dimension equivalence over algebraically closed fields. Their incidence argument and their minimum-image stability formula are the inputs to the proof below. We apply them to the cokernel of an arbitrary projective differential and the kernel of its Nakayama transform. Both are defined over the ground field, including when the two-term complex has shifted projective summands. The use of endolength has a parallel in the Brauer–Thrall theorem for indecomposables over perfect fields of Bautista, Pérez and Salmerón. [Mousavand–Paquette, Lemmas 2.2–2.3, Proposition 2.4 and Theorems A–B](https://arxiv.org/html/2609.31417v2), [Bautista–Pérez–Salmerón](https://arxiv.org/abs/2406.03370v2)

## A projective presentation and its minimum nonzero images

Choose projectives P₁,P₀ with g = [P₀]−[P₁] and put H = Hom_A(P₁,P₀). For p in H write C_p for the complex P₁ → P₀ in degrees −1,0. Put X_p = coker p and Y_p = ker(νp), where νP = D Hom_A(P,A) and D is k-duality. For any finite module M, the map p_M sends a map P₀ → M to its composite with p. Its kernel is Hom_A(X_p,M). Nakayama duality identifies the dual of its cokernel with Hom_A(M,Y_p). Thus

```text
g(M) = dim_k Hom_A(X_p,M) − dim_k Hom_A(M,Y_p).
```

In the homotopy category Kᵇ(proj A) one also has

```text
Hom(C_p,C_p[1]) ≅ coker(p_{X_p}) ≅ D Hom_A(X_p,Y_p).
```

Indeed the left side is H modulo p End(P₁) + End(P₀)p. Composition with P₀ → X_p surjects H onto Hom_A(P₁,X_p) and has kernel p End(P₁), by projectivity of P₁. Projectivity of P₀ identifies the image of End(P₀)p in that quotient with the image of p_{X_p}. Higher positive shifts give zero for degree reasons. If g is missing, C_p therefore has Hom_A(X_p,Y_p) ≠ 0 for every ground-field p, since a presilting C_p would put its class in Σ(A).

Choose a nonzero map X_p → Y_p with image B of smallest possible k-dimension. Write its factorization as X_p ↠ B ↪ Y_p. A nonzero endomorphism of B placed between these two maps must have full rank by minimality, so B is a brick. For a nonzero proper submodule L of B write Q = B/L. Minimality also gives Hom_A(X_p,L) = 0 and Hom_A(Q,Y_p) = 0. The inclusion L → Y_p and the surjection X_p → Q then give g(L) < 0 and g(Q) > 0. For d = dim_k B and e = g(B), put θ = d g − e[A]. Since ⟨[A],M⟩ = dim_k M, we have θ(B) = 0 and

```text
θ(L) = (dim_k Q) g(L) − (dim_k L) g(Q) < 0.
```

This proves stability over the field where the map was chosen.

## Infinitely many images over an infinite field

Fix a nonzero k-module M and consider the p satisfying both conditions below.

```text
X_p surjects onto M, and Hom_A(M,Y_p) ≠ 0.
```

These p lie in a proper Zariski closed subset of H after scalar extension to the algebraic closure. To see this, extend P₀, P₁ and M to that field. Set N = dim H, a = dim Hom(P₀,M) and b = dim Hom(P₁,M). If there are epimorphisms q: P₀ → M, their space is a nonempty open subset of the a-dimensional affine space Hom(P₀,M). For such q the map H → Hom(P₁,M), p ↦ qp, is onto by projectivity. Thus the incidence variety of pairs (p,q) with qp = 0 and q epic is a vector bundle of rank N−b on this open subset. It is irreducible of dimension N+a−b. If there are no epimorphisms, the assertion holds with the empty closed set.

If the projection to H fails to be dominant, take the closure of its image. If it is dominant, a general p has a nonempty fiber of dimension a−b by the fiber dimension theorem. That fiber is open in ker p_M and thus has dimension a−rank p_M. We obtain rank p_M = b for general p. The proper determinantal locus rank p_M < b contains every p satisfying the two conditions, by the dual cokernel formula. Epimorphisms and nonzero Hom spaces over k survive scalar extension, so the closed-set conclusion also holds for the original k-points.

Suppose k is infinite. H(k) is Zariski dense in H over the algebraic closure. If only finitely many isomorphism classes M occurred as the chosen minimum images, their finitely many proper closed sets would cover H(k), which is impossible. Every image is a quotient of P₀, so its ordinary dimension is bounded by dim_k P₀. Only finitely many classes in K₀(mod A) occur in this bound. An infinite subfamily therefore has the same class, the same d and e, and the same θ. The k-dimension of its division endomorphism ring divides d. Passing to an infinite subfamily fixes that integer as well, hence fixes the endolength. The argument in this section used only that every p in H(k) gives a nonpresilting C_p.

## Frobenius descent over a finite field

Now let k = F_q, and put F = k̄. First, every p in H(F) still gives a nonpresilting complex. Indeed Aut(P₁⊗F) × Aut(P₀⊗F) acts on H(F). It is open in the corresponding product of endomorphism spaces, and the stabilizer of p is open in the linear space of pairs (s,t) with tp = ps. Hence the orbit codimension is precisely the dimension of the cokernel of (s,t) ↦ tp−ps, namely dim_F Hom(C_p,C_p[1]). Every presilting p would have an open orbit. There is at most one open orbit in the irreducible affine space H(F).

Such a p would be defined over some finite extension L/k. Its Frobenius conjugates would all lie in that unique open orbit, hence would be isomorphic complexes over F. For the restriction of the L-complex to k, scalar extension back to F gives their direct sum, with one summand per embedding of L in F. This direct sum would be presilting. Hom in the homotopy category of finite projective complexes commutes with field extension, so the restriction would be presilting over k. Its projective class is [L:k]g, placing g in the same cone over k, a contradiction.

Apply the infinite-field argument to H(F). It gives infinitely many pairwise nonisomorphic stable A⊗F-modules B of one F-dimension d and a common value e = g_F(B). Here g_F denotes scalar extension of the projective class. Their weight d g_F − e[A⊗F] is the scalar extension of θ = d g − e[A] over k. All Frobenius conjugates are consequently stable for the same weight.

Each B has matrices over a finite extension L/k. Restrict an L-model to obtain a k-module R. Over F, R becomes a direct sum of Frobenius conjugates of B, and hence is semisimple in the category of θ_F-semistable modules. Here semistability uses the weak submodule inequality, and its simple objects are the stable modules. The projective pairing commutes with field extension, so extension of each k-submodule shows that R is θ-semistable over k.

Among the nonzero semistable subobjects of R over k, choose one S of smallest k-dimension. It is simple in the semistable category and hence θ-stable over k. Its scalar extension S_F has weight zero and lies in the semistable R_F, so S_F is semistable. The quotient R_F/S_F is also semistable because any submodule of the quotient lifts to a submodule of R_F with the same weight. Thus S_F is a subobject of the semisimple R_F in the semistable category, and is a sum of its geometric stable factors. Since S descends, their multiplicities are invariant under Frobenius. If the orbit of B has r distinct classes B₁,…,B_r, then S_F is the direct sum of m copies of each B_i for some m ≥ 1.

The division ring E = End_A(S) is a finite field. Let h = [E:k]. By base change, End(S_F) is the product F^h. On the other hand, the B_i are distinct simple objects with endomorphism field F, so End(S_F) is the product of r matrix rings M_m(F). Comparison forces m = 1 and h = r. It follows that

```text
dim_k S = rd,          dim_E S = d.
```

Different Frobenius orbits give nonisomorphic ground-field S because their scalar extensions have disjoint stable supports. Each Frobenius orbit is finite, and the original geometric family is infinite. This proves the fixed-endolength assertion over k.

## The converse and the conjecture chain

A weight in Σ(A) is a positive real combination of the classes of the summands of a two-term presilting complex, after dropping zero coefficients. Yurikusa's Theorem 1.4 identifies the semistable category at this weight with the corresponding wide subcategory, and Jasso's reduction identifies that category with the module category of a finite-dimensional algebra. It has only finitely many simple objects. At weight zero the simple objects are the ordinary simple A-modules. Thus any integral weight with infinitely many stable modules itself lies outside Σ(A). [Yurikusa, Theorem 1.4](https://arxiv.org/abs/1705.07636v1), [Jasso, τ-tilting reduction](https://arxiv.org/abs/1302.2709v4)

## Canonical implications

Over every field, an algebra with a missing integral g-vector has an infinite semibrick of finite ground-field modules stable for one integral weight and of one endolength. Pairwise Hom-orthogonality follows because the members are distinct simples of a single semistable category. Over every infinite field the same implication gives common ordinary composition multiplicities. In particular the universal Demonet assertion that brick-infinitude forces a missing g-vector is equivalent, field by field, to stable second brick Brauer–Thrall with endolength. On infinite fields ordinary dimension gives the same equivalence. The implication from brick-infinitude alone to a missing g-vector is open in general.
