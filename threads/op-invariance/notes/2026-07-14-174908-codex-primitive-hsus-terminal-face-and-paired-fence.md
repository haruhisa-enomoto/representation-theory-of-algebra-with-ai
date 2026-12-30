Date: 2026-07-14T17:49:08+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; endpoint reduced-basis transgression; projective-wall current

# The primitive suspended-hook atom reduces to its maximal good face and cancels on a two-ended fence

## 1. Outcome

The clean primitive suspended-hook packet has an exact actual-Hasse
reduction.  In the established strict roles

```text
P -> s -> q -> a -> d,       tau(d)=q,               (1.1)
```

its complete good family is the chain

```text
empty < P < Ps < Psq < Psqa,                         (1.2)
```

and the full five-set is killed by the hook `(q,a,d)`.  The incoming
endpoint seat is `+(1/6)[Ps]`; the primitive `H_sus` excess is exactly

```text
Omega_H=+(1/2)[Psq].                                 (1.3)
```

The real Hasse edge

```text
e_H=[Psq -> Psqa]                                    (1.4)
```

carries the endpoint transition `d:S->L`.  Consequently

```text
Omega_H=-(1/2) partial e_H +(1/2)[Psqa].             (1.5)
```

The final vertex is the unique maximal good rooted four-face.  It has
localized coefficient zero, but it is not the zero Hasse vertex.  Thus an
isolated primitive packet cannot be an ordinary boundary inside its own
five-support; its exact absolute residual is the maximal good face in
(1.5).

There is nevertheless a genuine cancellation sector.  If a Q-side and an
S-side clean `H_sus` occurrence are the two end windows of one actual
six-vertex fence and share the same maximal good four-face `G`, their two
copies of `[G]` cancel.  The signed `Q-S` suspended-hook current is then the
boundary of the difference of two actual Hasse edges.  No formal wall or
support-exchange edge is added.

This closes all primitive `H_sus` atoms in the hereditary `A5_zigzag`
control.  Hereditary `D4` supplies the mandatory contact check: every
apparent two-ended fence has an early internal hook, so none is primitive.
The non-D4 `poset_n5_a` control supplies the sharp obstruction: its two
S-side primitive atoms continue toward a Q-side window containing a second
projective marker.  They therefore leave an uncancelled maximal-face
current.  The next primitive-`H_sus` gate is not its internal `+1/2`
arithmetic; it is ownership of this maximal face at an interior
projective/injective wall, or at the analogous contact/fold/return endpoint.

## 2. Exact clean packet and all color labels

Assume that (1.1) is an induced strict root path with `P` the unique
projective in the five-support

```text
D={P,s,q,a,d},                                       (2.1)
```

and that no reverse, fixed, return, or extra-predecessor contact changes a
factor-ladder vector before the wall.  The clean primitive conditions are

```text
tau(q) != P,       tau(a) != s,       tau(d)=q.       (2.2)
```

The first two inequalities exclude the early hook `(P,s,q)` and the late
hook `(s,q,a)`.  The factor words are

```text
s,s<-P:             reaches P;
q,s,P:              reaches P;
a,q,s,...:          reaches P;
d,a,q-tau(d)=0:     dies.                            (2.3)
```

Because `P` is the unique root and there is no forward chord, every rooted
subset is a prefix of (1.1).  Equations (2.2)--(2.3) therefore give the
complete family (1.2).

The support-labelled degree/color table is

| base | available roles in `D` | omitted endpoint colors | localized weight |
|---|---|---|---:|
| `empty` | `P` | — | `0` |
| `P` | `s` | — | `0` |
| `Ps` | `q` | `a:S, d:S` | `+1/6` |
| `Psq` | `a` | `d:S` | `+1/2` |
| `Psqa` | none | `d:L` | `0` |

Thus the two actual covers in the principal flag have transitions

```text
Ps -> Psq:       a:S->A,       d:S->S,
Psq -> Psqa:     d:S->L.                              (2.4)
```

The second line is primitive access to a rooted dying ladder, with the
full root, stem, hook, and translate provenance

```text
(P,s; q->a->d; tau(d)=q;
 tau(q)!=P, tau(a)!=s; no contact).                  (2.5)
```

The complete principal current is

```text
K_H=(1/6)[Ps]+(1/2)[Psq],                            (2.6)
```

so subtracting the already transported endpoint seat `(1/6)[Ps]` gives
exactly (1.3).  This is the precise clean packet referred to as the
primitive `H_sus` `+1/2` boundary in the fourth--sixth wave
synchronizations.

## 3. Actual-Hasse reduction and the minimal no-go

Orient a good-base cover upward, so

```text
partial e_H=[Psqa]-[Psq].                            (3.1)
```

Equation (1.5) follows immediately.  It is an absolute identity in the
actual induced Hasse graph of the support; it is not merely an equality
after applying the coefficient valuation.

Let `epsilon` send every Hasse vertex to one.  Every Hasse boundary has
zero augmentation, whereas

```text
epsilon(Omega_H)=1/2.                                (3.2)
```

