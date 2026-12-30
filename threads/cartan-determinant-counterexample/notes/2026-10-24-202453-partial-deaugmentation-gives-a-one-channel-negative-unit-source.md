# Partial deaugmentation gives a one-channel negative-unit source

Date: 2026-10-24T20:24:53+09:00
Agent: /root and /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The parent proposed replacing the augmented h1 chain of E by the
two-dimensional coefficient row T/xT. The resulting ordinary module
has a nonsplit restriction over h1. A single actual evaluation channel
then makes it a noninflated B-module W_y with alpha=beta=1. Thus it
gives a new basic seventeen-simple algebra of Cartan determinant -1.
Unlike the preceding fixed actions, its annihilator admits a map from
P1 whose image in rad P0 is the directed b arrow. The separate kernel
continuation nevertheless finds a Qa return; that proof is attributed
at the end and is not inferred from this eligibility calculation.

## 1. The actual replacement module

Use the fixed exterior source R and balanced B=R semidirect M. Put

```text
T=Q<x,y>/(x^2,y^2,xy+yx), z=xy,
H=T/xT, J_y=(H,H,H), Q=Q_a.
```

The row J_y has a,a' identities, b,c zero and d right multiplication
by y. The coefficient ideal J_R acts by zero. Its radical row is the
identity chain k y at all three vertices, and

```text
0 -> Q --y--> J_y -> Q -> 0                     (1)
```

is nonsplit: a lift of the unit chain has nonzero d image y, whereas
d kills Q.

Take the usual projective presentation

```text
p=(a,b):P1_p plus P1_q -> R0=rad P0,
ker p=L0=J1 plus S2_c plus S2_d,
```

with inclusion

```text
kappa(z_1j(t))=(-z_1j(xt),z_1j(t)),
kappa(c)=(-z_12(1),c),
kappa(d)=(-z_12(y),d).
```

Push out along f_y:L0->J_y plus Q_h2, where f_y is the coefficient
quotient J1->J_y on the first summand, takes c to h2_2 and kills d.
Explicitly,

```text
W_y=(J_y plus Q_h2 plus P1^2)/{(f_y(v),-kappa(v))}.            (2)
```

This gives actual exact sequences

```text
0 -> J_y plus Q_h2 -> W_y --pi--> R0 -> 0,
0 -> Q --y_h1--> W_y --eta--> E -> 0.            (3)
```

The second sequence applies the augmentation H->Q on h1 and fixes
p,q,h2. Its restriction over Q_h1 in E is exactly (1), so it is
R-nonsplit in the load-bearing h1 direction.

The complete replacement relations are

```text
q z_1j(t)=p z_1j(xt)+h1_j(t mod xT),
q c=p z_12(1)+h2_2,
q d=p z_12(y).                                  (4)
```

At the three vertices a basis is

```text
vertex0: p_0(T), h1_0(H), h2_0;
vertex1: p_1(T), h1_1(H), h2_1,p,q;
vertex2: p_2(T), h1_2(H), h2_2,pa',pc,pd,qa'.
```

Thus dimvec W_y=(7,9,11) and dim W_y=27. The pi map in (3)
takes p to a, q to b and kills both h rows.

## 2. The one-channel evaluation map

The exact tensor presentation from
[2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md](2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md) is

```text
E tensor_R M=A_p plus C,
C=(A_q plus F_h2)/((xv,-tau(v)),(yv,0)).
```

The actual quotient of the old strict kernel supplies the surjection

```text
psi:A -> A/IA -> J1,
```

which takes theta_j(1), the old free coefficient orbit at j, to j.
Compose it with the augmentation J1->Q. Define

```text
nu:E tensor_R M -> Q,
nu(a_p,c)=epsilon_row(psi(a_p)).                 (5)
```

It is an actual surjective right-R map. The C summand maps to zero,
so no compatibility of an unspecified F component is being assumed.
Using the kernel inclusion y_h1 in (3), set

```text
w theta=y_h1 nu(eta(w) tensor theta).            (6)
```

This is an ordinary B-action. R-linearity follows from the tensor
map; its image lies in ker eta and a second M action is zero. Its
image and quotient are exactly

```text
W_y M=Q_yh1, W_y/W_y M=E.                       (7)
```

Only p and pa' have nonzero action. For a free vertex-1 or vertex-2
evaluation value v, their outputs are the corresponding components
of y_h1 epsilon_row psi(v). The q and qa' outputs are zero because
they lie in the C channel. Both h rows and all coefficient vectors
are killed; pc,pd are killed since psi(xA)=psi(yA)=0.

## 3. The exact annihilator and its noncoefficient map

The annihilator D=ann_M W_y is the span of every displayed basis
vector except p and pa'. Its dimension vector is

