# Unequal semisimple bridges: a one-sided certificate and its growth obstruction

Date: 2026-09-25T14:59:51+09:00
Agent: /root
Status: proved/agent
Scope: Finite-dimensional algebras over an arbitrary field; novelty not certified.

## 1. Construction and conclusions

Let C be a nonsemisimple finite-dimensional split local k-algebra, with
radical J and C/J=k. Put U=k^r and V=k^s, where r,s>=1, with the left
and right C-actions through C/J. Let

    mu: U tensor_k V -> {c in J : Jc=cJ=0}

be any k-linear map. Form

    A=[[C,U],[V,k]],

using mu for the product U V and using zero for V U. These operations
are associative: the image of mu annihilates both bridges, and the
image is annihilated on both sides by J. Write e,f for the two vertices.

The following statements hold.

1. If s/r is not a positive integer, every semi-Gorenstein-projective
   left A-module is projective. The right conclusion holds if r/s is
   not a positive integer. In particular, s>r certifies the right side,
   regardless of mu or the Loewy length of C.
2. Suppose s/r=m is an integer at least two. A nonprojective
   semi-Gorenstein-projective left A-module can exist only if mu is
   injective. In that case B=C/im(mu) has a nonprojective
   semi-Gorenstein-projective module W with

       beta_(i+2)(W)=m beta_i(W),       i>=0.

3. In the situation of (2), all Gorenstein-projective A-modules on both
   sides are projective. Thus any nonprojective semi-Gorenstein-projective
   left module would be a counterexample witness; the missing condition
   is its existence, not a further test of Gorenstein projectivity.
4. If C=Lambda(q), the Ringel--Zhang six-dimensional algebra, for any
   nonzero q, then every semi-Gorenstein-projective A-module on either
   side is projective, for every r,s and every mu.

The first assertion supplies a good-side certificate for nonzero-product
gluing. Assertions (2) and (4) impose substantial restrictions on a
possible witness. They do not prove that the certificate always forces
projectivity on the other side.

## 2. Two exact recurrences

Let X be a left semi-Gorenstein-projective A-module. Write its minimal
projective resolution as

    P_i=(Ae)^(a_i) direct-sum (Af)^(b_i).

All diagonal entries of its differentials at e lie in J, and the
f-to-f block is zero. Denote the Ae-to-Af block of d_i by F_i and the
Af-to-Ae block by G_i. Their entries lie in U and V, respectively.

Applying Hom_A(-,Af) gives a cochain complex with degree-i term

    U^(a_i) direct-sum k^(b_i).

The only nonzero differential block is

    k^(b_(i-1)) -> U^(a_i),

coming from F_i. All other blocks vanish since JU=0 and VU=0.
Positive exactness makes this block surjective for i>=1 and injective
for i>=2. Hence

    b_i=r a_(i+1),                    i>=1.              (1)

Next take the f component of the original projective resolution. Its
degree-i term is

    V^(a_i) direct-sum k^(b_i).

The only nonzero differential block is

    k^(b_i) -> V^(a_(i-1)),

coming from G_i. This uses VJ=0 and VU=0 and does not use UV=0.
Exactness makes this block injective for i>=1 and surjective for
i>=2. Consequently

    b_(i+1)=s a_i,                    i>=1.              (2)

Combining (1) and (2) gives

    a_(i+2)=(s/r) a_i,                i>=1.              (3)

If a positive a_i occurs, write s/r=p/q in lowest terms. Integrality
of every later a_(i+2n) forces q^n to divide a_i for every n, hence
q=1. Thus if s/r is not a positive integer, all a_i with i>=1 are
zero. Equation (1) then gives b_i=0 for i>=1, so X is projective.

Apply the same argument to A^op, interchanging r and s, to obtain the
right-hand assertion. In particular, when s>r, r/s<1 and every right
semi-Gorenstein-projective module is projective.

The regular dual of a finite Gorenstein-projective left module is
Gorenstein-projective on the right, and the module is reflexive.
Therefore right semi-Gorenstein-projective freeness also makes every
left Gorenstein-projective module projective. This proves assertion (3).

## 3. A kernel in the pairing prevents a witness

Continue with s>r and suppose X is nonprojective and left
semi-Gorenstein-projective. Put h=dim ker(mu).

Apply Hom_A(-,Ae). Its term in degree i-1 is

    C^(a_(i-1)) direct-sum V^(b_(i-1)).

For i>=2, the F_i block from Section 2 identifies k^(b_(i-1)) with
U^(a_i). After tensoring this identification with V, the restriction
of the Hom differential to V^(b_(i-1)) is exactly the direct sum of
a_i copies of mu. Its kernel has dimension h a_i.

Exactness requires this kernel to lie in the image of the preceding
Hom differential. The projection of that preceding image to
V^(b_(i-1)) comes only from the top of C^(a_(i-2)): multiplication
by a V entry kills J. Its dimension is therefore at most a_(i-2).
For i>=3,

    h a_i <= a_(i-2) = (r/s) a_i.                       (4)

Some a_i with i>=3 is positive, by (3) and nonprojectivity. Since
r/s<1, (4) forces h=0. Thus mu is injective.

This argument also shows that a nonprojective semi-Gorenstein-projective
left module, without the assumption s>r, forces h<=r/s whenever a
positive a_i occurs in the recurrence.

## 4. Passing to the quotient corner

Assume mu is injective and put I=im(mu), B=C/I. Multiplication gives
an isomorphism of A-bimodules

    Af tensor_k fA -> AfA.