Hence no rational or integral chain made only from actual covers inside
`D` can have boundary `Omega_H`.  More sharply, (1.2) shows that (1.4) is
the unique upward cover from the atom base `Psq`, and the full support
`Psqad` is not good.  The only Hasse transfer of the atom is therefore the
one in (1.5), ending at the genuine terminal vertex `[Psqa]`.

This is the suspended-hook analogue of the maximal-endpoint correction in
the affine mapping cone.  Zero localized weight at `Psqa` cannot be used to
erase the absolute endpoint.  A complete cancellation must do one of the
following:

```text
- meet an opposite signed Hasse path at the same actual good face;
- supply a proved cross-support/contact cell whose boundary contains
  -(1/2)[Psqa]; or
- place the whole construction in a separately justified relative complex.
                                                               (3.3)
```

## 4. Two-ended suspended-hook fence

Work in the Q-side AR quiver and suppose six distinct actual roles form

```text
u_0 -> u_1 -> u_2 -> u_3 -> u_4 -> u_5.             (4.1)
```

Assume that `u_1` is Q-projective, `u_4` is Q-injective, the two end-hook
relations are

```text
tau_Q(u_2)=u_0,       tau_Q(u_5)=u_3,                (4.2)
```

and the two internal early/late contacts are absent:

```text
tau_Q(u_3)!=u_1,      tau_Q(u_4)!=u_2.               (4.3)
```

Retain the unique-marker, induced-predecessor, and no-return hypotheses
from Section 2 on both five-windows.  Call (4.1)--(4.3), with these complete
labels, a **clean two-ended suspended-hook fence**.

The right window is the Q-side packet

```text
D_Q={u_1,u_2,u_3,u_4,u_5},
(P,s,q,a,d)_Q=(u_1,u_2,u_3,u_4,u_5).                (4.4)
```

After arrow reversal, the left window is the S-side packet

```text
D_S={u_0,u_1,u_2,u_3,u_4},
(P,s,q,a,d)_S=(u_4,u_3,u_2,u_1,u_0).                (4.5)
```

Indeed `tau_S=tau_Q^(-1)`, so (4.2) gives
`tau_S(u_0)=u_2`, while the two strict S inequalities are exactly (4.3).
Both packets have the common maximal good four-face

```text
G={u_1,u_2,u_3,u_4}.                                 (4.6)
```

Put

```text
C_Q={u_1,u_2,u_3},       e_Q=[C_Q->G],
C_S={u_2,u_3,u_4},       e_S=[C_S->G].              (4.7)
```

The edges in (4.7) are actual covers in the Q and S good-base families,
respectively.  Tag both by the complete fence (4.1), so the terminal cell
retains both outside endpoints, both `S->L` transitions, all markers, and
both translate relations.  Since `G` is literally the same actual subset
and is good on both sides, no preferred root or formal support edge is
introduced.

Applying (1.5) on the two sides gives

```text
Omega_Q-Omega_S
 =(1/2)([C_Q]-[C_S])
 =partial(-(1/2)e_Q+(1/2)e_S).                       (4.8)
```

The two terminal copies of `[G]` cancel absolutely.  Equation (4.8) is an
actual support-labelled Hasse cancellation for the paired primitive sector.
It uses the raw `Q-S` sign of the coefficient defect; unlike the exterior
exit target, it does not require an additional unproved claimant sign.

For several fences ending at one common face, summing their actual edges
gives the same statement whenever the Q and S fence multiplicities agree.
If they do not, (1.5) leaves exactly one half of the signed terminal-face
multiplicity.  That terminal current is a strictly smaller obstruction than
the original primitive three-base atom.

## 5. Mandatory controls

### 5.1 Hereditary `D4`: every apparent fence has an early hook

Use the exact `D4_star` mesh with

```text
projectives={0,1,2,3},       injectives={4,5,6,7},
tau(8)=0,                    tau(4)=8,

i -> 0 -> x_i -> 8 -> y_j -> 4,
x_1=9, x_2=10, x_3=11,      y_j in {5,6,7}.          (5.1)
```

Every possible six-role end-hook path has the form in (5.1).  Although its
two outer hook equalities have the shape (4.2), the internal relation

```text
tau(8)=0                                              (5.2)
```

is exactly the forbidden equality `tau_Q(u_3)=u_1` in (4.3).  The right
five-window already has the early hook `(0,x_i,8)`, so its rooted four-face
is killed.  It is inherited, not primitive `H_sus`.  Reversal gives the
same conclusion on the S side.  Thus the primitive counts are `0/0`, and
the fence theorem creates no false D4 packet.  This is why root, contact,
and translate labels cannot be dropped even when the six arrows themselves
form a perfect path.

### 5.2 `A5_zigzag`: two literal paired fences

The exact mesh has the two clean fences

```text
F_1: 1 -> 0 -> 11 -> 12 -> 6 -> 7,
F_2: 3 -> 4 -> 13 -> 12 -> 8 -> 7.                  (5.3)
```

