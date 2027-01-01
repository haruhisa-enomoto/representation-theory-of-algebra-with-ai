# Finite global dimension is undecidable on 36 simples with a fixed graded Cartan inverse bound

Date: 2027-01-01T09:00:46+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** From a program e on empty input one can
effectively give a single integral table whose fibre A
over **every field** has the following properties.

* The algebra A is connected split basic with 36 simples,
  loopless quiver and (rad A)¹⁰=0.
* It has a positive grading with degree-zero part the
  split vertex ring, graded Cartan determinant one and
  graded Cartan inverse of degree at most **15**.
* HH₀(A)=k³⁶ and HH_i(A)=0 for all i>0.
* The global dimension is finite iff e halts.
* If e does not halt, both little and both big finitistic
  dimensions are infinite. There is no nonzero periodic
  object in either ordinary singularity category.

Consequently finiteness of global dimension on the indicated
inputs is Σ⁰₁-complete even over a single fixed field. There
is no computable upper bound on the finite values in terms
of vector-space dimension, arrow count or description length.
The singularity category is zero exactly on the halting
inputs since an infinite global dimension here forces some
simple module to have infinite projective dimension.

The proof builds on [the machine and two-stack construction](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md)
and [the reserved symbol argument](2027-01-01-083838-all-four-finitistic-dimensions-infinite-with-zero-positive-hochschild-homology.md)
by Codex /root/singularity, proved/agent. Here **the base
algebra is constant**, and a four-vertex exterior line does
both jobs of testing the control state and implementing
a three-term complex. The simpler [graph compression](2027-01-01-083036-encoding-all-states-on-a-fixed-number-of-vertices.md)
alone uses more vertices for this application.

## 1. An exterior line with two actions

