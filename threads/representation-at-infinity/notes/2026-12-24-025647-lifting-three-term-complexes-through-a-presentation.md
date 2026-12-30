# Lifting three-term complexes through a presentation

Date: 2026-12-24T02:56:47+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be a unital k-algebra on a finite list of generators with
polynomial relations f₁,…,f_t of degree at most d, d≥2. Allow
inhomogeneous relations. Use cohomological degrees 0,1,2 and
matrices acting on the left on columns of free right modules.
Thus we can evaluate the same matrices on tuples of vectors
in any left module. The following simultaneous linearization
is useful for studying iterations of a matrix substitution.

**Theorem.** Every three-term complex of finite free right
B-modules is isomorphic, after adding contractible pairs of
free modules, to one with differentials A',B' represented by
polynomial matrices of degree ≤d−1 for which

    B' A'  has entries in span_k{f₁,…,f_t}                              (1)

already in the **free** algebra. No multipliers on the relations
are needed in (1). For a quadratic presentation both maps are
linear pencils, including constants.

If the entries of the original two matrices range over a fixed
finite-dimensional subspace of B, the sum of the new ranks is at
most a fixed multiple of the sum of the old ranks, independently
of the input ranks and matrices. In particular this applies to
every complex at once if B is finite-dimensional.

## 1. Retaining both differentials

Write the given differentials as

    B^a →ᵅ B^b →ᵝ B^c.

Choose polynomial lifts, using the same names. In the free algebra
every entry of βα is a finite sum of terms

    u f_i v

with scalar coefficients and words u,v. Fix l large enough for
all these words and the monomials in α,β. Use the empty word too.
Write ψ for the column of all words up to length l times I_a,
and φ for the row of all words up to length l times I_c. Thus
α=A₀ψ, β=φB₀ for constant matrices and

    βα=φRψ

for a matrix R with entries in the span in (1). Let P be the
matrix of rows, one block for each nonempty word xv starting with
a letter x,

    e_{xv}ᵗ−x e_vᵗ

on the column index of ψ, tensored with I_a. Let Q have columns
e_{ux}−e_u x tensored with I_c, on the row index of φ. We have
Pψ=0, φQ=0. The nonempty word parts are triangular with identity
diagonal. In particular P is a split epimorphism with kernel ψ
and Q a split monomorphism with cokernel φ, already before
imposing the relations.

We claim there are matrices U,V of degree ≤d−1 with

    R−B₀ A₀ = Q U + V P.                                               (2)

To prove it work separately in each scalar position from an
input to an output. The left side is a linear combination of
triples (u,z,v), writing the monomial z in the matrix position
with row u and column v. Here |u|,|v|≤l and |z|≤d, with |−|
word length. The coefficients at all triples giving the same
word uzv sum to zero, by multiplication by φ and ψ. Moving the
last letter of u into z or the first letter of v into z gives
differences of the form Q U or V P, respectively, using a middle
word of length at most d−1 in each move.

All decompositions of any one word of length h are connected by
these moves and their reverses. The possible pairs of outer
lengths i,j lie in the integer square [0,l]² with
h−d≤i+j≤h. First increase their sum to min(h,2l) by moving
letters out of the middle. At that sum pass between neighboring
pairs by first shortening one outer word, then lengthening the
other. If the sum is 2l the pair is unique, and otherwise the
middle was empty before this two-step move. Differences along a
connected graph span all coefficient lists of sum zero. This
proves (2), including the degree bound.

Set

    A' = ( A₀ ) ,               B' = ( B₀   V   Q ).
         ( P  )
         ( U  )

Their product is R. Over B cancel first the isomorphism blocks
of P and then those of Q. More explicitly restrict the input to
ψ and drop the P rows to get the first cancellation. Project
the output by φ and drop the Q columns for the second. At each
step the complementary isomorphism splits off as a disk by
block elimination, since the product is zero. The remaining maps
are exactly A₀ψ and φB₀.

For the size bound choose linear lifts on the given coefficient
space. Products of two lifts span a fixed finite-dimensional
space in the free algebra. Choose expressions as sums u f_i v on a
basis of its intersection with the ideal of relations. Now l can
be fixed independently of a,b,c. If there are s words through l
the new ranks are sa, b+(s−1)(a+c), sc. This proves the theorem.

## 2. What homogenizing the matrices gives

For d=2 use the directed three-vertex algebra Λ on 0→1→2
with one copy of each letter on each step, an extra u on
both steps, the slides xu=ux and the homogenized relations.
Homogenization pads on the right with u to make length two.
Replace the constants of A',B' by the respective u arrows.
The result is a **complex** of vertex projectives in degrees
0,1,2 over Λ. Indeed the product slides to precisely the
homogenization of (1). Evaluating on the diagram of a B-module
with identity u gives the original complex up to the split disks.

The same argument uses two consecutive intervals of length h
when h≥d−1 on a line with copies of the letters and u, slides
on every adjacent pair of steps and all equations placed at
every interval of their assigned padded lengths ≤2h. It suffices
that each assigned length be at least the degree of the polynomial.
Represent A',B' by words padded to length h. The product is zero
by sliding every u right and using each equation at the output
end, with all remaining u factors on its right in composition
order. If u acts as the identity on
a common block and all step arrows vanish on and towards the
other blocks, the evaluation gives the prescribed complex on
the common blocks and zero maps on the rest.

## 3. Projective terms with alternating class zero

Let A be finite-dimensional. Suppose P is a finite projective
generator of right A-modules and B=End_A(P). Any three-term complex
of finite right projectives X with

    [X⁰]−[X¹]+[X²]=0       in K₀(proj-A)

can be made a complex of copies of P by adding disks in degrees
0,1 and 1,2. Complete X⁰ and X² to P^a and P^c by adding their
complements also in the middle term. The new middle is isomorphic
to P^{a+c} by the class condition and Krull–Schmidt. All these
sizes are at most a fixed multiple of the original size, by using
the fixed list of indecomposable projectives. Section 1 now applies
to the matrices over B. If one starts with an equivalence of
A-modules with B-modules under which the underlying vector-space
functor becomes P⊗_A−, the needed ring identification follows
immediately. Indeed its algebra of natural endomorphisms on the
B side is B by evaluation on the left regular module, and on the
A side it is End_A(P) by evaluation on A. The arguments work
without any assumption on the characteristic.
