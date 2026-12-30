# A source kernel with nonzero coefficient-ideal action and its exact return

Date: 2026-10-24T18:31:59+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; no independent audit or owner check.
No computation or candidate search is used.

The parent supplied the actual pullback kernel below as the next
construction beyond coefficient-row kernels. This note constructs its
embedding and full approximation, and proves a four-step return for
the resulting source. The universal theorem requiring KJ=0 is not
applied. The ordinary quotient-source Hom/basicness theorem for
arbitrary K<=rad(P1^m) is the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md`](2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md),
Sections 3--4.

## 1. The actual kernel and pullback

Use the exterior ordinary source R with T=Q<x,y>/(x^2,y^2,xy+yx),
I=rad T and z=xy. Write f1,f2 for the two coordinate vectors
of T^2, to distinguish them from the primitive idempotents of R.
Inside P1^2 define K by

```text
K e0=A=I f1 direct_sum k(f1+z f2),
K e1=B=T f1 direct_sum k z f2,
K e2=B direct_sum k a'_1.                          (1)
```

The coefficient vectors have their usual right actions:
a,a' are inclusions, b is zero, c,d_a multiply by x,y.
The directed vector a'_1 acts on J as a' in the first
P1 copy. Its image is precisely the coefficient radical
of that embedded P2, namely (I f1,T f1,T f1), which is
contained in (1). Thus K is an actual submodule of
rad(P1^2), with dimension vector (4,5,6).

In particular

```text
a'_1 z_21(1)=z_11(1) f1 != 0,
```

so KJ is nonzero. This is outside the coefficient-row
singularity theorem's hypothesis.

Let W=k a' direct_sum J1 in the first P1 copy. There is an
exact sequence 0->P2--a'->W->S0->0. Let A012 be the
three-vertex identity chain, with a,a' identities and
all other radical actions zero. The kernel K is the
actual pullback of W->S0 along A012->S0. Embed that
pullback into P1^2 by

```text
(w,alpha) |-> (w,z alpha)
```

at the three vertices, using the coefficient-socle chain
z in the second copy. At vertex 0 the pullback equation
is epsilon(w)=alpha, giving A in (1); at vertices 1,2
there is no equation, giving the other two rows.

The resulting extension 0->P2->K->A012->0 is nonsplit.
A lift of the quotient's vertex-0 generator has first
coefficient of augmentation one. After applying a, its
c image has a nonzero degree-one x component, whereas
c is zero on A012. Thus no section exists.

## 2. The exact Hom input and Cartan sign

For a coefficient source X_C, the a' equation forces
its image in K to be coefficient-valued. Its vertex-1
parameter therefore belongs to

```text
N=T f1 direct_sum k z f2.
```

Every such parameter has its I multiples in I f1<=A,
and these are all possibilities. The first coordinate
maps factor through the monomorphism a'_1:P2->K;
the second coordinate is the z-chain and factors
through Z. The five actual Hom dimensions are

```text
d=(2,4,5,5,5),
dim Hom_R(Z,K)=2.
```

Here the augmentation rank is 1, the core dimension
is 5, and its socle dimension is 2. The row deficit
is delta=5-4=1. The supplied source compiler consequently
has

```text
q=d-(1,3,4,4,4)delta=(1,1,1,1,1),
gamma=2-delta=1,
det Cartan=2-(-15,21,27,-23,-18)q-11gamma=-1.
```

The homological argument below does not use this
determinant to infer any resolution property.

## 3. The full approximation of K and its kernel

Let

```text
u'=z_10(1) f1+z_10(z) f2,
j2:Z->K,    bar b|->z_11(z) f2, bar ba'|->z_12(z) f2.
```

Define the actual R-map

```text
q_K:P2 direct_sum P0 direct_sum Z -> K,
q_K=(a'_1,u',j2).                                 (2)
```

The P2 and Z maps form a monomorphism P2 direct_sum Z->K,
whose cokernel is S0. The P0 map lifts the projective
cover P0->S0. Hence the kernel of (2) is a graph over
rad P0. Explicitly define R-maps

```text
nu:rad P0->P2,
nu(a)=z_21(1),    nu(aa')=z_22(1),
nu(ac)=z_22(x),   nu(ad_a)=z_22(y),
nu(b)=nu(ba')=nu(J0)=0;

delta:rad P0->Z,
delta(a)=bar b,   delta(aa')=bar ba',
delta(b)=delta(ba')=delta(ac)=delta(ad_a)=delta(J0)=0.
```

Then u'v=a'_1 nu(v)+j2 delta(v), and

```text
v |-> (-nu(v),v,-delta(v))                        (3)
```

identifies rad P0 with ker q_K. All these are ordinary
R-maps; after inflation they are also maps over the
evaluation algebra.

Use the actual source D0=P1^2/K, V=S tensor P1^2,
M=Hom_S(S tensor D0,I'), with I'=ker(U'->X), and
let G consist of the old R-projectives, the five
coefficient objects E_C, and Z. Put H=Hom_B(G,-).
The supplied Hom theorem gives

```text
E_C/E_CM=X_C direct_sum P1^(2 dim C).              (4)
```

The map (2) is a full right-add(G) approximation.
Section 2 factors every X_C part through P2 or Z.
The P1 parts in (4) lift through the R-epimorphism
(2), because they are projective. Old R-projectives
lift similarly. A map from Z is determined by a
coefficient socle vector in B; its first-coordinate
part factors through P2 and its second through j2.
These cover every generator source. Applying H yields

```text
0 -> H(rad P0) -> H(P2) direct_sum H(P0) direct_sum H(Z)
  -> H(K) -> 0.                                  (5)
```

The Z term matters for this relative approximation,
even though P2 direct_sum P0 already generates K as
an R-module. The second z-chain does not lift from
Z through those two summands: Z->P0 is coefficient-valued
and killed by u', while P2 has only first-coordinate image.

## 4. The next cover is also full for this changed source

The ordinary cover

```text
(a,b):P1^2 -> rad P0
```

has kernel J1 direct_sum S2^2, via

```text
v |-> (-a^(-1)(bv),v),
v in J1 direct_sum kc direct_sum kd_a.             (6)
```

Indeed a:P1->P0 is monic, and the e1,a' components of
v would produce the independent directed paths b,ba';
all the displayed remaining components do land in aP1.

This cover is full for the present G. Every X_C->P0 map
is coefficient-valued: annihilation by J excludes e0
and all a,b components, since their coefficient actions
are respectively 1 and x; the onto a' map of X_C then
forces the last component to be coefficient-valued.
The same argument treats Z. These maps lift through a.
The P1 parts in (4) and old projective sources lift
through the R-projective cover. Thus

```text
0 -> H(J1) direct_sum H(S2)^2 -> H(P1)^2
  -> H(rad P0) -> 0                               (7)
```

is exact for this new nonzero-J source.

## 5. A new four-step return

Write N_old=H(S2). Since the evaluation source is P1^2,
all coefficient-object maps to S2 are zero; so are the
maps from Z. Therefore H(P2)->N_old is an epimorphism
with nonzero kernel H(X). Its source is indecomposable
projective, so N_old is nonprojective.

The actual approximation E_T direct_sum Z->X is still
(rho_T,j). The full quotient-source Hom theorem applies
to the present K even though KJ is nonzero: it gives one
common coefficient intertwiner and correction image
U_T direct_sum K^4. The U-side correction factors through
X_C->U_T and is killed by rho_T. Hence the intertwiner
into the kernel of this approximation again has image
in k xy. After subtracting the canonical E1 map, it is
annihilator-valued.

The three V-coordinate projections at 1,x,y consequently
give natural H-level retractions onto H(K), with actual
sections from the annihilator. Thus, writing Q_X for
this first-X kernel,

```text
H(Q_X) contains H(K)^3 as a direct summand,
0 -> H(Q_X) -> H(E_T) direct_sum H(Z)
  -> H(P2) -> N_old -> 0.                         (8)
```

Nothing in this projection argument requires KJ=0;
the target K is inflated only with respect to the new
evaluation ideal M, and its full old R-action is retained.

Equations (5),(7) make N_old^2 a returned summand after
two projective steps from H(K). Equation (8) returns
H(K)^3 after two steps from N_old. Consequently for
every i>=1 and every test module Y,

```text
Ext^i(N_old,Y)^6 is a direct summand of Ext^(i+4)(N_old,Y).
```

A finite positive projective dimension is impossible
by taking i equal to that dimension and choosing a
detecting Y. Projectivity was already excluded. Thus
the specified new source has infinite global dimension.

This is a separately constructed return for a kernel
with nonzero old coefficient-ideal action. It does not
extend the universal coefficient-row theorem by silently
dropping its hypothesis, and no further source variation
is undertaken in this note.
