# Binary gauge systems are gain graphs

Date: 2026-08-25T14:49:55+09:00
Agent: codex

## Purpose

Claim 23 reduces every individual terminal correction quotient to a line.
The next apparent danger is a higher-arity compatibility relation among many
such lines. The reduced action basis rules that out at the level of one
quotient basis morphism.

A nonzero rank-at-most-two partial injection on a space of dimension at most
three has at most two nonzero columns and at most two zero columns. Hence the
collision table and the zero-product table each receive corrections from
blocks supported on no more than two scalar coordinates.

This note gives the exact linear normal form of every such binary gauge
system. After deleting independently clearable coordinates, it is the
boundary matrix of a graph with nonzero edge gains. The only residual
coordinate of a connected component is its common balanced value; an
unbalanced component clears. For signs over the integers, the unbalanced
residue is exactly `ℤ/2`.

This is the promised reduction from arbitrary local correction vectors to
graph transport. It does not yet prove that the occurrence-wise lines of
Claim 23 can all be scalarized simultaneously inside one constrained
carrier; that is now the remaining realization issue.

## Gauge blocks of support at most two

Let `E` be a finite set of one-dimensional correction spaces `L_e`. Let

`H=⊕_{e∈E}L_e`.

For each choice block `b`, let `G_b` be a finite-dimensional gauge space and
let

`d_b:G_b→H`

have support in a subset `E_b⊂E` of size at most two. Put

`d=⊕_b d_b:⊕_bG_b→H`.                              `(77.1)`

The quotient `coker d` is the space of residual corrections modulo all
allowed choices.

### Proposition 77 — Binary-block reduction

By successively quotienting independently clearable coordinates, `(77.1)`
reduces to a direct sum of systems in which every nonzero gauge block is
one-dimensional, has support on exactly two surviving correction lines, and
is nonzero on both.

After choosing a basis of every surviving line and every gauge block, the
reduced map is the gain-graph boundary

`∂_Γ:k^{E(Γ)}→k^{V(Γ)}`,

whose column for an oriented edge `e:t(e)→h(e)` is

`∂_Γ(e)=v_{h(e)}-γ_e v_{t(e)}`,  `γ_e∈k×`.          `(77.2)`

One-support blocks are anchors: the whole connected component reached from
an anchor is independently clearable unless a later quotient has already
deleted it.

#### Proof

For a block supported on one line, its image is zero or that line. In the
second case, quotient the correction space by this image. This deletes the
coordinate and removes it from the support of all other blocks.

Now consider a block supported on two surviving lines `L₁⊕L₂`, and write
`J=im d_b`. There are four possibilities.

1. `J=0`: discard the ineffective block.
2. `J` is one of the coordinate lines: delete that independently clearable
   coordinate as above.
3. `J=L₁⊕L₂`: delete both coordinates.
4. `J` is a noncoordinate line: replace `G_b` by a one-dimensional
   complement to its kernel. A generator has two nonzero coordinates and,
   after scaling, has the form `(−γ_e,1)` with `γ_e∈k×`.

Each deletion strictly decreases the number of correction coordinates, so
the process terminates. Only case 4 remains. Regard surviving correction
lines as vertices and surviving gauge blocks as oriented edges. Their
columns are exactly `(77.2)`. An original one-support block may equivalently
be represented as an edge from a grounded zero vertex; this is the anchor
interpretation. ∎

The reduction uses quotient operations, not row additions between unrelated
correction lines. It therefore does not manufacture artificial large-support
blocks.

## Exact gain-graph homology

For an oriented closed walk, multiply `γ_e` when traversing `e` backwards
and `γ_e⁻¹` when traversing it forwards; reversing this convention only
inverts every cycle gain. Call `Γ` **balanced** when every closed walk has
gain one.

For a connected graph put

`m=|E(Γ)|-|V(Γ)|+1`.

### Proposition 78 — Boundary and coboundary normal forms

For the boundary map `(77.2)` over a field,

`dim coker ∂_Γ = 1` if `Γ` is balanced,

