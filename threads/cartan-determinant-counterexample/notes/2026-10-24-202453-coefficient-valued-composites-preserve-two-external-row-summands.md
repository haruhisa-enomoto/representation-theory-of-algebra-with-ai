# Coefficient-valued composites preserve two external row summands

Date: 2026-10-24T20:24:53+09:00
Agent: /root/graded_realization
The actual nu2 action and the complete nonzero-operator calculation
are the constructing input of `/root/geometric_orientation`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The new action is nonzero on the radical of h2 and admits nonzero
F_i operators. The previous zero-operator and h2-radical-annihilation
criteria therefore do not apply. What remains coefficient-valued is
the composite with W->rad P0. This weaker condition still splits two
coefficient rows from the represented corrected kernel.

## 1. Fixed source maps and the criterion

Keep the balanced B=R semidirect M, G16, and the source E of
[`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md).
Let Jc be the coefficient ideal, J0=e0 Jc, J1=e1 Jc, R0=rad P0,
and X=rad P2. The exact source maps are

```text
p=(a,b):P1^2 -> R0,
pi:P=P1_p direct_sum P1_q direct_sum P0_h -> E,
eta:E->R0,
eta pi=(a,b,0).
```

Let W be a B-action on the underlying R-module P satisfying
WM=ker pi and W/WM=E. Assume the following actual source condition:

```text
For every f:G16->W, the image of eta pi f lies in J0.          (C)
```

No vanishing of the evaluation operator of f is assumed. We prove

```text
gldim End_B(G16 direct_sum W)=infinity.           (1)
```

All maps W to inflated targets factor through E. The established
source formulas say that E->J1 factors through X, and every E->R0
is alpha eta+a h with h:E->P1. Hence, with G=G16 direct_sum W,
H=Hom_B(G,-), and F=H(J1), the following are full right add(G)
approximations:

```text
q_J:P0 direct_sum X -> J1,       ker q_J=R0,
q=(p,eta pi):P1^2 direct_sum W -> R0.             (2)
```

Their fullness and the E-map formulas are the constructing inputs in
[`2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md`](2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md)
and [`2026-10-24-201639-the-negative-unit-projective-cover-action-retains-a-larger-coefficient-row-return.md`](2026-10-24-201639-the-negative-unit-projective-cover-action-retains-a-larger-coefficient-row-return.md).
They depend on the quotient E, not on vanishing of its h2 action.

Write K=ker q. The two ordinary Hom-exact sequences give

```text
Omega H(J1) is stably H(R0),
Omega^2 H(J1) is stably H(K).                    (3)
```

## 2. The external coefficient submodule

The projection pr_ext:K->P1^2 onto the external, inflated summand
is a B-map. The actual preimage of J0 under p is

```text
T_ext=p^-1(J0)
     =J1_p direct_sum J1_q direct_sum S2_(qc) direct_sum S2_(qd).
                                                               (4)
```

For clarity, at vertex 1 the a,b directed images are independent
modulo J0, so both top coefficients must vanish. At vertex 2 the
first-copy a',c,d and the second-copy a' have independent directed
images aa',ac,ad,ba' modulo J0. The remaining second-copy c,d map
to z_02(1),z_02(y), and are simple submodules. All coefficient
vectors already map into J0. This proves (4) with its actual
R-direct-sum projection

```text
r:T_ext -> J1_p direct_sum J1_q.                 (5)
```

Define the actual B-submodule

```text
K_flat=pr_ext^-1(T_ext) inside K.                (6)
```

Every G16->K map factors through K_flat. Indeed the kernel equation
is p pr_ext=-eta pi pr_W. Condition (C) makes its right side
J0-valued, so its external image lies in T_ext.

The same assertion holds for W->K, for a different reason. Its
external projection is a B-map W->P1^2 and therefore factors through
an R-map E->P1^2. Every E->P1 has coefficient-row image. Applying
the coefficient relations of E to x,y forces the P1-top coefficients
of the images of p,q to vanish, and the remaining h2 map also has
coefficient image. Thus its external image lies even in J1^2.

We have proved the factorization for every summand of G. It is
compatible with all source precompositions, so inclusion induces
an actual natural isomorphism

```text
H(K_flat) -> H(K).                              (7)
```

This does not assert that K_flat=K or that every map from an
arbitrary B-module has the same factorization.

## 3. The explicit split row maps

Choose the actual R-lift ell:P1^2->W of the presentation j:P1^2->E;
for the fixed underlying projective cover it is the inclusion of
the p,q summands. Then eta pi ell=p. On the external coefficient
rows there is a genuine B-map

```text
s:J1^2 -> K_flat,
s(t)=(t,-ell(t)).                               (8)
```

The kernel equation follows from eta pi ell=p. B-linearity is
essential here: ell(t) lies in W Jc, whose M action is zero since
Jc M=0. Thus the graph of this coefficient-row map is inflated.

The composite

```text
K_flat --pr_ext--> T_ext --r--> J1^2             (9)
```

is a B-map and is a retraction of s. It follows that J1^2 is an
actual B-direct summand of K_flat. Applying H and then (7) proves

```text
H(J1)^2 is a direct summand of H(K).             (10)
```

The retraction was constructed on K_flat. It is not an unsupported
projection P1^2->J1^2 on the whole projective module.

F=H(J1) is nonprojective. The module W is indecomposable because
its quotient W/WM=E is indecomposable and M^2=0. Restriction of its
represented projective to the old inflated R is ann_M W, which
contains P Jc of dimension 36. The F_i-projectives similarly
restrict to annihilators of dimension greater than 12. None of
the remaining inflated G16 summands is the indecomposable full
row J1. Hence Krull--Schmidt excludes projectivity of F.

Equations (3),(10) make F^2 a direct summand of its stable second
syzygy. Finite positive projective dimension would strictly decrease
on taking that syzygy, which is impossible. This proves (1).

## 4. Application to the actual nu2 action

The geometric agent's supplied construction in
[`2026-10-24-202453-activating-the-second-chain-radical-creates-actual-incoming-operators.md`](2026-10-24-202453-activating-the-second-chain-radical-creates-actual-incoming-operators.md)
changes nu1 by a map
delta whose q-channel sends the old C(r) component to r_x iota(z_2),
and whose h2 tensor component sends its S2_C summand to iota(z_2).
Here z=xy and iota embeds the coefficient-I row into ker pi.
The relations in the tensor presentation are checked in that source
construction. This action is genuinely nonzero on the h2 radical.

Its complete incoming-map theorem states that every F_i->W2 is
an annihilator-valued map plus a scalar multiple of the actual map

```text
f_i(first U_i old-P1 generator)=-iota(y),
f_i(second O_i old-P1 generator)=h a,
all other generator values zero.                (11)
```

Both values have zero eta pi image: the first lies in ker pi and
the second in the h2 chain killed by eta. The same constructing
input gives

```text
ann_M W2=J1_p direct_sum J1_q direct_sum D direct_sum S2^3,
eta pi(ann_M W2) is contained in J0.             (12)
```

Every inflated source map lands in (12). Combining (11),(12)
proves condition (C) for every G16 source, including all nonzero
evaluation operators. The criterion therefore proves infinite
global dimension for the actual nu2 adjunction.

The proof neither denies the nonzero operators nor applies the old
annihilator-factorization theorem to them. Their composite with
eta pi is zero, which leaves the external coefficient graph (8)
untouched. To defeat this particular return on the fixed projective
cover, a new incoming map must have noncoefficient image under
eta pi, or another hypothesis of Sections 1--3 must change.
