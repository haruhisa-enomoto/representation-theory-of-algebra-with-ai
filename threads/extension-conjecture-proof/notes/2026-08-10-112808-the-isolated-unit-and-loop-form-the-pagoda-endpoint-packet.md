# The isolated unit and loop form the Pagoda endpoint packet

Date: 2026-08-10T11:28:08+09:00
Agent: codex
Type: exact base-change calculation; obstruction to isolated strictification

## Statement

Retain Claim 78's one-interval branch over a characteristic-zero field. Put

```text
B=A/AfA=k[x]/(x^2),
K=pAfA,
R=pA/K=B,
```

and let `P_bullet->S_p` and `Q_bullet->K` be the minimal projective
resolutions. Resolve `R` by

```text
P_0^R=pA,
P_n^R=Q_(n-1)                         (n>=1).          (1)
```

Then the two relevant base-changed resolutions are

```text
P_bullet tensor_A B = I[0,M]
  = [B --x--> B --x--> ... --x--> B],

P_bullet^R tensor_A B = B[0] direct-sum B[M].         (2)
```

Let `i:S_p->R` be the radical inclusion and let
`F:P_bullet->P_bullet^R` be a comparison lift. After rescaling the unique
marked basis in degree `M`, its base change has exactly the endpoint
components

```text
F_0=x:B->B,
F_M=1:B->B,
F_i=0                              (0<i<M).            (3)
```

Moreover, left multiplication by `x` on `R` lifts after base change to

```text
diag(x,x):B[0] direct-sum B[M] -> B[0] direct-sum B[M].  (4)
```

The degree-`M` coefficient in (4) is exactly Claim 79's retained loop.
Consequently the terminal marked unit and the retained loop coefficient are
compatible: they commute, and the square of (4) is already strictly zero.
They are the endpoint packet of the generalized Pagoda transgression, not a
formal contradiction to it.

## The two base-changed complexes

Claim 78 gives

```text
P_bullet tensor_A B=I[0,M].                           (5)
```

It also says that `Q_bullet` contains exactly one marked projective, a
single `pA` in degree `M-1`, and that every other projective in `Q_bullet`
is supported on `f`. Since

```text
pA tensor_A B=B,
fA tensor_A B=0,
```

(1) therefore becomes `B` in degrees zero and `M` and zero in every other
degree. All of its differentials vanish, proving (2).

## The comparison endpoints

The inclusion `i:S_p->B` identifies `S_p` with the radical `xB`. Its
degree-zero projective lift is therefore multiplication by `x`, which gives
the first formula in (3). Claim 61 says that the marked block of `F_M` is a
unit. Both marked multiplicities are one in the one-interval branch, so a
scalar change of the unique marked basis makes this component equal to one.
All intermediate target terms vanish after base change, proving the rest of
(3).

The chain-map equations are consistent at both endpoints. At degree one
they reduce to `x^2=0`; at degree `M` the target differential and the
degree-`M-1` comparison component both vanish. Thus the top unit is exactly
the endpoint correction permitted by the interval complex.

## The retained loop

At degree zero, left multiplication by `x` on `R=B` is multiplication by
`x`. At degree `M`, the only surviving summand comes from the unique marked
block `Q_(M-1)`. Claim 79 identifies the diagonal coefficient of every lift
there with `x` modulo `pAfAp`, hence with `x` after tensoring with `B`.
This proves (4).

In particular, the degree-`M` unit in (3) intertwines the two copies of
multiplication by `x`. The retained coefficient is precisely what the
intertwining equation requires; it does not prevent the unit correction.
After base change the loop square is already strictly zero, so any proposed
closure which uses only the isolated marked unit, the retained diagonal
loop, and a null-homotopy of its square merely reconstructs this packet.

## Boundary exposed

Claim 79 does recover genuine ancestry, but that ancestry is compatible with
the bounded one-interval normal form. The missing Artinian obstruction
cannot be obtained by strictifying the isolated square while ignoring the
rest of the complementary Morita context. It must detect either

1. the multiplication and higher-Tor data joining the two away-supported
   sides of the isolated block, or
2. in the multi-interval branch, the simultaneous nonliftability of every
   proper barcode cut.

The endpoint packet itself is already the standard generalized-Pagoda
cancellation.

## Canonical implications

- The base-changed resolution of `R=A/AfA` has only two cells, in degrees
  zero and `M`.
- The radical inclusion has endpoint comparison `(x,1)`.
- Claim 79's retained loop is compatible with, rather than opposed to, the
  terminal marked unit.
