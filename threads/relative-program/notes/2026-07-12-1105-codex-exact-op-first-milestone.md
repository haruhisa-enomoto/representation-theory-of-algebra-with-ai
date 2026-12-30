Date: 2026-07-12 11:05 JST
Agent: codex
Type: handoff

# Exact-category OP research program: first milestone synthesis

## Milestone reached

The approved program now has a coherent first package: precise relative OP
notions, formal duality and deformation reductions, a focused literature map,
a complete small-Dynkin induced-category calculation, and complete paired
exact-structure cubes including a chiral nonhereditary example.

For a finite Krull--Schmidt exact category `E`, write

```text
R_def(E;q) = sum_{C admissible-quotient-closed} q^{|ind C|},
R_inf(E;q) = sum_{C admissible-subobject-closed} q^{|ind C|}.
```

Graded relative OP is equality of these polynomials; weak relative OP is
equality at `q=1`.  The admissible-quotient/subobject wording is intentional:
the literature also uses “deflation-/inflation-closed” for a different
two-out-of-three convention.

No graded or weak failure was found.  More strongly:

1. Every induced exact category on a torsion or torsion-free class of every
   orientation of split Dynkin `A_n`, `2 <= n <= 4`, satisfies graded relative
   OP over an arbitrary field.  The certificate computes 318 representative
   instances and covers all 804 oriented instances.  This is
   `verified-computationally`, with field transfer proved by the interval
   Hom-character argument in
   `2026-07-12-1050-codex-type-a-field-independence-audit.md` and its
   support-pair clarification.
2. Over `GF(2)`, every exact-structure-cube vertex for every orientation of
   hereditary `A2` and `A3` satisfies graded relative OP.
3. Over `GF(2)`, all 32 exact structures on the chiral lollipop

   ```text
   k(1 -a-> 2, x:2->2)/(a*x,x^3)
   ```

   satisfy graded relative OP.  The algebra is not isomorphic to its opposite,
   so this is not formal self-duality.

Consequently weak OP holds throughout all these scopes, but it has not yet
separated from graded OP.

## Structural picture

The formal note `2026-07-12-1030-codex-relative-op-formalities.md` proves:

- exact opposition swaps the two profiles;
- an exact anti-self-equivalence forces graded OP;
- split exact structures have profile `(1+q)^n`, and finite exact products
  multiply profiles;
- refinement of an exact structure decreases each profile coefficientwise;
- for the AR-wall cube on `mod A`, duality transports a wall ending at `Z` to
  the opposite-algebra wall ending at `D_k(tau Z)`:

  ```text
  R_inf(E_D(A);q) = R_def(E_{D^vee}(A^op);q),
  D^vee = {D_k(tau Z) : Z in D}.
  ```

Thus vertexwise relative OP is a paired deflation-cube identity.  Reusing the
same printed wall labels on both sides is generally wrong.

The literature audit `2026-07-12-1037-codex-exact-op-literature-map.md` found
no published graded or weak relative OP theorem.  It does supply two important
facts.

1. Every Hom-finite, finite-indecomposable exact category in the intended
   scope has AR conflations after identifying its additive category with
   `proj End(G)`.  AR endpoints biject nonprojectives and noninjectives, so

   ```text
   # indecomposable projectives = # indecomposable injectives.
   ```

   Since these are the `q^(n-1)` coefficients of the two profiles, the first
   possible OP defect lies strictly below corank one.  The apparent top-layer
   obstruction is vacuous in the intended finite-type setting.
2. Exact structures on such a finite additive category form the dotted-AR-arrow
   Boolean family, paired by opposition.  Deformation is therefore not merely
   an example source: it is a natural coordinate system for the general finite
   exact-category question.

For induced torsion(-free) categories, one side is an ambient trace and the
other is genuinely kernel/cokernel-starved.  Ambient OP and ordinary
torsion-pair duality do not prove the internal identity.

## Mechanisms separated by the data

The positive result is not explained by any of the most obvious stronger
symmetries.

### No objectwise closure-system isomorphism

For linear `A3`, the torsion exact category

```text
add{M[1,1],M[1,2],M[1,3],M[2,2],M[2,3]}
```

has common profile

```text
[1,3,5,5,3,1],
```

but none of the `5! = 120` ground-set permutations identifies its deflation
and inflation closure systems.  The equality is aggregate even here.

### Palindromicity is independent

Among the 318 representative type-A induced categories, 29 common profiles
are nonpalindromic.  Among the 100 source/opposite profiles in the paired cube
certificate, only 56 are palindromic.  The zigzag junction class has common
profile `[1,4,5,3,1]`.  Hence relative OP does not imply palindromicity.

### Common words and strong quasi-heredity are independent

The old `A4(RLR)` torsion-free witness

