# Clifford curvature, symmetric extension, and an exact Tor correction

Date: 2026-10-27T20:03:22+09:00
Agent: /root/dg_realization; promoted by /root.
Status: `proved/agent`, except for the explicitly cited previously recorded
ARC implications. Not independently audited or owner-checked.

This note constructs a deformation of a quantum primitive-corner model,
takes its symmetric extension, and abelianizes. Its final commutative rings
have a binomial curvature relation rather than the previously excluded
quadratic monomial presentation. A two-by-two correction of the old linear
complete resolution removes all positive Tor in the untruncated range.
This is a successful derived-to-ordinary replacement on a specified module.
The resulting module is nevertheless periodic and not self-orthogonal.
In the nonflat truncated range, the same correction leaves exactly two
cyclic Tor summands, with lengths proved below in every positive degree.

No preservation of the large noncommutative ARC witness is claimed. The
new module is constructed directly from a controlled complete resolution.
No native computation or data output is used.

## 1. Relation to the primitive-corner input

The accepted primitive corner in
[the primitive-corner construction](2026-10-27-194223-primitive-quotient-polarization-and-derived-correction.md)
is the eight-dimensional quantum complete intersection

    x^2=y^2=w^2=0,
    xy=2yx,  wx=-2xw,  wy=-(1/2)yw.

Its rank-one complete resolution uses successive right multiplications
by y-c_i x, with c_(i+1)=-(1/2)c_i. Varying the three nonzero quantum
commutation parameters gives the usual constant-basis quantum complete-
intersection family. The specialization with xy=-yx and central w is
the exterior algebra on x,y tensored with k[w]/w^2. At that point the
linear parameter recurrence is constant: (y-cx)^2=0.

We allow the central variable to have any nilpotence exponent n, rename
it z, and then introduce curvature into the anticommutator. Thus the
construction keeps a direct algebraic link to the primitive-corner
resolution, but does not assert a deformation of the original eight-
vertex witness, its connecting bimodule, or its self-Ext vanishings.

The change to the anticommuting parameter is necessary for the particular
flat curvature used here. If one retains x^2=y^2=0 and imposes
xy-qyx=h with h central, associativity gives (q+1)hx=(q+1)hy=0:
first xyx=hx, then x(xy-qyx)=xh gives -q hx=hx. If h=z^m with
m<n and 1,x,y,xy remain K_n-free, hx and hy are nonzero. Thus q=-1
is forced. Adding this nonzero central curvature directly at the old
q=2 corner would collapse the specified free basis.

Throughout, k=Q, n>m>=2, and c is a nonzero scalar. The arguments work over
any characteristic-zero field. Put K_n=k[z]/z^n. Consider the family

    A_lambda=K_n< x,y > /
       (x^2,y^2,xy+yx-lambda z^m),                   (1)

where z is central. The scalar lambda is a deformation parameter. We
write A=A_1 for the curved fiber used below.

## 2. Flatness, Frobenius structure and a complete resolution

Each A_lambda is free over K_n with basis 1,x,y,xy. The rewrites

    x^2 -> 0,  y^2 -> 0,  yx -> lambda z^m-xy

have no unresolved overlap: for example both reductions of yx^2 vanish
because xyx=lambda z^m x, and the y^2x overlap is analogous. The central
z-relations are compatible with these rewrites. The same argument over
k[lambda] proves that the family is free of dimension 4n over that
parameter ring, not merely a collection of equal-dimensional fibers.

Let h=lambda z^m. The K_n-linear functional taking the coefficient of xy
has pairing matrix, in the basis 1,x,y,xy,

    [0  0  0  1]
    [0  0  1  0]
    [0 -1  0  0]
    [1  0  0  h].                                  (2)

Its determinant is a unit. Composing with the coefficient-of-z^(n-1)
functional on K_n proves that A_lambda is Frobenius. It is local: z is
nilpotent and its quotient is the local exterior algebra on x,y.

Right multiplication by y has image and kernel both equal to A_lambda y,
which is K_n-free with basis y,xy. Hence

    ... --y--> A_lambda --y--> A_lambda --y--> A_lambda

is a complete rank-one exact complex, with cokernel A_lambda/A_lambda y
of dimension 2n. This is one controlled input for the new corner.

The deformation of y-cx needs an additional correction, since

    ell=y-cx,   ell^2=-c lambda z^m.                 (3)

