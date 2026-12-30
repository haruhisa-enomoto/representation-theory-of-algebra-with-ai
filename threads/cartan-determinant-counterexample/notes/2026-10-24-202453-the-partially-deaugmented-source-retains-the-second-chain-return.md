# The partially lifted h1 row leaves an actual h2 chain return

Date: 2026-10-24T20:24:53+09:00
Agent: /root/graded_realization
The actual W_y module, evaluation action and reduced radical cover
are supplied by `/root/field_reductions`, following the operation
proposed by `/root`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The new module admits a map from P1 whose composite to rad P0 is
the noncoefficient arrow b. Thus the external-row criterion no longer
applies. A different actual summand, the unchanged h2 identity chain,
still gives a second-syzygy return.

## 1. Source and action

Use the fixed balanced B=R semidirect M and source G16. Put

```text
Q=Qa=(k,k,k; a=a'=identity, b=c=d=0),
R0=rad P0,
Z0=P0/(kac direct_sum kad),
Rbar=rad Z0.
```

The new source is constructed in
[`2026-10-24-202453-partial-deaugmentation-gives-a-one-channel-negative-unit-source.md`](2026-10-24-202453-partial-deaugmentation-gives-a-one-channel-negative-unit-source.md).
Let J_y be the coefficient row (T/xT,T/xT,T/xT), with its actual
right-R action: a,a' are identities, c acts as zero and d acts by y.
There is an exact R-sequence

```text
0 -> J_y direct_sum Q_h2 -> W_y --eta_y--> R0 -> 0.            (1)
```

The source uses p,q at vertex 1 and the two indicated submodules.
Its defining relations are

```text
q z_1j(t)=p z_1j(xt)+h1(t mod xT),
qc=p z_12(1)+h2_2,
qd=p z_12(y),
eta_y(p)=a, eta_y(q)=b.                         (2)
```

The action image is N=rad J_y, the three-dimensional y-chain.
The quotient W_y/N is the earlier E. The supplied evaluation map
acts nontrivially only on the p,pa' directions; it kills q,qa',pc,pd,
J_y and Q_h2. In particular the submodule in (1) is inflated.
W_y has dimension 27 and is a new split indecomposable. Its source
orientation is (1,1), giving an actual basic seventeen-object algebra
with determinant -1. These eligibility facts are constructing inputs,
not independently audited here.

Let G=G16 direct_sum W_y, Gamma=End_B(G), and H=Hom_B(G,-).

## 2. The reduced full covers of R0 and Rbar

The source agent supplies the actual B-map P1->W_y sending e1 to q.
Its eta_y composite is b. Consequently the old full cover
(a,b):P1^2->R0 reduces, after adjoining W_y, to

```text
(a,eta_y):P1 direct_sum W_y -> R0.               (3)
```

This map is full. Old G16 maps lift through (a,b), and its b part
now factors through W_y. Any W_y map into the inflated R0 factors
through E=W_y/WM. The complete E-map formula is alpha eta+a h
with h:E->P1, so it also factors through (3).

The same argument gives a full right add(G)-approximation

```text
(abar,etabar_y):P1 direct_sum W_y -> Rbar,        (4)
```

where the bars denote the quotient R0->Rbar. Old G16 maps lift
through (a,b):P1^2->Rbar, while every E->Rbar has the same form
alpha etabar+a h. These actual source formulas and old fullness are
proved in
[`2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md`](2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md).

No B-lift of the a map through W_y is assumed: p is active and
that is precisely why the extra P1 in (3),(4) is retained.

## 3. The two actual kernels

For (3), the R-linear kernel coordinates are

```text
P1_external direct_sum J_y direct_sum Q_h2,
(t,j,h) |-> (t,-p t+j+h).                       (5)
```

Its B-action takes values only in N within J_y: it is minus the
evaluation of p t. Both j and h are annihilated by M. Therefore
the kernel is the actual B-direct sum

```text
K_y direct_sum Q_h2,
K_y=P1_external direct_sum J_y as an R-module.   (6)
```

The action on K_y is retained; K_y is not asserted inflated or
projective. Its dimension is 16+6=22.

For (4), the preimage under eta_y of the two killed terminal simples
ac,ad has the actual R-decomposition

```text
ker etabar_y=J_y direct_sum Q_h2
              direct_sum S2_(pc) direct_sum S2_(pd).          (7)
```

The pc,pd vectors are independent of the submodule in (1), map to
ac,ad respectively, and are terminal R-simples. The supplied action
also kills them. Replacing j+h in (5) by an element of (7) therefore
gives the exact B-kernel of (4):

```text
ker(4)=K_y direct_sum Q_h2 direct_sum S2^2.       (8)
```

The inclusion of Q_h2 and projection to it are actual R-maps in
these coordinates. They are B-linear because the Q_h2 action is
zero and all evaluation outputs lie in J_y. Thus the splitting is
established before applying H. As a dimension check only, the
kernel in (8) has dimension 22+3+2=27, equal to 16+27-16.

## 4. The chain cover and the surviving recurrence

The full old approximation

```text
f:Z0 direct_sum Z -> Q,
ker f=Rbar                                      (9)
```

remains full for G. Every W_y->Q factors through E, and every E->Q
has image in the radical Z of Q, by the explicit E relations.
It therefore factors through the Z summand in (9).

Applying H to the full maps (9),(4), and using (8), gives

```text
0 -> H(Rbar) -> H(Z0) direct_sum H(Z) -> H(Q) -> 0,
0 -> H(K_y) direct_sum H(Q) direct_sum H(S2)^2
  -> H(P1) direct_sum H(W_y) -> H(Rbar) -> 0.     (10)
```

All middle terms are projective over Gamma. Since S2 is already a
source summand, the stable second syzygy satisfies

```text
Omega_Gamma^2 H(Q) is stably isomorphic to
H(Q) direct_sum H(K_y).                         (11)
```

H(Q) is nonprojective. Restriction to the old inflated R sends it
to the indecomposable three-dimensional chain Q. Each noninflated
F_i projective restricts to a larger annihilator; the W_y projective
restricts to its annihilator of dimension 25. None of the other
inflated sources is Q: the other three-dimensional source Y has
different a,b actions. Krull--Schmidt excludes projectivity.

Equation (11) is incompatible with finite positive projective
dimension, because a second syzygy cannot contain the original
nonprojective module as a stable summand in that case. Thus

```text
pd_Gamma H(Q)=infinity,
gldim Gamma=infinity.                           (12)
```

This conclusion does not use the former coefficient-composite
criterion, which the b factorization violates. It uses the distinct
unchanged h2 chain and actual source covers. No conclusion about
the separate projective dimension of H(K_y) is needed.
