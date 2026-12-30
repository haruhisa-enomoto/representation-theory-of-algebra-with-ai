# Simultaneously replacing one projective by two actual quotients

Date: 2026-10-24T15:22:34+09:00
Agent: `/root/geometric_orientation`
Status: `proved/agent`, arbitrary field, no independent audit, owner
check, or computation. `/root` allocated a non-additive source replacement
after the explicit mutation. The paired quotient construction and general
determinant identity below were developed here. The preceding source
modules and mutation are the constructing inputs in 2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md.

The resulting ordinary endomorphism algebra is basic with eleven simples,
dimension 6444 and determinant −1. It is not derived equivalent to the
ten-simple mutated source. This fact does not prove homological repair;
the actual old-module kernels in the new category are separate tasks
owned by `/root/field_reductions` and `/root/graded_realization`.

## 1. Two quotients of the mutated projective

Keep Λ=End_B(G^+) and its tilting module T=M⊕C from 2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md,
where M is the sum of the nine retained Λ-projectives and

```
0→P_Z --(j_1,i_2)→ P_(E_1)⊕P_(P_2)→C→0.
```

All symbols in this display denote Λ-projectives under H; the
actual source maps j_1,i_2 are those fixed in 2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md. Put

```
D_1=coker(j_1:P_Z→P_(E_1)),
D_2=coker(i_2:P_Z→P_(P_2)).                          (1)
```

Both j_1 and i_2 are monic. Consequently the two maps from the
summands of P_(E_1)⊕P_(P_2) into C are separately monic, and

```
0→P_(P_2)→C→D_1→0,
0→P_(E_1)→C→D_2→0.                                 (2)
```

Let A'=End_Λ(T), and F=Hom_Λ(T,-). Since the left terms in (2)
belong to add T, their positive Ext from T vanishes. Thus (2)
becomes exact under F. In A'-module notation, the new objects are
the concrete projective quotients

```
D'_1=P'_C/c_2(P'_2),
D'_2=P'_C/c_1(P'_(E_1)),                            (3)
```

where c_2,c_1 are the two induced monomorphisms into P'_C.
The operation deletes P'_C and inserts both quotients in (3),
retaining the other nine projectives. It is not the adjunction of
the two simple pieces of the transported length-two module.

The functor F is fully faithful on M⊕D_1⊕D_2. For D_i this follows
directly from its actual add(T)-presentation (2), which stays exact
under F: a map out of F(D_i) lifts uniquely to a map out of F(C),
vanishes on the indicated retained projective, and hence factors
uniquely through D_i. Yoneda handles maps whose source is in add T.
Therefore the new ordinary algebra can be constructed as

```
A''=End_(A')((⊕_(X retained)P'_X)⊕D'_1⊕D'_2)
   ≅End_Λ(M⊕D_1⊕D_2).                              (4)
```

## 2. The two restriction images are complementary

For every retained object X, restriction along j_1 has image

```
im[Hom_Λ(P_(E_1),P_X)→Hom_Λ(P_Z,P_X)]
 =k j_X     if X=E_1,E_2,
 =0         otherwise.                              (5)
```

Maps E_1→old projectives kill j_1, and the only coefficient maps
which do not kill its Y image are identity at E_1 and t:E_1→E_2.
All other correction blocks kill the relevant quotient. This proves
(5) from the actual source maps.

Restriction along i_2 has exactly the complementary image: every
map Z→P_X factoring through old projectives factors through i_2,
and the only remaining maps are j_1,j_2. Thus

```
Hom(P_Z,M)=im[Hom(P_(E_1),M)j_1]
            ⊕im[Hom(P_(P_2),M)i_2].                 (6)
```

In the retained order P_0,P_1,P_2,E_1,...,E_6, the first restriction
rank row is

```
r_1=(0,0,0,1,1,0,0,0,0),
```

and the second is r_2=v−r_1, where

```
v=dim Hom(P_Z,M)=(1,1,1,4,7,9,10,11,12).
```

The directness in (6), rather than only the surjectivity of the sum,
is the load-bearing extra condition in the determinant theorem below.

## 3. Basicness and actual Hom spaces

Each D_i has a minimal projective presentation with one indecomposable
projective as its degree-zero term and P_Z as its nonzero kernel.
It cannot have a projective summand: such a summand would split from
that indecomposable degree-zero projective, forcing the entire quotient
to be projective and the monomorphism to split.

Since End(P_Z)=k, the same chain-map argument as in 2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md gives

```
underlineEnd_Λ(D_i)=k.
```

Indeed a chain endomorphism has a scalar on P_Z; its scalar is
unaffected by homotopy because any nonzero composite back to P_Z
would split the original monomorphism. Scalar zero means the
endomorphism factors through the degree-zero projective. Thus D_i
has exactly one nonprojective indecomposable summand and no projective
summand, so it is split indecomposable. The D_i are distinct because
their minimal projective covers P_(E_1) and P_(P_2) are distinct.
They are also distinct from all retained projectives. Full faithfulness
in Section 1 preserves these statements for D'_1,D'_2. Hence (4)
is basic with eleven simples.

Let H_9 be the retained nine-by-nine Hom block from 2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md.
The two new columns are

