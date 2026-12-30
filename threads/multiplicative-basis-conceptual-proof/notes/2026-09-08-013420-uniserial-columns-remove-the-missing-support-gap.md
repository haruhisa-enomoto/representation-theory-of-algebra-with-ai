Date: 2026-09-08T01:34:20+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; global compatibility and the full basis theorem remain open

# Uniserial columns remove the missing-support gap

## 1. The local conclusion

Let A0=kP be the categorical companion, and fix a residual primitive
character chi in characteristic two. Let S,T be distinct cyclic
return corners of that character. Start with a weight-chi first-order
cocycle whose endpoint products and internal cyclic path products
are normalized. Write epsilon^2=0.

On the cross bimodule H=A0(S,T), all left S and right T
actions can be normalized simultaneously, up to at most one scalar
equation involving an internal generator change in S or T. This
statement allows missing Homs, zero internal-arrow actions, length-one
spaces, and one-sided endpoint actions.

The only possible scalar obstruction occurs on a complete bitransit
grid: all cross spaces and all internal arrow actions are nonzero,
both cycles act alike, and every cross space has length at most two.
It is the coefficient described in the
[complete-grid theorem](2026-09-08-010858-two-sided-cyclic-actions-on-complete-bitransit-grids.md).
An internal arrow change removes it locally. In every other case,
cross-space changes alone normalize the two actions, fixing both
internal algebras. In particular, any cross space of length at
least three rules out a local obstruction of this kind.

Compatibility between the internal changes for different pairs is
not asserted. Products of two general cross maps still require
their own argument. The new point is that missing and one-sided
supports introduce no further local internal-action obstruction.

## 2. Endpoint types and changes supported on one type

Write Q for the left local S cycle and U for the right
local T cycle. On each cross space of dimension at least two,
the endpoint normalization gives a primary power basis with actions
of exactly one of these forms:

```text
L: (Q,U)=(q,0),
B: (Q,U)=(q,q),
R: (Q,U)=(0,q).                                      (1)
```

This follows from endpoint uniseriality and equality of the two
generator characters. A nonzero action must have exponent one;
the local basis is cyclic under at least one endpoint. A space
with no nonzero radical action has dimension at most one.

An internal arrow intertwines both endpoint cycles. Between two
different active types in (1), its image lies in the target
socle, and it kills the source radical. Its image therefore has
no surviving next-primary-power correction. The same conclusion
holds for an arrow with an inactive endpoint whenever it has
an active target. The first-order support theorem also gives zero
correction when the graded internal action itself is zero.

Consequently the endpoint-linear generator changes

```text
f_ij -> f_ij+epsilon b_ij q f_ij                       (2)
```

can be performed independently on the types L,B,R. An action
crossing types, or involving an inactive space, acquires no new
correction. This applies on both sides. We will use the already
proved one-sided normalization with this explicit separation of types.

## 3. A column with left cycle action is uniserial

Fix a vertex j of T and form its S-module column

```text
M_j = direct sum_(i in S) H_ij.                       (3)
```

Suppose Q acts nontrivially at some vertex i of S. At that
space, U=alpha Q with alpha equal to zero or one. For any
other S vertex i', the complementary internal cyclic paths give
maps F:H_ij->H_i'j and G:H_i'j->H_ij with

```text
G composed with F = Q on H_ij.                       (4)
```

In particular every H_i'j is nonzero. Both maps intertwine Q
and U. If the intermediate space has an active type different
from the root space, these two intertwining identities force F
into its socle and G to kill that socle. Then G composed with F is zero,
contradicting (4). For completeness, when the intermediate type is
R, its Q is zero. Thus G has Q-annihilated image, and
U G=alpha Q G=0. Intertwining U makes G kill the
intermediate radical. Similarly F has U-annihilated image. The
other different-type cases follow directly from U=alpha Q at
one end and U=beta Q, alpha!=beta, at the other.

Length-one intermediate spaces cause no contradiction and remain
allowed. They are cyclic under Q as well, with zero action.
It follows that every local space in (3) is Q-cyclic and
every active one has the same type L or B. In particular,

