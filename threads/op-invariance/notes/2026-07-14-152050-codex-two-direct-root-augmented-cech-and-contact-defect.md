Date: 2026-07-14T15:20:50+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Two direct roots: the augmented Cech current and its exact contact defect

## 1. Outcome

The overlap of two direct-root principal intervals has a canonical local
resolution.  It is not a choice of one root, and it is not one negative
`N_(1,2)` or `N_(2,2)` token.  The resolution has two pieces:

1. the ordinary Cech intersection of the two actual principal good-base
   charts; and
2. the augmented root simplex on the lower good bases
   `{P},{R},{P,R}`.

For the clean hook-preserving support

```text
S={P,R,q,a,d},       P,R -> q -> a -> d,
tau(d)=q,
```

the lower simplex contributes

```text
-1/6-1/6+1/6=-1/6.                                  (1.1)
```

The common upper three-base contributes `1/2` when its `a` edge is good.
Thus in the fully coavailable row the correction to the sum of the two
fixed-base currents is

```text
-1/2-1/6=-2/3,                                       (1.2)
```

which explains the earlier clean value

```text
5/6+5/6-2/3=1.                                       (1.3)
```

More generally, the complete hook-preserving two-root sector has a
five-row table indexed by three actual good-base tests.  The resulting
augmented Cech differential is canonical and root-swap equivariant.  It
resolves root multiplicity, but it does not yet give the sigma Q/S chain
map: activation edges need not be closed under root faces, and contacts can
create a separate lower/contact defect.

## 2. Exact hypotheses and actual good bases

Work in one five-support `S={P,R,q,a,d}` of the induced good-deletion
antimatroid.  Assume the following exact hook-preserving two-root core.

```text
(H1) P and R are the only deleted projectives in S, q is nonprojective,
     and {P,q},{R,q} are actual good two-bases.

(H2) d belongs to no good subset of S.

(H3) The q-free good family is exactly
     empty,{P},{R},{P,R}.
```

The direct arrows are only provenance for (H1); the good two-bases are not
inferred merely from rootedness.  In the established direct-root row they
are actual good bases by the factor-ladder test.  Hypothesis (H3) is the
absence of a lower middle/endpoint contact; it will be relaxed in Section 7.

Union closure gives the mandatory common base

```text
C={P,R,q}.                                            (2.1)
```

Every q-containing good base contains `P` or `R`, by internal rootedness
and (H1).  By (H2), the only still undecided q-containing bases are

```text
A_P={P,q,a},       A_R={R,q,a},
T={P,R,q,a}.                                          (2.2)
```

Put the actual factor-ladder indicators

```text
alpha_P =[A_P good],
alpha_R =[A_R good],
alpha_PR=[T good].                                    (2.3)
```

Union closure with the opposite root base gives

```text
alpha_P <= alpha_PR,       alpha_R <= alpha_PR.       (2.4)
```

Consequently the complete list is

```text
(alpha_P,alpha_R,alpha_PR)
  =000,001,101,011,111.                               (2.5)
```

No translate equality is used in (2.3)--(2.5).

## 3. The two root charts and their literal intersection

Let `I_P` be the good bases in the two-coordinate principal interval above
`B_P={P,q}`, with coordinates `R,a`, and define `I_R` symmetrically.  The
actual good bases in the charts are

```text
I_P: B_P, C, alpha_P A_P, alpha_PR T;
I_R: B_R, C, alpha_R A_R, alpha_PR T.                 (3.1)
```

Here an indicator preceding a base means that the base is included only
when the indicator is one.  Their literal intersection is

```text
I_PR=I_P cap I_R={C, alpha_PR T}.                     (3.2)
```

Apply the exact fixed-base table from
`2026-07-14-145527-codex-nonprojective-root-seat-principal-stokes-table.md`.
For `B_P`, the other root `R` is always available, `a` is available exactly
when `alpha_P=1`, and their union is good exactly when `alpha_PR=1`.  Hence

```text
K_P=(1+alpha_P+3 alpha_PR)/6,
K_R=(1+alpha_R+3 alpha_PR)/6.                         (3.3)
```

At the common three-base `C`, the sole possible extension is `a`.  Its
weight is `1/2` when `T` is good and zero otherwise; `T` itself has
available degree zero.  Therefore

```text
K_PR=alpha_PR/2.                                      (3.4)
```

This is the term which separate fixed-base tables count twice.

## 4. The lower independent-root simplex

The q-free family in (H3) has the following actual availability degrees.

```text
base       available extensions in S       kappa weight
{P}        R,q                              -1/6
{R}        P,q                              -1/6
{P,R}      q                                +1/6.       (4.1)
```

