Date: 2026-07-14T15:57:30+09:00
Agent: codex
Type: synthesis
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry; affine wall current

# Corank-five fifth-wave synchronization: augmented root Cech, the smallest side atom, and the affine root-birth gate

## 1. Checkpoint verdict

The fifth wave removes direct-root multiplicity as an interior obstruction,
but it does not prove universal corank five.

The exact advances are as follows.

1. Every literal cover by actual weighted good-base charts has a canonical
   augmented Cech resolution.  Its sigma naturality condition is exactly
   preservation of the decorated cell--chart incidence matrix.
2. For two direct roots, the complete principal-chart overlap and lower
   root nerve have an exact root-swap-equivariant resolution.  In the strict
   simple-predecessor sector this complete packet commutes with the existing
   degree-two occurrence cube.
3. In the actual two-root AR core, the q-free family is forced to be

   ```text
   empty,P,R,PR,
   ```

   so its lower contact defect is zero.  Root-to-middle and root-to-endpoint
   hook-destroying contacts cannot occur there.
4. The smallest remaining actual-AR contact row is the one-sided activation
   current

   ```text
   -1/3 [Pq changes N_(2,1)->N_(2,2)]
   +1/2 [Pqa is born as N_(3,1)]
   =+1/6.                                             (1.1)
   ```

   It carries `a:L->A` and `d:S->L` and occurs in hereditary `D4`.
5. At the affine double wall, the endpoint factor families and all local
   weights are now exact.  If `Q=tau(Y)` is projective, the full endpoint
   family closes under the clean anti-role map.  If `Q` is nonprojective,
   the source family is the chain

   ```text
   empty<A<AU<AUZ,
   ```

   and the endpoint relative weight table has total `5/6`.
6. The independent audit proves that nonprojective `tau(Q)` lies outside the
   complete seven-vertex affine contact.  It also corrects a chain-level
   overstatement: the cross-support wall equation has the right scalar
   augmentation, but no proved global sigma/contact differential yet has
   that equation as its boundary.

Thus the leading gates are no longer vague overlap counts.  They are the
actual sigma partner of (1.1), a genuine wall/root-birth differential for the
affine eight-cell table, the endpoint support-Cech-to-seat map, and the global
occurrence-to-five-support assembly.

## 2. Support-uniform literal-chart Cech theorem

Let `C` be a finite set of actual decorated weighted cells and let
`(U_i)_(i in I)` be literal subsets of `C`.  For a cell `c`, put

```text
Lambda(c)={i:c in U_i}.
```

The ordinary alternating Cech groups

```text
Check C_p
 = direct sum_(i_0<...<i_p)
   Q[U_(i_0) cap ... cap U_(i_p)]
```

augment to `Q[union_i U_i]` by identifying copies of the same actual cell.
The augmented complex is exact: its `c`-summand is the augmented simplex on
the nonempty vertex set `Lambda(c)`.  This construction retains every root,
color, contact, and return label and chooses no preferred chart.

A decorated cell bijection `s` and chart bijection `t` induce a chain
isomorphism precisely when

```text
c in U_i  iff  s(c) in U'_(t(i))
```

and the cell weights agree.  Hence the exact incidence commutator is

```text
epsilon(c,i)=[c in U_i]-[s(c) in U'_(t(i))].          (2.1)
```

This is a support-uniform bookkeeping theorem, not a coefficient theorem.
It does not construct actual good-base charts, a sigma lift, or a map from
killed-support faces to weighted seat edges.

The controlling sources are
`2026-07-14-153130-codex-global-claimant-cech-current-and-contact-commutator.md`
and its affine correction
`2026-07-14-153317-codex-global-cech-affine-root-birth-scope-correction.md`.

## 3. Two direct roots: exact local resolution

For

```text
S={P,R,q,a,d},       P,R->q->a->d,       tau(d)=q,
```

write

```text
alpha_P =[Pqa good],
alpha_R =[Rqa good],
alpha_PR=[PRqa good].
```

Under the literal two-root chart-cover hypotheses, the possible rows are

```text
000,001,101,011,111.
```

The two principal charts and their intersection have weights

```text
K_P =(1+alpha_P+3 alpha_PR)/6,
K_R =(1+alpha_R+3 alpha_PR)/6,
K_PR=alpha_PR/2.                                    (3.1)
```

The clean q-free lower family contributes the compound current

```text
P:-1/6,       R:-1/6,       PR:+1/6,                (3.2)
```

with net `-1/6`.  If `E` is the incoming `+1/6` endpoint seat, the exact
augmented formula is