```text
U=alpha Q on the whole column M_j.                   (5)
```

A module over a cyclic Nakayama algebra is a direct sum of
uniserial modules. Here this elementary fact can be obtained by
choosing homogeneous Jordan chains for the nilpotent operator which
is the sum of the cyclic arrow actions; vertex degrees are taken
modulo the cycle length. Each chain is the corresponding cyclic
path module and obeys the monomial zero relations.

The summand carrying the nonzero Q action at i goes around
the S cycle at least once and meets every vertex of S.
No other summand is possible: it would overlap this summand at
some vertex, contradicting cyclicity of that local space under the
truncated-polynomial local ring. Therefore M_j is an indecomposable
uniserial S-module. If S has n vertices, its composition length
L_j is at least n+1. Its module top is homogeneous and
one-dimensional, and successive S paths give its homogeneous basis.

All of these assertions have a dual version for a row with
nonzero right cycle action. A row containing an R-type space
has only R-type active spaces and length-one spaces.

## 4. Normalize left actions on types L and B

Apply the
[one-sided cyclic-action proof](2026-09-07-220443-relative-cocycles-and-left-cyclic-corner-actions.md),
Sections 4–6, to the L- and B-type spaces only. Its available
edges connect a single type, as in Section 2, so the proof
does not require changes at R-type spaces. All left S actions
on these columns become exact. Endpoint actions and internal path
products remain fixed.

For a right T arrow between two such columns, write its graded
S-module map as F_j:M_j->M_(j+1). The cocycle identity with
one left S element says that its remaining correction Delta F_j
is S-linear. Every nonzero homogeneous map between uniserial columns
is determined by the image of the module top. If this image
is at layer delta_j of the target column, its weight-chi
correction is at layer delta_j+n. Thus

```text
Delta F_j = kappa_j Q F_j,
available exactly when delta_j+n < L_(j+1).          (6)
```

If F_j=0, the internal zero-action property makes its correction
zero. If Q F_j=0, (6) is unavailable and its correction is
again zero. The same argument covers all local generators and
all deeper powers, since the S-module map is determined at its top.

Whenever (6) is available, both columns have nonzero Q action.
They have the same type: T-arrow commutation with the endpoint
cycles gives F_j U_j=U_(j+1) F_j; (5) would force
Q F_j=0 if their alpha values differed.

The available arrows form a subgraph of the single T cycle.
The column automorphisms

```text
id_(M_j)+epsilon b_j Q                               (7)
```

preserve all normalized left S actions and both endpoint actions.
They change kappa_j by the difference of the adjacent b values.
If an available edge is missing, the graph is a forest of
paths, and all coefficients vanish after these changes.

## 5. The one possible cycle is short and bitransit

Suppose every T arrow in (6) is available. All columns are
uniserial and have the same alpha. The S paths describing their
top images concatenate to a closed oriented S path. Its weight
is the weight of one full T cycle, namely chi. A full
S cycle has that same nonzero weight. Therefore these layer
paths traverse S exactly once:

```text
sum_j delta_j = n.                                  (8)
```

Composing the actual graded module maps gives Q on each column.
Truncation cannot change a surviving final path product: all maps
respect the path-module relations. Since each L_j>=n+1, that
Q action is nonzero. The full T cycle also acts by U=alpha Q.
Hence alpha=1: the full available cycle necessarily has type B.

Its first-order product is

```text
Q + epsilon (sum_j kappa_j) Q^2.                     (9)
```

The internal T cycle and endpoint action are fixed. If any local
H_ij has length at least three, Q^2 is nonzero there and
(9) forces sum kappa_j=0. This is exactly the condition needed
to solve (7) on a cycle. Otherwise Q^2 H=0, and at most
the single cycle sum remains.

In this last case every pointwise internal arrow action is nonzero.
For a T-arrow map, (6) gives delta_j+n<L_(j+1). The first
occurrence of any S vertex in its source module is at a layer
at most n-1. Its image at target layer delta_j plus that
number is nonzero. This is precisely the action on the corresponding
whole local Hom generator. The internal S actions are nonzero at
every whole local generator as well: its first occurrence has layer
at most n-1, and the next layer exists since L_j>=n+1.

