Date: 2026-07-12 16:20 JST
Agent: codex
Type: handoff

# Strong APR cross profiles reduce to a cyclic one-sided Hall identity, not to trace--sorting

## Outcome

There are two different APR claims, and they must not be conflated.

1. **Ordinary classical APR cross invariance is false.**  For

   ```text
   A=k(1->2->3)/(the length-two path),
   ```

   APR reflection at the simple projective `S_3` gives the hereditary `A_3`
   path algebra `B`.  Both are representation finite, but

   ```text
   R_Q(A;q)=[2]_q[3]_q^2,
   R_S(B;q)=[2]_q[3]_q[4]_q.                              (0.1)
   ```

   Thus `R_Q(A)=R_S(B)` fails, even weakly (`18 != 24`).  This is exactly the
   mixed-sector example already certified in
   `threads/op-invariance/notes/2026-07-11-1829-apr-reflection-mixed-sector-obstruction.md`.
   It does **not** satisfy Bautista's stronger hypothesis
   `Hom(tau^{-1}S,A)=0`: the target has one mixed indecomposable.

2. For a **strong Bautista step**, where deleting `S` and the new simple
   injective `E` gives an equivalence of the remaining indecomposables, the
   graded cross identity remains open.  It has, however, a sharper aggregate
   formulation which is genuinely different from the trace--sorting/PDS
   lemma.  In the Hall--PBW model it asks for

   ```text
   Right( s_i tau ;t ) = Left( tau s_j ;t ),               (0.2)
   s_i tau=tau s_j,
   ```

   where `Right` and `Left` enumerate raw coordinate PBW one-sided ideals by
   the number of forbidden root coordinates.  This is a **cyclic one-sided
   profile identity**.  It can hold even when both raw families fail to be
   PDS families.

The existing type-`A_3` bad-word certificate gives an exact nontrivial check.
For

```text
omega=123212,                 omega#=232123,
```

one has

```text
Right(omega)=[1,3,4,5,5,3,1]
             =Left(omega#),                                (0.3)

PDS(omega)  =[1,3,5,6,5,3,1].                             (0.4)
```

Moreover (0.2) holds for all sixteen reduced expressions of `w_0(A_3)`, by
direct inspection of the exhaustive table already stored in
`data/incidence-op/a3_pbw_one_sided_counterexample.json`.  Thus the cyclic
aggregate survives the precise example which refutes
`raw one-sided ideals = PDS`.  It is not a disguised use of trace--sorting.

No proof of (0.2) in arbitrary type, and no strong-Bautista counterexample,
was obtained.  The useful residual is therefore an independent aggregate
target, together with an exact boundary saying where it can and cannot be
claimed.

## 1. Boolean Hall one-sided ideals

Let `A` be representation finite and let `C subset ind A`.  Put

```text
D=ind A\C,
I_D={ [M] : M has an indecomposable summand in D }
```

inside the Boolean Hall support semiring.  With the convention

```text
[Q]*[K]={ [X] : 0->K->X->Q->0 is exact },
```

the direct-sum-safe criterion from
`2026-07-12-1430-codex-hall-pbw-bridge-audit.md` and its dual are

```text
C quotient closed  iff I_D is a right ideal,
C submodule closed iff I_D is a left ideal.                (1.1)
```

The second equivalence has the same one-line proof as the first.  If `K` has
an outside summand and `X` belonged to `add C`, submodule closure would force
`K in add C`; conversely an offending submodule produces a Hall product with
an inside middle term.  Arbitrary direct sums are retained because every
module class, not only every indecomposable class, occurs in `I_D`.

Let `X_1,...,X_N` be a Hom-forward order.  Ordered Hall products give the
direct-sum PBW basis.  Define

```text
P_R(A;t)=sum_(D: I_D right ideal) t^|D|,
P_L(A;t)=sum_(D: I_D left ideal)  t^|D|.                  (1.2)
```

Then (1.1) gives the exact grading conversion

```text
R_Q(A;q)=q^N P_R(A;q^{-1}),
R_S(A;q)=q^N P_L(A;q^{-1}).                               (1.3)
```

This is not a numerical Hall specialization: only nonzero extension support
is used.

## 2. The cyclic strong-APR formulation

