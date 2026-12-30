Date: 2026-07-14T17:19:15+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: projective-wall side atom; endpoint reduced-basis transgression

# Independent audit and reduced-Hasse form of the two-satellite exit packet

## 1. Verdict

The projective-translate hereditary-`D4` packet in
`2026-07-14-171147-codex-exterior-wall-two-satellite-exit-packet.md`
is correct, including its directedness warning.  The support

```text
E={c_P,c_R,d,t,q}={5,6,8,3,0}
```

on the opposite factor side has the complete family

```text
empty;
c_P,c_R;
c_Pc_R,c_Pd,c_Rd;
c_Pc_Rd                                             (1.1)
```

and localized current

```text
Pi_exit=
 -1/6[c_P]-1/6[c_R]+1/6[c_Pc_R]
 +1/6[c_Pd]+1/6[c_Rd],

epsilon(Pi_exit)=+1/6.                              (1.2)
```

This is a decorated two-satellite terminal packet, not a primitive
`H_sus` packet and not merely a scalar match.  It retains both selected
root rails and is invariant under their swap.

There is one additional simplification.  Inside the actual Hasse graph of
(1.1), four of the five terms in (1.2) have a canonical primitive.  Modulo
that primitive, the entire proposed cross-support cancellation is exactly
the difference between the source wall base `qa` and the terminal lower
root intersection `c_Pc_R`.  Thus the still-missing sigma incidence is
smaller than the full five-term current, but it remains genuinely
cross-support.

## 2. A checkable arrow-level sufficient criterion

Work in a valuation-one actual AR quiver and start on the Q side with the
clean projective wall

```text
P,R,t -> q -> a -> d,
tau(a)=t,       tau(d)=q,
P,R,q,t projective,       t notin {P,R}.             (2.1)
```

For `X=P,R`, assume the selected satellite rail has the actual form

```text
X -> q -> u_X -> d -> c_X,
tau(u_X)=X,       tau(c_X)=u_X,                      (2.2)
```

and that `c_P,c_R` are distinct Q-injectives.  On the opposite factor side
assume the restriction to

```text
E={c_P,c_R,d,t,q}                                   (2.3)
```

has exactly the following marker and predecessor data:

```text
projective markers:       c_P,c_R;
theta_E(d)=c_P+c_R;
theta_E(q)=0;
theta_E(t)=q.                                       (2.4)
```

Also require `tau_op(t)=a` to lie outside `E`; an internal translate of
`q` is harmless because `theta_E(q)=0`.  Conditions (2.4) are a concrete
arrow-level sufficient form of the color hypotheses `(H1)--(H4)` in the
17:11 note.  They explicitly exclude an extra return or contact entering
`d,q,t` and exclude an additional opposite-side projective marker among
those three vertices.

The factor-ladder proof of (1.1) is immediate but useful for the audit.

- A subset containing `q` is bad because its `q` word is `q,0`.
- If it contains `t` but not `q`, then `t` has no internal predecessor.  If
  it contains both, its word is `t,q,0`.  Thus no good set contains `q` or
  `t`.
- On `{c_P,c_R,d}`, the two `c` vertices are projective markers.  The vertex
  `d` reaches a marker in its first layer exactly when at least one of them
  is present.

These three statements give precisely (1.1), including direct-sum-safe
factor closure.  The only nonzero curvature cells are

```text
c_P,c_R:             N_(1,2), weight -1/6 each;
c_Pc_R,c_Pd,c_Rd:    N_(2,1), weight +1/6 each,       (2.5)
```

which proves (1.2) without a computational inference.  This criterion is
support-uniform as a local factor statement; the coefficient values in
(2.5) and the five-role support are corank-five data.

In the projective-`t` row, the Q restriction to the same support has only

```text
empty;q,t;qt,                                        (2.6)
```

and hence curvature zero.  Therefore `Pi_exit` is an actual opposite-side
packet, but its sign in a global `Q-S` occurrence assembly is not supplied
merely by comparing the scalar values of (1.1) and (2.6).

## 3. Independent hereditary-`D4` check and the orientation trap

For `D4_star`, use

```text
(P,R,q,a,d,t)=(1,2,0,11,8,3),

1 -> 0 -> 9  -> 8 -> 5,
2 -> 0 -> 10 -> 8 -> 6,                              (3.1)

tau(9)=1, tau(5)=9,
tau(10)=2, tau(6)=10,
tau(11)=3, tau(8)=0.                                 (3.2)
```

Thus `c_P=5,c_R=6` are the two selected Q-injective exits.  After duality,
the induced support `E={5,6,8,3,0}` has projective markers `5,6` and arrows

```text
5,6 -> 8,       0 -> 3.                             (3.3)
```

