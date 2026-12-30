# Independent audit of the faithful-core repair for bottom degrees three and four

Date: 2026-08-01T00:41:06+09:00
Agent: Codex subagent `faithful_core_repair_audit`
Type: independent proof audit

## Verdict

**Pass, in the algebraically closed-field scope of the paper.** The proposed
faithful-core repair is a complete and noncircular proof of the numerical
equalities

```text
[q^j]R_Q(A;q) = [q^j]R_S(A;q),       j=3,4,
```

for every basic finite-dimensional representation-finite algebra `A` over an
algebraically closed field. It does not use, imply, or repair the displayed
formula for the degree-three coefficient. In particular:

- the five-family classification and its universal uniserial-chain closure
  assertion remain refuted;
- the explicit formula for `a_3` remains `unverified`;
- the numerical degree-three equality is nevertheless proved by the new
  faithful-core argument;
- the numerical degree-four equality is proved by the same argument, using
  only the connected small-core classification and the two lollipop faithful
  tables from the old rank-four package; and
- together with the independently surviving colevel equalities through
  colevel four, this restores the theorem for `N<=9`.

The current manuscript is **not** correct as written: it still presents the
false classification as the proof of Proposition `prop:bottom-three`, and its
written rank-four induction imports that proposition in the disconnected
case. The numerical theorem becomes proof-complete only after the manuscript
replaces those passages by the faithful-core proof audited below.

## 1. Inputs checked and their actual scope

I checked the current statements and their cited proofs, not just the summary
in the proposed repair.

1. **Nakayama OP (`op-invariance:1`).**
   `2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`
   proves directly, with the direct-sum issue handled by the uniserial image
   and kernel lemma, that over an arbitrary field the two closed-set lattices
   are products of chains with the same multiset of chain lengths. This proof
   has no low-rank-classification input.

2. **Dynkin-quotient OP (`op-invariance:6`).**
   `2026-07-12-2126-codex-dynkin-quotient-op-theorem.md`, with the all-ADE
   reading-order repair in `2026-07-12-2152-codex-dynkin-quotient-op-audit.md`,
   proves full graded OP for every quotient `kQ/I` of a Dynkin path algebra
   over an algebraically closed field. Its Coxeter/ORT proof is independent of
   the bottom-three classification.

3. **Annihilator localization and faithful normal form
   (`op-invariance:8`).**
   `threads/result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`
   independently proves, over an arbitrary field, the annihilator-cell
   decomposition and the facts that a faithful Q-closed class contains every
   injective while a faithful S-closed class contains every projective. These
   are direct module arguments and contain no coefficient theorem.

4. **Ringel's core-size equality.** Ringel's source
   `references/items/papers/ringel-torsionless-modules/source/torsionless.txt`
   defines co-torsionless modules as factors of injectives at lines 238--244
   and states at lines 256--258 (Corollary 5) that, for a torsionless-finite
   Artin algebra, the numbers of indecomposable torsionless and
   co-torsionless modules agree. Representation-finite implies
   torsionless-finite. Applied to the appropriate opposite algebra for the
   paper's right-module convention, this gives exactly

   ```text
   |ind Sub(proj B)| = |ind Fac(inj B)|.
   ```

   No splitness or algebraic closedness is needed for this equality.

5. **Small-core classification and lollipop tables.** I checked
   `2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md` and
   `2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md`.
   Their connected core-size analysis, forbidden loop-plus-two-cycle quotient,
   Nakayama reduction, and `L_0/L_1` faithful tables do not use the false
   five-family classification. Their old disconnected rank-four induction
   does use bottom degree three and must not be reused; see Section 7 below.

6. **Coplevel inputs.** The corank-three audit uses the independently audited
   level-two wall identity, not bottom degree three. The short corank-four
   proof `2026-07-13-2151-codex-simple-corank4-proof.md` is an independent
   factor-ladder/decorated-strip argument and explicitly has no rank-four
   dependency. Thus the upper four levels needed for `N<=9` survive the
   counterexample.

## 2. Exact faithful-cell recurrence

For a representation-finite algebra `B`, write

```text
c_*^j(B) = number of all *-closed j-sets,
f_*^j(B) = number of faithful *-closed j-sets,       *=Q,S.
```

Annihilator localization gives the exact, grading-preserving identity

```text
c_*^j(B) = sum_(I two-sided ideal of B) f_*^j(B/I).       (2.1)
```

