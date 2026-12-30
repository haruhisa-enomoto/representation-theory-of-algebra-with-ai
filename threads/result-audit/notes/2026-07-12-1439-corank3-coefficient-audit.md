Date: 2026-07-12 14:39 JST
Agent: codex
Type: proof

# Audit of the corank-3 coefficient theorem

Owner-directed ordinary audit (2026-07-12), outside the completed Q0--Q12
queue.  Source package:

- `2026-07-12-1112-claude-corank3-splitting-and-undecorated-theorem.md`
  (below: SPLIT);
- `2026-07-12-1234-claude-corank3-theorem-complete.md`
  (below: COMPLETE).

## Verdict

**Pass with minor repair**, for the stated scope: `A` basic and
representation-finite over an algebraically closed field, right modules.  I
independently reconstruct

```text
[q^(n-3)] R_Q(A;q) = [q^(n-3)] R_S(A;q),   n = |ind A|,
```

the closed quotient-side formula in COMPLETE Theorem 2, and the `n <= 7`
corollary after combining this theorem with the already audited bottom-rank
and top-corank results.

I found no circular reduction to OP, no use of closure under quotients of
single modules in place of direct sums, and no missing exceptional stratum.
The repairs are exposition and source hygiene, not missing mathematics:

1. expand the exhaustive three-case proof of the complement-triple
   characterization rather than announcing it after Lemmas A1--A4;
2. replace the vague `Bautista/ARS` no-loop attribution by the elementary
   irreducible-morphism argument, and give the exact ARS citation for trivial
   valuation;
3. in the mutual-type proof, state explicitly the standard projective-
   injective boundary fact that `P -> P/soc P` is minimal left almost split,
   and write the generalized unit-trick paragraph instead of only saying
   that Lemma E applies verbatim;
4. in the displayed closed formula, make the range `y nonprojective`
   explicit.

The first note's separate clean bad-chain ladder theorem is superseded by the
stronger bad-chain law in COMPLETE and is not needed by Theorem 1.  It is not
part of this claim-level verdict.

## 1. Actual dependency closure

The final theorem uses exactly:

1. the trace/generation criterion and the complement-triple typology in
   SPLIT section 1;
2. the type-(b) binomial cancellation using the previously audited
   level-2 wall identity;
3. the undecorated translation-quiver identity in SPLIT section 3;
4. SPLIT Lemmas B1, B2, and C;
5. COMPLETE Lemmas D and E, the backarrow proposition, and `M' = 0`;
6. the final count assembly in COMPLETE section 5.

It does **not** use SPLIT section 5's conditional correction/ladders, the
16-algebra computation, or any rank-4 assertion.

## 2. AR-quiver inputs and scope

The required standard inputs hold in the claimed scope.

- An irreducible morphism in `mod A` is mono or epi.  Thus an irreducible
  endomorphism of a finite-length indecomposable would be invertible, so an
  AR quiver has no loops.  This makes a separate no-loop theorem unnecessary.
- Over an algebraically closed field, finite representation type gives
  trivial AR valuation.  Consequently every AR middle-term multiplicity and
  every irreducible-arrow multiplicity used here is one; there are no parallel
  AR arrows.
- For a nonprojective `w`, the almost-split sequence
  `0 -> tau w -> E(w) -> w -> 0` gives
  `N^-(w) = N^+(tau w)` with multiplicities, and `tau` bijects the
  nonprojective and noninjective vertices.
- Each block of a representation-finite algebra has a finite connected AR
  quiver containing its projectives.  This is the connectivity input in
  Lemma D.

Exact local source check: M. Auslander, I. Reiten, and S. O. Smalø,
*Representation Theory of Artin Algebras*,
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`:
irreducible mono/epi at lines 8399--8412; middle-term multiplicity at lines
11408--11418; mesh/valuation transport at lines 11424--11468; finite-type
connectedness at lines 11535--11540; algebraically closed finite-type trivial
valuation at lines 11783--11791.

## 3. Complement triples: independent reconstruction

Let `D = ind A \ C`, `|D| = 3`.  The criterion

```text
C quotient-closed  <=>  t_C(w) != w for every w in D
```

uses the trace of `add C`, so it already includes generation by arbitrary
direct sums.  For nonprojective `w`, right almost splitness gives

```text
t_C(w) = w  <=>  t_C(E(w)) + tau w = E(w).                 (3.1)
```

After writing `E(w) = U + V` with `U` surviving and `V` deleted, (3.1)
reduces on the deleted coordinates to SPLIT (1.2).  If a deleted coordinate
is projective `P`, both the projected AR-kernel and `t_C(P)` lie in `rad P`,
so that coordinate cannot be filled.  If no in-neighbour of `w` is deleted,
the whole middle term survives and generates `w`.

Every closed `D` contains a projective: otherwise all projective covers
survive and generate every member of `D`.  Sorting by the number of deleted
projectives is now exhaustive.

- Three projectives are always allowed.
- With projectives `P,P'` and nonprojective `y`, closedness is equivalent to
  at least one arrow `P -> y` or `P' -> y`.
