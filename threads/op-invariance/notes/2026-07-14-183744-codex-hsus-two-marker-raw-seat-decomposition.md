Date: 2026-07-14T18:37:44+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: primitive suspended hook; projective-marker current; early raw-seat cancellation

# A clean two-marker fence cancels before maximal reduction

## 1. Outcome

The exact `poset_n5_a` two-marker table is the instance of a generic clean
six-role packet.  In Q orientation write it as

```text
d -> p -> s -> q -> a -> x,                         (1.1)

tau(s)=d,              tau(x)=q,                    (1.2)
p,q projective,        a injective.                 (1.3)
```

Under the strict hypotheses below, the left five-window

```text
D={d,p,s,q,a}
```

is a primitive S-side suspended hook, while the right window

```text
W={p,s,q,a,x}
```

is the two-Q-projective-marker window.  The primitive raw contribution and
the two positive Q marker seats are

```text
-1/2[sqa;D]_S,
+1/2[psq;W]_Q,       +1/2[pqa;W]_Q.                 (1.4)
```

The complete six-role fence selects the first Q seat in (1.4), and only
that seat, as the continuation of the primitive atom:

```text
[sqa;D]_S  <----fence---->  [psq;W]_Q.              (1.5)
```

The signs in `Q-S` are opposite, so (1.5) cancels the two raw `1/2`
contributions before either is lifted to a maximal four-base.  The other Q
seat has the exact alternative marker cone

```text
N_W+1/2[pqa;W]=partial J_a,                          (1.6)

N_W=-1/6([p]+[q]+[pq]),

J_a=1/6[p->pq]+1/6[q->pq]+1/2[pq->pqa].             (1.7)
```

Thus a singly claimed clean fence has a canonical minimal once-only
allocation:

```text
primitive atom       uses psq;
marker cone          uses pqa and the one negative marker triple.     (1.8)
```

No terminal `T_W-T_D` is created because the cancellation is performed
before the two maximal Hasse lifts.  This does not contradict the exact
maximal-endpoint formula in the 18:12 note; it avoids that reduction.

The theorem is occurrence-labelled and valuation-one.  Translation
incidence makes the six-role continuation unique.  If a support admits
several role claims, an extra contact makes `pqa` another fence claimant, or
one forgets multiplicity/arrow provenance, then (1.8) is no longer a
canonical decomposition: every proposed claim tries to spend the single
negative triple `N_W`.  That is the sharp branching no-go.

## 2. Definition of a clean two-projective-marker fence

Assume six distinct actual indecomposables satisfy (1.1)--(1.3), with all
six displayed irreducible arrows of valuation one.  Impose the following
strict conditions.

1. In Q orientation `p,q` are the only projectives in `W`, and `a` is the
   unique Q-injective in `D`.  In particular `a` is not projective and
   `p,q` are not injective.
2. The arrows induced on the six roles are exactly those in (1.1).  There
   is no return, chord, fold, role collision, or additional predecessor
   among them.
3. Besides (1.2), no translate meeting the two five-windows changes the
   strict factor words.  In particular

   ```text
   tau(a)!=s.                                        (2.1)
   ```

   The other primitive early-hook exclusion is automatic because `q` is
   Q-projective.
4. The displayed six-role decomposition is the only clean two-marker role
   decomposition of the support occurrence `W`.  Equivalently for the
   present local theorem, the cells `p,q,pq,pqa` are not simultaneously
   claimed by a second labelled primitive fence.

These hypotheses define the generic clean sector.  They are stronger than
having an unmarked induced chain: projective/injective status, both
translation equalities, valuation, and the absence of an alternative
claimant are load-bearing.

Read in S orientation, the left window has roles

```text
(P,s,q,a,d)_S=(a,q,s,p,d).                           (2.2)
```

Indeed the arrows in (1.1) reverse to

```text
a -> q -> s -> p -> d,
```

and `tau_S(d)=s` is equivalent to `tau_Q(s)=d`.  The two strict S
inequalities are `tau_Q(a)!=s` and `tau_Q(q)!=p`; the second holds because
`q` is Q-projective.  Hence `D` is exactly the clean primitive suspended-hook
window.

The right window retains the two Q-projective markers `p,q` and the killed
right endpoint `x`, with `tau_Q(x)=q`.  This is the generic marker endpoint
of the unmatched primitive fence.

## 3. Exact factor families and raw cells

The S-good family on `D`, written in the Q role labels, is

```text
empty < a < aq < aqs < aqsp.                        (3.1)
```

Its principal current is

```text
K_S(D)=1/6[aq]+1/2[aqs].                            (3.2)
```

After the already separate incoming `1/6` seat is removed, the primitive
excess is

```text
Omega_D=+1/2[sqa;D]_S,                              (3.3)
```

which has raw sign `-` in `Q-S`.  The omitted endpoint `d` has color `S` at
this base; the edge `sqa->G`, `G={p,s,q,a}`, changes `d:S->L`.