Indeed, inflation identifies the closed subcategories whose common
annihilator is exactly `I` with the faithful closed subcategories of `B/I`.
Every closed subcategory occurs in exactly one such cell. All factors `B/I`
remain representation-finite, and over an algebraically closed base field
they remain in the same field regime. The zero quotient causes no issue: its
faithful profile is concentrated in degree zero.

Consequently, to prove total equality in degrees three and four it is enough
to prove

```text
f_Q^j(B)=f_S^j(B),       j=3,4,                         (2.2)
```

for every factor `B` in the ambient scope, and then sum (2.1). This direction
requires no induction and cannot be circular with the desired total
coefficient equality.

## 3. Minimal faithful cores

Put

```text
K_Q(B)=ind Fac(inj B),       K_S(B)=ind Sub(proj B).
```

The faithful-normal-form theorem says that these are the unique minimal
faithful Q- and S-closed sets. Ringel gives their common cardinality

```text
d(B)=|K_Q(B)|=|K_S(B)|.                                (3.1)
```

It follows formally that, on either side:

- if `d>j`, there is no faithful closed `j`-set;
- if `d=j`, the core is the unique faithful closed `j`-set.

Thus only `d<j` needs any structural input.

There is one separate, noncircular way in which full class theorems yield
faithful profile equality. If a class of algebras is closed under quotients
and full OP is known independently for every quotient of `B`, subtracting
the proper annihilator cells in (2.1), or equivalently applying claim 8's
fixed-algebra equivalence, gives

```text
F_Q(B;q)=F_S(B;q).                                      (3.2)
```

This applies to both classes used below:

- every quotient of a Dynkin path algebra is still a Dynkin quotient, so
  claim 6 applies to it;
- every quotient of a Nakayama algebra is Nakayama: each surviving
  indecomposable right or left projective is a quotient of a uniserial
  projective and is therefore uniserial. Hence claim 1 applies to it.

Neither use imports a universal degree-three assertion.

## 4. Connected algebras: exhaustive check

Let `B` be connected and nonzero, and let `v` be its number of simples. The
`v` indecomposable projectives lie in `K_S`, so

```text
v <= d.                                                   (4.1)
```

The connected small-core proof establishes the following exhaustive facts
for `d<=3`.

1. If `v=d`, every indecomposable torsionless module is projective. Every
   right ideal decomposes into torsionless indecomposables and is therefore
   projective, so `B` is hereditary. In the connected basic
   representation-finite algebraically closed scope it is a Dynkin path
   algebra.
2. If `v=1`, representation-finiteness permits at most one loop, and the
   admissible quotient is `k[x]/(x^ell)`; hence `B` is Nakayama.
3. The only remaining pair is `v=2,d=3`. The arrow-ideal argument shows that
   `B` is Nakayama unless its quiver has one loop and one cross-arrow. The
   loop-plus-two-cycle shape has the explicit six-dimensional
   representation-infinite quotient from the 0455/0507 notes. In the
   remaining one-cross-arrow case the unique nonprojective torsionless
   module forces `x^2=0`, leaving, up to opposite,

   ```text
   L_0=kQ/(x^2,xa),       L_1=kQ/(x^2).
   ```

   The direct-sum-safe trace/joint-kernel tables give

   ```text
   f_Q^4(L_e)=f_S^4(L_e)=2,       e=0,1.                 (4.2)
   ```

   Passage to the opposite preserves the core size (by Ringel's
   left/right torsionless equality) and swaps the two closure tables.

These facts settle both target degrees.

### Degree three

| core size | faithful degree-three count |
|---:|---|
| `d>3` | `0` on both sides |
| `d=3` | `1` on both sides (the core) |
| `d<3` | By (4.1), `B` is hereditary Dynkin or Nakayama; (3.2) applies |

No lollipop calculation and no classification of arbitrary closed triples
is needed.

### Degree four

| core size | faithful degree-four count |
|---:|---|
| `d>4` | `0` on both sides |
| `d=4` | `1` on both sides (the core) |
| `d<=3` | Hereditary Dynkin or Nakayama by the classification above, except `L_0,L_1` and their opposites; those have `2=2` by (4.2) |

This is exhaustive. The audited `B_1^op` counterexample is not an exception
to the table: its omitted/replacement quotient-closed triple is precisely
dual to the faithful core already present in the `L_1` table. It refutes the
earlier three-set classification while corroborating, rather than damaging,
the faithful four-set calculation.

## 5. Disconnected algebras

