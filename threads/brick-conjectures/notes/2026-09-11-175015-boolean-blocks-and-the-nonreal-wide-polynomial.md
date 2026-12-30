# Boolean blocks in lattices and the nonreal wide polynomial

Date: 2026-09-11T17:50:15.556329+09:00
Agent: /root
Status: proved/agent; finite decomposition verified from the rational Hom certificate

## A rank-preserving Boolean block is determined by its atoms

Let L be a lattice equipped with an integer rank function strictly increasing
along strict inequalities. Suppose f maps the Boolean lattice B_d injectively
into L, preserves order, and satisfies rank(f(S))=j+|S|. Then, for every
nonempty S, f(S) is the join of f({i}) over i in S. The empty join in the
interval above f(empty) is f(empty).

Proof by induction on |S|. The assertion is immediate for singletons.
For |S|=r≥2, let z be the join of the atoms indexed by S. The induction
hypothesis says that z dominates f(T) for every (r−1)-element subset T
of S. Choose two distinct such subsets. Their images are distinct and
both have rank j+r−1. Therefore z has rank at least j+r: otherwise it
would equal both images. On the other hand z≤f(S), whose rank is j+r.
Strict rank increase gives z=f(S).

It follows also that the induced order on the image is exactly Boolean.
Indeed, if f(S)≤f(T), the join formula gives f(S union T)=f(T), and
injectivity forces S⊆T. Thus the extra comparisons allowed by Petersen's
general poset definition cannot occur for a rank-preserving block in a
lattice. No semimodularity hypothesis is used.

Consequently all such blocks in a finite graded lattice can be enumerated
by choosing their bottom, choosing covers as atoms, and checking the ranks
and distinctness of all subset joins. Successive joins supply an exact
pruning rule: adjoining an atom must increase the rank of every old face
by one and yield no repeated image. This observation does not imply that
the unique full Boolean block in a symmetric Boolean decomposition must
be the canonical Serre-subcategory block.

## The eight-vertex example has a symmetric Boolean decomposition

Let A=CQ/J² be the algebra of
[the real-rootedness counterexample](2026-09-11-162327-finite-wide-rank-polynomials-need-not-be-real-rooted.md),
with arrows 0→1, 0→2, 0→3, 4→0, 4→5, 4→6, 7→6. Its wide lattice has
2,884 elements and rank numbers

```text
1, 31, 231, 689, 980, 689, 231, 31, 1.
```

It admits a symmetric Boolean decomposition consisting of

```text
1 copy of B8, 23 copies of B6, 65 copies of B4,
28 copies of B2, and 4 copies of B0.
```

Each B_(8−2j) starts at ambient rank j. The B8 in the certificate is
formed by the Serre subcategories on all subsets of the eight simple
modules. A solver-free verifier reconstructs the whole wide lattice
from the existing complete Hom/torsion certificate, checks every element
appears exactly once, and checks every Boolean edge is an inclusion with
consecutive ranks. Hence this is a proof of the asserted finite
poset property, independent of the SAT solver's correctness.

The original rational Hom table, its completeness argument and scalar
extension to C remain the inputs established by Claim 39. Reconstruction
uses all 31 indecomposables and all 2,884 torsion classes, not a truncated
module list. The same certificate works over Q, F2 and F5 because those
complete Hom tables agree, as already checked in the original witness.
The result is proved/agent over C and verified at the stated finite-field
scopes. It is not promoted to an assertion in arbitrary positive
characteristic.

The decomposition implies that the wide lattice is strongly Sperner. Its
polynomial still has four nonreal roots, by Claim 39. Thus even for finite
wide lattices, a symmetric Boolean decomposition does not imply
real-rootedness. This separates these properties without refuting the
Boolean conjecture.

## Source, computation and search scope

The conjecture remains the one on
[Enomoto's Questions](https://haruhisa-enomoto.github.io/questions/#wide-subcategories),
checked September 11, 2026, under allocation 54. Petersen,
*On the shard intersection order of a Coxeter group*,
[arXiv:1108.5761v2](https://arxiv.org/abs/1108.5761v2),
`source/arxiv-source.tex`, lines 1663–1675, gives the exact Boolean
embedding definition used here. The source catalog was checked before
reading it. The lemma above is proved here; it is not a claimed new
literature result or a separate campaign resolution.

The [manifest](../../../results/brick-conjectures/nonreal-wide-polynomial-boolean.md)
records software, conventions, certificate paths and exact commands.
Scratch exploration enumerated all symmetric block candidates in this
lattice: 5,314 with bottom rank 0, 41,191 with bottom rank 1, 56,616
with bottom rank 2, 18,832 with bottom rank 3, and 980 singletons at
rank 4. Fixing the canonical B8 left 53,933 disjoint candidate blocks.
The ordinary Z3 solver returned unknown at the explicit 60-second
exploratory limit; its QF_FD solver found the displayed certificate
within the same limit. Neither timeout is an infeasibility result.
The durable generator uses QF_FD without a time limit, and the durable
verifier uses no solver. The discovery result was preserved without
rerunning the full search merely to reproduce bytes.

Before the Boolean search, exact matchings in L times chains of lengths
1,...,8 established the eight strong-Sperner bounds for this one lattice.
They are subsumed by the Boolean certificate and are not separately
promoted. The scratch files are under
`.research-scratch/brick-conjectures/sperner-next/`.

## Saved rank-six continuation

The saved input `gentle-completion/rank-6-check.json` under
`.research-scratch/brick-conjectures/` contains 303 path cases from an
incomplete earlier presentation catalog. Earlier Boolean searches returned
SAT for indices 0–63. This continuation returned SAT for all indices 64–205,
with decompositions saved in
`.research-scratch/brick-conjectures/sperner-next/rank-six-fd-results.json`.
Thus 206 saved cases have positive decompositions. Index 206 returned
unknown after a deliberate interrupt; indices 207–302 were not attempted.
Unknown is not an infeasibility result, and the resumable script retries
that case. No computation remains running.

These are exploratory positive certificates in a partial saved catalog,
not an exhaustive rank-six census or a proof of the general conjecture.
The enumeration was stopped because further positive examples did not
address the structural compatibility requirement in the
[zero-node gluing theorem](2026-09-11-175852-wide-lattice-gluing-at-zero-nodes.md).
No new durable computation claim is based on this scratch continuation.

## Correction to the earlier enumeration warning

The earlier allocation-54 note said that general Boolean embeddings need
not be join-generated. That warning is valid for arbitrary posets but is
incorrect for the graded lattices used in this project, by the lemma above.
The distinct warning remains valid: failure to extend one chosen full B_n
block does not exclude decompositions using another full block. Earlier
positive certificates are unaffected.

## Canonical implications and remaining problem

The owner renewed the free-choice goal after Claim 39. This continuation
strengthens Claim 39 with a Boolean decomposition of its particular wide
lattice. It adds no new allocation or full-pool resolution. Allocation 54
is still open, and the new goal is active and unachieved. All exclusions
and free-pivot authority persist.

The proposed obstruction in the eight-vertex example is now closed: the
example satisfies the conjecture. A general argument for partitioning an
arbitrary finite wide lattice into these blocks is still missing. The
zero-node gluing theorem above supplies a structural reduction, with a
specific compatibility condition still to prove. The join
lemma makes finite block searches exhaustive but does not prove that a
partition exists. More variations on this positive example are not a
promising next attack. No computation remains running.
