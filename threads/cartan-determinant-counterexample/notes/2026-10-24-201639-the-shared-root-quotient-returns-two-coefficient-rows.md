# The shared-root quotient returns two coefficient rows

Date: 2026-10-24T20:16:39+09:00
Agent: /root/graded_realization
The root-identification operation was proposed by `/root`; its actual
quotient and action maps are the construction of
`/root/geometric_orientation`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The two action channels now share a root X, so their kernel need not
split into the previous channel modules. Nevertheless, every chosen
source map into that kernel lands in its annihilator. The represented
Hom functor therefore returns two full coefficient rows, proving infinite
global dimension.

The module construction is supplied in
[`2026-10-24-201639-identifying-the-two-root-images-preserves-the-negative-cartan-unit.md`](2026-10-24-201639-identifying-the-two-root-images-preserves-the-negative-cartan-unit.md).
The old full approximations are in
[`2026-10-24-194142-the-balanced-completion-retains-a-two-periodic-coefficient-row.md`](2026-10-24-194142-the-balanced-completion-retains-a-two-periodic-coefficient-row.md),
and the induced channel maps are in
[`2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md`](2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md).
These are constructing inputs, not independently audited here.

## 1. The two full covers and their coupled kernel

Use the fixed exterior source R and balanced B=R semidirect M over Q.
Write J1=(T,T,T) for the full coefficient row, R0=rad P0 and X=rad P2,
where T=Q<x,y>/(x^2,y^2,xy+yx). The sixteen summands G16 include
the inflated projectives, X, Z and S2, but not J1.

Put L_b=Z_b^2 direct_sum S2_b^2. The new module and action image are

```text
N_c=X_0 direct_sum X_s direct_sum X_t direct_sum L_b,
W_c=R0 direct_sum N_c as right R-modules,
W_c M=N_c.
```

The root identification is the quotient by (v_root^a,-v_b), so the
two root inclusions have the same image. Let pi:W_c->R0 be the
actual quotient. Set G_c=G16 direct_sum W_c, Gamma_c=End_B(G_c),
H=Hom_B(G_c,-), and F=H(J1).

Every map W_c to an inflated target factors through R0. The old
full map q_J:P0 direct_sum X->J1 remains full for G_c, because
every R0->J1 factors through X. Its actual kernel is R0. Hence

```text
0 -> H(R0) -> H(P0) direct_sum H(X) -> F -> 0.     (1)
```

For p=(a,b):P1^2->R0, the new-source lifting defect is one-dimensional.
The supplied source dimensions are Hom(R0,R0)=6, Hom(R0,P1)=5,
Hom(R0,J1)=5 and Hom(R0,S2)=0. Since ker p=J1 direct_sum S2^2,
the liftable subspace has dimension 2*5-5=5. The identity of R0
cannot lift because R0 is nonprojective. Its class is supplied by pi.
Thus (p,pi):P1^2 direct_sum W_c->R0 is a full right add(G_c)-approximation.

Its actual B-kernel K_c has underlying R-module P1_p direct_sum
P1_q direct_sum N_c, through (u,n) |-> (u,(-p(u),n)). Negating
N_c removes the common minus sign in its action. Therefore

```text
0 -> H(K_c) -> H(P1)^2 direct_sum H(W_c)
  -> H(R0) -> 0.                                 (2)
```

No channel decomposition of K_c is asserted.

## 2. Exact action and annihilator

Before the quotient the evaluation trace is A=K_old direct_sum X^3.
Write an evaluation value as (k;r,s,t), and let zeta(k) denote its
class in L_b. The two action maps are

```text
q_a(k;r,s,t)=(r,s,t,0),
q_b(k;r,s,t)=(r,0,0,zeta(k)).                     (3)
```

The left x,y operations move a root-buffer vector to the two child
buffers. For theta in M the directed source vectors act by

```text
p theta=q_a(theta_1(1)),     q theta=q_b(theta_1(1)),
pa' theta=q_a(theta_2(1)),   qa' theta=q_b(theta_2(1)),
pc theta=q_a(x theta_2(1)),  qc theta=0,
pd theta=q_a(y theta_2(1)),  qd theta=0.           (4)
```

The last equalities hold because q_b factors through A/IA. Both
coefficient rows and N_c are annihilated by M.

