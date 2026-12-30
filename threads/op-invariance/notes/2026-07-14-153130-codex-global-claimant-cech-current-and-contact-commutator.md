Date: 2026-07-14T15:31:30+09:00
Agent: codex
Type: synthesis
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry; affine wall current

# The global claimant-Cech current and its exact contact commutator

## 1. Verdict

There is a canonical occurrence-to-set resolution on every region where
the actual principal good-base charts are known.  It is the augmented Cech
complex of the **literal chart cover**, with every generator still carrying
its root, contact, color, and return labels.  This construction has three
consequences.

1. A common base of two root charts cannot be assigned canonically to one
   root.  The Cech intersection is forced by root-swap equivariance.
2. In the strict simple-predecessor two-root sector, the chart complex
   commutes with simultaneous mesh shift.  The already proved degree-two
   occurrence cube therefore transports the complete augmented root packet
   through the raw interior; root overlap is no longer an interior gate.
3. In the affine double wall, the two terminal seats have the canonical
   compound split current

   ```text
   -1/6 {B} -1/6 {Z} +1/6 {B,Z}=-1/6.                (1.1)
   ```

   Hence one initial Q seat equals the two terminal S seats plus (1.1).
   The W0-to-W2 role map transports this entire differential, including the
   returned-root cap.  The remaining principal chart union has weight
   `7/6`; it is transported, not canceled.

The global sigma current is still incomplete.  Its exact obstruction is no
longer root multiplicity.  It is the **incidence commutator** at a contact:
the set of actual charts containing a weighted base can change when a
predecessor, wall, fold, non-inert return, or hook-destroying contact changes
the factor-ladder goodness tests.  The endpoint support-Cech complex and the
weighted good-base Cech complex also remain distinct; no global chain map
between them has been proved.

This conclusion is compatible with the exact mandatory-control refutation
in
`2026-07-14-152448-codex-support-kappa-multiset-obstruction.md`: neither the
scalar values `kappa_5(S)` nor the unmarked induced feasible-family types
match Q/S supportwise.  A scalar support potential cannot replace the
decorated occurrence complex.

## 2. The support-uniform literal-chart Cech theorem

Let `C` be any finite set of actual weighted cells, and let

```text
U_i subset C,       i in I,                           (2.1)
```

be a finite family of literal charts.  A cell may lie in several charts.
Write

```text
Lambda(c)={i in I:c in U_i}.                          (2.2)
```

Retain every decoration as part of the cell label.  Define

```text
Check C_p
 = direct_sum_(i_0<...<i_p) Q[U_(i_0) cap ... cap U_(i_p)]
                                                               (2.3)
```

with the usual alternating deletion of chart labels, and augment
`Check C_0` to `Q[union_i U_i]` by identifying all copies of the same
actual cell.

**Literal-chart Cech theorem.**  The augmented complex

```text
... -> Check C_2 -> Check C_1 -> Check C_0
    -> Q[union_i U_i] -> 0                            (2.4)
```

is exact and canonical under decorated bijections of charted cells.

Proof.  Decompose (2.4) by an actual cell `c`.  Its summand is the augmented
simplicial chain complex on the nonempty simplex with vertex set
`Lambda(c)`.  That complex is exact.  Taking the direct sum over `c` proves
the assertion.  No preferred chart is chosen.

For any weight function `w:C->Q`, applying the augmentation

```text
[c] |-> w(c)                                          (2.5)
```

gives ordinary weighted inclusion-exclusion.  Thus the theorem is valid for
the localized corank-five weights, but it is not specific to those weights
or even to antimatroids.

There is also an exact sigma criterion.  Suppose charted systems
`(C,U_i)` and `(C',U'_j)` admit bijections

```text
s:C->C',       t:I->I'                               (2.6)
```

such that

```text
c in U_i  iff  s(c) in U'_(t(i)),
w'(s(c))=w(c).                                        (2.7)
```

Then

