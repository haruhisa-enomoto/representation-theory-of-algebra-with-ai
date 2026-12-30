# Higher-Loewy support in the two-plus-one peak shape

Date: 2026-07-26T17:11:24+09:00
Agent: codex, with proof development by internal agent
`two_plus_one_loewy4` and independent audit by
`higher_loewy_two_plus_one_audit`
Status: proved/agent

## Setup

Assume the rank-three genuine-peak branch with

```text
M_R=U={r,s},       M_L={l},
N=LL(A)-1>=4,      T=J(A)^N,       B=A/T.
```

The opposite shape follows by opposition.  Use Claim 209's notation

```text
H(x)=sum_(q=0)^(N-1)W_qx^q,
P(x)=I-Rx+sum_(p=2)^N Z_px^p,
```

where each minimal `B`-relation is counted once, at its first valuation.
Put `E=C(A)^(-T)`.

For `j in U`, the right-peak projective-dimension bound and the cross-peak
Euler zero give

```text
Ext_A^2(S_j,S_l)=0.
```

Claim 201 adds selected relations only with source `l`, so

```text
Z_p(j,l)=0                                      for every p,
sum_p Z_p(j,u)=dim Ext_A^2(S_j,S_u)            for j,u in U.    (1)
```

Claim 199 gives

```text
E(r,s),E(s,r)>0,       E(r,s)E(s,r)>=5.          (2)
```

The diagonal same-side relation blocks are also nonzero because every
genuine peak minor is at most `-2`.

## A top-first peak has a quadratic relation column

For `u in U`, define its surviving outgoing depth in `B` by

```text
lambda(u)=max{q:W_q(u,-)!=0}.
```

Claim 209's high-convolution vanishing says

```text
Z_p(j,u)>0  =>  p+lambda(u)<=N+1.                (3)
```

Choose a nonzero length-`N` arrow product representing an element of
`e_iTe_l`, with `i in U`.  Its first arrow is `l->u` for some `u in U`.
The remaining length-`N-1` product survives in `B`, so

```text
lambda(u)=N-1.                                   (4)
```

Call such a vertex top-first.  Every same-side relation block ending at
`u` is nonzero by (1)--(2).  Equations (3)--(4) force

```text
Z_2(j,u)=dim Ext_A^2(S_j,S_u),
Z_p(j,u)=0       for p>2 and j in U.              (5)
```

Higher Taylor tails of these relations are still allowed; (5) concerns
only their first valuations.

The terminal convolution is supported on `U`, whereas `l` is off target.
The positive column in (5) therefore also forces

```text
W_(N-1)(u,l)=0.                                  (6)
```

Thus at least one doubled-side peak receives only quadratic-leading
same-side relations, and its last surviving radical layer avoids the left
peak.

## Arrow capacities

Let `v` be the other right peak and put

```text
h_j=R(j,l),       a_u=R(l,u).
```

There are no loops.  Every length-two path from `v` to `u` therefore
passes through `l`.  Since the independent quadratic initial relations in
(5) fit into that path space,

```text
R(v,u)+E(v,u)
 =dim Ext_A^2(S_v,S_u)
 <=h_v a_u.                                       (7)
```

The diagonal quadratic path space gives

```text
-det C(A)[hat u]-1
 <=h_u a_u+R(u,v)R(v,u).                          (8)
```

If both right peaks are top-first, applying (7) in both directions and
using (2) yields

```text
[R(r,l)R(l,s)-R(r,s)]
[R(s,l)R(l,r)-R(s,r)]>=5.                        (9)
```

These are arbitrary-field necessary conditions on the ordinary quiver;
they involve no unproved graded replacement.

## The right-row mean-depth separation

Put

```text
C=H(1),       L=H'(1),
M=E[U,U],
c=C[U,l],     c_0=C(l,l),
ell=L[U,l],   ell_0=L(l,l),
S=sum_(p=2)^N(p-1)Z_p[U,U].
```

Every entry of `M` is strictly positive.  The ordinary off-target Euler
identity and Claim 209's derivative inequality are

```text
Mc=R[U,l]c_0,                                    (10)

(S-I)c+M(ell-mu_l c)<=0,
mu_l=ell_0/c_0.                                  (11)
```

Both entries of `(S-I)c` are strictly positive: the diagonal entries of
`S-I` are nonnegative, its off-diagonal entries are positive by (2), and
the return arrows make both entries of `c` positive.

Define

```text
mu_u=ell_u/c_u       for u in U.
```

For each `j in U`, (10)--(11) give the quantitative strict separation

```text
mu_l
 -[sum_(u in U)M(j,u)c_u mu_u]/
   [sum_(u in U)M(j,u)c_u]
 >=[(S-I)c]_j/[R(j,l)c_0]
 >0.                                               (12)
```

In particular,

```text
min(mu_r,mu_s)<mu_l,       mu_l>1.                (13)
```

The last inequality uses `mu_r,mu_s>=1`, since the corresponding
right-to-left blocks are nonzero and have no degree-zero layer.

## The opposite-column constraint

The opposite peak inequality supplies a different, not reverse, comparison.
Put

```text
kappa=P(1)(l,l)=-det C(A)[hat l]>=2,
s_l=sum_(p=2)^N(p-1)Z_p(l,l),
A_0=C[U,U],       L_0=L[U,U].
```

The off-target rows of the ordinary and first-moment column identities give

```text
A_0R[U,l]=kappa c,                                (14)

-L_0R[U,l]+kappa ell+(s_l-1)c<=0.                (15)
```

For `j in U`, set

```text
nu_j=(L_0R[U,l])_j/(A_0R[U,l])_j.
```

Then

```text
nu_j>=mu_j+(s_l-1)/kappa.                         (16)
```

Here `s_l>=kappa-1`, so the extra term is nonnegative and is positive
when `kappa>=3` or when the left-peak self-relation filtration is deeper
than the unique quadratic boundary.

The numbers `nu_j` are same-row weighted means of the blocks from `j`
into `U`; they are not weighted means of `mu_r,mu_s`.  Thus (16) does
not reverse (12).

## Boundary

For `N=3`, (6) is a quadratic-layer vanishing and the argument of Claim 208
forces a bipartite quiver.  For `N>=4`, it only kills the last layer toward
`l`; lower paths may remain.  Hence the present constraints do not raise the
universal bound beyond `LL(A)>=5`.

The missing input is now multiplication-sensitive and precise: one would need
a comparison between the column means in (12), the same-row means in (16),
or a bound forcing the top-first condition at both peaks.  Cartan identities
and filtered Euler inequalities alone do not supply such a comparison.

## Canonical implications

- Every higher-Loewy two-plus-one candidate has a top-first peak with a
  complete quadratic-leading same-side relation column.
- That column obeys explicit arrow-capacity inequalities, while the radical
  layers obey two strict directional mean-depth constraints.
- The higher-Loewy escape from Claim 208 is not extra relation multiplicity.
  It consists of lower radical layers and higher Taylor tails of relations
  whose initial forms are already forced quadratic.
