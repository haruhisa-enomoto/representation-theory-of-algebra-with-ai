# A computation as a wide subcategory and as binary Ext dimensions

Date: 2026-12-24T14:11:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the counter representation](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#2-counters-as-finite-dimensional-representations).
There are two ways to see the steps of a run inside a
finite-dimensional algebra. One can recover the whole quiver
of configurations and its paths from an extension-closed
subcategory, or use Ext to a **single fixed small target**
to detect which times visit a chosen control state.

## 1. A wide subcategory

Allow a finite list of transitions out of any one control
state, with conditions as in the counter construction, and
take the sum of their operations T. Thus the step graph Q
has a vertex for every configuration x and one arrow x→y
for each applicable transition with that input and output,
counted with multiplicity. Write V_x for the simple object
at x over the finitely presented algebra B from that proof.
By construction T V_x is the sum of the V_y indexed by the
arrows out of x, including the option of an empty sum.

Use the three-simple version of [the one-syzygy construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#6-one-step-of-minimal-syzygy),
with radical fifth power zero. On the resulting ordinary algebra
A there is a wide subcategory 𝒲 equivalent to

    finite-dimensional representations of Q with every
    composition of two arrows zero.

Here wide means full, closed under kernels, cokernels and
extensions. The simple object at x is M_x=M(V_x). The natural
maps on Extⁿ from 𝒲 to A-mod between these simples are
injective for all n. More precisely, the path basis in the
source goes to a basis of a direct summand of the vector
space in the target, isomorphic to Hom_B(TⁿV_x,V_y).
The projective dimension of M_x in 𝒲 is the supremum of
path lengths starting there. Its ambient pd equals that
number plus three when the number is positive, and equals
two at length zero. All of this applies to arbitrary
counter programs, including programs with cycles.

**Proof.** The ordinary algebra is A=Γ ⋉ I. On Γ take
the full subcategory of the graph modules N((V,0)) for
finite B-modules V. It is abelian semisimple and its
inclusion is exact, by full faithfulness and the finite
representation theorem for B. All extensions in Γ-mod
between these objects split by [the graph calculation](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#5-the-graph-subcategory-and-the-extra-ext¹).
Thus the inverse image under restriction to Γ is wide.
An I-action on the graph module is just a map

    d:TV→V      with      d T(d)=0,

since I ⊗_Γ N((V,0))≃N((TV,0)) naturally. Written in
multiplicity spaces, this is exactly the asserted description.
The projective cover of the simple at x in this category
has one radical copy of the simple at y per arrow x→y.
It is finite since Q is locally finite on outgoing arrows.
This proves the path and internal pd formulas. The ambient
pd follows from the one-syzygy construction, since Tⁿ counts
paths.

For the assertion about Yoneda products put
P_V=N((V,0)), a Γ-module. The projective cover in 𝒲 of
M(V) is A⊗_Γ P_V and its kernel is the inflation M(TV).
It suffices to track under reduction to Γ the n-fold
Yoneda product of those exact sequences. We give the details
to avoid confusing a summand in the dimension formula with
the image of the Yoneda map.

Use homological notation for resolutions, so [1] moves a
module to homological degree one. The middle terms of the
sequences are projective inside 𝒲. To compute their
connecting maps in A-mod we use the following resolution.
The relative bar resolution for M(V), after derived reduction
to Γ, is the direct sum of the complexes

    (I ⊗ᴸ_Γ −)^j P_V [j],                       j≥0.

One can use a nonnegative projective bimodule replacement of
I in the split square-zero algebra and a projective resolution
of P_V. The differential between adjacent lengths before
reduction is multiplication by the first ideal factor. After
reduction it vanishes. This gives the displayed sum, with
finitely many terms per homological degree. Its j-th unshifted
summand has H₀ equal to P_{T^j V} by ordinary tensor.

The connecting map in degree one is represented by the
projection in bar length one to the ordinary quotient
I ⊗_Γ P_V=P_{TV}. Indeed lift the augmentation to the
middle term A⊗_Γ P_V on length zero using its ordinary
augmentation, and set it zero on higher terms. The defect
of being a chain map is multiplication by the ideal into
the kernel on length one. Equivalently the connecting map
is the bar tail quotient, dropping length zero, followed
by I ⊗ᴸ_Γ P_V→P_{TV} on the **last** factor. To see the
second description, the quotient resolution has exactly
the differential of the bar resolution on I ⊗ᴸ_Γ P_V
shifted by one, with the usual choice of signs. Its map
to the inflation in degree one is the projection just
calculated. Compose n such maps and then a map to M(W)[n].
On bar length n, after reduction, the resulting map on H₀
of the unshifted term is precisely the given B-map
TⁿV→W, read on graph modules, up to the common sign of
the shifts. This proves injectivity. In the bar computation
of Ext the length n term in degree n is exactly this Hom
space by connectivity and full faithfulness. Shorter terms
may contribute other classes. This completes the proof.

## 2. One target detects chosen configurations

Return to a deterministic program. For any subset of control
states, mark all configurations having a state in that subset.
One can also require specified counters to equal specified
fixed values, or use any finite union of these conditions.
Let δ_j(x) be 1 if step j starting at x is marked, and 0
otherwise, including times strictly after halt. Put δ_{−1}=0.

In the construction with **three** simples above, or the
[two-simple version](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#4-two-vertices),
one can take a fixed target Y such that

    dim Extⁿ_A(M_x,Y) = δ_n(x) + δ_{n−1}(x)             (n≥0).           (1)

The target can have dimension **two** in the three-simple
case and **three** in the two-simple case. It is absolutely
indecomposable in either case. With finitely many prescribed
sets of marks, one uses the same A with one such target for
each set.

**Proof.** In B one has an idempotent g acting with rank
one on the marked simples and zero on the others. In each
control component take the product of the c root projections,
one per counter. To restrict a counter to a given value n,
multiply by the central idempotent of that length. It is
given by the n-th iterate of the fully faithful insertion
on the origin, or directly by natural projection to the
vector-space factor at step n on all modules. It has a
finite expression by iterating the following construction
n times from the central origin idempotent. For a central
projector z take its image σ(z) in the state corner, and
extend that projector to the whole complementary factor by
∑ a_i σ(z) b_i, using 1−r=∑ a_i f b_i as in the counter
construction. Indeed on the induced module Λf ⊗_{fΛf} X
this acts by the projector on X in the tensor product, and
it kills the origin. Finite unions of
the conditions use unions of commuting central projections
before multiplying by the root projections.

In the presentation on B×B include x_h=(g,0) as a named
letter with its defining equation. Take the right Γ-module
D with one-dimensional spaces at 1 and 0, zero at 2,
and arrows a₀,a_h acting from 1 to 0 by 1,−1 respectively.
Other arrows act by zero. Use this as a right module on
the three-vertex base. On the two-vertex base take D⊗_Γ U
using [the bimodule for identifying the vertices](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#2-tests-by-simple-summands).
In either case inflate over the ideal, and let Y be the
vector-space dual. The three-vertex D is a brick. In the
two-vertex version the spaces at 0,1 have dimensions 1,2,
with a₀ projection onto the first coordinate, a_h its
negative and b₀ inclusion of the second coordinate.
An endomorphism on the latter space is triangular with
equal diagonal entries, proving absolute indecomposability.

To compute (1) tensor on the right-module side with the
minimal resolution of M_x. All maps between its columns
disappear because the ideal acts by zero. On a graph
resolution of type 0 with input V the result up to
identity disks is

    V ──1−g──→ V

in degrees 1 and 0. This is immediate from the arrow row,
and on the two-vertex base the extra terms are the identity
disks of the identification calculation. On a resolution of
type 1 the same arrow is the identity since x_h acts by zero.
The homologies of the type 0 column in both degrees thus
have dimension rank(g on V). Column j has V=T^j V_x in
shift j on this part. This proves (1) by duality.

If one wants a fixed simple target instead, add a single sink
with that inflated right module as the row. For the inflation
of M_x supported at the old vertices the dimensions of Ext
into the new simple projective are shifted up one and zero
in degree zero, by [the sink calculation](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#3-what-happens-at-the-sink).
The radical bounds stay unchanged since the row uses at most
three layers.


## 3. Decision consequences at quadratic growth

One fixed two-counter program may simulate programs which
print arbitrarily many times. Use the [universal simulation](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#3-a-fixed-program-and-two-registers),
reserving a special control state for the signaling step of
each print. This can be done literally in the last simulation:
after a simulated instruction that prints, pass through a
single marked state with an unconditional jump followed by
several unmarked steps, before resuming in a fixed dispatcher.
The return data are stored on the simulated tape. Require
at least one unmarked initial step. Ensure unboundedly
increasing gaps if infinitely many prints occur, by also
counting the number of prints on the simulated tape and
waiting at least that many steps before the next print.
After termination of the simulated program enter an
unmarked infinite loop. Use separate inputs to the same
interpreter for this family and for the halting runs of
the preceding note if desired. It is still a two-counter
program with the estimate (1) there.

Take M_x at those starting configurations and Y for just
that one state. All the M_x in this paragraph have **infinite
pd**, all syzygy sizes are at most C(n+1)² dim M_x, and the
Ext dimensions in (1) belong to {0,1}. With prime-field data,
remaining true after extension of scalars, the following
decision complexities hold on this computable list.

* Vanishing in all degrees is Π⁰₁-complete. A print can
  signal the first halt of a given simulation.
* Eventual vanishing is Σ⁰₂-complete. So is rationality of
  the series of Ext dimensions. The latter conclusion applies
  either over ℚ or after reading the dimensions as coefficients
  in any fixed field.
* In particular the existence of infinitely many nonzero
  degrees is Π⁰₂-complete, with arbitrarily long intervening
  gaps forced whenever the answer is positive.

For the second assertion, given a computable predicate
P(x,i,j), at stage s find the least i≤s passing all tests
with j≤s, or s+1 if none passes. Print when this value
changes. It stabilizes exactly when some i passes every
test. Thus every predicate ∃i ∀j P(x,i,j) reduces to
finite printing. The upper bounds for the vanishing problems
are immediate from computation of the finite degrees.
The pairs of adjacent ones in (1) have gaps tending to
infinity in the infinite case. A rational series satisfies
a linear recurrence of fixed order from some point onward,
so any sufficiently long gap there forces all subsequent
coefficients to be zero. In the other direction a finite
series is polynomial. This proves the rationality assertion
on the list, without a decidability assumption on the field.

These conclusions do not require big Ext groups, increasing
the number of vertices, or varying the second argument. In
the three-simple version one can take a family of pairwise
Hom-orthogonal bricks with zero first self-extension as the
varying first arguments and a single two-dimensional brick
as second argument.