Assume now that `A -> A#` is a Bautista step at a simple projective `S`, with
new simple injective `E`, and that both algebras are representation directed.
The root-word results in
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md` and the valid
five-point audit give

```text
Omega=s_i tau=tau s_j,
Omega#=tau s_j,                                           (2.1)
```

after reflecting the common roots; the appended generator `j` need not equal
`i`.  Conditional on the Hall-cell identification in
`2026-07-12-1233-codex-hall-schubert-cell-bridge.md`, the old and new Hall
straightening tables are the raw PBW tables for these two expressions.
Equations (1.3) therefore give

```text
R_Q(A;q)=R_S(A#;q)
iff
P_R(Omega;t)=P_L(Omega#;t).                               (2.2)
```

The right side is (0.2).  This reduction uses the earlier Hall-cell theorem
**conditionally**; that agent proof was not independently reproved here.
The purely categorical version of (2.2), using the two Boolean Hall tables
instead of a common quantum cell, is unconditional but is only notation for
the same aggregate comparison.

The distinction from the PDS route is load-bearing.  Trace--sorting would
identify each right diagram with a PDS support and then use Bruhat inversion.
The cyclic identity asks only for equality of two raw one-sided profile
polynomials.  The bad word in (0.3)--(0.4) proves that the latter can survive
while the former identification fails.

## 3. Exact `A_3` cyclic audit

For type `A_3`, cyclic rotation of a reduced expression of `w_0` is

```text
kappa(i_1 i_2 ... i_6)=i_2 ... i_6 (4-i_1).              (3.1)
```

The four raw right/left asymmetric words in the existing exact QuaGroup
table form one `kappa`-cycle:

```text
123212 -> 232123 -> 321232 -> 212321 -> 123212.            (3.2)
```

Their `(right count,left count)` pairs are respectively

```text
(22,24), (24,22), (22,24), (24,22).                       (3.3)
```

Hence each word's right profile is the next word's left profile,
coefficientwise, not only at `t=1`.  The other twelve words have both profiles

```text
[1,3,5,6,5,3,1],                                         (3.4)
```

and (3.1) preserves the complementary twelve-word set.  This proves (0.2)
for every reduced expression of `w_0(A_3)` from the existing exhaustive
certificate.  In particular, (0.3) is not an isolated cardinality accident.

No checked Cauchon source proves this statement.  Cauchon diagrams are formed
only after deleting derivations.  For the good-order word `232123`, there are
24 Cauchon/PDS diagrams while one raw side has only 22, so Cauchon theory
cannot be cited as a raw cyclic one-sided theorem.

## 4. Why a statewise APR map is still unavailable

The valid five-point incidence certificate remains the decisive warning.
The transported old boundary and the target submodule family avoiding `E`
both have 768 states and the same profile, but their symmetric difference is
1,440, and no permutation of the 17 common module coordinates identifies
them.  Hom-perpendicularity also collides on states of different sizes, as
recorded in
`2026-07-12-1540-codex-apr-perpendicular-toggle-ar-no-go.md`.

Thus (0.2), if true, cannot be justified by cyclically moving module
coordinates, by a common-sector permutation, or by the canonical Hom-Galois
map.  A quantum twist or braid argument would have to mix PBW states while
preserving only the aggregate number of forbidden coordinates.

## 5. Route verdict

- The phrase **APR cross invariance** is false without the strong Bautista
  deletion equivalence; (0.1) is a representation-finite counterexample.
- Under the strong hypothesis, the surviving statement is not supplied by
  Brenner--Butler equivalence, Cauchon diagrams, or a statewise boundary map.
- The cyclic raw one-sided identity (0.2) is a legitimate independent target:
  it bypasses the already-refuted arbitrary-word PDS bridge and survives its
  minimal `A_3` killer.
- Proving (0.2) for the actual AIRT/Bautista words would prove the graded
  cross-APR identity and hence provide the desired aggregate reflection step.
  At present it remains open and must not be advertised as a reduction in
  strength unless an independent quantum/Hall proof is supplied.

No OP or weak-OP counterexample is obtained from a strong incidence step.

## Proposed ledger changes

- Record ordinary classical APR cross-profile invariance as `refuted`, with
  the radical-square-zero `A_3` witness (0.1); explicitly exempt the strong
  Bautista hypothesis.
- Add the cyclic raw one-sided identity (0.2) as an `open` aggregate route for
  strong Bautista/AIRT steps, conditional on the checked Hall-cell bridge in
  its quantum formulation.
- Record as exact finite Coxeter/QuaGroup evidence that (0.2) holds for all
  sixteen `A_3` longest-word expressions, including the four raw asymmetric
  words (3.2)--(3.3).
- State explicitly that this route is not Cauchon/PDS: `232123` has 24
  Cauchon/PDS diagrams and only 22 diagrams on one raw side.
- Retain the five-point statewise and Hom-Galois no-go results; no coordinate
  or inclusion-preserving APR bijection is claimed.