Its predecessor and translate data are exactly (2.4), so (1.1) follows.
The nonzero cells are

```text
-1/6[5]-1/6[6]+1/6[56]+1/6[58]+1/6[68]=+1/6.       (3.4)
```

The apparently natural support

```text
{1,2,0,7,8}                                         (3.5)
```

instead starts from the already shifted S nonwall row
`(P,R,q,a,d,t)=(5,6,8,11,0,7)` and then follows the wrong orientation.
Its Q family is

```text
empty;0,1,2;01,02,12;012,
```

whose three `-1/6` singleton cells and three `+1/6` pair cells sum to zero.
Its S family is `empty;7;78` and also has curvature zero.  This does not
test the directed packet (3.1)--(3.4).

For completeness, the three supports

```text
F_i={i,0,7,8,11},       i=1,2,3,                    (3.6)
```

do have the reported Q family

```text
empty;i,0;i0,0-11;i0-11                             (3.7)
```

and current

```text
-1/6[0]+1/6[i0]+1/6[0,11]=+1/6.                    (3.8)
```

They are not primitive `H_sus`: each has two projective markers `i,0`,
whereas the primitive suspended-hook theorem has a unique projective root.
They also retain only one satellite label and occur for the own rail
`i=3` as well as the two selected rails.  No root-swap-equivariant claimant
selects one `F_i`, and their literal intersections do not contain the
two-root owner.  Consequently (3.8) is an unrelated one-arm scalar match
unless a new cross-support incidence is proved.

## 4. Canonical Hasse reduction of the exit packet

The family (1.1) contains the two actual covers

```text
c_P -> c_Pd,       c_R -> c_Rd.                     (4.1)
```

Define the root-swap-invariant rational Hasse chain

```text
J_exit=1/6([c_P->c_Pd]+[c_R->c_Rd]).                (4.2)
```

With `partial[x->y]=[y]-[x]`, one has

```text
partial J_exit
 =-1/6[c_P]-1/6[c_R]+1/6[c_Pd]+1/6[c_Rd].          (4.3)
```

Therefore

```text
Pi_exit=partial J_exit+1/6[c_Pc_R].                 (4.4)
```

Combining (4.4) with the source exterior wall cell

```text
Xi_ext=-1/6[qa]                                     (4.5)
```

gives the exact reduced form

```text
Xi_ext+Pi_exit
 =partial J_exit+1/6([c_Pc_R]-[qa]).                (4.6)
```

Thus, in this clean synchronous sector, constructing a cross-support chain
with boundary `Xi_ext+Pi_exit` is equivalent, modulo the already actual
Hasse chain (4.2), to constructing a decorated sigma chain `K` with

```text
partial K=1/6([c_Pc_R]-[qa]).                       (4.7)
```

The source of (4.7) carries the selected roots `P,R` as available labels
and the exterior translate `t`; its target carries the corresponding
injective exits `c_P,c_R` and has `d` available.  Equation (4.7) is not an
ordinary Hasse edge: its endpoints lie in different supports.  Neither the
literal chart-Cech theorem nor the existing strict occurrence cube supplies
it at a wall.  Freely declaring `K` would repeat the formal-boundary error.

This is the precise remaining incidence obstruction for the in-phase
projective-`t` packet.  It is strictly smaller than matching all five terms
of (1.2), and it preserves the two-root owner rather than choosing one of
the supports (3.6).

## 5. Scope and failure modes

The exact packet and reduction require more than `t` being projective.
They can fail if either selected rail lacks its two-step inverse translate,
if one exit is noninjective, if the exits occur in different phases, if
`q,d`, or `t` becomes an opposite-side projective marker, or if an extra
contact changes (2.4).  A projective-injective `t` is one instance of the
marker failure.  Folds and collisions also require a separate owner and
sign audit.

Even when (2.4) holds, (4.6) proves only a local reduction.  It does not
prove that the sigma occurrence complex contains (4.7), that overlapping
exit packets are owned once, or that the resulting local boundaries
assemble to the global five-support coefficient.  Universal corank five
and full OP remain open.

## Proposed ledger changes

- Treat `2026-07-14-171147-codex-exterior-wall-two-satellite-exit-packet.md`
  as independently audited in its projective-`t` hereditary-`D4` scope.
- Add the concrete predecessor criterion (2.4) as a sufficient local form
  of its endpoint color hypotheses.
- Record the canonical actual-Hasse reduction (4.2)--(4.6).  The remaining
  synchronous cross-support gate is the decorated bridge
  `qa -> c_Pc_R`, not the internal five-term arithmetic of `Pi_exit`.
- Keep the wrong-orientation support (3.5) and the one-satellite supports
  (3.6) excluded from the two-root sigma claimant without a new incidence
  theorem.
