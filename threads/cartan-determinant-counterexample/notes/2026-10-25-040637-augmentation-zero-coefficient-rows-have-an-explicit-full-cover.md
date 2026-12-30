# Full covers of the augmentation-zero intersection row

Date: 2026-10-25T04:06:37+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` identified the intersection row in the
two-dimensional cyclic-domain comparison and its required degree bound.
The ordinary source and encoded h image are supplied constructing inputs.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation is used. The parent owns the separate domain-subspace
construction and its comparison sequence.

## 1. The exact row and allowed source extensions

Keep the current opposite-corner evaluator E=U_r+A_C. Set

```text
Q={t in T : ft=0 and ht=0},        J_Q=(Q,Q,Q).
```

The right-ideal property follows from left multiplication. Since
epsilon(f)=1, Q is contained in I. The supplied coefficient image
has dim fT=s=297 and dim hT=222. Since hf=0, multiplication by h
on (1-f)T still has image hT, so

```text
q=dim Q=d-s-222=d-519=317832.
```

The unique augmentation-socle vector zeta belongs to Q: its left
corner g differs from both f and the right corner e0 of h. Its
annihilation by I gives an actual map Z->J_Q. The coefficient ideal
of R annihilates J_Q; a,a' are identities, b=0, and c,d are right
multiplications by x,y.

The argument applies to the old retained source R+Z+S2+E and to
any additional modules N whose quotient N/NM is an ordinary
projective P_i. In particular it applies to the three cyclic
sources and to the parent's two-dimensional source N_V=P2+K^2,
whose action image is K^2. Every map from such an N into an
inflated module factors through its projective quotient.

## 2. Explicit full map

Define

```text
q_Q:(Q tensor_k P0)+Z+S2_Q -> J_Q,
q_Q(t tensor e0)=t,
q_Q|Z=j_zeta,
q_Q|S2_Q=the terminal inclusion of Q.                    (1)
```

Here S2_Q denotes q copies indexed by a basis of Q. The P0 part
alone is an ordinary epimorphism, because every vertex-zero vector
is a chosen label and a,a' transport it to the other vertices.
No P1 augmentation generator is needed: the three row spaces are
all Q, and Q has augmentation zero.

Old projective sources lift. The only Z map is the zeta map,
because J_Q is a submodule of X and contains that unique socle
line. All S2 maps are explicitly included. Every E->J_Q map
factors through terminal S2: on Y_m the coefficient-annihilated
target kills the radical of each tower P2, so the map is terminal
and extends by zero on Q_A; after subtracting it, the relation
c J21(t)=ft forces every A-row image to vanish. The c,d heads
give only terminal maps. The same reasoning applies to A_C.
Finally each added source described in Section 1 factors its old
projective quotient and lifts the ordinary P0 epimorphism.

These are all source checks. Thus (1) is a full approximation for
each of the stated generators, with a projective image under its
Hom functor.

## 3. Exact kernel

Eliminate the S2_Q coordinate as the terminal graph. The kernel
is the submodule of (Q tensor P0)+Z whose image under (1) vanishes
at vertices zero and one, with all terminal coordinates retained.
At vertex one its directed equation is

```text
r+zeta z_1=0,       r in Q.
```

Choose phi:Q->k with phi(zeta)=1. The functional

```text
z_2+phi(the aa' label)
```

is R-linear: a' on (-zeta tensor a,z_1) cancels its two terms,
and every other radical product lands in ba', ac, ad or the
coefficient rows. The terminal Z vector is a simple section.

The complementary submodule projects to the P0 tensor coordinates.
In the zeta copy it is exactly R0=rad P0; in each remaining
q-1 copy it is B01=ker[P0->Q01], where Q01=(k,k,0;a=1,b=0).
The inverse projection restores Z_1 as minus the zeta-a label and
Z_2 as minus phi of the aa' label. These formulas verify an
actual R-module decomposition

```text
ker q_Q=R0+B01^(q-1)+S2.                               (2)
```

There is no R1 summand, because (1) has no P1 source component.
All modules in (2) are inflated. If H denotes Hom from either
stated generator, the complete exact projective presentation is

```text
0 -> H(R0+B01^(q-1)+S2)
  -> H((Q tensor P0)+Z+S2_Q) -> H(J_Q) -> 0.             (3)
```

Minimality is not asserted. The maps in this proof are the
augmentation-zero specialization of the direct construction in
[FULL-CD-COVER-AND-EXACT-KERNEL.md](2026-10-25-040637-the-terminal-action-kernel-has-the-same-full-kernel-types-as-the-radical.md), rather than a transported
coefficient projective resolution.

## 4. The relative degree bound

For the same generator, the full X cover has actual kernel
R1+R0+B01^(d-2)+S2. Under a finite-projective-dimension assumption
in which r=pd H(R0)>=2, both kernels are nonprojective and both
displayed multiplicities of B01 are positive. Equations (2)--(3)
therefore imply

```text
pd H(J_Q)=1+max{r,pd H(B01)}
          <=1+max{pd H(R1),r,pd H(B01)}
           =pd H(X).                                   (4)
```

The unchanged U_r projective presentation gives pd H(U_r)=
pd H(X)+1 in the same finite-pd situation. Hence

```text
pd H(J_Q) <= pd H(U_r)-1.                              (5)
```

This supplies the exact row bound requested by the parent's
domain-subspace comparison. That separate comparison's source
maps and its proposed equality pd H(J_Q)=pd H(U_r) are not
reproved or presumed here. Whenever that equality is established
with these hypotheses, (5) gives the resulting contradiction.

## Provenance

Promoted by /root from the constructing proof. Original SHA256: `119c81079a5c936e363f6145dc8e7def3572bfcdc68ae506a2f33db52e83f9f4`. No independent mathematical audit was performed.
