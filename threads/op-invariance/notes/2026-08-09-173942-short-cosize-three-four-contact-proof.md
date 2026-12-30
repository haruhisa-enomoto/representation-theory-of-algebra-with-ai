Date: 2026-08-09T17:39:42+09:00
Agent: Codex
Type: proof and proof simplification

# Short cosize-three proof and contact conservation at cosize four

## Result and status

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field.  The equality of the quotient-closed and
submodule-closed counts in cosizes three and four has the following shorter
proof architecture.

- Cosize three is a direct bijection between the two end windows of a finite
  orbit of AR-arrow occurrences.
- At cosize four, after the established four-support classification, all
  global counting is one discrete Stokes argument on decorated contact paths.

This is a proof simplification, not a new theorem.  Its evidence status is
`proved/agent`, inherited from the already proved theorem and the checked
local inputs.  The present note makes the shorter dependency structure
explicit and includes the endpoint checks which cannot be suppressed.

Primary inputs and cross-checks are:

- `2026-07-13-2151-codex-simple-corank4-proof.md`;
- the current computer-free proof in `paper/op_conjecture/four-ladders.tex`;
- `../../op-conjecture-paper/notes/2026-08-05-091657-diagonal-component-paper-repair.md`;
- `../../op-conjecture-paper/notes/2026-08-05-104609-diagonal-component-simplification.md`;
- `../../op-conjecture-paper/notes/2026-08-05-105523-diagonal-simplification-review.md`.

No manuscript source is changed by this note.

## 1. Common reduction

Write `Gamma` for the unvalued AR quiver, `P,I` for its projective and
injective walls, and

```text
sigma(c->d)=(tau d->c)
```

for rotation of an arrow occurrence.  The factor-ladder criterion says that
the complement of a deleted set `D` is quotient-closed precisely when every
factor ladder starting in `D` reaches a projective member of `D`.  Call `D`
rooted when every vertex of `D` is reached inside `D` from a projective
member, and killed when it is rooted but some ladder becomes zero before
meeting such a projective.  Then

```text
(quotient-closed count at cosize j) = R_j-K_j.
```

The dual formula uses corooted sets and reverse ladders.  Rooted and corooted
sets are equinumerous in every cardinality by the established
inclusion-exclusion argument.  It is therefore enough to balance killed sets.

## 2. Cosize three

A rooted three-set is killed precisely when it is a marked wall hook

```text
P->u->b,  tau b=P,
N_D^-(u)={P},  N_D^-(b)={u}.
```

Write a finite `sigma`-chain as

```text
H=(y_0,...,y_L),
beta_e=(y_(e+1)->y_e),
tau y_e=y_(e+2).
```

Its projective-end window, when `L>=3`, is

```text
(y_(L-1),y_(L-2),y_(L-3)),
```

and after reversal its injective-end window is `(y_1,y_2,y_3)`.  The local
two-cycle lemma gives the two required singleton predecessor conditions at
both ends.  Conversely every killed triple is the projective-end window of
the `sigma`-chain containing its first arrow.  Reading the same chain from
the other end is therefore a bijection between killed rooted triples and
killed corooted triples.  Subtraction from rooted/corooted balance proves the
cosize-three equality.

This proof uses no count formula and no cosize-two result.

## 3. Four-support classification

For a rooted four-set `D`, let `H(D)` be its set of marked hooks.  The
established four-support lemma gives

```text
K_4=W_4-B_4+F_4+T_4,                    (3.1)
```

where

- `W_4=sum_D |H(D)|` counts marked-hook incidences;
- `B_4` counts the consecutive double hooks;
- `F_4` counts the hookless fixed-bounce packets; and
- `T_4` counts the hookless triangle packets.

The same lemma proves `|H(D)|<=2`, characterizes equality as the consecutive
double hook, and proves that `F,T` exhaust the hookless deaths.  This local
classification remains indispensable.  The simplification below replaces
the long global count after (3.1), not this classification.

## 4. Hook incidences and signed satellites

For an admissible hook `h=(a,u,b)`, put

