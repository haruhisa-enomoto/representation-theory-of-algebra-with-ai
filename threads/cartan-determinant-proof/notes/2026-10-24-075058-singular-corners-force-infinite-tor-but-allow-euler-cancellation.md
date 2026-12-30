# Idempotent cuts: finite Tor detection and infinite Euler cancellation

Date: 2026-10-24T07:50:58+09:00
Agent: /root/field_reductions (construction); /root (integration)
Status: proved/agent; not independently audited or owner-checked.

All statements and constructions below are over an arbitrary field. In
Cartan and graded statements the algebras are split basic. Write

    e+f=1,  R=eAe,  M=fAe,  N=eAf,  K=fAf,
    C=A/AeA.

No multiplication-isomorphism, incident projectivity, or stratifying
assumption is implicit. The cut is a proper nonzero idempotent cut.

The main boundary is exact: **for a finite-global-dimension source A,
eventual vanishing of Tor_i^R(Ae,eA) is equivalent to finite global
dimension of R**. Singular corners therefore cannot be replaced by a
bounded complex of their genuine Tor defects. Nevertheless, an explicit
twelve-dimensional source of global dimension two has a singular corner
and nonzero Tor in every degree whose internally graded alternating
series is a polynomial. Finite Euler cancellation is strictly weaker
than finite Tor termination, even for an actual cut of a finite source.

## 1. Eventual Tor vanishing detects the corner's global dimension

Theorem. Suppose gldim A=d<infinity. Then

    Tor_i^R(Ae,eA)=0 for all sufficiently large i
        iff gldim R<infinity.                         (1)

More precisely, vanishing for every i>m implies

    pd_R(eA)<=m+d,
    gldim R<=m+2d.                                   (2)

There is also the corresponding right-module bound for Ae.

Proof. Set T=Ae tensor_R^L eA, in nonnegative homological degrees.
Under the stated vanishing its homology is supported in degrees 0,...,m.
For any right A-simple S the bounded-width hyper-Tor spectral sequence is

    Tor_p^A(S,H_q(T)) => H_(p+q)(S tensor_A^L T).

It is zero outside 0<=p<=d and 0<=q<=m. This can be obtained by using
an actual right A-projective resolution of S of length at most d and a
nonnegative bar representative of T. Consequently the abutment vanishes
in every degree greater than m+d.

Associativity and left A-projectivity of Ae give

    S tensor_A^L T ~= Se tensor_R^L eA.               (3)

For the simples supported at e, the modules Se run through all right
R-simples; the other ones are zero. Here rad R=e(rad A)e. Equation (3)
therefore gives Tor_i^R(U,eA)=0 for every right R-simple U and i>m+d.
A minimal left R-projective resolution of eA detects its projective
terms by these simple Tor groups. Hence pd_R(eA)<=m+d.

For any finite left R-module X, form the ordinary A-module

    Y=Ae tensor_R X.

It satisfies eY=X. Apply the exact functor e(-) to a finite A-projective
resolution of Y of length at most d. Its terms lie in add(eA), each of
R-projective dimension at most m+d. Resolving these terms, or dimension
shifting successively, yields pd_R X<=m+2d. This proves (2). Applying
the same argument to opposite algebras gives the right-module bound.
The reverse implication of (1) is immediate.

This proof uses actual source projective resolutions and the derived
tensor comparison (3), not a determinant identity.

## 2. Consequences for the derived quotient

The derived quotient Q=A/^L AeA has the bimodule triangle

    Ae tensor_R^L eA --mu--> A -> Q -> .             (4)

Equivalently, the cone in (4) can be constructed from the ordinary
two-sided bar resolution and multiplication. In homological convention,

    H_0(Q)=C,
    H_1(Q)=ker(Ae tensor_R eA -> A),
    H_r(Q)=Tor_(r-1)^R(Ae,eA), r>=2.                (5)

Thus, when A has finite global dimension, Q has finite-dimensional TOTAL
homology if and only if R has finite global dimension. Individual groups
in (5) are always finite-dimensional; total finiteness is the substantive
condition. No ordinary quotient recollement is assumed.

