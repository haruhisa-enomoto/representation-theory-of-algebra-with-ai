# A fixed multiplication table with one parameter for successive dimension losses

Date: 2026-12-24T05:19:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work in characteristic zero. The point of this note is that a
finite system of matrix relations can prescribe a **sequence** of
restrictions at successive steps of a resolution. Its arithmetic
inputs can be separated from the size ratios seen on that resolution.

## 1. The input and output

Use ℕ={0,1,…}. Fix a universal effective list W_e⊆ℕ³ of computably
enumerable sets, with effective padding giving arbitrarily large
indices for the same set. One can use machine codes paired with a
dummy integer. For a constant integer L≥2 chosen once below put

    F_e(b,j)=L+min {z : (b,j,z)∈W_e},

setting a missing minimum to infinity. For each b start at j=0
and read entries in order, stopping at the first infinite entry.
Call the number of entries read H_e(b), possibly infinite. Define

    H_e=sup_b H_e(b),
    w_m(e)=sup_{b,r : r+m≤H_e(b)} ∏_{j=r}^{r+m−1} F_e(b,j)^{−1}.

The empty product is one and empty supremum zero. The w_m are
submultiplicative. Write ρ_e=lim w_m(e)^{1/m}.

**Theorem.** There is a unital associative multiplication table
of fixed dimension, with coefficients in ℤ[t], with the following
properties on evaluating t=e at all sufficiently large integer
indices, over **any** field k of characteristic zero. The algebra
A_e is connected split basic, has radical eighth power zero, both
right finitistic dimensions zero and Δ=0. Write b_n(A_e) for the
supremum of |Ωⁿ X|/|X| on nonzero finite left modules of finite
projective dimension, with |−| the k-dimension.

There is a fixed a≥3 such that

    a H_e ≤ findim A_e ≤ a H_e+C,                                      (1)
    r_f(A_e)^a = ρ_e (1+r_f(A_e)),                                     (2)

where findim is the left little dimension and r_f=lim b_n^{1/n}.
Here C is uniform. In particular (1) includes equality of the
two infinitude conditions. Furthermore for n≥N and m≥0,

    b_n(A_e) ≤ K^n w_{max(0,⌊n/a⌋−N)}(e),       b_{am}(A_e) ≥ c w_m(e)     (3)

with positive constants independent of the index. Nonzero
two-sided orbits in the finite-pd cone exist precisely when
r_f>0, and none can end at a projective profile.

There is also a family for each integer p≥1 with (1) and (3) and

    r_f(A_e)^a = p ρ_e                                                  (4)

instead of (2), without the last assertion on orbits. One can
use the same L and the same a across all these choices, increasing
a sufficiently if desired. This version allows the dimension to
depend on p.

## 2. Forcing nonnegative integers

