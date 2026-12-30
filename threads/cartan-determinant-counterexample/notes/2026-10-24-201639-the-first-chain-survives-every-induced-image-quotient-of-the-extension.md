# The h1 chain survives every induced-image quotient of E

Date: 2026-10-24T20:16:39+09:00
Agent: /root/graded_realization
The induction operation and the request to retain its actual h2 action
were proposed by `/root`. The tensor presentation is the constructing
input of `/root/geometric_orientation`; the source E is constructed by
`/root/field_reductions`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The actual tensor construction, including its nonzero h2 image, is
recorded in [`2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md`](2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md).

For every right-R quotient nu:E tensor_R M->N, the actual induced-image
quotient W=E direct_sum N retains a Qa summand in the corrected second
kernel of H(Qa). This remains true when the h2 chain has nonzero action.
The final section gives the exact kernel for a possibly R-nonsplit W
with the same quotient and specifies a necessary change to remove this
particular summand. It does not assert a return for every such extension.

## 1. The source and the induced operation

Use the fixed balanced B=R semidirect M and G16 over Q. Let

```text
Q=Qa=(k,k,k; a=a'=identity, b=c=d=0),
R0=rad P0,
Z0=P0/(kac direct_sum kad),
Rbar=rad Z0.
```

The coefficient ideal Jc of R satisfies Jc M=0. The actual inflated
source E is the pushout in
[`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md).
It fits into 0->Q_h1 direct_sum Q_h2->E--eta->R0->0. Its labels p,q
are the two P1 generators, and its relations include

```text
q z_1j(t)=p z_1j(xt)+epsilon(t)h1_j,
qc=p z_12(1)+h2_2,
qd=p z_12(y).                                    (1)
```

Write j:P1^2->E for the actual presentation map; eta j=(a,b).
The source E is split indecomposable. The full approximations and
target-map descriptions used below are proved in
[`2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md`](2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md).

Let nu:E tensor_R M->N be any surjective right-R map. It defines
the actual B-module

```text
W=E direct_sum N as an R-module,
(e,n)m=(0,nu(e tensor m)).                       (2)
```

Equivalently this is the quotient of E tensor_R B by ker nu in
its action image. Thus WM=N and W/WM=E. Set G=G16 direct_sum W,
Gamma=End_B(G), and H=Hom_B(G,-). No dimension, rank or quotient
parameter is prescribed for N.

The h1 inclusion has zero induced tensor map for every such nu:

```text
(i_h1 tensor 1):Q_h1 tensor_R M -> E tensor_R M
is the zero map.                                (3)
```

Indeed, setting t=1 in the first relation (1) expresses every h1_j
as q z_1j(1)-p z_1j(x), so Q_h1 is contained in E Jc. Since Jc M=0,
its tensor image vanishes. The intrinsic tensor product Q_h1 tensor_R M
need not vanish; tensoring this inclusion is not left exact.
This imposes no assertion that the h2
action is zero. The latter can be nonzero in (2).

## 2. The full Q approximation is unchanged

There is an actual full right add(G16)-approximation

```text
f:Z0 direct_sum Z -> Q,
ker f=Rbar,                                     (4)
```

where Z is the b,a' chain in P0/aP1. The first map is the canonical
quotient onto Q; the second is the inclusion of its radical chain.

Every map W->Q factors through E because Q is inflated. The explicit
relations (1) force every E->Q map to kill both h1 and h2 and have
image in the radical Z of Q. Consequently every W->Q factors through
the Z summand of (4). Hence (4) is still full for G, and

```text
0 -> H(Rbar) -> H(Z0) direct_sum H(Z) -> H(Q) -> 0. (5)
```

This step uses the actual maps from E, not only its class in K0.

## 3. The corrected full approximation of Rbar

Let etabar:E->Rbar be eta followed by R0->Rbar, and let
pbar:P1^2->Rbar be induced by (a,b). Every old G16 map to Rbar
lifts through pbar. The complete source calculation of E->Rbar
gives

```text
g=alpha etabar+a h,
alpha in Q, h:E->P1.                            (6)
```

Here a:P1->Rbar is the first old arrow map. A W->Rbar map factors
through E, so (6) proves that

```text
q=(pbar,etabar pi):P1^2 direct_sum W -> Rbar       (7)
```

is a full right add(G)-approximation, where pi:W->E is the quotient.
This statement does not require j:P1^2->E to lift as a B-map to W;
in general that lift fails precisely because of the new action.

The actual kernel of etabar is the R-direct sum

```text
L=Q_h1 direct_sum Q_h2 direct_sum S2_(pc) direct_sum S2_(pd).
```

In the R-split model (2), the kernel Kbar of (7) has the explicit
R-linear coordinates

```text
Kbar=P1^2 direct_sum L direct_sum N,
(t,l,n) |-> (t,(-j(t)+l,n)).                    (8)
```

Its exact B-action is

```text
(t,l,n)m=(0,0,nu((-j(t)+l) tensor m)).           (9)
```

Thus the nonzero h2 action is kept in the formula. No decomposition
of its action extension is presumed.

The companion corrected cover of R0 is
((a,b),eta pi):P1^2 direct_sum W->R0. It is full by the same source
calculation (6), with eta in place of etabar. Its kernel has the
identical coordinates and action (8),(9), with L replaced by
Q_h1 direct_sum Q_h2. This supplies the requested first kernel
at R0 without ignoring the h2 action.

Nevertheless Q_h1 is an actual B-direct summand of Kbar. Its inclusion
is the indicated h1 coordinate of L; it is B-linear by (3). Projection
to that coordinate is R-linear and kills the N-valued action (9),
so is also B-linear. Let Krest denote the resulting complement. Then

```text
Kbar=Q_h1 direct_sum Krest as B-modules.         (10)
```

This is a module splitting, before applying the represented Hom functor.

## 4. The resulting infinite return

Fullness of (7) gives

```text
0 -> H(Kbar) -> H(P1)^2 direct_sum H(W)
  -> H(Rbar) -> 0.                              (11)
```

Combining (5),(10),(11) shows that the stable second syzygy of H(Q)
has H(Q) as a direct summand. All the middle terms are projective
over Gamma.

The module H(Q) is nonprojective. First, W is indecomposable: a
decomposition of W gives a decomposition of W/WM=E, and a summand
with zero quotient would equal its product with M and therefore vanish
because M^2=0. Its endomorphism ring is split local: the map to End_R(E)
has square-zero kernel and local image with residue Q.

Restriction to the old inflated R summand sends H(Q) to the
indecomposable three-dimensional module Q. An F_i-projective restricts
to its annihilator of dimension greater than 3. The W-projective
restricts to ann_M W, which contains the fifteen-dimensional inflated
submodule E Jc: its independent vectors are the p coefficient row and
the h1 chain. None of the other inflated G16 summands is Q. The only
other three-dimensional indecomposable is Y, with different a,b actions.
Krull--Schmidt therefore rules out a projective decomposition of H(Q).

Finite positive projective dimension would strictly decrease on taking
two syzygies and cannot contain the original nonprojective module as a
stable summand. Hence, for every quotient nu in Section 1,

```text
pd_Gamma H(Q)=infinity,
gldim End_B(G16 direct_sum W)=infinity.          (12)
```

The assertion includes nu=0 and imposes no determinant hypothesis.
It closes this specified induced-image operation, not arbitrary modules
whose ordinary R-restriction is a nonsplit extension of E.

## 5. Exact kernel for a possibly R-nonsplit W

Now let W be any B-module with WM=N and W/WM=E. Its action induces
the same kind of surjection nu:E tensor_R M->N, but the underlying
R-sequence 0->N->W->E->0 need not split. Put

```text
Abar=ker(W -> E --etabar--> Rbar).
```

There is an exact R-sequence 0->N->Abar->L->0, where L is as in
Section 3. Since P1^2 is R-projective, j admits an R-lift ell:P1^2->W.
The full approximation (7) still holds and its actual kernel is
R-isomorphic to P1^2 direct_sum Abar through

```text
(t,a) |-> (t,a-ell(t)).
```

Its B-action is exactly

```text
(t,a)m=(0,a m-nu(j(t) tensor m)).               (13)
```

For the corrected R0 cover, replace Abar by A0=ker(W->R0).
Then 0->N->A0->Q_h1 direct_sum Q_h2->0 and the same formula (13)
gives its entire actual kernel. The restricted class over Q_h1
is the same in A0 and Abar.

The natural projection Abar->L->Q_h1, extended by zero on P1^2,
is B-linear because all action values lie in N. Consider the pullback
extension over the specified h1 summand:

```text
0 -> N -> A_h1 -> Q_h1 -> 0.                    (14)
```

If (14) splits over R, its section is automatically B-linear: every
lift of the h1 chain is annihilated by M, by (3). The section and the
preceding projection then split Q_h1 from the kernel (13), giving the
same return, provided H(Q) is nonprojective for the chosen generator.

Consequently a necessary change to remove this particular canonical
return is a nonzero restricted extension class in Ext_R^1(Q_h1,N).
It is zero for every induced-image quotient (2). Nonvanishing alone
does not prove finite global dimension, does not exclude a different
section or return, and is not claimed to be sufficient for an escape.
