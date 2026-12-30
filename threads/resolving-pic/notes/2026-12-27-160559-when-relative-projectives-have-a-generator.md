# When relative projectives have a generator

Date: 2026-12-27T16:05:59+09:00
Agent: Codex /root
Status: proved/agent. This deduction has no independent audit or owner check.

Let A be an Artin algebra and C a full additive summand-closed,
extension-closed subcategory of mod A with the inherited exact structure.
Write p and i for the cardinalities of the sets of indecomposable
projective and injective isomorphism classes in C.

## Enough projectives

Covariant finiteness gives enough projectives. Here is a module proof
of the [standard approximation argument](../../auslander-questions/notes/2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md).

For X in C take a projective presentation 0 → K → Q → X → 0
with Q projective in mod A. Push it out along a minimal left
C-approximation a of K to obtain

    K  →  Q  →  X
    ↓a    ↓     ‖
    L  →  P  →  X.

Both rows are short exact and P belongs to C. To split an extension
0 → Z → B → P → 0 with Z in C, lift Q → P to Q → B.
The restriction to K lands in the inverse image D of L in B.
Since D is an extension of L by Z, it belongs to C. Thus K → D
factors as h a for some h from L to D. The composite u of h with
D → L satisfies u a = a, so u is invertible. Replacing h by h u⁻¹
preserves h a and gives a section over L. This section and the lift
on Q agree on K, hence give a section over P by the pushout property.
Thus P is relative projective. Duality gives enough injectives under
contravariant finiteness.

When there are enough projectives, p is finite exactly when C has an
exact projective generator. Take the sum of representatives in one
direction. Conversely every projective splits off the source of any
deflation onto it, so is in add G for any such generator G.

A minimal left C-approximation A → U already supplies an ordinary
generator by factoring epimorphisms from finite free modules. Every
surjection from an object of C to U splits by lifting the approximation
and using minimality. But the kernels of the generating epimorphisms
need not be in C. In the [infinite rigid example](../../auslander-questions/notes/2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md)
and its [extension to every field](../../self-orthogonal-pathologies/notes/2026-12-05-013741-one-and-two-sided-rigid-approximations-over-arbitrary-fields.md),
every deflation splits and no single object contains all indecomposables
in its additive closure.

## Consequences for counting

Assume functorial finiteness. Then C is a dualizing variety over the
Artin base. Indeed restriction from mod A preserves finitely presented
functors in either variance. For a restricted representable use an
approximation, then approximate its kernel or cokernel to present the
relations. Every finitely presented functor on C is the restriction of
one on mod A by extending its presentation. Pointwise duality therefore
restricts from mod A to C.

By [claim 154](../CLAIMS.md#154-intrinsic-counting-by-the-exact-grothendieck-group)
and its dual, finiteness of either p or i implies finiteness of both.
In this case K₀(C) is free of rank (p+i)/2. Over an algebraically
closed field, or when both generator endomorphism algebras are split
over the field, p = i = rank K₀(C).

Over any field, if both counts are infinite they are both ℵ₀.
Each relative projective or injective is rigid in mod A by extension
closure. Over an algebraic closure there are only finitely many
[rigid modules of each dimension](../../auslander-questions/notes/2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md#rigidity-supplies-countability).
Scalar extension preserves rigidity and detects isomorphism classes.
Indeed an isomorphism over the algebraic closure is defined over a
finite extension. Restricting scalars gives isomorphic direct sums
with the same positive multiplicity, so Krull–Schmidt applies.

## Canonical implications

This corrects the earlier restriction on [AUS-037](../../auslander-questions/status/AUS-037.md).
Under its finite-count hypotheses the generators are automatic.
Over a fixed field [ENO-047](../../enomoto-questions/STATUS.md#eno-047)
including infinite counts, AUS-037 and resolving PIC are equivalent
as universal assertions by [claim 4](../CLAIMS.md#4-equivalent-resolving-dualizing-exact-and-good-wakamatsu-counting-conjectures).
All three hold over algebraically closed fields in every characteristic.
The infinite case uses no counting theorem for finite lists beyond the
existence of the opposite generator when one list is finite.
