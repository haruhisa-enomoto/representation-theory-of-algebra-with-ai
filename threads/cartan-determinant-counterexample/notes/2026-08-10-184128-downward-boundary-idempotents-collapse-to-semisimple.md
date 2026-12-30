# Downward boundary idempotents collapse to semisimple cases

Date: 2026-08-10T18:41:28+09:00
Agent: codex

## Conclusion

McMahon's boundary-idempotent theorem does not produce a nontrivial
descendant of the smallest tensor higher-preprojective precluster category.
Over `GF(2)`, all 511 nonempty vertex-idempotent quotients were checked
exactly.  The inherited intersection category is `2`-precluster only for the
unchanged algebra and three semisimple quotients supported at the two extreme
vertices.  Their Hom determinants are respectively `0` and `+1`; no negative
orientation occurs.

This closes only the downward operation from the fixed Claim-94 category.
The upward theorem, which adds projective-injective boundary vertices to a
smaller precluster algebra, remains open and is now the relevant direction.

Evidence status: proved/literature for McMahon's idempotent preservation
criterion; verified-computationally over `GF(2)` for the complete 511-quotient
screen and every precluster axiom; proved/agent for the finite exhaustive
reduction.

## 1. Why this is the correct finite screen

Let `Gamma` and `C` be the 9-vertex algebra and fifteen-object precluster
category of Claim 94.  For a sum `e` of primitive vertex idempotents,
McMahon's downward theorem starts with

```text
C_e = C intersect mod(Gamma/<e>).
```

It gives sufficient Hom/tensor closure conditions under which `C_e` is
`2`-precluster.  Since there are only nine vertices, every possible vertex
idempotent quotient is represented by one of `2^9-1=511` nonempty retained
subsets.  Rather than merely test the sufficient hypotheses, the verifier
checks the defining precluster axioms on `C_e` itself.  Thus it cannot miss a
successful inherited category because McMahon's sufficient conditions happen
not to recognize it.

Literature locator: McMahon, *Boundary Idempotents and 2-precluster-tilting
categories*, arXiv:2102.01584v2, downward theorem at source lines 108--116
and 225--239; the converse boundary-extension theorem is at lines 119--128
and 253--276.

## 2. Exact quotient and module construction

For each retained vertex set `V`, form

```text
Gamma_V = Gamma/Gamma(1-e_V)Gamma.
```

At the presentation level this is the full subquiver on `V`, with each
relation projected by killing every path through a deleted vertex.  The
original QPA modules belonging to `mod Gamma_V` are exactly those whose
dimension vectors vanish off `V`; their retained arrow matrices define the
quotient modules.

For their basic list `C_V`, QPA checks:

```text
proj(Gamma_V) union inj(Gamma_V) subset C_V,
tau_2(C_V) subset C_V,
tau_2^{-1}(C_V) subset C_V,
Ext^1_Gamma_V(C_V,C_V)=0.                               (1)
```

The translation images are decomposed before testing membership.  Conditions
(1) are exactly the finite `2`-precluster axioms.  Successful cases receive a
complete Hom matrix and an exact Bareiss determinant.

## 3. Exhaustive outcome

Exactly four retained sets satisfy (1):

```text
V={1}:                 dim Gamma_V=1,   |C_V|=1,   det Hom=1,
V={9}:                 dim Gamma_V=1,   |C_V|=1,   det Hom=1,
V={1,9}:               dim Gamma_V=2,   |C_V|=2,   det Hom=1,
V={1,2,3,4,5,6,7,8,9}: dim Gamma_V=26,  |C_V|=15,  det Hom=0.
```

The first three quotients are semisimple; the fourth is the original algebra.
Every proper nonsemisimple quotient fails at least one defining precluster
axiom.  Therefore the downward boundary-idempotent operation has no
nontrivial input for the minimal-Auslander--Gorenstein/CM-Auslander compiler
in this ambient example.

Computational evidence and regeneration details:

- [`higher-preprojective-boundary-quotients-gf2.md`](../../../results/cartan-determinant-counterexample/higher-preprojective-boundary-quotients-gf2.md)
- [`higher-preprojective-precluster-boundary`](../../../experiments/cartan-determinant-counterexample/higher-preprojective-precluster-boundary)
- local certificate
  `data/cartan-determinant-counterexample/higher-preprojective-boundary-quotients-gf2.json`

## 4. Route consequence

Deleting boundary vertices from the Claim-94 algebra destroys the inherited
precluster structure before it can alter the CM orientation.  The remaining
McMahon mechanism is the converse construction: begin with a smaller algebra
whose `2`-precluster category is understood, add new vertices for which `Ae`
and `D(eA)` are projective-injective, and enforce the two `Ext^2` boundary
matching conditions.

That direction is theoretically preferable to a larger tensor census.  It
changes the projective boundary by design, preserves Gorensteinness through
precluster correspondence, and exposes the determinant change through a
small block extension of the Hom matrix.  The immediate task is to translate
the upward theorem into that block-determinant formula and then select an
extension with negative Schur complement before constructing its full CM
category.

## Canonical implications

- Claim 94 has no proper nonsemisimple descendant under inherited
  vertex-idempotent quotient over `GF(2)`.
- Downward boundary deletion is closed at the smallest tensor input; upward
  projective-injective boundary extension is the live boundary route.
- This is an exact 511-case structural screen, not an unrestricted statement
  about all idempotents, all coefficient fields, or all precluster categories
  of the quotient algebras.
