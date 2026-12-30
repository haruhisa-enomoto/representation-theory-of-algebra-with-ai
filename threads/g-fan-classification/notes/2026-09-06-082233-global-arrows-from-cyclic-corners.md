# Recovering global arrow indicators from cyclic corner bimodules

Date: 2026-09-06T08:22:33+09:00
Agent: Codex
Status: proved/agent; finite source-table correspondence and counts verified-computationally

For a basic finite-dimensional algebra of rank at least three, suppose
each nonzero off-diagonal Peirce bimodule is cyclic on at least one side.
Then its global arrow indicator satisfies

`h_ij(A) = min_{k≠i,j} h_ij(e_{ijk} A e_{ijk})`,

where `e_{ijk}=e_i+e_j+e_k`. In particular this holds for every g-convex
algebra over every field. Thus the full rank-three corner data recover the
global arrow indicators, even though a single corner's indicators need
not be the restrictions of the global indicators.

## The minimum formula

Put `J=rad A`, `L=e_iAe_i`, `R=e_jAe_j`, `M=e_iAe_j`, and
`N_k=e_iAe_kAe_j`. The latter denotes the span of products, an
`(L,R)`-subbimodule of `M`. The zero-bimodule case is immediate.
Assume first that `M` is left cyclic. Since `L` is local, its nonzero
top `M/(rad L)M` is simple as a left `L`-module. Right multiplication
by any element of `rad R` induces a nilpotent `L`-endomorphism of this
simple module. Its endomorphism ring is a division ring, so that
endomorphism is zero. Hence `M rad R⊆(rad L)M`.

If `h_ij(A)=0`, the off-diagonal component of `J²` gives

`M = (rad L)M + M(rad R) + Σ_{k≠i,j} N_k`

and therefore `M=(rad L)M+ΣN_k`. At least one `N_k` has nonzero
image in the simple left top. That image is the whole top, so Nakayama's
lemma applied to `M/N_k` gives `N_k=M`.

Both factors in `N_k` lie in the radical of the three-vertex corner
`B=e_{ijk}Ae_{ijk}`. Thus `M⊆rad²B`, or `h_ij(B)=0`.
The right-cyclic case is the same argument with the sides reversed.

Conversely, `rad B=e_{ijk}Je_{ijk}`, so `rad²B⊆J²`. A zero
indicator in any three-vertex corner therefore forces a zero global
indicator. The two implications prove the minimum formula. No splitting
of `A/J`, algebraic closure, or restriction on the characteristic is used.

The cyclic hypothesis is essential to this argument: without it, several
proper submodules `N_k` can together cover a top with several generators.
For a g-convex algebra the hypothesis holds automatically. Every rank-two
corner is g-convex, and its nonzero left/right generator pair is one of
`11,12,21`. See AHIKM II, arXiv:2301.01498v2,
`arxiv-source.tex:4839–4854`, and the explicit rank-two coordinate lists
in AHIKM III, arXiv:2508.18678v1, `3_Subfan.tex`.

## Two necessary conditions on the recovered arrow graph

Draw a directed edge `i→j` when `h_ij(A)=1`; loops are omitted.
Here “degree” counts distinct off-diagonal neighbours, not the dimension
or valuation of an arrow space.

First, every vertex has at most two incoming and two outgoing neighbours
when `A` is g-convex. Fix `P_i=e_iA` and a minimal left
`add(⊕_{k≠i}P_k)`-approximation `P_i→E`. If `h_ji=1`, then `P_j`
must occur in `E`: otherwise every map `P_i→P_j` factors through
projectives with indices different from both `i,j`, which would put
`e_jAe_i` inside `J²` and contradict `h_ji=1`. The mutation relation
at the positive projective cone expresses `g(P_i)+g(P_i')=g(E)`.
Convexity bounds the total number of summands of `E`, with multiplicity,
by two. Hence at most two such indices `j` occur. Apply the same argument
to the opposite algebra for the outgoing bound.

The mutation triangle and approximation convention are in AHIKM I,
arXiv:2203.15213v4, `arxiv-source.tex:1154–1167`; the convex coefficient
bound is in III, `2_Preliminaries.tex:252–273`.

Second, `e_iAe_j≠0` implies that the recovered graph has a directed
path from `i` to `j`. Indeed, choose a nonzero associated-graded component
of this off-diagonal bimodule in `J^s/J^{s+1}`. Multiplication gives a
surjection from the `s`-fold tensor power of `J/J²` over `A/J` onto
`J^s/J^{s+1}`. Inserting primitive idempotents in the tensor factors
exhibits a walk of nonzero degree-one components from `i` to `j`.
Delete loops and repeated segments to obtain a directed path in the
off-diagonal graph. This argument also works over a nonsplit field.

The converse is not claimed: a directed path can be killed by relations.

## Recovering the data from the published corner fans

The formula takes corner algebra data as input. To apply it to a collection
of corner fans, the required data must be recoverable from those fans.
This is checked at the exact finite rank-three scope as follows.

The [rank-three numerical reconstruction](../../../results/g-fan-classification/rank-three-data.md)
enumerates all necessary codes and the source's restrictions and exclusions,
giving 486 labelled admitted data. Paper III's theorem gives the map from
these data to labelled g-fans. Reading the numerical matrices and ray
coordinates with their original source labels, and applying all twelve
coordinate/opposite symmetries, gives exactly 486 labelled fans. The
computed correspondence is single-valued in both directions and its data
set agrees exactly with the independent numerical reconstruction. Therefore
the correspondence is a bijection on all possible convex rank-three data,
using the source's completeness and realization theorems.

Opposite transposes ordered pairs and exchanges `l,r`; it does not merely
reverse the signs of a numerical tuple. This convention is checked in the
source-data transport tests. See the
[arrow-obstruction manifest](../../../results/g-fan-classification/rank-four-arrow-obstructions.md).

## Finite consequences for rank four

Apply the two graph conditions to the 2,105 corner collections passing
the normal-lift test. The degree condition excludes 670 connected
collections. Reachability excludes 196, of which 18 already violate the
degree bound. Their union excludes 848 connected collections, leaving
1,169 connected collections and all 88 product collections.

Of the first 522 geometrically completed collections, 83 fail at least
one arrow test; all 83 already have no geometric completion. The 439
passing collections in that scope divide into 227 unique geometric
completions and 212 geometric impossibilities. Thus 730 passing connected
collections still require geometric completion or another obstruction.

The certificate records all derived global data and either a vertex
with three neighbours or a nonzero bimodule pair with no directed path.
The verifier checks the minima against both containing corners and tests
reachability independently by enumerating all simple paths of length at
most three. These are algebraic impossibility certificates for simultaneous
corner realization; they do not assert that every passing collection is
realizable or has a geometric completion.

## Canonical implications

Global arrow data can be recovered from all rank-three corner fans in the
convex setting. This strengthens the boundary reduction to 1,169 necessary
connected collections. The failed global-`d` determination statement remains
refuted: recovering `d` from richer corner data does not recover the richer
data from `d`. General determination by the corners and algebraic realization
of the surviving geometric completions remain open.