```text
[c,{i_0,...,i_p}] |->
[s(c),{t(i_0),...,t(i_p)}]                            (2.8)
```

is a weight-preserving chain isomorphism.  Conversely, a natural map which
retains the chart labels cannot satisfy (2.8) when the first condition in
(2.7) fails.  The Boolean vector

```text
epsilon_(s,t)(c,i)
 =[c in U_i]-[s(c) in U'_(t(i))]                      (2.9)
```

is therefore the exact incidence commutator.  Its support is the relative
cell set which a contact differential must supply.

This is a bookkeeping theorem, not OP.  Defining a cover by all cells on
each side is tautological; the representation-theoretic content is a local
sigma lift satisfying (2.7).

## 3. Why a single owner is impossible

Suppose a decorated automorphism exchanges two charts `U_P,U_R` and fixes
an actual cell `c` in their intersection.  An equivariant single-owner rule

```text
owner(c) in {P,R}                                     (3.1)
```

cannot exist: equivariance would give

```text
owner(c)=swap(owner(c)),                              (3.2)
```

which has no solution.  The pair generator
`[c,{P,R}]` in (2.3) is the minimal canonical repair.

The clean two-direct-root control has exactly this symmetry at its common
three-base.  Hence choosing one root is not merely inelegant; it is
incompatible with the actual root-swap symmetry.  The two-chart exact
sequence and lower augmented root simplex in
`2026-07-14-152050-codex-two-direct-root-augmented-cech-and-contact-defect.md`
are the forced local replacement.

## 4. What the occurrence cube now closes

For the strict two-root support

```text
S={P,R,q,a,d},       P,R->q->a->d,       tau(d)=q,    (4.1)
```

put

```text
alpha_P =[Pqa good],
alpha_R =[Rqa good],
alpha_PR=[PRqa good].                                 (4.2)
```

The exact augmented-Cech formula is

```text
kappa_5(S)
 =(1+alpha_P+alpha_R+3 alpha_PR)/6,                   (4.3)
```

with abstractly allowed rows

```text
000,001,101,011,111.                                  (4.4)
```

In the strict simple-predecessor interior, actual factor ladders sharpen
this to

```text
alpha_P =1-[tau(a)=P],
alpha_R =1-[tau(a)=R],
alpha_PR=1.                                           (4.5)
```

Thus only `011,101,111` occur there, and their row indicators are preserved
by simultaneous mesh shift until a wall, collision, fold, or predecessor-
changing contact.  An inert return into `P` or `R` is also preserved as a
separate decoration.

