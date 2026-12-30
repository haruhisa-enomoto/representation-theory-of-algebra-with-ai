# Cyclic domain cuts retain an evaluation operator and a negative unit

Date: 2026-10-25T03:47:59+09:00
Agent: `/root/geometric_orientation`.
Coauthor construction: `/root` proposed cutting the dual domain along a
chosen vector, the scalar-border reduction, and the two-object completion.
The identity-domain source and its ordinary maps are the constructing
inputs cited below. Status: `proved/agent` over Q; not independently
audited or owner-checked. No computation is used.

This note constructs proper quotients of the induced projectives which
retain a genuine evaluation operator into E. It gives their complete
Hom constraints, a reusable multi-object Schur formula, and two actual
basic negative-unit additions. Their homological effects are separate
construction tasks; no previous annihilator return is transferred.

## 1. Fixed source and the cyclic quotient

Use the identity-domain source

```text
0 -> K=B_b -> U=U_r --q--> W=W_m -> 0,
D=A_C=A/kz_2,       M=Hom_k(D,K),       B=R semidirect M,
E=U(first)+D(second),       (u,t)theta=(theta(t),0),
G=R+Z+E+S2.
```

Its actual source/Hom theorem is
[IDENTITY-DOMAIN-HOM-AND-LOOPLESS-EVALUATOR.md](2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md).
Put d=dim T=318351, s=dim fT=297, and use m=d-1 when requiring
the old basic determinant -1. All maps below hold for every
positive m in this source.

Let 0!=v belong to D_i. Write F_i=e_iB and identify its ordinary
module as P_i+D_i^* tensor K. Define

```text
N_v=F_i/(ann(v) tensor K),
C_v=ker[rho_v:P_i->D],       rho_v(p)=vp.                 (1)
```

Evaluating the dual tensor at v identifies N_v with P_i+K as an
ordinary R-module, and its actual B-action is

```text
(p,k)theta=(0,theta(vp)).                                (2)
```

Thus

```text
N_v M=K,       ann_M N_v=C_v+K,       N_v/N_v M=P_i.       (3)
```

The quotient is proper: all D_i have dimension at least s>1, and
K is nonzero. Unlike a nonzero target cut in K, it retains a
one-dimensional family of nonzero operators into E.

## 2. All maps in both evaluator directions

A map N_v->E can be obtained from the induced-projective adjunction
Hom_B(F_i,E)=E_i. The vector (u,t) in U_i+D_i descends through
(1) exactly when every theta with theta(v)=0 kills t. This says
t belongs to kv. Consequently

```text
Hom_B(N_v,E)=U_i+kv.                                    (4)
```

The u part factors the ordinary quotient N_v->P_i and the
annihilator inclusion U->E. A concrete generator of the extra
operator is

```text
j_v:N_v->E,       j_v(p,k)=(k,vp).                       (5)
```

Here K is included in U. Formula (2) directly verifies B-linearity:
both ways of applying theta give (theta(vp),0). In particular
(5) is not annihilator-valued.

In the other direction, write an R-map E->N_v in four blocks.
The full evaluation equations force its possible nonzero operator
to have a common scalar lambda, with a map b:D->P_i satisfying

```text
rho_v b=lambda id_D,       c|K=lambda id_K.               (6)
```

If lambda were nonzero, b would split D from the indecomposable
ordinary projective P_i. This is impossible: D has ordinary
projective cover P0+P2^2, so its top is S0+S2^2, whereas P_i has
simple top. Thus lambda=0.

Every map E->N_v is therefore implemented by the inflated quotient
W+D and the annihilator inclusion in (3):

```text
Hom_B(E,N_v)=Hom_R(W+D,C_v+K).                           (7)
```

This includes all four blocks. It does not discard a possible
operator without checking the actual splitting condition (6).

For later use, define the already constructed scalar

```text
B_K=h(W+D,K)=(m+4)d+4m+5.                               (8)
```

It is the exact source map count in
[FULL-BB-COVER-AND-ATTACHED-ROW-KERNEL.md](2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md).

## 3. Endomorphisms, basicness, and mutual maps

An endomorphism of N_v is determined by a possible image p of
the P_i head and a K_i correction. Compatibility with (2) says

```text
p in (P_i)_i,       vp in kv.
```

The same scalar on kv acts on K. Since rho_v(e_i)=v, the preimage
of kv has dimension (C_v)_i+1. Hence

```text
h_B(N_v,N_v)=(C_v)_i+K_i+1.                             (9)
```

