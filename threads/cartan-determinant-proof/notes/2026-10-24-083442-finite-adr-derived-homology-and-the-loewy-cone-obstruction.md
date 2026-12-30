# Finite source formulas for ADR-derived quotients and the Loewy-cone boundary

Date: 2026-10-24T08:34:42+09:00
Agent: /root/graded_realization (construction and computation); /root (integration).
Status: the general formulas and K0 obstruction are proved/agent; the
displayed finite matrices are verified-computationally at their stated
fields. No independent audit or owner check was performed.

Keeping the higher homology of the ADR-derived quotient gives a finite
source calculation in terms of the ordinary Nakayama functor and Ext.
It does not make the source Loewy layers into positive factors. In the
bounded derived quotient for Happel's eight-dimensional algebra, an actual
canonical Loewy cone has Euler self-pairing -1. More generally, all source
Loewy relations cannot hold unchanged even in the quotient's K0.

Two exact small tests have signed homological determinant 1 and t,
respectively. Both are positive on (0,1], but no universal monomiality or
positivity theorem is inferred from these tests. The Cartan sign problem
remains open.

## 1. Complete finite homology from source modules

Let R be a split basic finite-dimensional algebra over any field, of finite
global dimension d. Let G be its basic ADR generator, containing the
original projectives, and use the first-map-then-second endomorphism
category. In ordinary function-composition notation its algebra is

    B=End_R(G)^op.

Let e select the original right R-projectives and put

    Q=B/^L BeB,       C=H_0(Q)=B/BeB.

Thus eBe=R^op. Equivalently, A=R^op is the source in left-module
notation. Work in nonnegative homological degree and index Peirce entries
by source X and target Y in the list of nonprojective ADR summands.

Write D_k for vector-space duality and let

    nu X=D_k Hom_R(X,R)

be the ordinary, underived Nakayama functor. There is a natural exact
sequence of finite-dimensional vector spaces

    0 -> H_1(Q)(X,Y)
      -> Y tensor_R Hom_R(X,R)
      -> Hom_R(X,Y)
      -> stableHom_R(X,Y) -> 0,                             (1)

where the middle map is evaluation. The last space is H_0(Q)(X,Y).
For every r>=1, there are natural vector-space identifications

    D_k H_(r+1)(Q)(X,Y) ~= Ext_R^r(Y,nu X).                 (2)

Indeed the derived-quotient triangle retains the entire derived
composition through the projectives. Its (X,Y) block is the cone of

    Y tensor_R^L Hom_R(X,R) -> Hom_R(X,Y).

The degree-zero image consists exactly of the maps factoring through
projectives, which proves (1). Higher homology gives the corresponding
Tor groups. Dualizing a finite projective resolution of Y identifies
the dual of Tor_r with Ext_R^r(Y,D_k Hom_R(X,R)), proving (2).

In particular all groups above degree d+1 vanish. Their dimensions are
obtained through finitely many actual source module operations:

    h1(X,Y)=dim Hom_R(Y,nu X)-dim Hom_R(X,Y)
             +dim stableHom_R(X,Y),

    h_(r+1)(X,Y)=dim Ext_R^r(Y,nu X),       1<=r<=d.         (3)

The finite Euler pairing on the surviving representable objects is
therefore

    chi_Q(X,Y)=dim Hom_R(X,Y)
                 -sum_(r=0)^d (-1)^r dim Ext_R^r(Y,nu X). (4)

This is an actual finite homological formula, not a formal inverse of the
source Cartan matrix. It applies even when the ordinary quotient C has
infinite global dimension. The underived nu in (2)--(4) is essential;
replacing it by a derived Serre functor changes the formula.

The usual finite Schur formula supplies a separate check. If the ADR
Cartan matrix is written with original projectives first as

    C_B=[P U]
        [V W],

then

    S:=sum_r (-1)^r h_r = W-V P^(-1)U,
    det C_B=det P det S.                                   (5)

Both examples below check (5) against the complete matrices obtained from
(3), using independently requested engine operations within the same
source-faithful backend. This is a consistency check, not an independent
mathematical proof audit.

## 2. The source Loewy relations cannot all descend unchanged

Suppose R is nonsemisimple. Let bar X denote the surviving representable
of per Q attached to an ADR summand X; an original projective has image
zero. It is impossible for all source Loewy short exact sequences to give
the unchanged equalities

    [bar(P_i/rad^r P_i)]
      =[bar(P_i/rad^(r-1) P_i)]
         +sum_j [rad^(r-1)P_i/rad^r P_i:S_j] [bar S_j]      (6)

in K0(per Q).

If (6) held, induction through each projective's Loewy series would give

    0=[bar P_i]=sum_j [P_i:S_j] [bar S_j].                  (7)

Finite global dimension makes the ordinary Cartan matrix integrally
invertible, regardless of its unresolved sign. Thus (7) forces every
[bar S_j] to vanish. Equation (6) then forces every surviving ADR
representable class to vanish.

That is impossible. For each nonprojective ADR object X the corresponding
simple H_0(Q)-module L_X is a dg Q-module through Q->H_0(Q). Evaluation
gives

    Hom_(D(Q))(bar Y,L_X[r]) = k if X=Y and r=0,
                              0 otherwise.

Pairing perfect objects with these finite-dimensional modules defines
Euler homomorphisms on K0(per Q), which show that the surviving
representable classes are independent. At least one survives when R is
nonsemisimple. This contradicts the preceding conclusion.

The conclusion is about uncorrected source Loewy relations. It does not
exclude a different decomposition of per Q. It shows that source Loewy
layers alone cannot be passed through the quotient as an exact positive
decomposition: their defect objects must be retained.

