# The filtered higher-Loewy peak identity

Date: 2026-07-26T16:51:47+09:00
Agent: codex, with independent development and audit by internal agents
`singleton_m2_matrix` and `singleton_m2_realization`
Status: proved/agent

## Statement and conventions

Work in the rank-three genuine-peak setting of Claims 186, 201, and 205.
Put

```text
N=LL(A)-1>=3,       T=J(A)^N,       B=A/T.
```

Matrices use source-by-target indexing.  Write

```text
W_0=I,       W_1=R,
W_q(i,j)=dim e_jJ(B)^q/J(B)^(q+1)e_i,

H(x)=sum_(q=0)^(N-1) W_q x^q.
```

Equip the minimal-relation space of `B` with its decreasing path-length
filtration.  Choose an endpointwise adapted basis and let `Z_p(i,j)` count
minimal relations from `i` to `j` whose first nonzero path component has
length `p`.  Then

```text
2<=p<=N,
Z=sum_(p=2)^N Z_p=dim Tor_2^B(E,E),
P(x)=I-Rx+sum_(p=2)^N Z_p x^p.                    (1)
```

Each inhomogeneous relation is counted once, at its first valuation.
Its higher Taylor components remain in the relation differential; they
are not additional projective generators.

Extend Claim 186's replication matrices by zero outside their peak blocks:

```text
D(s,r)=sum_(l in M_L) R(s,l) dim(e_rTe_l)
                                      for s,r in M_R,

D_op(l_0,l_1)
 =sum_(r in M_R)R(r,l_0)dim(e_rTe_(l_1))
                                      for l_0,l_1 in M_L.        (2)
```

The unconditional filtered peak inequalities are

```text
[P(x)H(x)]_(M_R,-)
 >=[I+D x^(N+1)]_(M_R,-),                         (3)

[H(x)P(x)]_(-,M_L)
 >=[I+D_op^T x^(N+1)]_(-,M_L),                    (4)
```

entrywise for every real `0<x<=1`.  Both become equalities at `x=1`.

## The exact defect

Consider a right-peak simple.  Give `P_0` its radical filtration, each
arrow summand of `P_1` shift one, and each relation summand of `P_2`
the shift given by its first valuation.  Give

```text
Omega^2 subset P_1
```

its natural induced filtration and give

```text
K=Omega_B^3=ker(P_2->Omega^2)
```

the filtration induced from `P_2`.

The arrow cover is strict: its degree-`q` image is the `q`-th radical
power of `P_0`.  The relation cover is filtered and onto, but need not be
strict.  Transporting the quotient filtration on `P_2/K` to `Omega^2`
gives the image filtration

```text
F_img^q Omega^2=d_2(F^qP_2)
 subset F_nat^q Omega^2.                          (5)
```

Consequently the associated-graded Euler calculation is exactly

```text
P(x)H(x)
 =I+H_ind(K;x)+H_img(Omega^2;x)-H_nat(Omega^2;x)  (6)
```

on the right-peak rows.

For two decreasing filtrations on the same finite-dimensional endpoint
block satisfying (5), their layer distributions admit a monotone matching.
Thus there are nonnegative integer matrices `X_(u,v)`, with

```text
2<=u<v<=N,
```

such that

```text
H_img(x)-H_nat(x)
 =sum_(u<v)X_(u,v)(x^u-x^v).                      (7)
```

This is a statement about the two layer distributions; it does not require
simultaneous diagonalization of the two flags.

Claim 186 gives

```text
K isomorphic to
 direct sum_(r in M_R) S_r^(D(s,r))
```

on the row of each `s in M_R`.  Write the induced layer matrices as

```text
H_ind(K;x)=sum_(u=3)^(N+1) K_u x^u,
sum_u K_u=D.                                      (8)
```

The lower bound `u>=3` uses the minimality, or buried-top, inclusion
`K subset JP_2`.  The upper bound is the important point.  Start with
the minimal `A`-resolution

```text
0 -> Q_2(s) -> Q_1(s) -> Ae_s -> S_s -> 0.
```

Claim 201 identifies its old relation summands, with their first-valuation
filtrations, with the relation summands for the right-peak `B`-resolution.
Claim 186 identifies `K` with the inverse image of `TQ_1(s)` in `Q_2(s)`,
and the `A`-differential restricts to an isomorphism

```text
K -> TQ_1(s).
```

Every nonzero vector of `TQ_1(s)` has exact shifted degree `N+1`.
The relation differential is filtered because every Taylor arity `q` of a
relation of first valuation `p` satisfies `q>=p`.  Hence an element of
`F^(N+2)K` maps to zero in `TQ_1(s)` and is itself zero:

```text
F^(N+2)K=0.                                       (9)
```

Equations (6)--(9) give the exact right defect formula

```text
P(x)H(x)
 =I+D x^(N+1)+E_R(x),                             (10)

E_R(x)
 =sum_(u<v)X_(u,v)(x^u-x^v)
  +sum_(u=3)^N K_u(x^u-x^(N+1))                  (11)
```

