# Schur rank-one periodic corners produce a pure-power loop lift

Date: 2026-08-10T02:24:34+09:00
Agent: codex
Type: proof and periodic-corner exclusion

## Statement

Let `k` be a field, let `d>=2`, and put `B=k[t]/(t^d)`. Let `Lambda`
be a finite-dimensional split basic `k`-algebra with distinct primitive
idempotents `e_1,e_2`. Write

```text
M_0=e_1 Lambda/e_1 rad(Lambda),
V_0=Lambda e_2/rad(Lambda)e_2,
P_0=e_1 Lambda,                 P_1=e_2 Lambda.
```

Assume that `M_0` has a rank-one minimal two-periodic resolution

```text
... -> P_0 --v--> P_1 --u--> P_0 -->> M_0 -> 0,          (1)
```

and that the copy of `M_0=Omega^2(M_0)` in `P_1` is Schur there. More
precisely, if `m_0` generates `M_0` and

```text
h=v(e_1) in e_2 Lambda e_1,     j(m_0)=h,
```

then

```text
Hom_Lambda(M_0,P_1)=k j.                                (2)
```

Set

```text
Gamma=B tensor_k Lambda,
M=B tensor M_0,       P=(B tensor P_1)^c,
U=M direct-sum P,     V=B tensor V_0                    (3)
```

for some `c>=1`. Suppose these are the complementary corner and bridge
modules of a finite-dimensional split basic Morita-context algebra `A`,
with marked primitive idempotent `p`, such that

```text
R=pAp,       I=im(U tensor_Gamma V -> R),
R/I ~= B,                                               (4)
```

where the displayed forward multiplication is injective. Suppose `p` has
one loop, the quotient actions on

```text
Tor_1^Gamma(U,V) ~= B                                  (5)
```

are the regular `B` actions, and the reverse junction between the
distinguished generators satisfies

```text
psi(v_0,m_0)=g(t)h,       g(t) in B^times.               (6)
```

Then the loop at `p` has a representative

```text
x in p rad(A)p \ p rad(A)^2p,       x^d=0 in A.          (7)
```

Its pure power is nonzero in the minimal marked relation space. Therefore

```text
Ext_A^n(S_p,S_p)!=0                         for all n>=1. (8)
```

Consequently no bounded one-loop Extension counterexample, and in
particular no minimal Pagoda realization from claims 39--40, can have the
periodic bridge packet (3) built from a Schur rank-one two-periodic pair.
Indeed, in (1) tensoring with `V_0` leaves one copy of `k` in every odd
degree and zero in every positive even degree. Concatenating two degree
minus two classes inserts the reverse junction (6); the canonical
`Omega^2(M_0)=M_0` inclusion `j` is the two-period splice. Hence

```text
H^(-2) tensor_B H^(-2) -> H^(-4)
```

is multiplication by `g(t)`. Pagoda makes this map an isomorphism, so it
forces exactly the unit hypothesis in (6).

## The periodic pair supplies the detector

The distinct supports give

```text
Hom_Lambda(P_1,M_0)=M_0 e_2=0.                          (9)
```

Together with (2), scalar extension to `Gamma` yields

```text
Hom_Gamma(P,M)=0,
End_Gamma(M)=B,
Hom_Gamma(M,P)=B^c j.                                  (10)
```

Also

```text
M tensor_Gamma V=0,
P tensor_Gamma V~=B^c.                                 (11)
```

The first identity uses `e_1 V_0=0`; the second uses
`e_2 V_0~=k`. Finally, right multiplication by `h` embeds the `B^c` top
of `P` into `P`: it is the direct sum of `c` copies of the nonzero
embedding `j`. Explicitly,

```text
B^c -> P,       (q_i(t)) |-> (q_i(t)h)                  (12)
```

is injective. This is the general replacement for multiplication by the
return arrow `beta` in claim 46.

For completeness, balancing in the reverse Morita pairing already makes
`psi(v_0,-):M->P_1` a `Gamma`-map. Thus (2) forces it to have the form
`g(t)j`; (6) is not an extra choice of direction, only the assertion that
its coefficient is a unit. In the rank-one resolution (1), the two-period
splice is `j`, so normalized relative-bar concatenation identifies this
same coefficient with the multiplication from `H^(-2)` to `H^(-4)`.

## Correcting the loop action

