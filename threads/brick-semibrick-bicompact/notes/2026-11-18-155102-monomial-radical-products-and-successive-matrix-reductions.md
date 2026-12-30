# Monomial radical products and successive matrix reductions

Date: 2026-11-18T15:51:02+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A=kQ/I be a finite-dimensional monomial algebra over an
algebraically closed field, with I admissible and J=rad A. If
dim J²≤2 and A is brick-infinite, it has infinitely many bricks of
one ordinary dimension vector stable at one integral weight.

More generally suppose J³=0. In a sign partition, consider each
nonzero length-two path from a negative to a positive projective
vertex. Exactly one arrow of the path has both ends on the same
side. If at most two different such same-side arrows occur in each
partition, the same stable brick assertion holds. There is also a
criterion for arbitrarily many such arrows using their active
indecomposable first-layer summands.

## The contribution of an individual same-side arrow

Write paths in categorical projective order. In an orthant the
first layer is the ordinary bipartite quiver of arrows from
negative to positive vertices. Integral coverage forces this
quiver to be Dynkin. Fix any compatible list of its distinct
indecomposables and let F be a sum on this list. The remaining
entries have their path basis in J². Since I is monomial, different
nonzero paths are linearly independent, even at the same pair of
vertices. Since J³=0, the radical changes of the two terms act by
translations on these entries.

For a positive-side arrow b:v→j, let a run over crossing arrows
iₐ→v with ba nonzero. Its path entries form the entire matrix space
Homₖ(⊕ₐ F_{iₐ},F_j). Changing the positive term along b adds u d,
where d:⊕ₐ F_{iₐ}→F_v is the joint incoming arrow of F and u:F_v→F_j
is arbitrary. The quotient is naturally Homₖ(ker d,F_j), by
restriction and linear extension. For a negative-side arrow a:i→v
instead take the crossing arrows b:v→j_b with ba nonzero. With
d:F_v→⊕_b F_{j_b} the joint outgoing arrow, the corresponding
quotient is Homₖ(F_i,coker d).

Each surviving path has exactly one internal same-side arrow, and
each arrow acts only on its own path entries. All these matrix
spaces are therefore independent summands of the fibre. The one
group Aut(F) acts through their natural endpoint functors, and
the matrix classification preserves direct sums.

If there are at most two nonzero matrix spaces on the list, the
[two-matrix theorem](2026-11-18-154711-two-independent-radical-corners-and-morphisms-on-dynkin-kernels.md)
applies. Its joint kernel and cokernel lemma also works for an
incoming joint kernel and an outgoing joint cokernel, as used here.
The only inputs in that proof are exactness of evaluation at each
vertex, a linear difference of source and target dimensions, and
maximal rank of the joint map on a rigid Dynkin representation.
The incoming and outgoing stars both consist of independent arrow
blocks in one unrestricted rectangular matrix. A vertex evaluation
is the kernel or cokernel for an empty group of arrows. Thus
integral coverage gives finite indecomposable presilting type in
each orthant satisfying the two-arrow hypothesis.

