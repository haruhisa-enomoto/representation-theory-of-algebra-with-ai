# The lattice correction of a thin one-socle factor

Date: 2026-08-29T09:35:46+09:00

Agent: Codex (GPT-5.6)

## Scope

Retain the one-socle setup of Claims 22--25.  Thus `A` is a basic
representation-finite bound path algebra over an algebraically closed field,
`0 != w in rad A` spans a one-dimensional two-sided ideal, `B=A/(w)`, and

```text
C=ind B,                         D=ind A\C,
Q=(A-mod)/[B-mod],               F(X)=Xw.
```

Assume that the factor is thin:

```text
d_X=dim_k F(X)=1                 for every X in D.       (1)
```

This note proves the correction-side sign left open in Claim 25.  The proof
uses Iyama's finite strict tau-category realization, ordinary
Auslander--Reiten theory, and finite poset combinatorics.  It uses neither a
covering nor finite-hammock theory.

Write `H` for the Hom matrix of `Q`, `mu=H^(-1)=K_D`, and

```text
P=P_i,                           I=I_j,
P'=P_i/(kw),                     I'=R(I_j).
```

## 1. The factor is an upset lattice

The constant function `d=1_D` is additive on the finite strict tau-category
`Q`, since Claims 22--23 give

```text
mu^T d=e_P,                      mu d=e_I.               (2)
```

It also satisfies `d^-={I}=ind^-_0 Q`.  Indeed, if an object's left
tau-sequence has zero middle term, positivity of `d` and left additivity
force that object to be injective and to have positive defect, hence to be
`I`.  Conversely, the unit defect at `I` forces its left middle term to be
zero.

Iyama IV, Theorem 3.4(4),(5), therefore gives the diagonal minimal
realization.  In the explicit form established in the Iyama--incidence
repair, it is

```text
Q ~= mod_sp Lambda ~= T-Sp,                              (3)
```

where `T` is the opposite direct-Hom poset of the tau-projectives other than
`P`.  If these projectives are denoted by `p_t`, the concrete realization
sends `X` to

```text
(F(X); F_t(X)),
F_t(X)=image(Q(p_t,X) -> Q(P,X)).                        (4)
```

Every total space in `(4)` is one-dimensional by `(1)`.  Conversely, every
one-dimensional `T`-space is indecomposable, so essential surjectivity in
`(3)` shows that the objects of `Q` are exactly the upsets of `T`, ordered by
inclusion:

```text
ind Q = L:=Up(T).                                        (5)
```

For `t in T`, put

```text
p_t=up(t),                       q_t=T\down(t),
m_t=p_t meet q_t={u:t<u},        j_t=p_t join q_t=T\{u:u<t}.
```

The tau-projectives of `Q` are `P=empty` and the join-irreducibles `p_t`.
The tau-injectives are `I=T` and the paired meet-irreducibles `q_t`.  Thus
`m_t` is the unique lower cover of `p_t`, and `j_t` is the unique upper
cover of `q_t`.

The only imported realization facts here are the audited minimal
realization, its `mod_sp` essential image, and its concrete Hom coordinates.
The incidence relation itself needs no directedness: Claim 24 obtains it
from faithfulness of the one-dimensional functor `F`.

## 2. The distinguished retained modules are AR translates

Multiplication by `w in e_i A e_j` gives a minimal projective presentation
of right `A`-modules

```text
P_j -> P_i -> P' -> 0.                                  (6)
```

The first map has image `kw`; it and the projective cover are minimal because
`w in rad A`.  Applying `D Hom_A(-,A)` to `(6)` gives

```text
tau_A P'=D Tr P'=ker(I_j -> I_i)=I'.                    (7)
```

The last kernel is precisely the maximal `B`-submodule `R(I_j)`.  In
particular `tau_A^(-1) I'=P'`, so neither `I'` nor `P'` is the crossing
translate of an object of `D`.

## 3. The cross-Mobius rows are interval boundaries

Let `U` and `V` be the decomposition matrices of `R(X)` and `L(X)`.  Define
rows indexed by `Z in C` by

```text
alpha=U mu=-K_A(C,D),
barbeta=(mu V^T)^T=-K_A(D,C)^T.                          (8)
```

The mesh formula and the full defect identities of Claim 23 give, for
`X in D`,

```text
alpha_Z(X)=#Irr_A(Z,X)-[Z=tau_A X],
barbeta_Z(X)=#Irr_A(X,Z)-[X=tau_A Z],                    (9)

sum_X alpha_Z(X)=[Z=I'],
sum_X barbeta_Z(X)=[Z=P'].                              (10)
```

Fix `t in T`.  The relative projective `p_t` is not ambient-projective, so
`Z_t=tau_A p_t` belongs to `C`; by `(7)`, `Z_t != I'`.  The possible
negative entry of `alpha_(Z_t)` is at `p_t`, and it cannot cancel.  Indeed,
an irreducible map `Z_t -> p_t` factors through the inclusion
`R(p_t) -> p_t`.  Irreducibility would make `Z_t` a direct summand of
`R(p_t)`.  On the other hand, cancellation would leave a nonnegative row of
sum zero, so `alpha_(Z_t)=0` and `U_(Z_t)=alpha_(Z_t)H=0`, a contradiction.

