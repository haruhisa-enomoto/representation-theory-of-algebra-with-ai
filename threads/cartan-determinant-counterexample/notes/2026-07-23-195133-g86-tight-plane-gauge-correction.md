# Correction to the tight-plane grading reduction

Date: 2026-07-23T19:51:33+09:00
Agent: codex, with gauge audit by `dim16_22_quadratic_classifier`
Status: proved/agent correction

## Outcome

Claim 58 previously used translations of the distinguished arrows `a,c` to
kill row or column graph data and then applied a positive grading. That step
did not keep the small and large tails in the simultaneous normalization used
by the multiplication formulas. The functional split and common-radical
self-syzygy remain valid, but the two translation-based grading closures are
withdrawn.

The sound arbitrary-field conclusions from the earlier note are exactly:

```text
m=0:                         S1 | Omega_A^3(S1);
m=1, rank-one transverse:    N | Omega_A(N);
m=2, singular pencil:        N | Omega(N), in A or A^op.
```

No general closure is currently supplied there for an invertible
transverse-rank-one generator or for a regular transverse pencil merely
because a row or column *gauge class* vanishes.

## The simultaneous tail normalization

Write

```text
X=k a direct-sum U,       Y=k c direct-sum V,
alpha(a)=beta(c)=1,
```

and choose the small-tail representative `Ctilde` and the large-tail
representative `d` so that

```text
Ctilde(a,V)=0,       Ctilde(U,c)=0,       d=0.            (1)
```

The restriction `C=Ctilde|_(U tensor V)` is perfect. The complete kernel
formulas used by the surviving syzygy arguments are formulas in this
simultaneous pure-small-tail, no-large-tail normalization.

Now translate the chosen complements by

```text
a'=a+u0,       c'=c+v0,       u0 in U, v0 in V.
```

If `P=Q/kz`, the raw graph contractions change by

```text
kappa_L'(v)(q)=kappa_L(v)(q)+q(v,u0),
kappa_R'(u)(q)=kappa_R(u)(q)+q(v0,u).                    (2)
```

Thus an invertible transverse member can be made graph-pure at the level of
the quadratic plane. But the same translation changes the tail representative
to one with

```text
Ctilde'(a',v)=C(u0,v),       Ctilde'(u,c')=C(u,v0).       (3)
```

The paths introduced in (3) need not have the weights used in the old
grading argument. If cubic changes of arrow lifts are used to make the small
tail pure again, the coupled tail law creates a large tail

```text
d'=g0 tensor alpha+beta tensor f0.                       (4)
```

The no-large-tail kernel and grading formulas then no longer apply. In the
tight regular rank-two slice,

```text
Q intersect [(beta tensor U*)+(V* tensor alpha)]=kz.
```

Together with perfectness of `C`, this shows that a combined
translation-and-lift change can preserve both conditions in (1) only when
`u0=v0=0`. Hence raw contraction ranks in the simultaneous normalization
cannot be replaced by their larger graph-translation gauge classes.

## What remains valid

The rank-zero functional proof never makes the translations above. The
common-left-radical module and its retraction likewise use (1) directly; the
opposite construction handles a common right radical. Therefore the three
syzygy statements in the outcome remain proved over every field.

A positive grading computed directly from the actual completely reduced
relations of a fixed presentation is still a valid certificate. What is
invalid is inferring such a grading solely by translating a row or column
graph class while continuing to use the old pure-tail relations.

The former displayed form

```text
q_I=I,
q_A=A+beta tensor r+sigma tensor alpha
```

is a normal form for the quadratic plane after graph translations. It is not,
without recording (3)--(4), a simultaneous normal form inside the
`Aker=(7,6)` multiplication formulas.

## Canonical implications

- Retain the rank-zero functional and common-radical exclusions from claim 58.
- Withdraw the claimed arbitrary-field grading closures for invertible
  transverse rank one and for regular pencils with a vanishing graph gauge
  class.
- Reopen those tight strata until a tail-compatible recurrence, a direct
  presentation-level grading, or another obstruction is proved.
