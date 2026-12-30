# Selecting the category of exceptions by an enumerable list of maps

Date: 2026-12-24T15:29:15+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We can replace the test module in
[the prescription theorem](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md)
by a list of maps of projectives. Require that each of
them become invertible on a module, after tensoring over
the given algebra. Even when the list is **infinite**,
one can enforce it with one finite-dimensional algebra
provided it is printed by a finite program as below.
Every surviving projective resolution can be used in
the ordinary and symmetric constructions.

## 1. Statements

Work over a field k and take a nonzero finite-dimensional
algebra C. Put D=Homₖ(−,k) and use left modules unless
specified. Use one or both of the following tests on a
bounded finite complex X of C-modules.

* For a finite right C-module W require W⊗ᴸ_C X=0.
* For each map d printed as in §3 require d⊗_C X
  to be a quasi-isomorphism. The maps are between
  finite projective right C-modules. Equivalently
  d⊗_C H^i(X) is invertible for each i.

Let 𝒟 be the full subcategory these conditions define
in Dᵇ(C-mod). If only the second type is used it consists
of the complexes with cohomology in a wide subcategory
of C-mod: kernels, cokernels and extensions all preserve
the isomorphisms by exactness on both sides of the maps.
The same holds if W is projective. The first test allows
an arbitrary finite list by taking a direct sum. Either
list can be empty.

There is a connected finite-dimensional B with the
following properties. Write 𝒪(B) for the subcategory
of bounded finite complexes with zero derived regular
dual, and ℰ(B) in the singularity category for those
with bounded regular dual.

* There are equivalences 𝒟≃𝒪(B)→ℰ(B), with second
  arrow projection. On the right ℰ(Bᵒᵖ)=0. The embedding
  J:𝒟→Dᵇ(B-mod) is inflation from a quotient B→C.
  Thus the modules of infinite grade are exactly the
  surviving modules and all their Hom and Ext are kept.
* Modules with zero positive regular Ext up to projectives
  correspond exactly to the nonnegative objects of 𝒟,
  by taking the last cokernel through degree zero in a
  minimal projective resolution of JX. Stable Hom and
  positive Ext are computed in 𝒟. The right category
  up to projectives is zero.
* More generally, for any finite multiset L of nonnegative
  integers we can require that a complex JX has components
  on the old part and the new vertex respectively

      S ⊠ X,             ⊕_{j∈L} X[j]                                 (1)

  in the respective derived categories, with just vector
  spaces at the new vertex. Here S is a one-dimensional
  simple in the first factor of the old part. Use the
  condition JX nonnegative instead of X nonnegative
  in the preceding assertion. The embedding by inflation
  concerns the choice L empty.

There is also a connected **symmetric** R with the
properties in §§1–3 of
[the symmetric prescription](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md)
with 𝒟 in place of 𝒟_Y and empty L. Precisely the
stable subcategory with a=0 has objects the pairs

    X∈𝒟,                 ξ∈D Hom(X,X[−2])

with the same rule for maps, exact sequence, and exact
section. The section is inflation on 𝒟. We do not require
a generation assertion by modules when the first test
has arbitrary W. All nonprojectives have b>0 and those
outside a=0 have exponentially large Ext to every
nonprojective in all sufficiently high degrees. Thus
the positive self-extension test (6) of that construction
applies to **all** possible exceptions.

With only the first type of test, K and A below can be
fixed as W and L vary. With the second type they can be
fixed across a family using a single output program.
In particular the ordinary algebras in either such family
have the same left and right singularity categories.
The printing part will give applications with undecidable
existence of witnesses. No printing is needed for the
first type of test.

## 2. Why one more row suffices

