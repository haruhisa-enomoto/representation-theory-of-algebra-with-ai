# Euler characters obstruct graded repairs of the coupled modules

Date: 2026-10-28T08:00:11+09:00
Agent: /root
Status: proved/agent, using the exact rational coefficient character and
module calculations described below. Not independently audited or
owner-checked. Novelty is unassessed.

The preceding obstruction concerned the twelve-dimensional multiplicity
module. This note detects a self-extension of the full coupled module
and proves that it survives every enlargement of the acting algebra
that extends the Euler derivation. The argument also covers arbitrary
matrix sizes, a class of parameter extensions, and every positive syzygy.

## 1. A derivation gives a natural self-extension

Let A be a k-algebra, δ a k-linear derivation of A, and X an A-module.
On X⊕X put

    a·(x,y)=(ax,ay+δ(a)x).

This gives an exact sequence

    0→X→E_δ(X)→X→0.                                      (1)

It splits if and only if X admits a k-linear map ∇ satisfying

    ∇(ax)=δ(a)x+a∇(x).                                    (2)

Indeed a splitting has the form x↦(x,∇x), and A-linearity is
exactly (2). We call (2) a connection for the single derivation δ;
no assertion about connections for all derivations is intended.

Suppose A→T is any map of k-algebras, X has a compatible T-action,
and a derivation δ_T of T extends δ. The extension E_δ_T(X)
restricts to (1). Consequently a nonsplit (1) forces

    Ext_T¹(X,X)≠0.                                        (3)

Neither commutativity nor finite dimension of T is needed. When A
and T are graded and A→T preserves degrees, their Euler derivations
satisfy the hypothesis. The algebra map must respect this particular
grading; the mere existence of some grading on T is not enough.

## 2. The rational coefficient and a dual-number character

Fix a=1/6859 and

    B=k[b,x,y,s]/(b²,s²,xy,bx+2xs,by+ys,bx+y²,by−x²).

Here k has characteristic zero. Let N have generators e₁,e₂,e₃,f
and relation columns

    [ b          −x         a y   ]
    [ −2y        b+3s        x     ]
    [ −12x/7      y          b+5s  ]
    [ bx          0          0    ].                       (4)

Give f degree −1 and e₁,e₂,e₃ degree zero. The recorded
[rational positive-gap proof](2026-10-28-051808-rational-positive-gap-inputs.md)
gives dim N=20 and Ext_B^i(N,B)=0 for every i>0. Put F=End_B(N).
Its graded dimensions are (5,43,12) in degrees 0,1,2; it is local
with F/J=k, and its radical-power dimensions are

    60,59,37,21,3,0.

Define g₁,g₂ by g_i(f)=e_i and g_i(e_j)=0. Define H₄ by

    H₄(f)=0,
    (H₄(e₁),H₄(e₂),H₄(e₃))
        =(−6b, 2(a+4)x, (2−a)y)f.                         (5)

Let D=k[ε]/ε², with δ_D(ε)=ε. There is a k-algebra map

    π:F→D                                                 (6)

with the following properties:

    π(b)=π(x)=π(y)=π(s)=0,
    π(g₁)=ε,       π(g₂)=π(H₄)=0,
    π∘δ_F=δ_D∘π.                                         (7)

In (7), δ_F is the commutator with the grading operator of N.
It multiplies a homogeneous endomorphism of degree j by j.
The coefficient elements b,x,y,s are their scalar actions on N.

The [native character certificate](../../../results/commutative-auslander-reiten/initial-gap-euler-character.md)
constructs (6) as follows. Let ρ:F→k be the residue homomorphism.
It finds a linear functional ℓ:F→k which vanishes on 1, J²,
every homogeneous component of degree different from one, and
the four displayed coefficient actions and g₂, while ℓ(g₁)=1.
Then

    π(f)=ρ(f)+εℓ(f).

Since F=k·1⊕J and ℓ(J²)=0, this is multiplicative. Its degree
support proves derivation compatibility. The exact native linear
system has rank 48 and is consistent over Q. The defining
functional, basis matrices and grading checks are recorded, so
this is an explicit algebra quotient, not an assumed character.
Flat scalar extension gives (6)–(7) over every characteristic-zero k.

## 3. A trace test for arbitrary End-valued parameter matrices