The B-top of N_v is the unchanged simple top of F_i. Thus N_v
is split indecomposable: its endomorphism ring has scalar residue
on that simple top and nilpotent kernel. Its nonzero M-action
distinguishes it from every inflated old summand. It is distinct
from E as well, since every E->N_v map in (7) lands in a proper
annihilator and cannot be an isomorphism.

For several choices v_a in D_(i_a), write N_a=N_(v_a). Induction
gives all maps F_(i_a)->N_b as the vectors of (N_b)_(i_a).
Descent through the domain cut is equivalent to

```text
v_b p in k v_a,
p in (P_(i_b))_(i_a).
```

The K correction is arbitrary. Put

```text
epsilon_ab=dim[k v_a intersect v_b R],
```

where the intersection is taken at vertex i_a. Since kv_a is a
line, epsilon_ab is 0 or 1, and it is 1 precisely when v_a lies
in the cyclic submodule v_b R. We have the exact mutual formula

```text
h_B(N_a,N_b)=(C_(v_b))_(i_a)+K_(i_a)+epsilon_ab.          (10)
```

To use a basic Cartan matrix, retain only pairwise nonisomorphic
N_a. Choices at different ordinary vertices have different B-tops.
For two choices at the same vertex, an isomorphism requires a
unit p in e_iRe_i and a nonzero scalar lambda with
v_b p=lambda v_a; conversely these data give an isomorphism by
(2). The concrete c and d choices below are distinct because
their ordinary terminal-head lines in D are distinct.

## 4. Complete single and multiple Schur formulas

Let H be the actual old six-object matrix, in order
(P0,P1,P2,Z,E,S2). Incoming maps from an inflated module F are
exactly Hom_R(F,C_v+K); the evaluator entry is (7). The outgoing
row agrees with the old P_i row except for the extra 1 at E from
(4). The diagonal in (9) exceeds the P_i incoming entry by 1.
Thus these are actual complete borders, not formal dimension changes.

The old ordinary/projective identities give the exact row equation

```text
(row_Z-row_P1+row_P0)(H)=-e_E^tr.                        (11)
```

It uses delta(U_r)=-1 and the current identity second source.
For any incoming column a_v, (11), whenever H is invertible, implies

```text
e_E^tr H^(-1) a_v=-delta(C_v+K),
delta(F)=h(Z,F)-dim F_1+dim F_0.
```

Since delta(K)=1-(d+2)+d=-1, subtracting the old P_i row and
eliminating H gives the single Schur scalar

```text
1+delta(C_v+K)=delta(C_v).                               (12)
```

For a list of pairwise distinct N_a, the exact mutual entries
(10) give instead the full new Schur block

```text
S_ab=epsilon_ab+delta(C_(v_b))-1.                        (13)
```

Therefore

```text
det C(End_B(G+sum_a N_a)) = det(H) det(S).                (14)
```

In fact (14) does not require H to be invertible. After subtracting
the old P_i row from a new row, add row_Z-row_P1+row_P0. Equation
(11) cancels its entire old-generator part, and its new entries
are exactly (13). These determinant-preserving row operations
prove (14) for every positive m, including a singular old H.
The old determinant is `-(m+2-d)`; at m=d-1 it is -1.
Equations (12)--(14) involve actual basic objects by Section 3.
No assumption about finite global dimension is used.

## 5. Four specified cyclic kernels

The following are the choices specified in the construction task.
They are distinguished by their actual cyclic maps, not selected
by an enumeration of submodules.

### The terminal c vector

Take v=c in D_2. The map P2->D sends its head to c and its
coefficient rows by left multiplication f. At vertex two its
row image is taken modulo kz. Hence

```text
C_c=J_(1-f)+S2_z,
dimvec C_c=(d-s,d-s,d-s+1),
h(Z,C_c)=1,       delta(C_c)=1.                         (15)
```

The extra terminal line comes from t=z with ft=z, now zero in D.
The coefficient zeta chain lies in J_(1-f); there is no Z map
to its S2 summand. Thus adjoining N_c preserves determinant -1.

For completeness its entire incoming column is

```text
(2d-s, 2d-s+2, 2d-s+6, 2,
 (m+4)(d-s+1)+B_K,
 2d-s+2)^tr.                                           (16)
```

The evaluator entry counts arbitrary terminal outputs from the
m tower heads and four A/D heads into C_c, then adds (8).
Its outgoing row and diagonal are

