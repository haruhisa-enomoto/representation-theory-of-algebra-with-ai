# The twist-3 crown stratum: (D_4, s, 3) is sibling-free

Date: 2026-09-01T04:30:38+09:00

Agent: Claude (Fable 5)

## Scope and status

The residue-B scope caution (note 2026-09-01-030240) asked whether
the order-3 symmetry of type `(D_4, s, 3)` self-injective algebras
can realize sibling pairs or triples at `(0,3)` meshes.  Answer,
verified for s = 1..4: NO — every 3-middle mesh of these algebras,
at the self-injective level AND at the DK-terminal level, has three
pairwise NON-isomorphic charges on each polarity.  The order-3
symmetry permutes the three arm charges through tau-shifts without
ever identifying them.  Lemma B' survives its most dangerous
stratum, and a new cyclic stratum joins the evidence base.

## The crown presentation

The standard type `(D_4, s, 3)` algebra is realized as the twisted
repetitive quotient `B^ / <phi nu^s>` of the D_4 subspace algebra
(`B = k(o_1, o_2, o_3 -> c)`, `phi` the order-3 rotation).  Reading
off the quotient gives the "3-crown" with `4s` vertices `c_i`,
`o_{j,i}` (`i` in `Z/s`, `j` in `Z/3`) and arrows

```text
a_{j,i} : o_{j,i} -> c_i,
b_{j,i} : c_i -> o_{j,i+1}   (seam i = s-1: target o_{j-1,0}),
```

relations: `a_{j,i} b_{k,i} = 0` off the uniserial route
(`k != j`), and the three socle paths `b_{j,i} a_{j,i+1}` at each
`c_i` pairwise equal.  Then `P_{c_i}` has shape `c / (o_1+o_2+o_3)
/ c` (dim 5) and `P_{o_{j,i}}` is uniserial `o_j / c / o_{j'}`
(dim 3), so `dim Lambda = 14s`.  Certification (GF(2), s = 1..4):
self-injective, NOT special biserial, exactly `24s = 20s + 4s`
indecomposables — the stable count `f m_Delta |Delta| = 20s` of
type `(D_4, s, 3)` on the nose, with Nakayama permutation of
order 3 visible in the socle twist.

## Measurements (s = 1..4)

```text
s   dim  indec   chi    n   surplus  rejections  E_1  E_3  ell
1    14    24     6     4      2          4       12    4    6
2    28    48    12     8      4          8       24    8   12
3    42    72    18    12      6         12       36   12   18
4    56    96    24    16      8         16       48   16   24
```

Laws: `chi = 6s`, surplus `chi - n = 2s`, terminal
`E_1 - ell - E_3 = 2s` exactly; three-mesh types
`{(0,0): s, (0,3): 2s, (3,3): s}` at BOTH levels, with typewise
surplus `s(-1) + 2s(+2) + s(-1) = 2s` — Claim 30's compensation
identity holds with the two monochromatic families exactly paid
for by the `(0,3)` meshes.  All types among Claim 91's allowed
eight.  Conjecture A holds strictly on the family; since surplus
is DK-invariant, the twist-3 family never enters the equality
induction either (same defusal shape as Claim 94).

The behavior is UNIFORM in s, including `3 | s` (the rigidity
literature distinguishes `3 | u` for other invariants; the mesh
census does not care).

## Sibling census

Every 3-middle mesh at every level shows charge pattern
`(1,1,1)` on each polarity: no two of the three lower cokernels
(dually upper kernels) are isomorphic, at the algebra level or the
terminal level, s = 1..4.  Combined with the earlier census (9,978
three-middle meshes, only two sibling PAIRS, both in `s5`), sibling
pairs remain rare and triples unobserved even where the global
symmetry is order 3.

The `(P4)`/`(P5)` direct-sum quotient identities of the residue-B
note were also verified at every `(0,3)` mesh here (and on 6
hereditary Dynkin `(0,3)` meshes, 90 checks, in
`verify_mesh_quotient_identities.py`).

## Why the symmetry does not create siblings

In the stable quiver `Z D_4 / <rho tau^{-5s}>` the three middles of
a central mesh lie on ONE tau-orbit, but at distance `5s` in the
tau-direction: the identification `rho tau^{-5s}` maps a middle to
a TRANSLATE of the next one, never to a module isomorphic to it at
the same level.  Charges follow the same pattern: the three
cokernels are tau-shift relatives, not isomorphs.  A triple sibling
would need the rotation to act at tau-distance 0, which is not
admissible.  This is the conceptual reason Lemma B' can hope to be
a theorem: mesh-level order-3 symmetry of ISOMORPHISM classes is
exactly what admissibility of the twist forbids.

## Canonical implications

- Residue (B)'s scope caution is RESOLVED for s <= 4: the twist-3
  stratum contains no sibling at all.
- The census laws (Claim 30 surplus, Claim 91 types, DK chain)
  now cross-validate on THREE independent cyclic families
  (nonstandard D_{3m}, its pseudo-partners, twist-3 crowns).
- New reusable stratum: `build_crown(s)` in
  `experiments/magnitude-module-categories/verify_twist3_crown.py`.