This is the step where the old proof failed and where the repair must be
checked most carefully. If

```text
B = product_i B_i
```

is the decomposition into nonzero connected blocks, then indecomposables,
closure, and faithfulness split componentwise. Therefore

```text
F_*(B;q)=product_i F_*(B_i;q),       d(B)=sum_i d(B_i).  (5.1)
```

Every nonzero block has `d(B_i)>=1`.

For degree three:

- `d>3` gives zero on both sides;
- `d=3` makes the whole core the unique faithful three-set;
- if `d<3`, every block has core size at most two and is hereditary Dynkin
  or Nakayama by the connected classification. Its entire faithful profile
  agrees by (3.2), so the products in (5.1) agree.

For degree four:

- `d>4` gives zero on both sides;
- `d=4` makes the whole core the unique faithful four-set;
- if `d<=3` and `B` is disconnected, no residual lollipop block can occur,
  because such a block already has core size three and another nonzero block
  would increase the total. Hence every block is hereditary Dynkin or
  Nakayama, its entire faithful profile agrees, and (5.1) gives equality in
  degree four.

Thus disconnected products require neither ordinary bottom degree three nor
ordinary bottom degree four. This is the decisive repair of the old product
induction.

## 6. Return to total coefficients and `N<=9`

Sections 4--5 prove (2.2) for every representation-finite factor `B` over
the algebraically closed field. Applying it separately to every `A/I` in
(2.1) gives

```text
c_Q^3(A)=c_S^3(A),       c_Q^4(A)=c_S^4(A).              (6.1)
```

The independently valid elementary arguments give bottom degrees `0,1,2`,
and the surviving AR/factor-ladder arguments give colevels `0,1,2,3,4`.
For `N<=9`, the integer intervals

```text
{0,1,2,3,4}  and  {N-4,N-3,N-2,N-1,N}
```

cover every degree from `0` to `N`. Hence the full rank polynomials agree.
The `N<=9` consequence does not require an explicit value for either common
degree-three coefficient.

## 7. Hidden-use audit and necessary corrections

The repair itself has no hidden use of the refuted classification, but some
of its source records do and must be cited with care.

1. In `2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md`,
   Section 1's disconnected product step invokes the old universal bottom
   ranks `0..3`, and Section 7 closes the theorem using that step. This part
   of the proof is invalid after `B_1^op`. Sections 2--6 (core reduction,
   connected classification, lollipop tables, and direct Nakayama proof)
   remain usable inputs.
2. `2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md`
   repeats the same bottom-three dependency in its Section 1. Its old global
   rank-four verdict is therefore not an independent repair. Its audit of the
   connected small-core classification and lollipop tables remains valid.
3. In the manuscript, the cell identity in Lemma `lem:annihilator-four` is
   valid, but the final disconnected sentence imports Proposition
   `prop:bottom-three` and is invalid. Proposition `prop:bottom-four` then
   relies on that lemma. The uniform faithful-profile proof above must replace
   this reduction.
4. Proposition `prop:bottom-three` has a valid numerical equality after this
   repair, but its five-family proof and its stronger displayed formula do
   not. The paper should separate the numerical statement from the formula;
   it cannot retain the present proof or cite the formula as established.
5. Claims 1, 6, and 8, Ringel's theorem, and the connected small-core/lollipop
   calculations have no dependency on the false classification. The short
   corank-three and corank-four packages are likewise independent.

## 8. Field and status boundaries

The repaired numerical theorem is currently proved only in the paper's
algebraically closed-field regime.

- Localization and Ringel's equality work for Artin algebras over arbitrary
  fields.
- Nakayama OP and the explicit lollipop tables are field-independent.
- The connected small-core exhaustion uses algebraic closedness to rule out
  multiple Gabriel arrows and to obtain an infinite parameter family for the
  forbidden loop-plus-two-cycle quotient.
- The Dynkin-quotient theorem used here is audited in the algebraically
  closed-field scope.

No arbitrary-field bottom-degree-three or bottom-degree-four theorem follows
from this repair. The separate arbitrary-field corank-four result under AR
valuation `(1,1)` is unaffected.

Once a durable correction note records this proof, the numerical portion of
claim 7 may be retained as `proved/agent`, now independently audited by this
report. Its dependency list should include claims 1, 6, and 8, Ringel
Corollary 5, and the surviving connected portions of the 0455/0507
small-core package. The old five-family classification must be recorded as
`refuted`, and the explicit `a_3` formula as `unverified`.
