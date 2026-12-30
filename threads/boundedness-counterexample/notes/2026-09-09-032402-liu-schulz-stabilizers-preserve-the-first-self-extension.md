# Finite symmetries do not remove the Schulz and Liu--Schulz self-extensions

Date: 2026-09-09T03:30:12+09:00
Agent: /root/boundedness_construction; audited and finalized by /root
Status: proved/agent; the all-degree Liu--Schulz Ext formula also matches
the exact local primary source below. No novelty claim.

The proposed mechanism is a single equivariant lift: for self-injective
A and a finite group G with invertible order in k, a G-equivariant
A-module M defines a module N over B=A skew G, and

```text
Ext_B^n(N,N) = Ext_A^n(M,M)^G.
```

Thus eliminating all positive invariants of an Ext-finite nonprojective
M would give a Tachikawa II counterexample. This note checks two actual
Ext-finite families and proves that neither supports that mechanism.

The full transfer and Nakayama-orbit proof is also recorded in the
[general equivariant-lift note](2026-09-09-032402-single-equivariant-lifts-and-the-nakayama-orbit-obstruction.md).

## 1. The general Nakayama-orbit restriction

This argument was proposed by /root and independently audited here and
by /root/gsc_n2. If A is Frobenius with form ell_A, define ell_B on
B=A skew G by taking ell_A of its identity-group coefficient. Pairing
the g and g^-1 components shows that ell_B is Frobenius. If nu_A and
nu_B use ell(ab)=ell(b nu(a)), then

```text
nu_B restricted to A = nu_A.                                (1)
```

Indeed, testing the Nakayama identity for a in A against every group
component forces all nonidentity components of nu_B(a) to vanish;
testing the identity component gives exactly nu_A(a). The form ell_A
need not be G-invariant. The values of nu_B on group elements can
have unit-cocycle factors, which do not change (1).

Over an algebraically closed field, the orbit of any rigid finite module
under powers of any fixed algebra automorphism is finite. The identity
component of the algebra automorphism group fixes its isomorphism class:
it preserves the relevant component of the module variety, whose rigid
module orbit is open, and two disjoint open module orbits cannot occur
in one irreducible component. The automorphism group has finitely many
components, giving the finite orbit assertion. This is the orbit argument
already used in the canonical Boundedness twisted-return obstruction.

Consequently, if an equivariant lift N is rigid, restriction of its
finite nu_B orbit shows that its underlying M has finite nu_A orbit.
An infinite Nakayama orbit after algebraic closure therefore rules out
every rigid equivariant lift, not merely factor-permuting actions.

## 2. Exact tensor-product Ext and the excluded Schulz family

Let Q_q=k<x,y>/(x^2,y^2,xy+q yx), where q has infinite order, and let
C_lambda be the right module with basis u,v and

```text
u x=v,       u y=lambda v,       vJ=0,
```

where lambda is nonzero. A minimal rank-one resolution uses
r_t=y-t x with differential d_n=left(r_(q^(n-1)lambda)).
The Hom cochain differential in degree n acts on C_lambda as

```text
u -> lambda(1-q^n)v,       v -> 0.
```

Thus End(C_lambda) has dimension two, Ext^1(C_lambda,C_lambda)=k,
and Ext^n(C_lambda,C_lambda)=0 for n>=2. The degree-zero nilpotent
endomorphism u->v annihilates the degree-one class on both sides.

For

```text
A= tensor_(i=1)^r Q_(q_i),
M= tensor_(i=1)^r C_(lambda_i),
```

the tensor product of the minimal resolutions and the field Kunneth
formula give, in every degree,

```text
dim Ext_A^n(M,M)=binomial(r,n) 2^(r-n),  0<=n<=r,
Ext_A^n(M,M)=0,                              n>r.              (2)
```

This supplies actual Ext-finite nonprojectives beyond one pencil, but
not the desired equivariant witness. The Frobenius form taking the
coefficient of xy has

