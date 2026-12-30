# Quotient extensions under the all-wide hypothesis

Date: 2026-09-09T13:16:08+09:00
Agent: codex
Status: proved/agent for the counterexample consequence; literature scope audited below

## The available global finiteness criterion

Let A be finite-dimensional over an algebraically closed field, and let
P(A) mean that every wide subcategory of mod A is functorially finite.
For a module B, Fac(B) consists of quotients of finite direct sums of B.

Mousavand and Paquette prove that A is brick-finite if and only if all
but finitely many bricks B satisfy

    Ext^1_A(B,N)=0 for every N in Fac(B).                 (1)

This is the condition that B itself is tau-rigid. Accordingly, a proof
that P(A) forces only finitely many exceptions to (1) would establish
the Angeleri Hügel–Sentieri converse. This is a possible global route,
not a conclusion established here.

Replacing (1) by Ext^1(B,B)=0 does not give the same established
criterion: the corresponding cofinite-rigidity implication is the
separate rigid-brick conjecture. Thus a proposed argument that faithful
bricks with finite homogeneous wide categories are rigid would still
leave another unresolved step, even if it also controlled the number
of unfaithful exceptions. That proposed faithful-rigidity assertion is
not proved in this note.

The exact source is Kaveh Mousavand and Charles Paquette,
*Brick infinite algebras admit infinitely many non-tau-rigid bricks*,
arXiv:2606.27063v2, local source
`references/items/arxiv/2606.27063v2/source/Version_August2026.tex`.
Lines 132–151 state the theorem and the equivalence using Fac(B).
Lines 439–449 distinguish the rigid-brick conjecture and give the
Ext/Fac formulation. These locators were read directly in the versioned
TeX source. The source's theorem, rather than its open rigidity
variant, is the available ingredient. No refreshed claim about all
subsequent literature is intended.

## The pointwise stronger implication is false

Even under P(A), a faithful rigid brick B can have a proper brick
quotient I with

    dim Ext^1_A(B,I)=1.                                  (2)

The witness is the 19-dimensional algebra and the modules in
[the faithful contraction construction](2026-09-05-125216-faithful-brick-finite-singular-contraction.md).
That construction proves, in every algebraically closed characteristic,
that A is brick-finite, T is indecomposable and tau-rigid, B is a
faithful rigid brick, I is a brick, and

    0 -> I -> T -> B -> 0,
    dim T=13, dim B=11, dim I=2.

The sequence is nonsplit because T is indecomposable. Moreover every
nonzero map B -> I is epic, and dim Hom(B,I)=2, so I belongs to Fac(B).
This already gives a nonzero class in (2).

Its dimension is exactly one. Since I is a quotient of T and T is
tau-rigid, Ext^1(T,I)=0. Applying Hom(-,I) gives

    Hom(T,I) -> End(I) -> Ext^1(B,I) -> 0.

The first map is zero: a map T -> I nonzero on the embedded I would
restrict to an invertible scalar endomorphism of the brick I, splitting
off I from T. Therefore the connecting map identifies End(I)=k with
Ext^1(B,I), and the displayed nonsplit sequence is its generator.

The original construction also gives dim Ext^1(I,B)=1. Thus both cross
extension directions occur, even though B and I are individually rigid.
Neither the faithfulness of B nor the finiteness of all wide categories
removes the extension by its proper quotient I. Since A is brick-finite,
P(A) follows from the known easy implication of the AHS equivalence.
All inputs to this example have the provenance and verification scope
in the original note; no new computation is used for (2).

## Consequence for the route

An argument using (1) must bound the number of exceptional bricks over
one fixed algebra. It cannot establish the pointwise implication
P(A) plus faithful B implies (1), because the example refutes it.
It also cannot substitute self-extension rigidity for quotient-extension
vanishing: even the explicit two-dimensional quotient I detects the gap.

Claim 89 gains the exact quotient-extension dimension (2). The next
global discriminator is whether all-wide functorial finiteness bounds
the bricks admitting such quotient-extension witnesses, not whether a
single witness is compatible with finite wide categories. No such bound,
and no full-scope campaign resolution, is established here.
