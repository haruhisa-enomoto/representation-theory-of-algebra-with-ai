# The substitution is an irrational rotation with split orbits

Date: 2026-12-16T14:21:20+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

For the [punctured torus of the self-embedding](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md)
keep the vertex order p,b_r,…,b₁ with p the source and b₁ the
sink t. Write z_i for the common multiplicity at b_i,
s_j=Σ_{i≤j}z_i and σ=s_r. Put

    λ+λ⁻¹=σ+2,     λ>1,     δ=λ⁻¹,     α=1−δ,     β=λ−1.

The ordered substitution θ sends p to p b_r^{z_r}⋯b₁^{z₁}
and b_i to the same word with one extra b_i in its block. Write
T₀ for the matrix of letter counts with source columns.
Use any field k, the [coherent heart 𝓗](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) and
the [infinite predecessor ring E](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) with
nilpotent radical J. Let D_∞⊂E denote the increasing union of
scalar matrix rings on finite paths of the multiplicity graph.

**Theorem.** Take the rotation

    R(y)=y−1                on the circle ℝ/λℤ.

Split each point of the r orbits of 1+s_j/α, 0≤j<r, into a left
and right copy. Use the resulting compact ordered circle X and
the natural lift of R. The subshift of θ, including its order
of reading, is conjugate to (X,R). It is also the space of
infinite paths extending the scalar matrices of E, with the
successor in the ordered towers as action.

Consider the ordinary algebraic crossed product

    𝓡 = LC(X,k) ⋊_R ℤ

of locally constant functions and the rotation. The rings E/J
and 𝓡 have faithful representations by row- and column-finite
operators on the same set of orbits of full measure. In these
representations one has

    (E/J) ∩ 𝓡 = D_∞.                                                 (1)

This intersection is exactly the algebra obtained by breaking the
orbit at the move 1⁺→0⁺. In particular the elementary rotation and
its inverse are absent from E/J. For the original presentation
E/J is strictly larger than D_∞, and it is **not** von Neumann
regular. This already holds without adding any automaton definitions.

Moreover, for the torus T² marked at P={P_j=(−s_j/σ,0):0≤j<r},
there are identifications

    K₀(𝓗) ≃ H₁(T²∖P;ℤ),            K₀(E) ≃ H₁(T²,P;ℤ).

The integral pairing of the two ordered groups is geometric
intersection. The positive cones are given by periods of the two
eigenforms. The degree twist on 𝓗 and the embedding acting on
E-projectives both act by the **same** torus map on these two
homology groups. The lengths in the rotation model give precisely
the ranks of path idempotents.

