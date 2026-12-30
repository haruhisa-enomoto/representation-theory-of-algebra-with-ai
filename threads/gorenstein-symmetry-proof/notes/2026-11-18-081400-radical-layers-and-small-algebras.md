# Finitistic dimension from a radical layer and symmetry in dimension at most nine

Date: 2026-11-18T08:14:00+09:00
Agent: Codex /root
Status: proved/agent using the Igusa–Todorov inequality. No independent audit or owner check.

Let J be the radical of a finite-dimensional algebra A over a field k.
All modules below are finitely generated. Finitistic dimension refers to
the little finitistic dimension.

## Cutting a first syzygy

Fix s ≥ 2. Assume A/J^(s−1) is representation-finite and that the
indecomposable submodules of all finite sums of the left module J^s
have only finitely many isomorphism types. Then the left finitistic
dimension of A is finite. The analogous assertion holds on the right.

Indeed, let N = ΩM inside JP for a projective cover P → M, and put
L = N ∩ J^s P. Since P is a summand of a finite free module, L is a
submodule of a finite sum of copies of J^s. The quotient H = N/L is
annihilated by J^(s−1). Take a projective cover P_H → H over A and
pull it back along N → H. The pullback is an extension of P_H by L,
so it splits and gives an exact sequence

    0 → Ω_A H → L ⊕ P_H → N → 0.

