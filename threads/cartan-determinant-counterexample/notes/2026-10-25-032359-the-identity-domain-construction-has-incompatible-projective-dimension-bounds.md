# The attached-row approximation and a projective-dimension obstruction

Date: 2026-10-25T03:23:59+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: `/root` selected the attached-row approximation
and the projective-dimension comparison; the exact tower, opposite-corner
pushout, and Hom factorizations are the constructing inputs cited below.
Status: `proved/agent` over Q, not independently audited or owner-checked.
This is a new proof by full approximation maps, not an independent review
of the supplied source. No computation is used.

## 1. Scope and source maps

Use `2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md` and
`2026-10-25-032359-the-identity-domain-source-has-full-first-source-and-simple-covers.md`. Keep any positive m and write

```text
U=U_r, W=W_m, P=P_W=P0+P2_C+P2_D+sum_(i=1)^m P2_(Y_i),
q:U->W, ker q=B_b,
B=R semidirect Hom_k(A_C,B_b),
E=U(first)+A_C(second), ann E=U,
G=R+Z+S2+E, Gamma=End_B(G), H=Hom_B(G,-).
```

All the ordinary modules in the proof are inflated B-modules. The
coefficient algebra has dimension d=318351, and the negative-unit source
has m=d-1. The homological argument below works for every positive m in
this source.

Let A=J_f+kc+kd, with J_f=(fT,fT,fT). Its two attached heads have
coefficient products c J2j(t)=ft and d J2j(t)=ht. The actual ordinary
cover Q_A=P0+P2_C+P2_D sends its three heads to f,c,d. Its kernel has
the supplied isomorphism

```text
L_A=R0+X+J_(1-f),
kappa(r0,eta,j)=(r0,-f nu(r0)+j-h eta,eta),
R0=rad P0, X=rad P2.
```

Here nu:R0->X is the restriction of the row map P0->J1 sending
the P0 head to 1. In particular nu kills the coefficient ideal of P0.

The full ordinary cover p_U:P->U constructed in the companion has
kernel J=X+J_(1-f)+S2^(m-1), with inclusion j_U specified by

```text
X: eta |-> (-P0(r eta),-C h eta,D eta,-Y_m f eta),
J_(1-f): j |-> C j,
S2_i: 1 |-> Y_i z-Y_(i-1)f,                  2<=i<=m.    (1)
```

The presentation of U kills exactly these vectors. Its P0 coefficient
row embeds. The coefficient element r satisfies rf=r, ry=w!=0,
and z=fy. All symbols in (1) refer to the supplied actual source;
no ordinary direct-sum decomposition of U is assumed.

## 2. A complete evaluator approximation of A

There are m+1 particular maps E->A. Define theta_0 using the first
quotient E->W followed by W->A. For 1<=i<=m, define theta_i using
the ordinary map W->A which is zero on Q_A and sends the i-th tower
head to d, all other tower heads to zero. These maps are well-defined:
d z=d f=0, so they kill every tower relation and both f-row components
of the tower pushout attachment. Every theta_i is zero on the second
A_C coordinate of E.

On the first U coordinates their restrictions psi_i are

```text
psi_0: P0 head -> f, C -> c, D -> d, every Y_j -> 0;
psi_i: Y_i -> d, all other projective heads -> 0 (i>=1). (2)
```

The relations (1) are killed by (2). In particular the possible
last-tower term has image -d f eta=0.

The map

```text
Theta:E^(m+1)->A,        Theta=sum_(i=0)^m theta_i        (3)
```

is a full right add(G)-approximation. Here are the source checks.

* The ordinary Q_A->A factors through theta_0, using the natural
  Q_A->P->U subset E map. Thus every old projective map is covered.
* Hom_R(Z,A)=0, as proved in the attached-row border construction:
  a path map would require a right augmentation-socle vector in fT,
  whereas that socle is k zeta in the different left corner gTf.
* Every S2->A has coefficient-terminal image. Those vectors lift
  through P2_C->A, hence through theta_0.
* Every E->A factors through W+A_C. The actual tower calculation in
  `2026-10-25-023143-retaining-the-attached-row-has-an-even-cartan-determinant.md`,
  Section 4, gives all W->A maps: theta_0, the m tower-to-d maps,
  and coefficient-terminal maps. Indeed a tower head image
  alpha c+beta d+t obeys the z relation only when alpha=0;
  the resulting maps kill the two f-row attachments and extend by
  zero on Q_A. End_R(A)=k id plus the maps from its c,d heads into
  the coefficient-terminal row. Finally A_C->A has only these
  coefficient maps, since the scalar identity does not kill z_2.
  All coefficient maps factor through the retained S2 and its
  already covered maps to A.

