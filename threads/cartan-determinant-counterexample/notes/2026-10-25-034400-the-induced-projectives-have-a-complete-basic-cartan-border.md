# Maps to the induced projectives and their complete Cartan border

Date: 2026-10-25T03:44:00+09:00
Agent: `/root/geometric_orientation`.
Coauthor construction: `/root` proposed retaining the induced B-projectives
and supplied the outgoing projective-adjunction observation. The exact
annihilator modules C_i and their coefficient dimensions are the
constructing input of `/root/field_reductions`. Status: `proved/agent`
over Q, not independently audited or owner-checked. No computation is used.

This note constructs every evaluator-to-induced-projective map, including
the possible nonzero evaluation operators before ruling them out for the
specified source. It then supplies a complete basic Hom border for adding
any subset of the three actual induced projectives. No homological verdict
is inferred from the previous, smaller generator.

## 1. The identity-domain source and induced action

Use the current source from
[IDENTITY-DOMAIN-HOM-AND-LOOPLESS-EVALUATOR.md](2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md):

```text
0 -> K=B_b -> U=U_r --q--> W=W_m -> 0,
D=A_C=A/kz_2,
M=Hom_k(D,K),       B=R semidirect M,
E=U(first)+D(second),       (u,v)theta=(theta(v),0).
```

The source has d=dim T=318351 and s=dim fT=297. Write

```text
dvec=(dim D_0,dim D_1,dim D_2)^tr=(s,s,s+1)^tr,
kvec=dimvec K=(d,d+2,d+5)^tr,
uvec=dimvec U
 =((m+1)d-m+s,(m+1)d+s+2,(m+1)d+s+7)^tr.
```

The retained old generator is G=R+Z+E+S2, in that order after the
three ordinary projectives. Its evaluator is split local. The
negative-unit multiplicity is m=d-1, although all formulas below
hold for every positive m in this source.

For i=0,1,2 let

```text
F_i=e_iB,
H_i=e_iM=Hom_k(D_i,K)=D_i^* tensor_k K.
```

As an R-module F_i=P_i+H_i. Its actual M-action is

```text
(p,xi)theta=(0, [t -> theta(t p)]),       t in D_i.        (1)
```

In particular F_i M=H_i. Put

```text
C_i={p in P_i : D_i p=0}=e_i Ann_R(D).
```

Then

```text
ann_M F_i=C_i+H_i,       F_i/F_iM=P_i.                    (2)
```

The direct sum in (2) is an ordinary R-decomposition of the
annihilator, not a B-decomposition of F_i.

## 2. The complete operator equation for E -> F_i

Write an R-map in four blocks relative to U+D and P_i+H_i:

```text
F=[ a  b ]
  [ c  e ],

a:U->P_i, b:D->P_i, c:U->H_i, e:D->H_i.
```

Compatibility with evaluation is equivalent to

```text
a|K=0,       D_i a(U)=0,
c(theta(v))(t)=theta(t b(v))
    for all theta:D->K, v in D, t in D_i.                (3)
```

There is no condition on e. For fixed t, the last equation says
that the endomorphism of K obtained by evaluating c|K at t
commutes with every linear map D->K against the endomorphism
v->t b(v) of D. The rank-one linear maps force one scalar for
each t. Equivalently there is a linear functional lambda in D_i^*
such that

```text
c(k)=lambda tensor k       for k in K,
t b(v)=lambda(t)v          for t in D_i, v in D.           (4)
```

This retains the potentially nonzero operator, rather than assuming
that every map lands in the annihilator.

For the present D that operator must vanish. If lambda(t)=1,
the ordinary R-map

```text
P_i -> D,       p -> t p
```

is a retraction of b:D->P_i. Thus D would be a nonzero direct
summand of the indecomposable ordinary projective P_i. But D
has the ordinary projective cover P0+P2^2: cutting the coefficient
socle z_2 does not change that cover's top. Its top is S0+S2^2,
whereas each P_i has simple top. This is impossible, so lambda=0.

It follows from (3)--(4) that all four blocks have the exact form

```text
a=alpha q,       alpha:W->C_i,
b=beta,          beta:D->C_i,
c=gamma q,       gamma:W->H_i,
e=epsilon,       epsilon:D->H_i.                         (5)
```

Conversely every choice in (5) is B-linear. Hence there is the
natural map-space description

```text
Hom_B(E,F_i)
 =Hom_R(W+D,C_i+D_i^* tensor K).                         (6)
```

The right side is implemented by the actual quotient E/EM=W+D
and the annihilator inclusion in (2). In particular every such
map is annihilator-valued. More generally the same argument applies
whenever D is not a direct summand of P_i; its obstruction is the
literal splitting in (4), not a dimension heuristic.

## 3. Exact ordinary spaces appearing in (6)

The field agent's constructing proof
[ACTUAL-ANNIHILATORS-AND-INFLATED-COLUMNS.md](2026-10-25-034400-the-induced-projectives-have-explicit-annihilator-modules.md)
supplies the following actual annihilator modules:

```text
C0=J0+kb+kba',
C1=J1=(T,T,T),
C2=J_Q+S2_z,
Q={t in T:ft=ht=0}.
```