```text
nu(x)=-q x,       nu(y)=-q^-1 y,
nu(C_lambda)=C_(lambda/q^2).
```

The tensor-product Nakayama functor changes each parameter to
lambda_i/q_i^2. The tensor modules are pairwise nonisomorphic for
different parameter tuples: their one-dimensional tops have degree-one
relation spaces spanned by the separate y_i-lambda_i x_i. A change of
cyclic generator by a unit preserves this relation space in J/J². Their Nakayama
orbit is therefore infinite. Section 1 excludes all rigid skew-group
lifts, including nonlinear automorphisms mixing the factors. No restriction
to the standard permutation symmetry is required for this exclusion.

## 3. A symmetric Ext-finite head beyond that obstruction

Let q have infinite multiplicative order, and use the symmetric
eight-dimensional Liu--Schulz algebra

```text
A=k<x,y,z>/(x^2,y^2,z^2,xy+q yx,yz+q zy,zx+q xz).
```

The normal monomials are 1,x,y,z,xy,xz,yz,xyz. The functional taking
the coefficient of xyz is a symmetric Frobenius form: cyclically moving
a generator across the other two contributes inverse q factors whose
product is one. Thus nu_A is the identity. The preceding Nakayama-orbit
restriction does not exclude its modules.

For lambda!=0, put r_lambda=x+lambda y and

```text
M_lambda=A/r_lambda A.
```

The four-dimensional right ideal r_t A has basis
r_t,xy,r_t z,xyz. Since r_t r_(t/q)=0, dimensions give

```text
ann_r(r_t)=r_(t/q) A,
Omega M_lambda = M_(lambda/q).
```

This proves the exact minimal rank-one resolution with
d_n=left(r_(lambda/q^(n-1))) for n>=1. In the quotient basis
1,y,z,yz, right multiplication by r_t is

```text
1 -> (t-lambda)y,
z -> (q lambda-t/q)yz,
y -> 0,      yz -> 0.                                       (3)
```

The Hom cochain differential in degree n uses t=lambda/q^n.
For n=0 it has image k yz and kernel span(1,y,yz). For every n>=1
it has image and kernel span(y,yz). Therefore

```text
dim End_A(M_lambda)=3,
Ext_A^1(M_lambda,M_lambda)=k [f_y],
Ext_A^n(M_lambda,M_lambda)=0 for every n>=2,                   (4)
```

where f_y:P1=A->M_lambda sends 1 to y. Its cochain representatives
modulo coboundaries are y modulo k yz. This is a genuine symmetric
Ext-finite nonprojective head with finite Nakayama orbit.

## 4. All stabilizing automorphisms fix its remaining Ext class

Let g be any k-algebra automorphism with g-twisted M_lambda isomorphic
to M_lambda. No finite-order or grading-preserving hypothesis is needed.

First examine the induced linear automorphism on J/J^2. For
v=a x+b y+c z, its square modulo J^3 has coefficients

```text
(1-q^-1)ab on xy,
(1-q^-1)bc on yz,
(1-q)ac on xz.
```

Since q!=1, v^2=0 forces at most one of a,b,c to be nonzero.
Thus the square-zero locus in J/J^2 is exactly the three coordinate
axes. Any algebra automorphism permutes these axes. Preserving the
quadratic commutation relations restricts the permutation to a cyclic
permutation: a transposition would require q=q^-1, excluded by the
infinite-order assumption. Diagonal nonzero scalings are allowed.

The unique first relation of the cyclic module M_lambda determines the
line k(x+lambda y) in J/J^2. An isomorphism of twisted cyclic modules
preserves this line, since changing a top generator multiplies its linear
relation by a scalar. A nontrivial cyclic permutation cannot preserve its
two-element support. Hence the permutation is the identity, and invariance
of this line gives

```text
g(x)=a x modulo J^2,      g(y)=a y modulo J^2                 (5)
```