Section 3 of
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`
allows precisely such a shift-invariant occurrence predicate.  Therefore
the augmented Cech differential commutes with the cube differential in the
strict sector, as proved explicitly in
`2026-07-14-152539-codex-strict-root-pair-cube-transport-addendum.md`.
The whole labelled strict two-root packet, including its common upper base
and lower root nerve, has no interior sigma defect.

This does not make the actual Hasse activation edges a product complex.  If
`e_J` denotes the edge

```text
J+q -> J+q+a,                                        (4.6)
```

then in rows `101,011` the pair edge exists while one singleton face edge
does not; in row `001` both singleton faces can be absent.  Hence the
formal equation

```text
partial_root(e_PR)=e_R-e_P                            (4.7)
```

is not defined on actual activation edges.  The cube transports a complete
row as an occurrence predicate, but a row birth or death at a contact still
needs the missing colored relative face.  This is exactly the commutator
(2.9), rather than a residual overlap multiplicity.

## 5. The affine double wall passes the full overlap test

For the exact affine common support

```text
R0={B,Z,U,Y,Q},                                       (5.1)
```

use the two actual seat anchors `BU` and `ZU`.  The principal charts and
their intersection are

```text
I_B={BU,BUZ,BUQ,BUZQ},
I_Z={ZU,BUZ,ZUQ,BUZQ},
I_B cap I_Z={BUZ,BUZQ}.                               (5.2)
```

Their localized weights are

```text
kappa(I_B)=5/6,
kappa(I_Z)=5/6,
kappa(I_B cap I_Z)=1/2.                               (5.3)
```

Thus the principal union has weight

```text
5/6+5/6-1/2=7/6.                                     (5.4)
```

The complementary nonzero cells are the actual lower root nerve

```text
base       localized weight
B              -1/6
Z              -1/6
BZ             +1/6,                                 (5.5)
```

whose total is `-1/6`.  Consequently the endpoint seats satisfy the exact
decorated scalar boundary

```text
kappa(q_0)=kappa(s_B)+kappa(s_Z)+kappa(Lambda_BZ),
1/6       =1/6       +1/6       -1/6.                (5.6)
```

This identifies the predicted split charge without selecting either
negative singleton.  It does not identify the full overlap support with a
negative token: `kappa_5(R0)=1`, and the remaining principal union (5.4) is
a genuine outgoing current.

The detailed affine proof
`2026-07-14-152734-codex-affine-return-cap-and-double-wall-cech-current.md`
also establishes the required transport scope.  On the common support, the
W0-to-W2 substitution is the literal `tau^(-2)=sigma^(-4)` role map.  It
carries both charts, their intersection, the lower nerve, and all weights.
The returned branch keeps its exterior cap `Z->X`, which maps to the W2
return `s_z->t_z`; this arrow is outside the overlap bases and changes none
of (5.2)--(5.6).  Therefore the complete double-wall overlap differential,
not merely its scalar augmentation, transports between W0 and W2.

The same note proves a full anti-involution for the distinguished clean
single wall and a maximal capped zipper for the returned wall.  Those are
wall-local statements; they do not assign the outgoing `7/6` sector to a
global Q/S component.

## 6. Principal charts do not determine the lower current

The need for the lower/contact residual is not cosmetic.  Here is a small
support-uniform no-go control which uses only antimatroids.

Let

```text
E={p,r,q,a,d},                                        (6.1)
```

with `d` inaccessible, and define

```text
F_0={empty,p,r,pr,pq,rq,pqr,pqa,rqa,pqra},            (6.2)

F_1=F_0 union {pa,ra,pra}.                            (6.3)
```

Direct inspection shows that both families are accessible and union-
closed.  Both are invariant under `p<->r`, have the same feasible
singletons `p,r`, and have exactly the same two principal charts

```text
I_p={pq,pqr,pqa,pqra},
I_r={rq,pqr,rqa,pqra}.                                (6.4)
```

In both families,

```text
kappa(I_p)=kappa(I_r)=5/6,
kappa(I_p cap I_r)=1/2.                               (6.5)
```

Nevertheless

```text
kappa_5(F_0)=1,
kappa_5(F_1)=7/6.                                     (6.6)
```

For `F_0`, the relevant lower cells are

```text
p:-1/6,       r:-1/6,       pr:+1/6,                 (6.7)
```

so their residual is `-1/6`.  For `F_1`, the relevant lower cells are

```text
pa:-1/6,      ra:-1/6,      pr:-1/6,      pra:+1/2,  (6.8)
```

whose residual is zero; the singleton weights at `p,r` have disappeared
because each now has three available extensions.

Thus even the complete two-chart Cech data and its intersection do not
determine the total current.  One must retain the actual q-free/lower
family, exactly as the contact defect `delta_contact` in the 15:20 note
does.  This abstract pair is not asserted to be an AR realization.  It is a
no-go theorem for a support-uniform formula which reads only the principal
root charts; an AR-specific contact theorem may, and must, use the extra
ladder data distinguishing (6.2) from (6.3).

## 7. Why the endpoint support-Cech map is still a separate gate

The literal endpoint support-Cech resolution and the principal-chart Cech
resolution live on different generators.

For the endpoint relative cube over `B={p,a}`, put `T=B+d`.  Its restricted
good family says that the canonical antimatroid basis of a relative support
is

```text
bas(B+X)=B       if d notin X,
bas(B+X)=T       if d in X.                           (7.1)
```

Applying `bas` to the three killed faces, their three pair intersections,
and their triple intersection gives the alternating scalar basis image

```text
(T+B+T)-(B+T+B)+B=T.                                 (7.2)
```

Thus the support-uniform canonical-basis collapse lands at the good vertex
`T`.  It does not retain the weighted seat edge

```text
B->T,       w:L->L,       b:S->L,                    (7.3)
```

and it does not produce its coefficient `1/6`.  This is a direct audit that
the basis map alone cannot turn the endpoint support-Cech incidence into
the coefficient current.  A successful map must retain the relative edge
and both spectator colors in (7.3).

No contradiction occurs with Section 2.  The literal-chart Cech theorem is
canonical **after** the actual weighted good-base charts have been chosen;
it does not construct a map from killed-face generators to those charts.

## 8. Exact remaining global boundary

The current gate can now be stated without an overlap ambiguity.

```text
CLOSED:
  literal Cech resolution for any actual principal chart cover;
  root-swap-equivariant lower root augmentation;
  complete strict two-root alpha table;
  sigma/cube transport of strict simple-predecessor root pairs;
  clean affine single-wall transport and returned capped zipper;
  affine double-wall compound -1/6 split current;
  once-only ownership of every R0 cell;
  sigma^(-4) transport of the R0/R2 chart complex and return cap.

