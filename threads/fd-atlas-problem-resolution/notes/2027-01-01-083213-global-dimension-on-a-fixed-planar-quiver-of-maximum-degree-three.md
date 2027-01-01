# Global dimension on a fixed planar quiver of maximum degree three

Date: 2027-01-01T08:32:13+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

For each n≥3 and each h≥3 there is a **single** finite
strongly connected quiver Q with the following properties.
There are no loops, no parallel arrows and no opposite pairs.
Its underlying graph is simple, planar, bipartite, of
maximum degree three and of girth at least h.

Every split basic finite-dimensional algebra B over a field
with n vertices and loopless quiver embeds, after adjoining
isolated vertices if needed, into an admissible quotient A
on Q, with

    det C_A=det C_B,          gl.dim B ≤ gl.dim A,
    gl.dim A ≤ gl.dim B + c(n,h)(1+log log(m+3))                    (1)

when gl.dim B is finite. Here m is the number of arrows
of B and logarithms are natural. In particular finite global
dimension is equivalent on the two sides, and dim A≥dim B.
If B is given by monomial relations so is the output.
The construction is effective from split bound quivers or
tables with split vertex data over a computable field.

In addition, for each fixed n we may keep the original n
vertices if we use instead the complete loopless quiver
with five arrows in each direction. In this version no
extra isolated vertices are needed.

For both fixed quivers the dimensions of monomial quotients
of global dimension at most d grow at least doubly
exponentially with d, for all sufficiently large d.
This is a lower bound on the size of the finite bounds
in the [monomial theorem](2026-12-31-212750-repetition-in-normal-paths-forces-long-projective-resolutions.md).
Neither fixed quiver has a finite supremum of its finite
global dimensions, so this does not decide the remaining
conditional implication in [FDA23-041](../status/FDA23-041.md).

## 1. Keeping both directions of the comparison

