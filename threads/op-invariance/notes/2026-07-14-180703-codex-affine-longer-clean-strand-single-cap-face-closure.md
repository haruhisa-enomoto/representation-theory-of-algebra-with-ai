Date: 2026-07-14T18:07:03+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine wall current; factor-tau ladder death geometry; endpoint reduced-basis transgression

# Every longer clean affine strand closes on one terminal cap face

## 1. Outcome

Continue the nonprojective-`Q` affine packet and put

```text
t_(-3)=X,  t_(-2)=U,  t_(-1)=Y,  t_0=Q,
t_1=T=tau(Q),  t_2=V=tau(T).                        (1.1)
```

Assume `T,V` are nonprojective, so the case below begins at translate
depth three.  Continue by `t_(i+1)=tau(t_i)` through distinct roles, with
no extra contact, fold, collision, or W2 replication, and let

```text
p=t_m,       m>=3,                                  (1.2)
```

be the first projective on this clean continuation.  Then the returned
eight-cell residual does **not** pass through a sequence of coefficient-
bearing intermediate cap faces.  Reflection of the whole maximal delta
strand sends it directly to the single adjacent five-face

```text
F_m={A,p,u,q,y},
u=t_(m-2),  y=t_(m-3),  q=t_(m-4),                 (1.3)
```

with exterior cap predecessor `c=t_(m-1)` and complete induced data

```text
p,y -> u,       u -> q -> y,       c -> p,
tau(q)=y,       tau(y)=u,       tau(u)=c outside F_m,
projectives(F_m)={A,p}.                             (1.4)
```

For `m=3` one has `q=Y`, so the gamma return adds the internal arrow
`q->A`; for `m>=4`, `A` is isolated in `F_m`.  This distinction does not
change the factor family.  In every case `m>=3` the complete good family is

```text
empty;
A,p;
Ap,pu;
Apu,puq;
Apuq.                                               (1.5)
```

Its complete localized current is

```text
Omega_m=
 -1/6[p]+1/6[Ap]
 -1/6[pu]+1/2[Apu]+1/2[puq]+0[Apuq],

kappa_5(F_m)=5/6.                                   (1.6)
```

After the already actual terminal boundary `partial J_gamma` is removed,
maximal-strand reflection gives the literal cell map

```text
Z       -> p,
BZ      -> Ap,
ZU      -> pu,
BUZ     -> Apu,
ZUQ     -> puq,
BUZQ    -> Apuq.                                    (1.7)
```

The lower edge and the Boolean square map by actual Hasse covers, and the
zero-weight maximal vertex `BUZQ` maps directly to the zero-weight maximal
vertex `Apuq`.  Thus the longer clean sector has no absolute maximal-
endpoint charge.  Both maxima are retained.  This is unlike the depth-two
case `tau^2(Q)` projective, where the internal gamma feeder forces the
repair through `APQU->APQUY` and leaves the labelled absolute endpoint.

With raw sides retained, the scalar package is

```text
kappa_Q(P0)+kappa_Q(F_m)-kappa_S(R0)
 =1/6+5/6-1=0.                                      (1.8)
```

The fully maximal-strand-labelled occurrence pairing realizes the signs in
(1.8); it is not merely a scalar equality.  Once-only ownership after
forgetting the cap and strand provenance remains part of the global
claimant problem.

## 2. The complete maximal delta strand

The established affine translates before `Q` are exactly

```text
tau(X)=U,       tau(U)=Y,       tau(Y)=Q.            (2.1)
```

Write the initial returned strand as

```text
delta_0=Z->X,       delta_1=U->Z.                   (2.2)
```

Mesh incidence then gives, uniformly for every available index,

```text
delta_(2j+8)=t_j -> t_(j+1),
delta_(2j+9)=t_(j+2) -> t_j.                        (2.3)
```

Indeed the second arrow in (2.3) is the sigma translate of the first, and
the next first arrow is its sigma translate.  At the first projective
`p=t_m`, the last two arrows are

```text
delta_(2m+5)=p -> t_(m-2),
delta_(2m+6)=t_(m-1) -> p.                          (2.4)
```

The last arrow is the projective cap, so the maximal strand has final
index

```text
L=2m+6.                                             (2.5)
```

