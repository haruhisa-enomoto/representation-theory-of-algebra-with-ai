# A two-periodic coefficient row at the balanced sixteen-object completion

Date: 2026-10-24T19:41:42+09:00
Agent: /root/graded_realization
The defect-pairing interpretation is joint development with `/root`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The full balanced completion still has an explicit two-periodic module.
It is the full coefficient row J1=(T,T,T), not the smaller module
J=(I/I^2,T/I^2,T/I^2) already included in the completion. Its two
approximations are ordinary inflated-module maps, and remain full for
the balanced coefficient objects. The final sections identify exactly
how an additional module can change these approximations.

The actual sixteen-object source and all its constituent descriptions
are the constructing input of `/root/geometric_orientation` in
[`2026-10-24-190733-completing-the-balanced-source-and-image-quotients-gives-a-singular-cartan-matrix.md`](2026-10-24-190733-completing-the-balanced-source-and-image-quotients-gives-a-singular-cartan-matrix.md).
The source Hom formulas are used with their provenance, not independently
audited. The original source identity for the kernel of (a,b) is the
constructing input in
[`2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md`](2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md).

## 1. The distinct full coefficient row

Use the fixed exterior source R over Q, with T the exterior algebra
on x,y and I=rad T. Let B_ev be the balanced evaluation algebra.
All ordinary R-modules below are inflated to B_ev.

The actual G16 list consists of

```text
P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X,
J=(I/I^2,T/I^2,T/I^2),       X=(I,T,T).
```

Write Lambda=End_(B_ev)(G16) and H=Hom_(B_ev)(G16,-).
The target of this note is instead

```text
J1=(T,T,T),       dimvec J1=(4,4,4).
```

Its maps a,a' are identities, b is zero, c,d are right x,y,
and its coefficient-ideal action is zero. It is the actual
coefficient row of P1. There is an exact sequence

```text
0 -> X --i--> J1 -> S0 -> 0.                      (1)
```

End_R(J1)=T by the identity a,a' and the x,y actions, so J1
is indecomposable. It is not one of the eleven inflated
indecomposables listed above.

## 2. The full approximation of J1

Put u=z_10(1) in J1 e0. Define

```text
q_J:P0 direct_sum X -> J1,
q_J(p,x)=u p+i(x).                                (2)
```

This is an ordinary epimorphism, and

```text
ker q_J is isomorphic to rad P0,
p |-> (p,-u p),       p in rad P0.                (3)
```

Indeed uP0 supplies the missing vertex-0 unit in (1); its
radical has image in X, and its top does not.

The map (2) is a full right-add(G16) approximation. For the
inflated sources this can be checked directly:

* Maps from the old projectives lift through the epimorphism.
* Maps from P1,P2,Z,S2 into J1 have image in X. Maps from
  S0 are zero, because a is injective in J1.
* A map Y=P0/aP1->J1 is zero for the same a equation.
* A map Z0=P0/(ac,ad)->J1 sends its generator to an element
  t of T with tx=ty=0, hence to I. It therefore factors X.
* A map Axy->J1 is specified by p,q in T satisfying
  px=0, qx+py=0, qy=0. The first and last equations force
  both augmentations to vanish, so its vertex-0 image lies
  in I and it factors X.
* A map X->J1 has vertex-0 image in I. A map J->J1 is
  determined by a coefficient in ann_T(I^2)=I and also
  has vertex-0 image in I. Both therefore factor X.

For the balanced sources, the actual quotient is

```text
F_i/F_iM=O_i direct_sum X_i direct_sum S2^(b_i).
```

Every O_i is a sum of P0,P1,Y,Axy,Z0, and
X1=S0^2 direct_sum Z, X2=S0 direct_sum J, X3=X4=X5=X.
All their maps to J1 have just been covered. Hence every
F_i map factors (2). This proves the actual exact sequence

```text
0 -> H(rad P0) -> H(P0) direct_sum H(X) -> H(J1) -> 0.          (4)
```

Both middle summands are Lambda-projective because P0,X
belong to G16.

## 3. The full approximation of rad P0

The ordinary map

```text
q_A=(a,b):P1^2 -> rad P0                          (5)
```

is epic with actual kernel J1 direct_sum S2^2. One source
description of this kernel is the graph of the map
-a^(-1)b on J1 direct_sum kc direct_sum kd in the second
P1: the directed e1 and a' components of that second P1
cannot occur in a kernel vector. The c,d summands are
actual terminal simples, using bc=z_02(1), bd=z_02(y).

The map (5) is also a full right-add(G16) approximation.
Old projective maps lift. Maps from X,J,Z into rad P0 have
coefficient-row image and lift through the isomorphism
a:J1->J0. Maps from S2 land in the coefficient socle or
the directed ac,ad vectors, all lifted through a:P1->P0.
Maps from S0 vanish. A Y map to P0 is zero; maps from Axy
or Z0 into P0 have coefficient-valued generator images
and again lift through a. Finally the balanced-source
quotients reduce to precisely these constituents and
ordinary projectives, as in Section 2.

Applying H to the actual kernel gives

```text
0 -> H(J1) direct_sum H(S2)^2 -> H(P1)^2
  -> H(rad P0) -> 0.                              (6)
```

