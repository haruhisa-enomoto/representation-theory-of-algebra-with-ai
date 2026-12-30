Date: 2026-07-14T14:38:13+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: boundary-moment current
Related strands: occurrence-current conservation; factor-tau ladder death geometry

# Five-set localization of corner curvature and the strict endpoint seat

## 1. Audit verdict

The six-term spectator-subtracted curvature has an exact localization on
individual five-subsets.  If

```text
G_S={D in G:D subset S},
a_S(D)=#{x in S-D:D+x in G},
N_{e,r}(S)=#{D in G_S:|D|=e, a_S(D)=r},
```

then

```text
kappa_5(S)
 =N_{4,1}(S)+(1/2)N_{3,1}(S)
  +(1/6)N_{2,1}(S)-(1/6)N_{2,2}(S)
  -(1/6)N_{1,2}(S),                                  (1.1)

kappa_5=sum_(|S|=5) kappa_5(S).                       (1.2)
```

Here `G_S` means the induced feasible subfamily, not the set-theoretic trace
`{F cap S:F in G}`.  It is accessible and union-closed; if its feasible
union is smaller than `S`, the remaining elements are simply inaccessible
loops.  Formula (1.1) needs only the displayed feasibility relation.

For the strict endpoint packet

```text
S={p,a,w,d,b},       p,b->a->w,d->b,
tau(b)=a,            tau(w)=p,                         (1.3)
```

the induced good-deletion family is exactly

```text
empty, {p}, {p,a}, {p,a,d}.                           (1.4)
```

Consequently `kappa_5(S)=1/6`.  After the rank-one terms cancel, this
rational weight is supported on the genuine pre-existing persistence corner

```text
({p,a}, d, {w,b}),                                    (1.5)
```

not on a freely generated provenance nerve.  If `q=tau(d)` is projective,
the established root swap transports (1.5) to the corresponding seat corner
on the swapped support.

This does not yet construct the requested chain map from the three destroyed
face occurrences to the coefficient current.  In particular the same support
has `H_0(S)=1` and `W_1(S)=W_2(S)=W_3(S)=0`, whereas its local curvature is
`1/6`.  The seat is an actual target current cell, but no local identity or
Q/S boundary transport follows merely from its existence.

## 2. Localization of the four five-support terms

For a finite antimatroid `G` on `E`, recall

```text
U(D)={y in E-D:D+y notin G},
X[e,k]=sum_(D in G, |D|=e) a(D) binom(|U(D)|,k).
```

Equivalently `X[e,k]` counts triples

```text
(D,x,T),   D in G, |D|=e, D+x in G,
            T subset U(D), |T|=k.                     (2.1)
```

The entries of `(D,x,T)` are disjoint.  When `e+k+1=5`, assign (2.1) to
the unique five-set

```text
S=D union {x} union T.                                 (2.2)
```

Fixing `D subset S`, all `5-e` elements of `S-D` must consist of one
available marked element `x` and `4-e` unavailable elements in `T`.
Therefore `a_S(D)=1`, and conversely such a `D` gives one triple.  Hence

```text
X[e,4-e](S)=N_{e,1}(S),       e=1,2,3,4.              (2.3)
```

This verifies both the localization and its multiplicity: a base with two
available extensions contributes to no five-support term, rather than being
counted twice.

## 3. Localization of the spectator correction

The scalar `n-4` in the remaining terms can be expanded as a marked fifth
spectator.  A triple (2.1) with `e+k+1=4` has exactly `n-4` choices

```text
z in E-(D union {x} union T),
```

and `(D,x,T,z)` belongs to the unique five-set obtained by adjoining `z`.
For a fixed `D subset S`, put `r=a_S(D)`.

For `X[1,2]`, the four elements of `S-D` contain `r` available and `4-r`
unavailable elements.  The number of local marked tuples is

```text
r binom(4-r,2),
```

namely three for `r=1`, two for `r=2`, and zero otherwise.  Thus

```text
((n-4)X[1,2])(S)=3N_{1,1}(S)+2N_{1,2}(S).             (3.1)
```

Similarly,

```text
((n-4)X[2,1])(S)
 =sum_(D in G_S, |D|=2) a_S(D)(3-a_S(D))
 =2N_{2,1}(S)+2N_{2,2}(S).                            (3.2)
```

Insert (2.3), (3.1), and (3.2) into

```text
kappa_5
 =X[4,0]+(1/2)X[3,1]+(1/3)X[2,2]+(1/4)X[1,3]
  -(n-4)/12 (X[1,2]+X[2,1]).                          (3.3)
```

The `N_{1,1}` coefficient is `1/4-3/12=0`, the `N_{2,1}`
coefficient is `1/3-2/12=1/6`, and (1.1) follows.

## 4. Why exterior arrows and translates do not alter (1.4)

Goodness in (1.4) is global: `D` is feasible exactly when
`ind A-D` is quotient-closed.  It must not be read from an arbitrary induced
quiver without justification.  The needed justification is the already
audited Iyama factor-category theorem.  For

```text
Cbar=(mod A)/[add(ind A-D)],
```

the AR species is the restriction to `D`, with translates outside `D`
removed by the factor-wall rule.  The uniform ladder deletability law says
that `D` is good exactly when every deleted start reaches an original deleted
projective in this restricted factor ladder.  In particular every good
deleted subset is rooted internally from `D cap P`.  Exterior kept arrows
cannot re-enter the calculation: maps through kept objects vanish in the
factor category.

