# Lifting by the radicals of projectives

Date: 2026-12-27T12:25:37+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let q:D→B be a full exact k-linear functor of k-linear
exact categories, with D idempotent complete. Assume q induces
bijections on Ext¹. Let R be a split finite-dimensional k-algebra.
Every exact k-linear functor U:mod R→B lifts to an exact k-linear
functor to D provided its values on the simple types lift. One can
prescribe these lifts and the identifications with U under q.

This strengthens the [earlier lifting lemma](2026-12-27-115108-lifting-exact-functors-through-a-full-exact-functor.md).
We need neither exactness of the kernel ideal nor a Hom-finiteness
hypothesis on D. The simple observation behind the proof is that
every radical map between projectives factors through the previous
Loewy layer, both at its source and at its target.

## Lifting projectives

Induct on Loewy length, the split semisimple case following by direct
sums and scalar matrices. Write J=rad R and let I be its last nonzero
power, assuming J≠0. Put R₀=R/I and write F for the lift on mod R₀.
For each indecomposable projective P, up to isomorphism, put
P₀=P/IP and S=P/JP. Lift the upper row and the vertical comparison
in the diagram

    F(JP) ─────→ L(P) ───→ F(S)
      ↓            ↓π_P      ║
    F(JP/IP) ──→ F(P₀) ──→ F(S).

The image under q must be U applied to the diagram for P→P₀.
Indeed JP is killed by I. Surjectivity on Ext¹ gives the upper
row. Pushing it out along the left map gives the bottom class by
injectivity on Ext¹, hence gives a comparison. Correct its image
under q to the specified map by fullness. The difference factors
from U(S) to U(JP/IP), since it is zero on the two ends.

Write i_P:F(JP)→L(P) for the top inflation. A radical map f:P→Q
has image in JQ and kills IP, hence induces f₀:P₀→JQ. Set

    L(f) = i_Q F(f₀) π_P.

Extend by identities, linearity and matrices. This covers every map
since we chose one representative per type and the residual rings
are k. Composition of two radical maps is respected because π_Q i_Q
is exactly F of the canonical map JQ→Q₀. Thus L is a functor on
projectives lifting U. Both i and π are natural for projective maps,
by the same computation.

## Extending by presentations

For X choose a projective cover P→X with kernel K⊆JP. Define L(X)
by the conflation

    F(K) → L(P) → L(X),

using the inflation F(K)→F(JP) followed by i_P. This construction
is the usual extension by a projective presentation. Indeed for a
projective epimorphism Q→K the map L(Q)→F(K) is a deflation, since
it is π_Q followed by F of Q₀→K. Here π_Q is a deflation with
kernel F(IQ) by the pushout diagram above. Hence L(X) is the
cokernel of L(Q)→L(P). The same description works for any projective
presentation, by splitting redundant projectives off the epimorphism
onto X and taking a projective epimorphism onto its kernel.

For precision, maps between presentations lift maps of modules by
projectivity. Two lifts induce the same map on cokernels since their
difference at the projective cover factors through the preceding
projective. This gives a functor, independent of presentations up to
natural isomorphism. It preserves cokernels by presenting coker(X→Y)
using the relations of Y together with the projective generators of X.
The chosen presentations decompose into deflations and inflations, so
qL identifies naturally with U.

If IX=0, then IP⊆K. Dividing first by F(IP) and then by F(K/IP)
identifies L(X) with F(X), naturally by the comparison π. Moreover,
for any submodule K of a projective P the map L(K)→L(P) is an
inflation. For K⊆JP this follows from the defining conflation
(the induced map agrees after precomposing with L(Q)→F(K)).
In general split off the redundant projective summands of P→P/K.

For K⊆H⊆P the two maps into L(P) are therefore inflations.
So is L(K)→L(H) by the obscure axiom in an idempotent complete
exact category. Taking successive quotients and using preservation
of cokernels gives a conflation for H/K→P/K→P/H. Every short exact
sequence arises in this way. This proves exactness and finishes the
induction.
