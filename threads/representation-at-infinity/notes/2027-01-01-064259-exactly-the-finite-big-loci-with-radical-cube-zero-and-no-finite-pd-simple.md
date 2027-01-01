# Exactly the finite-big loci with radical cube zero and no finite-pd simple

Date: 2027-01-01T06:42:59+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let R=ℤ[t₁,…,t_d]. Consider families of finite-dimensional
algebras in the following form. Use a finite set of orthogonal
vertex idempotents with sum one, the corresponding split
algebra S in degree zero, and fixed finite free spaces of
arrows and length-two elements in each corner. Use products
of arrows into the length-two spaces, surjective jointly,
with all longer products zero. Work over R and take fibres
over fields. Write J for the radical of a fibre. Thus J³=0,
J/J² is the arrow space and J² the specified length-two
space. Assume that **every simple left module has infinite
projective dimension** in every fibre.

Write f,B for the little and big left finitistic dimensions,
and d₀,D for the corresponding suprema restricted to modules
annihilated by J², including zero in both suprema. Then

    d₀ ≤ f ≤ d₀+1,                     D ≤ B ≤ D+1,

by taking first syzygies.

**Theorem.** For every n≥1 the conditions d₀≥n and D≥n
are effectively open in Spec R. In particular if B is finite
at one point then it is bounded on its entire closure by
D+1 at that point. The analogous assertion holds for f.

Moreover the loci B<∞ in these families are **exactly the
computably enumerable unions of closed algebraic sets**.
For the converse one may always use one connected split basic
table with two simples, entries affine linear over ℤ, f=2
and both right finitistic dimensions zero. One even has B=D
in this construction.

Here points always mean prime ideals, with values computed
over the residue field or any extension. A closed algebraic
set is given by a finite list of integer polynomials required
to vanish simultaneously. The union is allowed to be empty.
The two proofs below use at proved/agent level the
[algorithms with radical square zero on the module](2027-01-01-062358-computing-both-finitistic-dimensions-within-one-when-the-radical-cube-vanishes.md)
and the [weighted transducer](2027-01-01-063409-fixed-multiplication-tables-with-prescribed-jumps-of-the-big-finitistic-dimension.md)
with its [two-simple realization](2027-01-01-063144-the-big-finitistic-dimension-is-undecidable-on-two-simples-with-radical-cube-zero.md).

## 1. Constructibility of both tests

For either size class the indicated inequality is equivalent
to existence of a module annihilated by J² of pd exactly n,
by syzygies. Such existence is unchanged by field extension.
For arbitrary modules use the test by Tor with S, since the
radical commutes with extension. For finite modules use also
specialization of a finite witness to a finite extension
by Zariski's lemma, then restriction. This is §1 of the
algorithms cited above.

Those algorithms give **constructible** tests, uniformly in
the multiplication constants and characteristic. To spell
out the uniformity, the number of spaces and all dimensions
in the initial linear tests are bounded in terms of the
table size and n. The choices of a minimal resolution of S
through degree n+2 use just polynomial equations and ranks
in those bounded dimensions. The auxiliary bipartite quivers,
their finite-dimensional path algebras and the modules U,P,Z
therefore have bounded dimensions.

For arbitrary representations the reduction to orthogonal
bricks takes at most the square of the initial dimension
many changes, by the decreasing sum of squares. Choices of
maps, kernels, cokernels, and the stop test use only bounded
matrices. The trace quotient process on the path algebra
takes at most its dimension many strict changes. The last
test uses submodules of a bounded module and finite Ext¹
tests. The infinite universal extension is needed only for
the proof of that criterion. For finite representations,
the possible sign patterns and supports in §4 of that proof
are a bounded finite list with a rational feasibility test
independent of the field. All other tests, including flags
and absence of given submodules, again have bounded dimensions.
Thus both results are first-order formulas over algebraically
closed fields in the given table entries. Quantifier elimination
for algebraically closed fields gives constructible sets,
effectively even with unspecified characteristic. For example
one may search the recursively axiomatized theory of
algebraically closed fields for proofs of equivalence with
quantifier-free formulas. Elimination works for this theory
since the characteristic is already determined by the
quantifier-free type of the prime ring.

