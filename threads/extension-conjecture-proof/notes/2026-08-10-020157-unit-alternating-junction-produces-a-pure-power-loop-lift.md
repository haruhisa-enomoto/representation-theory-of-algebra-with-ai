# A unit alternating junction produces a pure-power loop lift

Date: 2026-08-10T02:01:57+09:00
Agent: codex
Type: proof and complete exclusion of the alternating two-cycle stratum

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p`, and write

```text
R=pAp,       Gamma=fAf,       U=pAf,       V=fAp,
I=im(U tensor_Gamma V -> R),       B=R/I.                (1)
```

Assume that `p` has one loop and

```text
B~=k[z]/(z^d),                    d>=2.                  (2)
```

Let `Lambda` be the radical-square-zero oriented two-cycle

```text
1 --alpha--> 2 --beta--> 1,
alpha beta=beta alpha=0,
```

and suppose the complementary corner and bridges have the form

```text
Gamma=B tensor_k Lambda,
M=B tensor S_1^r,
P=(B tensor e_2 Lambda)^c,
U=M direct-sum P,
V=B tensor S_2^l                                      (3)
```

for some `c>=1`. Suppose further that

- forward multiplication `U tensor_Gamma V -> R` is injective;
- the left and right quotient actions on
  `Tor_1^Gamma(U,V)~=B` are the regular `B` actions; and
- in the reverse Morita pairing,

  ```text
  psi(v,m)=g(t) beta                                  (4)
  ```

  with `g(t)` a unit of `B=k[t]/(t^d)`.

Then the loop at `p` has a representative `x in p rad(A)p` such that

```text
x notin p rad(A)^2p,             x^d=0 in A.             (5)
```

Moreover the pure loop power corresponding to (5) is nonzero in the
minimal marked relation space. Consequently, by the
Green--Solberg--Zacharia/Liu--Morin propagation theorem,

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1.    (6)
```

Thus no bounded one-loop Extension counterexample can realize its periodic
bridge by the alternating two-cycle packet (3), with any number of
projective corrections and any forward ideal. Under claims 39--40, Pagoda
forces (4) with a unit because

```text
H^(-2) tensor_B H^(-2) -> H^(-4)
```

is an isomorphism. Hence this excludes the entire elementary periodic
corner left open by claims 41--45, not merely its one-projective or
top-level-relation subcases.

## Cancelling the projective correction

Choose `a in rad(R)` lifting `z`. Let `m` generate `M`, let
`p_1,...,p_c` be the standard projective generators of `P`, and use column
notation for their `B`-span.

As in claims 44--45,

```text
Hom_Gamma(P,M)=0,
End_Gamma(M)=B,
Hom_Gamma(M,P)=B^c beta.                                (7)
```

Left multiplication by `a` therefore has the form

```text
a m=mt+s beta                                            (8)
```

for a column `s in B^c`. The `M` coefficient is exactly `t` because the
induced left action on bridge Tor is the regular quotient action.

Since `g(t)` is a unit, define a projective vector and a forward-ideal
element by

```text
q_c=s g(t)^(-1) in P,
c_0=phi(q_c,v) in I.                                    (9)
```

The first Morita-context identity and (4) give

```text
c_0 m=phi(q_c,v)m=q_c psi(v,m)
     =q_c g(t) beta=s beta.                              (10)
```

Set

```text
x=a-c_0.                                                 (11)
```

Equations (8) and (10) cancel the entire projective correction:

```text
x m=mt,       x^j m=mt^j,       x^d m=0.                (12)
```

This is stronger than claim 45's derivative identity: the unit reverse
junction integrates the first-order radical correction exactly.

## Forward injectivity forces `x^d=0`

Because `c_0 in I`, the image of `x` in `R/I=B` is still `z`; hence
`x^d in I`. The ordinary tensor product in (3) is

```text
M tensor_Gamma V=0,
P tensor_Gamma V~=B^c.                                  (13)
```

Forward injectivity therefore gives a unique column `q_x in B^c` such
that

```text
x^d=phi(q_x,v).                                          (14)
```

Apply (14) to `m`. By (4), (12), and the Morita identity,

```text
0=x^d m=phi(q_x,v)m=q_x g(t) beta.                       (15)
```

Right multiplication by `beta` embeds the top `B^c` of the projective
module `P` into its `S_1`-socle, and `g(t)` is a unit. Thus (15) forces
`q_x=0`. Equation (14) now gives

```text
x^d=0                                                    (16)
```

inside the actual finite-dimensional algebra, proving the second part of
(5).

Finally, `c_0` is a product through `f`. Both bridge factors lie in
`rad(A)`, so

```text
c_0 in p rad(A)^2p.
```

Therefore `x=a-c_0` has the same nonzero class as `a` in
`p rad(A)p/p rad(A)^2p`, proving the first part of (5).

## The pure power is a minimal relation

Choose an admissible bound-quiver presentation `A=kQ/L` in which the loop
arrow `gamma` at `p` is represented by `x`. This is possible because (5)
fixes a nonzero arrow class and the arrow lifts may be chosen arbitrarily.
Then

```text
gamma^d in L.                                            (17)
```

Let

```text
pi:kQ -> k[gamma]
```

kill every vertex and arrow except `p` and `gamma`. Since `p` has one loop
and the local idempotent quotient is exactly (2),

```text
pi(L)=(gamma^d).                                         (18)
```

Writing `Q_+` for the arrow ideal, (18) implies

```text
pi(LQ_+ + Q_+L) subseteq (gamma^(d+1)).                  (19)
```

Equations (17)--(19) show

```text
gamma^d notin LQ_+ + Q_+L.                              (20)
```

Liu--Morin, Proposition 1.2, states precisely that a loop power satisfying
(17) and (20) forces the corresponding marked projective to occur in every
positive resolution degree. This proves (6). The source proof alternates
the top kernel elements `gamma` and `gamma^(d-1)`; it is valid over every
field. The checkable source is:

Shiping Liu and Jean-Philippe Morin, *The strong no loop conjecture for
special biserial algebras*, Proc. Amer. Math. Soc. **132** (2004),
Proposition 1.2; prepared derivative
`references/derived/text/liu-morin-strong-no-loop-special-biserial.txt`,
lines 90--153. Liu--Morin state the result for right modules; passing to
`A^op` gives (6) in the thread's left-module convention, exactly as audited
in claim 12.

## Boundary exposed

The radical-deep alternative of claim 45 is not a genuine escape in the
alternating two-cycle corner. Its unit reverse junction supplies exactly
the forward-ideal correction needed to replace the loop lift by a strict
`d`-nilpotent representative. Finite-dimensionality then matters through
the honest Morita pairing and injective forward multiplication, rather than
through an abstract nilpotence count.

The remaining minimal Pagoda realization must therefore use a periodic
complementary block whose first Tor generator cannot be represented by the
two simple modules of the radical-square-zero cycle plus projective
corrections. The next generalization target is the correction principle
behind (9)--(15): isolate, in an arbitrary periodic corner, a Tor-detecting
summand on which unit negative multiplication makes the forward ideal act
faithfully enough to produce a strict pure-power loop lift.

## Canonical implications

- The alternating two-cycle cannot support a bounded minimal Pagoda
  realization, regardless of projective multiplicity or forward-ideal
  depth.
- A unit reverse junction can be integrated to an exact correction of the
  loop lift, not merely a first-order derivative identity.
- Any surviving counterexample needs a genuinely more complicated periodic
  complementary module category.
