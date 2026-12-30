# From a wide self-embedding to an infinite sequence of finite syzygies

Date: 2026-12-24T02:58:21+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be any field. Take a split basic directed algebra A, an
exact matrix substitution F=J⊗_A− on **left** A-modules, and the
ordinary split square-zero extensions R_m=A⋉J^m of the
[vanishing note](2026-12-24-025512-a-missing-extension-class-can-force-the-quotient-to-vanish.md), with tensor powers over A.
Take either of the two inputs there, the three vertices with common
multiplicity r>1 or the original five levels with terminal binary sum.
We use the constructions of Codex at their proved/agent status.

**Theorem.** For each m≥1 there is a sequence of finite **right**
R_m-modules

    M₀ nonzero projective,       Ω M_{n+1} ≅ M_n,         n≥0,           (1)

with |M_n|≤C Kⁿ for finite C,K, using k-dimensions. The sequence
comes from one minimal acyclic cochain complex of finite projectives
starting in degree zero. In particular pd M_n=n, the right little
and big finitistic dimensions are infinite, and the finite projective
dimension radius on the right is positive.

The three-vertex version gives connected split basic algebras with

* three simple modules and Loewy length at most six,
* left little and big finitistic dimensions two,
* Δ_{R_m}=0 and only projective Gorenstein-projectives, on both
  sides in all dimensions.

The two last items use the vanishing note, which gives the corresponding
statements also in the five levels with gldim A in place of two.
All statements hold in positive characteristic as well. Compare the
[earlier construction over every field](../../openai-homological-counterexample-audit/notes/2026-10-07-160448-finitistic-dimension-over-every-field.md).
Here the point is the simultaneous construction of the sequence,
the small number of simples and vanishing of the two-sided quotient.
No bound competitive with the small characteristic-zero examples on
the **vector-space dimension** of the algebra is claimed here.

## 1. Lifting projective complexes through substitution

Use complexes of finite right A-projectives in degrees 0,1,2. Call
the alternating class zero when [X⁰]+[X²]=[X¹] in K₀(proj-A).
Write T=−⊗_A J on such complexes. For both inputs we prove

1. there is a nonzero minimal three-term complex X₀ of alternating
   class zero with T X₀ contractible,
2. every minimal three-term complex X of alternating class zero
   has a minimal three-term lift Y of alternating class zero,
   with T Y≃X in the homotopy category and |Y|≤K₀' |X|.

Here |X| is the sum of term dimensions. Minimal means that each
differential has radical entries. The second statement has a
**uniform** cost K₀' independent of the entries.

We represent each e_v A by the evaluation U_v:Z↦e_v Z on left
A-modules, and each map by the corresponding matrix of paths.
This is fully faithful, by evaluation on the regular module.
Under this description T replaces U_v by U_v∘F and substitutes
the specified matrices for the paths. Split cancellations of
complexes after substitution are therefore legitimate over A when
they use natural transformations on the old modules.

## 2. The three vertices

Use the [presentation on three vertices](../../gorenstein-symmetry-counterexample/notes/2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md).
There is a quadratic presentation of a unital algebra B such that
A is exactly its two-step homogenization with u₁,u₂ the extra
arrows. Under an equivalence with all left A-modules the underlying
space of a left B-module becomes r copies of the underlying space
of the A-module. The functor F puts the B-module at all three
vertices with u₁,u₂ acting by identities. In particular
B=End_A(A^r) on the right as explained in Section 3 of
[the lifting theorem](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md).

Use u₁ in degrees 0,1 and its shifted copy in 1,2 for X₀.
These are radical maps which both become invertible. Their direct
sum has alternating class zero.

For a lift of X apply Sections 1 and 3 of the lifting theorem
to realize it by a complex of free B-modules up to adding
contractible projective pairs, with both maps linear pencils.
The middle rank is the sum of the outside ranks. Section 2
therefore gives a complex

    U₀^a → U₁^{a+c} → U₂^c