```text
F = all intervals except [1,1] and [3,3]
```

was reverified by

```text
bash tools/uv-run python \
  archive/2026-07-11-structural-reset/scripts/python/escaping_quotient_hunt.py
```

to be stuck (indeed `U=F`), so Theorem W gives no common deflation--inflation
deletion word.  Nevertheless the new certificate gives

```text
R_def(F;q) = R_inf(F;q)
 = [1,6,14,19,19,15,9,4,1].
```

Thus common shellability / the proposed relative strong-QH bridge is not
necessary for graded OP.

### Frobenius syzygy is not the formal mechanism

In `mod k[t]/(t^3)`, syzygy swaps the two nonprojective indecomposables but
sends the closed singleton `{M1}` to the nonclosed singleton `{M2}`.  The
broader Frobenius OP question remains open; stable syzygy does not act on the
two closure geometries in the naive objectwise way.

## Associated nice properties

The established foundation still applies: both closure systems are convex
geometries, with their canonical-join, forcing, supersolvability, shelling,
and greedoid consequences.  The new bounded data add:

- all 318 type-A induced-category common profiles are unimodal and
  coefficientwise bottom-heavy below the middle;
- all 100 profiles in the paired deformation certificate have the same two
  properties;
- palindromicity fails in both packages;
- AR balance forces equality of the corank-one coefficients for every finite
  exact category in scope.

Only the stated finite scopes are computationally certified.  Unimodality and
bottom-heaviness remain separate general questions, not consequences of OP.

## Working conjecture ladder and next central question

The evidence motivates three nested open questions, without yet promoting any
of them to an official ledger conjecture.

1. **Dynkin induced OP:** do all torsion and torsion-free classes of every
   Dynkin path algebra satisfy graded relative OP?
2. **Cube OP:** for every representation-finite algebra, does every exact
   structure on `mod A` satisfy graded relative OP after the mandatory dual
   wall transport?
3. **Finite exact OP:** does every Hom-finite exact category with finitely many
   indecomposables satisfy graded relative OP?  If not, does weak OP survive?

The preferred next wave is deliberately two-pronged:

- make one targeted branching test (the hereditary `D4` three-subspace star,
  all induced torsion/torsion-free categories) to seek the first failure
  outside interval combinatorics;
- in parallel, seek an all-`A_n` structural proof using interval-production
  recursion or coupled aggregate cancellation.  The nonisomorphic `A3`
  witness rules out an objectwise relabelling proof.

After that, the deformation-side proof target is a paired wall-crossing law
for the defect polynomial

```text
Delta_D(q) = R_def(E_D(A);q) - R_def(E_{D^vee}(A^op);q),
```

not another positive census.  Frobenius examples should be tested only when
they lack an exact anti-self-duality; syzygy itself is not the route.

## Durable artifacts and verification

Type-A induced categories:

```text
lib/python/subcat/type_a_exact.py
lib/python/subcat/test_type_a_exact.py
experiments/relative-program/dynkin_type_a_relative_op.py
data/relative-program/dynkin_type_a_relative_op_a2_a4_v1.json
results/relative-program/dynkin_type_a_relative_op_a2_a4_v1.md
```

Paired deformation cubes:

```text
experiments/relative-program/paired_dual_deformation_op.py
data/relative-program/paired_dual_deformation_op_v1.json
results/relative-program/paired_dual_deformation_op_v1.md
```

Both main verifier commands and the three direct unit anchors were rerun by
the coordinator with all assertions passing.  Repository preflight also
passed.

## Proposed ledger changes

- On owner instruction to record progress, mark `relative-program` active
  under the approved exact-category OP research program and cite the mandate
  `2026-07-12-1024-codex-exact-op-program-mandate.md`.
- Add the formal definitions, opposition/anti-equivalence identities, dual
  wall-label formula, split/product/refinement facts, and the corank-one
  coefficient formula at `proved/agent`.
- Add AR endpoint balance in the finite-type scope as `proved/agent` from the
  exact literature input located in the literature-map note.
- Add the arbitrary-field `A2`--`A4` torsion(-free) result as
  `verified-computationally`, citing both field-audit notes and the paired
  certificate artifacts.
- Add the `GF(2)` complete-cube result for every `A2/A3` orientation and the
  32-vertex chiral lollipop as `verified-computationally`.
- Record the three separation examples: nonisomorphic closure systems,
  nonpalindromic common profiles, and the stuck/no-common-word `A4(RLR)` class
  satisfying graded relative OP.
- Split old ledger row 18 as proposed by the literature audit: torsion(-free)
  quasi-abelianity and agreement of intrinsic/ambient induced exact structures
  are source-certified, while the relative rejective and strong-QH bridge
  remains unverified.
- Do not yet promote the three conjecture-ladder questions to official rows
  without the owner's significance judgment.