```text
kappa_5(S)
 =(K_P-E)+(K_R-E)-(K_PR-E)
 =(1+alpha_P+alpha_R+3 alpha_PR)/6.                 (3.3)
```

The chart intersection resolves the common upper bases, while the augmented
one-simplex on `P,R,PR` resolves the lower root multiplicity.  This is the
canonical root-swap-equivariant replacement for choosing one root or one
negative split token.

In the strict simple-predecessor sector,

```text
alpha_P =1-[tau(a)=P],
alpha_R =1-[tau(a)=R],
alpha_PR=1.                                         (3.4)
```

Only `101,011,111` occur, and their indicators are preserved under
simultaneous mesh shift until a wall, fold, collision, or
predecessor-changing contact.  Therefore the existing degree-two occurrence
cube transports the whole augmented root packet through the strict interior.
This does not make the actual activation edges a root-face-closed product
complex: a pair edge can exist while one or both singleton edges are absent.

These statements are proved in
`2026-07-14-152050-codex-two-direct-root-augmented-cech-and-contact-defect.md`
and
`2026-07-14-152539-codex-strict-root-pair-cube-transport-addendum.md`.

## 4. Actual contact rigidity and the smallest live atom

The actual-AR audit sharpens the abstract contact formula.  A root arrow
`P->a` or `R->a` would be a forbidden transitive chord of
`P/R->q->a`.  If `P->d`, mesh incidence at `tau(d)=q` forces `q->P`; the
resulting projective two-cycle and the fixed-member lemma contradict
tau-injectivity.  The argument for `R` is identical.  Hence no q-free rooted
set can contain `a` or `d`, and the q-free family is exactly (3.2).  Thus

```text
delta_contact=K_<q+1/6=0                            (4.1)
```

throughout the actual two-direct-root core.  The abstract collective bases
`PRa` and `PRd` are not realized in this AR morphology.

The complete relative alpha table has two atoms:

```text
000 -> 001:  +1/2  (common N_(3,1) base born),

001 -> 101 or 011,
101 or 011 -> 111:
              -1/3 at an existing two-base
              +1/2 at a born three-base
              =+1/6.                                (4.2)
```

The side atom in (4.2) is not formal.  On the S side of hereditary `D4`,

```text
(P,R,q,d)=(5,6,8,0),
a=9  gives row 011,
a=11 gives row 111,
```

and the rolewise feasible families differ exactly by the born base `Pqa`,
while the weight of `Pq` changes by `-1/3`.  The existing command

```text
uv run python experiments/op-invariance/ladder_deletability_law.py D4_star
```

reproduces the factor-ladder verdicts; the coordinator independently reran
all `8192` D4 deleted-set checks under a 512 MiB cap and obtained zero
mismatches.  Root swap exchanges the `011` and `101` atoms with the same
sign; it does not cancel their jump to `111`.

The full proof and routing audit are in
`2026-07-14-155029-codex-two-root-contact-rigidity-and-smallest-side-face.md`.
The current smallest unpaired rows are therefore

```text
+1/6  one-sided activation (actual hereditary-D4 control),
+1/2  primitive H_sus boundary,
+5/6  affine nonprojective-Q root-birth table.        (4.3)
```

The named fixed/F_sus, root-swap, lollipop, and projective affine terminal
packets retain their previously proved dispositions.

## 5. Two exact combinatorial discriminators

### 5.1 Local scalar and unmarked-family matching fail

The permanent mandatory-control experiment

```text
experiments/op-invariance/c5_support_kappa_multiset_obstruction.py
data/op-invariance/c5_support_kappa_multiset_obstruction.json
results/op-invariance/c5_support_kappa_multiset_obstruction.md
```

computes every five-support in hereditary `D4`, the commutative square,
`loop_two_exits`, and `star_tail`.  Hereditary `D4` has equal total
curvature `196` on both sides, but thirteen local-curvature multiplicities
and thirty-two induced-family-type multiplicities differ.  In particular,
the strict chain type `0x8b` and the branched-root type `0xaf`, both of
curvature `1/6`, have Q-minus-S differences `-60,+60`.

Thus neither the scalar multiset `{kappa_5(S)}` nor the multiset of unmarked
induced five-ground antimatroids is Q/S invariant.  Root, chart, contact,
color, return, and occurrence labels are load-bearing.  This is not an OP
counterexample.

### 5.2 Abstract contact spectrum

The exact antimatroid over-approximation