```text
A_h=N^-(u),  B_h=N^-(b)=N^+(a).
```

After separating the main term `|P|` when `a` is projective, the possible
fourth vertices give

```text
E(h)=-M_1(h)-M_2(h)+M_3(h)+M_4(h),       (4.1)
```

with the following associated arrow occurrence:

```text
M_1: z in P cap A_h,        z->u;
M_2: z in P cap B_h,        z->b;
M_3: allowed successor z,   u->z or b->z;
M_4: z in P cap N^-(a),     z->a.
```

The no-sectional-bypass theorem gives `A_h cap B_h=empty` and makes the
`M_3` arrow unique.  Assign each signed term to `(H,C)`, the `sigma`-orbits
of the first hook arrow and of its associated satellite arrow.  If `q_0(Q)`
is the number of wall-based admissible hooks, then

```text
W_4(Q)=|P|q_0(Q)+sum_(H,C)E_Q(H,C),       (4.2)
```

and dually for `S`.  The end-window bijection of Section 2 gives
`q_0(Q)=q_0(S)`, while `|P|=|I|`.  Only the signed sums in (4.2) remain.

## 5. Contact-rectangle lemma

Let `H=(y_0,...,y_L)` and `C=(x_0,...,x_M)` be two different chain
`sigma`-orbits, with

```text
tau y_e=y_(e+2),  tau x_f=x_(f+2).
```

A decorated contact is a pair `(f,e)` with `x_f=y_e`; equal AR vertices at
different occurrences remain different contacts.  Translation and its
injectivity give

```text
x_f=y_e  iff  x_(f+2)=y_(e+2)             (5.1)
```

whenever all indices occur.  Thus the contacts in

```text
2<=f<=M-2,  2<=e<=L-2
```

are disjoint paths under `(f,e)->(f+2,e+2)`.

Every nonempty path has one southwest endpoint on

```text
f=2  or  e in {2,3},
```

and one northeast endpoint on

```text
f=M-2  or  e in {L-3,L-2}.                (5.2)
```

For the first assertion, a putative endpoint with `f=3,e>=4` would extend
to `(1,e-2)`, equating the injective `x_1` with a noninjective vertex.  The
second assertion is dual: `(M-3,e)` with `e<=L-4` would extend to
`(M-1,e+2)`, equating a projective with a nonprojective.

Count a corner of (5.2) on its vertical side.  The southwest endpoints are
exactly the preliminary reversed-side signed terms and the northeast
endpoints are exactly the preliminary quotient-side signed terms.  In the
notation `z_(f,e)=[x_f=y_e]`, for `L>=5` these are

```text
U_Q=sum_(e=2)^(L-4) z_(M-2,e)
    +sum_(f=1)^(M-1)(z_(f,L-3)+z_(f,L-2)),
U_S=sum_(e=4)^(L-2) z_(2,e)
    +sum_(f=1)^(M-1)(z_(f,2)+z_(f,3)).     (5.3)
```

Hence `U_Q=U_S`.  In the generic ranges the terms with `f=1,M-1` vanish by
the wall conditions.

For `L=3`, the two expressions are

```text
-z_(M-2,0)-z_(M-2,1)+sum_f(z_(f,0)+z_(f,1)),
-z_(2,2)-z_(2,3)+sum_f(z_(f,2)+z_(f,3));
```

for `L=4`, they are

```text
-z_(M-2,1)+sum_f(z_(f,1)+z_(f,2)),
-z_(2,3)+sum_f(z_(f,2)+z_(f,3)).
```

Here `1<=f<=M-1` and missing indices are zero.  Cancelling the overlapping
terms and applying (5.1) proves equality; the unmatched wall terms vanish
because a projective is not in `dom(tau)` and an injective is not in
`im(tau)`.  If `C` is cyclic, shifting its cyclic occurrence coordinate by
two is directly a bijection between the two boundary sums.

This proof is fold-safe: the contact graph uses occurrences, and every
vertex has at most one predecessor and one successor.

