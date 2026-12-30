# An ordinary cyclic transfer of Serre-twisted exceptional projectors

Date: 2026-10-09T23:37:40+09:00
Agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.

## 1. Result and inputs

Let B be an ordinary finite-dimensional algebra of finite global dimension,
and let Z_1,...,Z_s be an exceptional sequence of ordinary finite left
B-modules. Thus End(Z_i)=k, each Z_i has no positive self-Ext, and
RHom(Z_j,Z_i)=0 for j>i. Put

    D = D^b(B-mod),       Ecat = thick(Z_1,...,Z_s),
    P = Ecat^perp,        j:P→D,        r=j^R,
    S = DB tensor_B^L -,  F_m = j r S^m.

The orthogonal P is admissible. No vanishing of forward Ext between the
Z_i is assumed. In particular they need not be mutually derived-orthogonal.
For every integer m>=0, the construction below gives an explicit ordinary
finite-dimensional square-zero algebra Lambda_m such that

    id((Lambda_m)_(Lambda_m)) < infinity
       iff F_m^a counit_(F_m) is an isomorphism for some a>=0;

    id(_(Lambda_m) Lambda_m) < infinity
       iff (F_m^R)^b unit_(F_m) is an isomorphism for some b>=0.

These are the actual adjunction maps. The construction solves the ordinary
auxiliary realization condition for this class; it does not decide the two
intrinsic orbit tests. Its dimension is

    dim Lambda_m = (4m+6s) dim B + sum_i (dim Z_i)^2.       (1)

If B has q simple modules, Lambda_m has (2m+3s)q simple modules.
No size restriction is imposed. The m<0 case is not covered: the ordinary
Serre stage uses DB, whereas the inverse Serre kernel need not be a module.

The source/projector input and adjunction notation are supplied by
[the phantom construction](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md), constructing agent
`/root/cotilting_construction`. Its Liu–Shen source is
`references/items/arxiv/2609.27191v1/source/draft5.tex`.
The square-zero regular-module test and the right auxiliary test are the
existing campaign results in

* `threads/gorenstein-symmetry-counterexample/notes/2026-10-07-094556-square-zero-dual-regular-test.md`;
* `threads/gorenstein-symmetry-counterexample/notes/2026-10-07-120744-intrinsic-counit-obstruction-for-all-auxiliary-realizations.md`.

Those constructing-agent inputs are used, not independently audited here.
All tensor products of complexes below are derived unless specified otherwise.

## 2. The ordinary mutation stage

For an exceptional module Z put M_Z=Z tensor_k DZ. Its ordinary bimodule
map

    c_Z:B→M_Z,       b↦the operator (z↦bz),

uses M_Z=End_k(Z). Give the two-term complex

    K_Z = [ B --c_Z--> M_Z ]

degrees 0,1. For a perfect left module complex X,

    M_Z tensor_B X = Z tensor_k D RHom_B(X,Z).

Consequently K_Z tensor_B - is the right mutation

    R_Z(X)=Cone(X→Z tensor_k D RHom(X,Z))[-1].

The projection K_Z→B, identity in degree zero, is the actual natural
map R_Z→Id. Its right adjoint is the left mutation

    L_Z(X)=Cone(Z tensor_k RHom(Z,X)→X).

The displayed maps are respectively coevaluation and evaluation. This also
follows by taking the right adjoint of the triangle
R_Z→Id→(M_Z tensor_B -): the right adjoint of M_Z tensor_B - is
Z tensor_k RHom(Z,-). The resulting pair is R_Z dashv L_Z.

Both mutations kill Z. Applying them to their defining triangles gives

    R_Z L_Z = R_Z,       L_Z R_Z = L_Z.

Under these canonical identifications the counit is R_Z→Id and the unit
is Id→L_Z. In each case the cones, as the input ranges through D, generate
exactly thick(Z). For example the cone belongs to thick(Z) for every input,
and its value on Z is a shift of Z. Evaluating at the generator B suffices
to generate the same thick subcategory.

To realize R_Z[1] ordinarily, let C be the two-vertex path algebra
0→1. Use the paper's left-module path convention: for its arrow alpha,
alpha=e_1 alpha e_0, and a left representation has alpha:X_0→X_1.
This is opposite to the QPA row/path convention; no QPA conversion is
implicit here. Let W be the simple right C-module at vertex 1. Its
projective resolution is

    0→e_0 C --(e_0↦alpha)--> e_1 C→W→0,

