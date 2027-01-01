# No polynomial bound on finite global dimension in terms of algebra dimension

Date: 2027-01-01T07:09:13+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Result

Write d=dim A, g=gl.dim A and L for the Loewy length of
the left regular module. Over **every field**, on connected
split basic algebras of finite global dimension, the
following lower bounds hold.

1. For each fixed L≥2 there are examples in arbitrarily
   large dimensions d with Loewy length exactly L and
   g≥c_L d^{L−1} for a positive constant c_L.
2. There are examples with L=O(log d) and

       log g ≥ (log d)²/(2 log 4) − O(log d log log d).                  (1)

All logarithms are natural. The constructions use integral
tables specializing simultaneously over all fields, and
all quivers have no loops. Both assertions still hold
**without parallel arrows** if in (1) one replaces 4 by
28. In particular no polynomial upper bound is possible.
On these families the same bounds hold for the left and
right little and big finitistic dimensions, since all
four equal the global dimension.

For the existence of some upper bound over algebraically
closed fields compare Schofield's theorem as recorded in
[Happel–Zacharia](https://arxiv.org/abs/1209.2093v1), TeX
lines 803–814. For the original linear bound question see
their lines 825–836 and [FDA23-043](../../fd-atlas-problem-resolution/status/FDA23-043.md).
The square-zero extensions and Kronecker test in this
argument build on [Tang, hexagon:2612.00441v1,
Part VII](https://hexagonmath.org/pdf/2612.00441v1#page=74),
TeX lines 5515–5560, 5597–5634 and 5851–6000, which
already gives quadratic growth. We use the following
agent results.

- The [graph calculation](2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md#2-a-sharp-bound-for-the-construction),
  including formula (2).
- The [three-arrow line](2027-01-01-070243-finite-global-dimension-quadratic-in-algebra-dimension-over-every-field-at-once.md#1-a-line-with-three-arrows)
  and alternatively the [colored line](2027-01-01-070358-quadratic-global-dimensions-with-no-parallel-arrows-over-all-fields.md#1-the-two-lines),
  §§1–2, with their explicit resolutions.

The main step is to repeat a nonzero Tor group of A
many times while copying the table of A only four
times. The lines provide distinct parameters with a
bounded cost per parameter, also over the smallest fields.

## 2. The construction for one step

Let A be connected split basic with finite global dimension,
Loewy length L≥2, and specified simple modules N on the
right and X on the left with

    Tor_t^A(N,X) ≠ 0.

Fix m≥2, h=m+1. We construct A' of finite global
dimension with Loewy length L+1 and simple modules
N', X' as above for an index t' satisfying

    t' ≥ (m−1)t,                      d' = 4d + 17m + 20.              (2)

Use the Kronecker algebra K on two arrows x,y from
source to sink. Put C=A⊗K. This has finite global
dimension by tensoring resolutions of simples. Indeed
the radical is rad A⊗K + A⊗rad K and the quotient is
a product of copies of k, so all simples are exterior
products. The same radical formula gives Loewy length L+1.

Use the three-arrow line H of length h cited above.
Retain the notation p,q,r for its arrows from level to
level, Y_a for its two-dimensional left module starting
at level h−a, 1≤a≤h, and X_a for the operator on W_a
in the resolution of Y_a. In particular, with P,Q the
two projections of W_a=W_{a−1}²,

    X_a(v,w)=(w, X_{a−1}v−w),             X₀=−1.

Operators with distinct positive indices have disjoint
spectra over an algebraic closure.

Define a K–H-bimodule D⁰ by its two nonzero positions
on the H side. At h take the left K-module with spaces

    k² → k,          x(u,v)=v,          y(u,v)=u.

At h−1 take k² supported at the source of K. Right
action by the arrows on the last step is specified by
the following two coordinates

    p u−q v,                    q u−r v+q v.                           (3)

Thus right p takes (u,v) to (u,0), right q to (−v,u+v)
and right r to (0,−v). Each action is zero at the sink,
giving K-module maps. Set other radical actions of H
to zero. Put D=X⊗D⁰, a C–H-bimodule. Use the same
construction with sides reversed for an Hᵒᵖ–C-bimodule E,
using N on the right and a right K-module with x,y
going from the sink to the source.

Form the square-zero extension

    Γ = (H × C × Hᵒᵖ) ⋉ (D ⊕ E),

with D going from H to C and E from C to Hᵒᵖ. The
products between the two bimodules vanish. Each is
annihilated by any two radical actions, including one
on each side. Thus Γ has Loewy length L+1. It has
finite global dimension by the graph calculation's
formula (2), since the third derived tensor power of
D⊕E over the product vanishes by the order of the blocks.

## 3. The tensor calculation

Write U(V) for the left K-module with both spaces W
and x=1, y=V for an operator V on W. Write Uʳ(V)
for the right analogue. Then

    D ⊗ᴸ_H Y_a  ≃  (X⊗U(X_a))[a],                                      (4)

in homological notation. Indeed the two terms for D⁰
are its position h tensored with W_a and its position
h−1 tensored with W_{a−1}, in degrees a and a−1.
At the source of K the differential from (3) reads

    (u,v) ↦ (P u−Q v, Q u−X_{a−1} P v+Q v).

This is surjective with kernel u=X_a v. At the sink
the term in degree a is W_a with no further differential.
The restricted actions give exactly U(X_a). On the right,
using Z_b for the right Hᵒᵖ-module defined by Y_b, one
similarly has

    Z_b ⊗ᴸ_{Hᵒᵖ} E ≃ (N⊗Uʳ(X_b))[b].

Inflate Y_a,Z_b to Γ. The tensor Z_b⊗ᴸ_Γ Y_a is

    ((N⊗ᴸ_A X) ⊗_k (Uʳ(X_b)⊗ᴸ_K U(X_a)))[a+b+2].                      (5)

To verify the two extra shifts, resolve Y_a over the
product of the three blocks and induce to Γ. The
induced complex projects to the original one with
kernel D tensored with the resolution. The induced
terms vanish on tensoring with Z_b, so the triangle
gives a shift and replaces Y_a by (4). Repeating from
C gives the second shift and tensor with E. Projectives
on the last block are already projective over Γ. Now
use associativity of derived tensor and the tensor
product of ordinary projective resolutions over k.

The Kronecker factor is the two-term complex with map
X_b⊗1−1⊗X_a in degrees 1 and 0 by the usual presentation
of U(X_a) with differential y⊗1−x⊗X_a. It is acyclic
for a≠b and has nonzero degree-one homology for a=b,
by triangularization. Consequently (5) vanishes exactly
for a≠b, and at a=b its degree t+2a+3 homology is nonzero.

## 4. Repetition

Adjoin m additional vertices to Γ by the cited graph
construction, using Y_i on the left and Z_{i+1} on the
right at vertex i. The resulting A' has finite global
dimension since the graph is exactly m→m−1→⋯→1.
The modules are killed by the radical square, preserving
Loewy length L+1. The simple X' at vertex m on the
left and N' at vertex 1 on the right satisfy

    Tor_{t'}^{A'}(N',X') ≠ 0,       t' = ∑_{i=2}^m (t+2i+5).

Indeed one may apply formula (2) of the graph calculation
with the single right simple N' throughout. More explicitly,
the induced triangle there splits after this tensor since
the map into the induced projectives has image in their
radical. Thus each visit i→i−1 contributes a direct
summand with shift two plus a nonzero Tor degree for
Z_i,Y_i. At vertex 1 the terminal tensor in degree zero
is k. This proves the lower bound for t' in (2).

The dimension is 4d+2(6h−1)+10+5m as claimed. The quiver
remains loopless if that of A is loopless. The result
is connected and split basic since the constituent
algebras are and the new blocks connect them. Each
construction uses only integral tables if A is given
by such a table with fixed split idempotents and simple
characters. The new distinguished simples are at specified
additional vertices. This proves (2) and permits iteration.

## 5. No parallel arrows

Here we give the changes to (2) that keep all arrows
single, with

    d' = 28d + 449m + 448,                t' ≥ (m−1)t.                  (6)

Use the cited colored line H, with levels 0,…,h, seven
colors g mod 7, and at each level below h a second
vertex of each color with the same outgoing arrows as
the ordinary one. At the last step a_i has increment
iΔ for Δ=(−1)^{h−1} and 0≤i≤6. Recall its resolution
operators

    X_a(w₀,…,w₅)=(w₁,…,w₅,X_{a−1}w₀),

where X₀ is the two-dimensional companion of z²−z+1.
The two initial vertices supply the two coordinates of
W₀. As in §3 of the colored line proof, distinct indices
give disjoint spectra even after taking seventh powers.

Use K with seven source and seven sink vertices, with
arrows x preserving color and y subtracting Δ. This
hereditary algebra has dimension 28. In A⊗K arrows
come from one factor at a time with a fixed vertex
of the other factor, so they remain single.

At the last level h of H, color g, put D⁰ with u_g
at source g of K, v_g at source g−Δ, and one coordinate
at sink g−Δ. Let y take u_g and x take v_g to this
coordinate, all other arrow actions zero there. For
each of the two kinds of vertex at level h−1 use six
coordinates per color as follows. At H color g−iΔ
place a coordinate at K source g, with right action
given by the row

    u_g a_i − v_{g+Δ} a_{i+1}                      (0≤i<6).

These actions go to K-modules supported at sources,
and vanish on the sink coordinates. This gives the
required bimodule D⁰. The only arrows introduced by
D=X⊗D⁰ come from u_g and v_g. Their targets are
distinct. Indeed the other coordinates are products
with arrows of K or H. On the opposite side use the
reversed prescription, identifying the opposite of
K with K by swapping levels and negating colors. The
corresponding actions of E give single arrows as well.

With the new H use its Y_a,Z_b in the same positions.
In the analogue of (4), the six rows at each K source
g read

    P_i u_g − P_{i+1} v_{g+Δ},

where P_i are the six projections and P₆=X_{a−1}P₀.
For a=1 the two coordinates in each row are supplied
by the two H vertices at h−1. For a>1 only the ordinary
vertices are used. The rows are surjective with kernel
u_g=X_a v_{g+Δ}. Each sink coordinate is unrestricted.
This gives U(X_a) in the new sense of W_a at each
color on each side, with x=1 and y=X_a along the
indicated arrows. Namely the variable at source g
is v_{g+Δ} and at sink g−Δ the actions of x and y
are v_g and u_g. The reversed prescription gives
Uʳ(X_b) with the same interpretation.

In (5) the Kronecker factor now has differential, up
to ordering of summands,

    τ⊗X_b⊗1 − 1⊗1⊗X_a,

where τ cyclically permutes the seven colors. Indeed
the relations y⊗1−x⊗X_a are used independently at the
seven sink vertices. On tensoring, y shifts to another
color, and x preserves color. Thus the differential
is invertible for a≠b by the disjoint spectra of
seventh powers. For a=b the constant color subspace
already gives nonzero kernel. This proves the same
Tor calculation. The additional vertices contribute
single arrows by generation of Y_a,Z_b with one
generator at each of their initial vertices.

The dimensions of the two lines together, of D and E
together, and of all the additional vertices and
associated modules are respectively

    14(28h−11),               2·7(3+12),                  57m.

This proves (6). All other properties used to iterate
carry over verbatim.

## 6. Growth rates

Start with the radical-square-zero algebra of a directed
line of length q≥1, with d₀=2q+1. The two end simples
give t₀=q by the path resolution. For fixed L take
L−2 steps with m=q+1 each time. Then d=O_L(q) and
g≥q^{L−1}. This proves the first assertion.

For the second take q=1 and let c=4 or 28 as appropriate.
In the step from j to j+1 choose

    m_j = 1 + ⌈ c^j / (j+1)² ⌉.

Then d_{j+1}=c d_j+O(m_j), and the added terms divided
by c^{j+1} are summable. Hence log d_s=s log c+O(1)
after s steps. Meanwhile

    log g_s ≥ log t_s ≥ s(s−1)(log c)/2 − 2 log(s!).

Substitution yields (1) and its no-parallel-arrow
version, with L=s+2 as stated. In particular the same
lower bounds apply to the supremum on algebras of
dimension at most D for every sufficiently large D,
by taking the last term in the respective sequence
with d≤D. For fixed L the sequence in q has linear
dimension, and in the varying case successive dimensions
have bounded ratio.
