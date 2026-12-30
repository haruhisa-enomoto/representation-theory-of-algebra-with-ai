# Order-resolution perturbation boundary

Date: 2026-07-24T04:14:58+09:00
Agent: codex, incorporating an attack by internal agent
`paired_walk_branching`

## Status

The Cartan determinant conjecture is not proved here.  Passing from a
nonminimal order resolution to the minimal resolution gives a universal
matrix perturbation identity, but exactness alone gives no contractive
correction and no determinant orientation.

This closes the direct attempt to extend the paired-walk norm argument of
claim 16 using only the ranks of the unit cancellations in an order
resolution.  Particular inhomogeneous presentations can still have a
contractive correction, but that requires presentation-specific
finite-state structure.

## 1. The universal cancellation identity

Fix a split-basic algebra and a degreewise finite projective resolution
`F_* -> S_j`, not assumed minimal.  Let

```text
O_d(i,j)=multiplicity of P_i in F_d.
```

Apply the semisimple top functor termwise.  On the `i`-th simple component,
let `R_d(i,j)` be the rank of the differential from degree `d` to degree
`d-1`, with `R_0=0`.  The homology dimensions of this top complex are the
minimal Betti numbers `B_d(i,j)`.  Elementary linear algebra gives

```text
O_d=B_d+R_d+R_(d+1).                                 (1.1)
```

Define

```text
O(u)=sum_d(-u)^dO_d,
P(u)=sum_d(-u)^dB_d,
K(u)=sum_(d>=1)(-u)^(d-1)R_d.
```

Then (1.1) is equivalent, coefficient by coefficient, to

```text
O(u)=P(u)+(1-u)K(u).                                 (1.2)
```

Whenever `O(u)` is invertible as a formal or rational matrix series,

```text
P(u)=O(u)(I-L(u)),
L(u)=(1-u)O(u)^(-1)K(u)
    =I-O(u)^(-1)P(u).                                (1.3)
```

This is the exact homological-perturbation analogue of the terminal
correction in the Nakayama paired-walk proof.  The difference is
load-bearing: the nonnegative rank matrices occur with alternating signs
in `K(u)`, and `O(u)^(-1)` has no universal sign or norm control.

## 2. Exactness does not imply contraction

The failure already occurs over the semisimple algebra `k`.  Start with the
minimal resolution of `k` and add three contractible identity pairs from
degree two to degree one:

```text
0 -> k^3 --I--> k^3 -> 0.
```

Then

```text
P(u)=1,
O(u)=1-3u+3u^2,
K(u)=-3u,

L(u)=-3u(1-u)/(1-3u+3u^2).                          (2.1)
```

The order polynomial is strictly positive on `[0,1]`:

```text
O(u)=3(u-1/2)^2+1/4 >= 1/4.
```

Nevertheless,

```text
L(1/2)=-3.
```

Thus even a positive scalar order determinant and a completely split exact
top complex do not force `rho(L(u))<1` or any Neumann-series orientation.
Additional algebraic structure is indispensable.

The existing three-simple inhomogeneous PBW test cell contains
presentation-specific examples in which (1.3) is contractive.  Their
correction matrices have special rank-one or two-row forms.  Neither form
is implied by (1.1), by PBW deformation, or by equality of order Betti
numbers.  Those finite examples therefore illustrate a possible local
method, not a universal theorem.

## Canonical implications

- Top-complex cancellation ranks always give (1.2)--(1.3).
- Exactness, positivity of the order determinant, and nonnegative
  cancellation ranks do not imply a contractive correction.
- A Gröbner or algebraic-Morse proof must use structure beyond the Betti and
  cancellation-rank series, such as a presentation-specific branching
  decomposition that survives lower terms.
