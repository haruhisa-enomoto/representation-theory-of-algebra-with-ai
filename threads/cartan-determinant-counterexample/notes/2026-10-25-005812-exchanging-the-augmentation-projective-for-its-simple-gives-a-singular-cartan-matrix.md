# Exchanging the augmentation projective for its simple gives determinant zero

Date: 2026-10-25T00:58:12+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: /root/field_reductions, from
the parent's specified E_f -> E_D replacement.
Status: proved/agent over Q, not independently audited or owner-checked.
This note treats exactly one module operation, not a coefficient-family
or deletion search. The proof is symbolic; an exact SymPy evaluation
of the displayed matrix also gave rank seven and the displayed kernel.
That scalar evaluation does not compute modules or resolutions.

## 1. The actual replacement family

Use the encoded coefficient T, its augmentation simple D, and its seven
indecomposable projective representatives C_0,...,C_6. The augmentation
label is f=5 and the new one-point label is g=6. Replace C_f by D,
retain C_0,...,C_4,C_g, and retain the inflated R and path carrier Z
in the balanced endomorphism construction. The new generator still
has eleven distinct split indecomposable summands.

The source inputs are proved in
`2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md`:

    Hom_T(D,C_i)=0 for i!=g,   Hom_T(D,C_g)=k,
    Hom_T(C_i,D)=0 for i!=f,   End_T(D)=k,
    Ext_T^1(D,D)=0.

The unique outgoing socle map is zeta:D -> C_g. These are actual
module maps supplied by the one-point extension, not Euler dimensions.
Controlled Morita enlargement leaves D and C_g at multiplicity one.

The coefficient augmentation invariants of D are therefore

    n_D=c_D=t_D=1,       k_D=dim Tor_1^T(D,D_left)=0.         (1)

For the last assertion, finite-dimensional duality identifies the dual
of that Tor group with Ext_T^1(D,D); the left augmentation module is
the k-dual of D. The strict source pushout then gives

    U_D=P1,       X_D=Z,       K_D=ker(P1 -> Z).

In particular the new balanced object E_D is defined by an actual
coefficient module, rather than by prescribed numerical invariants.
The all-pairs operator theorem gives its split residue End_T(D)=k,
with nilpotent zero-operator kernel. It is distinct from the retained
E_i because the coefficient modules are nonisomorphic, and from R,Z
because its evaluation image K_D is nonzero. Thus the Hom determinant
below is a basic Cartan determinant up to transpose.

## 2. A structural nullvector survives the operation

Let H be the basic seven-by-seven projective source-Hom matrix of T,
and let B be its principal submatrix after deleting f. In the order
(C_0,...,C_4,C_g,D), the actual coefficient Hom matrix is

    H_ex = [ B       0 ]
           [ e_g^tr  1 ].                                  (2)

Here e_g is the last coordinate of the six retained projectives.
Since det H=1 and (H^(-1))_ff=0, the principal minor B has determinant
zero. The one-point projective C_g has no maps to old projectives,
so its row in B is precisely e_g^tr. Consequently every vector v
in ker B has v_g=0. Equation (2) now shows

    H_ex (v,0)^tr=0,       c^tr(v,0)^tr=0,

where c=e_D is the new augmentation-top vector. All retained
coefficients, including D by (1), have k=0. The unchanged socle
multiplicity is a=dim Hom_T(D,T)=1. The actual Tor-carrier Schur
formula is therefore

    S_ex = [ H_ex+t c^tr    c-t ]
           [ c^tr          0   ].                          (3)

It follows immediately that ((v,0),0) is in ker S_ex. Hence the
actual eleven-object endomorphism algebra has Cartan determinant zero.
No statement about the projective dimension of a quotient algebra is
needed for this conclusion.

## 3. The specified encoded data

For the actual seven-vertex input, (2) is

    [4 3 2 2 0 0 0]
    [5 4 3 2 1 0 0]
    [7 6 4 2 1 0 0]
    [1 1 1 1 0 0 0]
    [2 2 2 1 1 0 0]
    [0 0 0 0 0 1 0]
    [0 0 0 0 0 1 1].

The actual regular-Hom vector after multiplicity-74 encoding is

    t=(815,1111,1481,296,593,1,1)^tr.

Thus (3), including its final Z coordinate, is

    [4 3 2 2 0 0  815 -815]
    [5 4 3 2 1 0 1111 -1111]
    [7 6 4 2 1 0 1481 -1481]
    [1 1 1 1 0 0  296 -296]
    [2 2 2 1 1 0  593 -593]
    [0 0 0 0 0 1    1   -1]
    [0 0 0 0 0 1    2    0]
    [0 0 0 0 0 0    1    0].

Its primitive integer nullvector is

    (-1,2,-2,1,1,0,0,0)^tr.

The first five columns have rank four; the last three columns add
three independent directions. Thus the displayed matrix has rank
seven. In particular its determinant is zero, independently of the
large amplification arithmetic.

## 4. Homological and source scope

The old-projective block has determinant -1 and is unimodular. The
full basic Cartan matrix therefore also has determinant zero.
Finite global dimension would make its Cartan matrix unimodular,
by expressing every simple through a finite projective resolution.
This specified replacement consequently has infinite global dimension.

The calculation applies both to the original nilpotent terminal
actions and to the new idempotent-action source u=f,v=h: the actual
balanced Hom formulas used here hold for both. It does not claim
that the repaired eleven-object source before this exchange is
singular. Its derived reverse-bimodule return is a different pending
homological question.

The related operation of retaining C_f and merely adding D is not
used in this proof. No alternative coefficient deletion or module
family is selected here.

## Canonical implications

The original nilpotent-action encoded algebra is excluded by its actual
new-vertex loop. The specified idempotent-action repair has the same
Cartan matrix and determinant minus one; its global dimension remains
open. Quotient singularity and a conditional tensor splitting do not
settle that repaired algebra. These arguments remain proved/agent,
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `0d06f421b0b550bb8341ed2fcb387fd4a860657e3b9d6c8fcd925a8c428f6d87` before date, link, and
record normalization.