```
u_1=(9,10,15,14,27,40,50,60,70)^tr,
u_2=(2,2,3,2,5,8,10,12,14)^tr;                      (7)
```

the two new rows are

```
v_1=(6,5,4,15,29,42,46,50,54),
v_2=(6,5,3,13,26,38,44,50,56).                      (8)
```

The columns follow by applying Hom from a projective to (1).
The rows are the kernels of the restriction maps in (5),(6).
The remaining two-by-two Hom block is

```
[[14,2],
 [12,3]].                                           (9)
```

For the diagonal entries, every endomorphism of P_(E_1) restricts
to a scalar on j_1(P_Z); quotienting the chain maps by the two
dimensions Hom(P_(E_1),P_Z) gives 16−2=14. The P_(P_2) calculation
is 4−1=3.

A chain map D_1→D_2 has scalar a on P_Z and b:P_(E_1)→P_(P_2)
with bj_1=i_2a. The left side is zero, so a=0. Its four-dimensional
space of b maps is quotiented by the two-dimensional homotopy space,
giving 2. In the reverse direction, bi_2=j_1a forces a=0 because
the two images in (6) are disjoint. The restriction map from the
16-dimensional Hom(P_(P_2),P_(E_1)) has rank three, and the
one-dimensional homotopy space then gives 16−3−1=12.

Equations (7)–(9), together with H_9, are the exact basic Hom-Cartan
matrix. Its entries sum to

```
5568+(295+58)+(251+241)+(14+2+12+3)=6444.
```

For an explicit multiplication model, use the nine retained projectives
in degree zero and the complexes [P_Z→P_(E_1)] and [P_Z→P_(P_2)]
in degrees −1,0. Degree-zero chain maps modulo chain homotopy, with
ordinary composition, form exactly the finite-dimensional algebra (4).
This supplies actual maps and multiplication, not merely the matrix.

## 4. A determinant-preserving paired quotient lemma

Here is a general statement whose hypotheses are all verified above.
Let A be a split basic finite-dimensional algebra, P one of its
indecomposable projectives with End_A(P)=k, and M the sum of the
remaining projectives. Let Q_1,Q_2 be distinct indecomposable summands
of M and let f_i:P→Q_i be monomorphisms. Suppose

```
Hom_A(P,M)=im[Hom_A(Q_1,M)f_1]
           ⊕im[Hom_A(Q_2,M)f_2].                    (10)
```

Set D_i=coker f_i. Then M⊕D_1⊕D_2 is basic with one more
indecomposable summand than M⊕P, and

```
det C(End_A(M⊕D_1⊕D_2))=det C(A).                  (11)
```

No global-dimension or Cartan-invertibility hypothesis is required.
The indecomposability proof is the argument of Section 3: the
cokernel has no projective summand, its stable endomorphism ring is
k, and the distinct projective covers distinguish the two cokernels.

To prove the determinant identity, write the source Hom matrix as

```
[[R,u],
 [v,1]],
```

where R is the retained Hom matrix. Let q_i denote the retained
coordinate of Q_i, and let r_i be the rank row of the i-th restriction
map in (10), so r_1+r_2=v. Projectivity and the two monomorphisms give

```
Hom(M,D_i) dimensions =R q_i−u,
Hom(D_i,M) dimensions =q_i^tr R−r_i.
```

For the lower block,

```
dim Hom(D_i,D_j)=R_(q_i,q_j)−u_(q_i)−(r_i)_(q_j)+δ_ij.
```

Indeed Hom(Q_i,D_j) is the quotient of Hom(Q_i,Q_j) by the
u_(q_i)-dimensional space factoring through f_j. Its restriction
to Hom(P,D_j) has rank (r_i)_(q_j)−δ_ij: the class of f_j is
in the i-th image exactly when i=j, by the directness of (10).

Subtract the retained Q_i column from the i-th new column, then
subtract the retained Q_i row from the i-th new row. These are
integral determinant-one operations and give

```
[[ R,  −u, −u],
 [−r_1, 1,  0],
 [−r_2, 0,  1]].                                    (12)
```

Its determinant is det(R−u(r_1+r_2))=det(R−uv). Eliminating the
bottom-right entry 1 in the original source matrix gives the same
determinant. This proves (11), without taking R inverse.

This is a theorem about two actual quotient modules and complementary
restriction-map images. It is not an assertion that arbitrary choices
of monomorphisms preserve the determinant, or that the operation
preserves or improves global dimension.

## 5. Application and exact scope

Apply the lemma to P=P_Z, Q_1=P_(E_1), Q_2=P_(P_2), using (6).
The original Λ has determinant −1, so the algebra (4) also has
determinant −1. As a numerical check on the same formula, eliminating
H_9 leaves the exact two-by-two Schur block

```
[[ 1/2, −1/2],
 [−3/8,  5/8]],
```

of determinant 1/8; det H_9=−8. Thus the pair restores determinant
−1 even though either individual replacement would have determinant
−4 or −5, respectively.

The new algebra has eleven simple labels while the mutated A' has
ten. Their perfect derived categories have different Grothendieck
group ranks, so they are not derived equivalent. Thus inherited
singularity cannot be asserted merely by invoking the preceding
tilting equivalence. A separate kernel calculation is required.
That calculation is assigned to the other constructing agents; no
homological success is claimed by the source construction here.
