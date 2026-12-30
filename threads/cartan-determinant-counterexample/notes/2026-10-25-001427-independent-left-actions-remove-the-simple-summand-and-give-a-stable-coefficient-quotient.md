# Independent nilpotent left actions and the stable maps into the first kernel

Date: 2026-10-25T00:14:27+09:00
Agent: /root/graded_realization
Recorded by: /root
Constructing attribution: /root/graded_realization.
Coauthor construction: /root selected the six-dimensional coefficient
algebra and the independent left path actions, and identified the need
to retain tensor balancing in any proposed return map. The exact
terminal-summand criterion is the constructing input of
/root/field_reductions in `2026-10-25-001427-the-exact-terminal-simple-summand-criterion-for-active-coefficient-actions.md`.
Status: proved/agent in the scopes stated below, over Q; not independently
audited or owner-checked. No computation is used in this symbolic construction.

The source, first ordinary kernels, and stable-Hom quotient are complete.
The final section records a genuine natural map for a balanced evaluator
and the extra hypothesis that makes it split. It does not claim an
unconditional self-return or finite global dimension.

## 1. The actual associative source

Let

```text
T=Q[x,y]/(x³,y²),       xy=yx,
I=(x,y),       epsilon(x)=epsilon(y)=0,
u=x²,          v=x²y.
```

The basis is 1,x,y,x²,xy,x²y. The elements 1,x,u,v are linearly
independent, and xu=xv=0. Use the directed quotient with arrows
a,b:0→1 and a',c,d:1→2 and relations bc=bd=0. The coefficient
bimodule Jc has T in every Peirce position except Jc20=I. Its actions
are

```text
left a,a': identity,     left b=L_x, c=L_u, d=L_v,
right a,a': identity,    right b=0, c=R_x, d=R_y.
```

The directed left relations hold because xu=xv=0. Left and right
actions commute, including at the exceptional position. Retain

```text
bc=z02(1),          bd=z02(y),          Jc²=0.                  (1)
```

The cocycle identities hold for the same endpoint reason as in the
preceding two-sided source: there are no directed radical triples,
and a cocycle output at (0,2) cannot be extended on either side.
Thus (1) defines an actual associative algebra R. The coefficient
ideal is square zero, R/Jc is the specified directed quotient, and
R is split basic. The right-projective-row Cartan is

```text
       [7 8 10]
C =    [6 7  9],       det C=-1,        dim R=65.
       [5 6  7]
```

The indecomposable projectives have dimensions 25,22,18.

The right source modules retain the forms

```text
J1=(T,T,T),       X=rad P2=(I,T,T),       dim X=17,
U=(I tensor_k P0)⊕P1,                    dim U=147,
K=ker(rho:U→X),                          dim K=130.
```

Here a:X0→X1 is inclusion, a' is the identity, b=0,c=R_x,d=R_y,
and Jc annihilates X,J1. The cover sends i tensor e0 to i and the
P1 generator to 1. The strict left T action, its vertexwise section,
and the general pushout description of U are unchanged. In particular

```text
X_left ≅ T²⊕I,     U_left ≅ T^22⊕I^3,     K_left ≅ T^20⊕I².
```

These are direct-sum decompositions, not powers of the ideal. They
give tensor exactness of the source for every right T-module and a
split left-T embedding X→K. They do not split its R-module extensions.

## 2. The first source kernel has no S2 direct summand

The coefficient submodule Ccoef=(I tensor J0)⊕J1 has dimension 108.
For r in I define B_r=r tensor b and B'_r=r tensor ba'. For any
r in T define

```text
C(r)=delta(r) tensor ac-rx tensor aa'+epsilon(r)c,
D(r)=delta(r) tensor ad-ry tensor aa'+epsilon(r)d.
```

Together with Ccoef these give all of K: the vertex-one directed
part is B_I and the vertex-two directed part is B'_I⊕C(T)⊕D(T).
Its dimension vector is (36,41,53).

Identify Ccoef with T tensor_k J1 by

```text
Phi(r tensor j)=(delta(r) tensor a j,epsilon(r)j).
```

The full terminal coefficient actions are then

```text
B'_r z2j(a)=Phi(r tensor x a),
C(r) z2j(a)=Phi(r tensor u a-rx tensor a),
D(r) z2j(a)=Phi(r tensor v a-ry tensor a).        (2)
```

The directed actions B_r a'=B'_r, B_r c=r tensor z02(1),
B_r d=r tensor z02(y), together with the ordinary coefficient-row
actions, complete the R-module description.