OPEN:
  colored relative cells at predecessor-changing, wall, fold,
    non-inert-return, middle-feeder, and endpoint-branch contacts;
  the actual values and sigma pairing of delta_contact in those packets;
  a chain map from endpoint support-Cech incidence to the weighted
    seat/claimant complex;
  global Q/S ownership of the transported affine principal 7/6 sector;
  occurrence-to-five-support assembly across components;
  universal corank five and full OP.
```

Equivalently, on the current strict sector the two differentials commute.
At a boundary their commutator is supported exactly on (2.9), together with
the q-free residual.  Computing that finite colored relative complex is a
strictly smaller task than proving the global curvature equality, and it
does not hide a target-strength lemma.

## 9. Support-uniformity audit

The literal-chart Cech theorem, its sigma naturality criterion, and the
single-owner obstruction use neither `|S|=5` nor the particular curvature
weights.  They apply to any finite weighted cell cover.

The substantive cancellations in this note are five-specific.  The lower
root identity (1.1), the alpha weights (4.3), the endpoint coefficient, and
the affine split equation use

```text
w_5(1,2)=-1/6,
w_5(2,1)=+1/6,
w_5(2,2)=-1/6,
w_5(3,1)=+1/2.                                       (9.1)
```

No all-corank coefficient law follows from exactness of the Cech complex.
Moreover, the permanent mandatory control shows that even the unmarked
induced-family multiset is not Q/S invariant at corank five.  A hypothetical
all-corank proof would still need decorated sigma chart transport and all
contact commutators.  Therefore this support-uniform framework does not
trigger full-OP escalation.

## Proposed ledger changes

- Record the support-uniform literal-chart Cech theorem and its exact sigma
  incidence criterion (2.7)--(2.9) as the global bookkeeping framework;
  it is not a coefficient equality.
- Remove clean two-root overlap from the open interior gate: the augmented
  root Cech complex commutes with the established occurrence cube on every
  strict simple-predecessor segment.
- Replace the affine single-split-cell gate by the compound lower root
  current (5.5)--(5.6), while retaining the outgoing principal union of
  weight `7/6` as open global ownership.
- Add the two-antimatroid control (6.2)--(6.8): identical principal charts
  and intersections can have different lower current, so
  `delta_contact`/q-free data are indispensable.
- Refine the remaining T2 gate to the incidence commutator at the listed
  contact boundaries, the endpoint support-Cech-to-seat map, affine
  principal-sector ownership, and global assembly.  Keep universal corank
  five and full OP open.
