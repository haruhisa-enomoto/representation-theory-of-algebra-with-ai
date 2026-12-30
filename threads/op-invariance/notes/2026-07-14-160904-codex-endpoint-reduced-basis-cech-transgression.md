Date: 2026-07-14T16:09:04+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The endpoint reduced-basis Cech transgression lands on the actual weighted seat

## 1. Outcome

The static strict-endpoint gap between the killed-face support-Cech
resolution and the weighted seat has a canonical local solution.

The ordinary canonical-basis collapse from
`2026-07-14-153130-codex-global-claimant-cech-current-and-contact-commutator.md`
lands at the good vertex `T`.  The missing operation is to subtract the
constant base `B` and retain the unique actual Hasse path from `B` to that
vertex.  On the strict endpoint this gives the **reduced-basis
transgression**

```text
H_d(X)=0             if d is absent from X,
H_d(X)=[B->T]        if d is present in X.            (1.1)
```

Applied to the alternating current of the three actual killed faces,
`H_d` gives the actual edge `B->T` exactly once.  The source and target
support intersections also recover its full spectator decoration

```text
w:L->L,       b:S->L,                                (1.2)
```

so the established corner valuation gives its exact coefficient

```text
1/3-1/12-1/12=1/6.                                  (1.3)
```

No edge or wall generator is freely adjoined.

This proves the desired map at the level of the static endpoint Euler
current and makes it natural under every decorated endpoint-role bijection.
It is not yet a chain map for the global sigma/contact differential: at a
contact, the good base, available degree, or spectator colors can change,
and the commutator of (1.1) is precisely a relative seat current such as
the `+1/6` side atom from the fifth wave.

## 2. Exact endpoint data

Use the strict endpoint support

```text
D={p,a,w,d,b},       B={p,a},       T=B+d,
```

with restricted good family

```text
empty < {p} < B < T.                                 (2.1)
```

The three rooted killed four-faces are indexed by their omitted vertices:

```text
F_w=D-w=B+d+b,
F_d=D-d=B+w+b,
F_b=D-b=B+d+w.                                       (2.2)
```

For a nonempty subset `J` of `I={w,d,b}`, write

```text
X_J = intersection_(j in J) F_j = D-J.              (2.3)
```

The literal support-Cech Euler current is

```text
Z_F
 =sum_(empty != J subset I)(-1)^(|J|+1)[X_J]

 =[F_w]+[F_d]+[F_b]
  -[B+b]-[T]-[B+w]+[B].                              (2.4)
```

Its augmentation is the full hookless endpoint unit `H_0(D)`.

The canonical antimatroid basis on the relative cube is

```text
bas(X)=B       if d notin X,
bas(X)=T       if d in X.                            (2.5)
```

Consequently the unreduced alternating basis image is `T`: the constant
`B` contributes once because the coefficients in (2.4) sum to one.  This
is the obstruction identified in the 15:31 synthesis.

## 3. The canonical reduced-basis path

Let `e` denote the actual good Hasse edge

```text
e=[B->T].                                            (3.1)
```

The interval `[B,T]` contains exactly this edge.  Therefore the canonical
path from `B` to `bas(X)` is unambiguous and is precisely (1.1).  Equivalently,

```text
boundary H_d(X)=bas(X)-B.                            (3.2)
```

Thus `H_d` is the path-valued chain homotopy between the canonical-basis
map and the constant-base map on each relative support.  It uses an
existing Hasse edge and not a formal provenance generator.

Apply it termwise to (2.4).  The terms with `d in X_J` are exactly those
with `d notin J`.  The nonempty such label sets are

```text
J={w}, {b}, {w,b},
```

with Cech signs `+,+,-`.  Hence

```text
H_d(Z_F)=(1+1-1)e=e.                                 (3.3)
```

This is the exact endpoint transgression.  It also explains why applying
`bas` rather than `bas-B` landed at the terminal vertex: in the interval
chain group,

```text
bas(Z_F)=B+boundary H_d(Z_F)=B+(T-B)=T.              (3.4)
```

## 4. The spectator colors are contained in the Cech intersections

The full decorated edge is not inferred from its scalar image.  Its two
spectator transitions are read from four actual support intersections in
(2.4):