Choose an integer r with 1<=r<m and set s=m-r. On column vectors define
the left A_lambda-linear map

    d(a,b)=(a ell+b c lambda z^s, a z^r-b ell).

Equivalently, if left-free vectors are written as rows and maps act by
right multiplication, its matrix is

    D_lambda = [ ell       z^r ]
               [ c lambda z^s  -ell ].               (4)

The two conventions give the same displayed component formula. Since
the off-diagonal entries are central, (3) gives D_lambda^2=0 exactly.
There are no uncomputed higher corrections.

The doubly infinite complex with every differential (4) is exact in
every degree. Filter it by powers of z. The associated graded algebra
is the exterior algebra on x,y tensored with gr K_n. Because r,s>=1,
the associated graded differential is diagonal with entries ell,-ell.
On the exterior algebra, nonzero ell has square zero and rank two, so
each such graded complex is exact. The filtration has finite length n,
and the usual leading-term lifting proves exactness of the original
complex. In addition the cokernel is K_n-free of rank four: its graded
z-filtration has four-dimensional successive quotients, and its quotient
modulo z has dimension four; a finite K_n-module of length 4n with four
minimal generators is free. Thus the module defined by (4) is a flat
deformation of the exterior input over the central coefficient ring.

These are all-degree arguments. Since A_lambda is Frobenius, the exact
free complexes are also totally acyclic.

## 3. Symmetric extension and its commutative quotient

From now on lambda=1. Let

    Ahat=A semidirect DA,   dim Ahat=8n.

This is symmetric, and is free of rank two on either A-side. Inducing
either complete resolution of Section 2 therefore gives a complete
Ahat-free resolution. Denote the two cokernels by

    W_y=Ahat tensor_A (A/Ay),                dim W_y=4n,
    W_D=Ahat tensor_A coker D,               dim W_D=8n.       (5)

The abelianization formula established in canonical note 194223 is

    (A semidirect DA)^ab=(A/J) semidirect D W,
    W=Z(A) intersect ann_left J intersect ann_right J,        (6)

where J is the two-sided commutator ideal. Here J is generated by
2xy-z^m. Direct calculation gives

    Z(A)=K_n direct_sum ann_K_n(z^m)*xy,
    W=ann_K_n(z^m)*xy=z^(n-m)K_n*xy.                (7)

To see the first equality, commute a+bx+dy+e xy with x and y. The
xy-coefficients force b=d=0, and the remaining equations give e z^m=0.
For such a central element a+e xy, multiplication by 2xy-z^m is
2a xy-a z^m; it vanishes only if a=0. This proves the second equality
and both annihilator conditions. On W the elements x,y act by zero,
and W is the regular K_m-module through the quotient K_n -> K_m.
Its dual is again isomorphic to K_m as a coefficient module.

Put N=min(n,2m). Then

    B_(m,N)=A^ab
      =k[x,y,z]/(x^2,y^2,2xy-z^m,z^N),
    R_(m,N)=Ahat^ab=B_(m,N) semidirect K_m.           (8)

Writing t for the generator of the square-zero ideal, the latter has
the concrete commutative presentation

    R_(m,N)=k[x,y,z,t]/
       (x^2,y^2,2xy-z^m,z^N,t^2,tx,ty).             (9)

The relation tz^m=0 follows from 2xy=z^m. A vector-space decomposition is

    R_(m,N)=K_N direct_sum xK_m direct_sum yK_m
                         direct_sum tK_m.           (10)

It follows that dim R_(m,N)=N+3m. In particular the two different ranges
are as follows.

* If n>=2m, write R_m=R_(m,2m). Its dimension is 5m. Its socle has
  basis z^(2m-1),tz^(m-1), so its type is two.
* If m<n<2m, then N=n. Its dimension is n+3m and its socle has basis
  z^(n-1),xz^(m-1),yz^(m-1),tz^(m-1), so its type is four.

All these rings are local and non-Gorenstein. The relation 2xy=z^m
changes the final multiplication. For m>2 it is not homogeneous in the
standard generator degrees; it is homogeneous for weights deg z=2,
deg x=deg y=m, with any positive choice for deg t. We do not infer
that the ring has no alternative presentation in a known ARC class.

The abelianization operation is not flat along lambda. At lambda=0,
its dimension is 4n and its ring is
K_n tensor k[x,y,t]/(x,y,t)^2. For nonzero lambda, rescaling x identifies
it with (9), whose dimension is N+3m<4n. Thus constant dimension and
flatness of the source family (1) do not supply a flat family of the
final commutative quotients.

