# Lifting by pushouts of radical sequences

Date: 2026-12-28T08:56:56+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check of this proof.

We use finite right modules as in the paper. This shortens the
[proof by projective presentations](2026-12-27-122537-lifting-by-the-radicals-of-projectives.md).
It also removes idempotent completeness in the split lifting theorem.

## Exactness on radical sequences suffices

Let Γ be an Artin algebra, J its radical and T(M) = M/MJ. An additive
functor G from mod Γ to any exact category is exact if it takes

    MJ ↪ M ↠ T(M)

to a conflation for every M. In fact the same holds in any abelian
length source, using the intersection of maximal subobjects for MJ.

Induct on the length of M. First consider a simple subobject S of M.
If S is outside MJ, some maximal subobject complements it. Otherwise
the radical sequence of M/S is the pushout of that of M along
MJ → MJ/S. After applying G the two rows are conflations with
identity on the right, so the left square is still a pushout by the
short five lemma. By induction G(MJ) → G(MJ/S) is a deflation with
kernel G(S). Hence G(M) → G(M/S) is the cokernel of the composite
inflation G(S) → G(MJ) → G(M). This proves the simple case.

For 0 ≠ X properly contained in M take a simple S in X. Induction
gives conflations for X/S ↪ M/S ↠ M/X and S ↪ X ↠ X/S. The kernel
of the composite deflation G(M) → G(M/S) → G(M/X) is an extension
of G(X/S) by G(S), obtained by pulling back the first deflation.
The canonical map to this kernel from G(X) is an isomorphism by the
short five lemma. This completes the induction.

## Radical sequences throughout the lifting theorem

Let Γ be split finite dimensional over k. Let q from A to B be full,
exact and k-linear between k-linear exact categories and bijective on
Ext¹. For an exact k-linear Ψ from mod Γ to B, lifts of the values
on the simple representatives, with their identifications under q,
extend to an exact k-linear lift Φ of Ψ.

Induct on Loewy length m. The semisimple case uses sums and scalar
matrices. Otherwise put I = J^(m−1), Γ₀ = Γ/I and P₀ = P/PI.
Write F for the lift already constructed over Γ₀. Use one representative
P per indecomposable projective and formal finite sums of these.
Lift the radical sequence of P compatibly with reduction as follows.

    F(PJ)    ↪ LP     ↠ F(T(P))
      ↓         ↓ δ_P       ‖
    F(PJ/PI) ↪ F(P₀)  ↠ F(T(P)).

Surjectivity on Ext¹ lifts the top row with its identification under q.
Injectivity on Ext¹ identifies its pushout with the bottom row. Correct
the comparison map to have the prescribed image under q by fullness,
since the difference downstairs factors from Ψ(T(P)) to Ψ(PJ/PI).
The square remains a pushout by the short five lemma.

Write i_P for the top left map. For a radical f from P to Q put

    L(f) = i_Q F(f₀) δ_P,    f₀ from P₀ to QJ induced by f.

This makes sense since f(PI) ⊆ QJI = 0. It respects composition since
δ_Q i_Q is F of QJ → Q₀. Extend by scalar identities and matrices.
This gives L on projectives with i and δ natural, lifting Ψ there.

For each M take a cover p from P and form the pushout

    F(PJ)  ↪ LP  ↠ F(T(P))
      ↓       ↓ d_M     ↓ ≅
    F(MJ)  ↪ ΦM  ↠ F(T(M)).

The left map is F of the restriction of p. This is a deflation, so
d_M is a deflation by successive quotients. For M killed by I take
the lower row to be F of its radical sequence and d_M = F(P₀ → M) δ_P.
This works by factoring through the previous diagram and using the
short five lemma. Applying q identifies the pushout with Ψ of the
radical sequence of M by the same argument.

For a map h from M to N lift it to t between covers P and Q.
The maps L(t) and F(h on radicals) induce Φ(h) on pushouts.
Two choices differ by r from P into ker(Q → N) ⊆ QJ. Thus r is
radical and d_N L(r) = 0 by the formula for L(r), since the composite
P₀ → QJ → NJ vanishes. The other pushout component is unchanged.
This proves independence, so linearity and composition follow by
choosing sums and composites of lifts. Naturality of δ recovers F on
mod Γ₀, and the pushout identifications under q are natural.

Finally the lower row really is Φ applied to the radical sequence.
For MJ → M lift the inclusion to the covers. The lift t from a
cover R of MJ to P is radical, with induced R₀ → PJ → MJ equal
to the cover factored through R₀. Hence d_M L(t) is the lower
inflation composed with the epimorphism d_(MJ). For M → T(M) take
any lift t from P to a cover Q of T(M). Then d_(T(M)) L(t) is
F(P₀ → T(M)) δ_P by naturality of δ. This is the upper deflation
followed by the top isomorphism, so cancellation of d_M gives
the lower deflation. The criterion now proves exactness.

All choices of covers can be made separately for a given comparison,
since two covers are isomorphic over their target and the preceding
independence argument applies to the identity. Only sums of fixed
projective representatives and pushouts of inflations are used in A.
No splitting of arbitrary idempotents in A is required.
