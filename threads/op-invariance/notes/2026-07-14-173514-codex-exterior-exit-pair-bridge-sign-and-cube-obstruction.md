Date: 2026-07-14T17:35:14+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: projective-wall side atom; endpoint reduced-basis transgression; degree-two occurrence cube

# The exterior exit packet reduces to one pair bridge, but its sign is not yet a global occurrence incidence

## 1. Verdict

The in-phase two-satellite packet from
`2026-07-14-171147-codex-exterior-wall-two-satellite-exit-packet.md`
has a sharper exact decomposition.  In its one endpoint support,

```text
Pi_exit = partial J_exit +(1/6)[c_P c_R],

J_exit=(1/6)([c_P->c_P d]+[c_R->c_R d]).             (1.1)
```

Every edge in `J_exit` is an actual good-base Hasse cover.  Hence the
only nonzero-augmentation gate is the decorated pair transport

```text
[q a; P,R:A,d:L]  --->  [c_P c_R; d:A,q,t:S].       (1.2)
```

There is a reversible bijection between the **fully rail-labelled
configurations** in (1.2).  It is once-only for a fixed wall configuration
and a selected unordered root pair, even when more direct roots feed `q`.
This is not yet a cancellation theorem for the OP coefficient.  The
required `+Pi_exit` sign is not its raw sign in `Q-S`; it is precisely the
alternating cross-support sign which the missing wall/claimant incidence
was meant to prove.  Moreover, the hypotheses (H1)--(H4) do not prevent
one unlabelled endpoint support cell from carrying several different wall
claims.

The existing degree-two occurrence cube does not supply an edge or cell
realizing (1.2).  Exact `D4` and `loop_two_exits` rail diagrams have
different terminal contact/cap faces under the same endpoint hypotheses.
In `D4` the simultaneous triple-contact component continues beyond `d` to
one further common injective contact, while in `loop_two_exits` it ends at
`d`.  A putative two-satellite rectangle also fails literally: its
upper-upper support still contains `a`, whereas the endpoint packet
contains `t`; adding the necessary `a/t` coordinate gives a three-cube,
and its mixed faces are not the previously closed matched-wall current.

Thus this note proves the Hasse reduction (1.1), a configuration bijection,
and a precise obstruction to obtaining the desired `W` from the existing
cube.  It does **not** prove an actual decorated cross-support cancellation
or construct `W`.

## 2. Exact endpoint reduction

Under (H1)--(H4), the endpoint family on

```text
E={c_P,c_R,d,t,q}
```

is

```text
empty;
c_P,c_R;
c_Pc_R,c_Pd,c_Rd;
c_Pc_Rd.
```

Its current is

```text
Pi_exit=
 -1/6[c_P]-1/6[c_R]+1/6[c_Pc_R]
 +1/6[c_Pd]+1/6[c_Rd].                              (2.1)
```

Taking the ordinary boundary of the two actual covers in (1.1) gives

```text
partial J_exit=
 -1/6[c_P]-1/6[c_R]+1/6[c_Pd]+1/6[c_Rd],            (2.2)
```

which proves (1.1).  Along each edge, `q,t` stay `S`; `d` changes
`A->included`, and the other exit root stays `A`.  At `c_Pc_R`, `d` is
the unique available extension and `q,t` remain `S`, so this is the actual
`N_(2,1)` pair of weight `+1/6`.  No formal edge has been adjoined.

Combining (1.1) with

```text
Xi_ext=-1/6[qa]
```

reduces the proposed boundary to

```text
Xi_ext+Pi_exit
 =partial J_exit +(1/6)([c_Pc_R]-[qa]).              (2.3)
```

Any genuine `W` is therefore equivalent, modulo the actual endpoint Hasse
chain, to a cross-support occurrence incidence carrying the two decorated
pairs in (1.2).

## 3. What the rail-labelled bijection proves

Retain the complete source datum

```text
(P,R,t -> q -> a -> d;
 P -> q -> u_P -> d -> c_P;
 R -> q -> u_R -> d -> c_R),                         (3.1)
```

including the two ordered satellite rail occurrences, the unordered
choice `{P,R}`, all projective/injective markers, and all terminal caps.
The endpoint claim retains the reversed rails and the roles

```text
({c_P,c_R};d,t,q).                                   (3.2)
```

