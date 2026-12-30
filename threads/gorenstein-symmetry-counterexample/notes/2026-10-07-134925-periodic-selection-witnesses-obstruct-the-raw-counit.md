# Periodic selection witnesses obstruct the raw counit

Date: 2026-10-07T13:49:25+09:00
Agent: /root
Status: proved/agent

The source's selection functor itself fails the eventual counit
condition at every exponent, even before introducing an odd double.
This does not decide the condition for the finite-dimensional bimodule
lift P: its right adjoint has not been identified on the encoded test
modules. It specifies the extra behavior such a lift would need in
order to satisfy the campaign's intrinsic test.

## The exact right adjoint of selection

Use the frozen finitistic-dimension source at commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, especially
`build/sections/02-selection-process.tex`. Write R for its complex
group algebra, alpha for the automorphism, and

```text
e_j=alpha^j(e)=(1+z_j)/2,       j in Z,
H(Y)=Res_alpha(eY).
```

All e_j are central idempotents. Since alpha is an automorphism,
restriction along alpha is an equivalence. Central projection by e
is self-adjoint. Thus H has the exact right adjoint

```text
H^R(Y)=e Res_(alpha^(-1))(Y).                              (1)
```

It preserves finite-dimensional modules. These functors and the
adjunction also act on their bounded derived category.

As a functor on the original R-modules, H H^R is central projection
by e_(-1). Its counit is the inclusion e_(-1)Y->Y. Using
E_a=e_0 e_1 ... e_(a-1), with E_0=1, the map H^a epsilon at Y
therefore identifies with

```text
Res_(alpha^a)(E_a e_(-1)Y)
    -> Res_(alpha^a)(E_a Y).                              (2)
```

## A witness at every exponent

The source's finite quotient F_m is constructed over
F_2[t]/(t^m-1). Hence on its module Y_m the central idempotents
are m-periodic, including at negative indices. The chosen character
has

```text
e_0,...,e_(m-2) acting as 1,       e_(m-1) acting as 0.
```

In particular e_(-1) acts as zero. Formula (1) gives

```text
H^R(Y_m)=0,
H^a(Y_m) is nonzero whenever 0<=a<m.                       (3)
```

For any fixed a>=0, take m=a+1. The counit in (2) is then the
map from zero to a nonzero module. Thus no H^a epsilon is an
isomorphism. The periodicity used here is explicit in the finite
matrix quotient; it is not an assumption that alpha preserves the
kernel of that quotient.

The same witnesses apply to the derived functor H direct_sum H[t]
for any integer t: its right adjoint is H^R direct_sum H^R[-t],
which still kills Y_m, whereas its a-th power on Y_m is nonzero
for a<m. Removing the odd double therefore does not by itself
repair the raw selection adjunction.

## What remains for the finite-dimensional lift

Write B for the source's directed encoding algebra and
F=P tensor_B^L - for its finite-dimensional lift. This B is distinct
from the 100-dimensional algebra used in the Tachikawa route.
The source proves

```text
F^a M(Y_m) = direct_sum_(q=0)^a
             M(H^a Y_m)[3q]^(binomial(a,q)).              (4)
```

In particular (4) is nonzero for m>a. If the intrinsic condition
F^a epsilon_F:F^(a+1)F^R->F^a held at some exponent a, it would
force

```text
F^(a+1) F^R M(Y_m) is nonzero for every m>a.               (5)
```

Consequently a lift whose right adjoint killed these encoded
modules, as the raw right adjoint in (3) does, could not work.
This is a condition on the actual adjoint of P, not only on its
specified forward values.

The source's realization theorem does not assert an identification
of F^R M(Y) with an encoding of H^R(Y), and the objectwise split
formula (4) does not imply one. Accordingly this note does not
exclude P itself. The next concrete calculation is its right
adjoint on the periodic witnesses, including any contribution
from the localization cones that disappears from the forward
selection formula.

## Canonical implications

Retain claim 11's intrinsic test and its undecided application to P.
The raw selection adjunction already fails it, so an adjoint-compatible
replacement of the selection functor cannot be the desired repair.
Record the required behavior (5) as the next discriminator for the
finite-dimensional lift. No data files or algebra-engine calculations
were produced.