For dim J²≤2, the [two-corner theorem](2026-11-18-154711-two-independent-radical-corners-and-morphisms-on-dynkin-kernels.md#consequence-at-radical-square-of-dimension-two)
already covers all supports except two off-diagonal lines sharing
an endpoint. In that case J³=0, and the two-dimensional monomial
path space supplies exactly two nonzero paths of length two. There
are at most two internal same-side arrows in every partition.
Equivalently, the [coupled translation test](2026-11-18-154919-two-radical-square-lines-with-a-common-projective-source.md)
would require nonzero products through distinct intermediate
vertices spanning one and the same line. Such paths are independent
in a monomial presentation. The stable-family conclusion follows
from the [missing integral vector theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## Ordering several independent matrices

Here is a more general finiteness criterion on a compatible list.
Write its original indecomposables as Fₐ. The parameter space is a
direct sum of unrestricted matrices Homₖ(PᵣF,DᵣF) on additive
functors, with the ordinary simultaneous Aut(F)-action. Assume each
End(Fₐ)=k. Suppose every multiplicity vector on the original list
has an open orbit. Omit matrices with identically zero parameter
space. For each r, mark its original labels where Pᵣ or Dᵣ is
nonzero. These are disjoint source and target sets with respective
values lines, by the one- and two-label orbit tests on the projection
to matrix r.

Suppose the matrices can be ordered so that at every cut in this
order at most one original label is marked both before and after
the cut. Then only finitely many indecomposable objects occur in
the open orbits. Independent groups of matrices having disjoint
marked label sets can also be treated separately. This allows
arbitrarily many matrices, for example a chain where consecutive
matrices share single distinct labels or a family all meeting at
one label.

For an original label v write M_v(F) for its multiplicity space.
On morphisms use their diagonal (v,v) block. This is an additive
functor: a composite through a distinct original indecomposable is
radical and hence zero in End(F_v)=k. After retaining an initial
segment of matrices, restrict attention to indecomposables occurring
in open orbits of this segment. We prove inductively that there are
finitely many, and that their endomorphisms act by scalars on M_v
at the one shared label v of the cut, whenever it exists.

At the empty segment the assertions follow from the original list.
In every initial segment an indecomposable is supported entirely on
the marked labels of the segment, or is a single unmarked original
label. Indeed unmarked copies split off with all matrices zero on
them. Projection of a full open orbit gives an open orbit on each
segment. On a list of indecomposables from such a segment orbit,
all multiplicities again give open segment orbits: the tangent
map g↦(Dᵣ(g)Tᵣ−TᵣPᵣ(g))ᵣ separates into ordered summand blocks.
Its surjectivity is preserved under restriction and amplification
of these blocks. All stabilizers are open in the linear algebras
of commuting morphisms and hence smooth.

Add the next matrix. On any indecomposable supported on the old
marked labels, its two functors can only see v, and only on one
side of this matrix. Its value there is the fixed line at F_v
tensored with M_v. On morphisms between old supported objects the
action on this value is exactly the (v,v) block. The induction
hypothesis thus gives a scalar action on its value for each such
indecomposable. On a single unmarked original label the same
assertion holds directly. The fibre over the open segment orbit
is the full new matrix, with the segment stabilizer acting through
these two functors. If it is identically zero on the segment list,
all indecomposable types are inherited; at a newly marked boundary
label only the original object could have contained that label.
Otherwise coverage at each multiplicity on a segment
list now forces disjoint active labels and line values on the
new matrix. Its effective incidence actions are independent on
the two sides. The [bipartite poset criterion](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md#finite-type-of-the-remaining-matrix-problem)
gives finite type. An indecomposable on its active labels induces
an indecomposable prinjective module, since decompositions lift.
Its endomorphisms act by the same scalar on all of the active
incidence spaces: finite prinjective type has directed
Auslander–Reiten quiver, so a nonzero radical endomorphism cannot
occur there. [von Höhne and Simson, Theorem 1.2](https://doi.org/10.1006/jabr.1997.7261)

Let v′ be the shared label of the new cut, if it exists. If it was
already marked in the old segment then it equals v. If the new
matrix omits v, every old supported object containing v is inactive
for this matrix and hence splits off. If the matrix uses v, all old
objects containing v have its same active side, on which their
values are precisely their multiplicity spaces at v tensored with
the one fixed line. For an endomorphism of a new active
indecomposable, its matrix on the sum of these spaces is the
corresponding submatrix of its scalar incidence action. This is
the action on M_v, including the blocks between distinct old
indecomposable types containing v. Objects with zero M_v contribute
nothing. For a new indecomposable inactive at this step the induction
hypothesis still applies.

Finally, if v′ was newly marked, the only old indecomposable
containing it was the original F_{v′}. Its copies are active on
one side of the new matrix and their diagonal multiplicity block
is scalar by the same incidence action. No other old type contains
v′. This proves the scalar assertion at each cut and finishes the
induction. For groups with disjoint marked sets, actions between
different groups are zero on every endpoint functor and every
tuple splits by groups.

In particular a brick-infinite monomial algebra with radical cube
zero has a common-vector, common-weight stable family if, on each
compatible Dynkin list in every signed quiver, its same-side arrow
matrices split into disjoint groups, each having at most two members
or an order with the stated cut property. A non-Dynkin signed quiver
already supplies a missing vector.
