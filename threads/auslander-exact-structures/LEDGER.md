# Thread: Auslander bijections and exact structures

Status: dormant (owner status audit 2026-12-30; last work 2026-10-23)
Active mode: none (dormant)
Last updated: 2026-10-23T08:53:31+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)

## Owner direction

On 2026-10-23, after an overview of morphisms determined by objects, the owner wrote:

> Okay good. And then I want you to consider an application of it in rep theory I am interested in: AR theory, subcategory combinatorics, derived cat, or other things me (Haruhisa enomoto) will be interested in. Make new threads and explorer.

Interpretation (agent): create threads and explore applications of Auslander
bijections in these areas. This thread studies exact structures through their
factorization lattices. It is not an exact-resolution campaign or authorization
to resume the old Auslander--Solberg/OP bridge. No manuscript work is included.

Later on 2026-10-23, referring to the first application, the owner wrote:

> For point 1, I am not sure but natural thing is considering exact category and do the similar things for Auslander bijection in exact category. Are there any such things?

Interpretation (agent): check the intrinsic exact-category theory and use it
as the baseline before pursuing applications.

## Conventions

A is a finite-dimensional algebra over a field k; mod A means finite-dimensional
left modules. Exact structures are Quillen exact structures on the fixed additive
category mod A. A right C-determined morphism is considered up to mutual
factorization. The representation examples use the category of representations
of the displayed oriented quiver, with interval modules explicitly specified.

## Current theory map

Jiao--Le already establishes the intrinsic exact-category bijection for
right C-determined deflations when C lies in the AR domain, with target the
submodule lattice of projectively stable Hom. Under AR duality it applies
to every C and every deflation has a determiner. The
[source check and specialization](notes/2026-10-23-085018-intrinsic-exact-category-bijection-literature.md)
correct the initial literature framing; the basic extension to exact
categories is established literature. Enough projectives are not required.

The [scope comparison](notes/2026-10-23-085331-full-versus-restricted-bijection.md)
qualifies this: it extends the epimorphism part of Auslander's theorem, not
the full arbitrary-map bijection. For C=A the full module bijection is Sub Y,
whereas its deflation restriction is a singleton. Full arbitrary-map
results have a separate additive-category framework, such as dualising
k-varieties. AR duality for an exact structure is not a substitute for those
hypotheses.

The [initial investigation](notes/2026-10-23-083140-exact-deflation-intervals-and-finite-detection.md)
identifies the right C-determined E-deflations into Y with the interval above
the E-projectivity ideal P_E(C,Y) in the submodule lattice of Hom(C,Y).
This is a specialization of Jiao--Le, also obtained in the initial proof
using the classification by projectivity ideals; it is not a new
classification claim.

Finitely many determiner modules distinguish every exact structure exactly in
representation-finite type. A type-A3 example shows that one such interval does
not determine the interval of a join. A Kronecker example exhibits a projective
line of maps excluded by the smallest exact structure containing all AR sequences.

These deductions are proved/agent, not independently audited or owner-checked.
Schlegel's exact-structure/ideal correspondence and the AR-generated structure
are existing literature inputs, not discoveries of this investigation.

## Current opportunities

- Start intrinsic applications from Jiao--Le's theorem. The arbitrary-map
  analogue and the restricted deflation bijection must not be conflated.
  Zhao--Tan--Huang's extriangulated continuation is the next direct source;
  only its abstract and introduction have been checked here.
- Use the intervals to study fibers of restriction to a fixed finite set of
  determiners. The first result rules out global finite detection in infinite
  type, but does not classify these fibers or their maximal elements.
- Determine what additional data make joins of exact structures calculable
  from finitely many intervals in a specified family. The A3 witness rules out
  any rule using only the two intervals at the same pair (C,Y).
- Compare the geometric loci defined by P_E(C,Y) with Schlegel's classification
  by purity and generic modules. Fixed dimension-vector loci are Grassmannians
  of quotients; a new result must go beyond this formal observation.

The companion [extension-generation thread](../auslander-extension-generation/LEDGER.md)
studies functorial finiteness and Auslander coordinates for torsion classes (compare [`exact-structures`](../exact-structures/LEDGER.md) for joins/maximum exact structures outside weakly idempotent-complete categories). Existing parked
exact-structure interpolation work is not resumed by this checkpoint.