The map (3.1) to (3.2) is injective.  In the original AR quiver,

```text
P=tau^2(c_P),       R=tau^2(c_R),
q=tau(d),           a=tau^(-1)(t).                   (3.3)
```

The last expression means the unique preimage which exists in the source
configuration.  Partial `tau` is injective, so all four reconstructions
are unique.  Conversely, an endpoint claim which includes the two full
rails already supplies (3.1).  Thus there is a bijection between source
wall configurations and endpoint **claims in its image**.

If `rho` direct roots feed the same wall, each unordered selected pair
gives its own exit pair.  Distinct source roots have distinct exits by
injectivity of `tau^2`; equality of endpoint supports with the same fixed
roles `d,t,q` therefore forces equality of the selected pair.  This closes
the ambient-`rho` multiplicity for one fixed decorated wall.

It does not prove once-only ownership after forgetting the wall label.
Hypotheses (H1)--(H4) constrain one chosen endpoint realization but do not
exclude a five-support from admitting a second decomposition with different
`d,t,q` or different cap provenance.  Full labels distinguish those as
occurrences, but the occurrence-to-five-support map would then send several
claims to the same actual coefficient cell.  An incidence/Cech ownership
theorem is still required to identify or alternate such copies.

In the two exact controls this extra ambiguity does not occur.  For the
displayed `D4` packet the only endpoint roots are `5,6` and the roles are
forced by `tau_S(0)=8`; for `loop_two_exits` the only endpoint roots are
`4,5` and the chain `tau_S(0)=7`, `tau_S(7)=6` forces the remaining roles.
This is an exact control fact, not a consequence of (H1)--(H4) alone.

## 4. The global sign is the missing incidence

The local source theorem compares a wall family with its transported
nonwall family and leaves

```text
kappa_Q(W)-kappa_S(N)=Xi_ext=-1/6.                   (4.1)
```

The endpoint theorem gives the intrinsic opposite-side packet

```text
kappa_S(E)=Pi_exit=+1/6.                             (4.2)
```

Consequently the desired local equation has the orientation

```text
kappa_Q(W)-kappa_S(N)+kappa_S(E)=0.                  (4.3)
```

But in the raw global defect `R_Q-R_S`, the endpoint support `E` occurs
with sign `-kappa_S(E)`, not `+kappa_S(E)`.  Equation (4.3) becomes a valid
component cancellation only if a proved occurrence/claimant differential
allocates `E` to this wall with the extra alternating sign.  The
rail-labelled bijection does not supply that sign.

Both exact controls display (4.3) numerically.  With the natural role
supports

```text
D_000={P,R,a,q,d},
D_110={c_P,c_R,a,q,d},
D_111={c_P,c_R,t,q,d},                               (4.4)
```

the values are

```text
                 kappa_Q(D_000)  kappa_S(D_110)  kappa_S(D_111)
D4_star                 5/6              1               1/6
loop_two_exits          5/6              1               1/6.       (4.5)
```

Thus `5/6-1+1/6=0`.  This certifies the target sign pattern but does not
derive it from the global `Q-S` support sum.  Promoting (4.5) to a component
theorem without the cross-support incidence would assume the open assembly
problem.

## 5. The strict occurrence cube has no pair-base edge

Use the occurrence-word convention

```text
v_(i+1)->v_i,       tau(v_i)=v_(i+2).
```

For the hereditary `D4` control, the own rail and two selected satellite
rails are

```text
H   =(4,7,8,11,0,3),
C_P =(4,5,8, 9,0,1),
C_R =(4,6,8,10,0,2).                                (5.1)
```

The simultaneous triple contacts occur at the three diagonal positions

```text
4,       d=8,       q=0.                             (5.2)
```

In particular the `q` and `d` contacts are not the two ends of the full
diagonal component.  After the selected injective exits `c_P=5,c_R=6`,
the cap arrows `5,6->4` meet the own rail once more.  The endpoint support
in Section 2 omits this additional vertex and cap face.

For `loop_two_exits`, the corresponding words are

```text
H   =(3,7,10,0,6),
C_P =(6,4, 7,8,0,1),
C_R =(6,5, 7,9,0,2).                                (5.3)
```

The relevant simultaneous diagonal has just