Use K,S,p and A=K⊗C of
[the prescription theorem](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra),
with its right A-module V_*. Thus pK=k p, S=D(pK)
has infinite grade and on left singular objects the
boundedness test by V_* selects precisely the S ⊠ X
for all X∈Dᵇ(C-mod). On the right boundedness of the
dual into V_* forces perfection. Denote K/rad K by K₀.
To V_* adjoin the following right A-modules, always by
direct sum. Call the resulting right A-module V.

For the first test adjoin K₀ ⊠ W. Because S has infinite
pd, K₀⊗ᴸ_K S has nonzero cohomology in arbitrarily low
degrees. Hence

    (K₀ ⊠ W) ⊗ᴸ_A (S ⊠ X) bounded  ⇔  W⊗ᴸ_C X=0

by tensoring complexes over k. For (1) start with pK
as the right module D₀ and inductively take D_{j+1} to
be the cokernel of an embedding of D_j into a finite
injective. All those injectives kill S by derived tensor
by its infinite grade, so D_j⊗ᴸ_K S≃k[j]. Adjoin the
rows D_j ⊠ C for j∈L. These give exactly (1).

The rows for the second test are constructed below.
They have bounded derived tensor on S ⊠ X exactly when
the test holds and in that case tensor to zero. Form

    B=( A   0 ),               JX=B e⊗ᴸ_A (S ⊠ X),
      ( V   k )

