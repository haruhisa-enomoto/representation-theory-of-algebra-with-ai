# Every finite module profile space on the rigid boundary of three simples

Date: 2026-12-24T11:06:00+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k. For a finite
nonzero left module X use

    h_X(N) = dimₖ Hom_A(N,X) / dimₖ X

on all finite modules N. Write C(A) for the pointwise closure of
these profiles. The idea is to read such modules inside a family
of rigid bricks. One needs to keep a positive proportion of each
chosen matrix visible, and control all the other measurements that
the rigidification adds. A long cycle accomplishes both things.

## 1. Statement

There is a single finite free integral algebra B such that B_k over
every field is connected split basic, with three simples, radical
cube zero and global dimension at most two. For any finite-dimensional
unital k-algebra A, C(B_k) has a closed face affinely homeomorphic
to C(A).

**If k is algebraic over its prime field**, there is one sequence
Y_j of B_k-modules, independent of A, with the following properties.

* At the three vertices the dimension vectors are (n_j,n_j,n_j)
  with n_j strictly increasing. All Y_j are stable for the same
  integral weight, and End(Y_j)=k.
* Hom(Y_i,Y_j)=0 for i≠j, and Ext¹(Y_i,Y_j)=0 for **all** i,j.
* Each of the faces just constructed lies in the set of accumulation
  points of h_{Y_j}, even with subsequences in place of subnets.
  In particular these are boundary points approached by rigid
  indecomposables of increasing dimension.

Only the assertions about rigid approximations need the
field restriction. Over every k the same sequence construction
works for matrices with entries algebraic over the prime field.

The proof gives more information. Write 𝕄_k(R) for the normalized
matrix ranks of a unital k-algebra R obtained by unital actions in
matrix rank ultraproducts. In such a product we divide the rank
of a matrix by the size of a single identity block and neglect
matrices of limiting rank zero. Pointwise convergence on matrices
gives the topology. We use [claim 14 on ring epimorphisms](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md),
proved/agent. For finite-dimensional A, 𝕄_k(A)=C(A). A ring
epimorphism B_k→Mat_l(R) identifies 𝕄_k(R), when nonempty,
with a closed face of C(B_k). The face assertion above also holds
for 𝕄_k(A) of **any finitely generated** unital k-algebra A with
nonempty rank space. The approximations by rigid bricks for such
A over algebraic k will use near solutions, since the displayed
matrices need not be exact representations of A.

## 2. The finite diagram

Take the system of [rigid matrices](2026-12-24-105922-rigid-labels-and-arbitrary-matrices-in-every-characteristic.md)
for three arbitrary square matrices on one active factor. Call the
corresponding presented algebra D. Use three of its variable names
d₁,d₂,d₃ for the outputs.

