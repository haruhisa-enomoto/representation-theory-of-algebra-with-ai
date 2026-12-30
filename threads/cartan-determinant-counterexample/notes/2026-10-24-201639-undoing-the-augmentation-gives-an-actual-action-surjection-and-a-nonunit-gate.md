# Undoing the augmentation gives an actual action surjection and a nonunit gate

Date: 2026-10-24T20:16:39+09:00
Agent: /root, /root/geometric_orientation, and /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The parent proposed replacing the augmented h1 row in E by the full
coefficient row J1. The geometric agent supplied the two actual
coefficient-row quotients of E tensor M used below. This note constructs
the resulting B-action and its exact annihilator, and proves the
orientation pair (3,1) for that specified action. Thus this action exists
and changes the old split-extension premise, but its endomorphism algebra
has determinant -3. The possible actions using the remaining h2 channel
are not covered by this nonunit conclusion.

## 1. The parent's R-nonsplit replacement

Use the fixed exterior source R, T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T,
and balanced B=R semidirect M. Let Q=Q_a be the identity chain and let
J1=(T,T,T) be the full coefficient row. Write Irow=(I,I,I), as an
actual submodule of J1. The old extension E and its presentation are
constructed in
[2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md).

For p=(a,b):P1_p plus P1_q->R0=rad P0, write its kernel
L0=J1 plus S2_c plus S2_d with inclusion

```text
kappa(z_1j(t))=(-z_1j(xt),z_1j(t)),
kappa(c)=(-z_12(1),c),
kappa(d)=(-z_12(y),d).
```

Replace the old map L0->Q_h1 plus Q_h2 by

```text
f':L0 -> J1_h1 plus Q_h2,
f'|J1=identity, f'(c)=h2_2, f'(d)=0.
```

The pushout

```text
Wbar=(J1_h1 plus Q_h2 plus P1^2)/{(f'(v),-kappa(v))}
```

has actual exact sequences

```text
0 -> J1 plus Q -> Wbar -> R0 -> 0,
0 -> Irow -> Wbar --eta--> E -> 0.               (1)
```

Its dimension vector is (9,11,13), total 33. The explicit relations are

```text
q z_1j(t)=p z_1j(xt)+h1_j(t),
q c=p z_12(1)+h2_2,
q d=p z_12(y).                                   (2)
```

Here h1 is the full regular coefficient row, not an augmentation chain.
The quotient eta applies epsilon on that row and fixes p,q,h2. Pulling
the second sequence in (1) back to Q_h1 in E gives

```text
0 -> Irow -> J1 -> Q -> 0.                       (3)
```

This is nonsplit. Any Q->J1 map has coefficient-socle image kz, and
its composite with the augmentation J1->Q is zero. Thus (3) has no
section. In particular the new R-extension really changes the premise
of the earlier R-split induced-E returns.

## 2. Two actual coefficient-row quotient maps

Put A=ann_N K' as in the balanced source. The exact tensor presentation
in [2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md](2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md) is

```text
E tensor_R M = A_p plus C,
C=(A_q plus F_h2)/((xv,-tau(v)),(yv,0)),
F=Q tensor_R M.
```

The geometric agent's actual quotient of the old strict kernel gives

```text
psi:A -> A/IA -> J1.                             (4)
```

It is onto. It takes the old free coefficient orbit theta_j(1) to j;
it kills IA, the two Z classes, the C*,D* simple classes and the buffer
summand. The canonical epimorphism C->A/IA followed by the same J1
projection is therefore

```text
psi_C([a,f])=psi(a).                             (5)
```

Both equations are actual right-R maps. In particular (5) is not
obtained by assuming that the F inclusion splits in C.

Define

```text
nu:A_p plus C -> Irow,
nu(a_p,[a_q,f])=x psi(a_p)+y psi(a_q).            (6)
```

Left multiplication by x or y is right R-linear on the coefficient
row: it commutes with the right x,y arrow actions, with the identity
transports, and with the zero coefficient-ideal action. The relations
in C are killed since psi(IA)=0 and nu is zero on F. Thus (6) is
well-defined. Its image is all of Irow because xT+yT=I at each vertex
and both maps (4),(5) are onto.

This proves the requested existence of an actual surjection
E tensor_R M -> Irow, rather than only a dimension inequality.

## 3. The resulting B-action

