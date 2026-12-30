# Yoneda powers of loops after deleting vertices

Date: 2026-12-13T04:11:21+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let A be finite-dimensional of finite global dimension over k and
e an idempotent such that R=eAe is split basic. Put H=A/AeA and
write J for rad R. For each simple right R-module S let N(S) be
the k-span in Ext¹_R(S,S) of the elements whose positive Yoneda
powers are eventually zero. Then

    ∑_S dim N(S) ≤ dim HH₁(H).                                   (1)

In particular if HH₁(H)=0, **every nonzero self-extension of a simple
over R has every positive power nonzero**. This applies to deleting
one vertex of any split basic finite-global-dimension algebra. It
continues to hold over every quotient of R, for simples of that
quotient.

If in addition R is self-injective and HH₁(H)=0, a simple S admitting
a nonzero self-extension either belongs to an isolated dual-numbers
factor of R or satisfies

    dim Ωⁿ S → ∞.                                                 (2)

In the second case the dimensions of the right R-syzygies of
(1−e)Ae also tend to infinity, and likewise for the left R-syzygies
of eA(1−e). In particular for split basic A of global dimension at most
three, after deleting one vertex, a self-injective corner can have loops only
on isolated dual-numbers factors.

## Proof of (1)

Let W⊂R be spanned by commutators and traces of all finite square-zero
matrices over R. The [ideal trace](../../cartan-determinant-counterexample/notes/2026-12-02-233859-a-truncated-polynomial-quotient-of-an-idempotent-corner.md)
gives

    dim(J / (J∩W)) ≤ dim HH₁(H).

Indeed the ideal I=AeA admits a trace I/[A,I]→R/W extending the
quotient map on R, and J vanishes in HH₀(A). Use the exact sequence
HH₁(H)→I/[A,I]→HH₀(A). For the special case of deletion of one
vertex, the remaining quotient H is k since its radical vanishes
modulo commutators by the same radical trace argument.

Write T for the vertex algebra of R. A class λ in Ext¹_R(S,S)
identifies with a linear functional on J/J² in the corresponding
diagonal block, extended by zero on other blocks and on T. This
functional kills commutators. If λⁿ=0, we show that it also kills
every trace in the definition of W.

We can reduce a square-zero endomorphism M of a free right R-module
to a radical one on a sum of vertex projectives. In detail, if an
entry between indecomposable summands is invertible, some summand
P maps isomorphically onto a direct summand M(P). Their sum is
direct and split. Indeed, take a map s to P with s M|P=1. The pair (sM,s)
restricted to P⊕M(P) is invertible in these coordinates. Replacing
s by s−(s|P)sM makes s|P zero, so the common kernel of sM and s
is an M-stable complement. This splits off a contractible pair,
which has trace zero. Repetition leaves only radical entries.
Changes of basis and choices of projective summands here preserve
the trace modulo commutators, by rectangular cyclicity.

For the remaining matrix M=(mᵢⱼ) all entries lie in J. For fixed
endpoints i,j consider the bar chain

    ∑ mᵢᵢ₁ ⊗ mᵢ₁ᵢ₂ ⊗ ⋯ ⊗ mᵢₙ₋₁ⱼ

of length n, summed over all intermediate indices and with tensors
over T. Every internal face vanishes by M²=0. Evaluate on this
cycle the cochain λ⊗⋯⊗λ representing the Yoneda power. These are
the ordinary normalized bar complex and cup product for the
augmentation R→T, with the simple at both ends selected by λ.
Equivalently the diagonal on the bar resolution splits words at
each cut, and the degree-one representative kills all products
in J. If either endpoint has a different label the evaluation
vanishes automatically. Thus λⁿ=0 implies that the scalar matrix
(λ(mᵢⱼ)) has n-th power zero. Its trace is zero over any field.
This proves that λ annihilates W. The spaces in (1) for distinct
simples lie on disjoint diagonal blocks, so the claim follows.

For a quotient of R, inflation injects on Ext¹ between the surviving
simples since any splitting would be a splitting over the quotient.
It respects Yoneda products, proving the additional assertion.

## Syzygy growth

Suppose R is self-injective, HH₁(H)=0 and 0≠λ∈Ext¹_R(S,S).
Represent λ by a map ΩS→S. Its successive lifts along projective
covers give maps Ωⁿ⁺¹S→ΩⁿS whose composites down to S represent
the Yoneda powers under dimension shifting. All composites are
therefore nonzero. The syzygies are nonprojective indecomposables,
and if ΩS is not isomorphic to S then every individual map is a
nonisomorphism, since Ω is a stable equivalence. Every composite
of positive length is also a nonisomorphism by indecomposability.
If infinitely many syzygies had bounded lengths, restricting to
that subsequence would contradict the
[bounded-length argument](2026-12-13-034803-radical-traces-and-maps-into-syzygies.md).
This proves (2). In the exceptional case ΩS≅S, its projective
cover has length two with socle S and is also the injective hull.
Thus there are no arrows from this vertex to others or back, and
its block is the dual numbers.

To see the assertion on X=(1−e)Ae, induce S to S⊗_R eA and restrict
a finite A-projective resolution back to R. This gives a finite
resolution of S by sums of summands of R and X. If a subsequence
of ΩⁿX were bounded, the dimensions at any fixed finite number of
neighboring degrees along that subsequence would be bounded too.
For later degrees use projective covers. For earlier ones use that
ΩⁱX, i≥1, is projective-free and is the cokernel of the inclusion
of Ωⁱ⁺¹X into its injective hull, up to isomorphism. This follows
by splitting the hull off the intervening projective. Now apply
Tor with R/J to the finite resolution just obtained. The long exact
sequences for its short pieces bound dim Torₙ(S,R/J) by the sum of
the dimensions of Torₙ₋ᵢ(−,R/J) on the terms of that resolution
in degrees i. A bound on these dimensions also bounds dim Ωⁿ S
using the projective cover of ΩⁿS. This contradicts (2). Apply the
same argument to the opposite algebra for the left version, using
the corresponding loop simple there.

## Global dimension at most three

Let A be split basic of global dimension at most three with one
vertex p omitted, so e=1−p. Suppose R=eAe self-injective.
Restrict a minimal resolution of the simple at p to R. It has form

    0 → P₃⊕Xᵛ → P₂⊕Xᵘ → P₁ → X → 0,

where X=pAe and the Pᵢ are R-projective. There is no p summand
in the first projective after the cover by the no-loop property
(also immediate from pAp=k p+pAeAp). The X-to-X entries of the
first displayed injection factor through projectives, by the same
identity and minimality. The cokernel is ΩX up to projectives,
so in the stable category

    ΩX ≅ Xᵘ ⊕ (Ω⁻¹X)ᵛ.

For instance push out the injection along an embedding of its
domain into an injective, or use that the triangle of a zero
morphism splits. If X is not projective then counting nonprojective
indecomposable summands, with multiplicity, gives u+v=1. In either
case its syzygy dimensions are bounded, since the nonprojective
part has period dividing two if present. The preceding paragraph
excludes (2).

## Canonical implications

The trace bound detects nilpotent Yoneda powers of any length, even
if no cubic truncated polynomial quotient is specified. It gives
the syzygy growth requirement at self-injective corners and a
restriction on possible loops after one deletion. These do not
determine the general Cartan sign.