## 6. Returns and the T correction

A preliminary `M_3` exit is removed precisely when its fourth vertex returns
to `u` or `b`.  For `C!=H`, there are four cases.

1. `u<->z`: the fixed-member lemma makes one member `tau`-fixed.
2. `b<->z`: rotation gives a two-cycle through the noninjective projective
   `P=tau b`, which is impossible.
3. `u->z->b`: this is a sectional bypass of `u->b`.
4. `b->z->u`: this oriented triangle is nonsectional.  The alternatives
   `tau b=z` and `tau z=u` respectively give the excluded vertex `z=P` and
   the diagonal case `C=H`.  In the remaining alternative `tau u=b`,
   injectivity of `tau`, the fixed-member lemma, and the no-bypass theorem
   give `tau z` outside the four-set and precisely the predecessor sets of
   packet `T`.

Therefore, with labelled occurrences,

```text
R_X(H,C)=R_X^fix(H,C)+T_X(H,C).           (6.1)
```

The fixed returns propagate along `H`.  If `L` is even, propagation pairs
the two end occurrences.  If `L` is odd, it would terminate in a two-cycle
through an injective nonprojective wall vertex, so neither end occurrence
exists.  Thus

```text
R_Q^fix(H,C)=R_S^fix(H,C).
```

Since `E_X=U_X-R_X`, Sections 5 and 6 give

```text
E_Q(H,C)+T_Q(H,C)=E_S(H,C)+T_S(H,C)       (6.2)
```

for every foreign orbit.  A `T` packet has a unique projective vertex, a
unique wall hook, and a unique return arrow, so the sum of the labelled
`T_X(H,C)` is exactly `T_4(X)`.

## 7. Self-contacts and the double-hook correction

Let `C=H` and first suppose `L>=5`.  Record self-contacts as `(f,e)` with
`y_f=y_e`.  A shift component has invariants `d=f-e` and `e mod 2`.  Call
it crossing if it meets both cuts

```text
f=2 or e in {2,3},
f=L-2 or e in {L-3,L-2}.                  (7.1)
```

The possible component `{(0,L-2),(2,L)}` and its transpose meet no `M_4`
cut and are omitted.  Transposition `(f,e)->(e,f)` pairs all other
off-diagonal crossing components.  The endpoint check is short but
necessary:

- if the first cut is represented by `(f,3)`, then `f>=4` gives the
  impossible contact `(f-2,1)`, `f=1` is itself impossible, and `f=0`
  also gives `(2,5)`; hence the cut is represented by `f=2` or `e=2`;
- dually, the second cut is represented by `f=L-2` or `e=L-2`: a contact
  `(L-1,L-3)` is impossible, while `(f,L-3)` with `f<=L-4` would give the
  impossible contact `(f+2,L-1)`.

Transposition exchanges the two alternatives at each cut.  The range
exceptions `(2,L)` and `(L-2,L)` lie respectively on the omitted component
and on a line also containing `(L-4,L-2)`.  On the diagonal, the index shift
`(f,e)->(f+1,e+1)` pairs the two parity components.

Each paired pair contains exactly one quotient-side `M_4` contact

```text
(L-2,e),  2<=e<=L-2.                     (7.2)
```

Indeed, for an off-diagonal pair choose `d>0`.  Its second-cut contact is
`(L-2,L-2-d)`, whose second coordinate is at least two because the first cut
gives `d<=L-4`.  Its partner could meet `f=L-2` only at
`(L-2,L-2+d)`, outside (7.2).  On the diagonal, only the parity containing
`(L-2,L-2)` contributes.  Conversely every contact in (7.2) shifts back to
the first cut.  The map `(f,e)->(L-e,L-f)`, followed by transposition, gives
the identical count on the reversed chain.  Write the common value as
`c(H)`.

For the raw exits belonging to `H` itself, split the occurrence word into
its even and odd `tau`-rails.  If `L=2m`, the wall-to-wall rail is simple and
the other is either simple or periodic of least period `p>=2`; the raw exit
count is