Use homological degrees and tensor in traversal order.
Take D on 3→2→1→0 with two arrows x_i,y_i from i to
i−1. Consecutive x's and consecutive y's vanish and
x_{i−1} y_i=−y_{i−1} x_i. All triples vanish. This is
the [line algebra](2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md#3-the-line-algebra-and-its-modules)
with reversed vertex numbers, with integral basis the
vertices, arrows and one mixed product per length-two
interval. It has Loewy length three and global dimension
at most three.

Use the [companion labels](2027-01-01-083036-encoding-all-states-on-a-fixed-number-of-vertices.md#1-orthogonal-labels)
V_v,T_v for the states v of any finite control graph,
for example with the polynomial sizes in §3 there.
Let S_v be the right D-module at 0 and 1 with V_v
at both vertices and actions x₁=1, y₁=T_v. Its
projective resolution has e_iD⊗V_v in degree i,
0≤i≤3, with differential

    y_i⊗1 − x_i⊗T_v,

acting by left multiplication. This is the line calculation.
The composite is zero by the relations. On the top the
map injects with image the graph of −T_v in the first
layer using the y coordinate as input. On the first layer
the two coordinates a,b contribute up to a common sign
a+T_v b in the second layer of the target, giving exactly
the next graph as kernel in that layer, and filling the
second layer. This proves exactness all the way to the last
projective, which is simple.

For a bimodule complex Y over an algebra R in degrees
0,1,2 with differential d put

    W_v(Y)_i=(Y_i ⊕ Y_{i−1})⊗V_v,   i=0,1,2,3.

Give it a left D-action commuting with the two R-actions.
On homogeneous pairs (a,b) let

    ∂(a,b)=(da,−db),    δ(a,b)=(b,0),
    x=δ,                y=∂+δ T_v.

Both ∂ and δ square to zero and they anticommute, so
this is well-defined in every characteristic. It gives

    S_w ⊗ᴸ_D W_v(Y) ≃ Y ⊗ H_{wv},                                   (1)

where H_{wv} has two copies of V_w⊗V_v in degrees 1,0
with differential 1⊗T_v−T_w⊗1. Indeed the resolution
just written gives exactly this total differential with
the H-factor written first. The formula works with any
remaining commuting actions on Y. By the companion
calculation H_{wv} vanishes in the derived category on
a mismatch, and is a nonzero sum of copies of k⊕k[1]
on a match, including in positive characteristic.

## 2. The fixed base

Use R=B⊗B with the [two-stack identities](2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md),
each stack operating on its own tensor factor, as in
§3 of the machine proof. Take

    G=R⊗D.

This connected split basic algebra has 36 vertices,
global dimension at most seven and radical seventh
power zero by the factorwise bounds, since B has
three vertices and both its global dimension and
its radical nilpotence index minus one are two.
All tables and modules can be taken integral with
bases at the vertices, by §6 of the stack proof.

Use the machine of §2 of the machine proof, and
the two-bit encoding with the reserved code 11
of §2 of the reserved symbol proof. We keep only
the state-bit graph with the private intermediate
states for each chain of operations, omitting the
extra initial chain. Now a single instruction is a
walk of **four** edges, two binary pushes followed
by two binary pops, with choices as in those proofs.
A stationary instruction uses the same stack for its
matched pushes and pops. For each edge a:v→w let Y_a
be its complex, either U_i or F_i on the active stack
and B on the other. Give it the ordinary G-bimodule

    I_a = W_v(Y_a) ⊗ S_w,

the extra tensor over the field, using the left
D-action on the first factor and the right D-action
on the second. Use

    A = G ⋉ I,        I=⊕_a I_a,       I²=0.

No additional vertices are used for the graph. We
can and do assume there is at least one instruction
by including an unused state leading to a halt.

In a nonempty word a₁…a_s the derived product of the
I_a over G can be computed by keeping the first W
and last S and contracting every inner S against
the following W by (1). Thus the result is

    W_{v₁}(Y₁) ⊗ᴸ_R Y₂ ⊗ᴸ_R ⋯ ⊗ᴸ_R Y_s

tensored over k with S_{w_s} and all H_{w_j,v_{j+1}}.
Here (v_j,w_j) are the endpoints of a_j, and Y_j
abbreviates Y_{a_j}. This follows by separating the
two tensor factors of G, using projective resolutions
in the middle R-actions and the displayed resolutions
at the D-junctions. In particular every surviving word
is a walk, and apart from possibly its first edge is
executable. Conversely every executable walk survives.
Apply S_{v₁}⊗ᴸ_D− at the left endpoint to recover
the nonzero product of all Y_j together with the
matching factors and S_{w_s}.

Consequently for the supremum h of run lengths and
the supremum m of surviving word lengths we have

    4h ≤ m ≤ 4h+7,      m ≤ gl.dim A ≤ 8m+7.

Indeed each run lifts, and beyond the first edge one
can lose at most three edges at either end in taking
whole instructions. The reserved symbol proof identifies
these whole instructions with actual runs. The second
pair of inequalities is the square-zero path rule
of §4 of the machine proof, now with gl.dim G≤7.
This proves the claimed test for finite global
dimension, including the Σ⁰₁ and growth assertions
by the same effective argument as in that proof.
In particular a computable bound would allow a
resolution test over the prime field up to the bound.

## 3. The auxiliary tests

In a cyclic trace one contracts **all** S against W.
This is justified by the same separated resolutions or
by taking the trace over D first in §6 of the machine
proof. A cyclic mismatch kills the trace. Otherwise
we have the derived trace of the Y product over R,
tensored with the H factors. This trace is zero by
the cyclic reduction in that section. Indeed a closed
walk surviving all repetitions would give an infinite
periodic sequence of whole instructions after rotation.
Thus the marked Hochschild complex argument there applies
without change. The directed G supplies precisely the
36 classes in degree zero.

Write C_X=(dim e_i X e_j) for vertex components. The
map induced by tensoring with I on right projective
classes has matrix T=C_I C_G⁻¹. Since each product
of two I_a has an inner H factor of Euler characteristic
zero, we have **T²=0**. Give each vertex height ℓ
equal to the sum of the vertex numbers in the two
B factors and 3 minus the vertex number in D.
Heights lie in [0,7]. Use grading ℓ(i)−ℓ(j) on
e_i G e_j and 8+ℓ(i)−ℓ(j) on e_i I e_j, compatible
with multiplication. With Δ=diag(t^ℓ(i)) the graded
Cartan matrix and its inverse are

    C_A(t)   = Δ (1+t⁸T) C_G Δ⁻¹,
    C_A(t)⁻¹ = Δ C_G⁻¹ (1−t⁸T) Δ⁻¹.

The determinant is one since C_G is unitriangular in
vertex order and T nilpotent. The inverse is polynomial
by the determinant and has degree at most 15 by the
displayed formula.

The quiver is connected since that of G is. The right
D-top of each S occurs only at vertex 0, while vertex
0 of every W is in its left D-radical by surjectivity
of x₁. Thus there are no loops. In a nonzero radical
product with a factor in I there is just one such
factor. The passive B permits at most two surrounding
radical factors in all and the right D at most one.
For F on the active stack the active B permits at
most two on each side, with at most one further factor
from the left D since W is then supported at 0 and 1.
For U the active B on the left permits at most two.
Starting at vertex j on the left of W, the left D
permits at most j, and the right active B at most
3−j because term i of U uses Q_{2−i} on the right
and i is j or j−1 here. The actions commute across
these counts. Thus at most eight radical factors
surround the one from I. This gives the stated
Loewy bound.

## 4. The two little dimensions and growth

Suppose e does not halt. Use a finite halting run
of length q, with q arbitrarily large as in §3 of
the reserved symbol proof. Prescribe the prefixes on
the initial stacks by the right R-complex X of that
section, in degrees 0 through 4l for l≤q. At initial
control v take X⊗S_v and inflate. The path recurrence
applies to this complex. Formula (1) now evaluates
every edge, including the first. Thus there are
surviving products of length 4q and a finite bound
on all surviving lengths. The surviving product at
4q comes with 4q matching factors k⊕k[1], and the
remaining nonzero complex has nonnegative homology
degrees.

Therefore the highest semisimple tensor degree is at
least 8q and finite. Truncating the minimal resolution
at 4l as in the reserved symbol proof gives an ordinary
right module of finite projective dimension at least 4q.

For the left side take the terminal test Z with reserved
symbols in §4 there, and terminal control w. Use the
inflated left module W_w(Z) where Z is in degree zero
and we keep only the left R-action. Every required
run gives a nonzero product by testing at its initial
label. Conversely, in a surviving product dropping the
first edge gives an executable suffix with the required
terminal conditions by (1). Losing up to three more
edges may be necessary to obtain whole instructions.
The terminal interval argument there therefore bounds
all these lengths, and hence the projective dimension,
which is at least 4q. This proves both little as well
as both big assertions.

For clarity, the uniform exponential lower bound
in §5 there also carries over. In that proof (3)
now holds with r−1 factors for r≥1 directly by the
r−1 inner H factors of (1), regardless of the word.
The stable range (4) there is t≥8r+1 since gl.dim G≤7.
Use r=⌊n/9⌋ and m=r−1 in the binomial estimate there.
Thus on either side, for suitable c>0, λ>1 independent
of the field, the nth Betti number of every nonzero
finite module of projective dimension at least 2n
is at least cλⁿ. The same syzygy argument rules out
nonzero periodic singularity objects.