with the projective terms in degrees -1,0. Set

    E_Z=B tensor_k C,
    O_Z=(B --c_Z--> M_Z),     an ordinary (E_Z,B)-bimodule,
    T_Z=B tensor_k W,        an ordinary (B,E_Z)-bimodule.

Thus O_Z has B at vertex 0, M_Z at vertex 1, and the displayed arrow map.
Using the resolution of W gives an isomorphism of bimodule complexes

    T_Z tensor_(E_Z) O_Z = K_Z[1].                    (2)

No term of O_Z is assumed projective on the right. The resolution used
to obtain (2) is on the T_Z side, so no such assumption is needed.

Write A_Z=T_Z tensor_(E_Z)- and J_Z=O_Z tensor_B-. Then
A_Z A_Z^R→Id is invertible. Equivalently, the ordinary/derived evaluation

    T_Z tensor_(E_Z) DT_Z → DB

is invertible. This is the exceptional-return property of W.

## 3. The auxiliary defect of this stage is controlled

For any such exceptional return A, define

    K_E = Cone(E→A^R A(E))[-1],       Z_aux=J^R K_E.

Then K_E generates ker(A). For the mutation stage,

    Z_aux belongs to thick(Z).                       (3)

Here is a proof retaining the actual adjoints. The left adjoint of A_Z is

    A_Z^L(X)=S_0 tensor_k X[-1],

where S_0 is the simple left C-module at vertex 0. This follows by dualizing
the right projective resolution of W: RHom_(C^op)(W,C)=S_0[-1].
If X belongs to {}^perp Z, then M_Z tensor_B X=0, so J_Z X is supported
only at vertex 0 and

    J_Z X = S_0 tensor_k X = A_Z^L X[1].

For Y in ker(A_Z) it follows, in every cohomological degree, that

    Hom_B(X,J_Z^R Y) = Hom_(E_Z)(J_Z X,Y)
                    = Hom_B(X[1],A_Z Y) = 0.

Therefore J_Z^R Y belongs to ({}^perp Z)^perp=thick(Z), proving (3).
In particular the return R_Z[1] kills this auxiliary object after one step.
This is the part of the ordinary realization condition not supplied merely
by knowing the derived mutation kernel.

## 4. Assemble the stages into one ordinary algebra

Set t=m+s. Take copies B_0,...,B_(t-1) of B, with indices modulo t.
A stage i goes from B_i through an auxiliary algebra E_i to B_(i+1).
For i=0,...,m-1 use a Serre stage:

    E_i=B,       O_i=DB,       T_i=B.

Its return is S and A_i is an equivalence; its auxiliary defect is zero.
For i=m,...,m+s-1 use the preceding mutation stage for Z_(i-m+1):

    E_i=B tensor C,       O_i=O_(Z_(i-m+1)),
    T_i=T_(Z_(i-m+1)).

In both cases O_i has left E_i- and right B_i-action, whereas T_i has left
B_(i+1)- and right E_i-action. Put

    Bbar = product_i B_i,       Ebar = product_i E_i,
    O = direct_sum_i O_i,       T = direct_sum_i T_i,
    Sigma = Bbar times Ebar,
    Lambda_m = Sigma semidirect (O direct_sum T),

with every product of two elements of O direct_sum T set to zero. This
is an ordinary finite-dimensional algebra given entirely by ordinary
algebras, bimodules, action maps, and square-zero relations. It is not a dg
algebra. Sigma has finite global dimension, at most gl.dim(B)+1.

The dimensions are

    dim Sigma = (2m+4s) dim B,
    dim T = (m+s) dim B,
    dim O = (m+s) dim B + sum_i (dim Z_i)^2,

which proves (1). The primitive idempotents come from Sigma, giving the
stated simple count. The arrows supplied by O and T do not alter that count.

Let A=T tensor_(Ebar)-, J=O tensor_(Bbar)- and F=A J.
The return F sends the B_i component to B_(i+1) by

    Q_i = S                         (i<m),
    Q_i = R_(Z_(i-m+1))[1]           (i>=m).

The full cycle at B_0 is therefore

    L_m = R_(Z_s) ... R_(Z_1) S^m [s].              (4)

The unshifted product Pi=R_(Z_s)...R_(Z_1) is the right projection onto
{}^perp Ecat. Since ker(r)=S Ecat, Serre conjugation gives

    Pi = S^(-1) j r S,
    L_m = S^(-1) F_m S [s].                         (5)

