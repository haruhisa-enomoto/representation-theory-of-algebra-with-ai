# Exact-category counting from the character formula

Date: 2026-12-27T12:26:44+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let E be a skeletally small idempotent complete exact
category over an algebraically closed field of characteristic zero.
Suppose the underlying category is a dualizing k-variety and there
is a finite exact projective generator P. Then E has a finite exact
injective cogenerator I and

    |ind add P| = rank K₀(E) = |ind add I|.

Here is the short route. The trace input is just the two-contraction
[character formula](2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md#the-symmetry-formula)
and its elementary closing lemma. We do not need the one-contraction
reduction, the Cartan matrix, any homology theory or specialization
to finite fields.

## Present the Hom functors

Let 𝓟=add P, A=mod 𝓟 and J X=E(−,X)|𝓟. Put L_M(X)=A(J X,M).
Evaluation J is exact, and L_{J Y}=E(−,Y) by taking a projective
presentation of X inside E.

Use [presentations of left exact functors](2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
and [lifting by radicals](2026-12-27-122537-lifting-by-the-radicals-of-projectives.md).
Together they give an exact C:A→E and natural sequences

    0 → K_M(X) → E(X,C M) → A(J X,M) → 0,                    (1)

with K exact separately in both variables. In brief, dualizingness
makes L_M finitely presented by an injective copresentation of M.
A minimal epimorphism from a representable onto L_M has exact kernel
by pushout. The exact category of such presentations, allowing
redundant summands with exact kernel, maps fully onto A and induces
bijections on Ext¹. This lets us lift the identity on A, moving
one radical layer at a time via the sequences rad Q→Q→top Q for
indecomposable projectives Q.

Write F=C J. Taking M=J Y in (1) and restricting X to projectives
in (1), respectively, gives

    0 → G → F → Id_E → 0,       0 → Z → J C → Id_A → 0.

The first sequence splits at each object by Yoneda. Both kernels
are exact. In fact E(X,G Y)=K_{J Y}(X), so G takes values in the
injectives and carries conflations to split sequences. Further, if
D is an injective cogenerator of A then I=C D is injective by (1).
Given X, apply C to a monomorphism J X→Dᵐ and precede it by a
section X→F X to see that I is a cogenerator.

## Why both contractions work

The two maps C J C→C, given by the two displayed sequences, have
kernels G C and C Z. **Both kernels are injective-valued.** For the
second, observe that

    A(J X, Z M) = K_M(X)

by taking the kernel in (1). This is exact in X, so (1) with Z M
in place of M shows that C Z M is injective.

For either kernel B, let S_j be the simples of A with projective
covers J P_j and injective envelopes D_j. Then

    B ≅ ⊕_j B S_j ⊗ₖ A(J P_j,−),

and its inclusion in C J C splits naturally. Indeed
A(J P_j,−) is the vector-space dual of A(−,D_j). By Yoneda a
map from any functor H to the j-th summand is a map H D_j→B S_j.
Take H=B and retract B S_j→B D_j. The resulting transformation
is an isomorphism on simples, hence everywhere by exactness. Each
retraction extends from B D_j to C J C D_j by injectivity of B S_j.
This proves the splitting.

Put 𝓘=add I and 𝓝=add(P⊕I). Precomposing with J now gives both
contractions F²→F split naturally with kernels on 𝓝 of the form

    ⊕_j U_j ⊗ₖ E(P_j,−),       U_j ∈ 𝓘.

## Take traces

For fixed X the exact vector-valued functor K_−(X) is represented
by a projective J QX of A, by the tensor description of exact functors
on finite modules. Taking M=J Y in (1) and splitting by Yoneda gives
a left adjoint W to F with W X ≅ X⊕QX. Both W and F preserve 𝓝.

Take N=P⊕I and the End(N)-bimodule E(N,F N). Its two projective
actions are W on the left and F on the right, via E(−,N) and
E(N,−), by adjunction and evaluation. The kernel functors above
correspond to projective bimodules. The two contractions are therefore
invertible modulo projective bimodule maps and coincide there.
Indeed for a=ε M and b=M ε, cancelling a in a(a M)=a(M a) gives
a M=b M. Thus for u=b a⁻¹ one has u M=1, so u b=b(u M)=b
and u=1.
Here ε is induced by F→Id.

By the character formula the traces of W and F on the split group
of 𝓝 are equal. Cancelling the identity gives

    tr_𝓘 G = tr_𝓟 Q = tr_A Z,

where the last equality follows by transposition from
A(J P_i,Z S_j)=K_{S_j}(P_i)=A(J QP_i,S_j).

Finally K₀(E) is finite free since its identity C J−G factors
through the sum of K₀(A) and the split group of 𝓘. Compute traces
on these groups over ℚ. Rectangular trace cyclicity gives

    rank K₀(E) + tr_𝓘 G = tr(C J) = tr(J C) = |ind 𝓟| + tr_A Z.

This proves rank K₀(E)=|ind 𝓟|. Apply the same argument to Eᵒᵖ
to obtain the other equality.