## 4. The rank-one resolution retains a large Tor tail

Base change the y-resolution in (5) along Ahat -> R_(m,N). The resulting
complex has one R_(m,N) in every nonnegative degree and every map is
multiplication by y. Its image has basis space

    yK_m direct_sum z^m K_N,

of dimension N. Its kernel has dimension 3m. Write a=2m-N, so 0<=a<m.
The positive homology, as an R_(m,N)-module, is

    Tor_i^Ahat(R_(m,N),W_y)
      = tK_m direct_sum xz^(N-m) K_m
      = K_m direct_sum K_a,              i>=1,       (11)

where the second summand is omitted if a=0. In (11) x,y,t act by zero
on the displayed cyclic coefficient modules. In particular

    dim Tor_i=3m-N=m+a.

The ordinary cokernel is

    M_y=R_(m,N)/(y)
       =K_m[x,t]/(x,t)^2,               dim M_y=3m.   (12)

It is already nonrigid. Indeed ann_R(y) has dimension 3m, and its
annihilator in M_y is xK_m direct_sum tK_m, of dimension 2m. Also
ann_R(ann_R y)=ann_R y: the latter is generated as a coefficient
space by yK_m,tK_m,z^mK_N,xz^(N-m)K_m, and all their pairwise products
vanish. Using the cyclic presentation yields

    dim Ext_R^1(M_y,M_y)=2m,
    dim Ext_R^1(M_y,R)=3m-N.                         (13)

The self-Ext boundary is zero because y kills M_y; the regular-target
boundary has image yR, of dimension N. Thus merely replacing the
original primitive corner and taking H0 does not suffice.

## 5. The two-by-two correction removes the entire tail when n>=2m

Use the corrected matrix D=D_1 from (4). First consider the commutative
ring

    B_infty=k[x,y,z]/(x^2,y^2,2xy-z^m).

Its dimension is 4m, and z^(2m)=0 follows from the other relations.
Let T=k[x,y,z]/(x^2,y^2). In T the element f=z^m-2xy is regular, since
it is monic in z over k[x,y]/(x^2,y^2), and

    D^2=c f I_2.                                    (14)

Thus D over B_infty is an exact matrix-factorization complex. Explicitly,
over T the matrix D is injective because its square is multiplication
by the nonzerodivisor c f. If Dv=f w, then multiplying by D gives
c f v=f D w, hence v=c^(-1)D w. This gives the kernel/image equality
after reduction modulo f, in every degree. The transpose argument is
identical and proves exactness of the dual complex.

On the ideal tK_m of R_m=B_infty semidirect K_m, the matrix D becomes

    [ 0       z^r ]
    [ c z^s   0   ],       r+s=m.                    (15)

Multiplication by z^r and by z^s form an exact zero-divisor pair in
K_m. Hence (15) and its transpose are exact in every degree. The short
exact sequence of complexes associated to

    0 -> tK_m -> R_m -> B_infty -> 0

now proves that D and its transpose are exact over R_m itself. In
particular the actual derived base change of W_D is an ordinary module:

    Tor_i^Ahat(R_m,W_D)=0 for every i>0,
    R_m tensor_Ahat^L W_D = X_m=coker(D:R_m^2->R_m^2).          (16)

The source quotient is not a homological epimorphism. Assertion (16)
is a module-specific Tor cancellation, proved by two exact components;
no global transport theorem is being invoked. Comparing (11) with
(16), the off-diagonal powers z^r,z^s remove exactly the coefficient
tail left by the simpler rank-one complex.

The transpose exactness implies

    Ext_R_m^i(X_m,R_m)=0 for all i>0.                 (17)

Moreover D is minimal, because ell,z^r,z^s are all in the maximal
ideal. Exactness and equality of the repeated maps imply

    Omega X_m = X_m,   dim X_m=5m,   beta_i(X_m)=2 for all i.

It is nonfree: it has two minimal generators but the length of one
copy of R_m. Its one-periodic projective-cover sequence

    0 -> X_m -> R_m^2 -> X_m -> 0

is nonsplit, so Ext_R_m^1(X_m,X_m) is nonzero. Dimension shifting
shows nonzero self-Ext in every positive degree. This explains exactly
why successful removal of the Tor tail has not produced an ARC witness.