The approximation (3) is minimal. Modulo the ordinary radical of A,
theta_0 is detected by the C head, and theta_i by its assigned Y_i
head and the d top of A. Every radical endomorphism of E has image
in the ordinary radical of U, by the supplied opposite-corner
factorization proof. Therefore precomposition by such an endomorphism
has zero effect on these independent head classes. The residue matrix
of any endomorphism of E^(m+1) fixing (3) must be the identity, hence
that endomorphism is invertible. Applying H gives a projective cover.

Let K_A=ker Theta. For any map E->K_A, its coordinate maps to E
have scalar operators lambda_i. The kernel equation, evaluated on
the independent head classes just used, forces every lambda_i=0.
Thus the map lands in U^(m+1). Maps from the other, inflated sources
already land in that annihilator. Consequently inclusion gives the
natural equality

```text
H(K_A)=H(C_A),
C_A=ker[U^(m+1) --sum psi_i-> A],
0 -> H(C_A) -> H(E)^(m+1) -> H(A) -> 0.                 (4)
```

This replaces the old kernel L_A. In particular it does not assert
an untouched R0 summand of C_A.

## 3. The first-component kernel

Introduce the ordinary tower with its first relation omitted:

```text
Ytilde=P2^m/<Y_i z-Y_(i-1)f : 2<=i<=m>.
```

Its defining sequence is

```text
0 -> S2^(m-1) -> P2^m -> Ytilde -> 0.                   (5)
```

There is an actual isomorphism

```text
ker(psi_0:U->A)=R0+Ytilde.                              (6)
```

To prove it with maps, lift psi_0 to P->A. Before quotienting by (1),
its kernel is L_A+P2^m, with coordinates (r0,eta,j,y). The X and
J_(1-f) relations in (1) have these coordinates

```text
(-P0(r eta),eta,0,-Y_m f eta),       (0,0,j,0).
```

The R-linear change of coordinates

```text
(r0,eta,j,y) |-> (r0+P0(r eta), y+Y_m f eta)
```

eliminates them, leaving exactly (5). Conversely the embedding
tau:R0+Ytilde->U is

```text
tau(r0,y)=class(P0 r0-C f nu(r0)+y).                    (7)
```

The two maps are inverse and R-linear. This verifies (6) without
projecting U onto a nonexistent independent P0 coordinate.

## 4. The entire coupled kernel as an extension

Let ell_i:P->P2 select the Y_i projective coordinate. For t in J,
put lambda_i(t)=ell_i j_U(t). Explicitly, if t=(eta,j,(a_2,...,a_m)),
then

```text
lambda_i(t)=-delta_(i,m) f eta+a_i z-a_(i+1) f,           (8)
a_1=a_(m+1)=0,
```

where the last two terms are terminal vectors. Each lambda_i is an
actual R-map into fX. In particular h lambda_i=0 and f lambda_i=lambda_i.

Define a_i:J->R0+Ytilde by

```text
a_i(t)=(P0(r lambda_i(t)), Y_m f lambda_i(t)).            (9)
```

Formula (1) gives the useful identity

```text
tau a_i(t)=D lambda_i(t).                               (10)
```

There is a concrete presentation of the full annihilator kernel:

```text
C_A = ((R0+Ytilde)+P^m)
        / < (a_i(t), j_U(t) in copy i) : t in J,1<=i<=m>.
                                                               (11)
```

The map from (11) to the kernel in (4) sends

```text
[b,p_1,...,p_m] |->
   (tau b-sum_i D ell_i(p_i), p_U(p_1),...,p_U(p_m)).    (12)
```

It kills the relations by (10), and the equation defining C_A
follows from psi_0 D ell_i=psi_i p_U. It is onto: lift the last m
coordinates through p_U and use (6) for the remaining first coordinate.
Its kernel is exactly the relations in (11), since j_U is the kernel
inclusion of p_U. This proves the isomorphism, including its signs.

In particular projection onto the last m coordinates gives an exact
sequence of inflated modules

```text
0 -> R0+Ytilde --tau-> C_A -> U^m -> 0.                 (13)
```

The attachment is generally nonzero. For example the last X relation
in (8) produces -r eta in the R0 coefficient row, and the terminal
relations can produce r z=w or -r. These terms are retained in (9);
they are not discarded to claim a direct radical summand.

Nevertheless (13) is H-exact. The companion proves that p_U:P->U
is a full add(G)-approximation. Given any source map into U^m, choose
its actual lifts into P^m. Formula (12) with b=0 is then a B-linear
lift into C_A. All intermediate modules in (12) are inflated. Thus

```text
0 -> H(R0)+H(Ytilde) -> H(C_A) -> H(U)^m -> 0            (14)
```