On `W`, a good set cannot contain `x`: once `q,a,x` are present its factor
word ends

```text
x,a,(q-tau(x))_+=0.                                 (3.4)
```

The remaining rooted pieces are the two prefixes based at the projective
roots `p,q`.  The complete Q family is

```text
empty;
p,q;
ps,pq,qa;
psq,pqa;
psqa=G.                                             (3.5)
```

Its nonzero current is

```text
K_Q(W)=
 -1/6[p]-1/6[q]
 +1/6[ps]-1/6[pq]+1/6[qa]
 +1/2[psq]+1/2[pqa].                                (3.6)
```

The two `1/2` cells in (3.6) are not interchangeable after retaining the
six-role labels.

- `psq` is the consecutive left triple of the prospective right primitive
  window `(p,s,q,a,x)`.  The endpoint `x` is still `S` there.
- `pqa` is the cross-root marker triple.  The endpoint `x` is already `L`
  there because (3.4) has been exposed.

Thus the full fence sends the left primitive preterminal state
`[sqa;d:S]` to the right preterminal state `[psq;x:S]`.  It cannot send it
to `[pqa;x:L]` without losing both the consecutive stem and the endpoint
color.

Equation (3.6) has the exact alternative decomposition

```text
K_Q(W)=partial J_a
       +1/6[ps]+1/6[qa]+1/2[psq].                   (3.7)
```

The edge `pq->pqa` in `J_a` carries the right endpoint change `x:S->L`.
Consequently (3.7) allocates the marker hook to the marker cone and leaves
the fence-selected `psq` seat untouched for (1.5).

## 4. Why the raw-seat pairing is a bijection

Start with a fully labelled primitive S occurrence `D` whose opposite
continuation hits the two Q-projective markers `p,q` as in Section 2.  The
left five-window determines the roles and the arrow occurrence

```text
q->a.                                               (4.1)
```

Since the continuation marker `q` is noninjective, it has the unique module

```text
x=tau_Q^(-1)(q).                                    (4.2)
```

Translation incidence sends the occurrence (4.1) to its unique sigma
predecessor occurrence

```text
a->x.                                               (4.3)
```

Similarly `d=tau_Q(s)`, and the occurrence `d->p` is the sigma mate of
`p->s`.  Thus the full six-role fence is forced from the primitive
occurrence; no outgoing arrow is chosen by hand.  Removing `d` gives the
unique marker support `W` and its distinguished cell `psq`.

Conversely, a fully labelled marker cell `psq` satisfying Section 2
recovers

```text
d=tau_Q(s),         D=W-x+d,                         (4.4)
```

and the reversed roles (2.2).  The strict conditions make the recovered
left window primitive.  Equations (4.2)--(4.4) are inverse constructions.

Therefore (1.5) is a bijection between fully six-role-labelled clean
marker-ended primitive atoms and fully labelled `psq` seats.  It respects
the raw `Q-S` sign, coefficient `1/2`, stem order, both sigma mates, and the
two endpoint `S` colors.

The bijection is a coefficient cancellation, not an already established
cross-support Hasse edge.  In the absolute occurrence 0-chain it still reads

```text
1/2([psq;W]_Q-[sqa;D]_S).                           (4.5)
```

Its use is legitimate for the scalar corank-five coefficient precisely
because every member of the labelled class occurs once on each side.  A
future chain-level proof would still have to realize (4.5) as part of its
global decorated differential.

## 5. The alternative cone is the forced once-only owner

Put

```text
L_W=[psq;W],       R_W=[pqa;W].                     (5.1)
```

The two marker cones are

```text
N_W+1/2 L_W=partial J_s,
N_W+1/2 R_W=partial J_a.                            (5.2)
```

Only one copy of `N_W` occurs in the localized current.  Once the six-role
fence reserves `L_W` for the bijection (1.5), the first cone in (5.2) is
unavailable.  The second cone is therefore forced.  Combining the two
allocations gives the exact packet identity

```text
-1/2[sqa;D]_S+N_W+1/2 L_W+1/2 R_W
 =partial J_a+1/2(L_W-[sqa;D]_S).                   (5.3)
```

The last term cancels under the labelled bijection.  Every displayed cell
is then spent exactly once.

There is also a precise local uniqueness statement.  On the three-edge
tree

```text
p -> pq <- q,          pq -> pqa,                   (5.4)
```

the boundary equation in (1.6) forces the three coefficients of `J_a` to
be `1/6,1/6,1/2`; the boundary map of a tree has no cycle kernel.  Hence
`J_a` is the unique primitive supported on this minimal marker tree.

This does not make `J_a` the unique one-chain in the complete Hasse graph:
one may add Hasse cycles or take longer paths.  The canonical statement is
the minimal role- and color-preserving allocation (1.8), not a global
choice of contracting homotopy.

## 6. Branching and multiple-claim audit

The clean hypotheses remove the apparent branching at both ends.