for the same nonzero a. Higher-radical corrections remain unrestricted.

Choose any g-semilinear module isomorphism h:M_lambda->M_lambda,
meaning h(mb)=h(m)g(b). Let the top coefficient of h(1) be kappa!=0.
Lift h(1) to a unit v in A. Then H0:A->A, H0(b)=v g(b), is a
semilinear lift on the degree-zero projective. Because it preserves the
kernel of the quotient,

```text
H0(r_lambda)=r_lambda b
```

for some b in A. Comparing the degree-one terms using (5) gives
b=kappa a modulo J; hence b is a unit. Define H1:A->A by
H1(c)=b g(c). It is an invertible semilinear lift commuting with d1.
It can be extended to the rest of the projective resolution in the usual
way, but its first two terms suffice for the degree-one action.

The induced action on Ext^1 is represented by h f_y H1^-1. The top
coefficient of H1^-1(1) is (kappa a)^-1. Since yJ is contained in
k yz, its image under f_y is

```text
(kappa a)^-1 y modulo k yz.
```

Semilinearity and (5) give h(y)=kappa a y modulo k yz. Therefore

```text
(h f_y H1^-1)(1)=y modulo k yz.                              (6)
```

By (4), k yz is exactly the coboundary space in degree one. Equation
(6) proves that every stabilizing automorphism, with every choice of
module isomorphism, fixes the nonzero Ext^1 class. This explicitly handles
nonlinear automorphisms; no conjugation to a linear group is assumed.

## 5. Consequence for finite-group equivariantization

Let a finite group G act on this Liu--Schulz algebra and let an
equivariant structure on M_lambda be given. If |G| is invertible in k,
restriction of a B=A skew G projective resolution gives an A-projective
resolution. Equivariant Hom is its G-fixed subcomplex, and averaging
makes invariants exact. Thus

```text
Ext_B^n(N,N)=Ext_A^n(M_lambda,M_lambda)^G.
```

Section 4 gives

```text
Ext_B^1(N,N)=k,
Ext_B^n(N,N)=0 for n>=2.                                    (7)
```

Every equivariant lift retains the first self-extension. It cannot be
the proposed Tachikawa II witness. This is stronger than checking a
diagonal torus or a chosen finite subgroup.

## 6. Exact source match and remaining construction

The local catalog was checked before reading the existing versioned source.
The exact source is Rene Marczinzik, *Gendo-symmetric algebras, dominant
dimensions and Gorenstein homological algebra*, arXiv:1608.04212v2,
local source

```text
references/items/arxiv/1608.04212v2/source/arxiv-source.tex.
```

Lines 971--984 give the algebra, right quotient modules, symmetry,
dimensions, and syzygy recurrence. Its parameter r is q^-1 in this note.
Lines 986--1008 give the exact Hom and first-Ext dimensions and derive
all higher Ext by shifting. In particular its formula

```text
dim Ext^1(M_c,M_d)
 = delta_(c,d)+delta_(cr,d)+delta_(cr^2,d)+delta_(cr^3,d)
```

implies (4) at d=c and r of infinite order. The independent computation
in Section 3 checks the handedness and parameter convention directly.
The stabilizer calculation in Section 4 is an agent proof; no claim of
literature novelty has been checked.

The cyclic eigenline quotients lie outside the two-letter family.
Their first and second self-Ext are determined in the [cyclic
eigenline note](2026-09-09-032402-cyclic-eigenline-lifts-are-not-self-orthogonal.md); the nontrivial eigencharacters give rigid lifts with
nonzero second self-Ext.

## 7. Symmetric tensor products retain an invariant first extension

Let k have characteristic zero, and let every q_i have infinite
multiplicative order. Put

```text
A_i=k<x_i,y_i,z_i>/(x_i^2,y_i^2,z_i^2,
                    x_i y_i+q_i y_i x_i,
                    y_i z_i+q_i z_i y_i,
                    z_i x_i+q_i x_i z_i),
M_i=A_i/(x_i+lambda_i y_i)A_i,
A=tensor_(i=1)^r A_i,        M=tensor_(i=1)^r M_i,
```

