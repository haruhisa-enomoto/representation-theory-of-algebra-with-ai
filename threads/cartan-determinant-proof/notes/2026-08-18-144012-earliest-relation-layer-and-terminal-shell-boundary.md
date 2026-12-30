# The earliest relation layer cannot carry the negative global-dimension-four top

Date: 2026-08-18T14:40:12+09:00

Agent: codex; terminal-rectangle calculation and sharp formal shell supplied
by internal agent `minimal_cobar`; independently audited by internal agent
`counterexample_compiler` and lead codex

## Status

The terminal-rectangle calculation and earliest-layer theorem are
proved/agent.  The relation reconstruction is stated over `C`, where the
source-checked Segal model applies directly.  The intrinsic Stasheff
vanishing is characteristic-free once the first nonzero arrow-only arity
exists.  The formal shell below is a proper minimal `A_infinity` algebra, not
the Yoneda algebra of an asserted ordinary algebra.  The Cartan determinant
conjecture remains open.

## 1. The complete `D=4` terminal rectangle

Let `A` be split basic with two simples, finite global dimension four, and
`det C(A)=-1`.  Put

```text
E=Ext_A^*(A/J,A/J)
```

with its strictly unital minimal `A_infinity` structure.  The strong no-loop
and terminal-diamond theorems put the top in one off-diagonal corner

```text
T=e_a E^4 e_d,                 a!=d.
```

For terminal right twists `alpha_p in e_aE^1e_d` and left twists
`beta_l in e_aE^1e_d`, the degree-`q` part of Claim 44's quotient rectangle
has root, edge, and corner blocks

```text
A_q=e_aE^q e_d,
B_q=direct_sum_p e_dE^q e_d,
C_q=direct_sum_l e_aE^q e_a,
Z_q=direct_sum_(p,l) e_dE^q e_a.
```

After absorbing fixed signs into coordinates, its entire differential is

```text
d_q(a,b,c,z)=
 (L_qb-R_qc+M_qz, rho_qz, lambda_qz,0),               (1)

L_qb=sum_p m_2(alpha_p,b_p),
R_qc=sum_l m_2(c_l,beta_l),
(rho_qz)_p=sum_l +/-m_2(z_(p,l),beta_l),
(lambda_qz)_l=sum_p +/-m_2(alpha_p,z_(p,l)),
M_qz=sum_(p,l) +/-m_3(alpha_p,z_(p,l),beta_l).
```

There is no omitted `m_n`, `n>=4`: the rectangle contains at most one right
and one left terminal twist.  The `m_3` summand lands only in the root.

For a good maximal double prefix, Claim 44 gives `H^2(Q)=0`.  If

```text
K_q=ker rho_q intersect ker lambda_q,
J_2=im(L_2-R_2) <= A_3,
```

then exactness of (1) gives

```text
A_2=M_1(K_1),                                           (2)

K_2 -> A_3/J_2,              z |-> [M_2z]              (3)
```

with (3) injective.  Indeed, a pure root in degree two can only be the
boundary of a corner in `K_1`.  If `z in K_2` has `M_2z in J_2`, suitable
edge coordinates turn it into a degree-two cycle whose nonzero corner
coordinate cannot be a degree-one boundary.

If the right prefix is one-sided top-exact, its selected maps satisfy

```text
L_2^j surjective,                   L_3^j isomorphic,    (4)
```

and `J_2=A_3`.  Hence

```text
(rho_2,lambda_2):(e_dE^2e_a)^(rs)
 -> (e_dE^3e_d)^r direct_sum (e_aE^3e_a)^s             (5)
```

is injective.  This is the exact local wall: it controls the two edge
products of the central relation class but does not make that class a binary
arrow product.

## 2. Earliest arrow-only relations are annihilated by the top sandwich

Use the reconstruction-compatible minimal Ext model over `C` and put

```text
n_0=min{n>=2: m_n((E^1)^tensor n)!=0},
R_0=im(m_(n_0):(E^1)^tensor n_0 -> E^2).               (6)
```

The integer exists.  Segal reconstructs `A` as the completed tensor algebra
on `(E^1)^vee` modulo the image of

```text
Phi=direct_sum_(n>=2)(m_n|_(E^1)^tensor n)^vee:
       (E^2)^vee -> completed_tensor_S((E^1)^vee).     (7)
```

Here `(E^1)^vee` is the minimal arrow space and `(E^2)^vee` has the minimal
relation dimension.  The induced map to `I/(VI+IV)` is therefore an
isomorphism.  In particular `Phi` is injective and nonzero, so its
tensor-length components have a least nonzero arity.

### Theorem

In the determinant-negative rank-two `D=4` branch,

```text
E^1 R_0 E^1=0.                                         (8)
```

If `n_0=2`, an element of the left side is an associative product of four
degree-one arrows.  Every arrow switches the two vertices, so four arrows
give a diagonal `E^4` class.  Both diagonal top corners vanish.

Suppose `n_0>=3`.  Minimality and the choice of `n_0` give

```text
m_j((E^1)^tensor j)=0,                 2<=j<n_0.       (9)
```

The arity-`n_0+1` Stasheff identity on composable arrows
`a,x_1,...,x_(n_0)` has exactly two surviving terms:

```text
m_2(a,m_(n_0)(x_1,...,x_(n_0)))
 = +/-m_2(m_(n_0)(a,x_1,...,x_(n_0-1)),x_(n_0)).      (10)
```

Terms with `m_1` vanish, and every smaller arrow-only inner operation
vanishes by (9).  Multiply (10) on the right by an arrow `b`.  Associativity
of `m_2` changes the right side into a product with
`m_2(x_(n_0),b)=0`, since `n_0>2`.  This proves (8).  The signs are units and
play no role, including in characteristic two.