The shift [s] affects none of the mortality tests below.

## 5. Actual counits, units, and the two-sided auxiliary criterion

The exceptional-return auxiliary criterion extends directly to A and J
above: each block has A_i A_i^R=Id, hence A A^R=Id. With

    G=F^R=J^R A^R,
    K_E=Cone(Ebar→A^R A(Ebar))[-1],
    Z_aux=J^R K_E,

its right-side statement is

    id((Lambda_m)_(Lambda_m))<infinity
      iff F^a counit_F is invertible and F^b Z_aux=0 eventually.    (6)

The proof in the cited claim11 uses only this full-faithfulness and the
square-zero evaluation test; it does not require the product blocks to be
written as one external tensor product. For the present stages, (3) and
R_(Z_i)(Z_i)=0 give F Z_aux=0. Thus the auxiliary condition in (6) is solved.

For completeness the corresponding left-side statement is

    id(_(Lambda_m) Lambda_m)<infinity
      iff G^a unit_F is invertible and G^b Z_aux=0 eventually.      (7)

Here is its derivation, including the specific unit. The tensor functor of
the square-zero ideal on D(Bbar) direct_sum D(Ebar) and its right adjoint
have block matrices

    H = [[0,A],[J,0]],       H^R = [[0,J^R],[A^R,0]].

The unit Id→H^R H has blocks unit_J and unit_A. Dualizing the left regular
evaluation-cone test gives eventual vanishing under powers of H^R of the
cone of this unit. At even powers, the Bbar block is a power of G applied
to Cone(unit_J(Bbar)); the Ebar block, after its first pair of steps, is
A^R applied to a power of G on J^R Cone(unit_A(Ebar)). The latter object
is Z_aux[1], and A^R is fully faithful. Hence the test is equivalent to
eventual G-vanishing of Cone(unit_J(Bbar)) and Z_aux.

The composite adjunction has the actual unit

    unit_F = (J^R unit_A J) composed with unit_J.

The cone triangle for this composite compares Cone(unit_J), Cone(unit_F),
and J^R Cone(unit_A J). The last functor has image in thick(Z_aux), since
Cone(unit_A) has image in ker(A), generated by K_E. Killing Z_aux therefore
makes eventual vanishing of the first two cones equivalent. This proves
(7), with no replacement of the unit by an arbitrary isomorphism.

In our construction the cone of unit_F on a mutation-source block B_i
generates thick(Z_(i-m+1)) at that block. On a Serre-source block it is zero.
The auxiliary object on each mutation-source block belongs to that same
thick subcategory by (3). Thus eventual killing of the unit cones already
kills Z_aux. The auxiliary condition in (7) adds no further test here.

## 6. Transport the remaining defects to one chosen B component

For the mutation stage Z_i, the counit cone is supported on its output
component, and its values generate thick(Z_i). Transporting this component
forward to B_0 gives, up to an irrelevant suspension,

    Y_i = R_(Z_s) ... R_(Z_(i+1))(Z_i).

The objects Y_1,...,Y_s generate Ecat. Indeed Y_s=Z_s, and the defining
mutation triangles recover Z_i from Y_i and Z_(i+1),...,Z_s by descending
induction. Every Y_i is itself in Ecat. A finite family of transported
objects is eventually killed by the cyclic functor F exactly when a common
power of the full cycle L_m kills that family. Any intervening partial
cycle has bounded length. Therefore (6) is exactly

    L_m^a(Ecat)=0 for some a.                         (8)

For the opposite side traverse stages backward using their actual right
adjoints. The adjoints of the returns are S^(-1) and L_(Z_i)[-1].
Transporting the unit-cone generators at their source components back
to B_0 gives, again up to suspensions,

    Y'_i = S^(-m) L_(Z_1) ... L_(Z_(i-1))(Z_i).

The objects inside S^(-m) generate Ecat by ascending induction on the
left-mutation triangles. The full reverse cycle is L_m^R. Thus (7) is
exactly

    (L_m^R)^b(S^(-m) Ecat)=0 for some b.               (9)

The counit of L_m dashv L_m^R has defect generated by Ecat, while its unit
has defect generated by S^(-m)Ecat. One can see this either directly from
Pi=right projection with kernel Ecat or from the transported actual maps.
Equations (8) and (9), together with (5), prove the theorem in section 1.
In particular the theorem is not merely about abstractly isomorphic
kernel objects.