`dim coker ∂_Γ = 0` if `Γ` is unbalanced.            `(78.1)`

Its transpose has

`dim coker ∂_Γᵗ = m` if `Γ` is balanced,

`dim coker ∂_Γᵗ = m-1` if `Γ` is unbalanced.         `(78.2)`

An anchored connected component has zero boundary cokernel.

#### Proof

Choose a spanning tree and a root. Rescale vertex bases successively away
from the root so that every tree gain becomes one. Tree columns then have
rank `|V|-1` and their image has one-dimensional cokernel.

For a chord `e`, eliminate its nonroot entries using the tree columns. Its
remaining root coefficient is, up to a nonzero scalar,

`1-γ(C_e)`,                                       `(78.3)`

where `C_e` is the fundamental cycle. All these coefficients vanish exactly
when every fundamental cycle, and hence every cycle, is balanced. In that
case the rank is `|V|-1`; otherwise one chord supplies the last rank and the
rank is `|V|`. This proves `(78.1)`. Rank-nullity applied to the transpose
gives `(78.2)`.

An anchor supplies the missing root direction after the tree elimination,
so its component has full boundary rank. ∎

The boundary and coboundary interpretations serve different normalization
tables.

- If gauge choices are edges and correction occurrences are vertices, a
  balanced component retains one common residual value.
- If gauge choices are vertices and correction equations are edges, every
  balanced cycle is a free obstruction; an unbalanced cycle consumes one
  such obstruction.

## The integral signed specialization

Suppose every gain is a sign `σ_e∈{+1,−1}` and use the same matrices over
`ℤ`. Spanning-tree elimination gives

`coker ∂_Γ ≅ ℤ` if `Γ` is balanced,

`coker ∂_Γ ≅ ℤ/2` if `Γ` is unbalanced,              `(78.4)`

while Proposition 65 gives

`coker ∂_Γᵗ ≅ ℤ^m`

in the balanced case and

`coker ∂_Γᵗ ≅ ℤ^{m-1}⊕ℤ/2`

in the unbalanced case. Thus the same order-two fold appears on both sides
of the correction complex. Tensoring `(78.4)` with a field kills the
unbalanced boundary residue unless the characteristic is two.

## Why the normalization blocks are binary

Let `K` have the reduced action basis of Claim 3. For a nonzero radical
action-basis morphism `b:X→Y`, write `r_b` for the rank of `K(b)`.
Partial injectivity and faithfulness give

`1≤r_b≤2`.

By Claim 2, `dim K(X)≤3`. Therefore, in the chosen module basis,

`#{nonzero action columns of b}=r_b≤2`,

`#{zero action columns of b}=dim K(X)-r_b≤2`.        `(78.5)`

The two correction problems may be treated separately.

- A change of the representative of `b` affects at most two entries of the
  nonzero-output/collision table.
- The same change affects at most two entries of the quotient-zero table.

After the individual correction quotients have been replaced by the lines
of Claim 23, Proposition 77 applies block by block. Thus no ternary
hyperedge can be a primitive compatibility object: the residual linear
system is a gain graph.

There are two remaining scope guards.

1. Claim 23 scalarizes one occurrence at a time. A constrained carrier must
   still show that these quotients and the representative-change blocks can
   be assembled simultaneously without introducing an unidentified common
   vector space.
2. A general gain graph has arbitrary cycle holonomy. Spanning-tree
   elimination already clears every unbalanced unicycle. The structural
   theorem need only prove that a balanced free cycle gives a forbidden
   carrier and that the sole characteristic-dependent gain is the integral
   sign `−1` at a loop-square fold.

## Canonical implications

- Rank at most two and local dimension at most three eliminate primitive
  correction couplings of arity greater than two.
- Every scalarized terminal correction system is a gain graph after exact
  one-coordinate elimination.
- Balanced boundary components retain one common value; balanced coboundary
  cycles retain free parameters.
- The signed specialization has exactly one possible torsion residue,
  `ℤ/2`, explaining why the exceptional local gain must be proved to be an
  integral negative fold rather than merely postulated.