is an exact sequence of Gamma-modules. This is the specific lifting
argument required here; ordinary exactness of (13) alone would not
justify (14).

## 5. The omitted-first-relation tower has a short full cover

Sequence (5) is H-exact, so pd_Gamma H(Ytilde)<=1. We prove fullness
of P2^m->Ytilde for every source in G.

Old projectives lift. An S2 map has coefficient-terminal image:
the product of a directed combination of Y heads with J21(1) is
the corresponding independent combination of coefficient units at
vertex one, where (5) has no relations. Thus it can vanish only
when all head coefficients are zero. Coefficient-terminal vectors
lift to coefficient-terminal vectors of P2^m, giving actual S2 lifts.

For a Z map write its vertex-one image as sum_j Y_j t_j. Its c and
d products, sum_j Y_j(t_j x) and sum_j Y_j(t_j y), must lie in the
span of the relations in (5). Each t_j x and t_j y has augmentation
zero. A nonzero combination of those relations has a nonzero f-unit
coefficient in at least one of the distinct blocks 1,...,m-1.
Consequently both products must already be zero before taking the
quotient. The actual augmentation-socle condition then gives
t_j in k zeta for every j. All these maps lift P2^m.

It remains to treat E maps, which factor through W+A_C. Any map
from the original Y_m into Ytilde has coefficient-valued head images.
For the first head its z product is zero. A directed image
sum_j b_j Y_j has z product

```text
b_1 Y_1 z+sum_(j=2)^m b_j Y_(j-1) f.
```

These m vectors are independent in Ytilde, so all b_j are zero.
Coefficient outputs kill f. Applying the next source relation
v_i z=v_(i-1)f inductively gives the same conclusion at every head.
All coefficient outputs lift to coefficient vectors in P2^m. Such
lifts kill the f-row attachments defining W, so they extend by
zero on Q_A. Subtracting them reduces any W->Ytilde map to a map
A->Ytilde.

For that last map the c-head image p satisfies p J21(1-f)=0.
Independence of the Y coefficient rows at vertex one and 1-f!=0
force its directed-head coefficients to be zero. The relation
c J21(t)=ft now kills the entire vertex-one fT row, and a,a'
kill the other row images. The d image is also coefficient-valued.
Thus every A->Ytilde map factors its two terminal quotients and
lifts through coefficient vectors of P2^m. The same holds for A_C.
This completes all source checks for (5), proving

```text
0 -> H(S2)^(m-1) -> H(P2)^m -> H(Ytilde) -> 0.           (15)
```

Both left terms are projective because S2 and P2 are retained.

## 6. The projective-dimension contradiction

Suppose Gamma had finite global dimension. Put

```text
a=pd H(A), r0=pd H(R0), x0=pd H(X), u0=pd H(U).
```

The projective cover (4) has a nonzero kernel: B_b^(m+1) is a
nonzero submodule of C_A, since every psi_i kills B_b, and H detects
inflated nonzero modules through its old projective components.
The minimality proved in Section 2 therefore shows a>=1 and
pd H(C_A)=a-1.

The companion's full projective presentations give the following
actual kernel summands:

```text
P1^2 -> R0:          kernel J_(1-f)+A,
U_X+Z+S2^d -> X:    kernel R1+R0+B01^(d-2)+S2,
P -> U:             kernel X+J_(1-f)+S2^(m-1).           (16)
```

The second presentation need not be minimal. This causes no degree
problem: its kernel contains the nonprojective module H(R0), so a
finite projective dimension still drops by exactly one across the
projective middle term. Successive use of (16) gives

```text
r0>=a+1>=2,       x0>=r0+1,       u0>=x0+1>=r0+2.        (17)
```

On the other hand, the H-exact sequence (14), together with (15),
implies

```text
u0 <= max{pd H(C_A), pd(H(R0)+H(Ytilde))+1}
   <= max{a-1,r0+1,2}
    = r0+1.                                             (18)
```

Since m>0, the rightmost term of (14) has the same projective
dimension as H(U). Inequalities (17) and (18) contradict each other.
Therefore the actual identity-domain algebra Gamma has infinite
global dimension for every positive m in the stated source, including
the basic six-simple negative-unit choice m=d-1.

The obstruction uses the full nonsplit kernel and its H-exact
extension, not a claimed R0 or X direct summand of C_A. The identity
second quotient removes the former fixed-second-kernel return, but
the first-source cover and the attached-row approximation still force
incompatible finite projective dimensions.

Source provenance: frozen scratch SHA256 `06c18c7ab3af6219756a6bfd5acc55edb7abda266a9890277cd915872f75d977` before date, link, and current-status normalization.
