# A coefficient-line tower and the attached-row pushout

Date: 2026-10-25T02:06:07+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed the iterated coefficient-line
relations and the two kernel maps. `/root/field_reductions` constructs
the exact nonextension test for maps to T_z. Status: `proved/agent`
over Q; not independently audited or owner-checked. No computation is
used.

The tower below removes the ordinary-top maps from its pushout quotient
to T_z while preserving the required determinant defect. It does not
remove the different, cross-block evaluator loop arising when the same
T_z is retained in both evaluation sources. That separate obstruction
is `2026-10-25-020607-a-shared-nonprojective-cut-forces-a-cross-block-loop.md`.

## 1. The literal tower

Use the current repaired source R and coefficient elements
`f,z=fy`, with f and z linearly independent. The cut module is
`T_z=P2/kz22(z)`. For `m>=1`, take m copies of P2, labeled e_1,...,e_m,
and impose the following relations at vertex two:

```text
r_1=z e_1,
r_i=z e_i-f e_(i-1),       2<=i<=m.
```

Here `t e_i` means the coefficient vector z22(t) in the i-th copy.
Each relation is an ordinary S2 vector: it lies in the coefficient
ideal at vertex two, and the coefficient ideal has square zero. Put

```text
Y_m=P2^m/span_k(r_1,...,r_m).                                (1)
```

The relations are independent, since the coefficient of z in the last
nonzero block cannot cancel. Thus

```text
dimvec Y_m=(m(d-1),md,md),       dim Y_m=m(3d-1).             (2)
```

The first r blocks inject as Y_r into Y_m: their intersection with
the relation space is exactly the span of the first r relations, by
the same last-block argument. The quotient is Y_(m-r). Hence (1)
has an actual filtration with m successive factors T_z. This is not
a direct-sum replacement of those factors.

## 2. Ordinary tops and split indecomposability

The ordinary top is S2^m. Let N_m be the shift `e_i->e_(i-1)`, with
`e_1->0`. An R-endomorphism of Y_m induces a matrix B on its m head
coordinates. Its images of the relations are

```text
z B e_i - f B N_m e_i.
```

Since f,z are linearly independent, membership in the original relation
space is equivalent to `N_m B=B N_m`. Conversely every matrix with
that property gives an actual endomorphism by acting identically on
the old P2 coordinates. The head endomorphism algebra is therefore

```text
Cent(N_m)=k[N_m].                                           (3)
```

The kernel of the map to (3) consists of maps sending heads to
coefficient vectors. Such maps kill the entire coefficient radical
and their pairwise products vanish. Since k[N_m] is local with residue
k, End_R(Y_m) is split local. In particular Y_m is indecomposable.

## 3. Maps to old projectives and to the path module

For a possible head image v in P0, write its directed terminal part
as a combination of `aa',ac,ad,ba'`. Its products with z and f are

```text
v z=chi(v) z,       v f=chi(v) f,
```

where chi is the sum of the aa' and ac coefficients. The corresponding
functional for P1 is the sum of the a' and c coefficients; for P2 it
is the e2 coefficient. These formulas use `fz=z,xf=hf=0` and the
current left actions `c=f,d=h`. Coefficient corrections kill both
products.

An m-tuple of images `(v_1,...,v_m)` therefore respects the relations
of Y_m exactly when

```text
chi(v_1)z=0,
chi(v_i)z-chi(v_(i-1))f=0       for 2<=i<=m.
```

Independence of f,z forces every chi(v_i) to be zero. Thus each
component independently factors through T_z, and also kills the
entire coefficient fT row in its block. Using the already constructed
T_z maps gives

```text
Hom_R(Y_m,(P0,P1,P2))=m(d+3,d+2,d).                         (4)
```

All coefficient vectors are killed in Z, so each of the m heads may
map independently to its vertex-two generator:

```text
dim Hom_R(Y_m,Z)=m.                                         (5)
```

For T_z as target, write the i-th head image as
`lambda_i e2+t_i`, with `t_i in T/kz` a coefficient vector. Its z
product is zero; its f product is `lambda_i f`. The tower relations
therefore force

```text
lambda_1=...=lambda_(m-1)=0,
lambda_m arbitrary,
t_1,...,t_m arbitrary.                                     (6)
```

In particular

```text
dim Hom_R(Y_m,T_z)=m(d-1)+1.                                (7)
```

## 4. An exact attached-row pushout

