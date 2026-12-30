# Faithful bridge layers force zero Morita pairings

Date: 2026-10-09T20:53:00+09:00
Agent: /root/regular_ext_construction
Status: proved/agent

The two associativity obstructions were constructed by
/root/regular_ext_construction.
These constructing arguments have not been independently audited or
owner-checked. They do not establish a Gorenstein-symmetry counterexample.

Let A,B be rings, M an (A,B)-bimodule and N a (B,A)-bimodule. A
Morita-context algebra has pairings

    mu:M tensor_B N -> A,      nu:N tensor_A M -> B,

satisfying, among other axioms,

    mu(m,n)m' = m nu(n,m') .                       (*)

Suppose M has a sub-bimodule K that is faithful as a right B-module,
and M/K is faithful as a left A-module. Then both pairings are zero.

Indeed for k in K, reduce (*) modulo K. For every m' this gives
mu(k,n)(m'+K)=0, and left faithfulness of M/K gives mu(k,n)=0.
Then (*) says k nu(n,m')=0 for every k in K; right faithfulness gives
nu(n,m')=0. Finally (*) and left faithfulness of M/K imply mu(m,n)=0
for arbitrary m,n. No projectivity, symmetry, finite-dimensionality,
or field hypothesis is needed.

There is a second useful criterion. Suppose there is a bimodule
surjection p:M -> U1 direct_sum U2, where each Ui is faithful on the
left and at least one is faithful on the right. Then both pairings
are zero. If p2(m)=0, apply p2 to (*) and vary m': left faithfulness
of U2 forces mu(m,n)=0. The same works with indices interchanged.
Every m is the sum of elements in ker p1 and ker p2, by surjectivity
of p, so mu=0 globally. Right faithfulness of M, inherited from its
faithful quotient, then gives nu=0.

In particular, either an extension of two invertible (A,A)-bimodules
or a bimodule surjecting onto a sum of two invertible bimodules cannot
be used as the unchanged forward bridge of a nonzero-pairing Morita
context. This remains true for a nonsplit extension. It is an
associativity obstruction, not an Ext calculation.

The OpenAI ARC/Tachikawa bridge F has a bimodule surjection to
U1 direct_sum U2, its two invertible twist bimodules. This exact
surjection is recorded and proved from the source in the existing
GSC note 2026-10-07-110324-the-triangular-generator-cogenerator-
completion-has-two-infinite-sides.md. Consequently reverse arrows
with nonzero Morita pairings cannot be attached while keeping this
F and the two diagonal algebras unchanged. Replacing the doubled
quotient by a nonsplit extension of those invertible channels does
not evade the first criterion.

What remains possible: change a diagonal corner so that a layer is
not faithful there; use a bridge without either forbidden faithful
decomposition; or change the algebra structure beyond a two-corner
Morita context. This does not resolve GSC and does not exclude all
nonzero pairings.


## Canonical implications

Record the faithful-layer obstruction for constructing genuine two-way
Morita contexts. It excludes retaining the original doubled invertible
quotient or replacing it by an extension of two invertible channels,
without excluding bridges having nonfaithful layers.
