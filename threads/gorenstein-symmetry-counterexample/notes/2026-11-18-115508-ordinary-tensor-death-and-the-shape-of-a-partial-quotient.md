# Ordinary tensor death and the shape of a partial quotient

Date: 2026-11-18T11:55:08+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let X be the pushout for any map φ:K→U for the [four-dimensional coefficient T](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md), and write V=coker φ. At the source vertex four, finite injective dimension of e₄R requires the ordinary tensor powers of X on T to vanish eventually whenever e₄U≠0. In particular all five right primitive projectives of every balanced 1104-dimensional injective enlargement have infinite injective dimension.

## The ordinary tensor at the simple injective

Let L=X⊗_Γ− and L_J=J⊗_Γ−. On the simple S₄ the [old right-projective presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) gives L_J S₄=0. Only the b₄ part of the free target is nonzero. The relation for z maps onto it since D_z=I. Also D T⊗_Γ S₄=0 since Hom(S₄,T)=0, by the invertible z action from four to three. The extension sequence for X therefore gives LS₄=0.

The entire ordinary evaluation on the source row has target LⁿD(e₄Γ)=LⁿS₄=0 at every n≥1. Finite injective dimension would make its source Lⁿ⁺¹D(e₄X) vanish for all large n by the [derived regular evaluation formula](2026-10-07-094556-square-zero-dual-regular-test.md) on degree-zero cohomology. This source surjects onto (Lⁿ⁺¹T) to the power dim e₄U. Hence LⁿT must vanish eventually if e₄U≠0.

The [pushout description](2026-11-18-115246-a-simple-injective-excludes-every-injective-enlargement-of-the-four-dimensional-coefficient.md) gives LT=V and epimorphisms X→J and X→V⊗D T. If Hom(L_JᵈV,T)≠0 at any d≥0, then Lᵈ⁺¹V surjects onto a nonempty sum of copies of V. Indeed first project onto L_JᵈV and then apply the quotient kernel V⊗D T. Iterating that surjection makes all powers on T nonzero.

If V has any simple quotient S_b with b≤3, take d=3−b. For modules supported at vertices at most j<4 the relation term of the old right-projective presentation tensors to zero, since it is a sum of right projectives e₄Γ. The free term gives two copies of the old row i and two copies of the old row i−1 at each vertex i, taking the latter as zero at i=0. In particular the highest nonzero row rises by one. Thus L_JᵈS_b is supported at most at three and has nonzero row three. It has a simple quotient S₃ there, and S₃ embeds into T. Right exactness now gives Hom(L_JᵈV,T)≠0.

Consequently a nonzero V for a finite right side must be generated entirely at four and must satisfy Hom(L_JᵈV,T)=0 at every d≥0, provided e₄U≠0. In the balanced vector dim U=cv with c>0 the latter proviso always holds. For injective φ the [Euler computation](2026-11-18-115246-a-simple-injective-excludes-every-injective-enlargement-of-the-four-dimensional-coefficient.md) gives Hom(V,T) of dimension at least 24 for every c≥12. This proves infinity at the fifth right projective also when c=12, supplementing the [four previously detected summands](2026-11-18-115011-thirteen-regular-cone-summands-in-the-balanced-injective-enlargements.md).

## Trying quotients with prescribed tensor death

Modules generated at four on which both L_J and Hom(−,T) vanish would give L²T=0 if used as V. This holds, for example, for an old nonsingular cyclic exterior module B_x. There is a numerical restriction even before asking for derived termination.

Suppose dim U=cv and V is a quotient of a finite direct sum Z of the old Lie modules N(W) and cyclic exterior modules B_x at vertex four. Assume the epimorphism Z→V is an isomorphism at four. Put q=dim e₄V, so dim e₀ Z=q. Then φ=0 and V=Z.

To prove this, dim e₁V≥4 dim e₀V. In the dual of each Lie summand, the four exterior arrows from the bottom row together identify four copies of its bottom space with the adjacent space, by the ordinary exterior pairing. For each B_x its dual is cyclic at zero by the [Frobenius pairing](2026-11-18-114920-a-persistent-reflected-endpoint-and-an-exterior-module-detecting-the-opposite-side.md); row one is four-dimensional and the five arrow images span it. A general ordered choice of four arrows therefore works simultaneously on the finitely many summands. The field has characteristic zero and is infinite, so intersecting these nonempty open sets preserves a choice. Restrict the resulting injection on four copies of D(e₀Z) to D(e₀V).

Write r_i=dim e_i im φ. The kernel of K→im φ lies in I₀⁴, where the five arrows from one to zero are jointly injective. Its dimensions in these rows are 20−r₁ and 4−r₀. Hence r₁≥5r₀. Balance gives

    c ≤ 5 dim e₀V − dim e₁V ≤ dim e₀V ≤ q ≤ c.

All inequalities are equalities. Thus Z→V is injective at zero. The socle of every N(W) lies at zero by exterior multiplication. Each B_x identifies up to shift with the ideal E x, whose socle lies in the top degree of the Frobenius algebra E, again at old vertex zero. A nonzero kernel would meet the socle of Z, so Z→V is an isomorphism. Its dimension vector is cv and the image of φ is zero.

This last statement requires the isomorphism on the source row. It allows any finite mixture of the stated modules and any quotient respecting that row. It also applies to quotients of a top-minimal sum of copies of the same B_x, which retain the relation x at their generators and would give two-step ordinary death when D_x is invertible.