Here J_Q=(Q,Q,Q), and the last S2 is the surviving terminal z
line. The coefficient proof gives

```text
dim Q=d-s-dim hT,
dim hT=222,       dim Q=317832.                          (7)
```

In particular z is not in hT, so the terminal line in C2 is
an actual summand. These modules and the facts in (7) are supplied
constructing inputs, not a second proof obligation here.

We derive the W+D source maps needed for (6). A tower head mapping
into C0 has one directed choice ba' and an arbitrary coefficient
output. The b vector is at vertex one and cannot be such an image.
The multiplier of ba' is x, which kills f and z; the coefficient
outputs do too. These maps respect every tower relation, kill the
pushout attachment, and extend across W by zero on Q_A. Thus
h(Y_m,C0)=m(d+1). An A->C0 map has no directed component:
the canonical ac/ad map is not contained in C0, and a proposed
ba' image has multiplier x, which the c(1-f)=0 equation excludes.
Its two terminal coefficient outputs are arbitrary. The same two
outputs describe D->C0. Consequently

```text
h(W+D,C0)=(m+4)d+m.                                     (8)
```

For C1 all head images are coefficient-terminal. The coefficient
row of A or D is killed, because it is generated by the coefficient
products of the c head. The two terminal outputs remain arbitrary.
The tower outputs kill the attachment and extend as before. Hence

```text
h(W+D,C1)=(m+4)d.                                       (9)
```

The same argument applies to C2, whose whole module is annihilated
by the coefficient ideal. All source coefficient rows are killed,
and each tower or c/d head may have any terminal image in the
(dim Q+1)-dimensional terminal space. Thus

```text
h(W+D,C2)=(m+4)(dim Q+1).                               (10)
```

Finally the completed actual K=B_b map calculation in
[FULL-BB-COVER-AND-ATTACHED-ROW-KERNEL.md](2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md)
gives

```text
B_K:=h(W+D,K)=(m+4)d+4m+5.                              (11)
```

Combining (6), (8)--(11), the complete evaluator row into the
three new objects is

```text
h(E,F0)=(m+4)d+m+s B_K,
h(E,F1)=(m+4)d+s B_K,
h(E,F2)=(m+4)(dim Q+1)+(s+1) B_K.                        (12)
```

Every entry includes the full operator calculation, including its
vanishing in this source.

## 4. Basicness of each actual induced-projective adjunction

The square-zero ideal M belongs to rad B, so B/rad B is R/rad R.
The three F_i=e_iB are therefore indecomposable B-projectives with
distinct simple tops and split local endomorphism rings. All have
nonzero M-action, since D_i and K are nonzero. They are consequently
distinct from the inflated R,Z,S2 summands.

They are also distinct from E. An isomorphism E->F_i would have
to be onto, whereas every such map lands in the proper annihilator
(2) by Section 2. Thus adjoining any subset of F0,F1,F2 produces
an actual basic generator, with one new basic summand per retained
F_i. No aggregate multiplicity is being used in the Cartan border.

## 5. The complete border and mutual projective block

Let C_R be the old source-row projective matrix. Put t=dim Q and
define the ordinary annihilator-column matrix

```text
C_ann = [ d,   d, t;
          d+1, d, t;
          d+1, d, t+1 ].                                (13)
```

The first three rows of the incoming old-to-new block are

```text
C_ann+kvec dvec^tr.                                     (14)
```

The other incoming rows, in order Z,E,S2, are

```text
Z:  (1,1,1)+dvec^tr;
E:  the row (12);
S2: (d,d,t+1)+(d+1)dvec^tr.                             (15)
```

For the Z row, each C_i has exactly its coefficient-zeta chain:
the directed b in C0 has nonzero coefficient action, and Z has
no map to the terminal S2 summand of C2. The K contribution is
h(Z,K)=1. For the S2 row, the respective terminal socles of C_i
have dimensions d,d,t+1; the terminal socle of K has dimension
d+1. This proves (15) from actual annihilator maps.

The outgoing rows require no choice of lifts. The right-projective
adjunction gives Hom_B(F_i,N)=N_i for every B-module N. Therefore,
in old-generator order (P0,P1,P2,Z,E,S2), the complete outgoing
row of F_i is

```text
( row_i(C_R),       Z_i,       u_i+d_i,       (S2)_i ).    (16)
```

Here Z=(0,1,1), S2=(0,0,1), and u,dvec are given in Section 1.
The actual mutual block is

```text
(h(F_i,F_j))_(i,j)=C_R+kvec dvec^tr.                     (17)
```

Indeed F_j has underlying R-module P_j+D_j^* tensor K, and its
vertex-i dimension is exactly the displayed entry. Equations
(12)--(17), together with the already constructed six-object
matrix, specify the full basic matrix for all three additions.
Taking corresponding rows and columns gives the single- or
two-object adjunction matrices as well.

No finite-global-dimension statement follows merely from retaining
B-projectives. The parent's scalar Schur analysis of these exact
borders is a separate consequence; there is no need to enumerate
bases of the large modules to supply its matrix input.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `6d2b3590c1f1ce45af6a65bc3cb02c1b6ee2e954cc1825b43ea21775e9ceaddf`. No independent mathematical audit was performed.
