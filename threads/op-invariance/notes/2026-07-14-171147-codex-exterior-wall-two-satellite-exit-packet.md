Date: 2026-07-14T17:11:47+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: projective-wall side atom; endpoint reduced-basis transgression; double-wall Cech current

# The exterior projective-wall atom has an actual two-satellite exit packet, conditionally in both translate phases

## 1. Outcome

At the strict projective wall

```text
P,R,t -> q -> a -> d,
tau(a)=t,     tau(d)=q,
P,R,q projective,     t notin {P,R},                 (1.1)
```

the exterior-root residue is the actual cell

```text
Xi_ext=-1/6[qa; P:A,R:A,d:L].                        (1.2)
```

Follow the two **selected satellite rails** beginning with `P->q` and
`R->q`.  Suppose that, in the displayed phase, they have distinct
injective exits

```text
c_P=tau^(-2)(P),       c_R=tau^(-2)(R),              (1.3)
```

so that the rail segments have the form

```text
P -> q -> u_P -> d -> c_P,     tau(u_P)=P,
R -> q -> u_R -> d -> c_R,     tau(u_R)=R,            (1.4)
```

with `tau(c_P)=u_P`, `tau(c_R)=u_R`.  The notation in (1.3) refers to
the actual inverse-translate occurrences in (1.4), not to a freely chosen
root.  In the opposite AR quiver, `c_P,c_R` are projective roots and the
arrows `d->c_P,c_R` reverse to `c_P,c_R->d`.

There is then a sharp conditional endpoint theorem.  If, on the single
five-support

```text
E={c_P,c_R,d,t,q},                                   (1.5)
```

the two hook labels `q,t` remain unrooted spectators and `d` changes from
`S` to `A` after either exit root is adjoined, the complete opposite-side
good family is

```text
empty;
c_P,c_R;
c_Pc_R,c_Pd,c_Rd;
c_Pc_Rd.                                             (1.6)
```

Its actual localized current is

```text
Pi_exit=
 -1/6[c_P]-1/6[c_R]+1/6[c_Pc_R]
 +1/6[c_Pd]+1/6[c_Rd],

kappa_5(Pi_exit)=+1/6.                               (1.7)
```

Thus (1.7) is exactly the missing opposite augmentation of (1.2).  It is
also exactly two terminal seats plus the lower two-root nerve:

```text
seats:       +1/6[c_Pd]+1/6[c_Rd],
lower nerve: -1/6[c_P]-1/6[c_R]+1/6[c_Pc_R]=-1/6.   (1.8)
```

This packet occurs literally in hereditary `D4` when `t` is projective and
in `loop_two_exits` when `t` is nonprojective.  Projectivity of `t` is
therefore not the decisive condition.  The decisive local data are the
in-phase injective exits and the endpoint `S/A` colors.

The result does **not** yet declare

```text
Xi_ext+Pi_exit
```

to be the boundary of an actual cross-support occurrence cell.  Its shape
is the augmented double-wall entrance pattern, but no generator with all
side faces, cap labels, and a `partial^2=0` audit has yet been exhibited for
this wall.  The packet identifies the exact target current which that
incidence must carry.

## 2. What is forced by the mesh, and what is an endpoint hypothesis

The almost-split sequence ending in `a` forces

```text
t=tau(a) -> q -> a                                  (2.1)
```

whenever `q->a` is an irreducible wall arrow.  This is valid whether `t`
is projective or nonprojective.  It is the own hook-rail predecessor and
must not be identified with either selected foreign root `P,R` in the
exterior row.

For each `X in {P,R}`, (1.4) is the actual two-shift satellite segment.
When `c_X` is injective, duality gives

```text
c_X projective on the opposite side,     c_X -> d.  (2.2)
```

Equations (2.1)--(2.2) are mesh/duality data.  They do not by themselves
prove (1.6).  The exact additional endpoint hypotheses are:

```text
(H1) c_P,c_R are independent projective roots;

(H2) q and t have color S at every good base supported on
     {c_P,c_R,d}; in particular neither is reachable from the two roots;

(H3) d has color S at the empty base and color A after either c_P or c_R;
     it suffers no later factor-ladder death in this support;

(H4) the other exit root remains A after adjoining one exit root or d. (2.3)
```

Here `S` means unrooted spectator, `A` means an available good extension,
and there are no `L` colors in (1.6).  Under (2.3), a good set in (1.5)
cannot contain `q` or `t`; it can contain `d` exactly when it already
contains at least one of `c_P,c_R`.  This proves (1.6), not merely its
scalar value.