The first two cells lie in `N_(1,2)` and the third lies in `N_(2,1)`.
Thus their total is `-1/6`, proving (1.1).  In particular this is a
compound three-cell nerve, not one selected `N_(1,2)`/`N_(2,2)` split cell.

Let `E` denote one copy of the incoming endpoint seat, with weight `1/6`.
After clearing the common denominator, the bases in (4.1) and `E` form the
exact augmented one-simplex complex

```text
0 -> Q[{P,R}] -> Q[{P}] + Q[{R}] -> Q[E] -> 0,

partial_1({P,R})={R}-{P},
partial_0({P})=E=partial_0({R}).                      (4.2)
```

Its alternating current is

```text
E-{P}-{R}+{P,R}=0.                                   (4.3)
```

Thus the lower root current is canonically `-E`; no choice between `P` and
`R` is made.  Swapping the roots only reverses the orientation of
`partial_1`.

## 5. The exact augmented-Cech Stokes formula

The q-containing good bases are the union of the two charts.  Since the
localized curvature is a sum of a weight attached to each actual good
base, ordinary inclusion-exclusion gives

```text
K_q=K_P+K_R-K_PR.                                    (5.1)
```

Combining (4.1) and (5.1) yields the full support value

```text
kappa_5(S)
 =K_P+K_R-K_PR-1/6
 =(1+alpha_P+alpha_R+3 alpha_PR)/6.                  (5.2)
```

Equivalently, define the three chart boundary currents

```text
D_P =K_P-E,       D_R=K_R-E,       D_PR=K_PR-E.
```

Then the lower-root augmentation is absorbed exactly as

```text
kappa_5(S)=D_P+D_R-D_PR.                             (5.3)
```

The complete table is

| `alpha_P alpha_R alpha_PR` | `K_P` | `K_R` | `K_PR` | `kappa_5(S)` |
|---|---:|---:|---:|---:|
| `000` | `1/6` | `1/6` | `0` | `1/6` |
| `001` | `2/3` | `2/3` | `1/2` | `2/3` |
| `101` | `5/6` | `2/3` | `1/2` | `5/6` |
| `011` | `2/3` | `5/6` | `1/2` | `5/6` |
| `111` | `5/6` | `5/6` | `1/2` | `1` |

This proves the missing root-pair/lower-root allocation throughout the
sector (H1)--(H3).  It does not assert that these scalar support values pair
under Q/S reversal; the actual root, chart, seat, color, and contact labels
remain part of the current.

## 6. An honest local Cech differential

For any set `X` of actual good bases, let `C(X)` be the rational vector
space freely generated by those bases, retaining all occurrence and
contact decorations.  The chart cover has the exact sequence

```text
0 -> C(I_PR) -> C(I_P)+C(I_R) -> C(I_P union I_R) -> 0,

z |-> (z,-z),       (x,y) |-> x+y,                   (6.1)
```

where identical actual bases in the two charts are identified in the last
map.  Applying the localized base-weight functional to (6.1) gives (5.1).
Together, (6.1) and the augmented differential (4.2) are a genuine local
chain-level resolution of the two-direct-root multiplicity.  They are
functorial under a decorated bijection of the root charts and equivariant
under `P<->R` up to the usual orientation sign.

This is the maximal chain-map conclusion currently justified.  It is not
yet a sigma chain map between Q and S occurrence complexes: that requires
sigma to transport the decorated chart cover, including colors and contact
bits, and not merely its scalar Euler value.

## 7. General contact defect and what the Cech resolution still proves

There is a useful contact-stable version of (5.3).  Retain (H1), and let

```text
U_P ={B good:q,P in B},
U_R ={B good:q,R in B},
U_PR=U_P cap U_R.                                    (7.1)
```

If every good base containing `q` contains at least one of the two roots,
then, with `K(X)` the sum of the actual localized weights over `X`,

```text
kappa_5(S)
 =K(U_P)+K(U_R)-K(U_PR)+K_<q,                        (7.2)
```

where `K_<q` is the current of all q-free good bases.  Put

```text
delta_contact=K_<q+E.                                (7.3)
```

Then

```text
kappa_5(S)
 =[K(U_P)-E]+[K(U_R)-E]-[K(U_PR)-E]
  +delta_contact.                                    (7.4)
```

Formula (7.4) is exact even when a chart has d-containing bases and is no
longer a two-coordinate principal interval.  It separates two issues which
were previously conflated:

- root-pair double counting is always handled by the literal Cech
  intersection `U_PR`;
- lower/contact bases are measured once by `delta_contact`.