Let `Q_A=P0+P2_c+P2_d->A` be the ordinary attached-row cover. Its
actual split kernel, with all graph coordinates retained, is

```text
L_A=R0+X+J_(1-f),       R0=rad P0,
kappa(r,eta,w)=(r,-f nu(r)+w-h eta,eta).                    (8)
```

This is the source map in
`2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md`.

There is an R-map `beta_b:R0->Z` sending b and ba' to the two path
generators and killing a,aa',ac,ad and all coefficient rows. The map
`j_f:Z->Y_m` sending its two generators to f in the first block is
R-linear: `fx=0` and its d product z is zero in that first block by
the relation r_1. There is also an R-map `X->Y_m` obtained by left
multiplication by f and insertion into the coefficient rows of the
last block.

Choose the concrete combined map

```text
alpha:L_A->Y_m,
alpha(r,eta,w)=j_f beta_b(r) + (f eta)_last.                 (9)
```

Its third component is zero. Define the pushout with the indicated sign:

```text
W_m=(Y_m+Q_A)/{(alpha(l),-kappa(l)):l in L_A}.               (10)
```

Because kappa is injective, (10) has the actual short exact sequence

```text
0->Y_m->W_m->A->0.                                         (11)
```

Both parts of (9) have coefficient-row image. Equations (4)--(5)
show that every map `Y_m->P_i` or `Y_m->Z` kills alpha. Such a map
has the explicit extension to (10) which is zero on Q_A. Therefore
all connecting maps at these four targets vanish, and

```text
Hom_R(W_m,(P0,P1,P2))
 =(2d+1,2d+1,2d)+m(d+3,d+2,d),
dim Hom_R(W_m,Z)=m+2.                                      (12)
```

Every map in (12) has radical image in an old projective: this holds
for the maps from A, and for each map (4), and the displayed explicit
extensions add no other projective head. Thus W_m has no ordinary
projective direct summand.

## 5. The exact last-head obstruction

The field agent's constructing nonextension argument uses (8) as
follows. Restrict an arbitrary `Q_A->T_z` map to the X_eta summand.
Its P0 coordinate is zero on that summand. The two P2 head scalars
give exactly

```text
lambda_d id_X-lambda_c L_h,
```

so its vertex-one coefficient parameter belongs to `span{1,h}`.
Coefficient-valued P2 corrections kill X. On the other hand, the
last-head map of (6), composed with alpha on X_eta, has parameter
`lambda_m f`. Since f is outside `span{1,h}`, extension across Q_A
forces `lambda_m=0`.

Once that scalar is zero, a map `Y_m->T_z` is coefficient-valued and
kills every coefficient row of Y_m. It therefore kills all of (9).
Its explicit extension by zero on Q_A exists. The remaining maps
through A have zero ordinary head by the attached-row Hom calculation.
Consequently

```text
every map W_m->T_z has ordinary-top image zero,
dim Hom_R(W_m,T_z)=m(d-1)+2d-2.                             (13)
```

This removes all of the former first-diagonal ordinary-top projection
maps. It does not address the independent cross-block map between
copies of T_z inside the two evaluator sources.

## 6. Determinant defect and the remaining limitation

Use the exact additive Hom functional

```text
beta(N)=h(N,Z)-Hom(N,R) C_R^(-1)(0,1,1)^tr.
```

The attached-row and cut-projective calculations give
`beta(A)=3-2d` and `beta(T_z)=1`. Equations (12), with the connecting
maps proved zero rather than presumed exact, therefore yield

```text
beta(Y_m)=m,
beta(W_m)=3-2d+m.                                          (14)
```

At `m=2d-5`, (14) is -2. The arbitrary-first-quotient theorem in
`2026-10-25-020607-an-arbitrary-first-quotient-has-a-split-local-asymmetric-evaluator.md`
therefore constructs a split-local evaluator and a basic negative-unit
endomorphism algebra from this W_m.

However the first source in that theorem has a zero T_z summand, and
the fixed second source V also contains T_z. Their identity is a
separate upper-right evaluator map. The actual Gabriel-loop proof in
`2026-10-25-020607-a-shared-nonprojective-cut-forces-a-cross-block-loop.md` applies, even
after (13) has removed every map from the quotient W_m to that top.
Thus this tower is a valid extension mechanism and determinant
calculation, not a finite-global-dimension counterexample.

Source provenance: frozen scratch SHA256 `a351723e2f485374f23a999f28bd70bf4a9069fe335fbaa74de19607ae5e5107` before date, link, and record normalization.
