# Simple modules on all paths and finite Tor between opposite paths

Date: 2026-12-16T16:33:39+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional directed algebra, with
vertices in an order 1,…,n for which e_j A e_i=0 if j<i. Take a
matrix substitution F with strictly positive multiplicity matrix T₀
as in the [infinite predecessor algebra](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md).
Assume its full faithfulness and preservation of first extensions.
Use left modules unless a side is indicated. Use any field k. Put

    C=F A,       A_m=End_{right A}(C^{⊗m}),        E=colim_m A_m.

The inclusions of the scalar path matrices define D⊂E. Write W_{m,i}
for the space on the prefixes of length m ending at i. With
V_{ij}=k^{T₀(i,j)} on the edges i←j, appending edges gives

    W_{0,i}=k,           W_{m+1,j}=⊕_i W_{m,i}⊗V_{ij}.

The (j,i) block of A_m is Homₖ(W_{m,i},W_{m,j})⊗e_j A e_i.
To pass to the next stage substitute F on the entries. In particular
the scalar blocks Endₖ(W_{m,i}) repeat on identical continuations.

A left path x consists of labels i₀,i₁,… and a line k x_m in
V_{i_m i_{m+1}} at each step. A right path y consists of labels
j₀,j₁,… and lines k y_m of **covectors** in V_{j_m j_{m+1}}*.
Coordinate choices are ordinary edge paths. Tail equality on one
side means equality of all labels and lines after some index,
with no change of indexing.

**Theorem.**

* Each left path gives a simple E-module L(x), each right path
  a simple right module R(y). On either side they have endomorphism
  ring k. Their isomorphism classes are exactly the tail classes.
  These exhaust the simples containing the corresponding kind of
  simple path module over D. No completeness claim is made for
  other simples. All give infinite bricks on restriction to A.
* All the spaces

      Tor_h^E(R(y),L(x))                                               (1)

  are finite-dimensional, bounded uniformly in the two paths and
  in h. A necessary condition for a nonzero group is

      j_m − i_m ≥ h       for all sufficiently large m.                 (2)

  If the labels agree eventually, the tensor product is k precisely
  when y_m(x_m)≠0 eventually, and is zero otherwise. For h>0 all
  groups vanish in this case.
* For h=1 this computes Tor over **A** too. In the original
  five-level embedding two constant coordinate paths give nonzero
  first Tor, although on paths visiting the sink infinitely often
  on the left or the source infinitely often on the right all
  positive Tor groups in (1) vanish.

Thus there is a directed homological relation on the infinite
bricks. The pairing uses the **opposite** path module. Equivalently
one computes Ext into its k-dual, which need not be simple. This
distinction matters for the [large extension spaces between left
path modules](2026-12-16-131001-infinite-bricks-on-a-full-measure-set-of-backwards-itineraries.md).

## 1. Generators and the unique simple quotient

Choose representatives of the lines. Let S(x) be the left D-module
which is the union of W_{m,i_m} under u↦u⊗x_m. Each nonzero vector
generates the whole module, using the full matrix blocks at each
later stage. Set

    P(x)=E⊗_D S(x).

The maps at the finite stages admit the following column description.
Write U_m=⊕_i W_{m,i}⊗e_i A. The left A_m-module U_m e_{i_m}
is a projective column. Send a column to the next one by expanding
its entries and using x_m at the new input. Thus on a vector u⊗a
with a∈e_s A e_{i_m} the output is u tensored with the column
F(a)x_m, restricted to the indicated old input i_{m+1}. Denote this
map by f_m. It is linear relative to A_m→A_{m+1}. On scalar columns
it is the map defining S(x). The colimit of the columns is P(x),
as is seen either by induction at each finite stage or by the tensor
presentation with all finite relations taken at a common stage.
In particular P(x) is flat and cyclic. Flatness follows also by
induction from D, since all D-modules are flat. For the latter
fact, every finitely generated ideal is a summand by reduction to
a finite product of matrix algebras.

