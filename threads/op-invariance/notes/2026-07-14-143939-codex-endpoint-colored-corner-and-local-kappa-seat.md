Date: 2026-07-14T14:39:39+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The genuine endpoint corner and its localized kappa seat

## 1. Outcome

The strict endpoint's three destroyed faces do have a canonical map to an
already established current, but not to the visible-hook overlap cells
`W_2,W_3`.  Their literal intersections form one two-color Hasse corner:

```text
good edge {p,a} -> {p,a,d},
w : L -> L,
b : S -> L.
```

Here `S,L,A` are exactly the inaccessible-spectator, rooted-ladder-death,
and available colors of
`2026-07-14-110105-codex-two-color-corner-transition.md`.  The three
four-face hook units reduce to the full hookless `H_0` unit by

```text
3 - one actual L intersection - one actual S intersection = 1.       (1.1)
```

Thus the missing signed `-2` is not supplied by pair hooks visible in the
full five-set.  It is one genuine inherited-hook cell and one genuine
root-access cell.  This gives a literal intersection map from the formal
face nerve to the established `S/L/A` current and explains precisely why
the map cannot land in the hook current alone.

There is an even smaller equivalent coordinate.  Localizing the proved
spectator-subtracted curvature `kappa_5` to one five-set shows that every
strict endpoint has charge `1/6`, carried by the unique good seat edge

```text
{p,a} -> {p,a,d}.                                      (1.2)
```

This bypasses, rather than repairs, the false destroyed-face simplex.
A projective root swap carries (1.2) to `{q,a}->{q,a,w}` and therefore
balances the genuine local charge.  For nonprojective `q`, the exact
extension formula still omits the basis size and the number of other
available extensions, on which the localized curvature weights depend.
That is now the precise root-seat obstruction.

## 2. A five-set localization of the corner curvature

Let `S` be a fixed five-subset of `ind A`.  For a good deleted subset
`B subset S`, write

```text
r_S(B)=#{x in S-B : B+x is good},
N_(e,r)(S)=#{B subset S : B good, |B|=e, r_S(B)=r}.     (2.1)
```

The corner curvature of
`2026-07-14-105754-codex-spectator-subtracted-corner-curvature.md`
localizes as follows:

```text
kappa_5(S)
 = N_(4,1)(S)+(1/2)N_(3,1)(S)
   +(1/6)N_(2,1)(S)-(1/6)N_(2,2)(S)
   -(1/6)N_(1,2)(S).                                  (2.2)
```

Here `kappa_5(G)=sum_(|S|=5) kappa_5(S)` for any finite antimatroid
`G`; no representation-theoretic hypothesis is used in this localization.

To prove (2.2), localize each marked corner `(B,x,T)` by the union of its
support with the one spectator used by the `(n-4)` subtraction.  In the
first four terms of `kappa_5`, one has `|B|+1+|T|=5`.
All elements of `S-(B+x)` must be unavailable at `B`, so these terms count
only `r=1` and contribute

```text
N_(4,1)+(1/2)N_(3,1)+(1/3)N_(2,1)+(1/4)N_(1,1).       (2.3)
```

For `X[2,1]`, after choosing the arbitrary fifth spectator, a good
two-subset with `r` available extensions contributes

```text
r(3-r).
```

Multiplication by `-1/12` changes the coefficients of `N_(2,1)` and
`N_(2,2)` by `-1/6` each.  For `X[1,2]`, a good singleton contributes

```text
r binom(4-r,2).
```

Again multiplying by `-1/12` cancels `(1/4)N_(1,1)` and leaves
`-(1/6)N_(1,2)`.  This proves (2.2).  The formula is an exact local
coordinate, not a pointwise Q/S invariance claim.

## 3. The restricted good family of a strict endpoint

Use the audited strict endpoint normal form

```text
D={p,a,w,d,b},
p,b -> a -> w,d -> b,
tau(b)=a,       tau(w)=p,                              (3.1)
```