- The right module `x` is unique by injectivity of `tau`; its arrow
  occurrence is fixed by the sigma mate of `q->a`.
- The left module `d` is `tau(s)`, and `d->p` is fixed by the sigma mate of
  `p->s`.
- Different projectives feeding different stems give different labelled
  bases and supports, not two owners of one cell.
- The roles `q,x` are distinguished by `tau(x)=q`; the other projective
  marker is `p`.  Under the induced-chain hypothesis, the same `W` cannot
  exchange these roles.

Three failures remain genuinely outside the theorem.

1. **Valuation or forgotten occurrence multiplicity.**  With several
   irreducible occurrences, sigma still pairs occurrences, but one
   support-cell coefficient is not automatically multiplied by their
   number.  A vertex-labelled primitive atom can then acquire several
   fence claims.  One needs a normalized occurrence-to-support pushforward;
   the valuation-one bijection cannot simply be copied.
2. **A second role decomposition or contact claimant.**  If an extra chord,
   fold, or return makes `pqa` the raw seat of another primitive fence, then
   the second claim competes with `J_a`.  Both would spend `R_W`, and two
   marker cones would spend the same `N_W`.  Full labels diagnose the
   conflict but do not duplicate the coefficient cells.
3. **Several labelled claims after forgetting provenance.**  If one
   unlabelled support/base receives several six-role labels, summing all
   labelled bijections overcounts that base.  Choosing one is noncanonical,
   while averaging destroys the integral once-only ownership.  A genuine
   claimant-Cech differential is then required.

Thus full six-role labels prove a bijection only in the singly claimed clean
sector.  They are not, by themselves, a universal ownership theorem.

## 7. Exact `poset_n5_a` specialization

For the two recorded packets, substitute

```text
d=3,       p=i,       s=13,       q=0,
a=8,       x=12,      i=1,2.                         (7.1)
```

The primitive cells and selected marker cells are

```text
[80,13;G_i+3]_S  <---->  [i,13,0;G_i+12]_Q.         (7.2)
```

The unused Q seat is `[i,0,8;G_i+12]`, and the exact once-only cone is

```text
-1/6[i]-1/6[0]-1/6[i,0]+1/2[i,0,8]
 =partial(
    1/6[i->i0]+1/6[0->i0]+1/2[i0->i08]
   ).                                               (7.3)
```

Hence the two `poset_n5_a` primitive atoms do have an earlier raw-seat
pairing with the two fence-selected `psq` seats.  The maximal bridge
`(T_{W_i}-T_{D_i})/2` remains the correct result if both raw atoms are first
lifted to `G_i`; equation (7.2) shows that this lift is unnecessary for the
clean two-marker subpacket.

The fivefold common-maximal-family star from the 18:12 note causes no
ambiguity after retaining the six-role fence: only `x=12` has the right
translate `tau(x)=q` and the right continuation of `q->a`.  The other
supports remain relevant to the full global endpoint current, but they do
not claim the raw pairing (7.2).

## 8. Relation to the maximal-rank obstruction and exact scope

The rank-mixing obstruction at 18:25 is untouched.  It refutes proofs which
first reduce every support current independently to its maximal base and
then use only rank-preserving endpoint exchanges.  The present packet does
the permitted alternative: it cancels two nonmaximal rank-three raw seats
before maximal reduction and uses the rank-changing tree (5.4) for the
marker triple.

Closed here:

```text
the generic valuation-one, singly claimed clean two-marker fence;
the exact factor family and two Q marker seats;
the unique fence-selected raw seat psq;
the labelled primitive-to-psq bijection;
the forced minimal alternative cone J_a;
the exact once-only decomposition of the primitive/marker core;
the two poset_n5_a instances at this scope.
```

Still open:

```text
the remaining cells of the complete marker-window Q-S current;
contacts, folds, returns, extra roots, and projective-injective markers;
valued/multiple-occurrence pushforward;
multiple unlabelled claimant resolution;
the other maximal-rank transport forced by the controls;
global occurrence-to-support assembly and universal corank five.
```

No support-uniform all-corank mechanism is obtained.

## Proposed ledger changes

- Refine the two-marker `H_sus` endpoint: in the generic valuation-one,
  singly claimed clean fence, pair the primitive raw atom
  `-[sqa;D]/2` bijectively with the uniquely fence-selected Q seat
  `+[psq;W]/2` before maximal Hasse reduction.
- Record the forced alternative marker allocation
  `N_W+[pqa;W]/2=partial J_a`; it consumes the one negative marker triple
  and the second positive seat exactly once, with the right endpoint
  `S->L` transition.
- Retain the maximal bridge from the 18:12 note as the correct result after
  independent maximal reduction, but not as an unavoidable obstruction for
  this earlier-cancellation subpacket.
- Keep multiple claims, valuation, contacts/folds/returns, the remaining
  marker current, rank-changing global transport, and universal corank five
  open.