Call a column invisible if its scalar part is zero now and at every
later stage under the specified path. The scalar part at stage m
is just the vector in W_{m,i_m} obtained by taking entries in
e_{i_m} A e_{i_m}=k. The invisible columns form an A_m-submodule:
a radical column stays radical under multiplication at that stage.
They correspond by Morita equivalence to a submodule

    K_m(x) ⊂ (rad A)e_{i_m}.

Explicitly a∈A e_{i_m} is in K_m when each of its output components,
put at a single row, gives an invisible column. This condition is
independent of the chosen row. Matrix units separate the rows and
move any one to any other with the same output label. The transition
f_m takes invisible columns to invisible columns. Denote by N(x)
their union in the colimit, taking images if necessary.

A nonzero scalar part persists. Indeed the scalar rows repeat by
u↦u⊗x_m, and all the other rows expand into different prefix
summands. If a column ever has nonzero scalar part, a scalar matrix
at that stage extracts any prescribed scalar vector at the input
label, killing all other rows. Thus it generates S(x), and hence
P(x). This proves that N(x) is the unique maximal proper submodule
and contains every proper submodule. The simple quotient

    L(x)=P(x)/N(x)

contains S(x). In particular any simple E-module containing S(x)
over D is L(x), by adjunction. A useful presentation of L(x) is
by the finite columns corresponding to

    B_m(x)=A e_{i_m}/K_m(x).                                          (3)

The induced transitions are injective by the definition of
invisibility and persistence of the scalar part.

For the isomorphism assertion, take a nonzero map S(x)→L(x′)
over D. The image of the initial generator belongs to one of the
finite quotient columns for x′. Pass to a stage m where this image
has nonzero scalar part. At every stage s≥m it is fixed by a
projection in End(W_{s,i_s}) onto the line of the prefix of x,
since the generator has this property. Its scalar part at that
stage is therefore at label i_s, proving eventual label equality.
At stage m the projection also kills all nonscalar components
since they have other row labels. The image is now a scalar multiple
of the specified prefix. In later stages it is extended along x′.
It must stay on the prefix line of x, so the lines of the two paths
agree from m on. Conversely equal tails give the same colimit from
a common stage, up to choices of representatives. For x=x′ the
same calculation gives just the scalar endomorphisms. Induction
then proves the assertions for the E-simples. The entire construction
on rows, appending the prescribed covectors, gives R(y), with finite
right A-modules

    B'_m(y)= e_{j_m} A / K'_m(y),         K'_m(y)⊂e_{j_m} rad A.       (4)

The scalar path modules are infinite-dimensional by growth of the
matrix blocks. Full faithfulness on restriction from E to A holds
on both sides by the [ring epimorphism](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md).
This proves all the brick assertions. If x visits a sink infinitely
often, then at those stages only scalar columns exist, so
P(x)=L(x)=S(x) on restriction to D. The right version uses a source.

## 2. A finite-dimensional pairing