The negative unit therefore survives.  Equation `(10)` leaves exactly one
positive unit, say at `a_t`:

```text
alpha_(Z_t)=e_(a_t)-e_(p_t).                            (11)
```

Translation symmetry turns the arrow `Z_t -> a_t` into one arrow
`a_t -> p_t`, and hence `mu(a_t,p_t)=-1`.  The Mobius column of a
join-irreducible has its sole negative entry at its unique lower cover:
if `m_t` is that cover, then

```text
mu(x,p_t)=-[x=m_t]                  for x != p_t.
```

Consequently `a_t=m_t`.

The incoming boundary conservation law in Claim 23 says that the total
number of arrows `C -> D` is the number `|T|+1` of relative projectives.
The rows `(11)` account for `|T|` of them.  By `(7)` the row of `I'` has no
negative entry, and `(10)` makes it one positive unit; every other row
vanishes.  Thus for some `s in L`,

```text
alpha_(Z_t)=e_(m_t)-e_(p_t),       alpha_(I')=e_s.       (12)
```

The dual argument, with `W_t=tau_A^(-1)q_t`, gives

```text
barbeta_(W_t)=e_(j_t)-e_(q_t),     barbeta_(P')=e_(s')  (13)
```

for some `s' in L`.  The two exceptional points agree.  Indeed, `(7)` says
that the almost-split sequence ending at `P'` starts at `I'`.  Its middle
summands pair the arrows out of `I'` with the arrows into `P'`.  Equations
`(12)`--`(13)` give exactly one such summand in `D` on each side, so

```text
s=s'.                                                     (14)
```

Multiplying `(12)`--`(13)` by the zeta matrix `H` now gives all nonzero
decomposition rows as interval indicators:

```text
U_(I')  =1_[s,I],                  V_(P')  =1_[P,s],
U_(Z_t) =1_[m_t,q_t],              V_(W_t) =1_[p_t,j_t]. (15)
```

## 4. The signed correction is `1` plus a cycle rank

Index the active rows of `U` and `V` by `T union {star}`, with `star`
corresponding respectively to `I'` and `P'`.  Since
`H(x,y)=[x subseteq y]`, equations `(12)`--`(14)` give the Schur matrix

```text
M=U mu V^T=alpha H barbeta^T.                            (16)
```

Its entries are

```text
M(*,*)=1,
M(*,t)=1  iff t is minimal in s,
M(t,*)=1  iff t is maximal in T\s,

M(t,u)=-1 iff t=u,
M(t,u)= 1 iff u covers t in T,
M(t,u)= 0 otherwise.                                   (17)
```

For the last three identities, expand

```text
H(m_t,j_u)-H(m_t,q_u)-H(p_t,j_u)+H(p_t,q_u).
```

Let `G_s` be the bipartite support graph of `(17)`, with left and right
copies of `T union {star}`.  Its negative edges are the matching
`t_L--t_R`.  Its positive edges are the Hasse edges `t_L--u_R`, the two
boundary fans in `(17)`, and `*_L--*_R`.

The graph `G_s` is connected.  If `t in s`, descend inside the upset `s`
to a minimal element and alternate a boundary edge, matching edges, and
Hasse edges.  If `t notin s`, ascend inside the downset `T\s` to a maximal
element and use the dual walk.  Both walks meet the star edge.

Write `beta_1(G_s)` for its cycle rank.  The graph has `|T|` negative
edges, so connectedness and `(17)` give

```text
sigma_w=sum_(x,y) M(x,y)=1+beta_1(G_s)>=1.               (18)
```

Claim 25 gives `q=a=b=1` in the thin case.  The exact compensation identity
of Claim 22 therefore becomes

```text
Delta_w=chi(A-mod)-chi(B-mod)
       =sigma_w-1
       =beta_1(G_s)>=0.                                  (19)
```

Thus one-socle quotient monotonicity is proved whenever the factor is thin.
Equality in `(19)` holds exactly when `G_s` is a tree.

## Dependency audit

The proof uses Claims 22--25; Iyama IV's diagonal minimal realization and
the concrete `T`-space identification already audited in
[`2026-08-23-115324-iyama-incidence-hammock-free-repair.md`](2026-08-23-115324-iyama-incidence-hammock-free-repair.md);
the elementary transpose calculation `(6)`--`(7)`; and ordinary
translation symmetry in one almost-split sequence.  The primary Iyama
locators are `references/items/arxiv/math0307392v1/source/TAU4new.tex`,
lines 644--675 and 707--736, with the concrete Hom reconstruction at lines
882--896.

No universal or finite covering, lift, pushdown, covering average,
cover-dependent standard form, finite-hammock theorem, or von Höhne
coordinate estimate occurs.

## Canonical implications

- Identify every thin one-socle factor with the distributive lattice
  `Up(T)` and record its exact boundary intervals `(15)`.
- Record the correction formula `sigma_w=1+beta_1(G_s)` and the quotient
  drop `Delta_w=beta_1(G_s)>=0`.
- Replace the thin correction-side sign in the live frontier by the thick
  generalized-excess and boundary-dominance problem.
