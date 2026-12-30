# Corner determination through fifty candidate full-support rays

Date: 2026-09-06T09:47:56.822250+09:00
Agent: Codex
Status: verified-computationally

Among the 1,169 necessary connected corner collections, exactly 1,068
have at most fifty full-support vectors satisfying all corner-section
inequalities. The exact geometric completion conditions, together with
sign-coherent wall normals and all rank-three ray-reduction tests, leave
306 collections with one possible g-fan and 762 with none. All 306 fans
are pairwise inequivalent under S₄ × {±1}. There are 101 collections
outside this closed scope. Algebraic realization is a separate condition.

## New closed strata

The [earlier reduction note](2026-09-06-084732-rank-three-reductions-exclude-five-completions.md)
provides the lower-rank necessity theorem and the exact integral comparison
against all 61 source fans. Extend the same construction to the four whole
strata 16–20, 21–25, 26–30, and 31–50, enabling sign-coherent wall normals
before enumeration. The counts below are after the certified arrow filter.

| Candidate full-support rays | Collections | Geometric fans | Fans passing reductions | No possible fan |
|---|---:|---:|---:|---:|
| 16–20 | 142 | 12 | 12 | 130 |
| 21–25 | 155 | 18 | 12 | 143 |
| 26–30 | 74 | 3 | 3 | 71 |
| 31–50 | 26 | 1 | 1 | 25 |

In the 21–25 stratum, collections 738 and 5720 each have four geometric
completions. In each collection, completion index two passes every ray
reduction test, whereas indices zero, one, and three fail. Thus these
six extra triangulations cannot be g-fans over any field. No additional
multiple completion survives in the new scope.

Every completion search exhausted to UNSAT. The geometry verifier checked
all emitted fans, including exact corner agreement, unimodularity, convexity,
positive mutations, flagness, exact orthant volumes, and cone intersections.
It used the finite-normal separation criterion, separately formulated from
the generator's rational linear feasibility checks. Reduction certificates
contain exact quotient bases and explicit matches to source fans, and all
were verified. The cumulative aggregation also checked all 102,152
inverse-cone rows of the 306 survivors, including the older strata where
the wall condition was not enabled during generation. None failed.

## Exact combinatorial implementation

The finite formulation and its completeness proof remain those in the
[corner-completion note](2026-09-06-080954-corner-atlases-and-exact-completion.md).
For larger strata, clique enumeration now intersects successive ordered
neighbor sets, rather than testing every vertex subset. This enumerates
exactly the same cliques without imposing any coverage cap.

Candidate cone inverses can be propagated without repeated matrix inversion.
If G has columns x,v₁,… and the mutation replaces x by
−x+Σ aᵢvᵢ, then G′=GM, where M is the identity except for this column.
One has M²=I. Thus G′⁻¹=MG⁻¹: negate the row for x and add aᵢ times
its old row to each other row. Reordering the new columns reorders the
inverse rows. Starting from the projective basis, all operations are exact
integers and each resulting basis stays unimodular. The maintained tests
compare these inverses directly with exact SymPy inversion.

The 16-completion atlas-zero case was checked against its previous full
solution set after both optimizations. The solution set was unchanged.
These optimizations affect how the same finite formulation is built and
checked; they add no mathematical exclusion.

## Canonical implications

The present corner-determination frontier is 1,068 collections, with 306
possible fans and 101 collections still uncompleted. The new certificates
and all regeneration commands are in the
[computation manifest](../../../results/g-fan-classification/rank-four-completions-through-50.md).