```text
source B+w =X_{d,b}:  L,
target T+w =X_b:      L,

source B+b =X_{w,d}:  S,
target T+b =X_w:      L.                             (4.1)
```

Therefore (3.3) canonically carries

```text
e=(B->T; w:L->L, b:S->L).                            (4.2)
```

The available coordinate `d` and the base `B` are themselves determined
by the restricted family (2.1); no preferred one of three symmetric face
labels is chosen externally.

The existing spectator-subtracted corner functional assigns (4.2) the
literal current

```text
+(1/3)[B,d,{w,b}]
 -(1/12)[B,d,{w}; spectator b]
 -(1/12)[B,d,{b}; spectator w],                      (4.3)
```

whose augmentation is `1/6`.  Combining (3.3)--(4.3) gives an exact map
from the static support-Cech Euler current to the genuine localized
corank-five seat, including both colors and its coefficient.

## 5. Naturality and the projective root swap

Let a decorated endpoint-role bijection carry

```text
(B,T,d,w,b) -> (B',T',d',w',b')
```

and preserve the restricted good family and the four color states in
(4.1).  It sends `bas-B` to `bas'-B'`, hence

```text
H_d(X_J) -> H_(d')(X'_(J))                           (5.1)
```

and carries (3.3)--(4.3) termwise.  Thus the reduced-basis transgression is
canonical under exactly the decorated incidence condition used by the
literal-chart Cech theorem.

In particular the established projective root swap sends

```text
({p,a}->{p,a,d}; w:L->L,b:S->L)
  ->
({q,a}->{q,a,w}; d:L->L,b:S->L),                    (5.2)
```

so the whole transgressed `1/6` seat, not just its scalar augmentation, is
transported.  Optional returns into the projective roots remain external
decorations, exactly as in the controlling root-swap correction.

## 6. Exact chain-level scope

There are three different statements.

1. Equation (3.2) is a genuine path-chain identity in the actual Hasse
   interval `[B,T]`.
2. Equation (3.3) is a genuine homomorphism of the static support-Cech
   Euler relation to that path chain, and (4.3) is the established corner
   weight functional.
3. A global sigma/contact chain map would additionally require

   ```text
   sigma H_d = H_(sigma d) sigma                           (6.1)
   ```

   across every contact, wall, fold, and root-status change.

Only the first two statements are proved here.  On a strict decorated
segment, any actual role bijection satisfying Section 5 makes (6.1)
automatic.  At a boundary, its commutator is supported where one of the
following changes:

```text
B or T ceases to be good;
the available degree of B changes;
the unique seat edge is born or dies;
an L/S spectator changes color;
the projective/root or return decoration changes.                   (6.2)
```

The first fifth-wave side atom is exactly of this form:

```text
B=Pq changes N_(2,1)->N_(2,2): -1/3,
T=Pqa is born as N_(3,1):       +1/2,
net commutator:                 +1/6.                (6.3)
```

Thus the endpoint support-to-seat gate no longer needs a new static
normalization.  Its remaining obstruction is the same finite relative
contact table already isolated by the occurrence-current campaign.

## 7. Strength and adversarial audit

- The subtraction of `B` is canonical: it is `bas(empty)` and the source
  of the unique good edge in (2.1).  It is not a scalar normalization
  chosen to force `1/6`.
- The edge `B->T` and all four supports in (4.1) are actual good-base or
  colored support cells.  No analogue of the freely declared affine
  `W_BZ` generator is introduced.
- The construction is a path-valued transgression of the Cech Euler
  current.  Calling it a full global chain map would still overstate (6.1).
- The path construction `bas-bas(empty)` is support-uniform whenever the
  basis interval has a canonical path.  The corner coefficient (4.3), the
  endpoint family, and the contact table are corank-five data, so this does
  not trigger full-OP escalation.
- Scalar local curvature and unmarked feasible-family types remain
  insufficient; the construction explicitly uses the base, edge, two
  colors, and role labels.

## Proposed ledger changes

- Replace the static endpoint support-Cech-to-seat gap by the canonical
  reduced-basis transgression (3.3), landing on the actual decorated Hasse
  edge and its established `1/6` corner current.
- Record naturality under decorated endpoint-role bijections, including the
  projective root swap.
- Keep the global sigma/contact commutator open; identify its first relative
  cell with the already isolated `+1/6` side atom rather than a missing
  static normalization.
