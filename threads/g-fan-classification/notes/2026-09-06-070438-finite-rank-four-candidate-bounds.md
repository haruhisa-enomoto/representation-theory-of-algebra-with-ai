# Finite necessary data for rank-four classification

Date: 2026-09-06T07:04:38+09:00
Agent: Codex
Status: proved/agent, with explicitly scoped exact computational lemmas

Every convex rank-four g-fan in projective coordinates has primitive rays
in the 3,786-element set `U` defined below. Its ordered off-diagonal
bimodule generator data lie in a computed necessary set of 27,256 tuples,
or 722 classes under coordinate permutation and opposite. Neither set
asserts realization or determination of a fan.

## A coordinate bound for every ray

Let `P` be the convex g-polytope. It contains `±e_i` and is reflexive
by Aoki–Higashitani–Iyama–Kase–Mizuno I, arXiv:2203.15213v4,
`arxiv-source.tex:3182–3186`. Write a facet inequality as `a·x ≤ 1`
with primitive integral normal `a`. The points `±e_i` imply
`a ∈ {−1,0,1}⁴ \ {0}`. The positive and negative projective simplices
have supporting hyperplanes `Σx_i = ±1`; hence `|Σx_i| ≤ 1` on `P`.
To see the supporting assertion directly, a relative interior point of
the positive projective simplex's outer face has all coordinates positive.
Sign coherence makes the positive projective cone the only cone meeting
that open orthant, so this outer face lies on the boundary of convex `P`.
The negative case is identical.

Every vertex `v` of `P` is integral and has four independent incident
facet normals. Thus `Nv = 1` for an invertible ternary 4×4 matrix `N`.
Cramer's rule and Hadamard's inequality give `|v_i| ≤ 16`: the numerator
is a determinant of a matrix with entries of absolute value at most one,
so its absolute value is at most 16, and the nonzero denominator is an integer.

Exact enumeration of all `choose(80,4) = 1,581,580` normal subsets gives
3,322 distinct integral solutions satisfying `|Σv_i| ≤ 1`. An independent
enumeration of all 3,417 nondecreasing integer four-tuples in `[-16,16]`
with this sum condition tests the rank of their supporting ternary normals
and gives exactly the same set after permutation expansion. Its largest
coordinate has absolute value ten. These are necessary vertex candidates;
some do not occur in any g-polytope.

The rank-three source table gives the stronger restriction needed here.
All rays of all 61 source fans have coordinates of absolute value at most
two, as verified in the exact table reconstruction. Coordinate permutation
and simultaneous sign reversal preserve this bound. Consequently every
rank-three convex g-polytope lies in `[-2,2]³`.

For each `j`, the section `P ∩ {x_j=0}` is the convex g-polytope of the
corresponding idempotent corner, by I, `arxiv-source.tex:3128–3137`.
For any `x ∈ P`, the segment joining `x` to `−sign(x_j)e_j`, when
`x_j ≠ 0`, meets that hyperplane with other coordinates
`x_i/(1+|x_j|)`. If `x_j=0`, use the section directly. Therefore

`|x_i| ≤ 2(1+|x_j|)` for every `i,j`.

Applying these inequalities to the complete vertex superset leaves
1,522 candidates, all with coordinates of absolute value at most eight.
Every point of `P`, and in particular every primitive g-ray, therefore
lies in `[-8,8]⁴`. A ray need not itself be a polytope vertex; the argument
uses the bound on the whole convex hull.

Define `U` as the primitive integer vectors `v` satisfying

- `|v_i| ≤ 8` and `|Σv_i| ≤ 1`;
- `|v_i| ≤ 2(1+|v_j|)` for all `i,j`;
- if some coordinate is zero, all coordinates have absolute value at most two.

The last condition follows again from the rank-three corner sections.
Exact enumeration gives `|U| = 3,786`. This is an exhaustive necessary
ray universe, not a list of g-vectors known to occur. The coordinate bound
eight is not asserted to be sharp for realizable fans.
See the [computation manifest](../../../results/g-fan-classification/rank-four-ray-bound.md).

## Bimodule generator data

For `i ≠ j`, let `l_ij` and `r_ij` be the minimal generator numbers of
`e_iAe_j` over `e_iAe_i` on the left and `e_jAe_j` on the right.
These quantities restrict unchanged to an idempotent corner containing
`i,j`. Each is therefore one of the four pairs `00,11,12,21`.
The realizable rank-three source data, after all label permutations and
opposites, give 379 ordered six-entry `l/r` patterns.

An exhaustive join of the restrictions to vertex sets 012, 013, 023,
and 123 gives 27,256 ordered twelve-entry tuples, comprising 722 orbits.
Every target algebra must have one of these tuples. The join checks
agreement of both directed entries on each overlap. It enumerates exactly
the tuples whose four restrictions occur; it does not check simultaneous
algebra realization, compatible corner arrow data, or rank-four convexity.
See the [computation manifest](../../../results/g-fan-classification/rank-four-corner-data.md).

The arrow indicator `h_ij` does **not** restrict unchanged to corners:
paths through a removed vertex can become new corner arrows. The
[diamond counterexample](2026-09-06-070438-diamond-labelled-determination.md)
also shows that the global rank-three-style `d=(l,r,h)` cannot determine
a labelled convex rank-four fan.

## Canonical implications

There is a certified finite ray universe and a finite necessary generator
data list. A complete fan enumeration and algebraic realization criterion
are still missing. In particular, finiteness alone does not supply an
effective classification, and the 722 data classes are not 722 fan classes.