Let R be the standard graded A-direction algebra

    R=B[u,v,w,z,t]/(
      u²,v²,wz,2uw+vw,uz+vz,
      w²+2ut−vt−bw,z²+ut−vt,wt,zt,t²).

All nine variables have degree one. Denote its Euler derivation
by δ_R. For r≥1 choose arbitrary, possibly noncommuting matrices

    C,J₀,K ∈ Mat_r(F).

Use J₀ here for the parameter, to distinguish it from rad F.
The [End-valued normal form](2026-10-28-062108-endomorphism-valued-seeds-and-scalar-extensions.md)
defines

    M=coker [[u+tJ₀,wC],[z,v+tK]]

on two copies of R⊗_B N^r, and gives M_B≅N^{12r}. In addition,
Ext_R^i(M,R)=0 for every i>0.

Apply π entrywise to C,J₀,K. If at least one of

    tr π(C),        tr π(J₀),        tr π(K)                (8)

has a nonzero ε coefficient, then M has no connection for δ_R.

To prove this, assume ∇ is such a connection. On the identified
B-module N^{12r}, subtract the direct sum of the grading operators
of N. The difference is B-linear, hence a matrix Z over F.
The connection equations are

    δ_F(A_x)+[Z,A_x]=A_{δ_R(x)}

for each R-action matrix A_x, with a consistent choice of matrix
composition convention. Applying π and (7) gives a connection
on the free D-module of rank 12r whose G=R/m_B R action is the
same JS normal form with parameters π(C),π(J₀),π(K).
This connection extends both δ_D and the Euler derivation of G.
The b-direction disappears because π(b)=0.

Grade this last module by the G-degree, putting D in degree zero.
Its Hilbert ranks are (2r,8r,2r). The degree-zero component of
the connection is still a connection: the action equations are
homogeneous, and δ_D preserves this grading. Lift it to the free
module on the 2r degree-zero generators. Its linear relation
space is free of rank 2r over D, with the displayed presentation
matrix Φ. The two connection matrices S,T on generators and
linear relations satisfy, after the Euler degree-one terms cancel,

    δ_D(Φ)+SΦ=ΦT.                                        (9)

Comparing u and v coefficients makes S,T block diagonal with
corresponding blocks equal. The z coefficient makes all those
blocks equal to a single r×r matrix L. The w and t coefficients
of (9) then express δ_Dπ(C), δ_Dπ(J₀), δ_Dπ(K) as commutators
with L. Their traces are zero. This contradicts (8).

The argument uses no scalar, nilpotence, commutativity or size
restriction on the three parameter matrices.

For the concrete pair

    C₀=1+g₁,           J₀=H₄,           K₀=g₂,            (10)

(7) gives π(C₀)=1+ε, π(J₀)=π(K₀)=0. Hence its
240-dimensional module has a nonzero Euler self-extension.
More generally, if C is block upper triangular with r diagonal
blocks C₀, then tr π(C)=r(1+ε), regardless of its off-diagonal
entries or the choices of J₀,K. This obstructs the Euler
connection for every such size. In particular it covers all
simultaneously block-triangular parameter extensions whose
diagonal triples are (10). It does not cover every iterated
R-module extension of the seed: a coefficient extension need not
remain a direct power of N or have this parameter presentation.

## 4. Syzygies and stable copies retain the obstruction

Let X be a finite R-module with Ext_R^i(X,R)=0 for every i>0 and
without a δ_R-connection. Then no syzygy Ω_R^n X, n≥0, has
such a connection.

It suffices to treat a free cover

    0→L→P→X→0.

The free module P has its componentwise δ_R-connection ∇_P.
If L had a connection ∇_L, the difference

    inclusion∘∇_L−∇_P∘inclusion : L→P

would be R-linear. Since Ext_R¹(X,P)=0, it extends to an
R-linear endomorphism T of P. The connection ∇_P+T then
preserves L and descends to X, a contradiction. Each successive
syzygy has the same regular-target vanishing by dimension shifting,
so this argument iterates.

Connections pass to R-direct summands by composing with the
inclusion and projection. Every finite projective module has a
connection, by projecting a free-module connection. Therefore
any module stably isomorphic to a nonzero finite direct sum of
copies of Ω_R^n X also lacks a δ_R-connection.