with `p` the unique projective and with the induced-arrow restrictions of
`2026-07-14-135123-codex-paired-zipper-safety-and-root-seat-reduction.md`.
Then the good subsets of `D` are exactly

```text
empty, {p}, {p,a}, {p,a,d}.                            (3.2)
```

Proof.  The displayed four sets are good.  The only nontrivial case is
`{p,a,d}`: its path is `p->a->d`, while `tau(d)` is `b` or lies outside
`D`, hence is absent from this subset, so the distinguished ladder reaches
the projective `p`.

Every nonempty good subset is rooted and therefore contains `p`.  If it
contains `w`, rootedness forces `p,a,w`; this support has the hook
`(p,a,w)`.  Adding `b` destroys that hook only by replacing it with the
hook `(a,w,b)`, and the full endpoint is killed by its audited endpoint
word.  Thus no good subset contains `w`.  If a rooted subset contains `b`,
it reaches `b` through `w` or `d`.  The first case has `(a,w,b)`, the
second has `(a,d,b)`, and the case with both arms is the full killed set.
Thus no good subset contains `b`.  Finally `d` can be rooted only together
with `p,a`.  This proves (3.2).  The argument uses the direct-sum-safe
factor-ladder criterion, not a single-quotient test.

Inside `D`, the good singleton `{p}` has only `a` available, the good
two-set `{p,a}` has only `d` available, and the good three-set
`{p,a,d}` has no available extension.  Hence

```text
N_(2,1)(D)=1,
N_(4,1)=N_(3,1)=N_(2,2)=N_(1,2)=0,
kappa_5(D)=1/6.                                      (3.3)
```

The same statement in the double-middle roles

```text
(a_dm,u_dm,b_dm,x_dm,z_dm)=(p,a,w,b,d)
```

says that its unique seat is `{a_dm,u_dm}->{a_dm,u_dm,z_dm}`.

## 4. Literal Cech map of the three destroyed faces

Put `B={p,a}` and use relative coordinates `{d,w,b}`.  The eight literal
supports, their two-color states, and their killed provenance are

| relative set | support state | killed provenance |
|---|---|---|
| `empty` | `A` | none |
| `d` | `A` | none |
| `w` | `L` | hook `(p,a,w)` |
| `b` | `S` | unrooted |
| `d,w` | `L` | hook `(p,a,w)` |
| `d,b` | `L` | hook `(a,d,b)` |
| `w,b` | `L` | hook `(a,w,b)` |
| `d,w,b` | `L` | hookless `H_0` |

This table is forced by (3.1), the unique-projective statement, and the
three-face theorem.  In particular, the good edge `B->B+d` has the exact
two-color transition

```text
w : L->L,        b : S->L.                            (4.1)
```

It is therefore an actual decorated cell of `I[3,2]`, not an invented
provenance cell.

Let the three killed faces be indexed by the omitted vertices `w,d,b`.
Their literal intersections are

| face intersection | actual support | state |
|---|---|---|
| `F_w cap F_d` | `B+b` | `S` |
| `F_w cap F_b` | `B+d` | `A` |
| `F_d cap F_b` | `B+w` | `L`, hook `(p,a,w)` |
| `F_w cap F_d cap F_b` | `B` | `A` |

Thus the ordinary intersection map from the labelled face nerve to actual
supports gives the scalar current identity

```text
H_0(D)
 = W_1(D-w)+W_1(D-d)+W_1(D-b)
   - S(B+b)-W_1(B+w).                                 (4.2)
```

Every `W_1` in (4.2) is a unique visible hook on the displayed literal
support.  Equation (4.2) is exactly `3-1-1=1`.  It is not the false
assertion that the three face labels define `W_2(D),W_3(D)`; indeed

```text
W_1(D)=W_2(D)=W_3(D)=0.
```