The two-sided bar construction over k commutes with the filtered
colimit of the rings together with the two module presentations.
At a common finite stage Morita equivalence gives

    Tor_h^E(R(y),L(x)) = colim_m Tor_h^A(B'_m(y),B_m(x)).              (5)

The maps on the right are the ones induced by substitution on the
rings and the row and column maps, using the equivalences at the two
stages. All vector spaces on the right have a uniform finite bound:
use (3), (4) and the normalized relative bar resolution over the
vertex fields. In degree h its h radical factors strictly increase
the vertex number, starting at some vertex ≥i_m and ending at some
vertex ≤j_m. This proves (2), including the eventual quantifier by
cofinality. A filtered colimit of vector spaces of bounded dimension
has the same bound, by representing any finite independent set at
one stage.

In degree zero the finite terms and transitions in (5) are

    e_j A e_i / (K'_m e_i + e_j K_m),            a ↦ y_m F(a) x_m,    (6)

where i=i_m, j=j_m and the indicated continuations are used.
This follows by multiplying row and column before taking their
outer quotients. For eventually equal labels this gives k with
transitions multiplication by y_m(x_m), proving the assertion about
the tensor product. If x visits the sink infinitely often, P(x)
is flat and equals L(x), and dually for right paths at the source.

In degree one the corresponding formula is

    (K'_m e_i ∩ e_j K_m) / K'_m K_m,             a ↦ y_m F(a) x_m.    (7)

Indeed take the projective column before (3) and its kernel.
Tensor the kernel with the quotient row, obtaining
e_j K_m / K'_m K_m. The kernel of the map from this tensor to the
tensor with the full column is the stated intersection quotient.
All maps here are natural for the stage change. For example a
product through the two invisible spaces expands into a sum of
products through the next invisible spaces by inserting all middle
matrix indices. One may also compute the connecting maps using
the bar resolutions for the short exact sequences of columns.

The epimorphism A→E has Tor₁^A(E,E)=0. Thus the comparison
R⊗ᴸ_A L→R⊗ᴸ_E L for any right and left E-modules is an isomorphism
in homological degrees zero and one. Indeed insert E⊗ᴸ_A E and
use its map to E whose fibre is in homological degrees ≥2, a bound
preserved on tensoring with modules. Consequently (7) computes
Tor₁ over A, and its dual computes Ext¹_A(L(x),Dₖ R(y)) for
Dₖ=Homₖ(−,k).

## 3. Two fixed paths in the original embedding

Use the [five levels and their paths](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3).
Let x stay at p, the source. Let y stay at c=1 on the line,
using at every step the common output coordinate b_L over old
label c. Use the path l:p→c with

    F(l)=l[b_L]+g[z],

where z is a different reserved output and g:p→t is a scalar unit
on old label t. As in the [rank calculation](2026-12-16-142120-the-substitution-is-an-irrational-rotation-with-split-orbits.md#5-a-rank-already-outside-the-relative-lattice),
both entries here have input label p. In expanding along x the
l entry persists, while the g entry disappears at the next step.
No scalar column ever occurs. Along y the b_L row has just l.
Hence l belongs to both invisible spaces in (7), and the transition
takes l to l.

We check nonvanishing modulo the product. In e_c A e_p the paths
through the structural units alone have their matrix-unit basis.
In addition there are the independent paths

    Y₁ A_{0,h}

using a variable step letter Y on an incoming common unit at line
vertex 0, with the input label specified on the unit. Indeed every
path to c from p reduces to a unit or such a path, by the unit
products, the zero rules for extra inputs and the rules on constants.
Independence can be checked on the presentation: the reduction on
these paths respects every relation in this corner. The only
overlap with reducing an earlier unit product is acting on an
extra or applying a constant to an incoming column. Both preserve
the unit product or give zero on both reductions. No length-two
or longer line law fits before c. In particular, with p as input
label the span of these displayed paths has a well-defined projection
from e_c A e_p.

The l above can be taken with nonzero projection there: it is
constructed as a column of a defined variable step letter on label
p in [Providing the paths](2026-12-12-gorenstein-symmetry-simplified-proof.md#providing-the-paths).
In contrast (rad A) K_m(x) has zero projection there. An intermediate
vertex strictly between p and c is o or line vertex 0. All paths
from p to either of these are units after reduction. A component
in K_m(x) must have zero coefficient on every such unit with input
label p, since they give independent scalar rows at the very next
step along x. Composition through either vertex cannot change that
input label in a nonzero product contributing to the projection.
This proves the assertion, and K'_m(y) K_m(x) is even contained in
(rad A) K_m(x).

Thus the same nonzero class survives forever in (7). Both paths
are constant, hence their tail classes are fixed under the one-step
shift. The pairing gives a nonzero extension over the original
finite-dimensional A into the dual of an infinite right brick.
It also shows that L(x) and R(y) are not flat over E. The directed
positive-degree pairing on the exceptional paths is invisible
over the ultramatricial subring alone.