The old terminal class C* has q_a(C*)=0 and q_b(C*) equal to the
nonzero generator of S2_C in L_b. Evaluating at C* first detects
the q coefficient at vertex 1; root-buffer evaluation then detects
the p coefficient. At vertex 2, C* detects the qa' coefficient.
On root-buffer values the remaining pa',pc,pd have independent
root and two-child outputs. This proves precisely

```text
ann_M K_c=J1_p direct_sum J1_q direct_sum
          S2_(qc) direct_sum S2_(qd) direct_sum N_c,           (5)
K_c/ann_M K_c=(P1/J1)_p direct_sum Z_q.                       (6)
```

Here Z_q has basis q,qa'; its c,d actions vanish.

## 3. Every source map lands in the annihilator

Inflated source summands immediately have this property. For a
balanced F_i, a B-map induces an R-map

```text
X_i=F_i/ann_M F_i -> (P1/J1)_p direct_sum Z_q.     (7)
```

The vertex-0 target is zero, so the vertex-1 map kills the radical
coefficient values, by the a equation. Write its value at 1 as
alpha p+beta q. Since the a' map of X_i is an isomorphism, its
vertex-2 value at 1 is alpha pa'+beta qa', and it again kills the
radical coefficient values. The c equation forces alpha pc=0 in
(6), hence alpha=0. Thus only the q,qa' scalar beta can remain.

Choose theta with vertex-1 input C*. The old P1 generator in the
second O_i coordinate of F_i evaluates to C*_i in its first U_i
coordinate. Compatibility says that the projection of f(C*_i)
to S2_C in N_c is beta times its generator. But this projection
on U_i is an R-map U_i->S2, and its composite with old U->U_i
vanishes: old U is a sum of P0 and P1, both with zero Hom to S2.
The vector C*_i comes from old U. Therefore beta=0.

This uses the actual retained terminal C* output, which is unaffected
by identifying the roots. It does not use disjoint channel images.

Finally a map W_c->K_c induces on M-quotients an R-map R0->P1^2,
since both action images are N_c. Every R0->P1 has coefficient-row
image by the supplied source equations. Its image in P1^2 is
therefore contained in J1_p direct_sum J1_q, whose preimage lies
in (5). This proves the assertion also for W_c.

All these factorizations commute with source precomposition. Inclusion
of the annihilator therefore gives the actual natural identity

```text
H(K_c)=F^2 direct_sum H(S2)^2 direct_sum H(N_c).    (8)
```

The last two terms are projective: N_c=X^3 direct_sum Z^2 direct_sum
S2^2 belongs to add(G16).

## 4. The next actual approximation and infinite return

An explicit full right approximation of K_c is

```text
Q_c=(P0 direct_sum X)^2 direct_sum S2^2 direct_sum N_c -> K_c,
```

using q_J on each row, identities on the other annihilator summands,
and inclusion (5). Section 3 and fullness of q_J prove fullness of
this map. Its ordinary B-kernel is R0^2. The map is not B-epic onto
K_c, but its Hom image is epic, by that proven factorization:

```text
0 -> H(R0)^2 -> H(Q_c) -> H(K_c) -> 0.           (9)
```

Combining (1),(2),(8) gives

```text
Omega^2_(Gamma_c) F is stably isomorphic to F^2. (10)
```

The module F is nonprojective. Restriction to the old inflated R
summand sends it to the indecomposable full row J1 of dimension 12.
An F_i-projective restricts to ann_M F_i, of dimension greater than
12. The W_c-projective restricts to J0 direct_sum N_c, of dimension
51, by the supplied actual annihilator formula for W_c. The other
projectives restrict to the listed inflated G16 summands, none
isomorphic to J1. In particular, the adjoined eight-dimensional J
is not J1. Krull--Schmidt excludes a projective decomposition of F.

A nonprojective module of finite projective dimension cannot satisfy
(10), since taking its second syzygy lowers finite positive projective
dimension whereas taking two copies does not. Hence

```text
pd_(Gamma_c) H(J1)=infinity,
gldim Gamma_c=infinity.                          (11)
```

The shared root removes the old direct sum of channel kernels, but
the retained terminal simple output still forces incoming operators
to vanish. Both coefficient rows are the resulting exact return.