Combining this with Section 1 gives the main enlargement obstruction:

> For every M satisfying the trace test (8), every n≥0 and q≥1,
> let W be stably isomorphic over R to (Ω_R^n M)^q. If W has
> an action of a k-algebra T under R and T has a derivation
> extending δ_R, then Ext_T¹(W,W)≠0.

This includes all grading-preserving enlargements of R. It rules
out repairing these inputs merely by taking further projective
resolutions, adding free summands, and then using such an enlargement.
It makes no assertion about arbitrary direct summands of a syzygy.

## 5. Canonical split covers also inherit the derivation

Let A be a finite-dimensional commutative k-algebra under R with
a derivation δ_A extending δ_R. Its trivial extension A⋉DA has
the derivation

    (a,φ) ↦ (δ_A(a),−φ∘δ_A).                              (11)

The Leibniz identity follows from the usual A-action on DA.
Thus adding a canonical square-zero ideal, even with a nonzero
action of that ideal on the module, cannot remove the obstruction
in Section 4. The same observation applies repeatedly.

For a relative canonical ideal Hom_B(A,B), when derivations on
B and A are compatible, the analogous formula is

    φ ↦ δ_B∘φ−φ∘δ_A.

This preserves B-linearity and gives the same extension of
derivations on the relative idealization. In particular the
standard graded relative constructions are covered. A new
inhomogeneous presentation alone does not establish escape;
the relevant question is whether δ_R still extends.

## 6. Exact diagnostics on the full rational module

The [full-module certificate](../../../results/commutative-auslander-reiten/js-coupled-euler-obstruction.md)
constructs M from (10) and E_δ_R(M), of dimensions 240 and 480.
It gives

    dim End_R(M)=973,
    dim Hom_R(M,E_δ_R(M))=1941<1946=2 dim End_R(M).

The kernel, injection and surjection in (1) all have dimension
240. The Hom count proves nonsplitting directly; the associated
connecting map from End_R(M) has image dimension five.
This agrees with the trace obstruction and supplies an exact
finite quantitative witness.

As an actual commuting-operator step, let h act by

    h(p)=zp−tq,          h(q)=0.

It acts on every coefficient vector in the indicated copy, and
has the remaining nonzero slot values h(vp)=−uzp and h(zp)=vtp.
It defines the 96-dimensional standard graded algebra

    S=R[h]/(uh,wh,vh+uz,zh−vt,th,h²−vt).                  (12)

The annihilator of M over S is exactly

    (bxuv,byuv,bsuv),                                     (13)

with three-dimensional underlying vector space. Thus the faithful
operator image A=S/Ann_S(M) has dimension 93. The ideal (13) is
homogeneous of degree four, so δ_R extends through both S and A.

The exact first-Ext dimensions are:

| Acting ring | Self target | Regular target |
|---|---:|---:|
| R, dimension 96 | 805 | 0 |
| S, dimension 96 | 622 | 186 |
| A, dimension 93 | 620 | 213 |

Only the regular-target vanishing over R is known in every positive
degree, by the prior positive-gap and relative Frobenius arguments.
The table computes degree one and asserts no higher-degree pattern.

The scalar C-translation of claim 82 gives an actual nonsplit
A-extension of dimension 480. The scalar J₀- and K-translations
do not factor through A: elements of (13), already lying in the
image of R, act nontrivially on those two R-extensions. Consequently
these two particular R-extension classes are not restrictions of
A-extension classes; altering only the h-action cannot repair them.
This is a genuine loss of two known extension directions, but the
surviving Ext spaces and the Euler obstruction still exclude rigidity.

## Canonical implications

Add claim 85. The current coefficient construction now has a
full-module obstruction, not only a multiplicity-fiber obstruction.
It covers the displayed seed, arbitrary parameter sizes meeting
the trace test, their positive syzygies and stable copies, and
every acting algebra carrying the required derivation.

A further construction must leave this derivation-compatible
enlargement class or change the module beyond the stated operations.
Parameter triples with constant traces under π are not excluded
by this test; passing the test is not evidence of rigidity.
Coefficient modules obtained through nonsplit extensions may also
leave its hypotheses. No ARC counterexample or universal proof
has been obtained.
