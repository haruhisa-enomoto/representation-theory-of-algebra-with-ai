# Quadratic global dimensions with no parallel arrows over all fields

Date: 2027-01-01T07:03:58+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

For each m≥1 there is one integral table of rank 449m+420
which specializes over every field to a connected split
basic algebra with 29m+42 simples, **no loops or parallel
arrows**, radical cube zero and

    m²+4m−3 ≤ gl.dim A < ∞.

Thus finite global dimension can grow quadratically in
the dimension of the algebra even under all of these
conditions, including over any fixed finite field.
There is no assertion about a fixed quiver. This is a
variant of the [integral construction](2027-01-01-070243-finite-global-dimension-quadratic-in-algebra-dimension-over-every-field-at-once.md)
using the [graph criterion](2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md#2-a-sharp-bound-for-the-construction)
and the same historical comparison. Both notes are used
at proved/agent status. We replace the polynomial z²+z
by z⁶, which allows us to separate the arrows using
seven colors while retaining distinct spectra.

## 1. The two lines

Set h=m+1. First describe the line H before introducing
colors. At levels 0,…,h take an ordinary vertex. At
every level except h include also a second vertex with
the same outgoing arrows and no incoming arrows. Use
arrows a₀,…,a₆ from each vertex at a given level to the
ordinary vertex at the next. From either starting vertex
of two successive steps keep the six independent product
coordinates given by the rows

    a₆ a_i − a₀ a_{i+1}                             (0≤i<6).             (1)

As in the integral construction, each pair of arrows has
as its coordinates its coefficients in these expressions.
All products of length three are zero. Take a second,
opposite copy Hᵒᵖ. Connect the ordinary vertices h by two
arrows u,v going from the first line to the second.
For their products with arrows at the end of the first
line use the six coordinates

    u a_i − v a_{i+1}                                (0≤i<6),             (2)

separately for the two origins at level h−1. At the end
of the second line use a_i u−a_{i+1} v with the opposite
arrows, separately for the two targets at level h−1.
This gives a triangular algebra Γ with connecting bimodule
M as in §2 of the integral construction.

Now replace each vertex of Γ by seven copies indexed
by g∈ℤ/7. Each arrow with increment δ gives an arrow
from color g to color g+δ, for every g. On either line
use increments i Δ_l for the seven arrows between
levels l and l+1, in their actual arrow direction, with
Δ_l=(−1)^l. Use Δ=Δ_{h−1} for u and zero for v.
In each row of (1) the two paths with the same starting
color have the same ending color because 6Δ_{l+1}=Δ_l.
The same is true in (2) and on the opposite side.
Use one copy of each row per starting color. This defines
the new product table, retaining the notation H,Γ,M
for the colored versions, with the opposite line understood
as the opposite of H after changing color signs. All the
indicated product spaces are still spanned by the pairs.
There are no parallel arrows and Γ is directed, with
radical cube zero. The two lines are connected even after
coloring because the seven arrows from each allowed
origin reach every color of the next ordinary vertex.

## 2. The modules and their resolutions

Take W₀=k² and let T=X₀ be the companion matrix of
z²−z+1. Thus T⁶=1 and T has no eigenvalue 1 over
any field. Recursively take W_j=W_{j−1}⁶ with maps
P_i:W_j→W_{j−1} projecting onto coordinates i=0,…,5.
Also put P₆=X_{j−1}P₀ at this step. Define

    X_j(w₀,…,w₅)=(w₁,…,w₅,X_{j−1} w₀).

Thus X_j⁶ is six copies of X_{j−1}.

For 1≤a≤h take Y_a on the first line starting at h−a.
At this level use one copy of k at each of the two
vertices of each color. At the next level use W₀ at
the ordinary vertex of each color. The two initial
vertices supply the two columns of −T on a₀ and of
the identity on a₆. The remaining arrows act by zero.
There is no further support. On the second line use
the corresponding right module Z_b for 1≤b≤h.

The resolution of Y_a over the first line, in positive
degree j≤a, uses the ordinary vertex of level h−a+j
at every color with multiplicity W_j. At degree zero
use the two starting vertices at each color with
multiplicity one each. The coefficient on arrow a_i is
P_i, using the corresponding row into each initial
vertex at the first map. All maps go between the copies
specified by the arrow increments. The matrix on the
tops to first layers is injective by its first six
projections. On the first layers the rows in (1)
give, with w_i denoting input coordinates for the
next arrows,

    P_i w₆ − P_{i+1} w₀                              (0≤i<6).

These are jointly surjective with kernel parametrized
by w₀,…,w₅ and w₆=X_j w, exactly the next top. This
calculation works independently at each final color.
Indeed for a fixed endpoint and a fixed last arrow
there is just one possible preceding color. In each
row the two paths use the same starting color. At
the initial level the outputs of the two rows in
the W₀ coordinates are collected from the two starting
vertices. Thus the same calculation applies there.
All second layers of the targets are covered, and the
last projectives are simple, proving exactness.
The cokernel is as stated since the graph at the
first step kills the intermediate arrow coordinates
and identifies a₀ with −T in the a₆ coordinates.
The same formulas give the resolution on the right.

## 3. The tensor test

As in the triangular calculation in §2 of the integral
construction, the tensor Z_b⊗ᴸ_Γ Y_a is computed by
inserting M between the two line resolutions and
shifting up once. Before that shift the complex has
just two terms. In degree a+b write u_g,v_g in W_b⊗W_a
for the two coordinates indexed by the color g at the
end of the first line. Each of the two lower groups
has dimension 7|W_b||W_a| by the six coordinates in
(2) and the factor six between successive W's. Here
the two starting vertices supply the two W₀ coordinates
as before if a or b equals one.

The kernel equations are exactly

    u_g = (1⊗X_a) v_{g+Δ},            u_g = (X_b⊗1) v_g.

For the first group, row i of (2) uses the u starting
at g and the v starting at g+Δ, since the origins
before arrows a_i,a_{i+1} agree. For the second group
the common origin is already g. This gives the two
equations by the six projections, independently of
the overall sign on each group.

Going around the seven colors gives

    (1⊗X_a⁷) v_g = (X_b⁷⊗1) v_g.

If a>b, any eigenvalue λ of X_a has λ^{6^a} an
eigenvalue of T, whose order divides six and is not
one. For every eigenvalue μ of X_b we have μ^{6^a}=1.
Consequently λ⁷≠μ⁷, since raising to the seventh
power is the identity on sixth roots of unity. The
case b>a is symmetric. Thus the kernel is zero for
a≠b by triangularization. For a=b use the same
nonzero vector in the kernel of 1⊗X_a−X_a⊗1 at
every color. Such a vector exists since the matrix
is singular over an algebraic closure, hence over k.
The total differential is square by the counts above.
This proves that the tensor is zero unless a=b, in
which case its highest homology degree is 2a+1.

## 4. Counts

Add m vertices using Y_i,Z_{i+1} at i in the graph
criterion. Their support and generation at the initial
level show that all arrows involving them are single,
and their modules are killed by the radical square.
The graph is exactly m→m−1→⋯→1. Thus the global
dimension is finite, and the simple at m has pd at
least

    2 + ∑_{j=1}^{m−1} (2(j+1)+3) = m²+4m−3,

using pd of Y₁ on the line for the first summand.

Each line before coloring costs 2h+1 vertices, 14h
arrows and 12(h−1) length-two elements, hence 28h−11
dimensions. The connecting space costs 2+4·6=26.
Coloring multiplies these counts by seven. Each
additional vertex uses two modules of dimension 28
and one vertex. Thus the counts are

    dim A = 7(2(28h−11)+26) + 57m = 449m+420,
    n     = 14(2h+1)+m = 29m+42.

Every action and product is given in integral bases,
as required.
