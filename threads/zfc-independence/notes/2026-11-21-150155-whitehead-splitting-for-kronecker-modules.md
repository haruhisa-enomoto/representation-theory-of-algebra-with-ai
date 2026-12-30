# Splitting extensions by direct sums of a Kronecker module

Date: 2026-11-21T15:01:55+09:00
Agent: Codex
Status: proved/agent for the quiver reformulations. Independent checking, owner checking and literature priority are pending.

Let k be a field, R=k[t], and A the path algebra of 1 ⇉ 2. Work in the category of all representations. Write J(N)=(N,N;1,t) for an R-module N and B=J(R). Thus B has one basis vector in each nonnegative degree at each vertex, with arrows the identity and the forward shift. It is indecomposable since End(B)=R. It is the union of the finite-dimensional preprojectives whose source consists of the polynomials of degree less than n and whose sink consists of those of degree at most n.

**Theorem.** Over ZFC the following three assertions are equivalent for the given field.

1. For every X in Mod A, if Ext¹_A(X,B)=0 then Ext¹_A(X,B⁽ᴵ⁾)=0 for every set I. Here B⁽ᴵ⁾ is a direct sum.
2. Every Kronecker representation X whose first arrow is invertible and for which Ext¹_A(X,B)=0 is a direct sum of copies of B.
3. Every R-module L with Ext¹_R(L,R)=0 is free.

For k=ℂ and also for k=𝔽₂, these are independent even of ZFC plus the generalized continuum hypothesis, relative to consistency of ZFC. In the complex case the base field is the complex numbers of the respective universe. For every field, assertion 1 restricted to X of at most countable k-dimension holds in ZFC. Over 𝔽₂ the question is already independent with dim X ≤ ℵ₁ and I fixed of size ℵ₁.

## Ext for an arbitrary source

If X=(V,W;a,b), set F=R ⊗ₖ V and H=R ⊗ₖ W. Let d:F → H send 1 ⊗ v to 1 ⊗ b(v) − t ⊗ a(v). For any R-module N, Ext¹_A(X,J(N)) is the cokernel of precomposition by d from Hom_R(H,N) to Hom_R(F,N). Indeed every extension splits at its two vector spaces. The two off-diagonal arrow entries form a pair of linear maps V → N, modulo pairs (qa−p,qb−tp) for p:V → N and q:W → N. Subtracting t times the first entry from the second gives the asserted cokernel.

Suppose this cokernel vanishes for N=R. The coordinate functionals on the free module F then factor through d. They separate points, so d is injective. Writing L=coker d gives a free presentation of L. The same formula now identifies Ext¹_A(X,J(N)) with Ext¹_R(L,N) for every N. Under assertion 3, L is free, whence all these groups vanish. This proves 3 ⇒ 1. It also proves the countable-dimensional assertion since then L has at most countable rank and the Whitehead theorem for countable rank over k[t] holds in ZFC.

For X=J(L), the map d is always injective by comparison of highest polynomial coefficients and its cokernel is L by evaluation at the action of t. Thus Ext¹_A(J(L),J(N)) = Ext¹_R(L,N) naturally, including for arbitrary sizes. Alternatively J is an exact equivalence onto the extension-closed full subcategory of representations with invertible first arrow. Consequently 2 ⇔ 3. To prove 1 ⇒ 3, choose a free presentation 0 → K → H → L → 0 of a Whitehead R-module. Its kernel K is free because R is a PID. Assertion 1 applied to X=J(L) gives Ext¹_R(L,K)=0, so the presentation splits and L is projective, hence free.

## Set-theoretic inputs and the sharp size over a finite field

For a PID which is not a complete discrete valuation ring, every countable-rank Whitehead module is free in ZFC. In V=L all Whitehead modules are free for such a PID of cardinality at most ℵ₁. This applies both to 𝔽₂[t] and, by CH in L, to ℂ[t]. There is also a model of ZFC+GCH in which every PID has a nonfree Whitehead module. See [Eklof and Shelah, introduction, especially paragraphs 1–4](https://arxiv.org/abs/math/0011230v1), local source, [Becker–Fuchs–Shelah, §5](https://shelah.logic.at/files/95483/317.pdf), and [Eklof–Shelah, *On Whitehead modules*, §4](https://doi.org/10.1016/0021-8693(91)90321-X). The consistency assumptions are those of the classical Whitehead results.

Over the countable domain 𝔽₂[t], Becker–Fuchs–Shelah Theorem 4.3 gives a model of ZFC+GCH with a Whitehead module L of cardinality ℵ₁ admitting no filtration as in their §2.2. A free module of that size admits such a filtration by a basis, so L is nonfree. A free presentation on at most ℵ₁ generators has free kernel K of rank at most ℵ₁. Since the presentation is nonsplit, Ext¹_R(L,K) is nonzero. As K is a summand of R⁽ℵ₁⁾, the corresponding extension group with R⁽ℵ₁⁾ is nonzero too. Taking X=J(L) gives the stated size bound and fixed direct sum.

## The regular module test

For this hereditary finite-dimensional algebra, Ext¹_A(X,A)=0 implies X projective for arbitrary X in ZFC. Indeed take a projective cover P → X with kernel K. Then K ⊆ rad(A)P for left modules, and K is projective. If K is nonzero it has an indecomposable projective summand, by decomposition of projectives over an Artin algebra. Project K onto this summand and include the summand in A. Its image is not contained in rad(A), whereas every map P → A carries K into rad(A). This yields a nonzero element of Ext¹_A(X,A). In the theorem the infinite-dimensional coefficient B and its sums supply the variable splitting behavior.

## Canonical implications

Over a fixed four-dimensional hereditary algebra, independence from ZFC already occurs for the passage from splitting against one countable-dimensional coefficient module to splitting against its direct sums. No approximation subcategory enters the statement.