The two negative terms in (4.2) are the source cells of the `L->L` and
`S->L` transitions (4.1).  Consequently the canonical Cech map lands in
the established two-color corner current.  After projecting away the `S`
color it has value `2`, not `1`.  Therefore any literal-intersection chain
map agreeing with the three actual face hooks cannot land in the visible-
hook current alone; root-access provenance is load-bearing.

## 5. Projective root swap and the nonprojective obstruction

Let `q=tau(d)` lie outside `D`.

If `q` is projective, the marked root swap gives

```text
D'=(D-{p}) union {q},
(p',a',w',d',b')=(q,a,d,w,b).
```

Applying (3.2) to `D'` gives

```text
G|_(D')={empty,{q},{q,a},{q,a,w}},
kappa_5(D')=1/6.                                     (5.1)
```

Thus the root swap has a genuine current refinement on the unique seat:

```text
({p,a},d)  <->  ({q,a},w).                            (5.2)
```

It exchanges the one-arm residuals and preserves their localized curvature
charge.  Optional returns into `p` or `q` do not affect (3.2), because they
enter a projective and neither create outward root access nor alter a
ladder before its first projective hit.  No claim is made that the root swap
is an isomorphism of the whole restricted good-subset cube; (5.2) is the
exact refinement that is needed and proved.

If `q` is nonprojective, mesh rotation sends the seat arrow `a->d` to
`q->a`.  The shifted hook is

```text
h^+=(q,a,d).
```

The exact formula in the 13:51 note counts its rooted five-extensions by a
direct root `r->q` or a two-step stem `r->s->q`, with the correction for two
direct roots.  This count does not determine the localized current (2.2):

- a direct-root seat naturally begins at a good two-base and has weight
  `1/6` only when its available degree inside the five-set is one;
- a two-step root seat begins at a good three-base and its `N_(3,1)` weight
  is `1/2`; and
- a second available extension changes a two-base from `N_(2,1)` to the
  negative `N_(2,2)` sector.

Hence the support count `Ext_2(h^+)` forgets exactly the two quantities

```text
|B|,        r_S(B),                                   (5.3)
```

which control the Hasse-seat coefficient.  The correct nonprojective
root-seat state is therefore

```text
(five-support S, good root base B, available seat x,
 |B|, r_S(B), direct-root/two-step provenance,
 S/L colors of the remaining vertices).              (5.4)
```

Constructing the sigma Stokes law on (5.4), including contacts which destroy
`h^+`, is a genuine local lemma.  It is strictly sharper than the old
destroyed-face question and is not supplied by the extension formula alone.

## 6. Adversarial and strength audit

- All face, pair, and corner terms in Section 4 are literal induced
  supports.  No pair is called a `W_2` cell unless two hooks are visible in
  the same support.
- The `S` term is not discarded by rooted/corooted equality: it carries the
  marked seat `d` and companion `w`, so an unmarked rooted-profile theorem
  would lose the required multiplicity.
- Formula (2.2) is a localization of an already proved target-equivalent
  normal form.  It is useful only because (3.2), (4.1), and (5.2) are local
  structural statements; equality of the remaining global sum is not
  asserted.
- The proof uses the actual endpoint induced-arrow theorem and factor
  ladders.  It makes no synthetic translation-quiver realizability claim
  and no nonsectional-bypass exclusion.
- Cardinality five enters (2.2) and the three-coordinate endpoint corner.
  No support-uniform all-corank law is claimed.

## Proposed ledger changes

- Replace the open "destroyed-face simplex" bookkeeping gate by the proved
  literal endpoint corner (4.1)--(4.2): the missing `-2` is one `L->L`
  source and one `S->L` source, so the genuine map lands in the established
  two-color current and not in `W_2,W_3` of the hookless full set.
- Record the localized curvature formula (2.2) and the strict endpoint
  good-family theorem (3.2), giving the unique `+1/6` seat edge.
- Promote the projective root swap to the seat-current involution (5.2).
- Replace the nonprojective root-seat support-count gate by the decorated
  Hasse-seat state (5.4); keep its sigma Stokes law open.
