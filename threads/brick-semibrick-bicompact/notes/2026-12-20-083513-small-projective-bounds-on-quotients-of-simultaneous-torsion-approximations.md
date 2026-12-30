# Small projective bounds on the quotients of simultaneous torsion approximations

Date: 2026-12-20T08:35:13+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses Claims 93, 95, 101, 102 and 129, especially 2026-12-16-113110,
2026-12-16-212127 and 2026-12-20-074648. No independent audit.

Assume escape. Use the original interval limit R, the simple target
F, the finite tilted heart h=f[1]*t and the exact functor category 𝒟.
Write G_X(Z)=H⁰(DX⊗ᴸ_B Z). For a right F-projective use the vector
of ranks at the vertices of J.

## Simultaneous approximation

Given a finite list of objects Xᵢ of h, a finite list of objects Yⱼ
of h and ε>0, choose subobjects Lᵢ⊆Xᵢ with the following properties.

* Lᵢ∈t and Hom_h(Yⱼ,Lᵢ)=0 for all i,j.
* Every map Xᵢ→Xₖ in h sends Lᵢ into Lₖ.
* For **every** left R-module Z there are isomorphisms
  G_{Xᵢ}(Z)→G_{Lᵢ}(Z) given by restriction.
* Each G_{Xᵢ/Lᵢ}(F) is a quotient of a finite projective of
  rank <ε in every coordinate.

One can require each Lᵢ to carry the specified interval action
at any fixed index of the cofinal system defining R. Indeed add
the lower tilting generator of that interval to the Yⱼ. Then Lᵢ
belongs to the defining interval, since it is in t and receives
no maps from that generator.

### Proof

Add B[1] to the tests Yⱼ and let X be the direct sum of the Xᵢ.
Set m=dim End_h(X), omitting the trivial case X=0. Choose P∈Add W
as in Claim 129 with rank vector constant a, where ma<ε. For each
filtration term C use νC=DB⊗ᴸ_B C∈h and

    G_X(C)=Hom_h(X,νC),           G_{νC}(Z)=Hom_B(C,Z).

Under these identifications applying G to u:X→νC evaluates the
element u of G_X(C) along the indicated map C→Z. Inclusions of
filtration terms induce monomorphisms under ν by the finite tests
in 2026-12-16-212127.

In G_X(P) take the subspace W_X spanned by images from G_X(T)
along ordinary maps T→P with T∈t. Every nonzero map b:Yⱼ→X
induces an infinite rank operator G_b(P) on this subspace.
Indeed take nonzero E∈𝒟∩lim→ t by escape. Then G_b(E) is nonzero
by faithfulness. Since E is a directed union of finite t-submodules,
some T∈t and u∈G_X(T) give an operator

    Hom_B(T,−) → G_{Yⱼ}(−),         v ↦ G_b(−) G_X(v) u

nonzero on E. Its image is a pp-pair by finite projective
resolutions, so is infinite dimensional on P by 2026-12-16-113110.
This proves the assertion.

Choose w∈W_X such that b↦G_b(P)w is injective on each of the
specified finite-dimensional spaces Hom_h(Yⱼ,X). To do so take one
test given by their direct sum and a w of maximum rank. A nonzero
kernel element would, by varying w on lines, give an operator with
image in the fixed finite-dimensional image for w. This contradicts
the infinite rank assertion.

Represent w by a map p:X→νC at one filtration term C, taking that
term large enough for the finitely many maps T→P representing w
to land there. Then G_p(Z)=0 for every R-module Z. In fact any
map C→Z kills all the indicated T by the perpendicular test.
On the other hand p b≠0 for every nonzero b as above by the
choice of w.

Let L be the common kernel in h of all p d for d∈End_h(X), using
a basis of m endomorphisms. It is invariant under End_h(X), hence
is a direct sum of the desired Lᵢ respected by all maps. It receives
no maps from any Yⱼ, so in particular L∈t by the test B[1].
The quotient X/L embeds in (νC)^m and the composite from X
induces zero on G_−(Z) for every R-module Z. For these Z, G_−(Z)
takes monomorphisms in h to surjections, since DX'⊗ᴸ_B Z has
no positive cohomology for every X'∈h, by Df⊗_B Z=0. It follows
that G_{X/L}(Z)→G_X(Z) is zero and G_X(Z)→G_L(Z) is invertible.
Finally G_{X/L}(F) is a quotient of Hom_B(C,F)^m, a finite right
projective of rank at most ma in each coordinate by the filtration
and finite tests. This proves all assertions.

## The regular module

For X=DB the inclusion L→DB above is an ordinary epimorphism.
Indeed G_DB(F)→G_L(F) is an isomorphism, whereas any nonzero
ordinary cokernel would provide a nonzero right B-submodule of B
annihilated by B→DL and hence by B→F. Write V for its kernel, so
X/L=V[1] and V∈f. Dualizing yields an exact sequence of B-bimodules

    0 → B → DL → DV → 0,

where the bimodule structure comes from invariance under all
endomorphisms of DB. For every R-module Z, the unit gives

    Z ≅ DL⊗_B Z,             Tor₁^B(DL,Z) ≅ Tor₁^B(DV,Z).

In particular Tor₁^B(DL,F) is a quotient of a finite projective of
rank <ε in every coordinate. One may require DL to carry the right
action of any one fixed defining interval algebra A extending B.
It commutes with the left B-action by naturality of the interval
operators. If l is the image of 1 in DL, the maps

    A → DL → R,                      x ↦ l x

give the stage homomorphism on composition. The second map is the
unit to DL⊗_B R≅R. It is compatible with the right action of A
by 2026-12-16-104326 applied on the opposite side. Indeed R is
a union of finite right modules in the defining interval for A
and the action is natural on these finite modules. In particular
A→DL is B-linear on the left and A-linear on the right.

No such factorization for an arbitrary finite stage of the
simple quotient F into the original R is asserted.