## 7. Phantom orbit formulation and the 25-dimensional source

Retain the notation of the cotilting source note:

    kappa=r^R=S j S_P^(-1),        r kappa=Id,
    U_m=r S^m j,                  V_m=r S^(-m) kappa=U_m^R.

Writing kappa rather than k avoids confusion with the ground field.
The two exact ordinary tests now read

    id((Lambda_m)_(Lambda_m))<infinity
      iff U_m^(a-1) r S^(m+1)(Z_i)=0 for every i, for some a>=1;

    id(_(Lambda_m) Lambda_m)<infinity
      iff V_m^(b-1) r S^(1-m)(Z_i)=0 for every i, for some b>=1.    (10)

For the second identity use

    (F_m^R)^b = S^(-m) kappa V_m^(b-1) r,

and the fact that kappa is fully faithful. The unit defect of F_m is
generated by S^(1-m)Ecat; the counit defect is generated by S Ecat.
These distinct seeds respect ker(r)=S Ecat, not Ecat.

For the Liu–Shen rational ordinary source, dim B=25 and the exceptional
module dimensions are dim E=6, dim F=3, dim G=7. Thus

    dim Lambda_m = 100m+544,
    number of simple Lambda_m-modules = 6m+27.

In particular Lambda_2 is an explicitly specified 744-dimensional ordinary
algebra with 39 simple modules. Its multiplication is determined by the
25-dimensional source presentation and the E,F,G matrices in the cited
cotilting note, the module-dual actions, the maps c_Z(b)(z)=bz, and the
square-zero rule. This is a definition by exact finite algebraic data,
not a QPA computation or a claim of computed regular dimensions.

For m=0 both tests hold: Pi and Pi^R kill Ecat. Therefore Lambda_0 is
Iwanaga–Gorenstein on both sides. The nonzero phantom ensures the full
cycle is not nilpotent, so this supplies a genuine nonnilpotent finite-side
construction, but no asymmetry.

For m=1, U_1=S_P and V_1=S_P^(-1) are equivalences. Hence the kernel
filtrations of F_1 and F_1^R both stabilize after their first step. The
kernel-stabilization lemma in the cotilting note then makes either eventual
adjunction condition imply the other. Therefore the 644-dimensional
Lambda_1 satisfies Gorenstein symmetry. This is not an assertion that
either regular injective dimension is finite.

There is also a separate exclusion of asymmetry at m=2, supplied by the
other constructing agents after this transfer was developed. Root's exact
QPA computation over Q finds all
nine RHom(Z_i,S^(-1)Z_j) concentrated in degree four, with dimension matrix

    [[100,288,1647], [23,67,384], [4,13,76]].

The cotilting note, section 7, uses this input to prove U_(-1) and U_2
conservative, and V_2=U_(-1) S_P^(-1) is therefore conservative as well.
Its kernel-stabilization argument makes the two eventual adjunction
conditions equivalent. Thus the particular 744-dimensional Lambda_2 is
not a GSC counterexample. This does not decide whether its two regular
injective dimensions are finite or both infinite. These inputs retain
their original constructing-agent/computational provenance; they were
not audited here. They do not affect the ordinary transfer for general
m>=0 or a different exceptional sequence. For this source the remaining
family therefore begins at m>=3. No intrinsic conclusion for those
parameters is asserted in this note.

## 8. A reusable one-step compatibility condition

The cyclic construction supplies the compatibility automatically stage by
stage. For other ordinary factorizations F_m=A J with A A^R=Id, the following
condition is sufficient to solve the right auxiliary obstruction:

    J S^(-m) j = A^L j,                              (11)

through the canonical counit A^L A→Id, using A J S^(-m)j=j. For Y in ker A,

    Hom_P(X,r S^m J^R Y)
      =Hom_E(J S^(-m)jX,Y)
      =Hom_E(A^L jX,Y)=0.

Hence F_m J^R(ker A)=0. The map in (11) need only be checked on the compact
generator r(B) of P, since its cone is an exact functor and P=thick(r(B)).
This is a finite intermediate compatibility test for future enlarged
factorizations, rather than an assumption that an H0-level identity lifts
to an adjunction.

No counterexample has been obtained. The positive outcome is the ordinary
transfer with controlled auxiliary defects; the remaining work for these
sources is the two actual intrinsic orbit problems in (10).