For a primitive idempotent in the split basic setting, R is local. A
finite-dimensional local algebra of finite global dimension is k: in a
minimal free resolution, a nonzero leftmost differential has radical
entries and cannot be injective, by multiplying a basis vector by a
nonzero element annihilating the radical. Therefore a nontrivial local
corner of a finite-global-dimension source forces Tor_i^R(Ae,eA) to be
nonzero in arbitrarily high degrees.

For example, the supplied Happel source of global dimension three has
dual-number primitive corners: the respective radical generators are
a2 b and b a1, with square zero. The preceding assertion applies to
both cuts. This uses the source as supplied; it does not independently
audit its global-dimension proof. Claims 67--69's low-degree trace and
growth information is compatible with this statement: low-degree
information does not turn the unbounded Tor tail into a finite complex.

## 3. The finite-corner Schur complement is an actual Euler object

Suppose now that R has finite global dimension. Order the idempotents
with those of e first and write the ordinary Cartan blocks as

    C_A = [[P,N_dim],[M_dim,K_dim]],  P=C_R.

Choose finite left R-projective resolutions of the columns eAf_j.
Their alternating projective multiplicities are P^(-1)N_dim. Tensor
them with the right R-module M. Euler--Poincare for these actual finite
complexes gives

    sum_(h>=0) (-1)^h dim_Peirce Tor_h^R(M,N)
       = M_dim P^(-1) N_dim.                        (6)

Accordingly the Schur complement is the finite homological Euler matrix

    S = K_dim-M_dim P^(-1)N_dim
      = C_C - dim_Peirce H_1(Q)
          + dim_Peirce H_2(Q) - ... .              (7)

The positive homology terms are genuine defects and need not vanish.
Equation (6), rather than multiplication injectivity, supplies the
cancellation. It follows that

    det C_A=det C_R det S.                          (8)

The new interpretation of S is finite when and only when the Tor
termination condition in Section 1 holds; merely inserting a formal
inverse of P does not establish (6) as a finite Euler characteristic
when R is singular.

Here is a homological sufficient condition that orients the correction
in (7). Suppose also that C has finite global dimension. The modules
H_r(Q) are C-bimodules. Form the finite complex with zero differential

    X=direct_sum_(r>=1) H_r(Q)[r-1],

where the shift is homological. It is perfect over C on both sides,
and its Euler Peirce matrix is

    Delta=dim H_1(Q)-dim H_2(Q)+... .

The action of X tensor_C^L(-) on projective K_0 has matrix

    T=C_C^(-1) Delta.

If X tensor_C^L ... tensor_C^L X is acyclic for some finite number of
factors, then T is nilpotent. Consequently

    S=C_C(I-T),  det S=det C_C,
    det C_A=det C_R det C_C.                        (9)

Derived tensor nilpotence is an actual finite-complex condition; a
finite projective representative and a contracting homotopy of a tensor
power provide a certificate. Ordinary multiplication nilpotence is not
being substituted for it. This application of the existing derived-
tensor-nilpotence orientation method allows nonzero cut defects. It is
not asserted to be automatic at finite global dimension.

For example, if C is semisimple and the support digraph of all positive
H_r(Q) is acyclic, a tensor power with as many factors as there are
quotient vertices vanishes. This verifies (9) directly. The elementary algebra on
1->2->3 with the length-two path zero, cut at vertex 2, illustrates the
non-stratifying case: R=k, C=k x k, H_1(Q) is the one-dimensional
off-diagonal kernel, and its tensor square over C is zero. Its Schur
matrix is triangular with diagonal entries one, despite the nonzero
multiplication kernel.

## 4. A coefficientwise formal identity retaining an infinite Tor tail

Let A instead carry a positive grading with A_0 a product of copies of k,
and let e have degree zero. No global-dimension assumption is needed in
this section. Let P(t), N(t), M(t), K(t) be the graded Peirce matrices of
R,N,M,K. Then P(0)=I, so P(t) is invertible in matrices over Z[[t]].

A minimal graded R-projective resolution of N has generator degrees
increasing by at least one at each homological step. Since M and N are
off-diagonal blocks, they start in positive internal degrees. Thus, at
each fixed internal degree, only finitely many terms of the resolution
or its tensor with M occur. Euler--Poincare is valid coefficient by
coefficient, even if the resolutions never terminate. It gives

    sum_(h>=0) (-1)^h Hilb_t Tor_h^R(M,N)
        = M(t) P(t)^(-1) N(t).                     (10)