```text
dimvec D=(7,8,10).                              (8)
```

It is important that D is not annihilated by J_R. The vectors q,qa'
belong to D, and their coefficient products are the nonzero relations
in (4). In particular

```text
P1 -> D, e1 |-> q                               (9)
```

is an actual B-map from the inflated projective. Its composite with
pi takes e1 to b. Thus the new source has the noncoefficient lift
which the earlier fixed-action obstruction excluded.

The coefficient-annihilated submodule of D is

```text
ann_(J_R) D=J1_p plus J_y,h1 plus Q_h2 plus S2_pc plus S2_pd. (10)
```

The q coefficient cannot occur in a J_R-annihilated vector at
vertex1: its product by z_1j(1) has the independent p_j(x) and h1_j(1)
terms. The same observation handles qa' at vertex2. This proves
(10) directly from (4).

## 4. All incoming evaluation operators vanish

Inflated G16 sources map into D. For a balanced source F_i, an induced
operator has the form

```text
X_i=F_i/ann_M F_i -> W_y/D=Z_p.
```

It is its augmentation scalar mu. Evaluate at an element theta with
free vertex-1 value theta_j(1), the old P1 coefficient vector j in A.
The first U_i maps into D. After precomposition by U->U_i, the old
P1 generator has some image w in D e1. All terms of w except its q
coefficient kill J_R. If that coefficient is lambda, its product by
the coefficient parameter t is

```text
lambda (p_j(xt)+h1_j(t mod xT)).                 (11)
```

Compatibility with theta requires (11) to equal

```text
mu epsilon(t)y_h1,j.
```

At t=1 the p_j(x), h1_j(1), and h1_j(y) vectors are independent.
Thus lambda=mu=0. This argument uses the actual nonzero J_R action
of D rather than applying the old annihilator-vanishing hypothesis.
Consequently every incoming map from G16 lands in D, and inclusion
gives the natural equality

```text
Hom_B(G16,W_y)=Hom_B(G16,D).                     (12)
```

## 5. The exact orientation pair

For an inflated target V the actual incoming pairing is

```text
alpha(V)=dim V0-dim V1-h(Y,V)
         +2h(Z,V)-3h(J,V)+2h(X,V).
```

Here Y=P0/aP1 and J=(I/I^2,T/I^2,T/I^2). The a map of D at
vertex0 is injective, so h(Y,D)=0. Since Z,J,X are killed by J_R,
their maps into D land in (10). Their a' maps are surjective, so
the two independent terminal S2 summands in (10) contribute no maps.
The remaining counts are

```text
              J1_p    J_y,h1    Q_h2    total
h(Z,-)          1        1        1       3
h(J,-)          3        2        1       6
h(X,-)          4        2        1       7.
```

The J_y entries follow from the actual two-dimensional right-T
quotient H: its socle is ky, every parameter in H defines an X map,
and z acts by zero so every such map also factors J. The J1 entries
are the regular coefficient parameters and their I annihilator;
the Q entries are the augmentation maps.

By (8),(12), therefore,

```text
alpha(W_y)=alpha(D)=7-8+2*3-3*6+2*7=1.           (13)
```

Every map to an inflated target factors (7). The outgoing pairing
uses only inflated targets, hence

```text
beta(W_y)=beta(E)=1.                            (14)
```

Both values use actual module maps; no additivity of alpha across
the nonsplit extension (3) is assumed.

## 6. Basicness and the negative-unit source

The map End_B(W_y)->End_R(E) has square-zero kernel, because a map
in that kernel has image in W_y M and kills W_y M. Its image is a
unital subalgebra of the split local End_R(E); therefore End_B(W_y)
is local with residue Q. Thus W_y is split indecomposable. It is
new relative to G16 by its nonzero M-action and dimension 27.

The exact bordered Cartan identity now gives

```text
End_B(G16 plus W_y) is split basic with seventeen simples,
det C(End_B(G16 plus W_y))=-alpha(W_y)beta(W_y)=-1.             (15)
```

This proves eligibility. It does not prove finite global dimension.
The new map (9) changes the radical approximation: the old b component
can now factor W_y, while the detected p component remains separate.
The ensuing actual kernel analysis is the distinct constructing task
of `/root/graded_realization`, in
[2026-10-24-202453-the-partially-deaugmented-source-retains-the-second-chain-return.md](2026-10-24-202453-the-partially-deaugmented-source-retains-the-second-chain-return.md).
That continuation proves a surviving Q_h2 return and infinite global
dimension. Its conclusion is preserved with that provenance, not
independently audited here.

No further source variation, canonical edit, or Git operation is part
of this scratch proof.
