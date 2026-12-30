# Chiral mesh OP refutation probe

Date: `2026-07-11T15:40:40+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/chiral_mesh_refutation_probe.py --out-json data/op-invariance/chiral_mesh_refutation_probe.json --out-md results/op-invariance/chiral_mesh_refutation_probe.md`

Conventions: basic finite-dimensional algebras over `GF(2)`, right modules. Quotient closure means `ind Fac(add C)`, including quotients of direct sums. The submodule computation uses the independent joint-kernel criterion. Every row compares `R_Q(A)`, `R_S(A)`, `R_Q(A^op)`, and `R_S(A^op)`.

This is a targeted construction test, not a census.

| case | indecs | profile sum | nonpal | Fac multi-source rules | max arity | triple OP/duality |
|---|---:|---:|---:|---:|---:|---|
| `auslander_A3_fork` | 18 | 3528 | yes | 4 | 2 | MATCH |
| `auslander_A4_left_cut` | 23 | 40320 | yes | 3 | 2 | MATCH |
| `fork_mesh_one_extra_cut` | 17 | 2688 | yes | 2 | 2 | MATCH |
| `unequal_flagged_diamond` | 36 | 195840 | yes | 44 | 2 | MATCH |

## auslander_A3_fork

Auslander algebra of the chiral hereditary A3 fork.

Chirality certificate: target presentation has one quiver source and two quiver sinks; its opposite has two sources and one sink.

Profile: `[1, 6, 21, 55, 115, 202, 305, 402, 469, 487, 452, 375, 277, 181, 103, 50, 20, 6, 1]`

Fac dependency factors: [1, 1] · [1, 1] · [1, 1, 2, 1, 1] · [1, 1, 2, 1, 1, 1] · [1, 2, 3, 5, 4, 3, 2, 1]

Sub dependency factors: [1, 1] · [1, 1, 2, 1, 1, 1] · [1, 2, 3, 3, 2, 1] · [1, 2, 3, 5, 4, 3, 2, 1]

Component products verified: Fac `True`, Sub `True`.

Minimal Fac/Sub Horn hypergraphs isomorphic: `False`.

## auslander_A4_left_cut

Auslander algebra of linear A4 with the left length-two path killed.

Chirality certificate: base bound quiver is not opposite-isomorphic: the unique reversal moves the zero relation from the left length-two path to the right.

Profile: `[1, 8, 36, 117, 302, 652, 1214, 1989, 2907, 3826, 4564, 4955, 4907, 4435, 3654, 2736, 1852, 1124, 604, 282, 111, 35, 8, 1]`

Fac dependency factors: [1, 1] · [1, 1, 1] · [1, 1, 1] · [1, 1, 1, 1] · [1, 1, 1, 1] · [1, 1, 2, 1, 1, 1] · [1, 2, 3, 4, 4, 3, 2, 1]

Sub dependency factors: [1, 1] · [1, 1, 1] · [1, 1, 1] · [1, 1, 1, 1] · [1, 1, 1, 1, 1] · [1, 1, 2, 1, 1, 1] · [1, 2, 3, 4, 3, 2, 1]

Component products verified: Fac `True`, Sub `True`.

Minimal Fac/Sub Horn hypergraphs isomorphic: `False`.

## fork_mesh_one_extra_cut

one-sided mesh quotient of Aus(k(1 -> 2 <- 3)).

Chirality certificate: quiver has one source and two sinks; the opposite has two sources and one sink.

Profile: `[1, 6, 21, 54, 110, 187, 272, 344, 383, 377, 329, 254, 172, 101, 50, 20, 6, 1]`

Fac dependency factors: [1, 1] · [1, 1] · [1, 1, 2, 1, 1] · [1, 1, 2, 1, 1, 1] · [1, 2, 3, 4, 3, 2, 1]

Sub dependency factors: [1, 1] · [1, 1, 2, 1, 1, 1] · [1, 2, 3, 3, 2, 1] · [1, 2, 3, 4, 3, 2, 1]

Component products verified: Fac `True`, Sub `True`.

Minimal Fac/Sub Horn hypergraphs isomorphic: `False`.

## unequal_flagged_diamond

commutative diamond with one lower and two upper flag edges.

Chirality certificate: the unique split and merge vertices have unequal one-sided flag lengths, so the bound quiver is not opposite-isomorphic.

Profile: `[1, 7, 28, 84, 207, 441, 839, 1456, 2339, 3515, 4980, 6690, 8558, 10459, 12243, 13754, 14852, 15434, 15448, 14900, 13852, 12411, 10712, 8899, 7107, 5447, 3997, 2799, 1862, 1169, 686, 371, 181, 77, 27, 7, 1]`

Fac dependency factors: [1, 1] · [1, 1, 1] · [1, 1, 1, 1] · [1, 2, 3, 5, 7, 8, 9, 10, 9, 8, 7, 5, 3, 2, 1] · [1, 2, 4, 6, 7, 9, 10, 11, 11, 10, 9, 7, 5, 4, 3, 2, 1]

Sub dependency factors: [1, 1] · [1, 1, 1] · [1, 2, 3, 5, 5, 5, 5, 3, 2, 1] · size 24

Component products verified: Fac `True`, Sub `not enumerated`.

Minimal Fac/Sub Horn hypergraphs isomorphic: `not tested`.

## Outcome

No OP mismatch occurs. The exact component data for `auslander_A3_fork` exhibits a Boolean-factor migration rather than an isomorphism of the two Horn systems; the accompanying thread note proves that local identity directly from its implications.