where r>=1 and all lambda_i are nonzero. No independence assumptions
are imposed on the q_i; in particular q_i=q_j^(-1) is allowed.

For every finite group G acting by k-algebra automorphisms on A and
every equivariant structure on M, its lift N to A skew G satisfies

```text
Ext^1_(A skew G)(N,N) != 0.                                  (1)
```

The action on A need not preserve the tensor factors or their grading.
Only its linear part is forced to permute factors. The proof below uses
a canonical quotient of Ext^1, so no decomposition-preservation assumption
is hidden in (1).

### 7.1. Exact Ext algebra and its canonical quotient

The one-factor resolution and stabilizer computation are in Sections
3–6 above, including exact primary-source locators. Write

```text
R_i=End_(A_i)(M_i)=k[epsilon_i,zeta_i]/(epsilon_i,zeta_i)^2,
Ext^1_(A_i)(M_i,M_i)=k eta_i,
Ext^n_(A_i)(M_i,M_i)=0 for n>=2.
```

Here epsilon_i and zeta_i send the top generator to y_i and y_i z_i,
respectively, and eta_i is represented on the first projective by y_i.
Both nilpotent endomorphisms annihilate eta_i on both sides. For the
right action this can be checked by lifting epsilon_i to left
multiplication by y_i on P0 and by -q_i^-1 y_i on P1, and lifting
zeta_i by y_i z_i on both terms. Evaluation of eta_i on the latter
lifts is zero. The left action is immediate on y_i.

The tensor resolution and Kunneth give

```text
R=End_A(M)=tensor_i R_i,
Ext_A^*(M,M)= graded-tensor_i (R_i direct-sum k eta_i),
dim Ext_A^n(M,M)=binomial(r,n) 3^(r-n)  for 0<=n<=r,
Ext_A^n(M,M)=0                              for n>r.           (2)
```

In particular R is a commutative local algebra. Let m=rad R and define
the canonical quotient

```text
V=Ext_A^1(M,M)/(m Ext_A^1(M,M)).                              (3)
```

It has dimension r, with basis the classes of eta_i tensored with the
identities of the other factors. Since R and its radical are intrinsic,
every equivariant structure on M makes (3) a quotient of G-representations.

There is a useful concrete realization of (3). The cyclic module M has
a minimal projective presentation A^r->A->M with first relations
r_i=x_i+lambda_i y_i. A class eta_i has cochain values y_i on the
i-th source generator and zero on the others. Its products with radical
endomorphisms in another factor have values of total radical degree at
least two. The explicit Kunneth basis shows that the coefficient map

```text
[f] |-> (a_i)_i,       f(e_i)=a_i y_i modulo M J(A)^2          (4)
```

is well-defined and identifies V with k^r. Boundaries have no degree-one
coefficient: the top vector is annihilated by every r_i, while radical
vectors acquire degree at least two after multiplication by r_i.
The Kunneth basis also proves that the kernel of (4) is exactly m Ext^1,
not a larger unverified filtration term.

### 7.2. The forced linear part of an arbitrary stabilizer

Let g be an algebra automorphism stabilizing the isomorphism class of M.
The linear part of every square-zero element of J(A) lies on one of
its 3r coordinate axes: compute its square modulo J(A)^3. Within a
factor this is the calculation in Section 4 above.
Across different factors the generators commute, so their cross terms
in a square have coefficient 2, nonzero in characteristic zero. The
distinct degree-two PBW monomials are independent, so no cancellation
between these cross terms is possible. Thus g permutes the axes, with
nonzero scalars.

Among coordinate axes, two generators fail to commute exactly when they
belong to the same three-variable factor. Consequently g permutes these
factor triples. Write the induced permutation as sigma. Within a triple,
an orientation-preserving permutation requires q_(sigma i)=q_i, and an
orientation-reversing one requires q_(sigma i)=q_i^-1.