For clarity, Tor_h here is zero in internal degrees less than h+2.
The bound follows by taking a minimal graded resolution of N, whose
generators have degree at least h+1, and then tensoring with M, whose
minimum degree is at least one.

The analogous coefficientwise Euler series of the derived quotient is

    E_Q(t):=sum_(r>=0) (-1)^r Hilb_t H_r(Q)
          =K(t)-M(t)P(t)^(-1)N(t).                 (11)

Thus (11) gives an actual infinite-Tor interpretation of the formal
Schur complement, not a suppression of the Tor groups. Its entries are
rational functions with denominator dividing det P(t), regular at zero.
The formal determinant identity is

    det C_A(t)=det P(t) det E_Q(t).                 (12)

No convergence at t=1 is asserted. In particular an alternating sum of
the ungraded Tor dimensions need not exist, and evaluating a rational
expression at 1 does not identify it with such a sum. If an internal
Euler series happens to be a polynomial, its polynomial value at 1 is
well-defined; that still does not make the total homology finite.

For a positively graded finite-global-dimension source, its graded
Cartan determinant is one, so det E_Q(t)=1/det P(t). In the two-vertex
case with a nonsemisimple primitive corner, P(t) is its nonconstant
positive Hilbert polynomial and E_Q(t) is the scalar 1/P(t). This is a
proper rational series. Its rational value at 1 is positive, but no
Abel summability of the Tor series has been used. This illustrates why
even polynomial Euler termination would be an unnecessarily strong
requirement in some cuts.

## 5. A twelve-dimensional source with infinite Tor and polynomial Euler sum

Let R be the radical-square-zero algebra on vertices 1,2, with arrows

    a:1->2,  b:2->1,  z:1->1,

all products of arrows zero. Give a,b degree two and z degree four.
Let E=R/J and set

    P(t)=C_R(t)=[[1+t^4,t^2],[t^2,1]],
    T(t)=P(t)-I,
    det P(t)=1.

Let L=R direct_sum E, use right R-modules, and put

    A=End_R(L).

Let e select the regular-module summand R. Then eAe=R, fAe=E as a
right R-module, eAf=Hom_R(E,R)=J as a left R-module, and fAf=E. The
last identification of Hom uses soc(R_R)=J, which follows immediately
from the displayed basis: neither indecomposable projective is simple.
Composition fAe tensor_R eAf -> fAf is zero, since a quotient onto the
top kills the socle. The dimension count is

    dim A=dim R+dim E+dim J+dim E=5+2+3+2=12.

Here is a direct finite-global-dimension proof, without a computation or
an appeal to a bound for general ADR algebras. Let C=add(R direct_sum E)
and H_X=Hom_R(L,X), a right A-projective. Write Pi=e_i R and let Si be
its simple top. For the simple A-module T_(Pi) at Pi, all radical maps
from objects of C into Pi factor through rad Pi; this is a semisimple
module in C. Hence

    0 -> H_(rad Pi) -> H_(Pi) -> T_(Pi) -> 0        (13)

is a minimal projective resolution. For the simple A-module T_(Si),
the ordinary cover Pi->Si generates all radical maps into Si, and its
kernel is rad Pi. Thus

    0 -> H_(rad Pi) -> H_(Pi) -> H_(Si)
       -> T_(Si) -> 0                              (14)

is a minimal projective resolution. Both rad Pi are nonzero. Therefore
the four simple projective dimensions are 1,1,2,2 and gldim A=2.

Shift the generator of each simple summand Si to internal degree one,
leaving the regular projectives with their inherited grading. A quotient
Pi->Si has degree one. A map Si->Pj into an element of J of degree w has
degree w-1, hence is positive. Radical maps between projectives have
degrees two or four, and the only degree-zero endomorphisms are the four
idempotents. This gives a positive grading on A with semisimple degree
zero, extending the chosen grading of the corner R.

In the projective-row Hom convention its Cartan matrix is

    C_A(t)=[[P(t), t I],
            [t^(-1) T(t), I]].                     (15)

With the standard simple-row convention it is the transpose; since P
and T in this example are symmetric, this only exchanges the two
off-diagonal blocks. Either convention gives determinant one and the
same Schur expression P(t)^(-1).

