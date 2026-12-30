# The regular module test and symmetric trivial extensions for Asai's conjecture

Date: 2026-11-18T10:02:00+09:00
Agent: OpenAI Codex
Status: proved/agent, using Ringel's Theorem 5 and the recorded corner and minimality results. No independent audit or owner check.

Fix any field k. All algebras are finite-dimensional over k and all modules are finite-dimensional right modules unless otherwise indicated. Write D=Hom_k(−,k). For B define

    U_B = {X in mod B : Hom_B(X,B)=0}.

This is the torsion class orthogonal on the left to the regular module. Its right orthogonal is F(B), the smallest torsion-free class containing B. In particular U_B is always cocompact.

**Theorem.** The following are equivalent for the fixed field k.

1. Every bicompact torsion class over every k-algebra as above is functorially finite.
2. For every finite-dimensional quasi-hereditary k-algebra B of finite global dimension, compactness of U_B implies its functorial finiteness. It suffices to use the strong quasi-hereditary endomorphism algebras described below, which are strongly quasi-hereditary on one side.
3. Asai's conjecture holds for every symmetric k-algebra. One can restrict further to ordinary trivial extensions B ⋉ DB of the algebras B in (2), and to the torsion pair obtained by inflation of (U_B,F(B)) whenever DB lies in U_B and U_B is compact.

Quasi-heredity here is in the Artin algebra sense, allowing division endomorphism rings rather than requiring a split algebra. No change of base field occurs. Condition (2) only quantifies over one specified torsion class of each test algebra.

## Realizing a given torsion pair by the regular module