At the other end, `Z` is injective and `delta_0` is the established
injective-wall arrow.  Thus (2.2)--(2.5) are one maximal actual sigma
strand from the injective wall at `Z` to the projective wall at `p`.
Reflection is

```text
overline(delta_i) -> delta_(L-i).                   (2.6)
```

Applied to the five returned delta arrows and its cap, (2.6) gives

| terminal S datum | terminal Q datum |
|---|---|
| `X->Z=overline(delta_0)` | `c->p` |
| `Z->U=overline(delta_1)` | `p->u` |
| `Y->U=overline(delta_4)` | `y->u` |
| `U->Q=overline(delta_5)` | `u->q` |
| `Q->Y=overline(delta_6)` | `q->y` |

This is exactly (1.4), including the cap.  No direct projective predecessor
of `Q` is chosen.  The owner is forced to be the first projective on the
same delta orbit.

The gamma strand remains

```text
gamma_0=B->X,
gamma_1=U->B,
gamma_2=A->U,
gamma_3=Y->A,                                       (2.7)
```

with reflection `overline(gamma_i)->gamma_(3-i)`.  It supplies the
projective marker `A` and its maximal cap provenance.  For `m=3`, the
arrow `Y->A` belongs to `F_m`; for `m>=4`, both gamma arrows adjacent to
`A` leave the five-face.  In particular the feeder `A->U` which produced
the depth-two top repair is never internal when `m>=3`.

If the forward tau orbit never reaches a projective, finiteness forces a
role repetition.  That is a periodic/collision sector rather than the
clean distinct continuation treated here; it is not silently declared to
have a cap.

## 3. Independent factor-ladder proof of the terminal family

Use the names in (1.3)--(1.4).  Every nonempty good subset must be reached
from one of the two projective roots `A,p`.

- The `p` component has the rooted prefixes

  ```text
  p < pu < puq.                                      (3.1)
  ```

  At `q`, the factor ladder is

  ```text
  q, u, (p+y-tau(q))_+=p,                           (3.2)
  ```

  so it reaches `p` when `y` is absent.
- No good subset contains `y`.  Without `q`, its first ladder layer is
  zero.  With `q`, its ladder begins

  ```text
  y, q, (u-tau(y))_+=0.                             (3.3)
  ```

- The root `A` may be adjoined independently to every set in (3.1).  At
  `m=3`, the extra arrow `q=Y->A` enters a vertex which is already
  projective; it does not change (3.2)--(3.3) or make `y` good.

This proves the exhaustion (1.5).  Its complete availability and weight
table is

| base | available roles | `y` color | localized weight |
|---|---|---|---:|
| `empty` | `A,p` | — | `0` |
| `A` | `p` | — | `0` |
| `p` | `A,u` | `S` | `-1/6` |
| `Ap` | `u` | `S` | `+1/6` |
| `pu` | `A,q` | `S` | `-1/6` |
| `Apu` | `q` | `S` | `+1/2` |
| `puq` | `A` | `L` | `+1/2` |
| `Apuq` | none | `L` | `0` |

The sum is (1.6).  In particular `Apuq` is a genuine maximal Hasse vertex:
adjoining the fifth role `y` triggers (3.3).  Its zero localized weight is
not being used as a deletion.

## 4. Exact returned-current map, colors, and zero top

On the terminal support `R0={B,Z,U,Y,Q}`, retain the established current

```text
Omega_8=
 -1/6[B]-1/6[Z]+1/6[BZ]
 -1/3[BU]-1/6[ZU]
 +1/2[BUZ]+1/2[BUQ]+1/2[ZUQ].                       (4.1)
```

The actual terminal chain

```text
J_gamma=1/6[B->BU]+1/2[BU->BUQ]                    (4.2)
```

has boundary

```text
partial J_gamma=-1/6[B]-1/3[BU]+1/2[BUQ].           (4.3)
```

Therefore

```text
Theta_Z=Omega_8-partial J_gamma
 =-1/6[Z]+1/6[BZ]
  -1/6[ZU]+1/2[BUZ]+1/2[ZUQ]+0[BUZQ].              (4.4)
```

The map (1.7) sends (4.4) term by term to (1.6).  On actual covers it is

