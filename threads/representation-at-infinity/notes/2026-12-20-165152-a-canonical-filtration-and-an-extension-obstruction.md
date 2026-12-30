# A canonical filtration and an extension obstruction

Date: 2026-12-20T16:51:52+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional k-algebra, h a point in the closed
convex hull of its indecomposable boundary, and U≠0 a finite module.
Use [the inclusion for an additive quotient](./2026-12-20-164049-boundary-transport-through-additive-quotients.md)

    C=D_h^U ⊂ D=D_h.

Thus C consists of objects represented by coherent tests vanishing
on U, is full and is closed under subquotients. Write

    P=Hom_A(U,−),       Q=D_k Hom_A(−,U),       E=End_A(U),

using the same symbols for the images of the tests in D.

**Theorem.** The inclusion has both adjoints. There is a functorial
subobject R(X)⊂X whose quotient is the largest quotient in C.
Iteration gives a finite filtration, the shortest possible
in number of layers from C. Its length on every object is at most
one plus the Loewy length of E. For U=A the exact maximum is

    min { n≥1 : J_h^n ⊂ Ann h },                                      (1)

for two explicit ideals of A below. If A is symmetric this is
equivalently the least n≥1 with J_h^(n+1)=0, where
J_h=(Ann h)^⊥ under a symmetrizing form.

Write P₀ for the largest quotient of P in C, Q₀ for the largest
subobject of Q in C. There is a natural exact sequence for X,Y∈C

    0 → Ext¹_C(X,Y) → Ext¹_D(X,Y)
      → Hom_C(P₀,Y) ⊗_k Hom_C(X,Q₀).                                  (2)

No surjectivity at the right is asserted. These maps describe
the extension classes missed by passage to the additive quotient.

## 1. A tensor on every test

For a coherent test G choose a basis v_i of G(U) with dual
basis w_i. Use the Yoneda maps A_v:P→G, B_w:G→Q from
[the descent criterion](./2026-12-20-164156-which-tests-descend-through-an-additive-quotient.md). In D define

    δ_G = Σ_i A_{v_i} ⊗ B_{w_i} ∈ Hom_D(P,G) ⊗_k Hom_D(G,Q).

The tensor is independent of basis. For every map f:G→G'
one has

    (f∘− ⊗ 1) δ_G = (1 ⊗ −∘f) δ_{G'}.                                (3)

This is the two ways of writing the matrix of f(U) in the
coherent functor category. It continues to hold in D for all
morphisms since it passes to inverses of isomorphisms and
hence to roofs. In particular the tensor is intrinsic on the
objects of D with P,Q marked.

For a tensor take the smallest subspaces of its two factors
containing it in their tensor product. Equivalently contract
with arbitrary functionals on the opposite side. Call these
subspaces L_G and M_G. Both are finite-dimensional. In terms
of the original test G,

    H_G = {w∈G(U)* : B_w=0 in D}^⊥,           L_G = {A_v : v∈H_G}.    (4)

The second equality follows by elementary linear algebra.
Thus δ_G is zero exactly on C by the descent criterion.

Set

    R(G)=Σ_{a∈L_G} im a,           S(G)=⋂_{b∈M_G} ker b.

By (3) these are functorial. For an epimorphism f:G→G',
precomposition by f is injective, so L_{G'}=f L_G and
R(G) maps onto R(G'). Dually for a monomorphism f the
M_G are the restrictions of M_{G'} and S(G)=f⁻¹S(G').
This shows G/R(G) and S(G) belong to C. By functoriality
they are the left and right adjoints to the inclusion.

## 2. Iterating the radical

Use (4) with the original representable P and put

    J=H_P ⊂ P(U)=E.

This is a two-sided ideal. Indeed composition on one side
comes from endomorphisms of P, and on the other from the
action of E on G(U) for every G. Explicitly the definition
tests the ranks at h of

    Hom(U,Z) → D_k Hom(Z,U),      f ↦ (g ↦ w(gf)).                     (5)

Replacing w by w(e·−) or w(−·e) cannot increase the ranks
in (5), by precomposing g or f with the appropriate linear
operation. Also J⊂rad E. A functional vanishing on rad E
gives a map (5) zero on all indecomposables outside add U,
since a composite through any such indecomposable is radical.
Its image has finite support and hence is zero at h.

In D the subobject R(P) is the sum of the images of
precomposition by elements of J. For every coherent G and n≥1,

    Rⁿ(G) = Σ_{v∈J^(n−1) H_G} im A_v.                                 (6)

For n=1 this is (4). Present the sum on the right by an
epimorphism from finitely many copies of P. Applying R still
gives an epimorphism, and composing the maps from R(P) with
A_v replaces v by G(e)v for e∈J. This proves (6) by induction.
Nilpotence gives the length bound.

The successive quotients belong to C. For any filtration by
objects of C its first proper term below G contains R(G).
Since R preserves monomorphisms by its functorial inclusion,
induction proves minimality of the number of layers. Also
R preserves epimorphisms as above and commutes with finite
direct sums. Every object is a subquotient of copies of the
underlying-space test, so the maximum length is attained on
that test.

## 3. The projective generator

When U=A identify E=Aᵒᵖ by right multiplication and regard J
as an ideal J_h of A. The test P is the underlying space.
The endomorphism induced by precomposition with right
multiplication by a is the action of a on that space. Put

    Ann h = {a∈A : the action of a on P is zero in D}.

Equivalently its normalized matrix rank tends to zero in
profiles approaching h. In this case (6) gives Rⁿ(P)=J_hⁿ P,
proving (1).

Suppose A symmetric with symmetrizing trace σ. Write every
functional w on A as w(x)=σ(ax). The map (5) identifies with

    Z → D_k Hom_A(Z,A),       z ↦ (g ↦ σ(g(az))).

The map with a=1 identifies Z with the target by symmetry.
Thus B_w vanishes at h exactly when a belongs to Ann h.
This proves J_h=(Ann h)^⊥. For an ideal I in a symmetric
algebra its orthogonal is its two-sided annihilator by
nondegeneracy and the ideal property. Hence Ann h is also
the annihilator of J_h, giving the stated nilpotence criterion.

## 4. Extensions

For an extension Y↪Z↠X with X,Y in C, equation (3) makes δ_Z
land in Hom_D(P,Y)⊗Hom_D(X,Q) under the inclusion of these
spaces into the two Hom factors. These Hom spaces identify
with those in (2) by adjunction. The resulting tensor is
invariant under equivalence of extensions and natural for
pushout and pullback by (3), using injectivity on the first
factor for a subobject and on the second for a quotient.
Direct sums and the diagonal and codiagonal show additivity
under Baer sum. The tensor is zero precisely when Z is in C.
Since C is a full exact subcategory, equivalences of its
extensions are exactly the ambient equivalences on these
objects. This proves (2).

For example if C is semisimple the entire first extension
space embeds into the tensor on the right. If P₀ or Q₀
vanishes then D=C: by (2) the latter is extension-closed
and every object has the filtration of §2. More generally
extension-closure itself is equivalent to equality here.