The full degree and color certificate is

| base | available extensions | fixed omitted colors | weight |
|---|---|---|---:|
| `empty` | `c_P,c_R` | `d,q,t:S` | `0` |
| `c_P` | `c_R,d` | `q,t:S` | `-1/6` |
| `c_R` | `c_P,d` | `q,t:S` | `-1/6` |
| `c_Pc_R` | `d` | `q,t:S` | `+1/6` |
| `c_Pd` | `c_R` | `q,t:S` | `+1/6` |
| `c_Rd` | `c_P` | `q,t:S` | `+1/6` |
| `c_Pc_Rd` | none | `q,t:S` | `0` |

The weights are precisely

```text
w_5(1,2)=-1/6,       w_5(2,1)=+1/6.                 (2.4)
```

Although the first three nonzero terms of (1.7) form a lower Cech nerve,
this is not the rejected formal triangle of root choices `{P,R,t}`.  Every
term in (1.7) is a good base inside the **one fixed support** (1.5), and
`c_P,c_R` are fixed by the two selected sigma rails.  No alternative
five-support is inserted and no sign is assigned by orienting a root-choice
triangle.

## 3. Projective-`t` certificate: hereditary `D4`

Use the valuation-one hereditary `D4` mesh with relevant Q-side roles

```text
(P,R,q,a,d,t)=(1,2,0,11,8,3).                       (3.1)
```

The projectives are `0,1,2,3`, the injectives are `4,5,6,7`, and the
relevant translates are

```text
tau(11)=3,        tau(8)=0,
tau(9)=1,         tau(5)=9,
tau(10)=2,        tau(6)=10.                         (3.2)
```

Thus `t=3` is projective, and the two selected satellite rails are

```text
1 -> 0 -> 9  -> 8 -> 5,
2 -> 0 -> 10 -> 8 -> 6.                             (3.3)
```

Their distinct injective exits are

```text
c_P=5=tau^(-2)(1),       c_R=6=tau^(-2)(2).         (3.4)
```

The source support

```text
{1,2,0,11,8}
```

has the strict wall base `qa={0,11}` with colors

```text
1:A,       2:A,       8:L,                           (3.5)
```

and hence the exterior cell `-1/6[0,11]`.

On the opposite side take exactly

```text
E_D4={5,6,8,3,0}.                                    (3.6)
```

Duality makes `5,6` projective.  The internal opposite arrows include

```text
5,6 -> 8,       0 -> 3,                              (3.7)
```

and there is no path from roots `5,6` to `0` or `3`.  The relevant
opposite translates, obtained from inverse Q translates, are

```text
tau_S(0)=8,       tau_S(8)=4 outside E_D4,
tau_S(3)=11 outside E_D4;                            (3.8)
```

`5,6` are S-projective.  In particular `q=0,t=3` remain `S`, while `d=8`
is `A` after either root.  The exact Horn/factor-ladder restriction is

```text
empty; 5,6; 56,58,68; 568,                           (3.9)
```

so (1.7) gives `+1/6` literally.  This is the projective-`t`
exit-at-infinity packet.  The original `t` is not used as a third root;
after reversal it is an injective, unrooted spectator in this support.

There is an important orientation check.  The shifted S-side roles

```text
(q,a,d,P,R,t)=(8,11,0,5,6,7)
```

describe the nonwall row after the first transport; `q=8` is not the
projective wall vertex of (3.1).  Reversing those labels naively gives the
Q-support `{1,2,0,7,8}`, whose local curvature is `0`, not (1.7).  This
does not contradict (3.6): the exit construction is directed from the
projective-`q` wall and uses the exits of its selected rails.

The three Q-supports

```text
F_i={i,0,7,8,11},       i=1,2,3,                     (3.10)
```

each have curvature `+1/6`, with complete active family

```text
empty; i,0; i0,0-11; i0-11.                         (3.11)
```

They are two-root one-arm/lollipop packets, not clean `H_sus`: they have
the lower `-1/6` cell at `0` and two `+1/6` seats, whereas the strict
`H_sus` family is a four-set chain of total `2/3`.  More importantly,
(3.10) retains only one candidate satellite label and admits three choices.
No established claimant map selects one of them for the two-root exterior
cell.  Their matching scalar is therefore not used.

## 4. Nonprojective-`t` certificate: `loop_two_exits`