## 2. Lifting from a special fibre

The essential point is lifting **arbitrary-dimensional**
modules while retaining a nonzero top Tor group. Let
𝔭⊆𝔮 be primes, L=(R/𝔭)_𝔮 with maximal ideal 𝔪,
residue field k and fraction field K. Suppose a module Y
on the k-fibre satisfies J²Y=0 and has pd exactly n.
Grade it in degrees zero and one using a vertexwise
complement of its radical, putting the radical in degree one.

Its graded minimal projective resolution is linear. Indeed
the kernel of its graded projective cover is inside the
radical and contains the whole second radical power of the
cover. That second power is annihilated by J. If any of it
survived modulo the radical of the kernel, a simple would
split off the kernel by projection on its top. This is
impossible by finite pd. Thus the radical of the kernel
is exactly the second power and the kernel is generated
in degree one. Repeat for the kernel. Minimality therefore
gives

    Tor_j(S,Y) concentrated in internal degree j.                       (1)

This uses the simple hypothesis only at 𝔮.

Lift each of the chosen vector spaces to the 𝔪-adic
completion of a free L-module on a basis. Lift the arrow
actions between degree zero and degree one by column-finite
matrices over L, and extend continuously. Put every other
positive-degree action zero. This gives a module Ỹ over
the L-algebra, since all two-arrow products act by zero.
For any set I write

    E(I) = lim_r (L/𝔪^r)^{(I)}.

Reduction in the argument below means projection to the
r=1 quotient. With the filtration by the kernels of these
projections at each r, a continuous linear map between such
spaces inducing zero on reduction increases the filtration
by at least one. Indeed the r-th kernel is the closure of
𝔪^r L^{(I)}, by approximation with finite sums. In particular
a lift of an isomorphism is invertible. Lift its inverse
by a column-finite matrix and correct the composites by
the convergent geometric series. This argument applies
to bases of every cardinality.

Use the reduced bar complex over the vertex algebra
to compute Tor with the right vertex quotient. Its terms
over L are

    J_L^{⊗_{S_L} j} ⊗_{S_L} Ỹ,

where J_L is the positive-degree part. After projection
to k or extension to K this is the usual complex computing
the indicated Tor, by the relative bar resolution over a
split semisimple algebra. In each internal degree w it
is a finite complex, with j≤w. Every term is a finite sum
of spaces E(I), by the fixed bases of the positive-degree
corners. The differentials are continuous and the reduction
is the original complex over k.

In the complex of degree w over k choose bases splitting
the differentials into identity disks and the homology.
Lift these changes of basis as above. Each disk block is
still invertible over L, so one may eliminate it by block
row and column operations. The adjacent differentials are
zero on the resulting disk by the complex identities. The
reductions on the remaining terms are unchanged since the
cross terms were zero after reduction. There are only
finitely many degrees, using the entire isomorphism block
at once between consecutive terms. What remains, by (1),
is precisely one completed free space in degree w on a basis
of the homology there, possibly zero.

Every nonzero such space stays nonzero over K, since each
chosen basis vector spans a copy of L by the Krull intersection
theorem for the Noetherian local domain L. Thus the lifted
module over K has the same vanishing and nonvanishing in
each bidegree. In particular it has pd exactly n. When Y
was finite, Ỹ uses finite free spaces over the completion
of L. To keep a finite witness, choose a prime of this
completion lying over zero in L. Such a prime exists since
localizing at the nonzero elements of L gives a nonzero
ring. Tensor the split complexes over the completion with
the residue field of that prime. All eliminations for finite
spaces are linear over the completion, and the surviving
spaces are finite free over it. This gives finite pd exactly
n on a finite module over a field extension of K. Descend
as in §1.

