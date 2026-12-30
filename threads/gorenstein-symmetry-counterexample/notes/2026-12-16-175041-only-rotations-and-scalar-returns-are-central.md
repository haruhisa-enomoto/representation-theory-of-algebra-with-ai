# Only rotations and scalar returns are central

Date: 2026-12-16T17:50:41+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [ring K_A of equivariant correspondences](2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md).
Assume the multiplicity matrix T is strictly positive and is not
the one-by-one matrix (1). The graph thus has branching. Let k be
any field and write

    W_rat(k)=K₀(finite-dimensional k-spaces with an automorphism),

with tensor product of the automorphisms. This is the rational
Witt ring. Explicitly its additive group is rational functions in z
with constant term 1, written multiplicatively via
(V,a)↦det(1−za)⁻¹. This follows by factoring polynomials and
taking the simple modules of k[t,t⁻¹]. The ring product uses all
pairwise products of eigenvalues, counted with multiplicities.
For the characteristic-polynomial viewpoint of Almkvist and Grayson
see [Ramachandran](https://arxiv.org/abs/1407.1813v2), local
arxiv-source.tex lines 163–170, with the reciprocal convention
adjusted when necessary. In particular W_rat(k)=ℤ[kˣ] for k
algebraically closed.

**Theorem.** The center of the integral ring of correspondences is

    Z(K_A) = W_rat(k)[u,u⁻¹],                                         (1)

where u is the class of the Morita translation 𝒟₁ and (V,a)
acts by attaching this vector space with its return map to the
identity. On the space of based closed words of length m the element
(V,a)u^j acts by

    tr(a^m) R_m^j,                                                     (2)

where R_m rotates the words. In characteristic zero the center
of K_A⊗ℤ k is the scalar extension of (1).

For the scalar graph category the central classes with a positive
inverse and themselves positive, where positive means represented
by an actual object of the length category, are precisely

    (k,c)u^j,              c∈kˣ, j∈ℤ.                                (3)

In particular modulo the scalar returns the group in (3) recovers
the time direction up to orientation. The proof
of (1) works also for the full shift on b≥2 symbols. In that case
it describes the center for the periodic matrix product operators
of arbitrary fixed finite matrix size, allowing the size to vary
among operators, with the Grothendieck convention of the preceding
note.

## 1. Central classes and individual lengths

By the normalized ring isomorphism of the preceding note we may
work with the scalar graph ring K=K_I, which sends the two types
of classes in (1) to the corresponding graph classes. In the
graph model use the pair representation with one space V at every
diagonal vertex, zero elsewhere, and the map a on every step
(e,e), zero on other steps. Denote it by L_a. Tensoring on either
side has the effect of tensoring the transition matrices with a,
so its class is central. The translation u is also central since
the structure map (4) of the preceding note commutes the translation
past every object. Formula (2) follows from the trace formula there.

At a fixed length m write Ω_m for the set of based closed words.
There is a word of least period m. In the one-vertex case take
one occurrence of a second symbol among m−1 copies of a fixed
loop. With at least two vertices take a loop a at one vertex,
and for m≥2 a trip to a second vertex and back preceded by m−2
copies of a. For m=1 use a. Thus kΩ_m contains the regular module
of the cyclic group of order m as a direct summand.

Since the correspondence matrices span the commutant of R_m,
the matrix of a central class must be of the form

    H_m = Σ_{j mod m} c_{m,j} R_m^j.                                  (4)

For clarity, a map commuting with that full commutant preserves
the regular summand and there commutes with its right regular
action. It is left multiplication there by some group algebra
element. Maps from that summand to the whole space send its
identity to arbitrary prescribed vectors. Commutation with all
these maps forces the same action everywhere. This also proves
uniqueness, with no semisimplicity required.

## 2. A bound independent of the length

Fix a virtual class and its finite list of transition systems.
For every cut s in a word of length m, regard the entries
H_m(γ,η) as a new rectangular matrix indexed as follows. Rows
are the pairs of initial paths of length s, columns the pairs
of final paths of length m−s. Put zero for a concatenation
failing to close. The ranks of these matrices are bounded by
a constant d independent of m and s. In fact each system on
a total state space of dimension b gives rank at most b²:
its contribution is the trace of the product of the two matrices
for the two pieces, extending each transition by zero on the
other states. Sum those bounds.

Suppose (4) holds. Take a nonzero offset of shortest circular
distance s≤m/2. Fix a vertex with loop a. There are arbitrarily
many distinct closed paths w of length s there starting and ending
with an edge different from a, as s tends to infinity. With at
least two vertices take the two-edge return through a second
vertex at both ends and fill the middle with arbitrary concatenations
of aa and this return, using one more a for odd lengths. For a
single vertex take the second loop at both ends.

Use in the two positions of the pair the words

    w a^{m−s},                  a^s w′ a^{m−2s}.

They are rotations of one another only if w=w′, since the run of
m−s consecutive copies of a is unique. When equal their relative
shift is unique, of size s with one of the two signs. Interchange
the positions to obtain the other sign. In the cut matrix these
form a diagonal submatrix with that shift coefficient on every
diagonal entry, since the first part varies only with w and the
second only with w′. Its size eventually exceeds d. Therefore
there exists K≥1 independent of m such that

    c_{m,j}=0     whenever the distance of j to 0 modulo m exceeds K. (5)

The argument applies to a linear combination over any field of
the given finite-state trace systems. It bounds the actual offsets,
even for words of arbitrarily large least period.

## 3. Which simple systems can occur?

Work for now over an algebraically closed field and consider a
finite linear combination of distinct nonvertex simple pair-quiver
representations S_i, with nonzero coefficients in the field.
Assume their combined matrices have form (4) for every m. It
suffices to assume this for all sufficiently large m. We show
that each S_i represents a shift of L_c for a one-dimensional
scalar c≠0.

Use the following consequence of finite-dimensional density.
The images of all paths of lengths ≥b in the representations
span the product of the full matrix blocks, for every fixed b.
Indeed the image algebra is semisimple with exactly the indicated
blocks, and the positive path ideal is the whole product since
no simple is a vertex simple. Take its powers. Thus any pair
path p acting nontrivially in a specified S_i can be completed
to a closed pair word with nonzero combined trace. Choose a
matrix detecting its entry by trace in that block and zero in
all others, and expand it in sufficiently long paths.

For a pair of words in p call j allowed if each letter in the
second word agrees with the letter j steps later in the first
whenever both positions lie within the path. By the completion
argument and (5), every path acting nontrivially in S_i allows
some j∈[−K,K]. The **same** j can be used for all such paths
in that simple. Indeed finitely many nonzero path matrices in
one simple can be joined in succession with intervening path
matrices to give a nonzero product. For two matrices use fullness
of their matrix block to choose an intervening matrix and expand
it in paths. Iterate on the nonzero product. Any allowed offset
for the resulting path works on all of its subpaths. The set
of candidate offsets is finite, proving the assertion.

For a closed pair with nonzero trace in S_i, powers of its
matrix never vanish, since it has a nonzero eigenvalue. Apply
the offset assertion to arbitrarily many repetitions. It follows
that on the entire cyclic word the second word is the stated
rotation of the first. Hence multiplying this simple by u^{−j}
gives a simple with only diagonal trace matrices. Indeed translation
is an exact autoequivalence, and the orientation is chosen as in
(2). Simples in the quotient by nilpotent systems are represented
by the nonvertex simples. Apply the completion argument to the
translated simple alone. If any unequal pair of edges acted
nontrivially it could be completed to a nondiagonal entry with
nonzero trace. Thus just the transitions (e,e) can act. Off-diagonal
vertices are absent by simplicity. We have an ordinary simple
graph representation X on the diagonal.

## 4. Separating the long paths from the periodic exceptions

Group the translated simple systems X by the offset j chosen
above, keeping their coefficients. For each fixed offset the
X are distinct. For a word of least cyclic period >2K the
different rotations with offsets in [−K,K] are distinct.
Comparing the corresponding entry of (4), we see that the
combined character of the group at j on such words depends
only on their length.

For precision let an ordinary path be long in period here if
it does not have any linear period p with 1≤p≤2K, in the
sense of equality at positions p apart whenever both are
present. The span of these paths is a two-sided ideal, since
having a given period is inherited by subpaths. Consider in
one offset group the simples X on which this ideal acts nontrivially.
Its image is the full product of those matrix blocks and zero on
the remaining blocks. We can require arbitrarily large length
in this assertion by multiplying by powers of the positive path
ideal.

If p,q are any paths of the same length with the same endpoints,
complete both by the same sufficiently long return path from
this ideal. The two closed words have least period >2K, so the
combined traces are equal. For a noncomposable return both traces
are zero. Varying the return and using the full product of matrix
blocks shows that **p and q have the same action** in every X
on which the ideal acts. This includes paths of length one.

Choose one loop at each vertex. Their sum acts centrally in such
an X by the equality on paths of length two, hence by a scalar c.
If c=0 all paths of length two act by zero, using positivity to
replace them by an arrow and a loop. This is impossible. The
arrows scaled by c⁻¹ now act as matrix units: their composites are
those of the corresponding direct arrows with one loop inserted.
The diagonal units are the vertex projections. Simplicity gives
one-dimensional spaces at every vertex with scalar c on every
arrow in suitable bases. This is precisely L_c.

Subtract these shifted scalar summands. For every sufficiently
large m the remaining matrix still has form (4), but all entries
in a row at a word of least period m vanish. In fact a nonzero
trace there would give a nonzero action of every repetition of
that word in one remaining diagonal system. For m>2K some long
repetition has no linear period ≤2K, contrary to the definition
of the remaining systems. The distinct rotations in this row
now force all coefficients in (4) to vanish. By density for
paths of arbitrarily large length no simple with nonzero coefficient
can remain. This proves the assertion of §3.

## 5. Integral classes and descent

Over an algebraically closed field of positive characteristic,
coefficients divisible by the characteristic are invisible to
traces. For an integral combination whose matrices have form (4),
the preceding argument shows that all coefficients visible in the
field belong to shifted scalar simples. Remove all shifted scalar
terms with their full integer coefficients. If anything remains,
divide the remaining integral class by the largest common power of
the characteristic. For this division one uses **centrality**:
the resulting class must again commute with the test classes,
since the Grothendieck group is free abelian. Thus its matrices
have form (4), giving a contradiction. It suffices here to commute
with the cycle test classes of §4 of the preceding note, all
defined already over the prime field. In characteristic zero the
linear argument gives the conclusion directly.

Over an arbitrary field extend to an algebraic closure. Extension
on the integral Grothendieck groups is injective: distinct simples
have disjoint sets of constituents by the product decomposition of
their simultaneous image algebra. Nonvertex simples retain only
nonvertex constituents. The extended central class commutes with
all the cycle tests, so only shifted scalar simples can appear
with nonzero coefficient. For a single simple over k the isomorphism
classes of its constituents over the algebraic closure form one
Galois orbit. Indeed its finite-dimensional simple image algebra is
central simple over its center, a finite field extension. After
scalar extension the simple blocks correspond to the embeddings
of this center into the algebraic closure, with the inseparable
part giving possible nilpotents and multiplicities. These embeddings
are transitive under the Galois action. Thus the constituents have
the same shift, since Galois conjugation takes L_c to L_{σ(c)}
and preserves u. Different shifts are distinct by (2) on long
primitive words, and different nonzero scalars by (2) at length one.

Translate the original simple back by this shift. Its constituents
are diagonal L_c. Hence unequal pairs of arrows act by zero, and
paths of the same length and endpoints on the diagonal have equal
actions already over k. Indeed these differences act by zero on
every simple block after scalar extension. The radical of that
extended image algebra meets the original simple algebra in zero,
since the intersection is a nilpotent ideal. The sum of one loop
per vertex again acts by an invertible central operator a. Scaling
the arrows by a⁻¹ gives the matrix units as in §4. The common
vertex space with the operator a is simple over k[t,t⁻¹].
Conversely every such simple gives a simple L_a by the same matrix
units. Distinct choices and shifts remain distinct by their
constituents. This proves freeness of the indicated Laurent
description and completes (1). The characteristic-zero assertion
after scalar extension of the group follows by the same linear
argument and disjointness of constituents.

Finally a positive class with positive inverse in the scalar
category is represented by an invertible object. Their products
in both orders have the class of the simple unit, hence are the
unit by finite length and exactness of tensor over D. In particular
both objects are simple. If central they have the form L_a u^j
by (1) and the simple basis. Multiplying dimensions of the two
return spaces gives one, proving (3). For the nonbranching
excluded graph K itself is just W_rat(k) and translation is
the identity.