The valuation-one relevant part of the exact `loop_two_exits` Q mesh has

```text
projectives: 0,1,2,       injectives: 3,4,5,

(P,R,q,a,d,t)=(1,2,0,10,7,6),                       (4.1)

tau(10)=6,       tau(7)=0,       tau(6)=7,
tau(8)=1,        tau(4)=8,
tau(9)=2,        tau(5)=9,
tau(3)=10.                                             (4.2)
```

The almost-split middle terms and the radical of `q=0` are

```text
mid(6)={4,5,3},      mid(7)={8,10,9},
mid(10)={0},         rad(q)={2,1,6}.                 (4.3)
```

Consequently the displayed arrows include

```text
P,R,t -> q,
q -> 8,10,9 -> d,
d -> 4,5,3 -> t.                                    (4.4)
```

Here `t=6` is genuinely nonprojective and `tau(t)=d`.  The selected
satellite rails have exits

```text
c_P=4=tau^(-2)(1),       c_R=5=tau^(-2)(2),         (4.5)
```

while the own rail has the distinct injective exit

```text
c_t=3,       tau^2(c_t)=t.                           (4.6)
```

The source support `{1,2,0,10,7}` has the same strict wall family and the
same exterior cell (1.2).  On the opposite side, the one support

```text
E_loop={4,5,7,6,0}                                   (4.7)
```

has internal arrows

```text
q -> t -> c_P,c_R -> d.                              (4.8)
```

The arrows in (4.8) point **into** the projective roots before leaving them
towards `d`; they do not make `q,t` root-reachable.  The exact opposite
translate relations are

```text
tau_S(q)=d,       tau_S(d)=t,       tau_S(t)=a
                                                  (a outside E_loop), (4.9)
```

and `c_P,c_R` are projective.  Thus `q,t:S` throughout and `d:A` after
either root.  The exact restricted family is

```text
empty; 4,5; 45,47,57; 457,                           (4.10)
```

again giving (1.7) and `+1/6`.

This example also gives a routing obstruction to a compulsory short-stem
repair.  Every arrow into `t=6` in Q comes from `3,4,5`, and their common
predecessor `d=7` is nonprojective.  There is no projective stem of length
at most two into `t`; a shortest displayed projective route is

```text
0 -> 8 -> 7 -> 4 -> 6                               (4.11)
```

of length four.  Hence a nonprojective `t` is structurally possible, and a
clean two-step `H_sus` partner is not forced.  The actual endpoint repair is
instead the two-satellite packet (4.10); its own exit `c_t=3` is excluded,
as required by the exterior-root label.

## 5. Early, late, and asynchronous satellite exits

For a selected root `X`, define its exit depth to be the least `j>=0` for
which the inverse translate `tau^(-j)(X)` exists and is injective.  The
packet above is the in-phase row

```text
exit depth(P)=exit depth(R)=2.                       (5.1)
```

There are three exact ways (5.1) can fail.

1. `tau^(-1)(X)` is absent or already injective.  The dual projective root
   occurs before the `d` layer.  If `u_X=tau^(-1)(X)` is injective, the
   reversed rail contains `d->u_X->q`, so the would-be root can change the
   color of `q`; hypotheses (H2)--(H3) need not survive.
2. `c_X=tau^(-2)(X)` exists but is noninjective.  Its opposite is not a
   projective root, so the singleton `c_X` and the lower root nerve in
   (1.7) are unavailable.  The rail must be followed further, using extra
   occurrence roles.
3. The two roots have different exit depths.  Then their projective exits
   do not lie on one common five-role phase with `d,t,q`.  Any common packet
   must cross a support/contact face or use a fold which changes the role
   count.

These are the precise asynchronous alternatives.  The previously proved
endpoint routing says that such a rail may encounter a root swap,
lollipop, lifted packet, suspended packet, or affine wall, and the
five-support morphology there is exhausted by direct roots, two-step
stems, and contacts.  It does **not** prove that the present exterior
current lands in one particular paired-zipper or affine-`D5` sector.  The
paired-zipper theorem explicitly leaves Q/S wall-fibre current and
direct-root/two-step multiplicities open.  No asynchronous closure is
claimed here.

The numerical identity

```text
5/6-2/3-1/6=0                                       (5.2)
```

does not supply that continuation.  On the literal sigma continuation of
the hook `t->q->a`, a putative stem `p->s->t` has

```text
s=tau(q),       p=tau(t).                            (5.3)
```