Thus both constructible sets are stable under generization,
hence open. For example the complement is constructible
and stable under specialization, so in each irreducible
component of its closure it contains the generic point
and therefore the entire component. Effectively one can
search lists of polynomials for a closed set equal to that
complement, testing equality by the same elimination as
in §1. Taking the union of D<n over n proves necessity
in the last assertion of the theorem.

## 3. Realizing arbitrary enumerable unions of closed sets

We extend the weighted transducer proof to simultaneous
vanishing of a finite list. Use its extra first step and
all the accompanying letters. At the j-th passage after
the initial word, let a_j=1 at a nonannouncement, and on
an announcement of P₁,…,P_m put

    a_j(z)=∑_{l=1}^m z^{l−1} P_l(λ)

as a polynomial in one additional **formal** indeterminate
over the field of the fibre. Put a₀=1. We will have exactly

    B=D=H+2,          H=min {j≥1 : a_j(z)=0},

using the infinite convention. This realizes precisely the
specified union. The enumerating machine runs indefinitely,
with no further announcements if the enumeration stops.

Use one extra operator letter ξ outside the tape alphabet,
with substitution ξ I_s before adding the fresh letters
of §2 of the weighted proof. It therefore acts on just
the last tensor factor in every normalized trajectory from
degree two onward, by the argument of §3A of the two-simple
realization. The index s here counts all states in the
following modification.

On an announcement, write the list in consecutive delimited
blocks, one polynomial per block, with the signed monomials
of the weighted proof. Use a finite-state choice of exactly
one block l, skipping the earlier blocks and ignoring the
later ones. On the selected block use the three-coordinate
weighted computation of §3 there, initialized and read out
at its two delimiters, giving weight sum P_l(λ). At the
end of every **earlier** block append one letter ξ to the
ordinary deterministic output fragment. No other output
changes. Requiring exactly one selection gives zero paths
for an empty list. As before take the product with the
test for the announcement flag and use a separate ordinary
path for no announcement. All choices and the register
calculation require finitely many states. The resulting
entries are sums of words with affine linear scalar
coefficients, and the initial transition for x is unchanged.

For the upper bound, group the paths in the proof of §4
there by the selected block. Within each group the outputs
are identical **at every letter**. Their common expression
in the lower step, including all insertions from the
compressions, is multiplied by P_l(λ). The only change
to the next configuration word in that expression is
further insertions of ξ. These too act only on the last
tensor factor, so the induction on successive passages
still applies. In particular if all P_l(λ) vanish on any
one of the required announcements then the value is zero,
without any commutativity assumptions on the operators.
The x test and §2 of that proof give B≤H+2 for finite H.

For the lower bound take a trajectory through any index
m≤H as in §3B of the two-simple realization. Tensor the
last spaces with the countable-dimensional k-algebra

    k[z, a_j(z)⁻¹ : 0≤j<m] ⊆ k(z)

and let ξ act by z, tensoring the old operators with
the identity. Now all extra insertions act centrally
and each choice of l gives the indicated power of z.
Consequently the operator x at step n≤m equals the
projection onto the all-1 state coordinate times
multiplication by a₀⋯a_{n−1}. The latter is invertible.
Thus the trajectories still pass the test. The extra
initial step in §2B of the weighted proof gives pd m+2.
In that construction M₁, the first map from radical
layers to second layers, is surjective as well. Indeed
the degree-one data satisfy (8) and all tests there, and
the prescribed δ₂ is onto, the precise surjectivity
condition on the remaining rows. Hence J² of the degree
zero term lies in the image of the differential. The
cokernel is annihilated by J², proving the same lower
bound for D.

The preceding-index conventions are those of the weighted
proof, where the passage from x has index zero. The first
unusable announcement thus has index H, allowing trajectories
through index H itself. We may use m≥1 throughout. The finite
pd-two witness still uses zero for ξ and for all added reset
letters. The extra word rows have the same independent
pivots as before. Placing the affine scalar coefficients
only in the final sums gives the required table over R with
the same corner bases in all fibres. The arguments for
infinite pd of both simples, little dimension two, both
right dimensions and connectedness are unchanged.