Under (H2)--(H3), `delta_contact=0` and (7.4) reduces to (5.3).  If no extra
q-free bases occur but contact changes their availability degrees, the
defect is already the finite expression

```text
delta_contact
 =1/6+w_S({P})+w_S({R})+w_S({P,R}),                 (7.5)
```

with `w_S` read from the exact `N_(e,r)` coefficient table.  Any additional
q-free good base contributes its own actual weight to (7.5).

## 8. Strict rows and the contact audit

In the strict contact-free simple-predecessor row, the actual ladder tests
give

```text
theta_(Pqa)(q)=P,
theta_(Rqa)(q)=R,
theta_(PRqa)(q)=P+R.                                 (8.1)
```

Consequently `alpha_PR=1`.  If `tau(a)=P`, then the `P` side is killed and
the `R` side survives, giving `011`; if `tau(a)=R`, the row is `101`; and if
`tau(a)` is neither root, the row is `111`.  This is only the same strict
singleton-predecessor scope as
`2026-07-14-145758-codex-root-seat-translate-table-strict-scope-correction.md`.
Outside it, (2.3) must be evaluated by the actual ladders.

The contact audit is now precise.

1. **Returns into `P` or `R`.**  A factor word stops on its first projective
   hit.  Such returns do not change (2.3), (4.1), or the table, although the
   return bit must remain in the decorated generator for sigma transport.

2. **Reverse/fixed/fold contacts preserving (H2)--(H3).**  An arrow such as
   `a->q` changes a predecessor vector and can change the alpha row.  The
   five-row table remains exact because it uses actual goodness rather than
   translate shorthand.  Ordinary actual-AR fixed bounces already excluded
   by the periodic-feeder theorem contribute nothing, but this does not
   erase genuine collision, wall, or projective-injective fixed/fold
   endpoints.

3. **Non-inert returns inside the stem.**  If a return enters `q,a`, or `d`
   before a projective hit, recompute the alphas.  If it also creates a
   q-free good base, its exact residue is `delta_contact`; it is not an
   inert bit.

4. **Hook-destroying contacts.**  A middle feeder `c->a` or endpoint branch
   `c->d` can create lower access or d-containing good bases, so (H2) or
   (H3) fails and the four-row fixed-base formula must not be used.  The
   two arrows cannot occur for the same `c` in the strict sector because
   `c->a->d` together with `c->d` is a forbidden transitive triangle.
   Nevertheless the root Cech identity (7.2) survives; what remains is the
   actual chart and `delta_contact` computation in the already classified
   middle-feeder/endpoint packets.

## 9. Where the product differential fails

The alpha table also identifies the exact obstruction to extending (6.1)
to a naive root-by-activation product complex.  For each nonempty root face
`J subset {P,R}`, let `e_J` denote the actual Hasse edge

```text
J+q -> J+q+a
```

when it exists.  A product differential would require

```text
partial_root(e_PR)=e_R-e_P.                          (9.1)
```

But the set of actual activation edges is only union-upward, not
face-closed:

- in row `001`, `e_PR` exists while both `e_P,e_R` are absent;
- in rows `101,011`, `e_PR` exists while one boundary edge is absent;
- only row `111` contains the full root-by-activation square.

Thus (9.1) is not a differential on the complex generated only by actual
Hasse activation edges.  The missing faces are exactly the one-sided or
collective `S/L -> A` activation/repair cells recorded by the principal
Stokes table.  A sigma-compatible completion must either add those colored
relative cells with their proved weights or prove that the offending rows
are absent in the relevant actual-AR sector.  Simply assigning the common
three-base to one root cannot repair `partial^2=0` and also breaks the
`P<->R` symmetry.

This is a local structural obstruction, not a proof that no richer sigma
differential exists.  The Cech overlap and lower augmentation are now
closed; colored activation/contact completion and Q/S transport remain
open.

## Proposed ledger changes

- Replace the open clean root-pair/lower-root allocation by the augmented
  Cech theorem (5.2)--(6.1), at `proved/agent`, under hypotheses (H1)--(H3).
- Record the exact five-row two-root Stokes table and the compound lower
  nerve `-N_(1,2)-N_(1,2)+N_(2,1)=-1/6`; do not replace it by one split
  cell.
- Record the contact-stable root-cover identity (7.2)--(7.4), with all
  remaining lower and hook-destroying effects isolated in
  `delta_contact`.
- Replace the vague root-pair overlap gate by the sharper residual: colored
  activation/repair cells needed because the actual `a` edges are not
  root-face-closed; explicit `delta_contact` values for the finite
  middle-feeder/endpoint/reverse/fixed/non-inert-return packets; and sigma
  transport of the fully decorated Cech complexes.