There is one finite module U such that the first two terms belong to
add U for every M. Take the sum of A, one representative of each
indecomposable submodule type above, and the A-syzygies of all
indecomposable A/J^(s−1)-modules. If pd M is finite, Igusa and
Todorov's inequality gives pd N ≤ ψ_A(U)+1, hence pd M ≤ ψ_A(U)+2.
The input is [Igusa–Todorov, On the finitistic global dimension conjecture for Artin algebras](https://people.brandeis.edu/~igusa/Papers/findimV1.pdf),
Lemma 0.3(b,c) and Theorem 0.4. The pullback argument follows their
two-layer method.

In particular if A/J^t is representation-finite and J^(2t+1)=0,
use s=t+1 on both sides. Every L is then itself a module over A/J^t.
Duality gives finite representation type on either side. Both finitistic
dimensions are finite, so Gorenstein symmetry holds by claim 31.

## A one-dimensional radical layer

If dim_k J^s/J^(s+1) ≤ 1, the submodule condition on J^s holds on
both sides, even without a bound on Loewy length. This works over every
field and requires no split semisimple quotient.

When J^(s+1)=0 the module J^s is semisimple. In the remaining case
work in the radical associated graded algebra. Write V=J/J² and
choose a basis element u in degree s. Products of s vectors in V take
the form f(v_1,...,v_s)u for a nonzero multilinear form f. Choose
v_1,...,v_s with nonzero product. Associating the last s factors of
v_1 ... v_s y shows that every u y belongs to the line spanned by v_1 u.
The u y span degree s+1, which is nonzero by nilpotence. Choose a
basis element w there and define linear forms l,r by v u=l(v)w,
u v=r(v)w. Associativity gives

    f(v_1,...,v_s) r(y) = l(v_1) f(v_2,...,v_s,y).

Fix x in V with r(x) nonzero. Substituting y=x successively gives
f(v_1,...,v_s)=f(x,...,x) l(v_1)...l(v_s)/r(x)^s.
In particular x^s and x^(s+1) span their degrees. Every later degree
i is spanned by x^i, by induction: in x^i y replace the last s+1
factors x^s y by a scalar multiple of x^(s+1).

Lift x to J. If m is the largest index with J^m nonzero, the actual
powers x^s,...,x^m form a basis of J^s, by the radical filtration.
Right multiplication by x on this basis is a single nilpotent Jordan
block B. Every left multiplication commutes with B, hence is a
polynomial in B (a commuting operator is determined by its value on
the cyclic vector x^s). Left multiplication by x itself acts as B.
Thus the left action algebra on J^s is exactly k[B]. On the right the
same argument uses left multiplication by x. Submodules of sums of
J^s therefore factor on their respective side through a truncated
polynomial algebra. Its indecomposables are the finitely many
nilpotent Jordan blocks of bounded length. No assertion about the
injective dimension of the associated graded algebra enters the argument.

Consequently A/J^(s−1) representation-finite and
dim_k J^s/J^(s+1) ≤ 1 imply finiteness of both finitistic dimensions
and Gorenstein symmetry. For s=2 the quotient hypothesis is automatic.

## Every algebra of dimension at most nine

We prove finiteness of both little finitistic dimensions. It suffices
to work over an algebraically closed field. Extending scalars preserves
the projective dimension of each finite module: free resolutions extend,
and an A-linear section of a finite free cover of a syzygy is a linear
system whose solvability descends. Thus a finitistic bound over the
extension bounds the original modules. Passing to a Morita-equivalent
basic corner can only decrease the dimension of the algebra.

It suffices to consider strongly connected quivers. For completeness,
in a triangular algebra with diagonal corners R,S, take right modules
and order vertices so a right projective at R has an R-projective
R-component, and a right projective at S has zero R-component.
Restriction of a finite projective resolution to R is a projective
resolution there. In a minimal resolution it is still minimal: on
R-projectives the diagonal entries of the differential are in the
radical of R, and the S-projectives restrict to zero. After at most
findim R+1 steps only S-projectives remain, and their tail is a minimal
S-resolution. This bounds the original finite projective dimension
by findim R+1+findim S. Iterate along the strongly connected
components, and repeat for the opposite quiver. No path can leave and
return to a component, so its corner has the induced bound quiver.

A one-vertex basic algebra is local and has finitistic dimension zero:
a last nonzero differential between free modules in a minimal
resolution of positive length cannot be monic, by multiplying a basis
vector by a nonzero element killed by the radical on the required side.
A strongly connected quiver with r≥2 vertices has at least r arrows.
With exactly r arrows it is an oriented cycle, and its algebra is
Nakayama, of finite representation type. Assume there are at least
r+1 arrows. We have disposed of J³=0 and dim J²/J³ ≤ 1 above. Thus
the total dimension is at least

    r + (r+1) + dim J²/J³ + dim J³ ≥ 2r+4.

At dimension at most nine this forces r=2. There are either three
or four arrows.

**Three arrows.** Here dim J²≤4. The quiver consists of a two-cycle
and either a loop or a second parallel arrow. The layer counts imply
J⁵=0. In the looped case A/J² is representation-finite: modules killed
by J² can be described by choosing top and radical spaces at the two
vertices, with all arrow maps from a top space into a radical space.
The separated quiver on these four spaces is an unoriented path A4,
of finite representation type. Apply the first section with t=2.

In the parallel case the quiver is bipartite with a_1,a_2:0→1 and
b:1→0. If J⁴ were nonzero, the layer dimensions starting in degree
two would have to be 2,1,1. A surviving path of length four in the
associated graded would have two nonzero consecutive cubic subpaths
with distinct starting vertices, impossible in the one-dimensional
degree-three space. Hence J⁴=0. The ideal is homogeneous because
quadratics and cubics have disjoint endpoint pairs. In J² write
U=span(a_i b), V=span(b a_i). Since J³ is nonzero, dim U+dim V≤3,
and at least one of U,V has dimension at most one.

As a right module J² is a direct sum of the two-arrow module from U
to W=span(a_i b a_j) and the one-arrow module from V to span(b a_i b).
If dim V≤1, some nonzero combination of b a_i vanishes, so the pencil
U ⇉ W factors through a single arrow. If dim U≤1, the two images of
a source generator are dependent or independent. In the dependent
case the action again factors through a single arrow. In the independent
case the span of the images of any source subspace inside a finite
sum is two independent copies of that subspace. A subrepresentation
is thus a sum of copies of the original (1,2) representation and
target simples. These arguments give finitely many indecomposable
types. More explicitly, a module killed by J² splits at its vertices
into complementary top and radical spaces, and hence decomposes into
simples, two-arrow modules, and one-arrow modules. A nonsimple
indecomposable two-arrow submodule embeds after projecting onto the
two-arrow part of the ambient sum: its entire socle is its radical,
which the parallel arrows map into W. The one-arrow representations
have finite type. This proves the submodule condition for s=2.
On the left interchange U and V and use the same argument.

**Four arrows.** Necessarily dim J²/J³=2, dim J³=1 and J⁴=0.
Use the decomposition of the quadratic layer according to start and
end vertices in the associated graded. Suppose first there are two
different nonzero endpoint blocks, each of dimension one. For right
multiplication on J², any arrow acts from the quadratic layer into
the same one-dimensional cubic space, of fixed endpoints (i,j).
Only quadratic blocks starting at i can contribute. For any fixed
arrow endpoints, at most one such quadratic block can contribute, so
parallel arrows with those endpoints act proportionally. All nonzero
arrows for this action end at j. The separated quiver of the action
algebra therefore has at most two source vertices, a single target
incident with an edge, and no repeated edges. Its components are
isolated vertices or paths A2 or A3. Its radical square is zero,
so the action algebra has finite representation type by the same
top/radical description. The left calculation reverses paths and
is identical. Apply the cut with s=2.

It remains to consider one two-dimensional quadratic block at (i,j).
A nonzero cubic has both its consecutive quadratic subpaths in
that block. Its vertices in order must be i,i,j,j. If i and j are
distinct, strong connectedness therefore requires a loop at each,
an arrow i→j and an arrow j→i. These are all four arrows. Only the
loop at j can act nontrivially by right multiplication on J², and
only the loop at i on the left. In each case the action factors
through a radical-square-zero algebra with at most one loop and no
other arrows, of finite representation type. If i=j=v, the cubic
block is also at (v,v). On either side only loops at v can act on
J². One loop is handled just as above. With two loops at v the
remaining arrows are a:v→w and b:w→v, where w is the other vertex.
All radical-square spaces with w as an endpoint vanish, first in
the associated graded and then in A by its finite filtration.

In this final case e_w A e_w=k, the cross spaces are ka and kb,
and ba=0. If ab=0, both a and b belong to the two-sided socle.
Indeed the radical at v acts nilpotently on each one-dimensional
cross space, hence by zero. Both simples embed on both sides, so
both finitistic dimensions are zero by the Kasch criterion (claim 40).

If ab is nonzero, multiplication Ae_w ⊗_k e_w A → Ae_w A is an
isomorphism onto I=Ae_wA: the four images are e_w,a,b,ab, independent
by their endpoint blocks. Thus I is projective on both sides, and
B=A/I is local with left and right A-projective dimension at most one.
Tensor a finite minimal right A-projective resolution P with B.
The resulting complex consists of free B-modules coming from the
v-projectives, and has radical differentials. It has no homology in
degrees above one since pd(_A B)≤1. If a highest nonzero term occurred
in degree at least two, its outgoing radical differential would have
to be injective, impossible for a map between free modules over a
local Artin algebra (the socle argument above). Hence P has only
w-projectives in degrees at least two. Radical maps between them
are zero since e_w J e_w=0. The last degree is at most two.
Reversing sides proves the same bound on the left. This last corner
argument needs only the two vertices, e_w A e_w=k and one-dimensional
cross spaces, irrespective of the Loewy length at v.

This excludes all possible strongly connected components through dimension nine from having infinite little finitistic dimension. Claim 31 now
gives Gorenstein symmetry in that dimension over every field.

## The finite-field obstruction

There is a concrete obstruction to extending the proof to arbitrary
finite-field algebras. Suppose id(_A A) is finite but id(A_A) is infinite.
Let Z_i be the i-th right cosyzygy of A. Each has finite right pd ≥ i
by the argument for claim 42. Put N_i=ΩZ_i inside P_i J for its
minimal projective cover P_i and L_i=N_i ∩ P_i J². The s=2 pullback
above, now for right modules, gives

    ψ_A(L_i ⊕ A ⊕ Ω(A/J)) ≥ i−2       (i≥1),

where ψ uses right modules. Here the quotient N_i/L_i is semisimple.
For any fixed finite collection of indecomposables, eventually L_i has
a summand outside that collection, since ψ is bounded on the additive
closure of any fixed module. Over a finite field there are only finitely
many module types up to a given vector-space dimension. Consequently
the largest indecomposable summand dimension of L_i tends to infinity
(using zero for the zero module).

Over a finite field the two-arrow Kronecker algebra already has
indecomposable modules of unbounded dimension, such as its
preprojectives. Field finiteness alone gives no uniform bound on
summand sizes. In fact this problem already occurs for the submodules
of sums of the radical square of an algebra of global dimension two,
even with arbitrarily large indecomposables over the ground field.

Take vertices 0,1,2,3 in order, with arrows x_1,x_2 from 0 to 1,
b from 1 to 2 and a_1,a_2 from 2 to 3. Write paths from left to
right and impose the cubic relations x_i b a_j = δ_ij w, where w
denotes the common diagonal path, not an extra generator. In the
projective resolution of the simple at 0, the map (e_1 A)^2 → e_0 A
given by the x_i has kernel three copies of the simple projective at
3, because these three independent cubic relations are the entire
relation space. The other simples have pd at most one. Thus the global
dimension is exactly two. The right module e_0 J² is the Kronecker
module with source spanned by x_1 b,x_2 b and target kw, on which
a_1,a_2 act by the coordinate functionals. Every pair of maps
f,g:H → K with common kernel zero embeds in a sum of this module:
on the source send h to (f(h),g(h)) in K², and on the target use
the identity of K. In particular all indecomposable Kronecker
preprojectives of dimensions (n,n+1) embed. The obstruction needed
for the general conjecture must distinguish the actual intersections
L_i from arbitrary submodules of sums of J².

## Canonical implications

Claim 79 records the radical-layer test, the dimension bound and the
obstruction from the actual cosyzygies. The unrestricted field target
remains open.