```text
q: (f,g,e)=(4,4,3),
d: (f,g,e)=(2,2,1),                                 (5.4)
```

and ends at the `d` contact.  Here the exit caps `4,5->6=t` have a common
internal target.  Thus the two actual controls satisfying (H1)--(H4) have
different side-cap boundaries: an extra exterior contact in `D4`, an
internal common cap in `loop_two_exits`.

The degree-two cube theorem only transports the shift-invariant predicate
of simultaneous occurrence contacts and gives face--edge--corner Stokes
sums.  It does not send the adjacent base `qa` at one contact to the
adjacent pair `c_Pc_R` at the next.  Equations (5.1)--(5.4) show that even
the underlying diagonal component is not uniformly bounded by those two
contacts under (H1)--(H4).  Therefore the existing cube cannot be cited as
the cross-support edge in (2.3).

## 6. The proposed two-satellite rectangle is not literal

Changing only the two satellite coordinates while retaining the own arm
`a` produces the rectangle of supports

```text
{P,R,a,q,d},
{c_P,R,a,q,d},
{P,c_R,a,q,d},
{c_P,c_R,a,q,d}.                                    (6.1)
```

Its upper-upper support is `D_110`, not the endpoint `D_111`.  Fixing `t`
instead makes the lower-lower support wrong.  Hence a literal support cube
needs a third coordinate `a<->t`.

The mixed side in (6.1) is not the strict matched-wall current.  In both
exact controls, for example on `{P,c_R,a,q,d}`, the relevant exact
restrictions are

```text
Q: empty; P,q; Pq,qa; Pqa,
S: empty; c_R; c_Rd; c_Rda.                          (6.2)
```

The nonzero Q-side current is

```text
-1/6[q]+1/6[Pq]+1/6[qa],                            (6.3)
```

while the S-side chain contributes `+1/6[c_Rd]`.  This is a zero-total
one-root square/chain transport.  It is not

```text
-1/6[qa]-1/3[Pq]+1/2[Pqa]=partial J_wall,            (6.4)
```

the matched two-root wall current.  Thus the two mixed faces cannot be
filled by simply citing `J_wall`.  A three-coordinate cross-support
bicomplex would need new, independently justified face maps, including the
cap alternatives in Section 5.  Freely orienting the eight distinct
supports as a cube would repeat the forbidden root-choice-Cech move.

## 7. Exact remaining gate

```text
PROVED:
  Pi_exit=partial J_exit+(1/6)[c_Pc_R] using actual Hasse edges;
  the full in-phase wall/rail configuration maps bijectively to its
    full rail-labelled endpoint claim;
  distinct selected root pairs at one fixed wall have distinct exit pairs;
  D4 and loop_two_exits each have once-only displayed endpoint claims;
  the existing occurrence cube supplies no qa-to-c_Pc_R base edge;
  H1--H4 allow different terminal contact/cap face sets;
  the literal two-satellite rectangle misses the a/t coordinate, and its
    mixed faces are not matched-wall currents.

OPEN:
  an actual cross-support occurrence incidence giving the plus sign in
    kappa_Q(W)-kappa_S(N)+kappa_S(E);
  once-only or Cech-resolved ownership across different wall configurations;
  a cap-complete finite cell list handling the D4 extra contact and the
    loop internal cap;
  partial^2=0 for that enlarged incidence;
  asynchronous exits and universal corank five.
```

The next theorem should therefore target the reduced pair bridge (2.3),
not the five-term packet.  It must add both an orientation theorem and a
cap-complete claimant law; the rail-labelled configuration bijection alone
does not provide either.

## Proposed ledger changes

- Replace the five-term in-phase cross-support gate by the exact reduction
  `Pi_exit=partial J_exit+(1/6)[c_Pc_R]`; only the decorated pair bridge
  `qa<->c_Pc_R` has nonzero augmentation.
- Record the reversible full-rail configuration map and its fixed-wall
  selected-pair uniqueness, but do not promote it to actual-cell ownership
  or coefficient cancellation.
- Add the sign warning: `+Pi_exit` is the desired claimant-incidence sign,
  not the raw sign of the S endpoint in `R_Q-R_S`.
- Record the exact D4/loop cap obstruction (5.1)--(5.4) and the failure of
  the proposed two-satellite rectangle/matched-wall-side identification.