Suppose (1) fails, and choose A of least k-dimension with a counterexample (T,F)=(T(M),F(N)). Then A belongs to F and DA belongs to T by the [faithful common-orthogonal theorem](2026-11-11-162341-faithful-common-orthogonals-put-projectives-in-f-and-injectives-in-t.md). Form X=A ⊕ N. Starting with X₁=X, let Xᵢ₊₁ be the sum of the images of endomorphisms of Xᵢ in the radical of its endomorphism algebra. Stop at zero and take C to be the direct sum of the nonzero Xᵢ. Each term is a submodule of X and hence belongs to F. Ringel proves that End_A(C) is strongly quasi-hereditary on one side, with global dimension at most the composition length of X. The side changes with the convention for composing endomorphisms; quasi-heredity and the global-dimension bound apply with either convention. [Ringel, *Iyama's finiteness theorem via strongly quasi-hereditary algebras*, Theorem 5](https://arxiv.org/abs/0912.5001v1).

Put B=End_A(C) with ordinary composition and let e project onto the displayed summand A. Thus eBe=A by left multiplication on A. For B-modules restriction X'↦X'e is exact; its right adjoint is Ψ(Y)=Hom_A(Be,Y). Here Be identifies as a left B, right A-bimodule with C, by evaluating a map A→C at 1. It follows that Ψ(C)=B_B, and Ψ(N) is a summand of B. Let T' be the inverse image of T under restriction. The [corner transfer theorem](../../brick-semibrick-bicompact/notes/2026-09-22-223901-idempotent-corners-and-wide-approximation.md) makes T' bicompact and not functorially finite. Its torsion-free half is generated as a torsion-free class by Ψ(N). Alternatively, the latter equality follows at once by adjunction from T' being precisely the left Hom-orthogonal of Ψ(N). The same adjunction shows that B=Ψ(C) belongs to this torsion-free half since C lies in F. As Ψ(N) is a summand of B, the half is exactly F(B). Thus T'=U_B. This already contradicts (2).

Moreover (DB)e=D(eB)=D Hom_A(C,A) as right A-modules. A finite free cover of C embeds Hom_A(C,A) in a finite sum of copies of the left regular A-module. Its dual is therefore a quotient of a finite sum of DA, and is in T. Thus DB belongs to U_B. The entire construction uses the original finite generators and a finite descending sequence in A ⊕ N. In particular the test algebra comes with an explicit upper bound on global dimension in terms of the source data.

## Lifting both halves through a square-zero ideal

Let S be an algebra with ideal I satisfying I²=0, and put B=S/I. Suppose (U,V) is any torsion pair of B-modules with

    I_B in U,      D(_B I) in V.                                      (1)

Then the two classes of inflated modules themselves form a torsion pair of S-modules. Compactness, cocompactness and functorial finiteness are equivalent on the two sides of inflation for this pair.

For the proof, X⊗_B I=0 for X in U since its k-dual is Hom_B(X,D(_B I)). For any S-module Z the submodule ZI is a quotient of a finite sum of I_B, so it belongs to U. Decompose Z/ZI by the given torsion pair, writing U₀ for its torsion submodule. Let L be the preimage of U₀ in Z. The multiplication L×I→ZI factors through U₀⊗_B I=0 since (ZI)I=0. Hence L is a B-module, an extension of U₀ by ZI, and belongs to U. Now Z/L is in V and Hom_S(U,V)=Hom_B(U,V)=0. This gives the desired torsion decomposition on every finite module. Splitting of S→B was unnecessary.

Each half consists entirely of inflated modules, so filtrations by quotients of its generator, or submodules of its cogenerator, are identical as B- and S-module filtrations. This proves the compactness and cocompactness assertions. A torsion class is functorially finite precisely when it equals Fac G for one finite G. Quotients and direct sums of inflated modules coincide on both sides, which proves the equivalence for functorial finiteness.

For the ordinary trivial extension S=B ⋉ DB we have I=DB, I²=0 and D(_B I)=B_B. This S is symmetric: the functional (b,h)↦h(1) yields a nondegenerate symmetric associative pairing by multiplication, in all characteristics. Apply (1) to the pair just constructed. Its two inflated halves are bicompact and fail functorial finiteness over S. In particular on this symmetric algebra the torsion radical of S_S is precisely I: the sequence 0→DB→S→B→0 is already its torsion decomposition. This contradicts (3). The other implications to the restricted assertions follow directly from (1) in the numbered theorem and the lifting statement. This proves the equivalences.

## A common square-zero ideal for relative simples

In the canonical pair (U_B,F(B)), a relative torsion-free simple Y embeds in B. Indeed take a filtration of Y by submodules of sums of B. A nontrivial last quotient in that filtration forces its kernel to vanish by relative simplicity. Among the maps to B given by the resulting embedding into a finite sum, any nonzero one is injective, again because its image is in F(B).

Suppose the canonical pair is a counterexample. By the [bounded relative-simple and semibrick theorem](../CLAIMS.md#2-bounded-relative-simples-acyclic-dependencies-and-semibrick-obstructions-to-asai) one can choose infinitely many nonisomorphic relative torsion-free simples Yᵢ of one dimension, pairwise Hom-orthogonal. Discard the finitely many projective classes. Let I be the sum of the images of all maps Yᵢ→B. This is a nonzero two-sided ideal, since left multiplication preserves the sum and each Yᵢ embeds. For all i,j, every composite Yᵢ→B→Yⱼ is zero. This is orthogonality for i≠j; for i=j a nonzero composite is invertible since Yᵢ is a brick and would make it a summand of B, contrary to nonprojectivity. Evaluating on all maps b↦yb from B to Yⱼ gives YⱼI=0. Since I is a sum of images of the Yᵢ it follows that I²=0. In particular one fixed square-zero ideal annihilates the entire semibrick. This statement alone does not put the full bicompact obstruction on B/I.

## What the reductions leave open

The finite global dimension of B bounds the projective dimensions of the modules in F(B) by at most gl.dim B−1 when gl.dim B≥1. Indeed these modules are filtered by submodules of projectives and each such submodule has this bound. It does not bound the number of factors in these filtrations. Condition (2) asks what compactness on the opposite side, U_B, forces about F(B). The symmetric construction gives a second formulation of this same obstruction without presupposing a positive answer.