- With one projective `P` and nonprojectives `y,z`, each of `y,z` needs a
  deleted in-neighbour.  The possibilities are exactly: both receive an
  arrow from `P` (V); exactly one does and it points to the other (X); or
  neither does and `y,z` form a 2-cycle (M).  In X and M, the remaining
  deleted coordinate condition is precisely the displayed trace-defect
  condition.  These cases are disjoint once the `P`-adjacencies are fixed.

This proves, rather than computationally guesses, the announced typology.
The counting formulas for types (a), (b), and V follow immediately.

Writing `d_y = in_P(y)` and
`Lambda_Q = sum_{y nonprojective} C(d_y,2)`, the type-(b) count is

```text
sum_y [C(v,2) - C(v-d_y,2)].
```

The level-2 identity equates the two side-sums of `d_y`.  Expanding the
binomials therefore gives

```text
type_b(Q) - type_b(S) = -(Lambda_Q - Lambda_S).             (3.2)
```

No target-strength statement is hidden in this reduction.

## 4. The undecorated identity

Set `d(x) = out_{P^c}(x) = in_{I^c}(x)`.  SPLIT's chord split
`Ch = R-T` is exact: `R` counts all length-two chains starting at a
projective, while `T` counts precisely those whose endpoint supplies the
forbidden chord.  Mesh transport gives

```text
Lambda_Q = sum_{u not injective} C(out_P(u),2),
R_Q      = sum_{u not injective} out_P(u) out_{I^c}(u),
```

and the dual formulas replace `out_P` by `out_I`.  With
`a=out_P(u)`, `b=out_I(u)`, and `out_{I^c}(u)=d(u)+a-b`, direct algebra gives

```text
(R_Q-Lambda_Q)-(R_S-Lambda_S)
 = sum_v C(d(v)+1,2) ([v in I]-[v in P]).                   (4.1)
```

Combining (4.1) with V and the chord terms reduces the entire undecorated
identity to two walls:

```text
sum_{P in P} d(P)       = sum_{I in I} d(I),
sum_{P in P} e(W(P))    = sum_{I in I} e(U(I)).             (4.2)
```

The first is the already audited arrow-mesh cancellation.  For the second,
both sides count oriented transitive triangles with noninjective legs and
projective versus injective sink.

The partial bijection

```text
rho(a,b,c) = (tau c,a,b)
```

is valid exactly when the sink is nonprojective; its inverse is valid when
the source is noninjective.  Its components are cycles or finite paths
`T_i=(s_(i+2),s_(i+1),s_i)` with `s_(i+3)=tau s_i`.  On a maximal path
`T_0,...,T_M`, `s_M` is projective and `s_2` injective.  For `M>=2`, exactly
`T_M` contributes at the projective wall and exactly `T_2` at the injective
wall; for `M=0,1`, the forced injective leg makes both contributions zero.
Cyclic components meet neither wall.  This proves the second equality in
(4.2), including the short-orbit boundary cases.

Thus the translation-quiver theorem is a genuine independent theorem, not
an equivalent restatement of corank-3 OP.

## 5. Two-cycles

SPLIT Lemma C is correct.  If `P <-> w` with `P` projective, then `w` and
`tau w` occur in `rad P`, while `P` occurs in `E(w)`.  If
`w != tau w`, additivity of composition length gives

```text
len(rad P) >= len(w)+len(tau w) = len(E(w)) >= len(P),
```

a contradiction.  Hence `tau w = w`.

COMPLETE Lemma D also reconstructs.  A 2-cycle transports along its
`tau`-ladder.  If the ladder hits a projective or injective wall, Lemma C or
its dual supplies a fixed member.  Otherwise it is periodic.  For
`y_n=tau^n y`, `z_n=tau^n z`, the mesh at `y_n` contains the distinct
summands `z_n,z_(n+1)`, and conversely.  Length additivity yields opposite
inequalities and hence equality, forcing

```text
N^-(y_n)={z_n,z_(n+1)},   N^-(z_n)={y_n,y_(n+1)}.
```