```text
experiments/op-invariance/c5_two_root_contact_antimatroid_spectrum.py
data/op-invariance/c5_two_root_contact_antimatroid_spectrum.json
results/op-invariance/c5_two_root_contact_antimatroid_spectrum.md
```

enumerates `1093` five-ground antimatroids with the mandatory two-root bases
and literal q-chart cover.  It proves directly that `delta_contact` depends
only on the q-free family.  All `63` completions of the clean lower simplex
have residue zero.  Across the abstract over-approximation the spectrum is

```text
0,1/6,1/2,2/3,5/6,1,7/6,
```

and the only inclusion-minimal nonzero lower changes are `PRa` and `PRd`,
each of residue `1/6`.  These abstract rows are discriminators, not
actual-AR realizability claims; Section 4 excludes them in the displayed
two-root core.

Both experiments were independently rerun under a 1 GiB address-space cap.
Their peak resident sets were respectively about `143` MiB and `43` MiB.
The detailed notes are
`2026-07-14-152448-codex-support-kappa-multiset-obstruction.md` and
`2026-07-14-153930-codex-two-root-contact-antimatroid-spectrum.md`.

## 6. Affine wall package, through all corrections

Use the complete contact

```text
E={A,U,B,X,Z,Y,Q}
```

with induced arrows

```text
A->U;
U->B,Z,Y;
B,Z->X;
X->U;
Y->A,X,Q;
Q->U,
```

and displayed translates

```text
tau(B)=A, tau(X)=U, tau(Z)=X, tau(U)=Y, tau(Y)=Q.
```

### 6.1 What is genuinely transported

At the clean `B` wall,

```text
phi_B=(A B)(X Y)(Z Q),       phi_B(U)=U
```

is an induced-contact reversal anti-involution and reverses the displayed
translate data.  At the returned `Z` wall, the six strict arrows form an
exact capped sigma zipper; `Z->X` is the necessary wall/return cap, and no
seven-vertex anti-isomorphism extending the strict role map exists.

The W0/W2 role substitution transports only this arrow/cap template.  It
does not transport a nonempty feasible family or a kappa current through the
injective wall.  The actual terminal roots and their good-base charts are
born at the terminal wall.  This is the controlling correction in
`2026-07-14-153142-codex-affine-wall-root-birth-transport-scope-correction.md`
and the 15:33 global addendum.

### 6.2 Exact terminal and source families

At the terminal double wall,

```text
R0={B,Z,U,Y,Q}
```

has factor family

```text
empty;
B,Z;
BZ,BU,ZU;
BUZ,BUQ,ZUQ;
BUZQ.                                                (6.1)
```

Its eight nonzero weights are

```text
B,Z:          -1/6,-1/6;
BZ:           +1/6;
BU,ZU:        -1/6,-1/6;
BUZ,BUQ,ZUQ:  +1/2,+1/2,+1/2,                       (6.2)
```

and sum to one.  The two principal charts have weights `5/6,5/6`, their
intersection has weight `1/2`, and their lower complementary root nerve is

```text
-1/6 {B}-1/6 {Z}+1/6 {BZ}=-1/6.                    (6.3)
```

The literal chart Cech complex and the once-only allocation in (6.1)--(6.3)
are exact.

On the opposite endpoint support

```text
P0={A,Q,U,X,Z},
```

if `Q` is projective, the factor family is

```text
empty;
A,Q;
AQ,AU,QU;
AQU,AUZ,QUZ;
AQUZ,                                                (6.4)
```

and `phi_B` maps (6.4) termwise to (6.1), including the two root markers.
Thus the projective-`Q` endpoint packet closes locally.

If `Q` is nonprojective, the exact family is

```text
G^-={empty,A,AU,AUZ},       kappa(G^-)=1/6.          (6.5)
```

No internally rooted good base contains `Q`, and the hook `(U,Z,X)` kills
every candidate containing `X`.

Relative to the projective-`Q` endpoint family, the eight weight changes are

```text
A:-1/6, Q:-1/6, AQ:+1/6, AU:-1/3,
QU:-1/6, AQU:+1/2, AUZ:+1/2, QUZ:+1/2,              (6.6)
```

with total `5/6`.  The `AU` term is a change of the same base from
`+1/6` to `-1/6`; retaining only appearing bases loses it.  The role map
sends the labels in (6.6) to the eight terminal cells in (6.2).

### 6.3 Controlling translate and chain-level corrections