Use separately one copy of [the cycle equations](2026-12-24-105922-rigid-labels-and-arbitrary-matrices-in-every-characteristic.md#2-a-different-label-for-every-positive-dimension),
with projection e, cycle W and the comparison J. Add a copy of
the D system **in the corner e**. Thus every letter z of D has a
letter supported on e, and its equations use e for the identity.
Finally put three letters x₁,x₂,x₃ on the whole space, commuting
with the cycle generators and with

    e x_i e = d_i.

No commutations with the other D letters are imposed. Include a second independent copy of the cycle system
commuting with all preceding letters. Call this presentation Λ. Make all equations of degree at most two by
intermediate product variables with their definitions. In a
solution every intermediate variable is specified uniquely.
This applies to variations too.

The finite algebra B has layers 0,1,2 with a link and a copy of
each letter on each step. Impose commutation of the letters with
the links and the degree-two versions of the equations between
0 and 2, replacing constants and shorter words by words padded
by links. To ensure freeness over ℤ one may first use for every
equation f=0 two fresh letters a,b, impose a=0,b=0 and replace
f=0 by f+ab=0. This changes neither solutions nor variations.
The length-two relations now have unit pivots. For each zero
letter use the two paths involving that letter and a link, one
for the zero and the other for commutation. For all remaining
commutations eliminate one of those two paths. Finally each
modified equation has its private ab path. Thus the integral
algebra is finite free. Its quiver has three vertices and strictly
increasing arrows, with the claimed radical bound. Resolving a
simple at 0 first by its outgoing arrows leaves a projective
kernel supported at 2. The other two simple resolutions are
shorter, giving the global dimension bound.

On representations with both links invertible the layers identify,
and we have precisely Λ-modules. This subcategory is full and
closed under extensions, since an upper triangular extension of
two isomorphisms is an isomorphism. In particular first extensions
can be tested on the identified diagram.

## 3. The rigid representations

For a triple X of n by n matrices with algebraic entries choose
a rigid generating solution of D on V from the cited construction.
Its three outputs are X_i tensored with the identity on a common
multiplicity space. For h≥1 put m=2^h and use C_m for the
(m+1)-dimensional cycle representation. Take the Λ representation

    V ⊗ C_m ⊗ C_m,

with the two cycle systems on their respective factors, the D
system on V times the first cycle's root projection e and the
identity on the second cycle, and x_i=X_i ⊗ 1 on the
entire space, including the identity on the multiplicity factor.
Use identity links to make a B_k-module Y(X,h).

The cycle generators alone give the full matrices on both
cycle factors. The corner generates the full matrices on V over
the first root.
Combining these operations gives all matrices. Thus Y(X,h) is a
brick. A submodule has spaces U₀⊆U₁⊆U₂ by the links. Equality of
the first and last dimensions would give a common invariant
space. Hence every proper nonzero submodule has
dim U₀−dim U₂<0. This proves stability for one fixed weight,
also after field extension.

These representations have zero first extensions against one
another whenever the lengths differ, and zero first self-extensions.
Split a mixed extension of distinct lengths on the second cycle
by the vanishing in [§2 of the label construction](2026-12-24-105922-rigid-labels-and-arbitrary-matrices-in-every-characteristic.md#2-a-different-label-for-every-positive-dimension).
Commutation forces every remaining off-diagonal entry to be zero,
since Hom(C_m,C_{m'})=0. This argument also gives Hom vanishing
for the full modules. For a self-extension remove
the variation of the second copy and descend to the first factors
by its full matrix commutant. Remove the first cycle variations.
The remaining variations in the corner are infinitesimal
conjugations by rigidity of D. Extend the conjugating matrix
identically along the first cycle. Each remaining x_i variation
commutes with that cycle and is zero on its root, hence zero.
This proves the assertions.

In the rest of the proof both copies have the same length and act
on independent tensor factors. Their purpose is to give two
different properties. The first makes the cost of specifying
the matrices negligible. The second separates all extensions
between members with different lengths.

## 4. The other coordinates at large length

Remove the one root of C_{2^h}. The remaining positions are binary
words of length h, numbering the states from zero. Up to a bounded
rank error, W adds one modulo 2^h, and W⁻¹ subtracts one. The
four blocks of J are the partial permutations

    L_{ab}:   a w ↦ w b                        (a,b in {0,1}),

zero off the indicated input. Here a is the output list and b the
input list, numbered from zero. Indeed relabelling assigns the
two copies at position i to the combined positions 2i and 2i+1.
The inverse entries give the inverse partial permutations.

Let U be the k-algebra generated by these sequences of matrices
on words, including the two translations and all partial inverses,
modulo sequences of normalized rank tending to zero in the ordinary
limit. We show for every unital k-algebra R that

    𝕄_k(U ⊗ R)  →  𝕄_k(R)                  by restriction             (1)

is an affine homeomorphism. We also prove uniform approximation for
the inverse. For rank r on R, read a matrix over U ⊗ R by evaluating
the word operators at length h, then taking r of the resulting
matrix over R divided by 2^h. These functions converge **uniformly
in r** to the inverse in (1), coordinate by coordinate.

### Matrix units at the two ends

For fixed s the algebra U contains matrix units on every choice
of s bits at the two ends, say i at the start and s−i at the end.
More generally for |u|+|v|=|u'|+|v'|=s there is an element

    u w v ↦ u' w v'

zero off the indicated input. Indeed shift out u with prescribed
bits, appending zeros. Then shift backwards s times, checking
the suffix v followed by those zeros and prepending
0^{|v'|}u'. Finally shift out |v'| initial zeros appending v'.
This works exactly for h≥s. Hence for any normalized matrix rank
as above, each projection onto a cylinder fixing s bits at the
two ends has value 2^{−s}. The reason is that these 2^s
idempotents are equivalent and sum to one. For any matrix A over
the commuting R, the rank of its compression by such a cylinder is
r(A) 2^{−s} if r is the restriction. Indeed the compressed
operators are equivalent by the same matrix units. This argument
works for rectangular A and for matrices of arbitrary size.

### Cutting into bounded pieces

We describe finite direct sums of matrix algebras in U approximating
the generators uniformly for **every** such rank. For the estimates
one can use ordinary proportions of words, since the exceptional
sets below are unions of cylinders.

Fix L≥1 and a marker p=10^L of length l=L+1. Use a large fixed H.
Call a word good if it has

* a first p preceded by fewer than H bits,
* a last p among those followed by at least L bits, with fewer
  than H bits following it.

Use h≫H+l so these occurrences are disjoint. A good word has the
unique form

    u p w p v,       0≤|u|<H,              L≤|v|<H.                    (2)

Admissibility of u,v depends only on these strings. The marker has
no nonempty proper prefix equal to a suffix, so no occurrence can
overlap one of the two indicated copies. We require no earlier
copy in u and no later eligible copy in v. There is no restriction
on the middle w. The proportion of bad words tends to zero as
H→∞ with L fixed. For example testing disjoint l-bit blocks in
each end interval gives the bound
2(1−2^{−l})^{⌊(H−L)/l⌋}.

Group the admissible pairs (u,v) by s=|u|+|v|. Within each group
take the matrix units replacing (u p,p v) by (u' p,p v') and
leaving w alone. The construction above realizes these in U,
and they form a finite direct sum of matrix algebras supported
on the good projection. Every individual diagonal in group s
has rank 2^{−s−2l}.

Approximate the translation by the sum of these units that add
one on the last L bits, omitting overflow. On good words this
preserves the selected markers since they are chosen without
the last L bits. It agrees with the true translation except on
a set of proportion at most the bad fraction plus 2^{−L}.
Use the inverse on its range to approximate the inverse
translation.

For L_{ab}, delete the first bit when it is a and append b.
On a good input this changes u,v to the tail of u and v b.
Use the corresponding matrix unit when u is nonempty and
the new pair is admissible with |v b|<H, otherwise omit it.
Apart from bad words, failure on the domain requires u empty,
|v|=H−1, or a marker previously followed by L−1 bits becoming
eligible. Each of these events has proportion at most 2^{−l}
since it specifies a marker at a fixed location. Use the inverse
partial permutations for the inverse entries. The error for an
inverse has the same bound, since the discarded domain and its
image are equivalent via the partial permutation. All omitted
projections have the stated ranks in every action of U, by the
cylinder calculation.

Choosing L large, then H large, gives arbitrarily small error.
The bounds apply also to the finite word matrices for all h
sufficiently large. For a fixed polynomial matrix in the generators
and R-coefficients the error is bounded by a fixed multiple of these
errors. Expand a product difference one factor at a time and use
subadditivity and the bound by the rank of each factor.

### No additional rank parameters

On each matrix block the rank of a matrix with commuting coefficients
is determined by r, by the compression argument. Explicitly one
uses the matrix units to put the block on copies of a single
diagonal. Compute r of the resulting matrix over R and multiply
by the rank of that diagonal. Use also the complementary projection
for scalar terms outside the good blocks. This gives the same
answer for finite word matrices at every sufficiently large h
and in any action of U ⊗ R restricting to r. It is a finite
linear combination of coordinates of r. The uniform estimates
prove uniqueness and continuity of the inverse in (1).

For existence represent r in a matrix rank ultraproduct. For
each h tensor its representatives with the word spaces and
then take a further ultralimit with h tending to infinity.
More explicitly take the product ultrafilter with the rank
ultrafilter used first for each fixed h. The R relations hold
for each fixed h there, and the U relations hold on taking
the outer limit by the defining negligible-rank ideal. The
action is unital and the factors commute. Thus the required
rank belongs to 𝕄_k. This also proves the asserted uniform
limit formula, since the finite block answers approximate both
sides uniformly. Two independent word factors of the **same**
length work as well. Apply the finite block approximation to
both, or use products of their matrix units. Each diagonal
rank is then the product of the two calculated fractions,
by successive compression. We will use

    𝕄_k(U ⊗ U ⊗ R) ≃ 𝕄_k(R).                                           (3)

## 5. The face and its approximation by one sequence

Let R=k⟨x₁,x₂,x₃⟩ be the free algebra. First invert the two links,
which gives a ring epimorphism B_k→Mat₃(Λ_k). Directly, a map
of the induced B_k-modules is a common map on all three layers
commuting with the letters, which proves full faithfulness of
restriction. We also have a surjection

    Λ_k → U ⊗ U ⊗ R.

Send the two roots and the entire D corner to zero. Each cycle
system maps to its word operators. The equations hold since
changing the cycle by deleting the root and closing up the
translation alters each relevant matrix by bounded rank. The
two copies commute, and x_i goes to the free generator in its
own factor. All intermediate product variables go to the
indicated products. This proves the assertion including
surjectivity. Thus (3) and [the ring epimorphism theorem](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md#2-restricting-coefficients)
give a closed face of C(B_k) affinely homeomorphic to 𝕄_k(R).

For a k-algebra A generated by q≥1 elements there is a surjection
R→Mat_q(A). Use the forward and backward nilpotent shifts and the
diagonal list of generators. The shifts give all matrix units,
so all entries can be isolated and moved. Compose this surjection
in the last factor above, giving a ring epimorphism

    B_k → Mat_{3q}(U ⊗ U ⊗ A).

Apply (3) and the same theorem again. This proves the face
assertion, including the formula for C(A) for finite A.

Suppose k is algebraic over its prime field. One sequence suffices
for the entire first face 𝕄_k(R). The field is countable. Enumerate
all finite triples X repeatedly, with infinitely many occurrences
of each. Use Y(X,h) from §3, increasing h to make its dimensions
strictly increasing. A normalized rank from any finite triple X
is realized on this face in the limit of its occurrences. Indeed
in the linked representation the root projections have relative
size 1/(2^h+1), so every corner letter has rank negligible even
if its multiplicity varies. Removing the two roots changes the
remaining word operators by negligible rank uniformly in X.
Extra copies of X do not change normalized ranks. For all fixed
tests the remaining answer converges by (3) to the required
face coordinate. Here one may use matrix presentations of Hom
tests, or simply ranks on the linked algebra divided by three
to normalize the total dimension.

Finally finite triples approximate every rank in 𝕄_k(R), since
the three free generators of any action in a rank ultraproduct
can be lifted to arbitrary matrices. The cluster set of the
sequence is closed and contains all the corresponding finite
triple limits. By continuity and compactness it contains the
whole face. In fact it equals this face, since along any
subsequence the triple ranks have a converging subsequence
and the word estimates were uniform. Over this countable field
the spaces in question are metrizable by their countable tests.

In particular even a collection of stable modules with no first
extensions between any two members can have a limit set carrying
the entire space of ranks of an arbitrary finite-dimensional
algebra. The three output matrices act on the full space at a
vertex. The letters enforcing rigidity on the first root occupy
a proportion going to zero. This difference of sizes is why
control of first extensions is compatible with the freedom at
the limit.