Claim 45's selected sandwich remains surjective after quotienting by `R_0`:

```text
E^1 tensor_S (E^2/R_0) tensor_S E^1 ->> E^4.           (11)
```

If `Q_0` is the corner-dimension matrix of `E^2/R_0`, then

```text
B_4<=B_1 Q_0 B_1                                      (entrywise), (12)
e_d(E^2/R_0)e_a!=0.                                    (13)
```

Dualization reverses the corner.  If `delta_(n_0)` is the length-`n_0`
component of (7), then

```text
(e_d(E^2/R_0)e_a)^vee
  =e_a ker(delta_(n_0))e_d.                            (14)
```

The total map `Phi` is injective.  Thus (14) gives a nonzero minimal-relation
combination in the top-oriented relation corner whose globally earliest
length component cancels and whose first nonzero component occurs later.
When `n_0` is even, parity already puts `R_0` in diagonal Ext corners.  When
`n_0` is odd, (14) is genuinely stronger: the first odd relation component
is noninjective on the corner which must feed the top.

Consequently the negative `D=4` branch is impossible whenever the globally
first relation-length component is injective on that relation corner.  This
allows arbitrary higher tails and is stronger there than a homogeneous or
single-arity hypothesis.

The argument does not iterate.  At a later arrow arity the Stasheff identity
also contains higher operations with an earlier `R_0` value as an internal
input.  Ordinary sandwich vanishing does not control those mixed terms.

## 3. A sharp local shell and its first full-resolution failure

The following finite proper minimal shell shows that (1)--(13), the Euler
sign, and the terminal Stasheff identities do not alone force four-arrow
generation.  With rows and columns `(a,d)`, take

```text
B_0=[[1,0],[0,1]],       B_1=[[0,1],[2,0]],
B_2=[[0,2],[3,0]],       B_3=[[3,0],[0,2]],
B_4=[[0,2],[0,0]].                                      (15)
```

Then

```text
sum_q(-1)^qB_q=[[-2,3],[1,-1]],
C=[[1,3],[1,2]],                  det C=-1.             (16)
```

Choose arrows `x:a->d`, `y_1,y_2:d->a`; relations
`s_1,s_2:a->d` and `r,z_1,z_2:d->a`; diagonal degree-three classes
`w,v_1,v_2` at `a` and `u_1,u_2` at `d`; and top classes `t_1,t_2:a->d`.
The nonzero reduced products are

```text
x r=w,             s_1 y_1=+/-w,
x z_i=v_i,         z_i x=u_i,
x u_i=t_i,         v_i x=t_i,

m_3(y_1,x,y_1)=r,
m_3(x,y_1,x)=s_1,
m_3(x,y_2,x)=s_2.                                  (17)
```

All `m_n`, `n>=4`, vanish.  Associativity has only the squares
`(xz_i)x=x(z_ix)`.  The Hochschild cocycle equation for `m_3` has one
nontrivial alternating four-tuple, on which `xr` cancels `s_1y_1`; inserting
an `m_3` output into another `m_3` is zero.  Hence (17) is a strictly unital
minimal `A_infinity` algebra over every field.  It has `n_0=3`,

```text
R_0=span{r,s_1,s_2},       E^2/R_0=span{[z_1],[z_2]},
t_i=x z_i x,               E^1R_0E^1=0.               (18)
```

For one terminal leaf on each side with twist `x`, the rectangle is exact in
degrees two through four and (5) is injective.  Thus the shell realizes every
local conclusion above while every ordinary four-arrow product is zero.

It cannot extend to Claim 39's full resolutions.  More generally, if `M` is
the cell-count matrix of a finite unshifted strict semifree resolution and

```text
R_(lj)=dim e_lE^1e_j,
```

then its unit-level differential gives the necessary Hall inequality

```text
M-I<=R^T M.                                             (19)
```

Strict unitality kills every term with two or more twists when all remaining
inputs are vertex units, so higher products cannot repair (19).  In Claim
39, `M=C^T`, equivalently `C-I<=CR` in the displayed convention.

For (15)--(16), the resolution of `S_a` would contain one type-`a` root and
three type-`d` cells, while `e_aE^1e_d=kx` and there are no degree-one loops.
Its endpoint-`d` unit differential has rank at most one from a
three-dimensional source, leaving at least two unwanted degree-zero
cohomology classes.  This identifies the first missing global equation; it
does not weaken the shell as a countermodel to a purely terminal argument.

## 4. Exact remaining target

For an actual negative `D=4` algebra, Claim 45 and (13) supply a nonzero
later relation direction in `e_d(E^2/R_0)e_a`.  A one-sided top-exact prefix
would contradict (5) if the full resolutions forced a nonzero array in

```text
ker rho_2 intersect ker lambda_2
```

whose components retain a nonzero image modulo `R_0`.  The formal shell
shows that this cannot follow from Euler dimensions, relation arity, or the
terminal Stasheff identities.  The viable proof must combine the
relation-length filtration with the unit and higher cell-flow equations in
both complete resolutions.

## Sources

- Segal, *The `A_infinity` deformation theory of a point and the derived
  categories of local Calabi--Yaus*, arXiv:math/0702539v3, source lines
  963--981 and 1051--1055.
- Lu--Palmieri--Wu--Zhang, *A-infinity structure on Ext-algebras*,
  arXiv:math/0606144v1, source lines 152--177, for the graded coefficient
  formula.

## Canonical implications

- Add the earliest-layer theorem and quotient sandwich as Claim 46.
- Refine the active `D=4` target from an unspecified odd relation to a
  genuinely delayed, corner-reversed relation kernel coupled to full
  resolution cell flow.
- Do not infer a fourth-arrow factorization from good terminal prefixes
  alone.