```text
[Z->BZ]       -> [p->Ap],

ZU -> BUZ          pu -> Apu
 |      |            |      |
 v      v            v      v
ZUQ->BUZQ          puq->Apuq.                       (4.5)
```

The square two-cell maps to the square two-cell.  No top edge is added:
the source top `BUZQ` maps directly to the target top `Apuq`.

All available-role degrees, spectator colors, and coefficients agree:

| terminal base | target base | terminal/target available roles | `Y/y` color | coefficient |
|---|---|---|---|---:|
| `Z` | `p` | `B,U` / `A,u` | `S/S` | `-1/6` |
| `BZ` | `Ap` | `U` / `u` | `S/S` | `+1/6` |
| `ZU` | `pu` | `B,Q` / `A,q` | `S/S` | `-1/6` |
| `BUZ` | `Apu` | `Q` / `q` | `S/S` | `+1/2` |
| `ZUQ` | `puq` | `B` / `A` | `L/L` | `+1/2` |
| `BUZQ` | `Apuq` | none / none | `L/L` | `0` |

The returned cap also maps on the same strand:

```text
[X->Z] -> [c->p].                                   (4.6)
```

Thus (4.5)--(4.6) are a cap-labelled absolute cellular map, not an
uncolored scalar match and not the forbidden `Q`-cycle-face shortcut.

## 5. Why there is one endpoint face, not a sequence

Before `t_m` becomes projective, the analogous sliding face has the same
four delta arrows but its would-be root `t_j` is a nonprojective internal
source.  The `t_j`-principal bases corresponding to `Z, ZU`, and the
returned square are therefore not good.  The intermediate face carries no
copy of the current (4.4).  The packet is born only at the first projective
cap, where all six bases in (1.7) become actual simultaneously.

Consequently the clean longer continuation is not a telescoping sum of
adjacent `5/6` faces.  It is one maximal-strand reflection to `F_m`.
Combining (1.6) with the already checked source and terminal values gives
the side-correct occurrence packet

```text
+ [P0]_Q + [F_m]_Q - [R0]_S,                        (5.1)
```

whose coefficient valuation is zero by (1.8).  The cap `c->p`, the
injective wall at `Z`, the full delta length `L`, and the gamma cap at `A`
make the pairing reversible at the fully labelled occurrence level.

This does not prove that an unlabelled five-support has only one affine
decomposition.  Multiple support claims, extra induced contacts, or
forgetting maximal-strand provenance still require the global claimant
allocation.

## 6. Exact closed/open boundary

```text
CLOSED:
  every finite clean continuation with Q,T,V nonprojective and first
    projective p=tau^m(Q), m>=3;
  the complete maximal delta formula and its two wall caps;
  the forced adjacent face F_m and its exact eight-base family;
  kappa_5(F_m)=5/6 with every raw coefficient and S/L color;
  the actual terminal primitive J_gamma;
  the cap-labelled lower-edge and Boolean-square map;
  direct pairing of BUZQ with Apuq, with both zero tops retained;
  fully labelled Q(P0)+Q(F_m)-S(R0)=0;
  rejection of an intermediate-face telescope in the clean sector.

OPEN:
  a periodic tau continuation with no projective cap;
  folds, contacts, role collisions, W2, and projective-injective
    degenerations;
  once-only ownership after forgetting maximal-strand labels;
  global claimant/Cech and occurrence-to-support assembly;
  universal corank five.
```

No statement here is support-uniform across coranks.

## Proposed ledger changes

- Extend the affine endpoint row by the clean longer-strand theorem:
  whenever `T=tau(Q)` and `V=tau(T)` are nonprojective and the distinct
  W0 strand first reaches the projective `p=tau^m(Q)`, `m>=3`, it closes
  on the single adjacent cap face (1.3), not through an intermediate
  telescope.
- Record the exact family (1.5), current (1.6), maximal-strand reflection
  (2.6), and cell map (1.7), including all `S/L` states and the direct
  zero-top pairing.
- Mark the clean finite longer sector closed at support-labelled
  coefficient and absolute cellular-square levels, while retaining
  unlabelled ownership and global assembly as open.
- Keep periodic, folded, contact, collision, W2, and projective-injective
  endpoints open.
