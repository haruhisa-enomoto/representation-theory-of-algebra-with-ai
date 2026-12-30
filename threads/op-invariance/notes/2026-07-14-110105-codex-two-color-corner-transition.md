Date: 2026-07-14T11:01:05+09:00
Agent: codex
Type: synthesis
Campaign: universal corank five
Strand: boundary-moment current
Related strands: reachable-core current; occurrence-current conservation

# The two-color corner transition: spectators, ladder deaths, and repairs

## 1. Why the corner current needs one more color

The corner curvature in
`2026-07-14-105754-codex-spectator-subtracted-corner-curvature.md` uses the
unavailable set `U_G(D)` of the good-deletion antimatroid.  The concurrent
two-stage theorem
`2026-07-14-104733-codex-reachable-core-two-stage-fibers.md` shows that this
set has two representation-theoretically different parts.  Keeping their
colors produces an exact triangular transition law and places the suspended
births relative to persistence and repair.

Let `R` be the rooted deleted-set antimatroid and `G subset R` the good
deleted-set antimatroid.  For `D in G`, define

```text
S(D)=U_R(D)
    ={y notin D : D+y is not rooted},

L(D)=U_G(D)-U_R(D)
    ={y notin D : D+y is rooted and killed}.            (1.1)
```

Then

```text
U_G(D)=S(D) disjoint_union L(D).                        (1.2)
```

The `S` color is an inaccessible spectator relative to the projective wall;
the `L` color is an occurrence-labelled dying ladder on a rooted support.
This is the local version of the two losses in the two-stage fiber theorem.

## 2. Exact transition table along a good edge

Let `D -> D+x` be a good feasible edge.  Rooted and good availability are
both monotone:

```text
U_R(D+x) subset U_R(D),
U_G(D+x) subset U_G(D).                                 (2.1)
```

The first inclusion follows because `R` is union-closed, and the second
because `G` is union-closed.  Therefore every `y in U_G(D)` has one of the
following transitions:

```text
S -> S: still inaccessible;
S -> L: becomes reachable, but its distinguished ladder dies;
S -> A: becomes good/available;
L -> L: rooted ladder death persists;
L -> A: rooted ladder death is repaired.                (2.2)
```

There is no `L -> S`.  If `D+y` and `D+x` are rooted, their union
`D+x+y` is rooted.

The two activation hyperedges read

```text
C_R(D,x)=U_R(D)-U_R(D+x)
          =(S->L) disjoint_union (S->A),

C_G(D,x)=U_G(D)-U_G(D+x)
          =(S->A) disjoint_union (L->A).                (2.3)
```

Thus their intersection is the immediate access-and-closure channel `S->A`;
their difference separates birth of a rooted death (`S->L`) from repair of
an existing rooted death (`L->A`).

## 3. Refinement of persistence and activation corners

For a corner `(D,x,T)` of the preceding note, the `I` sector is

```text
T subset U_G(D+x).                                     (3.1)
```

It consists of the transitions `S->S`, `S->L`, and `L->L`.  Hence
“death-persistence” is the correct aggregate name, but it contains two
different phenomena:

1. an old failure remains (`S->S` or `L->L`); or
2. an inaccessible spectator enters the rooted core as a new ladder death
   (`S->L`).

The `J` sector consists of `S->A` and `L->A`; at least one selected failure
becomes good.  Its pair charge must retain the old `S/L` color as well as
the coactivation contact.

For a marked pair, for example, the uncolored charge

```text
b_after c+binom(c,2)                                   (3.2)
```

splits into residual/activated pairs of colors

```text
(S,S), (S,L), (L,S), (L,L)
```

together with coactivated pairs among `S->A` and `L->A`.  The occurrence
cube transports these colored pairs in its interior; forgetting the color
identifies root access with ladder repair and destroys the endpoint
dictionary.

## 4. Placement of the hook and fixed-strip residues

The transition table reconciles the corner curvature with the boundary list
in
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`.

- Hook-preserving extension and hook-to-middle-feeder corridor persistence
  are `L->L` channels.
- A lifted endpoint or `T/F` repair is an `L->A` channel.
- A root feeder which first makes an old spectator reachable but killed is
  an `S->L` channel.  This is the natural corner location for a suspended
  endpoint birth.  In particular, the primitive `F_sus` term belongs to the
  persistence side of the corner split, not to the activation/repair side;
  its fixed ladder is new after the access transition.
- Immediate access with no residual death is `S->A`.

Accordingly, the fixed-strip equation

```text
Phi_F^pers+Phi_F^repair+Phi_F^sus=0                    (4.1)
```

is literally a balance between `L->L`, `L->A`, and `S->L` endpoint charges.
The same three-way structure occurs in the nonfixed hook/corridor package,
with `H_sus` on the visible-hook birth face.  This explains the nonzero
`+10/-10`, `+6/-6`, and `+17/-17` persistence/activation compensations in
the corner first-contact battery: separate invariance would forbid the
birth/repair flow required by (2.2).

## 5. Refined remaining gate and strength audit

The corner-to-occurrence allocation gate should therefore be sharpened to

```text
(basis D, available x, dying start y,
 old color S/L, new color S/L/A,
 hook/F/T/corridor occurrence provenance).             (5.1)
```

The triangular transition theorem (2.2) is support-uniform and proved.  It
is not an equality between Q and S and is strictly weaker than corank five.
The missing assertions remain the componentwise nonfixed boundary identity
and the fixed-strip equation (4.1), now with a complete color dictionary.

No coefficient equality is promoted, and no full-OP escalation is
triggered.  Universal corank five remains open.

## Proposed ledger changes

- Add the support-uniform two-color transition theorem (1.1)--(2.3): along a
  good edge, unavailable additions have exactly the five transitions in
  (2.2), with no `L->S` channel.
- Refine the corner allocation gate to retain old/new reachable-versus-ladder
  colors; record `S->L` as the birth channel and `L->A` as genuine ladder
  repair.
- Interpret the isolated fixed-strip residue as the local balance
  `L->L + L->A + S->L`, placing `F_sus` in the persistence/birth sector.
- Keep universal corank five open.