where e is the old idempotent. The induction and
singularity arguments of
[§§5–6 of the prescription proof](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#5-passing-to-the-sink)
use precisely the two boundedness tests just verified.
In more detail, restriction identifies D_sg(B) and D_sg(A)
on the left. Maps to the sink projective test bounded
tensor by V on that restriction. Thus every possible
object of ℰ(B) reduces to S ⊠ X with X∈𝒟, and JX is
bounded of infinite grade by adjunction. Projection is
fully faithful there. The characterization by nonnegative
complexes now follows from §6 of that proof. On the
right a first syzygy is old and its regular dual tests
into A and V as there. The old restriction and inflation
on either side give the same singularity equivalences
as in the one-sink proof. For L empty the natural map
from induction to inflation is a quasi-isomorphism by
the calculation at the sink.

For R apply [the one extra vertex theorem](2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md)
to the same V with L empty. It has the required form
DA⊕DW' for the dual W' of the other rows. Its old corner
is A⋉DA and the extra tensor by DA kills S ⊠ X.
The left boundedness condition in
[the classification of lifts](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#1-a-category-of-pairs)
therefore gives 𝒟, and the right one gives only zero.
Induction on S ⊠ X is again quasi-isomorphic to inflation.
The proofs of (1), (2), (5), (6) in the symmetric
prescription apply without change. These are the
claimed assertions for R.

## 3. Precise output allowed in the second test

Use a finite list of shapes. For one shape take finite
projective right C-modules P,Q and finitely many fixed
right module maps A₁,…,A_s:P→Q. One is distinguished
as the default map, required to be inverted. A program
over the prime field prints finite square matrices
Z₁,…,Z_s of a common positive order l, coding the map

    ∑ A_i ⊗ Z_i : P^l → Q^l.                                          (2)

The input algebra and coefficient maps need not be over
the prime field for this mathematical assertion. Entries
printed over ℚ can use a common denominator cleared in
each whole map, without changing the test. Include
arbitrary default repetitions and repeat each printed
tuple infinitely often by interleaving replays of the
computation. There is no need to decide whether a further
output will ever be produced. With several shapes use
the default on all other shapes during a print. This
includes finite, empty and computably enumerable lists
in each shape, always with the default.

All maps in (2) can depend on parameters through the
fixed coefficient maps alone, in particular affine
linearly. One can choose the algebras above to depend
affine linearly on these same parameters, with fixed
underlying spaces. This assertion concerns the given
finite shapes and a fixed program.

## 4. Reading every printed map

Choose the isolated simple in §2 using
[the three-vertex resolution with a source](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md#3-reading-one-differential)
in the auxiliary factor H. Thus K is the one-sink
construction over K'⊗H with its original simple S' in
K', right projective p'K'=k p', and S=S' ⊠ N inflated,
where N is the source simple of H. Use the two rows
of [the isolation proof](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#1-construction-and-result).
Choose the growth integer b>dim C, also large enough
for the isolation theorem. The projectives resolving N
in degrees n≥1 have multiplicities b^{n−1} times those
in degree one, so the lower Betti bound (2) of the
prescription theorem holds with b. All three tests of
V_* therefore work as required.

Use the [matrix implementation of a tape](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#2-a-finite-list-of-matrices-can-perform-a-tape-computation).
At each time n the output letters on the space V_n
can be taken to be the matrices Z_i of a print padded
by the default on extra coordinates to a power of two,
and repeated by tensoring with identities on unused
factors. Indeed the matrix units on binary factors
give each entry as in
[the fixed resolution](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md#2-the-sequence-of-matrices).
Use the default at every other time and during all
preparations, making the output change simultaneously
on a single transition. Repeating the whole construction
diagonally to enlarge b is harmless.

For clarity we recall how the right module diagram
in [§3 of the Kronecker calculation](2026-12-24-144934-a-fixed-algebra-and-undecidable-self-orthogonality-of-rigid-bricks.md#3-one-resolution-reads-the-pencil)
reads a general matrix (2). It uses a right H-module
J₀ in projective right C-modules. Write x₁,…,x_a for
all the letters, with output coefficients A_i and zero
coefficients for unused letters, taking a large enough.
In the two old vertices of H, set

    (J₀)₁=P^a,                (J₀)₀=Q⊕P^{a²−1}.

Kill the square-zero ideal of that construction. On an
array (u_{i,t}) of entries in P take the sum of the
actions of x_i on row i to give precisely the outputs

    0 in Q,       u_{i,t} (i≠t),       u_{i,i}−u_{1,1} (i≥2).

The common arrow z on one row w acts by −∑ A_t w_t
into Q and zero on the other outputs. At the source
use (J₀)₁⊗ₖ V₀^a with the projection pairing on the
1-part of the top as in the cited diagram. Here V₀ is
the finite initial control space of the tape. This makes
J₀ finite projective on restriction to C and introduces
no products of variable coefficient maps.

Tensor the minimal H-resolution of N with J₀. At the
source the bottom projection is an identity on the
retained part. For n≥1 the remaining blocks between
degrees n+1 and n have columns x_i⊗1−z⊗x_i(V_n).
They are on **disjoint pairs of summands** since all
their entries from the square-zero ideal vanish. In
each such block use the last a²−1 outputs to eliminate
all off-diagonal entries and equate all diagonal entries.
These row and column operations use only identities
on the indicated projectives and subtraction of maps.
The remaining map on the common entry is exactly (2)
on the current space. Thus J₀⊗ᴸ_H N, in complexes of
right C-projectives, is a direct sum of two-term copies
of the tests and contractible disks, with the pairs
in degrees −n−1,−n. No injectivity or surjectivity of
the printed maps is needed here.

Finally adjoin to V_* the right A-module p'K' ⊠ J₀,
inflated from the old part of K with the C-action
retained. There is one such summand for each shape.
Since the S-resolution over K is induced from K'⊗H,
tensoring this row with S ⊠ X gives

    (J₀⊗ᴸ_H N) ⊗ᴸ_C X.

Indeed p'K'⊗ᴸ_{K'} S'=k. The calculation uses a
bounded-above complex of projectives on the right
over C, so it can be applied termwise to bounded X.
If any test fails, its repeated copies arbitrarily
far along give unbounded cohomology. Otherwise the
whole result is acyclic. This proves the required
equivalence and concludes the construction. The
parameter claim follows since only the z action varies
in each diagram. Triangular multiplication uses it once,
the trivial extension uses also its dual, and the final
loops use a fixed socle functional. No products of
two parameter-dependent matrices enter the tables.