with radical entries whose image under T is homotopy equivalent
to X. To get alternating class zero on the new complex, add

    a copies of u₁ in degrees 1,2,       c copies of u₂ in degrees 0,1.

These cancel after T and give exactly the required class before
T. This proves both assertions with the uniform linear bound.

Finally rad³ A=0. In R_m a nonzero word of radical factors
can include the ideal J^m at most once and at most two factors
from rad A on either side, so rad⁶ R_m=0. The semisimple quotient
is that of A and A itself is connected.

## 3. The line in the five levels

For this section use the [original construction, Part 1](../../gorenstein-symmetry-counterexample/notes/2026-12-12-gorenstein-symmetry-simplified-proof.md#part-1-the-ordinary-algebra-and-its-self-embedding)
with the indicated terminal sum. Only the ordinary matrices are
needed. Recall the line vertices 0,…,12 between p,o and q,t,
the outer vertices in order being p,o,q,t. On a left A-module
Z with underlying space |Z|₀=⊕ e_i Z, the substitution on a line
vertex v has the form

    (FZ)_v = (H⊗ₖ|Z|₀) ⊕ e_v Z.

We call these the common and extra parts. We write h=dim H.
The step letters act on the common part and have zero rows and
columns on the extras. The letter u acts by the identity on
the common part. There are slides and copies of every padded
relation on every interval of its given length two or six.

Let B be the unital algebra of the **line letters alone**, setting
u=1 and using all the line laws including the tests. Then

    B ≅ End_A(A^h)

on the right, sending letters to the matrices on the common part.
For clarity, the short constant laws give the full matrix units
on H and the label projections commuting with them. Thus on any
B-module one has H tensored with a direct sum of label spaces.
Uniform constants are determined by the matrix units through the
definitions, including the masks by (4) there. The support and
commutation conditions on a scalar arrow give one old map at its
prescribed labels. The B and C letters of that presentation read
the old row and column families, while G_a gives exactly the
array of old step arrows from its first tag, with identity on
the other positions. The remaining named operations are determined
by their definitions. The three types of tests then impose precisely
the old products of units, the old support and constant laws
against outside arrows, and all old line equations, respectively.
This is the matrix identification of Part 1 restricted to the
common part. In reverse, the prescribed operators recover each
old module. Intertwiners are the old maps since they have to
respect the matrix units and all the old arrows. This works also
on arbitrary modules, so the ring identification follows by
evaluation as in the three vertices.

Given X of alternating class zero, use the lifting theorem for
d=6. Homogenize on two intervals of length six, keeping vertices
0,6,12. We obtain a genuine complex

    U₀^a → U₆^{a+c} → U₁₂^c                                           (2)

whose common parts after T give X up to contractible terms.
The step words have positive length, so the extra parts have
zero maps in (2). We complete the complex as follows.

## 4. Completing the extra coordinates

The structural arrows between levels give **every** scalar
matrix on the coordinate spaces at fixed labels, independently
for each label. They compose by their actual multiplication on
these coordinates. For an input label i we have a single p
coordinate, 1+[i=t] coordinates at t, and 1+[i=v] at each of
o,q. At a line vertex v there are h+[i=v]. Add the following
terms to (2).

| degree 0 | degree 1 | degree 2 |
| --- | --- | --- |
| c copies of 6 | a copies of 0 and c copies of 12 | a copies of 6 |
| 15l copies of p | 15l copies of p and 10l copies of t | 10l copies of t |
| 3l copies each of o,q | 6l copies each of o,q | 3l copies each of o,q |

These terms balance every vertex count. For 6 the outside counts
sum to a+c and there are a+c in the original middle. For 0,12
the middle now matches the corresponding end. All new maps will
go from p to an internal vertex, from an internal vertex to t,
or from p to t. At the original terms (2) use **only their extra
coordinates** for these maps.

Here are the counts proving this is possible. Work separately
on each input label, discarding the common coordinates of (2).
Set U=15l, W=10l(1+[i=t]). Write C,D for the remaining internal
counts in degrees 0,2. Each lies between 6l and 9l plus contributions
bounded by (a+c)(h+1). The internal count in degree 1 equals
C+D, by balance and the fact that (2) alone is balanced on the
common parts. The required numbers of pairs are

| Type | First differential | Second differential |
| --- | --- | --- |
| internal to t | C | D−U+W |
| p to internal | C+U−W | D |
| p to t | W−C | U−D |

All six are nonnegative for l sufficiently large, with l at most
a fixed multiple of a+c when a+c>0. For example l=(a+c)(h+1)
suffices. Each coordinate at the ends and each remaining middle
coordinate is used once. Use scalar units for these pairings.
Their product is zero already in A by the structural laws. The
cross products with (2) also vanish in A since a step kills
incoming extras and is killed by outgoing extra rows. Thus this
is a minimal complex, and after T the entire added part, including
the previously stranded extras, splits into disks. This proves
the lift with its size bound. Use zero for a zero input.
The counts are the same as in [completion to three terms](../../gorenstein-symmetry-counterexample/notes/2026-12-12-gorenstein-symmetry-simplified-proof.md#completion-to-three-terms),
with the common part reserved for a complex instead of a single
test.

For X₀ simply omit (2), set a=c=0 and l=1 in the completion.
The resulting nonempty radical complex becomes a sum of disks,
and has alternating class zero. This proves the first assertion
for the five levels.

## 5. An actual acyclic complex

Choose successive lifts X₁,X₂,… starting with X₀. Thus T X₀≃0
and T X_{i+1}≃X_i. For R_m put L=J^m, Y_n=X_{mn} and take chain
homotopy equivalences

    u_n:Y_n → Y_{n+1}⊗_A L.

All terms here are projective since L is projective on the right.
In addition Y₀⊗_A L is contractible. With R=R_m use the graded
projective module

    Q = ⊕_{n≥0} (Y_n⊗_A R)[−n].

Only three indices can contribute to any one degree. Give the
summands their shifted differentials, and add the maps of
degree one induced by u_n into the next summand, using L⊆R.
Consecutive added maps compose to zero since L²=0 in R. The
shifted differentials anticommute with the added maps since the
sign changes from n to n+1. Thus Q is a complex. It is minimal.
The original differentials have entries in rad A and the added
ones in L.

We have QL=⊕ (Y_n⊗_A L)[−n] and Q/QL=⊕ Y_n[−n]. The connecting
map of

    0 → QL → Q → Q/QL → 0

is given by the u_n with the indicated shifts, up to sign. It
induces isomorphisms on cohomology because the omitted term
Y₀⊗_A L is contractible. Thus Q is acyclic. It is bounded below
and nonzero, with term dimensions at most exponential by the
uniform cost of each lift. Starting at its first nonzero degree,
take cokernels of the preceding differentials. Exactness and
minimality give (1) and pd M_n=n. Finally Σ sⁿ d_{M_n} converges
to a nonzero syzygy eigenprofile for sufficiently small positive
s by the [finite-pd spectrum theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md).

## 6. Which distinctions the example proves

Let q be the ordinary left singularity functor. By
[the functor description](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md) the left singularity
category of R has a nonzero pointwise finite covariant homological
functor H with H(X[j])=0 for j sufficiently negative for every
X. It cannot have one with the additional condition that
⊕_j H(qDR[j]) is finite-dimensional. Indeed Δ_R=0 says qDR
generates the whole singularity category, so this would force
finite total dimension also on the semisimple quotient. The
corresponding minimal acyclic complex of finite projectives would
then be bounded and hence zero.

Over characteristic zero the [336-dimensional algebra](2026-12-24-014528-a-finite-projective-dimension-test-and-the-exact-growth-radius-in-dimension-336.md)
has infinite little finitistic dimension but no such H even with
just the negative bound, by Section 4 of the functor description.
Thus
unbounded projective dimensions, a compatible sequence, and a
compatible sequence with bounded cohomology on taking the
projective dual give three distinct possibilities. The present
examples realize the middle one over every field.