The supplied exact terminal criterion applies because 1,x,u,v are
linearly independent. It gives no nonzero directed coefficient-
annihilated vector, even after mixing B' with C,D. All coefficient
socles at vertex two already lie in K rad R. Consequently K has
NO direct summand S2. This is a genuine change from the preceding
Auslander two-sided source, where ba'+ac-aa' restored three such
summands. No old terminal-simple recurrence is used here.

## 3. The radical-P0 kernel and its next ordinary cover

Set R0=rad P0. The map (a,b):P1²→R0 is onto. Its kernel K0 has
dimension 20 and the exact presentation

```text
0→J1→K0→S2²→0,
j↦(-xj,j),
c0=(-z12(1),c),       d0=(-z12(y),d).            (3)
```

The actual new products are

```text
c0 z2j(a)=image_J1(u a),
d0 z2j(a)=image_J1(v a).                         (4)
```

Since u,v are linearly independent, no nonzero quotient vector has
a lift annihilated by Jc: adding a J1 vector cannot change (4).
Thus the extension (3) is nonsplit and K0 has no S2 direct summand.
Equivalently it is the pushout of 0→X²→P2²→S2²→0 along

```text
(L_u,L_v):X²→J1.                              (5)
```

The relation v=uy does not split the two terminal copies: the
endomorphism L_y:X→X need not lift to an endomorphism of P2.
Indeed restrictions of End_R(P2) to X are only scalar identities;
its coefficient-row endomorphisms restrict to zero.

There is an explicit next ordinary projective cover. Let
mathcal B={1,x,y,x²,xy}. Take

```text
Q0=(direct sum over r in mathcal B of P0_r) ⊕ P2_c ⊕ P2_d.
```

Send each P0 generator to r in the vertex-zero coefficient row,
and the two P2 generators to c0,d0. This is onto: the missing
vertex-zero coefficient x²y is c0 z20(y), and all row spaces
transport along a,a'. It is minimal. At vertex zero the radical
image is kuI+kvI=kx²y, so there are five top generators; at vertex
two the two terminal tops are independent. There is no vertex-one
top because a transports the entire coefficient row.

Let nu:P0→J1 send e0 to 1. Its values on directed a,aa',ac,ad are
1,1,x,y; it kills b,ba' and all coefficient rows. Then the kernel
of Q0→K0 is the concrete submodule

```text
L0={ ((p_r),xi_c,xi_d) in P0^5⊕X² :
       sum_r r nu(p_r)+u xi_c+v xi_d=0 in J1 }.                 (6)
```

The P2 top coordinates must be zero, which explains the X² in
(6). The domain in (6) has dimension 159 and its row map is onto
J1 of dimension 18, so dim L0=141. This is an exact next kernel
presentation, not a claim that it splits or that applying a
relative Hom functor preserves its epimorphism.

## 4. An exact stable-Hom quotient into K

Every map X→K has coefficient-row image. At vertex zero this is
automatic. At vertex one the only other possible image is a B_r;
its product with z1j(1) is r tensor x, which is nonzero unless
r=0. Since X is annihilated by Jc, no such image occurs. Finally
a' is surjective on X, so its vertex-two image is also in the
coefficient rows. Therefore

```text
Hom_R(X,K)=Hom_R(X,Ccoef)=T tensor_k T=:C.      (7)
```

The first factor indexes the regular left-T coefficient in Phi;
the second factor is the left-multiplication parameter for X→J1.
Precomposition by End_R(X)=T makes C a right T-module on its second
factor. This is the coefficient module used below.

Let P be the submodule of maps in (7) that factor through an R-
projective module. Maps X→P_i have coefficient-row image and are
parametrized by T. A map P0→K kills these rows, because K0 is
annihilated by Jc. A map P1→K can contribute only from B_I, giving
I tensor xT. Maps from P2 give exactly the products in (2).
Consequently P is the right T-submodule generated by

```text
I tensor xT,
r tensor u a-rx tensor a,
r tensor v a-ry tensor a        (r,a in T).      (8)
```

This lists all projective factorizations, not merely a convenient
subset of them.

Define the actual algebra endomorphism

```text
phi:T→T,       phi(x)=x²,       phi(y)=x²y.
```

It respects x³=y²=0 and commutativity. The right T-linear map

```text
chi:C→T,       chi(r tensor a)=phi(r)a          (9)
```

kills all generators (8). In particular phi(I)xT=0. Conversely,
the two relation families in (8) reduce every r tensor a to
1 tensor phi(r)a. The remaining family introduces no further
relation because phi(I)xT=0. Thus chi gives the exact quotient

```text
underline Hom_R(X,K)=C/P ≅ T_right.            (10)
```