The final ring R_m is already excluded for all modules by another
recorded result. Indeed

    R_m=R_base[z]/(z^m-2xy),
    R_base=k[x,y,t]/(x^2,y^2,t^2,tx,ty).              (18)

The base has radical cube zero and satisfies ARC by the recorded
Huneke--Sega--Vraciu theorem. The monic relative-hypersurface step
preserves ARC, as proved in canonical note
[the relative complete-intersection reduction](2026-10-27-133330-nonfree-coefficient-modules-and-frobenius-reduction.md),
Section 2. That note also identifies the precise literature version:
Kumashiro, arXiv:1906.02669v3, Proposition 2.1, source lines 497--506,
regular-element invariance for complete local rings. We use the existing
constructing proof and recorded source match without an independent audit.

## 6. A nonflat truncation leaves a smaller, exactly determined tail

Now take m<n<2m. The ring (9) is the additional quotient R_m/(z^n).
This is a zero-divisor quotient, not a monic finite flat extension of
R_base. Set

    a=2m-n,    d=min(a,r,m-r,m-a).

Thus 1<=a<m and d>=1. The ideal z^n B_infty is isomorphic to K_a,
with x,y acting by zero. The short exact sequence of D-complexes

    0 -> (z^n B_infty)^2 -> B_infty^2 -> B_(m,n)^2 -> 0

and the exactness over B_infty identify the homology over B_(m,n)
with the degree-shifted homology of (15) over K_a. In the latter
complex, each degree's homology is

    (ker z^s)/(im z^r) direct_sum (ker z^r)/(im z^s).

Each summand is a cyclic K_a-module of length d. For example the first
length is min(s,a)-max(a-r,0), which equals d because r+s=m and a<m;
the second expression is the same. The tK_m part of R_(m,n) remains
exact by (15), so it contributes no further homology. We conclude

    Tor_i^Ahat(R_(m,n),W_D)
       = (k[z]/z^d)^2       as ungraded modules, i>=1,           (19)
    dim Tor_i=2 min(2m-n,r,m-r,n-m).

The elements x,y,t act by zero on (19). All comparisons used complete
complexes; at positive degrees this computes the ordinary Tor of the
nonnegative resolution of W_D. There is no extrapolation from finitely
many differential products.

Consequently no choice 1<=r<m in this correction family removes the
entire Tor tail in the truncated range. It does remove the whole
tK_m contribution from (11). For r=1 it leaves dimension exactly two
in every positive degree, independently of the unbounded size m,n.

The Tor calculation is specific to the displayed correction; it does not
classify all matrix-factorization corrections. A separate
[Burch-ring argument](2026-10-27-200322-burch-truncations-and-ext-freeness.md) excludes all modules over these truncated
rings: two consecutive regular-target Ext vanishings starting in degree
at least three force freeness. Thus the pair of cyclic modules in (19)
is an exact calibration of the transfer failure, not an invitation to
search for an ARC module over this unchanged final ring.

## 7. Construction scope and transfer requirements

The completed operations are

    quantum-parameter change / central exponent change
      -> flat Clifford curvature A_lambda
      -> symmetric extension Ahat
      -> commutative abelianization R_(m,N)
      -> explicit matrix correction of a complete resolution.

The final step succeeds completely at Tor for n>=2m and has the exact
residual (19) when m<n<2m. This demonstrates that a nonhomological
corner quotient need not destroy every controlled input: the correct
matrix coupling can cancel its whole derived tail on a selected module.
For an ARC construction, the final ring must also change: both ranges
here satisfy ARC. The transfer mechanism, rather than these unchanged
rings, is the reusable output.

To apply this mechanism to the known large self-orthogonal input would
require new data not supplied here: a deformation or replacement of its
complete comparison system over the altered corner; compatibility of
that system with the matrix correction; and a proof that the resulting
ordinary image preserves all positive self-Ext vanishings. We have not
constructed any of those data or inferred them from flatness of (1).
For the actual module X_m constructed here, self-orthogonality is refuted
by its nonsplit periodic cover, even though (16)--(17) hold.


## Canonical implications

A module-specific matrix correction can cancel every positive Tor group
through a nonhomological commutative quotient. The constructed ordinary
image is nonfree totally reflexive but one-periodic, so it has nonzero
self-Ext. The whole displayed ring family satisfies ARC: relative
complete-intersection closure treats n>=2m, and the linked Burch argument
treats m<n<2m. Applying the mechanism to a self-orthogonal source and a
different commutative target remains unresolved.