## 3. An actual canonical Loewy cone with negative Euler self-pairing

Over GF(2), take

    R=k(a,b:0->1, v:1->0)/(av,vb).

Its simple projective dimensions are 3,2. The verifier checks the finite
source resolutions. Its ADR algebra has dimension 51. After the original
P0,P1 are removed, the surviving objects, in order, are

    X1=P0/rad^3 P0,   X2=P1/rad^2 P1,
    X3=P0/rad^2 P0,   X4=S1,   X5=S0.

The complete nonzero homology dimension matrices from (3) are

    h0=[1 0 1 0 1]       h1=[0 0 1 1 0]       h2=[1 1 0 0 1]
       [1 1 1 1 0]          [1 1 0 0 1]          [0 0 0 0 0]
       [0 0 1 0 1]          [0 0 1 1 0]          [1 1 0 0 1]
       [0 0 1 1 0]          [1 1 0 0 1]          [0 0 0 0 0]
       [1 1 0 0 1]          [0 0 0 0 0]          [0 0 0 0 0].

All h_r for r>=3 vanish. Consequently

    S=h0-h1+h2
     =[ 2  1  0 -1  2]
      [ 0  0  1  1 -1]
      [ 1  1  0 -1  2]
      [-1 -1  1  1 -1]
      [ 1  1  0  0  1].                                  (8)

Consider the canonical quotient q:X3->S0. In the source there is an
exact sequence

    0 -> S1^2 -> X3 --q--> S0 -> 0.                        (9)

The verifier checks the quotient map and its semisimple kernel. Its
stable class is nonzero, since h0(X3,S0)=1. Let L be its cone in per Q.
Up to an overall sign, [L]=[bar X3]-[bar S0], so (8) gives

    chi_Q(L,L)=S33+S55-S35-S53=0+1-2-0=-1.                (10)

If (9) could be transported by identifying this cone with bar S1^2[1],
its Euler self-pairing would instead be 4*S44=4. Thus this is a concrete
failure of the uncorrected Loewy transport, not only a general warning
about nonexact functors.

In particular canonical Loewy cones are not automatically exceptional
or positive Euler factors. This does not rule out a different exceptional
decomposition or a different sign-preserving replacement.

## 4. The signed homological determinant in two exact tests

Define a polynomial matrix and its determinant by

    E_Q(t)=sum_r (-t)^r h_r,       D_Q(t)=det E_Q(t).        (11)

The variable t tracks homological degree, not a multiplicative weight
filtration on the original algebra. Thus D_Q(1)=det S, while D_Q(0) is
the ordinary quotient Cartan determinant. No invertibility of h0 is
assumed.

For the Happel source of Section 3 the exact computation gives

    D_Q(t)=1.

For the certified thirteen-dimensional source over GF(3), with vertices
f,0,1 and relations

    av=vb=0,       mb=ma,       bn=2an,       nm=0,

the arrows are a,b:0->1, v:1->0, m:f->0 and n:1->f.
The simple projective dimensions are 2,4,3, the ADR algebra has dimension
77, and the ordinary projective quotient has dimension 19 and singular
Cartan matrix. Formula (3) gives nonzero homology only in degrees
0,1,2,3, and the exact determinant is

    D_Q(t)=t.                                              (12)

The full four 7-by-7 matrices are in the certificate, together with all
Nakayama and source syzygy dimension vectors. Their alternating sum is

    [ 1  0  1  0  0  1 -1]
    [ 0  0  1 -1  1 -1  0]
    [ 0  0  1  0  0  1 -1]
    [ 1  1 -1  2 -1  1  1]
    [-1 -1  2 -1  1  0 -1]
    [ 1  1  0  1  0  1  0]
    [ 1  1 -1  1 -1  1  1].                               (13)

The two polynomials 1 and t are positive on (0,1], but they establish no
universal positivity or monomiality statement. In (12) the singularity
of h0 is repaired by genuine higher homology. A proof that starts by
assuming an invertible or quasi-hereditary h0 would miss this case.

Nor do loops in the support of h1 prove failure of derived tensor
nilpotence. The certificate computes homology spaces and Euler matrices,
not their dg multiplication or derived tensor powers. No such implication
is used here.

## 5. What the formula leaves to prove

Because B is ADR/quasi-hereditary, det C_B=1. Since R has finite global
dimension, det P=+1 or -1. Hence (5) gives

    det S=det P.

A universal positive orientation for these bounded ADR-derived quotients
would therefore settle the original Cartan sign problem. This is an
equivalent-strength reformulation of the source Cartan sign problem,
not a proof of positivity. Formula (3)
supplies finite actual source data for the proposed target and Sections
2--3 identify defects that a Loewy-layer argument must retain.

The remaining candidate that the two bounded tests do not decide is
whether D_Q(t) has positive sign throughout (0,1], or some other
source-constructed orientation survives the signed Loewy defects. No
additional census or larger computation was undertaken after these tests.

The [verification manifest](../../../results/cartan-determinant-proof/adr-derived-homology.md)
records the command, versions, checks and output identity. The
[fixed-input verifier](../../../experiments/cartan-determinant-proof/verify_adr_derived_homology.py)
regenerates the complete local certificate at
`data/cartan-determinant-proof/adr-derived-homology.json`.

## Canonical implications

Claim 107 supplies the finite source formula and the obstruction to passing
all Loewy relations unchanged into the derived quotient. The GF(2) cone
witness makes that obstruction concrete; its exact computed scope is not
extended to other fields. Claim 105's singular ordinary quotient retains
higher homology, whose GF(3) determinant profile is t. Neither example
proves universal positivity or monomiality.