```text
(d+4,d+3,d+1,1,(m+1)d+s+8,1),
h(N_c,N_c)=2d-s+7.                                     (17)
```

### The row vector f at vertex one

Take v=f in D_1. Its cyclic module is Z: a' transports f, while
fx=0 and fy=z is zero in D. The map P1->D kills the coefficient
row and the c,d paths, but not a'. Thus

```text
C_f=J1+kc+kd=J_(1-f)+A,
dimvec C_f=(d,d,d+2),
h(Z,C_f)=1,       delta(C_f)=1.                         (18)
```

The c,d coefficient actions remain f,h; (18) does not assert that
they are simple direct summands. Its terminal socle has dimension d.

The exact source count is

```text
h(W+D,C_f)=(m+4)d+m+1.
```

Indeed the J_(1-f) term contributes (m+4)(d-s). The A term
contributes m(s+1)+4s+1: every tower-head map into A extends by
zero on Q_A, End(A) has dimension 2s+1, and passage from A to D
as source removes its scalar endomorphism while retaining its 2s
terminal outputs. Consequently the complete border is

```text
incoming = (2d,2d+2,2d+7,2,
            (m+4)d+m+1+B_K,2d+1)^tr,
outgoing = (d+2,d+1,d,1,(m+1)d+s+3,0),
diagonal = 2d+3.                                       (19)
```

Adjoining this N_f also preserves determinant -1.

### The row vector f at vertex zero

Take v=f in D_0. Its cyclic image is the three-vertex chain Q_a:
a,a' are identities and c,d vanish. Therefore

```text
C_(f,0)=ker(P0->Q_a),
dimvec C_(f,0)=(d,d+1,d+3),
h(Z,C_(f,0))=1,       delta(C_(f,0))=0.                 (20)
```

The single adjunction has determinant zero.

### The terminal d vector

Take v=d in D_2 and put H_h=ker L_h in T. The supplied corner
proof in
[ACTUAL-ANNIHILATORS-AND-INFLATED-COLUMNS.md](2026-10-25-034400-the-induced-projectives-have-explicit-annihilator-modules.md)
gives z not in hT and dim hT=222. Since hf=0, hI=hT. Thus

```text
C_d=(I intersect H_h,H_h,H_h),
dimvec C_d=(d-223,d-222,d-222),
h(Z,C_d)=1,       delta(C_d)=0.                         (21)
```

There is no additional terminal preimage of the cut z, since it
does not belong to hT. This single adjunction also has determinant
zero.

## 6. Two useful joint completions

Retain N_f from vertex one and N_c from vertex two, in that order.
They have different simple B-tops. The actual relation

```text
c z21(1)=f
```

places f in cR. Conversely the cyclic image fR is the coefficient
Z chain and contains no c head. Hence

```text
epsilon = [1,1;
           0,1].
```

Both delta values are 1, so (13) leaves this block unchanged. Its
determinant is 1. The simultaneous addition is therefore an actual
basic eight-object algebra with determinant -1.

There is also an exact sign distinction for the three choices
(f at vertex zero,c,d). Their cyclic images contain none of each
other's chosen generators: cR has vertex-zero fI and cannot contain
f, dR has vertex-zero hT and cannot contain f, and the terminal
c,d heads are distinct from each other and from the row chain.
Thus epsilon is the identity. Their correction row in (13) is
(-1,0,-1), so the Schur determinant is

```text
det(I+ones*(-1,0,-1))=-1.
```

The resulting basic nine-object adjunction has determinant
`m+2-d`. It is +1 at the original m=d-1. Retuning to the actual
positive value m=d-3=318348 gives determinant -1 instead. Thus
the sign change does not exclude this three-object construction;
its maps have been constructed for every positive m. This is a
property of the specified three cyclic maps, not a classification
of arbitrary domain cuts.

The nonzero maps (5) are precisely why old annihilator-only
kernel arguments cannot be reused for these additions. The
subsequent constructing proof
[CYCLIC-DOMAIN-COMPARISON-AND-C-RETURN.md](2026-10-25-034759-cyclic-domain-cuts-have-full-comparisons-with-explicit-action-kernels.md)
closes the single N_c source by a new full-kernel comparison.
The N_f and joint (N_f,N_c) degree arguments are owned separately
by the field agent. None of these statements is transferred to
the retuned three-object source, whose full kernel remains a
separate obligation.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `deee43ee83bf6e9f94d479834023389cad6d845a173ddff648f025dd0a9133be`. No independent mathematical audit was performed.