Thus the remaining case is a complete bitransit grid with all
lengths at most two, exactly within the earlier complete-grid theorem.
Changing one T arrow by epsilon c_T times that arrow followed
by its cycle adds c_T to one coefficient in (6). It kills
the sum. Endpoint actions on H are preserved because Q^2 H=0;
the internal cycle itself may change by q_T->q_T+epsilon c_T q_T^2.
There are no R-type spaces in this case to be disturbed.

One can also compute the S change directly. Change one S
arrow by epsilon c_S Q times that arrow and rebuild each
column's path basis from its unchanged module top. If the layer
path of F_j traverses this S arrow nu_j times, its coefficient
changes by -c_S nu_j. Equation (8) gives sum nu_j=1.
Thus for theta_ST=-sum kappa_j the total internal effect is

```text
theta_ST -> theta_ST+c_S-c_T.                        (10)
```

This agrees with the earlier grid formula. It avoids a need
to repeat the strip argument in the present reduction.

## 6. The right-only spaces give no further cycle

If the preceding step required an internal change, every space
was already type B or length one and there is nothing more
to do. Otherwise both internal corners are still fixed.

Normalize the right T actions on the R-type spaces using the
dual one-sided proof. By Section 2, these changes do not undo
the normalized L/B actions. The dual of Section 3 makes every
row involved in a possible remaining left correction a uniserial
T-module. Its left S-arrow correction is a scalar times the
graded map followed by the right cycle. Row automorphisms give
the same adjacent-difference equations as (7).

The available S graph cannot be a full cycle. The dual of
(8) would make that cycle act as the nonzero right T cycle,
whereas the left cycle is zero on type R. Hence an edge is
missing, and all remaining coefficients are removed on a forest
of paths. The row changes have zero next-power action at the
length-one intersections with previously treated columns. All other
type crossings have no available correction by Section 2.

We have now normalized both sides on every cross space, including
all zero and one-sided cases. Associativity extends the conclusion
from cyclic arrows to all internal paths by induction on path
length, retaining the exact internal products.

## 7. Global scope and independent audit

The new argument treats one ordered pair S,T, including all
its original vertices. Changes of its cross spaces act on that
pair only. Internal changes act on other pairs too. Globally,
the old endpoint equations c_S=c_T for bitransit Homs of length
at least three must be solved together with (10) for the short
complete cycles. On such a longer bitransit pair, a common change
c requires rebasing powers with
q'=q+epsilon c q^2 before applying the local normalization again;
the precise formula and constraint-multigraph qualification are in
Section 6 of the complete-grid note. Consistency of the full
set of equations is still open.

The fresh-context auditor /root/audit_two_object_return checked the
column lemma, the typewise first normalization, S-linearity and
determination at the module top, the full-cycle count (8), and
the independent R-type pass. It found no invalidating gap within
the stated support hypotheses. Its subsequent reading of this exact
note requested the explicit distinctions between endpoint actions on
H and internal generators, and between long bitransit and one-sided
Homs; these are now incorporated. In particular, the audit retained
length-one intermediate spaces and did not infer nonzero cycle
action at every individual cross space.

The proof uses the established endpoint chains, primitive-character
correction support, cyclic path bases, and the one-sided lemma.
The module decomposition in Section 3 is elementary nilpotent
linear algebra. No new classification theorem, standardness input,
cleaving-diagram result, or computation is used. This is a bounded
local audit, not an audit of a full characteristic-two basis proof.

## Canonical implications

The local internal-action reduction now applies to every pair of
primitive-character cyclic return corners. Missing spaces, zero arrows,
and one-sided actions require no additional obstruction theory.
The only possible local scalar equation is the already described
short complete bitransit one. Global compatibility, products of general
cross maps, universal middle-family detection, and the full normed
multiplicative-basis theorem remain open.