For background on substitution systems and stationary ordered
Bratteli diagrams see [Durand–Host–Skau](https://arxiv.org/abs/0807.3621v1),
local section3.tex lines 10–30 and 71–87. For orbit breaking compare
[Deeley–Putnam–Strung](https://arxiv.org/abs/2012.10947v1),
local arxiv-source.tex lines 133–135. We use finite sums over the
given field and give direct proofs.

## 1. An induced rotation

Set I_p=[0,1) and I_{b_i}=[1+s_{i−1}/α,1+s_i/α). The last
endpoint is λ, since αβ=σ. On X take the clopen intervals
from the right copy of the lower endpoint to the left copy of
the upper one. This convention also applies at 0. The r indicated
orbits are distinct because 1/α=(λ−1)/σ, λ is irrational, and the
partial sums differ by less than σ. The endpoint 0 is in the
orbit of 1. Splitting this countable dense set gives a compact
metrizable zero-dimensional space: cut at 0 into an ordered
interval from 0⁺ to λ⁻, with the order topology and both copies
of each interior split point. The order is complete and the
clopen intervals above, allowing all split endpoints, form a
countable basis. Normalized Lebesgue measure lifts uniquely since
the exceptional fibres form a countable null set.

To see the return directly, use the horizontal flow on the
[rectangle partition](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md#2-two-rectangles-and-a-single-forbidden-pair).
In the eigen-coordinates u=αx+y, v=−βx+y take as transversal
the entry walls of the two rectangles [0,α]×[0,1] and
[−1,0]×[0,β]. Parametrize the first by v, the second by 1+v.
The lattice vectors are (α,−β) and (1,1). After crossing the
first rectangle the coordinate increases by β, and after crossing
the second it decreases by 1. This gives exactly R. Cutting the
second rectangle at the marked levels gives the I_{b_i}.

The torus map multiplies u by λ and v by δ. It sends the
transversal to its initial part [0,1) by y↦δy: for the second
wall translate the image by (α,−β)+(σ+1)(1,1) to see this.
Here y denotes the transversal parameter. This dilation sends
the split set precisely onto the split set in that part, using
the two one-sided endpoints. Indeed δ preserves ℤ+λℤ invertibly,
and

    (1+s/α) − δ(1+s/α) = s+α ∈ ℤ+λℤ.

By the [crossings of the cut rectangles](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md#3-cutting-at-the-marked-points)
the successive visits from δy until just before δR(y) read θ(i)
for y∈I_i. This is the first return since only the first letter
is p. Equivalently the return time is σ+1 on δI_p and σ+2
on every other δI_i, as follows also by subtracting 1 successively.
All the one-sided statements extend by continuity from unsplit
parameters.

Consequently the partitions into towers

    R^l(δᵐ I_i),             0≤l<|θᵐ(i)|,       all i               (2)

are nested. Tower i is read as θᵐ(i) from its base. The next
tower for j stacks exactly the towers listed in θ(j), with the
bases restricted to smaller intervals. These are partitions of X
by the first return property and recurrence of the rotation.
They generate the topology. To check separation at the two copies
of a split point, their itineraries under the initial partition
differ at the time they reach a cut. The finite towers determine
each fixed finite portion of an itinerary for sufficiently large
m: across the top or bottom the adjacent towers share the first
|θ^{m−1}(p)| and the last |θ^{m−1}(b₁)| letters respectively.
Distinct underlying circle points are separated by some translate
of the initial partition by density of the irrational rotation.
Compactness now gives the basis assertion. This argument identifies
the itinerary space with the substitution subshift: every word in
a tower occurs, and any finite window also occurs inside a large
tower by moving its starting point off the shrinking base and
its finitely many nearby translates. For this last assertion one
may first choose an unsplit point in the open cylinder of the word.

A level in (2) is a path i₀←⋯←i_m=i, with the edges distinguishing
repeated occurrences. Tower refinement appends the edge specifying
the copy of the old tower. Thus X is the path space. A level
has measure δᵐ |I_i|/λ. The columns (|I_i|/λ) form the normalized
right Perron vector r₀ of T₀, so this is precisely the rank assigned
to its matrix unit.

## 2. Operators on paths

Let X₀ be the set of paths visiting both t and p infinitely often,
discarding the split orbits. This is a conull set. Indeed the
conditional probability of either next label, given a prefix
ending at i, is T₀(i,j) (r₀)_j/(λ (r₀)_i) for label j. These
probabilities have a positive common lower bound. The measure of
avoiding a given label for l steps decays geometrically. On X₀
changing a finite prefix preserves the set. Tail equivalence
there is precisely orbit equivalence: two levels of the same
tower with the same tail differ by an integer rotation, and
neighbours are eventually in the same tower since the decreasing
bases shrink to 0⁺. This also proves R-invariance of X₀.

Use the vector space with basis X₀. A scalar matrix unit on paths
of length m, from one prefix to another with the same last label,
is the corresponding rotation between levels of the same tower,
zero elsewhere. Thus D_∞ acts by finite sums of rotations with
locally constant coefficients, and contains all locally constant
diagonals. These actions are faithful. For the crossed product
use density of X₀ and the absence of periodic points.

An element a of E represented at level m has entries in e_i A e_j
with i,j the last labels of the output and input prefixes. To act
on a basis column, pass to a later level at which that column ends
in t. Then all its entries are scalar and end in t, since t is a
sink and e_t A e_t=k. They act by prefix replacements. Later
levels only repeat that column with the same continuations.
This defines the action. For any finite product a common level
with last label t suffices, proving multiplicativity. Each row
is also finite, by stopping at p on the output, since p is a
source. In both directions the stopping rule depends only on a
finite prefix near each path and has an exponentially decreasing
tail in the preceding measure. In particular the action stays
within each rotation orbit.

The kernel is J: the entries with zero scalar reduction at every
stage act by zero. If a scalar entry survives at some stage, take
a path in X₀ extending that input prefix. The output with the
same continuation has exactly that nonzero coefficient, since
the scalar entry repeats and the other output prefixes are
disjoint. This proves faithfulness on E/J.

## 3. Which finite sums of translations occur?

Write an element of 𝓡 as a finite sum of moves y↦R^l y with
coefficient f_l(y). The coefficients are locally constant. Say
it respects the cut if for every l its coefficient is zero
on each point R^a 0⁺ for which a and a+l lie on opposite sides
of the cut between −1 and 0, that is,

    a<0≤a+l      or      a+l<0≤a.

This is exactly D_∞. Moves within a tower respect the cut.
Conversely for l fixed, all starts at which a move crosses a
boundary between m-towers lie in finitely many translates of
the m-base shrinking to the corresponding cut points. For large
m the coefficient vanishes at all these starts. Refine further
to make it constant on each level of (2). The resulting moves
are scalar matrix units in those towers.

Now suppose the sum acts by an element of E/J. Represent that
element by matrices at every sufficiently large level m.
A transition from a prefix with last label j to one with last
label i **earlier** than j in the directed order has coefficient
zero, since e_i A e_j=0. This holds on the actual path action,
as later expansion of a zero entry gives a zero block.

Suppose first that f_l is nonzero at a forward crossing
R^a 0⁺ with a<0≤a+l. At level m take consecutive towers with
labels t then p. Such neighbours occur because all the words at
the next level end in t and start in p, and one may use a boundary
inside a yet larger tower. Take a point of X₀ at the indicated
offset a from this boundary, meaning a steps from the start of
the p tower. For large m its coefficient is nonzero since that
start is in the shrinking base. All tower heights tend to infinity,
so the move is from label t to p, forbidden by directedness.
For a backward crossing with a+l<0≤a choose consecutive towers
p then b_r, present inside the next tower. The move is then from
b_r to p, again forbidden. In both cases such a point of X₀
exists since the prescribed levels and continuations form a
nonempty open set. No other translation can cancel this entry,
since the rotation is free. This proves (1).

## 4. The other half of surface homology

Use coordinates x,y on the torus before taking eigen-coordinates.
As in the surface calculation the basis p,b₁,…,b_r of the first
group consists of a positive horizontal circle away from the
marks and positive vertical circles in the successive gaps.
For the second group take the upward circle at x=0 and the
oriented horizontal segments from P_{i−1} to P_i travelling in
the negative x direction, with P_r=P₀. Their intersection matrix
with the first basis is the identity. The segments generate the
relative endpoints and sum to a horizontal circle with negative
orientation. Together with the vertical circle they form a
basis, also by the relative homology sequence.

Thus the [two orders on classes](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#5-the-two-orders-on-classes)
are identified by intersection: the twist acts by T₀ on the first
basis and F on projective E-modules by (T₀ᵗ)⁻¹ on the dual basis,
the action of the same orientation-preserving map. The periods of
du=α dx+dy on the first basis are α,1,…,1. The periods of
dv=−β dx+dy on the relative basis are 1,z_i/α, since β/σ=1/α.
These are the interval lengths above. Integrals of the constant
forms on relative classes are well-defined since the marked set
is discrete. The two cones are zero together with the integral
classes of strictly positive respective period.

## 5. A rank already outside the relative lattice

Use the [original paths](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3)
with scalar parameter zero. Choose an individual scalar unit
g:p→t on old label t, and l:p→c with

    F(l)=l[b_L]+g[y]

in the notation there, with y distinct from b_L. Such g is one
of the original t coordinates in the families g_{z,t}.
On F X, the images of l and g, viewed as maps out of (FX)_p,
use disjoint input coordinates, the old p and t respectively.
Also rank g on F X equals dim X_t. Consequently with
a_m=rank of l on Fᵐ S_j,

    a₀=a₁=0,             a_{m+2}=a_{m+1}+(T₀ᵐ)_{tj}.

Indeed the two output rows in the formula for l have independent
inputs after substituting one further time. The [limiting rank](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#3-the-rank-estimate)
is therefore

    rk l = (r₀)_t / (λ(λ−1)) = 1/(σ λ²),

since z₁=1. The projective rank group of E and E/J is

    λ⁻¹ℤ + β⁻¹ℤ = ℤ + (β/σ)ℤ.

This uses λ⁻¹=σ+1−β and β⁻¹=β/σ−1, with unimodular change
of generators. But λ⁻²=(σ+2)λ⁻¹−1, so dividing by σ gives
constant coefficient σ+3+1/σ in the rational basis 1,β/σ.
This is not integral since σ>1. If the image of l in E/J had
an inner inverse u, the idempotent lu would have the same rank
by the two product bounds. This is impossible. Since every
element of D_∞ has an inner inverse within a finite product of
matrix rings, (1) also proves that this l is outside 𝓡.