```text
1,  or  1+floor((m-2)/p),
```

respectively.  If `L=2m+1`, both rails are simple; they are disjoint, giving
one exit, or meet with a unique offset `k>=1`, giving

```text
1+[k<=m-2].
```

Reversal preserves `p` or `k`; call the common count `r(H)`.  The
fixed-member and no-bypass lemmas show that every nonbase exit survives.  At
the quotient end, the base exit is blocked precisely by

```text
delta_Q=[y_(L-4)->y_(L-2)],
```

and dually

```text
delta_S=[y_2->y_4].
```

The same arrow is precisely the obstruction to the consecutive double hook.
Therefore

```text
M_1=1, M_2=0, M_3=r(H)-delta_X, M_4=c(H),
B_X(H)=1-delta_X,
```

and (4.1) gives

```text
E_X(H,H)-B_X(H)=c(H)+r(H)-2,              (7.3)
```

independent of `X=Q,S`.  Directly, the values for `L<=2,L=3,L=4` are
`0,-1,0`, also independent of reversal.

If `H` is cyclic, a `tau`-fixed head makes every prospective hook
inadmissible.  Otherwise only `M_4` can occur.  A cyclic satellite has no
wall term.  For a chain satellite, its projective- and injective-end contacts
differ by an even shift of the cyclic occurrence coordinate; odd chain
length would put an injective vertex on a cyclic `tau`-orbit.  Thus cyclic
hook-orbit contributions also balance, and they carry no `B` or `T` term.

Summing (6.2), (7.3), and the cyclic cases gives

```text
(W_4-B_4+T_4)_Q=(W_4-B_4+T_4)_S.          (7.4)
```

## 8. Fixed packets

Fix the `tau`-fixed center `c` in an `F` packet and a periodic partner orbit
`tau x_i=x_(i+1)`.  Fix a projective-to-injective `tau`-chain
`P_0,...,P_s`, and put

```text
f_i=[P_0->x_i],  g_i=[x_i->P_s].
```

Mesh rotation along the chain gives `g_(i-s+1)=f_i`, with indices read
cyclically.  Quotient-side `F` packets are exactly the rises
`(f_(i-1),f_i)=(0,1)`, while reversed-side packets are exactly the falls
`(g_i,g_(i+1))=(1,0)`.  Every cyclic binary word has equally many rises and
falls.  The additional arrow represented by `f_(i-2)=1` is the optional
chord of an `F` packet and imposes no condition.  Hence

```text
F_4(Q)=F_4(S).                              (8.1)
```

Equations (3.1), (7.4), and (8.1) give `K_4(Q)=K_4(S)`.  Subtraction from
rooted/corooted balance proves the cosize-four equality.

## 9. What has and has not been simplified

The global count is a discrete Stokes theorem on decorated contact paths:
interior contacts cancel under the `(2,2)` shift, every finite component has
one boundary point at each end, `B` is the self-contact correction, `T`
restores the unique exceptional return, and `F` is cyclic rises equals
cyclic falls.

The four-support classification and the local two-cycle/no-bypass lemmas are
not eliminated.  This is deliberate.  An older hook-only route eliminates
`T` by the R10 length argument and eliminates `F` only with still longer
periodicity and wall arguments; it moves rather than removes the difficulty.
Likewise, the categorical Green-matrix formulation transposes the interior
recurrence but not the projective versus injective wall-support condition;
the hereditary `A_3` fork already shows pointwise wall vectors need not agree.

Thus the shortest verified proof found is modular:

1. rooted/corooted balance;
2. the local four-support classification;
3. contact-component conservation;
4. cyclic rise/fall conservation for `F`.

The contact proof uses no computer enumeration and no global composition-
length estimates.  Length enters only through the separately established
local AR lemmas used by the four-support classification.

## Canonical implications

Claim 7 remains `proved/agent`; this note supplies a shorter primary proof
organization for its cosize-three and cosize-four clauses.  It does not
upgrade the claim and does not alter the arbitrary-field valuation-`(1,1)`
scope recorded there.