The note
`2026-07-14-153645-codex-nonprojective-q-translate-scope-correction.md`
incorrectly allowed `tau(Q)=Z`.  Because `Y->Q` is an actual induced arrow,
translation incidence forces `tau(Q)->Y` when `Q` is nonprojective.  Tau
injectivity leaves only `B,Z` as possible internal values, but the complete
contact has neither `B->Y` nor `Z->Y`.  Therefore

```text
Q nonprojective  ==>  tau(Q) outside E.              (6.7)
```

Equation (6.7) supersedes the 15:36 note and the corresponding sentence in
`2026-07-14-154058-codex-affine-nonprojective-q-root-birth-relative-table.md`.
It does not alter (6.5)--(6.6).

There is a second controlling correction.  The weighted endpoint equation

```text
1/6=1/6+1/6-1/6                                  (6.8)
```

between one incoming seat, two terminal seats, and the lower root nerve is
exact arithmetic.  But freely declaring a generator `W_BZ` with this
boundary does not prove that the global sigma/contact differential supplies
that cross-support boundary.  Likewise the terminal expression

```text
(I_B-s_B)+(I_Z-s_Z)-I_BZ
```

and the endpoint relative table (6.6) have equal augmentation `5/6`; they
are not yet proved to be the same decorated occurrence-chain class.

The independent controlling audit is
`2026-07-14-155539-codex-affine-fifth-wave-independent-audit-and-translate-correction.md`.
The earlier construction and endpoint tables are in the 15:27, 15:35, and
15:40 notes and must be read through that audit.

## 7. Exact remaining campaign boundary

```text
CLOSED:
  five-support curvature localization and primitive morphology;
  complete fixed/F_sus sector;
  support-uniform literal good-chart Cech exactness;
  root-swap-equivariant two-root overlap and lower augmentation;
  strict simple-predecessor transport of the complete two-root packet;
  actual two-root lower rigidity and zero lower contact defect;
  exact alpha relative table and hereditary-D4 side-atom realization;
  clean affine anti-involution and returned capped zipper;
  terminal W0/W2 factor families and literal overlap arithmetic;
  projective-Q endpoint closure;
  nonprojective-Q source chain and eight-cell 5/6 relative table;
  exteriority of nonprojective tau(Q).

OPEN:
  sigma/root-status partner of the actual +1/6 side atom (1.1);
  primitive H_sus +1/2 contact current;
  a genuine wall/root-birth differential for the affine endpoint equation;
  sigma pairing of the affine nonprojective-Q eight-cell 5/6 table;
  endpoint support-Cech-to-weighted-seat chain map;
  exterior/wall/fold/non-inert-return decorations not in the closed packets;
  global occurrence-to-five-support assembly;
  arbitrary-size/valued affine realizability beyond the recorded bounds;
  universal corank five and full OP.
```

The next smallest local target is the `+1/6` side atom, not the larger
affine packet.  In parallel, the affine task is now precisely to construct
the missing root-birth differential rather than to recompute endpoint
weights.

## 8. Support-uniformity and escalation audit

The literal-chart Cech theorem is all-corank and weight-independent.  The
actual cancellations above are not: equations (3.2)--(4.3) and (6.2)--(6.8)
use the corank-five weights

```text
w(1,2)=-1/6, w(2,1)=+1/6, w(2,2)=-1/6,
w(3,1)=+1/2, w(4,1)=+1.
```

Moreover, the mandatory controls refute Q/S invariance of scalar local
curvature values and unmarked induced-family types.  Therefore the
support-uniform bookkeeping theorem does not trigger escalation to full OP.
The campaign remains universal corank five, with permission to exploit a
genuinely all-corank mechanism if the remaining decorated incidence
commutators reveal one.

## Proposed ledger changes

- Strengthen row 50 by replacing the open clean root-pair overlap with the
  augmented Cech theorem, strict cube transport, actual lower-rigidity
  theorem, and exact side atom (1.1).  Keep its sigma partner and global
  assembly open.
- Strengthen row 51 by recording the clean/returned affine maps, terminal
  factor families, projective-`Q` endpoint closure, nonprojective chain,
  eight-cell `5/6` table, and exteriority of `tau(Q)`.
- Explicitly scope the affine cross-support endpoint equation as exact
  weighted bookkeeping, not a proved global sigma/contact boundary.
- Add the two permanent mechanism refutations to row 49 and the adversarial
  checklist: neither local curvature multisets nor unmarked induced-family
  multisets match under Q/S reversal.
- Refine O7/T1/T2 to the actual `+1/6` side atom, primitive `H_sus`, affine
  root-birth differential, endpoint support-Cech-to-seat map, and global
  occurrence assembly.