We use the Davis–Putnam–Robinson–Matiyasevich theorem, in the
precise form stated by H. Pasten, [arXiv:2012.14054v3](https://arxiv.org/abs/2012.14054v3),
arxiv-source.tex lines 248–252. A computably enumerable subset
of ℕ^r is the projection of the nonnegative integer zeros of one
integer polynomial. Compare [the earlier polynomial test on Ext](../../auslander-reiten-counterexample/notes/2026-12-06-181747-an-integral-frobenius-algebra-whose-extensions-count-polynomial-solutions.md)
in the Auslander–Reiten thread. Here we use one polynomial P with

    (b,j,z)∈W_e  ⇔  ∃y₁,…,y_s∈ℕ,  P(e,b,j,z,y₁,…,y_s)=0.                (5)

To test one integer operator v, use a triple A,B,H commuting with
v and impose

    ABA=A,       BAB=B,           [H,A]=A,         [H,B]=−B,
    H(1−AB)=0,                   (H−v)(1−BA)=0.                        (6)

Here brackets are additive commutators. Over an algebraic closure
restrict to any nonzero generalized v-eigenspace of a finite module.
Both AB and BA are idempotents commuting with H. Every nonzero
H-weight has a predecessor one lower, since its space lies in
the image of AB, so the B map is injective on that space. Thus
all H-weights are nonnegative integers by finiteness and
characteristic zero. On a highest weight A vanishes. There H=v
by the last relation. This forces the chosen v-eigenvalue to be
a nonnegative integer. Conversely any scalar v=n∈ℕ works on
n+1 coordinates, using weights 0,…,n and adjacent forward and
backward unit shifts, zero at the missing ends. It works also
on any multiple of n+1.

## 3. One finite presentation

We use the [factorial construction](2026-12-24-044820-an-exact-corner-functor-with-factorial-loss-of-dimension.md) with some
changes. In this section write λ for the variable called b in (5)
to avoid confusing it with the block encoding. Keep s₀,t₀ as
the partial inverses called s,t there. Use

    E=t₀s₀,       U=s₀t₀,      [h,s₀]=s₀,       [h,t₀]=−t₀.

Use a central letter λ and the letters z,y₁,…,y_s. Require h and
these arithmetic letters λ,z,y_i to commute pairwise. Use a copy
of (6) for each arithmetic letter, with each triple commuting with
all arithmetic letters and with h. Impose

    h P(t,λ,h−1,z,y₁,…,y_s)=0,                                          (7)
    [x,y]=h(1−(L+z)U).                                                  (8)

Require h to commute with all generators except s₀,t₀. Require all
arithmetic letters to commute with x,y,U. No commutation with the
three block letters is needed for z,y_i. The indeterminate t is
a scalar. All relations are finite and polynomial.

Use the block encoding of Sections 1–2 of the cited construction
on U and all generator letters except s₀,t₀. Choose a fixed L≥2
with L² at least the number of entries of this list, including
the three block letters. In that encoding replace three blocks by
L and c²b² by c^{L−1} b^{L−1}. In detail, with b,c,d the three
letters use p_i=w c^{α_i} d b^{β_i} w, w=c^{L−1} b^{L−1}, for
distinct pairs in {0,…,L−1}². For list entry Z_i impose

    s₀ Z_i=p_i s₀,                Z_i t₀=t₀ p_i.

The resulting substitution σ sends the unit to E and each
generator to its compression by E. This is multiplicative for
the same reasons as there, since all encoded letters commute
with E, the product for U compresses correctly, and the shift
relations for h compress. Centrality of λ is preserved. There
is a character killing E, given by zero on all generators.
This uses the factor h in (7).

## 4. Exactly the required ratios

Specialize t=e. For a finite module work on joint generalized
eigenspaces of h and the arithmetic letters. By (6) the arithmetic
weights are nonnegative integers. Denote the h and λ weights by
i and b. The other weights will be denoted by their letter names.
Taking the trace of (8) on each joint space of dimension v gives

    i v=i(L+z) dim U V_{i,b,z,𝐲}.                                      (9)

The trace of the commuting product on the image of the idempotent
is computed on the joint generalized weight, for example by
simultaneous triangularization. When i≠0, (9) forces a nonzero
U-part. The t₀ map on that part is injective and yields h-weight
i−1, keeping b unchanged. Thus every h-weight is a nonnegative
integer, and for i≥1, (7) and (5) imply that F_e(b,i−1)≤L+z.
Every earlier level down to zero is present at that b. In
particular i≤H_e(b).

Write v_{i,b} for the dimensions summed over z and the y_i.
As s₀,t₀ identify the E-part at i with the U-part at i+1, and
the two weights h,λ are compressed by restriction, we obtain

    v_{i,b}(T V) ≤ v_{i+1,b}(V)/F_e(b,i),         T(V)=EV via σ.

At a missing entry the numerator vanishes. Thus every finite module
terminates, T^{H_e+1}=0 on these modules if H_e<∞, and the c_m
of the [realization theorem](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) satisfy c_m≤w_m(e).

Conversely take a finite initial interval of length q≤H_e(b).
At each h-level i=1,…,q choose the minimum z and witnesses y_i
in (5) at j=i−1. Use b as constant λ throughout. On level zero
take z and the y_i zero. Take the initial dimension divisible by
all v+1 needed for (6) at all these levels. Use F_e(b,i−1) copies
of the preceding space at level i. Realize (6) independently on
these spaces with the prescribed scalar weights. Use the first
block inclusions and projections for s₀,t₀. On q' blocks at
level i>0, x shifts forward and y shifts back from position
j≥2 with coefficient i(q'+1−j), indexing from one. These give
(8). Use zero x,y on the initial space. Encode the previous
operators in d using b,c as forward and backward shifts on the
first L copies, zero elsewhere, taking all three zero initially.
All letter relations hold, including the centrality of λ since
its value is the same scalar throughout. All matrices can be
taken rational. Applying T deletes the last level.

This proves that the supremum of the last nonzero index of T
is H_e. For q=r+m compare the sum of the dimensions up to level
r with that up to level q. Each sum lies between its last term
and L/(L−1) times the last term. Thus

    (1−1/L) w_m(e) ≤ c_m ≤ w_m(e).                                     (10)

The initial dimension, however large it has to be, has canceled.

## 5. One fixed dimension and polynomial entries

Apply the realization over the rational function field ℚ(t).
For (2) use identical actions. For (4) use the [second action
through the character](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md). The two diagrams can be
shifted independently so the integers d+1 for (2) and d for (4)
agree, denoted by a. Multiplicity p in (4) is introduced after
the diagram lift and does not change that integer.

Here are details ensuring one can specialize these constructions.
The conversion to quadratic presentations uses finitely many named
intermediate products. The three-level algebra uses bases in finite
path spaces modulo the homogenized relations. The row reductions,
expression of the relations in the chosen bases and the converse
expressions are valid outside the zeros of finitely many nonzero
denominators. The mark cones, complexes, homotopies, summands and
finite Verdier fraction identities of Section 3 of the realization
can likewise be kept over a localization of ℚ[t] inverting one
nonzero polynomial. Indeed each denominator there has a finite
certificate by construction of its cone from the marks by shifts,
cones, sums and summands. Express the isomorphisms, homotopies
and summand identities in those constructions by finite matrices
of paths. Clear their denominators too, including those for the
diagram lift and for the null homotopies used to impose relations
strictly. This preserves the proofs of those identities after any
remaining specialization. In particular it preserves the claimed
actions on **all** specialized local modules. A dimension count on
generic modules alone would not give that conclusion.

The ordinary algebra is obtained by finite sums, matrices and
tensor products. Apply the [one additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md)
also over ℚ(t), using the split vertex quotient. Thus the result
has a basis consisting of orthogonal vertex idempotents and a
radical basis in their corners. Scale every radical basis element
by the same nonzero integer polynomial clearing the remaining
multiplication constants. Products of two radical elements have
no semisimple part, so the new constants are integer polynomials.
The unit and vertex actions are unchanged. Associativity and the
radical eighth power bound are polynomial identities. This gives
the promised table, isomorphic to the preceding constructions
except possibly at finitely many scalars. We need only all
sufficiently large indices. The extra vertex gives the other
assertions on the algebra.

Finally (1) follows from the terminal test and the fixed strip
estimate of Sections 5–6 of the realization. More explicitly a
nonzero T^m gives pd at least am, and paths contributing to high
homology have length ≤H_e and total shift ≤a H_e+1 in either
construction. The remaining strip width and the global dimension
of the auxiliary base are fixed. The size bounds there give (3)
by (10), and the extra vertex changes the upper bound by at most
one index and a fixed size factor. The constants are uniform
since all vector space dimensions, shift ranges and numbers
of terms in the fixed tests are bounded in this family. Taking
roots as in the respective realization proofs gives (2) and
(4), and the [moment measure](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md) proves the
assertions on orbits in the identical-action case.