These are exactly the early and late translate equalities excluded by a
clean `H_sus` row.  A clean stem must therefore be a separately supplied
satellite and is not forced by the hook rail.  The common zero-weight
endpoint of the `5/6` and `2/3` principal currents must also be retained;
(5.2) is only an augmentation coincidence.

## 6. Relation to the occurrence cube and the double-wall current

The correct cube predicate keeps the two distinct satellite occurrences

```text
P->q,       R->q,       P != R,                      (6.1)
```

and their rail/cap labels.  It should not be rewritten as equality of the
two underlying contact targets: doing that would conflict with the
collision exclusion which distinguishes the chosen fifth-vertex
occurrences.  The strict root-pair Cech theorem transports the two charts,
their literal overlap, and lower nerve through the raw occurrence-cube
interior.  Equations (1.6)--(1.8) now identify the exact opposite endpoint
current when the two satellite exits occur in phase.

There is a striking exact comparison with the proved double-injective wall
identity:

```text
one entrance seat
 = two terminal seats + lower two-root nerve.         (6.2)
```

Indeed `-Xi_ext` has augmentation `+1/6`, and the right side is exactly
`Pi_exit` in (1.8).  Nevertheless the existing double-wall generator uses
a specific seven-vertex affine contact, two cap-labelled wall faces, and a
full ten-set common family with outgoing principal cells.  The present
audit has supplied only

```text
- the source wall cell Xi_ext;
- the two labelled satellite rails;
- the endpoint support E and all of its weighted/color cells.           (6.3)
```

It has not supplied an actual cross-support generator `W`, the complete
list and signs of its side faces, or a once-only ownership proof showing

```text
partial W=Xi_ext+Pi_exit,       partial^2 W=0.        (6.4)
```

The strict occurrence-cube theorem itself stops at root/wall endpoint
identification.  Defining `W` freely from (6.2) would repeat the forbidden
formal-boundary move.  Thus (1.7) is a real decorated endpoint packet and
the uniquely indicated target of the in-phase strip, but the cross-support
incidence and global assembly remain open.

## 7. Exact closed/open boundary

```text
CLOSED:
  the universal mesh incidence t->q at a projective-q exterior wall;
  the conditional endpoint theorem (H1)--(H4), including the complete
    seven-set family, every S/A color, and Pi_exit=+1/6;
  Pi_exit is one literal five-support packet, not a root-choice triangle;
  the exact projective-t D4 realization and all relevant tau relations;
  the exact nonprojective-t loop_two_exits realization and all relevant
    tau relations;
  nonprojective t and absence of a length-two projective stem are possible;
  the early/late/asynchronous exit trichotomy;
  the scalar H_sus continuation is not forced and is decoration-invalid;
  the shifted D4 +1/6 one-arm supports do not retain the two-root owner.

OPEN:
  whether (H1)--(H4), or a finite alternative packet list, is forced for
    every exterior projective wall;
  an actual occurrence generator and side-face/partial^2 audit connecting
    Xi_ext to Pi_exit;
  once-only ownership when exit packets overlap other wall/root charts;
  the asynchronous wall-fibre current when an exit is early, late, or the
    two exit depths differ;
  collision and higher-valuation variants;
  global occurrence-to-five-set assembly and universal corank five.
```

The main gain is that the missing `+1/6` is no longer merely a scalar
prediction: it is an actual, root-pair-labelled, color-complete support
packet in both translate phases.  The remaining gap has been narrowed to
the cross-support incidence which attaches the projective-wall cell to that
packet, and to its asynchronous replacements.

## Proposed ledger changes

- Record the conditional two-satellite exit theorem (1.3)--(2.4): under
  in-phase injective exits and the exact endpoint `S/A` hypotheses, the
  opposite support has family (1.6) and actual packet (1.7) of `+1/6`.
- Record the hereditary-`D4` projective-`t` certificate (3.1)--(3.9) and the
  `loop_two_exits` nonprojective-`t` certificate (4.1)--(4.10), including
  every relevant translate, projective/injective status, and spectator
  color.
- Record that projectivity of `t` is not the discriminator; synchronized
  satellite exits and endpoint colors are.  A nonprojective `t` need not
  admit any projective stem of length at most two.
- Record the precise early/late/asynchronous alternatives in Section 5,
  without routing them automatically into paired zipper or affine `D5`.
- Link `Pi_exit` to the augmented double-wall entrance pattern, but keep the
  actual cross-support generator, side-face/`partial^2` audit, and global
  ownership open.
