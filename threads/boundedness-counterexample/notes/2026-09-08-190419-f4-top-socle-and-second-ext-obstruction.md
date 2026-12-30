# Boundedness for F_4 from its top, socle and second Ext

Date: 2026-09-08T19:04:19+09:00
Agent: codex /root/boundedness_construction; independently audited by /root and /root/phantom_presilting
Status: proved/agent

## Statement

Over any field k, let A=F_4 have arrows a,b:0->1 and c,d:1->0 and
relations ca=bc=da=db=0, with products in traversal order. Then every
finite self-orthogonal module U satisfies pd U<=1 or id U<=1. Hence
every basic self-orthogonal module has at most two indecomposable
summands, by Bongartz or dual Bongartz completion.

The argument below assumes the independently proved universal Fibonacci
resolution-tail lemma in [the universal tail proof](2026-09-08-185819-fibonacci-resolution-tails-and-odd-boundedness.md).
It does not depend on a finite search, the earlier pd-two theorem, or a
novelty assertion. F_4 has global dimension four, so all dimensions used
below are finite. This is a proper-class result, not a resolution of the
general Boundedness conjecture.

## 1. Strengthened terminal gates

Let N be self-orthogonal over any F_n with pd N=d>=2. In the universal
tail lemma the last two projectives are

```text
Q_d=P_1^u,      Q_(d-1)=P_0^u direct-sum P_1^v,    u>0,
im(Q_d -> Q_(d-1))=(aP_1)^u.
```

After a change of basis in Q_d the last differential is the direct sum
of the a maps. Thus the cycles at Hom(Q_(d-1),N) are

```text
(ker(a:N_0 -> N_1))^u direct-sum N_1^v.
```

Every boundary, restricted to a P_0 summand, takes its value in
(rad N)_0: the preceding differential is radical and has values given
by positive-length paths ending at 0. The vanishing of Ext^(d-1)(N,N),
and u>0, consequently force ker a inside (rad N)_0. Conversely every
path of positive length ending at 0 is killed by a, so the reverse
inclusion always holds. Along with the already proved last-Ext gate,

```text
pd N>=2 and N self-orthogonal imply
a onto,   ker a=(rad N)_0.                              (1)
```

This applies also when d=2, since d-1=1 is a positive degree.

For even n, the opposite isomorphism in the companion note retains
the vertex names and sends original r_n^op to a. Duality therefore
gives

```text
id N>=2 and N self-orthogonal imply
r_n one-to-one,  im r_n=(soc N)_0.                      (2)
```

Indeed ker D(r_n)=ann(im r_n), and (rad DN)_0=ann((soc N)_0).

## 2. Normal form forced by these gates

Suppose, for contradiction, that U is nonzero and self-orthogonal over
F_4, with pd U>=2 and id U>=2. Put Y=U_1 and y=dim Y. Equations
(1)--(2) say that a is onto, d is one-to-one, ker a=(rad U)_0, and
im d=(soc U)_0. The relation da=0 gives im d inside ker a. Choose
vector-space coordinates

```text
U_0=Y direct-sum Z direct-sum Y,
a(u,z,t)=t,       d(t)=(t,0,0),
z=dim Z>=0,      dim U_0=2y+z.
```

Hereafter maps act on row vectors on the right; juxtaposition denotes
composition in traversal order. The other arrows have the form

```text
c(t)=(t C_U, t C_Z, 0),
b(u,z,t)=z B+t J,
```

where C_U:Y->Y, C_Z:Y->Z, B:Z->Y, and J:Y->Y. The zero last
component of c follows from ca=0, and the zero first component of b
follows from db=0. Write C=(C_U,C_Z):Y->Y direct-sum Z.

Since (rad U)_0=im c+im d=ker a, C_Z is onto. Since
(soc U)_0=ker a intersect ker b=im d, B is one-to-one. The remaining
relation bc=0 says

```text
B C=0,       J C=0.                                    (3)
```

In particular B C_Z=J C_Z=0. Set

```text
W=ker C_Z,       L=C_Z B:Y->Y.
```

Then im L=im B is a z-dimensional subspace of W, so y>=2z. Also
im J lies in W, and L C=0. Choose vector-space complements

```text
W=(im J+im L) direct-sum H,       h=dim H;
Y=W direct-sum Q,                 dim Q=z.
```

The restriction L:Q->im L is an isomorphism. Define

```text
eta:Y direct-sum Q -> W,        eta(p,q)=p J+q L,
F=ker eta,                     dim F=h+2z.              (4)
```

The dimension formula follows because im eta=im J+im L has dimension
y-z-h. If y=0, the top gate gives U=0; hence our nonzero U has y>0.

## 3. Two explicit projective presentations

The projective path bases are

```text
P_0 at vertex 0: e_0, ac, ad, bd, acbd;
P_0 at vertex 1: a, b, acb;
P_1 at vertex 0: c, d, cbd;
P_1 at vertex 1: e_1, cb.
```

The top gate says top U consists of y copies of S_0. The projective
cover P_0 tensor_k Y -> U sends e_0 tensor t to (0,0,t). On the other
paths its values are

```text
a: t;                    b: t J;             acb: t L;
ac: (t C_U,t C_Z,0);      ad: (t,0,0);
bd: (t J,0,0);           acbd: (t L,0,0).
```

The tensor notation here merely denotes copies of P_0 indexed by a
chosen basis of Y. Let T=Omega U be its kernel. At vertex 1, kernel
coordinates (p,q) in Y direct-sum Y mean the coefficients