For `F_1`, the Q and S primitive supports and their common face are

```text
D_Q={0,11,12,6,7},       roles_Q=(0,11,12,6,7),
D_S={1,0,11,12,6},       roles_S=(6,12,11,0,1),
G_1={0,11,12,6}.                                    (5.4)
```

The two actual edges are

```text
{0,11,12} -> G_1,       {6,12,11} -> G_1.           (5.5)
```

For `F_2` they are

```text
D_Q={4,13,12,8,7},       roles_Q=(4,13,12,8,7),
D_S={3,4,13,12,8},       roles_S=(8,12,13,4,3),
G_2={4,13,12,8},

{4,13,12} -> G_2,       {8,12,13} -> G_2.           (5.6)
```

The complete factor restriction on each of the four five-windows is the
chain (1.2), with curvature `2/3`.  These are exactly the two Q and two S
primitive suspended-hook occurrences in this control.  Applying (4.8) to
`F_1,F_2` closes the complete primitive `+1/2` sector by four actual Hasse
edges.

### 5.3 `poset_n5_a`: the opposite continuation hits a projective wall

On the S side, the exact mesh has two clean primitive packets

```text
D_1={0,1,3,8,13},       roles_S=(8,0,13,1,3),
D_2={0,2,3,8,13},       roles_S=(8,0,13,2,3).        (5.7)
```

Their families are respectively

```text
empty < 8 < 80 < 80-13 < 80-13-1,
empty < 8 < 80 < 80-13 < 80-13-2,                   (5.8)
```

so both carry the clean `+1/2` atom.  In Q orientation their left windows
are

```text
3 -> 1 -> 13 -> 0 -> 8,
3 -> 2 -> 13 -> 0 -> 8.                             (5.9)
```

The forced next arrow is `8->12`, with `tau_Q(12)=0`.  The prospective
opposite windows are therefore

```text
1 -> 13 -> 0 -> 8 -> 12,
2 -> 13 -> 0 -> 8 -> 12.                            (5.10)
```

But `0` is Q-projective, so each window in (5.10) contains the two
projective markers `{1,0}` or `{2,0}`.  It is a projective-wall/root-pair
packet, not primitive `H_sus`.  The common terminal faces are

```text
G_1={0,1,8,13},       G_2={0,2,8,13}.               (5.11)
```

The small exact path/factor check on the committed mesh gives zero Q-side
and two S-side primitive `H_sus` occurrences.  After the actual reductions
(1.5), the primitive sector of `Q-S` therefore leaves

```text
-(1/2)([G_1]+[G_2]).                                 (5.12)
```

Equation (5.12) is not an OP defect by itself: other projective-wall and
root-pair currents remain on these faces.  It is a decisive no-go for
closing primitive `H_sus` only by pairing primitive atoms or by forgetting
the internal marker.  The first missing local table is the incidence of
the terminal face (5.11) with the two-marker continuation (5.10).

## 6. Scope and adversarial audit

- The theorem concerns the clean primitive `+1/2` packet, not every abstract
  local `H_sus` morphology with an extra reverse/fixed/return contact.  In a
  non-strict occurrence, compute the actual factor family and colors before
  applying (1.5).
- Equation (1.5) is absolute.  The coefficient-zero terminal vertex is
  retained, exactly as required by the affine maximal-endpoint correction.
- Equation (4.8) uses two actual Hasse edges meeting at one literal bi-good
  base.  It does not orient a formal root-choice triangle or introduce a
  support-exchange edge.
- The paired theorem cancels only the established `+1/2` excess.  The
  incoming `+1/6` seat belongs to the already separate endpoint transport;
  the full support curvature `2/3` is not silently paired as one token.
- D4 shows that arrow-path shape without the early/late translate labels is
  insufficient.  `poset_n5_a` shows that even a genuine primitive endpoint
  need not continue to another primitive endpoint: an intervening marker
  changes the owner and factor family.
- Cardinality five enters both the weight `1/2` and the two-coordinate
  principal chain.  The Hasse algebra is formal for any weight, but no
  all-corank conservation law follows.
- The result does not close unmatched marker/contact/fold/return terminal
  faces, global support ownership, universal corank five, or full OP.

## Proposed ledger changes

- Record the actual primitive suspended-hook reduction
  `Omega_H=-(1/2)partial[Psq->Psqa]+(1/2)[Psqa]` and the augmentation no-go
  inside one five-support.
- Add the clean two-ended fence theorem (4.8): paired Q/S primitive atoms
  sharing their maximal bi-good face cancel by actual Hasse edges.
- Record the exact controls: D4 has only early-hook false fences;
  `A5_zigzag` has two paired fences closing its whole primitive sector;
  `poset_n5_a` has two unpaired S atoms whose opposite continuation hits a
  second projective marker.
- Replace the undifferentiated primitive-`H_sus` gate by terminal-face
  ownership at marker/contact/fold/return endpoints, beginning with the
  two-marker continuation (5.10).  Keep the global occurrence assembly and
  universal corank five open.