on all rows in `M_R`.  Applying the same construction to `A^op` and
transposing gives

```text
H(x)P(x)=I+D_op^T x^(N+1)+E_L(x)                 (12)
```

on all columns in `M_L`, with an analogous defect decomposition.  Therefore

```text
E_R(x),E_L(x)>=0          for 0<x<=1,
E_R(1)=E_L(1)=0.                                  (13)
```

The first sum in (11) measures nonstrictness of the filtered relation
cover.  The second records terminal syzygies whose expression in
first-valuation relation coordinates starts below their physical Taylor
degree `N+1`.

## Unconditional high-convolution annihilation

The degree cap has a coefficientwise consequence that does not require
either defect to vanish.  Since `J(B)^N=0`, the arrow-shifted `P_1` has

```text
F^(N+1)P_1=0.
```

Thus `F^(N+1)P_2` lies in `K`, and (9) gives

```text
F^(N+2)P_2=0.                                    (14)
```

The degree-`p+q` layer of `P_2` has endpoint matrix `Z_pW_q`.
Nonnegativity and (14) therefore imply, on every right-peak row,

```text
(Z_pW_q)(s,-)=0
 for s in M_R and p+q>=N+2.                       (15)
```

At the terminal degree,

```text
sum_(p=2)^N Z_pW_(N+1-p)=K_(N+1)<=D              (16)
```

on the right-peak rows.  The left side is supported on `M_R x M_R`;
in particular every individual nonnegative summand vanishes at an endpoint
outside `M_R`.

Oppositely,

```text
(W_qZ_p)(-,l)=0
 for l in M_L and p+q>=N+2,                       (17)

sum_(p=2)^N W_(N+1-p)Z_p
 =K_(N+1)^op<=D_op^T                              (18)
```

on the left-peak columns, with terminal support in `M_L x M_L`.

Equivalently, if `Z_p(s,u)>0` on a right-peak row, then

```text
W_q(u,-)=0       for q>=N+2-p.                    (19)
```

There is a transposed incoming-layer statement at a left peak.  Thus a
higher first valuation forces the adjacent projective to lose correspondingly
many top radical layers.  Higher Taylor tails can move terminal replication
to lower induced degree, but they cannot evade (15)--(19).

## Moment inequalities

Put

```text
C_src=H(1)=C(B)^T,
M=H'(1),
Z=sum_p Z_p,
V=sum_p pZ_p.
```

Differentiating (10) at the equality endpoint and using (11) gives

```text
[(-R+V)C_src+(I-R+Z)M]_(M_R,-)
 <=[(N+1)D]_(M_R,-).                              (20)
```

Since `V>=2Z` and `C_src` is nonnegative, the valuation-free necessary
condition

```text
[(-R+2Z)C_src+(I-R+Z)M]_(M_R,-)
 <=[(N+1)D]_(M_R,-)                               (21)
```

follows.  On the opposite columns one has

```text
[M(I-R+Z)+C_src(-R+V)]_(-,M_L)
 <=[(N+1)D_op^T]_(-,M_L),                         (22)
```

and the corresponding weaker inequality with `V` replaced by `2Z`.

Equality in (20), respectively (22), holds exactly when the corresponding
defect is zero.  More generally, (11) also gives nonnegative prefix sums for
the coefficient sequence of

```text
P(x)H(x)-I-Dx^(N+1)
```

through degree `N`; these prefix sums record the same downward filtration
moves discretely.

## The zero-defect boundary

The clean polynomial identity

```text
P(x)H(x)=I+D x^(N+1)                              (23)
```

on the right peaks holds exactly when the relation cover is strict there
and the induced terminal filtration is concentrated in degree `N+1`.
There is an analogous criterion on the left peaks.

For `N=3`, `B` has radical cube zero and admits a radical grading.  With
homogeneous minimal relations, the terminal syzygies have degree four and
both defects vanish.  Equation (23) is precisely the identity used in
Claims 206 and 208.

For `N>=4`, neither condition follows formally.  A low-valuation
inhomogeneous relation can have a higher Taylor component; in a terminal
overlap that component places the relation coordinate below degree `N+1`.
Moreover, ranks of all Taylor components cannot replace the `Z_p`: one
minimal relation with several nonzero components still contributes only one
summand to `P_2`.  The complete Taylor support from Claim 205 belongs in the
overlap map, not in the free-projective polynomial (1).

## Canonical implications

- The exact Loewy-four coefficient identity has a rigorous higher-Loewy
  replacement: a defect-corrected filtered identity and evaluated
  inequalities, not an unconditional graded identity.
- High relation--radical convolutions still vanish coefficientwise in every
  peak shape, independently of inhomogeneous tails and relation-map
  strictness.  Only exhaustion of the terminal replication by the
  degree-`N+1` convolution can fail.
- The next realization obstruction must bound the nonstrictness matrices or
  the lower terminal layers using Claim 205's full Taylor overlap map.
  Treating Taylor-component ranks as independent relation counts would
  overcount `Ext^2` and give a false Euler identity.