The Tor groups are explicit. The E-relative bar differential computing
Tor_h^R(E,J) is zero because J^2=0, E J=0, and J J=0. Therefore

    Tor_h^R(E,J)=J tensor_E ... tensor_E J
                 (h+1 factors),  h>=0.            (16)

The degree-one shift on E and the degree-minus-one shift on the socle
Hom cancel, so the internal Hilbert matrix of (16) is T(t)^(h+1).
Every group is nonzero: the tensor z tensor ... tensor z survives for
every length. These are genuine Tor defects of the finite source cut.

Equation (5) now says

    H_0(Q)=E,
    H_r(Q)=J^(tensor_E r), r>=1.                   (17)

Nevertheless its coefficientwise Euler series is the polynomial matrix

    E_Q(t)=I-T(t)+T(t)^2-T(t)^3+...
          =(I+T(t))^(-1)
          =[[1,-t^2],[-t^2,1+t^4]].                (18)

The walk pairing underlying (18) is explicit: at vertex 1 replace the
first complete excursion z by ab, or ab by z. Both have internal
weight four, and their homological lengths have opposite parity. The
only unpaired walks are the two trivial walks, a, b, and ba. This is an
involution on all longer contributions, preserving endpoints and
internal degree. Thus (18) is proved by a coefficientwise finite
cancellation, not by summing a divergent sequence at t=1.

This example separates the two mechanisms inside the required source
class: A has global dimension two, R is singular, all Tor degrees occur,
yet the internal Euler matrix of its derived quotient is polynomial and
has determinant one. A finite-complex replacement of the Tor tail is
impossible by Sections 1--2, while a finite Euler certificate exists.

## 6. Sources, provenance, and remaining scope

The derived quotient triangle and indexing in (4)--(5) are the standard
ordinary-algebra construction used in Claims 67--69. After local catalog
lookup, the precise primary locator is Matt Booth, *Singularity categories
via the derived quotient*, arXiv:2003.05439v2,

    references/items/arxiv/2003.05439v2/source/singcats.tex,

lines 420--462. Although the paper's global convention is algebraically
closed characteristic zero, the ordinary-algebra bar proof at lines
450--460 uses only that the ground ring is a field, as stated there.
The construction above can equally use that bar cone directly, so no
Gorenstein, characteristic-zero, or endomorphism-algebra restriction is
being imported into Sections 1--4.

The source-side consequence (1)--(2), quantitative proof, and the
twelve-dimensional cut calculation are constructing arguments here.
The derived-tensor-nilpotence orientation in (9) uses the method already
recorded in

the [split-extension note](2026-08-18-230301-split-nilpotent-extensions-reduce-to-derived-tensor-persistence.md),

now applied to the explicitly retained cut-homology defect complex.
It is not a claim that algebra-nilpotent ideals are derived-tensor
nilpotent.

The underlying five-dimensional algebra R is the literature example of
Burgess--Fuller--Voss--Zimmermann-Huisgen, Example 8, p.162, identified in the
[attribution addendum](2026-10-24-071508-determinant-unit-filtrations-and-signed-cycle-cancellation.md#attribution-addendum-2026-10-24t0734460900). The weighted walk cancellation was
constructed in the determinant-unit work; the new use is its occurrence
as the exact Tor tail of a twelve-dimensional finite-global-dimension
source cut. The construction A=End_R(R direct_sum R/J) is the Loewy-two
ADR construction; (13)--(14) give all required simple resolutions directly.

No arbitrary idempotent cut has been shown to admit a sign-positive
Euler cancellation. Finite source global dimension forces unbounded Tor
at every singular corner, and Sections 4--5 show how such tails can
nevertheless cancel internally. Constructing these cancellations in
general, without an unjustified evaluation of an infinite sum, remains
the open step. No computation is used.

## Canonical implications

Claim 101 records the exact eventual-Tor criterion and the distinction
between Tor termination and internally graded Euler cancellation. A
universal cut argument cannot require a finite complex retaining all
actual Tor groups at singular corners. The polynomial example and the
coefficientwise Schur formula retain the possibility of a finite
cancellation certificate for an infinite tail; neither proves a universal
orientation rule.
