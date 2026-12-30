# Multiplicative middle convolution supplies the same quiver input in positive characteristic

Date: 2026-12-25T11:10:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## Result

Let Q be a finite connected acyclic non-Dynkin quiver, p any
source, and k a field with a unit s of infinite multiplicative
order. The multiplicative preprojective equations for Q, with
one central parameter per vertex, give the input to the
[missing-predecessor theorem](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md). The seed is
the source simple, with parameter 1 at p and s elsewhere.
The forward operation is a Coxeter word of middle convolutions.
This gives an ordinary finite-dimensional k-algebra with an
injective simple of dimension one and infinite grade. Thus the
quiver criterion of [the additive construction](2026-12-25-110518-the-coxeter-functor-of-any-non-dynkin-quiver-gives-a-missing-predecessor.md)
extends to all the fields in [the central parameter criterion](2026-12-25-002342-the-field-obstruction-for-finitely-many-central-parameters.md), using the same graph
without changing its arrow multiplicities.

The ordinary operation and parameter change are from
[Crawley-Boevey and Shaw, Multiplicative preprojective algebras,
middle convolution and the Deligne–Simpson problem](https://arxiv.org/abs/math/0404186v2),
local source `references/items/arxiv/math-0404186v2/source/arxiv-source.tex`,
lines 381–410 and 1078–1349. We give a proof by Schur complements
that works also with chosen homotopies for the equations. We
use that enhanced diagram category, without assuming the ordinary
multiplicative preprojective algebra computes its derived maps.

## 1. The diagram

Take complexes over S=k[q_j : j∈Q₀] and require all q_j to
act invertibly. Equivalently use the derived category over
the Laurent polynomial ring, by flat central localization.
Use the doubled quiver. For an arrow a:Y→X of Q with reverse
b:X→Y attach the factors

    1+ab at X,             (1+ba)⁻¹ at Y.

Require invertibility. Fix an order of the factors at each
vertex, with positive factors first. Require their product
to equal q_j times the identity there, with a specified path
between those two maps. Equivalently clear the inverses on
the right in reverse order and keep the path for the cleared
equation. This is input for the [finite directed diagram theorem](2026-12-25-110848-finite-directed-models-for-diagrams-with-central-parameters-and-equations.md),
since composing with an equivalence identifies the two path
spaces. All constructions use enhanced complexes, so equality
in matrix manipulations below is implemented by natural
homotopies. In particular one can use ordered Gaussian elimination
on finite sums whenever the specified pivots are invertible.

To reflect at i, first orient each incident edge towards i,
keeping the factors in place. Reversing a chosen arrow a with
reverse b takes b as forward arrow and −a(1+ba)⁻¹ as reverse.
This inverts the two unsigned factors, preserving the signed
ones at each end. The change is reversible: with b fixed the
operation a↦−a(1+ba)⁻¹ is its own inverse. The identities
follow from (1+ab)a=a(1+ba). Thus it gives an equivalence on
the diagrams, transporting paths via the identifications of
their endpoints. At intermediate orientations use the signed
products in the fixed order, even if the signs are interspersed.

## 2. A matrix whose leading pivots are the neighbor factors

Write X for the object at i, Y=⊕ Y_j for its neighbors with
one summand per incident edge in factor order, a_j:Y_j→X
and b_j:X→Y_j. Put q=q_i. Set

    l_j = ∏_{h<j} (1+a_h b_h),       A=(b_j)ᵗ,       B=(l_j a_j)_j.

The product at i telescopes to 1+BA. The change from a_j to
the j-th component B_j is triangular with inverse
a_j=l_j⁻¹ B_j. Indeed l_j=1+∑_{h<j} B_h b_h.
The leading principal blocks of

    D = 1_Y + AB

are invertible. In fact for the prefix <j the block is
1+A_{<j} B_{<j} with inverse 1−A_{<j} l_j⁻¹ B_{<j}.
Its Schur complement at the next diagonal slot is

    1 + b_j B_j − b_j B_{<j}(1+A_{<j} B_{<j})⁻¹ A_{<j} B_j
      = 1 + b_j l_j⁻¹ B_j = 1 + b_j a_j.

Conversely invertibility of all leading principal blocks
allows every step of triangular recovery: 1+UV is invertible
iff 1+VU is, by the same inverse identity. These are precisely
the open conditions on these arrows. The factors contributed
at the neighbors are the inverses of the successive pivots.
This description works for several copies of one neighbor.

## 3. Reflecting a splitting

Require q−1 invertible on all vertex complexes. Change the
parameters by the involutive Laurent substitution

    q′_i=q⁻¹,                q′_v=q_v q^{A_{iv}}     (v≠i),

where A_{iv} here denotes the edge multiplicity. This acts on
the common coefficient ring, transporting all complexes by the
corresponding change of scalars.

The equation at i with its path is the data of

    X ─A→ Y ─r→ X,             r=(q−1)⁻¹B,            rA ≃ 1_X.

Replace the summand X by the complementary summand K. If
I:K→Y and P:Y→K denote its inclusion and projection, take

    A′=I,                      B′=(q⁻¹−1)P.

There is a given path B′A′≃(q⁻¹−1)1_K. Also

    D′ = 1 + A′B′ ≃ 1 + (q⁻¹−1)(1−Ar) = q⁻¹ D.                       (1)

Scaling all blocks by q⁻¹ scales all successive pivots by
q⁻¹. Thus the new arrows are defined by §2 and each affected
neighbor factor gets multiplied by q. These are central
multipliers, so exactly the new equations result at the
neighbors. Reorient back after the step.

Here is why this verifies the enhanced comparison. Temporarily
omit the paths of the equations away from i. For fixed Y the
category of the displayed retractions with **chosen path**
is equivalent to the category of decompositions Y≃X⊕K with
the summands labelled (allow Y to vary for maps). To recover
a decomposition take K=fib(r), and [A,I]:X⊕K→Y. The path
rA≃1 and the fibre nullhomotopy make it a map over X, invertible
since it is invertible on base and fibre. Conversely take the
first inclusion and projection of the decomposition. The two
comparisons including the paths are natural by the universal
property of the fibre: the projection in the recovered coordinates
comes with precisely the original path on A. Equivalently,
specifying a section of r in the slice over X includes that very
path. This argument applies also in every diagram category of
complexes. Exchanging the summands is an equivalence, and the
leading-block opens correspond by (1).

For the omitted paths, (1) and the pivot identities identify
the two endpoints after multiplying both by the same unit.
Composition with that unit and transport along these natural
identifications are equivalences on path data. More formally
the category adding a path is the relative homotopy equalizer
of the two endpoint evaluations on the underlying diagrams.
The equivalence just proved intertwines those evaluations up
to the indicated equivalences, so gives an equivalence of the
equalizers. This accounts for the relation homotopies and all
maps, including in negative or positive degrees. We never have
to deduce full faithfulness on derived maps from the ordinary
middle convolution theorem. The operations are k-linear and
preserve sums. On modules in degree zero the retraction is
split on actual modules, so the new dimension at i is the sum
of the neighboring dimensions minus the old dimension at i.

## 4. The orbit and the lost simple

Use the repeated sink order ending in p as in
[the additive proof, §1](2026-12-25-110518-the-coxeter-functor-of-any-non-dynkin-quiver-gives-a-missing-predecessor.md#1-a-numerical-fact-about-ordinary-reflection).
With the same vectors β_a there, the a-th tested unit minus
one is

    q^{β_a} − 1,                q^β = ∏ q_j^{β_j}.

Indeed the parameter substitution is dual to the integral
simple reflection on exponents. For one turn impose these
invertibility conditions in addition to the diagram opens of
§1. The second chart imposes their counterparts for the reversed
word. The step equivalences identify the charts, since inversion
of an already invertible q changes q−1 by a unit. By the finite
diagram theorem the conditions are perfect tests, using cleared
monomials if necessary.

Place k at p and zero elsewhere, with all arrows zero, q_p=1
and q_j=s for j≠p. The tested scalars for the infinite word are

    s^{∑_{j≠p} (β_a)_j} − 1.

Every exponent here is a strictly positive integer by the
ordinary quiver argument, independently of the characteristic.
Thus all steps exist. Each gives another finite module, and
none is zero by equivalence. Full turns give the required ray.

The reverse word starts with p, so the second chart requires
q_p−1 invertible. Require just the layer links and zero vertices
away from p to specify the subcategory containing the seed.
On it q_p−1 acts by zero on cohomology by the cleared equation
at p. Hence central localization at q_p−1 kills it, and the
second localization factors through that localization. This
argument uses all objects in the subcategory, not just simples.
One vertex reads a line at the seed, and the
[missing-predecessor theorem](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#1-a-criterion-for-moving-representations)
applies. This last passage still uses the general finite lift
and ordinary realization.