We use Qiyue Tang's construction in
[Solutions to four problems in algebra, Part IV](https://hexagonmath.org/2612.00452v1),
source Four_Problems_in_Algebra.tex, lines 3902–4289.
See also the [earlier source check](2026-12-05-144830-tang-endo-wildness-and-fixed-quiver.md#part-iv-unbounded-dimension-on-one-loopless-quiver).
Tang's theorem includes the embedding using five arrows
in every direction and the monomial assertion. We track
the reverse inequality, the determinant and a faster
choice of sizes. We then use the single-arrow extension
there to control the underlying graph.

All elementary inclusions D⊂E in the construction have
the same primitive idempotents with rad D⊂rad E, and E/D
has the form

    D e_y ⊗ₖ V,     V e_y = 0,                                      (2)

or its opposite. Here we allow finite direct sums at
one fixed y. This includes the elementary additions in
a batch, and the padding in the cited construction.
For (2), restriction preserves left projectives since
E is projective as a left D-module. All the simples of D
are restrictions of simples of E. Hence gl.dim D≤gl.dim E,
including when the former is infinite. Use the other
side for the opposite version. The upper bound by one
additional degree follows by Tang's homological lemma.
The whole batch of parallel arrows treated below costs
at most two, by Tang's stronger batch bound.

With columns the left projectives, (2) adds to the Cartan
matrix the outer product of column y with the row of the
dimensions of V e_i. Its y entry is zero, so the determinant
is unchanged. The opposite version uses rows. Taking a
product with copies of the field to adjoin isolated vertices
also preserves the determinant and global dimension.

## 2. A doubly logarithmic cost on n vertices

In one round visit all l=n(n−1) ordered pairs of distinct
vertices once. For a multiplicity a≥6, apply the cited
batch construction with

    r=⌈√a⌉,          q=⌈a/r⌉.

It removes all a arrows and adds r arrows from the
source to a third vertex and q from that vertex to the
target. The total count does not increase since
r+q≤2⌈√a⌉≤a. If the round started with M arrows,
therefore, each insertion adds at most 2⌈√M⌉.
At the end the only arrows left are those from small
pairs when visited, and some of the insertions. Thus
the new count is at most

    5l + 2l⌈√M⌉ ≤ K√M        for M≥1,

with fixed K depending only on n. After j rounds it is
at most K² max(1,m)^{1/2^j}. So O_n(1+log log(m+3))
rounds suffice to reach a bounded count. Each costs at
most 2l in global dimension.

Finish by Tang's original choice r=2, reducing the total
whenever a≥6, then padding up to five in each direction.
Both steps now have bounded cost. All replacements still
preserve monomial presentations, since the assigned
two-arrow products eliminate the old arrows and all
remaining defining zero relations are paths, exactly as
in the cited source. This proves (1) on the complete
quiver, without new vertices.

## 3. Several sources and targets at one new vertex

We use the following operation. In a split bound quiver
choose a nonempty collection of arrows. Arrange them in
an array β_{ij} with possible zero entries, each chosen
arrow occurring once. Column j uses source x_j and row i
uses target y_i. Different columns or rows may use the
same vertex. Assume no column or row is empty. Replace
the selected arrows by a new vertex w, arrows p_j:x_j→w
and a_i:w→y_i, with relations in composition order

    a_i p_j = β_{ij}.

The old arrows on the right are then eliminated. All
others are retained. There is an algebra with this
quiver containing the old algebra times k, retaining
the two comparisons of §1, with cost at most one
plus the number of rows. Monomiality is preserved.

Here is the verification. First adjoin w as an isolated
vertex to the old algebra, giving D. Add the p_j by
the square-zero extension by

    ⨁_j S_w ⊗ e_{x_j}D,

where S_w is the simple left module at w. The new algebra
C has added just the stated arrows and e_w rad C is
the direct sum of p_j C ≅ e_{x_j}C. The quotient bimodule
is projective on the right and has zero tensor square,
so the cost is at most one by Tang's lemma. One can add
the columns separately to apply the determinant and
reverse comparisons, or note directly that the change
in Cartan matrix adds to row w a sum of the rows x_j,
while restriction preserves right projectives.

At a stage E of the successive row additions we have
e_w rad E = ⨁_j p_j E with p_j E ≅ e_{x_j}E. Use as
the right ideal R in Tang's single-arrow extension all
of e_w rad E, with right-linear map

    f(p_j u) = β_{ij} u.

Indeed e_w E e_{y_i} E lies in R, since w≠y_i. All
images are radical and the indicated arrows have not
been used in earlier rows. Thus the construction adds
a_i, deleting exactly the arrows in this row from the
quiver. The next algebra E′ is left E-projective and
has exactly the same idempotents. Tensoring the
inclusion of the direct sum with E′ preserves its
injectivity. The new quiver has just the p_j ending
at w, so their images still generate e_w rad E′ as
a right ideal, proving the induction.

Because R is generated by the p_j, the prescribed
products give all the newly required relations. The
initial square-zero extension introduces no nonmonomial
relation. Eliminating every old β_{ij} that was an arrow
retains only the substituted old relations and zero
products for empty positions. The radical quotient
calculation at each addition and nilpotence of the
resulting radical give admissibility. In particular
the procedure is effective, using either the finite
table construction of the extension or the stated
relations.

## 4. A planar oriented graph

Start from the fixed quiver in §2. All operations which
follow depend only on its graph. The operation of §3
has the following special cases.

* A single entry subdivides an arrow.
* One column with several rows replaces a list of arrows
  from one source by a common first arrow and separate
  continuations. One row does the same at the target.
* A diagonal two-by-two array replaces two arrows by
  paths meeting at a new vertex, with the two other
  possible continuations there zero.

Group arrows with common source and common target into
binary trees, using one tree out and one tree in at each
old vertex. This can be done by first giving the whole
list a common arrow, then splitting the remaining lists
into two groups recursively until each has size one.
If necessary subdivide first to give each original arrow
a private intermediate vertex. The resulting graph has
degree at most three.

Draw the finite graph in the plane with only finitely
many transverse double crossings of edge interiors,
and no self-crossing of an edge. Subdivide away from
the crossings until each crossing involves its own
pair of arrows. Apply the diagonal two-by-two operation
at each crossing. The new vertex has two incoming and
two outgoing edges. The incoming pair is consecutive
in the cyclic order because each of the crossed arcs
has one incoming and one outgoing end. Give the outgoing
pair a common first arrow. This replaces the degree-four
vertex inside its disk by two degree-three vertices
with an edge between them and keeps the drawing planar.
These operations are finite and can use rational polygonal
drawings. Every original directed adjacency is still
represented by a directed path. Every new vertex lies
on one of the resulting directed paths, so strong
connectivity persists.

Finally subdivide every edge into a path of the same
even length at least h, with all internal vertices
distinct. The graph is now simple, bipartite and of
girth at least h. This proves all the assertions of
(1), since the subsequent cost after §2 depends only
on n,h.

## 5. The lower bound

Start with m parallel arrows between two vertices and
n−2 isolated vertices. Its path algebra is monomial,
has dimension m+n and global dimension one. Apply (1).
For d large take m=⌊exp(exp(δd))⌋ with any sufficiently
small fixed δ>0 depending only on the constant in (1).
The resulting monomial algebra on the prescribed quiver
has global dimension at most d and dimension at least m.
This proves the double exponential lower bound.
The finite global dimensions on each of these quivers
are unbounded by the cited monomial theorem.

The reverse comparison in §1 also means any algorithm
for finiteness of global dimension on the prescribed
quiver would handle all split loopless inputs on n vertices.
For effectiveness of passing from a multiplication table
to relations choose arrow lifts and a radical nilpotence
bound. Include the paths of that length and the kernel
of evaluation on the shorter paths, found by linear
algebra. This gives a finite admissible presentation.
