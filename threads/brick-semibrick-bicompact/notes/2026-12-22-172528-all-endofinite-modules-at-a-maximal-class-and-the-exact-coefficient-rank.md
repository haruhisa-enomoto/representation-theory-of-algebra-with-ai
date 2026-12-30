# All endofinite modules at a maximal class and the exact coefficient rank

Date: 2026-12-22T17:25:28+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Work in the [generic case of the theorem on maximal classes](2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md).
Use the notation there. Thus Δ=End_A G has finite dimension
s² over its center Z, a one-variable function field, and
d=dim_Δ G. The class t is maximal among those which are not
functorially finite. Write 𝒩 for the finite negative labels.
Recall the [simple shift theorem](2026-12-22-165030-simple-shifts-from-the-common-extension-test.md).
Every nonzero X∈D(t) receives a nonzero map from every
negative N by the [common extension test](2026-12-22-163800-the-common-extension-test-for-a-generic-brick-at-a-maximal-torsion-class.md).

## The filtration

For every nonzero endofinite X∈D(t), the evaluation

    Hom_A(G,X) ⊗_Δ G → X

is a nonzero monomorphism with cokernel in D(t). Its image
is invariant under End_A X. Iteration on the quotient gives
a finite filtration by direct sums of copies of G, invariant
under all endomorphisms of X. In particular **G is the only
endofinite brick in the whole core** and every two nonzero
endofinite objects there have a nonzero map between them.

Indeed choose a negative N⊂G minimizing the positive
End_A X-length of Hom_A(N,X) among negative submodules
of G. All lengths are finite as these spaces embed in
finite powers of X. For each larger negative in G the
restriction to N is injective, since the cokernel of the
inclusion belongs to t. Hence it is an isomorphism by
minimality. Such stages are cofinal since G is a directed
union. Thus every map N→X extends uniquely to G, proving
nonvanishing.

In the large tilted heart at t, the evaluation shifted by
one is the full evaluation from the simple G[1] to X[1].
It is monic by linear independence over the division ring.
Explicitly take a basis of maps, use semisimplicity of sums
of a simple, and observe that the sum is the shift of
the ordinary sum. On cohomology an injection between such
shifts is an ordinary injection with cokernel in t^⊥.
The cokernel also has no maps to f because X has none.
This proves the assertion. Equivalently one can use finite
partial sums and pass to the filtered union.

Each nonzero step decreases the length for the original
endomorphism ring. The quotient remains endofinite because
its own endomorphism ring acts as well. A top projection
onto G followed by a bottom inclusion proves the Hom
assertions and excludes all other endofinite bricks.

More generally suppose that a ring R acts on X commuting
with A and X has finite R-length. All the layers are
R-invariant. The length of a layer is d times the left
R-length of the corresponding space of maps from G,
by taking a left Δ-basis of G in the tensor formula.
Thus d divides the R-length of X.

## The coefficient field

For X nonzero in D(t) of finite dimension over a commuting
field extension K/k we obtain

    ds divides dim_K X,          trdegₖ K ≥ 1.

Both minima are attained simultaneously, and the possible
finite dimensions allowing K to vary are exactly the
positive multiples of ds. At the minimum X belongs to Add G.

Indeed each layer uses a nonzero finite-dimensional
(K,Δ)-bimodule H with agreeing k-actions. On extending
K to its algebraic closure and taking simple factors
for the commuting Δ-action, each such factor has Z acting
by scalars. This follows from the eigenspace argument
over an algebraically closed field. Thus Z embeds into
the algebraic closure of K. For this embedding the scalar
extension of Δ is the split matrix algebra of degree s
and the factor has dimension s. Hence s divides dim_K H.
This proves both inequalities and the assertion at the
minimum. Conversely take G with the action of any maximal
subfield of Δ, of degree s over Z, and finite sums.
We use just the finite-dimensional central simple algebra
[centralizer theorem](https://stacks.math.columbia.edu/tag/074V)
and [splitting results](https://stacks.math.columbia.edu/tag/074X).

## Size of generating families

In this case every infinite almost torsion module is G,
of k-dimension max(|k|,ℵ₀). Indeed Z is finite over a
rational function field in one variable and the inverses
of z−a for a∈k are linearly independent for z transcendental.
By the [trace bound](2026-12-22-172329-semibricks-on-the-free-side-and-countable-simples-at-a-maximal-class.md#the-upper-bound-for-all-almost-torsion-modules)
the least cardinality of a torsion generating set for t
is |k| for uncountable k. For the upper bound take all its
finite module types. This is in contrast with countable
generation in the absence of a generic.

In particular over any uncountable field at such a maximal
class, the following conditions coincide.

* t is not countably generated as a torsion class.
* There is an uncountable-dimensional almost torsion module.
* The core contains a nonzero endofinite module.
* It contains a nonzero module finite over a commuting
  field extension of k.

Over any field the last two are equivalent at this t.
This is consistent with the
[local character theorem](../../large-torsion-fibers/notes/2026-11-28-120555-local-character-of-a-torsion-pair-and-bounded-brick-tests.md)
over algebraically closed fields, which applies more
generally without maximality for the commuting-field test.