```text
(a,b,acb)=(-p J-q L, p, q).
```

At vertex 0, kernel coordinates (w,f,g) in W direct-sum Y direct-sum Y
mean coefficients

```text
(e_0,ac,ad,bd,acbd)=(0,w,-w C_U-f J-g L,f,g).
```

These parameterizations are bijective: the top coefficient must be
zero; the Z component of the remaining image forces w in W; and the
Y component uniquely determines the coefficient of ad. In these
coordinates the arrow actions on T are

```text
a(w,f,g)=0;
b(w,f,g)=(0,w);
c(p,q)=(-p J-q L,0,0);
d(p,q)=(0,p,q).                                        (5)
```

Consequently top T has H at vertex 0 and Y direct-sum Q at vertex 1.
Its projective cover is

```text
E=(P_0 tensor H) direct-sum (P_1 tensor Y)
                         direct-sum (P_1 tensor Q) -> T,             (6)
```

sending the respective generators to (h,0,0), (p,0), and (0,q).

We now identify the entire kernel of (6), not just some of its
submodules:

```text
Omega^2 U is isomorphic to (K tensor F) direct-sum (P_1 tensor H),
K=P_0/aP_1,     dim F=h+2z.                            (7)
```

First, in each P_0 tensor H source summand, aP_1 lies in the kernel,
since a kills T_0. These copies form the stated P_1 tensor H.

Second, for (p,q) in F, the c-path element

```text
c tensor p in P_1 tensor Y  +  c tensor q in P_1 tensor Q
```

is in the kernel by eta(p,q)=0. Multiplication by b and then d gives
the analogous cb-path and cbd-path elements. They are independent and
form one copy of K, whose basis is e_0,b,bd and whose a action is zero.
Varying (p,q) over a basis of F gives K tensor F, disjoint from the
P_0 tensor H source summands.

For completeness these submodules exhaust the kernel. At vertex 1,
the P_1 tensor Y generator coefficients must vanish by the first
coordinate of (5). The P_1 tensor Q generator coefficients then
vanish modulo W in the second coordinate. The remaining equation is
an H term minus an eta image; the chosen complement forces both to
vanish, leaving precisely F on the cb paths and H on the a and acb
paths. At vertex 0, the second coordinate of (5) kills the d-path
coefficients of P_1 tensor Y. Modulo W, the third coordinate kills the
d-path coefficients of P_1 tensor Q. The first and third coordinates
then separately give an H term minus an eta image. They leave F on
the c and cbd paths, and H on the ac, ad, acbd paths. These are exactly
the path bases already listed for K tensor F and aP_1 tensor H.

In particular (7) also proves pd U<=3 for every module satisfying the
four gates (1)--(2), without assuming self-orthogonality further.

## 4. A quotient of the second self-extension group

Every A-map K->U is specified freely by an element of ker a=Y direct-sum Z.
Let R=ker a and regard im c=im C as a subspace of R. By (7) restriction
to K tensor F followed by R->R/im C gives a surjection

```text
Hom_A(Omega^2 U,U) -> Hom_k(F,R/im C).                   (8)
```

Every restriction of a map E->U from (6) is killed by (8). Indeed each
specified K generator in (7) is a linear combination solely of c paths
in the two P_1 source groups. Its image under an A-map E->U therefore
lies in im c. This conclusion does not require choosing or controlling
the image on the other P_1 tensor H summand of Omega^2 U.

Since

```text
Ext^2_A(U,U)=coker[Hom_A(E,U) -> Hom_A(Omega^2 U,U)],
```

equation (8) factors to a surjection

```text
Ext^2_A(U,U) -> Hom_k(F,R/im c).                         (9)
```

By B C=0 and injectivity of B, C has a kernel of dimension at least z.
Thus rank C<=y-z, whereas dim R=y+z. Consequently

```text
dim Ext^2_A(U,U) >= (h+2z) dim(R/im c)
                  >= 2z(h+2z).                         (10)
```

If z>0, this is positive, contradicting self-orthogonality.

## 5. The remaining slope z=0

If z=0, the dimension vector of U is (2y,y). Its top and socle both
consist of y copies of S_0. The natural maps through top and socle give
an injective linear map

```text
Hom_k(k^y,k^y) -> End_A(U).
```

Its image has dimension y^2 and consists of maps which kill rad U and
have image in soc U=im d inside rad U. This is a square-zero subspace;
the identity does not lie in it, since U is nonzero. Therefore

```text
dim End_A(U)>=y^2+1.                                   (11)
```

The projective path bases above give Cartan matrix

```text
C=[[5,3],[3,2]],       C^(-1)=[[2,-3],[-3,5]].
```

The Euler self-pairing at (x,y) is 2x^2-6xy+5y^2. For (x,y)=(2y,y)
it equals y^2. Since the global dimension is finite, self-orthogonality
would make this Euler value equal dim End_A(U), contradicting (11).

Both possible z are excluded. Therefore no nonzero self-orthogonal U
has both pd U>=2 and id U>=2. The stated Boundedness conclusion follows.

## Scope and remaining mechanism

The proof establishes the dichotomy for F_4 over every field. Together
with the companion note it closes all odd F_n and also F_4. The
projective-kernel calculation uses the exact five- and eight-dimensional
projective path bases of F_4; it has not been generalized to even
F_6,F_8,..., whose intermediate arrows introduce additional coordinates.


## Canonical implications

Claim 64 now includes F_4 as well as all odd F_n, over every field.
The even family F_6,F_8,... remains open. No finite computation is a
proof dependency, and the classical Boundedness target remains unresolved.