Its inverse sends a to the class of 1 tensor a. The nonzero stable
maps in (10) are concrete new structure despite the absence of a
terminal simple summand in K.

## 5. A full K approximation and the legitimate tensor-balanced map

This section concerns only an unbuffered generator

```text
G=R_inflated ⊕ direct sum_i E_(Z_i),
H=Hom_B(G,-),       B=R⋉Hom_T(X,K),
E_Z=(Z tensor_T U)_first⊕(Z tensor_T U)_second.
```

The action is evaluation from the second copy into the first K copy.
The source split test maps give image K_Z(first), annihilator
U_Z(first)⊕K_Z(second), and the actual common-intertwiner theorem
of `2026-10-24-235531-evaluation-operators-are-controlled-by-a-split-coefficient-inclusion.md` applies:
X contains T and is a split summand of K.

Choose a full right add{Z_i}-approximation p:N→C. For example, use
one Z_i copy for every member of a basis of Hom_T(Z_i,C), and let
p be the sum of those basis maps. Choose an ordinary R-projective
epimorphism q_R:Q_K→K. It can be specified without any minimality
assumption by a copy of P_j for each chosen basis vector of K e_j,
whose generator maps to that vector.

The map p defines a map a_p:X_N→K through the tensor-Hom identification
(7). The actual epimorphism

```text
q:Q_K⊕E_N→K,
q(r,(u,v))=q_R(r)+a_p rho_N(u)                 (11)
```

is a full right add(G)-approximation. The first quotient component
X_Z of a map E_Z→K is covered by p. Its second component U_Z is
covered by q_R: the general strict-source pushout gives U_Z as a
sum of P0,P1,Y, and Hom_R(Y,K)=0 because a:K0→K1 is injective.
Old projective sources lift by surjectivity of q_R.

Put L=ker q, J=im(chi p) as a right T-submodule of T, and write
pbar:N→J for the resulting epimorphism. For every map E_Z→L, let
h:Z→N be the induced common intertwiner of its E_N component.
Restricting the kernel equation to the first source copy gives

```text
chi p h=0,       hence pbar h=0.               (12)
```

Indeed the Q_K component gives a projective factorization, killed
by chi. The zero-intertwiner correction gives zero after rho_N:
maps X_Z to P0/P1 have coefficient image, while maps to a Y summand
land in rad Y, and rho_N kills these respective subspaces. Thus
the only remaining term is p h, modulo the projective factors (8).

There is a valid tensor-balanced R-map from L to U_J obtained by
projecting to the second U_N coordinate and applying

```text
pbar tensor_T id_U : N tensor_T U → J tensor_T U.               (13)
```

It kills M-action images, so it is B-linear as a map to the inflated
U_J. It need not have image in K_J on every vector of L. However,
after composition with any G-source map, (12) puts its image in
K_J=J tensor_T K. This therefore defines a genuine natural map

```text
H(L) → H(K_J).                                (14)
```

Neither surjectivity nor splitting of (14) is asserted in general.
If pbar has a RIGHT T-LINEAR section s:J→N, then there is the actual
B-linear map

```text
K_J→L,       k↦(0,(0,(s tensor_T id_K)k)),       (15)
```

and (14) composed with H(15) is the identity. Thus a right T-linear
section is a sufficient extra hypothesis for a split returned module
H(J tensor_T K). When J=T this returns H(K); when J is proper it
returns the indicated tensor module, not an unspecified number of
copies of K.

A k-linear functional on N does NOT in general define a map
N tensor_T U→U. Hence the rank of chi p alone cannot supply a
projection or a direct-summand multiplicity. In particular a nonzero
J, even though (10) is regular T, does not establish an arbitrary-
family self-return. If regular T is retained, pbar can be chosen
split onto T, but that case is already separately excluded by
`2026-10-25-001427-regular-coefficient-summands-force-an-even-basic-cartan-determinant.md`. No claim for the unresolved proper-J
case follows from that special case.

The present completed output is the new source, its nonsplit ordinary
kernel, the absence of S2 direct summands in K, the exact stable
quotient (10), and the balanced map (14) with its explicit splitting
hypothesis. The projective dimension of a general returned tensor
module and any closure without that hypothesis remain open here.

## Canonical implications

This result changes the balanced-construction boundary only at the stated
scope. The complete source maps, conditional splitting hypotheses, and
ordinary finite-resolution example are distinct pieces of evidence; none
provides a CDC counterexample. The constructing-agent arguments remain
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `df27f5d03da62ba7404b487a5fb2a1b4d2a17b241ef994bd60a31f4597ab9459` before date, link, and
record normalization.