The finite family of all `y_n,z_n` is consequently closed under all incoming
and outgoing AR arrows.  It would be a union of AR components containing no
projective, contradicting finite-type connectedness blockwise.

There is also an exact independent literature corroboration (not needed by
the proof): C. M. Ringel, *Bautista and the Development of the Representation
Theory of Artin Algebras*,
`references/derived/text/ringel-bautistas-work-artin-algebras.txt`, lines
545--567, records as a consequence of Bautista--Smalø's no-sectional-cycle
theorem that a pair of opposite irreducible maps has a `tau`-fixed endpoint;
the bibliography identifies R. Bautista and S. O. Smalø, *Nonexistent
cycles*, Comm. Algebra 11 (1983), 1755--1767, at line 840.  I did not need to
upgrade the claim to `proved/literature`, because the submitted proof is
independent and complete.

## 6. The trace expansion and the two residual strata

For a chain with `tau z=P`, let

```text
T = im(ell_y:P->y) + t_C(y),       q:y -> y/T.
```

If there is no backarrow `z->y`, every radical `f:P->y` factors through the
left almost split map `ell:P->E(z)`.  All middle summands other than `y`
survive, so modulo `q` only an endomorphism of `y` remains.  Since
`End(y)/rad End(y)=k`, its scalar part kills `ell_y`; factoring the radical
part through the sink map of `y` leaves

```text
q f = q e_P rho,       rho in rad End(P).
```

Applying the same reduction to `e_P` gives

```text
q e_P = q e_P rho',    rho' in rad End(P).
```

Since `1-rho'` is invertible, `q e_P=0`, hence `tr_P(y) <= T`.  On the
other hand, after deleting only `y,z`, the whole sink middle term at `y`
survives, so

```text
y = t_C(y)+tr_P(y) <= T.
```

Thus `T=y`: every no-backarrow `tau z=P` chain is bad.

If a backarrow exists, Lemma D makes `y` tau-fixed.  Meshing then gives
`y->P`; the irreducible map `y->P` is a proper mono, so `len y<len P`, and
the opposite irreducible component `ell_y:P->y` must be epi.  Its image is
all of `y`, so this chain is bad as well.  Conversely SPLIT Lemmas B1--B2
show that all other chains are good.  Therefore

```text
B_Q = sum_{P projective, noninjective} d(P),
```

and the level-2 wall equality gives `B_Q=B_S`.

For mutual type, choose the tau-fixed endpoint `z`.  Corank 1 gives

```text
y = t_C(y)+tr_P(y)+tr_z(y).
```

The absent arrows `P->y,z` imply `tr_P(y)<=t_C(y)`: use the left almost
split map out of `P` when `P` is noninjective, and the standard minimal left
almost split quotient `P->P/soc P` when it is projective-injective.  All its
target summands survive.  Repeating the unit trick with the fixed source
`z` gives

```text
tr_z(y) <= im(ell_y^z)+t_C(y).
```

Hence the defect coordinate at `z` is filled, so the triple is not closed.
Thus `M'_Q=M'_S=0`.

## 7. Final assembly and adversarial checks

The quotient-side corank-3 count is

```text
C(v,3)
+ sum_{y nonprojective}[C(v,2)-C(v-d_y,2)]
+ sum_{P projective} C(d(P),2)
+ Ch
- sum_{P projective, noninjective} d(P).
```

Equation (3.2), the undecorated identity, equality of the bad-chain sums,
and `M'=0` prove equality with the dual count.  Bottom degrees `0,1,2,3`
and top degrees `n-3,n-2,n-1,n` cover all degrees for `n<=7`.

Adversarial checklist:

- **Direct sums:** passed through the trace-of-`add C` criterion.
- **Side/opposite/grading:** passed; this is a same-degree coefficient
  comparison, and duality reverses AR arrows while swapping `P,I`.
- **Field:** algebraic closedness is used for trivial valuation and
  `End(y)/rad=k`; no arbitrary-field extension is claimed.
- **Equivalent-strength reduction:** absent; the undecorated theorem and the
  unit-trick lemmas have independent proofs.
- **Computation:** the cited 16-algebra scratch run is calibration only and
  is not used in this verdict.
- **Rank 4:** not implied and remains open.

## Proposed ledger changes

None applied without owner instruction.  If the owner records this audit:

- retain `proved/agent` (this audit is not owner checking), add
  `independently verified: codex 2026-07-12` to `op-invariance` row 29, and
  cite this filename;
- retain the `n<=7` extension in row 10 and cite this audit;
- optionally add this audit as the owner-authorized item after the completed
  Q0--Q12 queue in the `result-audit` ledger, with verdict
  `pass with minor repair`.