Use (6) and the inclusion of Irow in Wbar to define

```text
w theta=nu(eta(w) tensor theta), theta in M.      (7)
```

This is a B-module action. It is compatible with both R-actions by
the tensor construction; the image lies in ker eta=Irow and is killed
by the next M-action, so M^2=0 acts correctly. Surjectivity gives

```text
Wbar M=Irow, Wbar/Wbar M=E.                      (8)
```

On the two presentation generators, an evaluation theta with free
vertex-1 value v has actions

```text
p theta=x psi(v), q theta=y psi(v)
```

in the h1 row. The a' translates have the analogous vertex-2 formula.
The h1 row, the whole h2 chain, pc,pd and all coefficient vectors are
killed by M. For pc,pd this uses psi(xA)=psi(yA)=0. For h2 it uses
nu(F)=0, a feature of this specified surjection.

The maps x psi and y psi are linearly independent. Therefore p,q
and their a' translates give no further annihilator vectors. We obtain
the actual R-decomposition

```text
ann_M Wbar=J1_p plus J1_h1 plus Q_h2 plus S2_pc plus S2_pd.     (9)
```

This is a 29-dimensional submodule, with dimension vector (9,9,11).
In particular the whole annihilator is killed by J_R.

## 4. Incoming operators vanish for this action

All inflated G16 maps into Wbar land in (9). For a reduced balanced
source F_i, an induced operator map has the form

```text
X_i=F_i/ann_M F_i -> Wbar/ann_M Wbar=Z_p plus Z_q.
```

Each component is its augmentation scalar, say lambda and mu. Take an
evaluation with free vertex-1 value theta_j(1), an old P1 coefficient
vector j in A. On the source its image in the first U_i comes from
U J_R. Any map from U_i to (9), after precomposition with U->U_i,
kills this vector, because (9) is annihilated by J_R.

On the target the corresponding value is

```text
(lambda x+mu y)j
```

in the h1 Irow. Taking the coefficient parameter of j to be 1 forces
lambda=mu=0. Thus every F_i map also lands in (9), and inclusion gives
the natural incoming-functor identity

```text
Hom_B(G16,Wbar)=Hom_B(G16,ann_M Wbar).            (10)
```

The known pairings are alpha(J1)=1, alpha(Q)=1 and alpha(S2)=0.
Consequently (9),(10) give alpha(Wbar)=3. Every map into the inflated
targets defining beta factors through (8), so beta(Wbar)=beta(E)=1.

## 5. Basicness and the nonunit verdict

The algebra map End_B(Wbar)->End_R(E) has square-zero kernel: a map
in the kernel has image in Wbar M and kills that image. Its image is
a unital subalgebra of the split local End_R(E), so it is itself local
with residue Q. Thus Wbar is split indecomposable. It is new relative
to G16: it has nonzero M-action, and its dimension 33 differs from the
five noninflated F_i dimensions.

The actual corank-one Cartan formula therefore gives a basic
seventeen-simple endomorphism algebra with

```text
det C(End_B(G16 plus Wbar))=-alpha(Wbar)beta(Wbar)=-3.          (11)
```

Its global dimension is infinite by the elementary unimodularity
condition for finite-global-dimension algebras. This conclusion applies
to the explicit surjection (6). It is not a failure of the surjection
obligation, nor a claim that the nonsplit extension (1) was trivial.

## 6. The exact unresolved term for arbitrary surjections

The same argument has not been proved for every surjection
E tensor M->Irow. For a general compatible pair of maps A_q->Irow and
F->Irow, the h2 action may be nonzero. Free coefficient evaluations still
constrain the p/q operator directions, but an X_i->Q_h2 map can have
image in its radical Z chain. The free coefficient test alone does not
detect that operator.

In particular a C* evaluation now has target Irow, not S2. Maps
U->Irow can send C* nontrivially, for example by the P0_x coefficient
in U. Therefore the earlier Hom(U,S2)=0 obstruction cannot be reused
to kill the h2 operator. Determining its actual lift or obstruction is
a separate map calculation. No universal all-surjections closure is
asserted here.

The parent's subsequent full-projective-cover construction replaces
Irow by the whole Omega_R E. Its annihilator can have nonzero J_R
action, so even the coefficient-ideal vanishing used in Section 4
requires a new proof there. This note supplies no conclusion about
that distinct construction.
