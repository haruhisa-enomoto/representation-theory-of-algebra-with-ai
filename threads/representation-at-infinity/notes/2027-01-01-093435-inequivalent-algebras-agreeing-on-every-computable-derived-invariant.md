# Non-equivalent algebras agreeing on every computable derived invariant

Date: 2027-01-01T09:34:35+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Realizing an arbitrary computably enumerable equivalence relation

Let E be **any** equivalence relation on ℕ whose graph
is computably enumerable. Over each prime field there
are fixed finite-dimensional algebras R and A₀ and a
computable sequence of finite R-modules M_n and algebras
A_n, with these properties over the prime field and
every extension k simultaneously.

* The M_n are absolutely indecomposable aperiodic
  Gorenstein-projectives on R. Their complete
  resolutions have a common polynomial growth bound
  up to constants. They lie on the same two-sided
  syzygy orbit exactly for E-related indices. Modules
  for unrelated indices are mutually orthogonal
  in the singularity category, in every degree.
* The A_n are connected split basic, with a fixed
  number of simples and bounded Loewy length. Then

    i E j  ⇔  Dᵇ(mod A_i) ≃ Dᵇ(mod A_j)
           ⇔  A_i and A_j are connected by irreducible
              tilting mutations of algebras.

  All equivalences are k-linear. Each A_i has only the
  shifts of the regular among basic tilting complexes
  with its own endomorphism algebra. Any related pair
  has just one basic tilting complex with the indicated
  endomorphism algebra up to common shift on either side.

One system even suffices for all E, allowing a computable
change of indices depending on E. Enumerate all programs
listing pairs and take the equivalence closure on pairs
(e,n), using the eth enumeration within its own copy.
This closure is computably enumerable by listing finite
chains.

First encode E by one computable permutation p with
no finite cycles. At stage s introduce 2s as a
singleton directed path. Service the first s steps
of the enumeration of E for endpoints at most s,
joining the paths containing 2i,2j end to start if
they are still different paths, for each enumerated
pair (i,j). Extend every path by one fresh odd number
at each end, always taking the least unused ones.
No assigned edge is ever changed. Every natural
number eventually enters, and acquires both a unique
successor and a unique predecessor. Running to these
finite events computes p and p⁻¹. Two even numbers
lie on the same orbit exactly when their indices
are E-related, by finite witnessing paths and the
rule for joining. No cycle ever occurs.

Apply [the reversible histories, §§1–4](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md)
with f=p and g=p⁻¹. The successive checkpoint visits
from q_i are exactly q_{p^j i} for j=0,1,2,…
since both routines are total on their clean inputs.
Every checkpoint already has such a preceding segment,
so this description also works backwards and the
completion adds no visits on these orbits. Apply
[the Gorenstein-projective construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md)
at q_{2n}. Its formula (6) gives the full orthogonality
assertion and excludes periodicity as well as all
unwanted shifts. Finally put
[A_n=B(M_n)](2027-01-01-093253-all-tilting-distances-and-derived-automorphisms-along-a-syzygy-orbit.md). The classification
of all the relevant tilting complexes there proves
the rest. Effectivity here and below has the same
nonuniformity in the prime field as that construction.
The fixed finite lifts can be built into one program.

## 2. A single infinite family defeating all computable invariants

By a computable derived invariant we mean a total
algorithm on the tables in question assigning values
with computable equality and constant on derived
equivalence classes. This includes every decidable
property, every integer-valued computable invariant,
and every computable family of these, term by term.
We can even require the algorithm to halt and respect
equivalence only on the particular input sequence
in §1. When k is arbitrary consider algorithms on
prime-field presentations, respecting equivalence
after extension to k.

There are infinitely many pairwise derived inequivalent
algebras among the A_n which agree on **every** such
invariant, with the same examples for all extensions
of the prime field.

For the proof construct uniformly enumerable disjoint
sets C_i containing 2i. Reserve odd numbers x bijectively
for triples (i,j,e) with i<j and e an index of a partial
computable function. Simulate that function on x.
On output 0 put x in C_i and on output 1 put x in C_j.
Make no other assignments. There is no computable set
containing C_i and disjoint from C_j since its characteristic
function fails on the reserved x for its own index.
Take E to have the C_i as classes, leaving any unassigned
points singleton. Its graph is computably enumerable.
The A_{2i} are pairwise inequivalent. If a computable
invariant had distinct values on two of them, comparison
on A_n with its value on A_{2i} would give the forbidden
computable set.

The quantifier over invariants is simultaneous. The
algorithms must be defined on the whole ambient input
family, including the unassigned indices. Only asking
for an algorithm on the distinguished sequence of
pairwise inequivalent representatives would change
the question completely.

## 3. For example, full Hochschild rings over finite fields

For any fixed finite extension of a finite prime field,
the pairwise inequivalent examples in §2 have isomorphic
graded Hochschild cohomology **rings**, with isomorphic
graded dual Hochschild homology modules under the same
isomorphism. In fact one can include the entire graded
two-object category of derived maps between the diagonal
bimodule and its k-dual. These isomorphisms exist already
over the finite prime field and thus persist by extension
to arbitrary fields of that characteristic.

Here are the details. Under a standard equivalence given
by inverse bimodule complexes U (B-A) and V (A-B),
the tensor equivalence on bimodules

    X ↦ U ⊗ᴸ_A X ⊗ᴸ_A V

carries A to B and DA to DB, where D is k-duality.
For the second assertion dualize U ⊗ᴸ_A V ≅ B.
Tensor-Hom adjunction first uses

    RHom_A(V, DA) ≅ RHom_A(V,A) ⊗ᴸ_A DA ≅ U ⊗ᴸ_A DA,

then applies RHom_{Aᵒᵖ}(U,−), which tensors on the
right by RHom_{Aᵒᵖ}(U,A)≅V. These identities follow
by one-sided perfection and uniqueness of the adjoint
to each equivalence, or directly by evaluating the
inverse bimodule pairings. The two-sided complexes
exist by Rickard's theorem as used in [the original
reduction](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md). Thus the graded category,
including all compositions, is invariant. Its A-to-A
part is HH^*(A), and the A-to-DA part is D HH_*(A)
by ordinary tensor-dual adjunction on the bar resolution,
with the module structure given by composition.

All negative degrees vanish. For each b the truncation
through degree b with products of higher degree set to
zero is a computable invariant up to isomorphism over
a finite field. Finite initial projective resolutions
and lifts of cochains to chain maps compute the maps
and compositions, and isomorphisms of these finite
structures can be tested by enumeration. The sets
of graded isomorphisms fixing the two object labels
are therefore nonempty and finite for each b by §2.
Restriction defines a finitely branching tree with
vertices on every level. An infinite branch gives
the full isomorphism. Extension of scalars commutes
in each degree by the same finite resolution
computations. No claim of an effective choice of
the branch is needed.

Over characteristic zero the same argument of §2
still forces equality of all separately computable
numerical invariants, including all Hochschild
dimensions. The finite branching argument used here
for simultaneous isomorphisms specifically uses the
finite base field.