The copies H(S2) are now projective: S2 is an actual G16
summand. Equations (4),(6) therefore prove

```text
Omega_Lambda^2 H(J1) is stably isomorphic to H(J1).              (7)
```

This is a new pair of full approximations for G16. It does
not reuse the old simple prefix, which changed when the
balanced source and S2 were adjoined.

## 4. Nonprojectivity and the obstruction to termination

The module H(J1) is nonprojective. If it were projective,
restrict a projective decomposition to the old inflated R
summand. Each H(F_i) restricts to ann_M(F_i)=U_i direct_sum
ker(O_i->X_i), with dimension larger than 12, so none can
occur. Every other indecomposable Lambda-projective
restricts to its listed inflated R-module. Since J1 is
indecomposable and is absent from that list, no direct sum
of these restrictions can equal J1.

Alternatively, (4) could not split after restriction to R:
J1 is not a direct summand of P0 direct_sum X. In either
form, nonprojectivity combined with (7) proves

```text
pd_Lambda H(J1)=infinity.
```

Thus the known singularity of G16 has a concrete periodic
module. Adjoining X,S0,S2 and the smaller J has not made
the inherited source resolutions terminate: the full row
J1 and rad P0 remain the two successive relative kernels.

## 5. The exact two-defect interface for any new module

Let W be any actual finite-dimensional B_ev-module. It need
not be inflated. Define the two finite-dimensional cokernels

```text
D_J(W)=coker[Hom_B(W,P0 direct_sum X)->Hom_B(W,J1)],
D_A(W)=coker[Hom_B(W,P1^2)->Hom_B(W,rad P0)],
d_J=dim D_J(W),       d_A=dim D_A(W).              (8)
```

These are the actual new-source lifting defects of (2),(5).
They identify which map in the periodic prefix changes
after adjoining W.

The parent's Cartan-kernel pairing is

```text
beta(W)=dim Hom_B(W,P0)-2 dim Hom_B(W,P1)
        +2 dim Hom_B(W,S2)+dim Hom_B(W,X).
```

There is the exact identity

```text
beta(W)=d_A(W)-d_J(W).                            (9)
```

To prove it, put b(W)=rank[Hom(W,J1)->Hom(W,S0)] and
c(W)=rank[Hom(W,P0)->Hom(W,S0)]. Sequence (1) identifies
Hom(W,J1)/Hom(W,X) with the first image. The contribution
of P0 in (2) is exactly the second image, so d_J=b-c.
The sequence 0->rad P0->P0->S0->0 gives

```text
dim Hom(W,P0)=dim Hom(W,rad P0)+c.
```

Sequence (5) with its actual kernel gives

```text
2 dim Hom(W,P1)
 =dim Hom(W,J1)+2 dim Hom(W,S2)
  +dim Hom(W,rad P0)-d_A.
```

Substituting these and dim Hom(W,J1)=dim Hom(W,X)+b
in beta proves (9), entirely from exact source maps.

For an indecomposable inflated W not isomorphic to P0,
c(W)=0: a map W->P0 meeting its simple top would be an
epimorphism and would split P0 from W. In that case
d_J=b, recovering the parent's more specific formula.

## 6. Actual corrected kernels after an adjunction

Choose representatives f_1,...,f_(d_J):W->J1 of a basis
of D_J(W), and g_1,...,g_(d_A):W->rad P0 of a basis of
D_A(W). For Gplus=G16 direct_sum W the full approximations
are exactly

```text
(q_J,f_1,...,f_(d_J)):
  P0 direct_sum X direct_sum W^(d_J) -> J1,

(q_A,g_1,...,g_(d_A)):
  P1^2 direct_sum W^(d_A) -> rad P0.              (10)
```

Every old source already lifted, and the representatives
supply precisely the new W defects. Their ordinary kernels
K_J(W),K_A(W) are the actual pullback extensions

```text
0 -> rad P0 -> K_J(W) -> W^(d_J) -> 0,
0 -> J1 direct_sum S2^2 -> K_A(W) -> W^(d_A) -> 0.  (11)
```

Their extension coordinates are the connecting images of
the chosen representatives. The cokernels in (8) inject
into the respective Ext^1 groups, so any nonzero defect
supplies a nonzero extension class.

Applying Hom_B(Gplus,-) to (10) gives the actual next
projective kernels. Applying it to the quotient maps
in (11) need not be surjective: the connecting maps are
exactly what prevents that shortcut. Thus the new W copies
cannot simply be discarded as projective summands of
these kernels.

If both defects vanish, (4),(6) remain full and retain the
same periodic obstruction. A one-object unit repair has
beta=+1 or -1, so (9) forces unequal defect dimensions;
at least one of the two covers must change. The exact
pullbacks (11), rather than those dimensions alone, decide
whether a periodic return survives.

For orientation, the parent's supplied pairings are
(alpha(J1),beta(J1))=(1,-1) and
(alpha(rad P0),beta(rad P0))=(-1,1). Adjoining either
returned module alone gives determinant +1. No finite
global dimension is inferred from those signs. Whether
an actual same-sign unit repair necessarily retains a
return is not proved here; the concrete remaining
obligation is the kernel pair (11) for such a module.
