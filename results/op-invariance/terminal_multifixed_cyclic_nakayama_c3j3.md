# Cyclic Nakayama C3/J^3 multi-fixed terminal audit

Date: 2026-07-15T16:10:55+09:00

Command: `uv run python experiments/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.py`

## Exact scope

QPA reconstructs the nine indecomposables of `A=kC3/J^3`. Canonical labels are `P_a=M(a,3)`, `S_a=M(a,1)`, and `L_a=M(a,2)`, with subscripts modulo three. The exact mesh has `tau M(a,l)=M(a+1,l)` for `l<3`, `rad P_a=L_(a+1)`, and no graph sources.

There are 20 terminal terms on each shore, but only 18 meet the projective wall. The two interior terms are `448(+)` and `504(-)`. On the 18-term wall family, both shores have the three genuinely two-fixed squares `[459;4,5]`, `[470;3,5]`, and `[485;3,4]`.

## Handed branch verdict

The genuine Nakayama map is `nu(P_a)=P_(a+1)`. Reverse-shore cells are pulled back by inverse total translation before applying the original radical rows. For every fixed owner on all three squares, the unique radical branch is fixed in the mapped base and is not a direction. Consequently every normalized top-cell image and every alternating branch current is nonzero; the two owner images of each source square are distinct. This is the first actual multi-fixed sector not removed by simple owners, radical-direction absorption, or an acyclic graph-source primitive.

## Separate global transport

Completed total translation rotates every module top by one. It is an order-three automorphism of the original translation quiver, not an anti-isomorphism, but it nevertheless permutes all 20 terminal terms and all 18 wall terms charge-preservingly. Thus the algebra is globally harmless for terminal reversal for a reason logically separate from resolving the branch-owner conflict.

## Anchors and topology

The full 18-term wall complex has `(C0,C1,C2)=(18,27,9)` and `(beta0,beta1)=(1,1)`; the inner hole is the six-cycle on masks `{505,506,507,508,509,510}`. The second-step audit has nine positive raw anchors and six unique relays. Their twelve reserved endpoints are exactly the vertices of the three multi-fixed squares. The complement is the three disjoint signed edges `474->506`, `489->505`, and `500->508`, so its relative topology is `(beta0,beta1)=(3,0)` with zero augmentation on every component.

The union of all six correctly handed owner-image squares is anchor-disjoint, meets the terminal wall exactly in those six complementary masks, and has `(C0,C1,C2)=(18,21,6)` and `(beta0,beta1)=(3,0)`. Every one of the eight primary allocations also has `beta1=0` and componentwise zero current augmentation. Hence there is a strict allocation conflict but no relative `H0/H1` obstruction on this exact support; this does not by itself select a canonical normalized primary owner.

This is not an OP, weak-OP, or terminal-reversal counterexample.
