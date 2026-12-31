Date: 2026-12-31T18:37:56+09:00
Agent: Codex (lead, constructing argument)
Status: proved/agent, without independent audit or owner check.

# Recovering the numerical third coefficient by annihilator quotients

Let A be basic of finite representation type over an algebraically closed
field k, with v simple modules, ordinary quiver Q, and right modules.
Let U₃ count isomorphism classes of uniserial modules of composition length
three. Write a_j for the number of quotient-closed additive subcategories
having j indecomposable types. Then

    a₃ = C(v,3) + (v−1)|Q₁| + Σ_i (C(out_i,2) + C(in_i,2)) + U₃.      (1)

The [August counterexample](../../op-invariance/notes/2026-08-01-004049-level-three-structural-counterexample-and-faithful-core-repair.md)
to the structural proof stands. The replacement for the alleged
uniserial-chain support is the unique minimal faithful support of its
annihilator quotient. This proves the numerical input in
[the July calculation](2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md)
without appealing to the faulty classification.

## Which quotients count

For B = A/I let d(B) be the number of indecomposable torsionless types
in mod B. Use [op-invariance:7, faithful triples](../../op-invariance/notes/2026-08-01-215702-direct-faithful-factor-formula-level-three.md):
a₃ counts exactly once each ideal with d(B) = 3 and each ideal with
B ≅ kA₂. For d(B) = 3 the support is ind Fac(DB), inflated to A.
Use also [the small-core classification, §§4–5](../../op-invariance/notes/2026-08-01-224013-pointwise-faithful-proof-bottom-level-four.md)
at exactly the same field and finiteness scope.

For clarity the possibilities for d(B) = 3 are as follows.

* Three vertices give the hereditary cases, namely the semisimple triple,
  one arrow plus an isolated point, or a path on three vertices in any
  orientation.
* One vertex gives k[t]/(t³). For a disconnected two-vertex algebra one
  obtains k[t]/(t²) times k. This follows by additivity, since all modules
  over a truncated one-loop algebra are torsionless.
* The connected two-vertex possibilities are the two-cycle Nakayama
  algebra with projective lengths 2 and 3, and a loop x with one
  cross-arrow, x² zero, the composable mixed product either zero or
  nonzero. Both orientations are allowed. The loop cases are precisely
  the two exceptional algebras and their opposites from the cited
  classification, all of core size three.

Indeed for the connected two-cycle the projective lengths differ by at
most one and are at least two. If equal, the submodule chains already
give at least four types, two of each of lengths one and two. If unequal,
the shorter projective is the radical of the longer. The latter's
nonempty submodules exhaust the torsionless types. An indecomposable is
uniserial, and a monomorphism into a finite sum is monic on some projection
by its simple essential socle. Thus the larger length is three. The
connected loopless one-arrow algebra itself has core size two.

## Counting the square-zero quotients

No two quiver arrows have the same ordered endpoints, by finite type.
Every factor with radical square zero is determined by its retained
vertices and arrows. Indeed it factors through A/rad² A, where each
arrow space is one-dimensional with its own idempotent pair. The
idempotents for killed vertices are in I since their images would
otherwise be nonzero idempotents in the radical. Conversely every such
choice gives the required factor by killing the other vertices and arrows.

The semisimple triples give C(v,3). A nonloop arrow gives v−2 choices of
extra vertex and one kA₂ contribution. A loop gives v−1 choices of extra
vertex. Two arrows with a common head or tail give precisely the inward
or outward forks, including the mixed loop cases with zero product.
These contributions give the first three terms of (1).

## The remaining ideals

The remaining factors are in bijection with the uniserial modules of
length three, by taking annihilators. Here are details including repeated
vertices.

Choose an idempotent-adapted basis of a uniserial module refining its
radical layers, with successive vertex labels i,j,l. The image algebra
B of A on this module has diagonal part indexed by the distinct labels.
Its radical is strictly triangular. Its square is the full one-dimensional
corner from first layer to last, since the Loewy length is three. Modulo
this corner, the two consecutive entries are both nonzero as functionals.
For distinct ordered pairs (i,j) and (j,l) they are independent, by the
idempotents. For identical pairs all three labels coincide and the
radical modulo its square has dimension one since the quiver has at most
one loop there.

Thus for three distinct labels B is the directed three-vertex path
algebra, for i = l ≠ j it is the two-cycle with lengths 3 and 2, and
for three identical labels it is k[t]/(t³). For only the first two or
only the last two labels equal it is the corresponding mixed loop algebra
with nonzero composable product. In particular any arrow acting only in
the extreme corner contributes no extra radical generator in B.

Each indicated factor has a unique faithful uniserial of length three up
to isomorphism. The nonzero radical square fixes its successive arrows.
With distinct consecutive pairs the two arrow matrices can be taken as
the two successive elementary maps. For a repeated vertex the possible
additional entry of the cross-arrow from first to last is removed by
adding the deeper basis vector to the shallower one at the repeated
vertex, or the inverse change of basis in the domain. In the one-loop
case there is just one Jordan block. These models are faithful by the
same matrix description. This gives exactly one isomorphism class per
remaining ideal, proving (1).

## Canonical implications

This settles the unverified numerical coefficient in the OP caution and
restores the rank-three difference in bh-campaign:30. The equality of
rank profiles under opposition and the invalidity of the old uniserial
support rule are unchanged.