The first relation subspace of M is the span of the r_i in J/J^2.
It is invariant under g: the projective cover of the cyclic module has
one top generator, and any implementing isomorphism lifts to multiplication
by a unit followed by g. Since g(r_i) is supported on two axes of
one target factor, its linear part must be a multiple of r_(sigma i).
Thus the selected pair {x_i,y_i} maps to {x_(sigma i),y_(sigma i)},
and z_i maps to the remaining z-axis.

Writing j=sigma i, there are exactly two linear possibilities:

```text
plus:  g(x_i)=a_i x_j,  g(y_i)=b_i y_j,
       q_j=q_i,        lambda_j=lambda_i b_i/a_i;

minus: g(x_i)=a_i y_j,  g(y_i)=b_i x_j,
       q_j=q_i^-1,     lambda_j=a_i/(lambda_i b_i).
```

All these equalities are modulo J^2. The arbitrary higher-radical
terms are retained in the next step.

### 7.3. Nonlinear terms disappear in the canonical quotient

Choose a g-semilinear implementing isomorphism h:M->M with top scalar
kappa. Lift it to H0:A->A by a unit times g. Lift H0 on the first
projective A^r. Its matrix has, modulo the radical, the monomial entry
kappa s_i from the i-th source to the j=sigma i target, where

```text
s_i=a_i                  in the plus case,
s_i=lambda_i b_i         in the minus case.
```

This follows by comparing the linear terms of H0(r_i). All other
entries in that column have positive radical degree. Since every first-Ext
representative in the Kunneth basis has values in M J, those matrix
corrections contribute only to M J^2 in (4). The same is true for
higher terms in h and g.

Conjugating a first-Ext cochain by h and this projective lift therefore
sends its leading value y_i to g(y_i)/s_i in the j-th component;
the top scalar kappa cancels. Normalize the basis of V as
theta_i=lambda_i eta_i. The formulas of Section 7.2 give exactly

```text
g(theta_i)=theta_j           if q_j=q_i,
g(theta_i)=-theta_j          if q_j=q_i^-1.                     (5)
```

In the minus case use x_j=-lambda_j y_j modulo M J^2 to see the
minus sign. This calculation is valid for every implementing isomorphism;
no linearization of the finite group or preservation of the actual
Kunneth summands has been used.

### 7.4. Every finite stabilizing group has a nonzero invariant

On each G-orbit of factors choose a base parameter q_0. Every parameter
on that orbit is uniquely q_0 or q_0^-1, because q_0 has infinite
order. Write q_i=q_0^(rho_i) with rho_i in {1,-1}. In (5), the sign
is rho_i rho_(sigma i). Thus the basis

```text
v_i=rho_i theta_i
```

is permuted without signs by G. It follows that

```text
dim V^G = number of G-orbits on the r factors >=1.             (6)
```

Taking invariants is exact in characteristic zero. Averaging any lift of
a nonzero invariant in V gives a nonzero invariant in Ext_A^1(M,M).
Finally the equivariant Ext identity for the skew-group algebra gives
(1). This rules out all finite-group equivariant lifts of the displayed
symmetric Ext-finite tensor modules as Tachikawa II witnesses.

The conclusion is a precise obstruction for this family, not a general
Tachikawa II theorem. It does not classify other modules over these tensor
algebras or address the separate cyclic three-coordinate quotient pilot.


## Canonical implications

Every nonmodular finite-group lift of the four-dimensional two-letter
Liu–Schulz module retains its first self-extension, even for nonlinear
stabilizers and non-scalar implementers. In characteristic zero the
same nonvanishing holds for every displayed tensor product and every
finite-group lift, including factor permutations and parameter inversions.
These Ext-finite families cannot supply the proposed self-injective
self-orthogonal witness. The classical conjectures remain open.