In (1.3), `p` is the unique projective in `S`.  The nonempty internally
rooted subsets are obtained by following the displayed arrows from `p`.
Among them:

```text
{p}                         is good;
{p,a}                       is good, since theta(a) reaches p;
{p,a,d}                     is good, since d,a,p is its ladder;
{p,a,w} and {p,a,w,d}       contain the hook (p,a,w);
{p,a,w,b}                   contains the hook (a,w,b);
{p,a,d,b}                   contains the hook (a,d,b);
S                           is the established hookless killed endpoint.
```

All other nonempty subsets are unrooted and therefore not good.  For the
third good set, `q=tau(d)` is either `b` or outside `S` in the endpoint
classification, hence is absent from `{p,a,d}` and does not cancel the
projective layer `p`.  The possible values of `tau(a)` do not matter because
the ladder from `a` has already reached `p`.  The optional returns
`w->p,d->p` enter the projective wall and change none of these statements.
This proves (1.4) from the canonical global definition.

## 5. The actual seat corner and its multiplicity

The restricted availability data from (1.4) are

```text
a_S(empty)=1,   a_S({p})=1,   a_S({p,a})=1,
a_S({p,a,d})=0.                                    (5.1)
```

Thus `N_{1,1}=N_{2,1}=1`, while every term displayed in (1.1) other than
`N_{2,1}` vanishes.  Equivalently, the unsimplified local contributions are

```text
base {p}:   +(1/4)[{p},a,{d,w,b}]
             -(1/12) times its three spectator facets =0;

base B={p,a}:
             +(1/3)[B,d,{w,b}]
             -(1/12)[B,d,{w}; spectator b]
             -(1/12)[B,d,{b}; spectator w] =1/6.      (5.2)
```

At `B`, the only available element of `S-B` is `d`; `w,b` are unavailable.
They remain unavailable after adjoining `d`, because `B+d+w` contains
`(p,a,w)` and `B+d+b` contains `(a,d,b)`.  Hence the main cell in the second
line of (5.2) is literally an `I[3,2]` death-persistence corner from the
established `X=I+J` current, and its two subcells are the corresponding
spectator-labelled `I[3,1]` terms.  No new generators have been adjoined.

Its three four-support facets are exactly

```text
S-w=B+d+b,       S-b=B+d+w,       S-d=B+w+b,           (5.3)
```

the three destroyed rooted faces.  Thus the seat corner gives a canonical
existing current cell incident to all three face supports.  This is genuine
progress beyond the free face-label nerve, but incidence alone is not yet a
chain map with the coefficient-current weights.

## 6. Projective root-swap transport

Assume `q=tau(d)` is projective.  The root swap uses

```text
S'=(S-{p}) union {q},
(p',a',w',d',b')=(q,a,d,w,b).                          (6.1)
```

Extend the role map by

```text
phi(p)=q, phi(q)=p, phi(w)=d, phi(d)=w,
phi(a)=a, phi(b)=b.                                    (6.2)
```

It carries all six skeleton arrows to the swapped skeleton, sends
`tau(w)=p` and `tau(d)=q` to the corresponding two translate relations, and
exchanges the possible returns into the projective roots.  Therefore it is
an isomorphism of the two restricted factor-ladder systems.  In particular,

```text
empty < {p} < {p,a} < {p,a,d}
   maps to
empty < {q} < {q,a} < {q,a,w},                        (6.3)
```

where old `w` is the new free arm `d'`.  The seat current maps as

```text
({p,a},d,{w,b}) -> ({q,a},w,{d,b}),                   (6.4)
```

including both spectator facets and the net weight `1/6`.  Hence projective
root swap does transport the actual local curvature cell, strengthening its
previous support-only interpretation.  It remains a Q-side support
involution; no Q/S reversal balance is inferred.

## 7. Exact remaining limitation

The formal destroyed-face simplex and the seat corner should still not be
identified.  On this support,

```text
kappa_5(S)=1/6,
W_1(S)=W_2(S)=W_3(S)=0,
H_0(S)=1.                                               (7.1)
```

The bridge

```text
Delta(kappa_5+W_1-W_2+W_3+H_0)=0
```

is an identity only after taking Q-minus-S and summing supports.  It is not
the supportwise equation `kappa_5(S)+H_0(S)=0`.  Clearing the denominator in
(7.1) would invent a normalization not present in the established current.

Accordingly (5.2)--(5.3) supply an authentic corner-current target and (6.4)
supplies its projective-seat transport.  Still open are a weighted boundary
map from the three inherited hook occurrences to that target, compatibility
with sigma/reversal and wall loss or birth, the nonprojective root seat, and
the global occurrence-to-set assembly.

## Proposed ledger changes

- Add the supportwise localization theorem (1.1)--(1.2) at `proved/agent`;
  it is an exact reformulation of the existing spectator-subtracted
  curvature, not a new coefficient equality.
- Record that a strict endpoint has the induced feasible chain (1.4), local
  curvature `1/6`, and the genuine persistence-seat current (5.2), whose
  three facets are the three destroyed rooted faces.
- Strengthen the projective root-swap statement by the restricted-feasible-
  family isomorphism and seat-current transport (6.3)--(6.4).
- Keep the destroyed-face-to-coefficient-current chain map, nonprojective
  root-seat/wall transport, Q/S cancellation, and universal corank five open.