Choose a loop lift `a in rad(R)` whose image in `R/I=B` is `t`. Left
multiplication by `a` is an endomorphism of the right `Gamma`-module `U`.
By (10), `P` is stable and the action on the distinguished generator has
the form

```text
a m=mt+s h                                                (13)
```

for a column `s in B^c`. The coefficient on `M` is exactly `t` because
the induced left action on (5) is the regular quotient action; the
projective summand contributes no positive Tor.

Let `q_c in P` be the vector with top coefficient `s g(t)^(-1)`, and put

```text
c_0=phi(q_c,v_0) in I.                                  (14)
```

The first Morita-context identity and (6) give

```text
c_0m=phi(q_c,v_0)m=q_c psi(v_0,m)
    =q_c g(t)h=s h.                                     (15)
```

Consequently the corrected loop lift

```text
x=a-c_0                                                  (16)
```

satisfies

```text
x m=mt,       x^r m=mt^r,       x^d m=0.                (17)
```

## Forward injectivity forces strict nilpotence

Since `c_0 in I`, the image of `x` in `R/I` is still `t`; hence
`x^d in I`. By (11) and forward injectivity there is a unique column
`q_x in B^c` such that

```text
x^d=phi(q_x,v_0).                                       (18)
```

Acting on `m` and using (6), (17), and the Morita identity gives

```text
0=x^d m=q_x g(t)h.                                      (19)
```

The coefficient `g(t)` is a unit and the detector (12) is injective, so
`q_x=0`. Equation (18) proves `x^d=0` in the actual algebra.

Both factors defining `c_0` pass between distinct idempotents and therefore
belong to `rad(A)`. Thus

```text
c_0 in p rad(A)^2p.                                     (20)
```

The corrected element `x` represents the original nonzero loop arrow.

Choose an admissible presentation `A=kQ/L` using `x` as the lift of that
loop `gamma`. Then `gamma^d in L`. The pure-loop projection
`kQ->k[gamma]` sends `L` onto `(gamma^d)`, because the local quotient is
`k[gamma]/(gamma^d)`. It therefore sends
`LQ_++Q_+L` into `(gamma^(d+1))`, and so

```text
gamma^d notin LQ_++Q_+L.                               (21)
```

Liu--Morin Proposition 1.2 now gives (8), exactly as in claims 12 and 46.

## Relation to exact zero divisors

The commutative analogue is classical exact-zero-divisor theory. Şega and
Sireeshan describe the alternating rank-one Tate complex and define an
exact zero-divisor pair by the two annihilator equalities; see
arXiv:2208.04452v2, `arxiv-source.tex` lines 370--385. Their Corollary at
lines 633--653 also recovers those annihilator equalities from the rank-one
Poincare-series behavior. That result is not used as a black box here: the
corner `Lambda` is noncommutative and the projectives alternate between two
idempotents. The load-bearing substitute is the elementary Schur condition
(2), which turns the periodic inclusion into the faithful detector (12).

## Boundary exposed

Claim 46 did not depend on the radical-square-zero relations themselves.
It depended on three categorical facts: the loop correction factors through
one periodic projective, the unit reverse junction spans the same Schur
copy of the simple, and that copy detects the top of the forward ideal.
The argument above isolates those facts and excludes every rank-one
two-periodic corner having them.

A surviving minimal Pagoda realization must therefore use a periodic
bridge for which at least one of the following happens:

- some projective term in the periodic resolution has rank greater than one;
- the periodic simple occurs with multiplicity greater than one in the
  relevant projective socle, so the loop correction can point outside the
  Pagoda junction line; or
- the Tor generator is visible only after a larger resolution complex, with
  no single projective top on which the reverse junction is faithful.

The exact new obstruction is thus a multiplicity problem, not merely a
nilpotent-lifting problem in the stable endomorphism ring.

## Canonical implications

- Claim 46 extends from the radical-square-zero two-cycle to every Schur
  rank-one two-periodic complementary pair.
- Unit Pagoda multiplication integrates the stable loop action to a strict
  `d`-nilpotent loop lift whenever the periodic copy of the simple is a
  faithful one-dimensional projective-socle detector.
- Any surviving minimal Pagoda corner needs genuine resolution or socle
  multiplicity; changing the relations while retaining a rank-one Schur
  periodic pair cannot help.