Indeed the four corners of its source map to I,U,V,k; injectivity
at the first corner is exactly injectivity of mu, and the other
three corner maps are isomorphisms. Thus AfA is projective as a
left A-module and as a right A-module. The exact sequence

    0 -> AfA -> A -> B -> 0

shows that B has projective dimension at most one on both sides.

Let P be the minimal resolution of the module X from Section 3.
Since X is semi-Gorenstein-projective and AfA is left projective,
the coefficient sequence above gives

    Ext_A^i(X,B)=0,                   i>=1.              (5)

The complex B tensor_A P has terms B^(a_i); it has zero homology in
degrees i>=2 because pd(B_A)<=1. Its differentials are minimal,
being the e-to-e blocks reduced modulo I. Also

    Hom_B(B tensor_A P,B)=Hom_A(P,B)

is exact in positive degrees by (5). Truncating sufficiently far
along B tensor_A P therefore gives a minimal projective resolution
of a semi-Gorenstein-projective B-module W. Its Betti numbers are
the corresponding a_i and obey (3).

The module W can be chosen nonprojective. Otherwise that minimal
tail would terminate, contradicting the positive subsequence in
(3). This proves assertion (2).

In particular, if all semi-Gorenstein-projective B-modules have
subexponential Betti growth, no witness X exists. This applies when
B is split local with radical cube zero and is not self-injective:
its semi-Gorenstein-projective modules have eventually constant
Betti numbers. The exact literature input is Ringel--Zhang,
arXiv:1912.02081v6, source/arxiv-source.tex lines 305--313,
Theorem 1.4(1), applied to the summands of a first syzygy as in
the [socle-test note](2026-09-05-102928-socle-test-and-betti-obstruction.md).

The quotient conclusion is necessary. No converse lifting theorem
from such a B-module to an A-module is asserted.

## 5. A dimension bound for radical-cube-zero corners

Assume J^3=0 and im(mu) is contained in J^2. Set

    E=dim_k(J/J^2),   L=dim_k J^2,   m=s/r,
    K=min(L-rs+m, 1+m(L-rs)).

If a nonprojective semi-Gorenstein-projective left module exists,
then its multiplicities satisfy, for all sufficiently large i,

    E a_i <= K a_(i-1).                                  (6)

In particular K must be nonnegative and

    E^2 m <= K^2.                                        (7)

Here is a rank proof that does not assume the actual resolution is
graded or that its entries are linear. On e components, d_i has
rank at most

    a_i + L a_(i-1).

The a_i top vectors account for its possible linear image. All
other images lie in (J^2)^(a_(i-1)): J^2 times a radical entry is
zero, and the Af contribution is a connecting product in J^2.
Exactness at eP_i, whose dimension is (1+E+L)a_i+r b_i, gives

    E a_i <= (L-rs+m) a_(i-1),

using (1)--(3).

The degree-i term of Hom_A(P,Ae) has dimension
(1+E+L)a_i+s b_i. Its incoming differential has rank at most

    a_(i-1) + L a_i,

by the same top-versus-J^2 argument. Its outgoing differential
has rank at most a_i+L a_(i+1). Exactness now gives

    E a_i <= (1+m(L-rs)) a_(i-1).

This proves (6). Since E>0, a positive term cannot be adjacent to
a zero term. The nonprojective case therefore has positive terms
in both parities eventually. Applying (6) twice and using (3)
gives (7).

For the Ringel--Zhang core, E=3 and L=2, and its two-sided socle
is J^2 for every q!=0. Suppose first that s>=r. If s=r, then
K=3-r^2<=2, contradicting (7). If s>r, then rs>=2 and

    K <= 1+m(2-rs) <= 1 < 3 sqrt(m),

again contradicting (7). Thus the left side is semi-Gorenstein-
projective-free whenever s>=r. It is already free by Section 2
when s<r. Apply the same argument to the opposite algebra, whose
corner again has E=3 and L=2. This proves assertion (4).

## 6. The first nonzero-pairing probe

The first trial took C=Lambda(2), r=1, s=2, with bases a for U and
b,c for V and products

    ab=yx,    ac=zx,    ba=ca=0.

All radical actions on the bridges were zero. The resulting algebra
has dimension ten. A family of left modules was presented by the
map from Ae direct-sum (Af)^2 to Ae direct-sum Af with row matrix

    [ x-alpha y-gamma z   a ]
    [ b                   0 ]
    [ c                   0 ].

Disposable QPA probes over QQ tested alpha=0,1,2,1/2,3 and gamma=0,1.
For alpha!=1, regular Ext^1 was zero but Ext^2 into Af had dimension
one. At alpha=1, regular Ext^1 was already nonzero. These checks
motivated the dimension argument; they are not the evidence for
assertion (4), which is proved above for all parameters and modules.

The scratch program and output are in
`.research-scratch/weak-gorenstein-symmetry-counterexample/2026-09-25-socle-pairing/`.
No durable computation or data output is claimed.

## Canonical implications

- Preserve the unequal-bridge certificate and its injective-pairing and
  quotient-growth requirements as a new construction criterion.
- Exclude every semisimple-bridge gluing over Lambda(q), including
  nonzero socle pairings and all q!=0.
- A surviving use of the unequal-bridge certificate requires an
  injective pairing and a quotient corner with a semi-Gorenstein-
  projective module satisfying the exact geometric recurrence. A
  bounded calculation or merely exponential growth is insufficient.
- Weak Gorenstein symmetry remains unresolved; the full goal is active.
