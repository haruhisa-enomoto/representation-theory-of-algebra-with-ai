# Quadratic global dimension when the radical cube vanishes

Date: 2027-01-01T07:00:56+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Result and comparison

For every field k and integers m,r≥1 there is a connected
split basic algebra A with J³=0 for J=rad A, exactly
n=m+r+1 simple modules and

    gl.dim A = (m+1)(r+2)−2.                                            (1)

If there are at least m+1 distinct scalars one may use
dimension 4r+5m. The quiver is a line of r double arrows
and m further vertices, each with one arrow in from the
last vertex of the line and one arrow out to its first.
Over every field one can instead take a quiver without
parallel arrows, still with J³=0 and the same global
dimension, at a cost in vertices detailed in §5.

In particular the largest finite global dimension on
n simple modules at radical cube zero grows quadratically.
For n≥3 the lower bound from (1) is

    ⌊(n+2)²/4⌋−2.

Compare the upper bound n²−n of [Zimmermann-Huisgen,
abstract](https://doi.org/10.1006/jabr.1993.1205). The
same quadratic order holds for the largest little
finitistic dimension by the n²+1 bound there. Over an
infinite field the order remains quadratic even in the
vector-space dimension of the algebra, taking r=5s and
m=4s for dimension 40s and global dimension 20s²+13s.

This concerns [Happel–Zacharia, Question 4.3(3)](https://arxiv.org/abs/1209.2093v1),
TeX lines 825–836, also [FDA23-043](../../fd-atlas-problem-resolution/status/FDA23-043.md).
The inequality gl.dim A≤dim A for finite global dimension
was refuted by [Tang, hexagon:2612.00441v1, Part VII](https://hexagonmath.org/pdf/2612.00441v1#page=74).
The Kronecker pairing used below at r=1, its use to retain
just consecutive parameters in an iterated tensor product,
and the combination with an independent homological shift
occur in that preprint. See its TeX lines 5597–5634,
5851–6000 and 6415–6430, and the [repository comparison](../../fd-atlas-problem-resolution/notes/2026-12-04-235711-tang-eight-counterexamples.md#vii-finite-global-dimension-greater-than-algebra-dimension).
Tang's examples have radical fourth power zero. Here the
same two arrow coefficients travel through an arbitrarily
long line with exterior multiplication. Using a semisimple
algebra for the additional vertices brings the radical cube
to zero. For example **dimension 57 and global dimension
58** work over ℂ by taking r=8,m=5. The radical cube is
the first possible vanishing power for such violations.
With radical square zero a finite global dimension forces
an acyclic quiver, by the semisimple syzygies on paths,
and the global dimension is at most n−1.

## 2. A sharp bound for the construction

Use left modules and homological degrees. Let Γ have finite
global dimension at most r and let B=Γ×k^m. Use Γ-modules
Y_i on the left and Z_i on the right, 1≤i≤m, all finite.
Make a B-bimodule I from these off-diagonal blocks

    e_Γ I e_i=Y_i,                    e_i I e_Γ=Z_i

with all other blocks zero. Form A=B⋉I with I²=0.
If Γ has radical cube zero and its radical square
annihilates all Y_i,Z_i, then A also has radical cube
zero. Indeed a product using a single I and radical
factors on both sides vanishes because one side acts
through k^m.

Use the graph on the m indices with an edge i→j if

    Tor_p^Γ(Z_j,Y_i) ≠ 0                      for some p≥0.

Then gl.dim A is finite iff this graph is acyclic. In
the finite case (1) is an upper bound. We prove this
and the exact formulas used below.

For a bounded complex X of finite B-modules inflated to
A, use p_A(X) for the highest index of nonzero homology
of (A/rad A)⊗ᴸ_A X, allowing infinity and using −∞
for the zero object. For a module this is its projective
dimension by minimality. Put T=I⊗ᴸ_B− and use the
analogous p_B. Then

    p_A(X)=max{ p_B(X), 1+p_A(TX) }.                                    (2)

This is the inflated-module formula in recursive form.
For the iterated formula and source attribution see Tang,
Part VII, TeX lines 5615–5624 and 5636–5850. Indeed
on a bounded projective B-resolution P of X use the
short exact sequence

    0 → I⊗_B P → A⊗_B P → P → 0.

After derived tensor with the right semisimple quotient
the first map is zero. To compute it, resolve its source
over A and compose into the middle complex, which already
consists of projectives. Its image is in I times that
middle complex. Ordinary tensor of the middle complex
gives the test over B. The resulting split triangle
gives (2).

The simple at an additional vertex i goes under T to Y_i.
A Γ-module X goes to the sum of the complexes Z_j⊗ᴸ_Γ X
at the additional vertices. These split into shifted
simples. Thus from a simple i one reaches j in two steps
with a total contribution p+2 exactly for the indicated
nonvanishing. A cycle forces infinite pd by (2), and
in its absence each path uses at most m additional
vertices. The first transition from a Γ-simple to one
of them contributes at most r+1. From the last such
vertex the terminal contribution is at most r+1 using
p_Γ(Y_i). Each intermediate transition costs at most
r+2. Consequently

    gl.dim A ≤ (r+1)+(m−1)(r+2)+(r+1)=(m+1)(r+2)−2,

including paths starting or ending earlier. This proves
the assertions since the maximum on simples is the global
dimension by taking radical filtrations.

## 3. The line algebra and its modules

Use Γ on vertices 0,…,r with arrows x_i,y_i from i to
i+1, using composition order for multiplication. For
each composable pair of steps keep one length-two basis
element z_i, with products

    x_{i+1} y_i = z_i,                  y_{i+1} x_i = −z_i.

Kill all other pairs and all products of length three.
The table has dimension (r+1)+2r+(r−1)=4r. Its global
dimension is at most r by the vertex order.

Let V be a nonzero finite vector space and U an operator
on V. Use a left module Y(U) at 0 and 1 with spaces V
and arrow actions x₀=1, y₀=U. Its minimal resolution has
term P_i⊗V in degree i for 0≤i≤r, P_i=Γe_i, with
differential out of degree i+1 given by

    y_i⊗1 − x_i⊗U.

These are maps by right multiplication on projectives.
The composite vanishes by the product rule. The coefficient
on y is the identity, so each map injects the top into
the first radical layer. It takes the first layer onto
the entire second layer of the target, using x_{i+1}
when this layer exists. Its kernel modulo the second
layer of the source is the next graph, since on inputs
x_{i+1}⊗v+y_{i+1}⊗w the output there is v+U w.
The final source is a simple projective. This proves
exactness including the description of the cokernel.

For an operator U' on V' use the right module Z(U') at
r,r−1, with x_{r−1}=1 and y_{r−1}=U' from the last
vertex to the preceding one. The derived tensor with
Y(U) is just the map

    U'⊗1 − 1⊗U  on V'⊗V,                    degrees r and r−1.         (3)

Thus it is zero in the derived category iff the spectra
are disjoint over an algebraic closure. If they meet we
have nonzero homology in degree r. This follows by
triangularizing separately over that closure.

We also need a simple X of Γ with Tor_r^Γ(Z(U'),X)≠0.
Take X at 0. Its minimal resolution has P_i^{i+1}
in degree i. On the j-th copy in degree i, 0≤j≤i,
use x_{i−1} into copy j of the target and y_{i−1} into
copy j−1, omitting any nonexistent copy. Consecutive
maps compose to zero and the maps on tops into first
layers are injective. The radical maps to second layers
are onto by using the first i copies and the y_i arrows
whenever those layers exist. Their kernels on first
layers have dimension 2(i+1)−i=i+2, accounting exactly
for the following top. The initial image is the radical
of P₀ and the last term is semisimple. This proves
exactness. Tensor with Z(U') has last two terms of sizes
(r+1)|V'| and r|V'|, so the asserted Tor group is nonzero.

## 4. The dimensions

Choose m+1 operators U₁,…,U_{m+1} with pairwise disjoint
spectra. Scalar operators in dimension one suffice over
a large enough field. Over any field take companion
matrices of distinct monic irreducibles. Set

    Y_i=Y(U_i),                 Z_i=Z(U_{i+1}).

The graph of §2 is precisely m→m−1→⋯→1 and each step
can use p=r by (3). The simple at 0 reaches m with
p=r by §3. Finally pd_Γ Y₁=r. Thus (2) attains the
upper bound in §2. The table is connected, split basic
and has radical cube zero as claimed. In the scalar
case each added vertex costs one idempotent and two
two-dimensional modules, giving 4r+5m. Only the top
of each module contributes to the quiver. This accounts
for all the assertions except the absence of parallel
arrows.

## 5. No parallel arrows

First choose the operators in §4 with spectra disjoint
even up to negation for different indices. This is possible
over every field. Indeed monic irreducibles come in
orbits of size at most two under negating their roots,
and there are infinitely many irreducibles.

Replace each level of the line by two vertices indexed
by a parity ε∈ℤ/2. Use x preserving and y changing
parity, starting at either vertex. Use the same product
rules on composable paths. The two mixed paths from the
same initial vertex have the same endpoint, so there
is one length-two basis vector per available initial
vertex at each pair of steps. In addition, at levels 0
and r duplicate the vertices at each parity a times,
where a is the maximum of the dimensions of the chosen
operators. Give each copy all the indicated arrows and
length-two paths, independently. In particular if r=1
one uses every pair of initial and final copies with the
given parities. This gives 2(r−1)+4a vertices in Γ,
which still has global dimension at most r.

Here are the modules and the checks on the two end
multiplicities. In Y(U) at level 0 use one one-dimensional
space for each coordinate of V, on distinct copies, at
each parity. Put V at each vertex of level 1, including
all its copies if r=1. On arrows from the b-th occupied
copy take the b-th coordinate column of 1 or U for x
or y, respectively. Use the analogous right prescription
in Z(U'), taking one-dimensional spaces at r on distinct
copies and V' throughout level r−1. These modules are
generated at their respective ends since the x columns
suffice. Thus every additional vertex contributes only
single arrows, one for each occupied copy at each parity.

The left resolution of §3 uses the corresponding
one-dimensional multiplicities at level 0, and coefficient
V at every vertex of each later level including all copies
at r. In the differentials place the same two coefficients
along the arrows of the indicated parities, using rows
into the coordinate copies at level 0. To check exactness,
at any fixed output endpoint the first-layer graph has
two inputs indexed by x and y, with coordinates at level
0 collected back into V. The two mixed paths in each
second-layer equation use the same intermediate parity
for a given first arrow, and have common initial parity
opposite to the endpoint. Thus the first-layer calculation
is again v+U w with the same kernel graph, independently
at every endpoint. The cover cokernel has exactly the
prescribed actions. In the simple resolution at one
chosen vertex of level 0, put copy j of level i at
the initial parity plus j, repeating at every copy of
the last level. The same calculation by endpoint proves
exactness. Explicitly, among all incoming first-layer
vectors at a fixed endpoint, one per copy at the previous
level is present, of type x or y according to parity.
The second-layer equations there use just the mixed
paths. Each equates consecutive coefficients with the
sign specified in §3, giving precisely the vectors from
the next top with that endpoint parity. At level 1
both possible arrows from the starting vertex are covered.

For the pairing (3), collecting the occupied copies at
the ends gives the same formula with an extra two-dimensional
parity factor. On the U' term one must interchange the
two parities because of y. On the other term parity is
preserved. Its kernel is nonzero for matching operators
and zero for different ones by the spectral condition,
since the interchange has eigenvalues among 1 and −1
and has 1 as an eigenvalue also in characteristic two.
For the simple resolution each of the last r+1 copies
uses one parity and is present at all final vertices of
that parity. Thus the last two tensor dimensions are
again (r+1)|V'| and r|V'|. This proves the same lower
bound and hence (1) for the modified construction.

Over infinite fields take a=1. This uses exactly
2(r+1)+m vertices and dimension 8r+9m, since the line
algebra has doubled in size and both modules at each
additional vertex have dimension four. In particular
the quadratic growth holds even with no parallel arrows
in this case.
