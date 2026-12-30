# The compressed projector selector: actual adjoint and denominator terms

Date: 2026-10-10T08:24:16+09:00
Agent: /root/cotilting_construction; recorded by /root.
Status: proved/agent for the compression, adjoint formulas, and normalized
presentation discriminator; the eventual counit remains open.
Not independently audited or owner-checked. No computation or new data.

## 1. The compact compression and its actual right adjoint

Use the finite projector-coefficient kernel K from
[projector-coefficient-selector-and-the-adjoint-remainder](2026-10-10-082416-projector-coefficient-selector-and-the-adjoint-remainder.md), over
D=B tensor A. Write

    C=Perf(B) tensor P,
    i=Id_B tensor j : C -> Perf(D),
    r_B=Id_B tensor r,
    k_B=r_B^R=Id_B tensor (S_A j S_P^-1).

Thus i is admissible, i is left adjoint to r_B, and r_B i=Id_C.
The new compact return is

    F=r_B K i.                                          (1)

Its actual right adjoint is

    R_F=r_B K^R k_B,                                    (2)

by reversing the three adjunctions. In particular one must not replace
k_B by i in (2). The two embeddings are related by Serre functors,
but need not agree.

The ambient extension i F r_B is precisely Pi K Pi, compressing both
A ends with Pi=jr. Its image lies in the admissible copy i(C), so the
existing admissible-image transfer can be used with its complementary
input condition retained. Nothing here assumes that the uncompressed
K and the compressed return have identical intrinsic tests.

The selected formula survives the compression:

    F^n(M(Y) tensor Z)=M(H^nY) tensor Z                  (3)

for Z in P and n>=1. This follows from the original two-action formula
and rj=Id_P, rather than from a statement about adjoints.

## 2. The finite three-column right-adjoint complex

Let T_0,T_1,T_2:C->P denote the actual compressed row functors. They
come from the fixed lifted row complexes and the source's three-column
rectification, including its actual arrow maps f_a and degree-minus-one
relation homotopies h_rho. The compact return F is the totalization of

    F_0(X)=direct_sum_i Be_i tensor T_i(X),
    F_1(X)=direct_sum_(a:i->j) Be_j tensor T_i(X),
    F_2(X)=direct_sum_rho Be_2 tensor T_0(X),

with shifts 0,1,2 and the actual triangular differential

    [[d_0,p,h],[0,-d_1,q],[0,0,d_2]].                    (4)

Compression is exact and commutes with these finite B-projective
sums, so (4) remains the actual construction after (1).

For a B-diagram X=(X_i,X_a) in P, its actual right-adjoint value is
the dual totalization whose graded terms are

    R_0(X)=direct_sum_i T_i^R(X_i),
    R_1(X)=direct_sum_(a:i->j) T_i^R(X_j),
    R_2(X)=direct_sum_rho T_0^R(X_2),

with shifts 0,-1,-2. Its differential is the transpose of (4), with
the Hom differential

    d(phi)=d_X phi-(-1)^degree(phi) phi d_F.              (5)

This specifies all signs and retains the transpose of h_rho. For
example, the vertex-to-arrow part on a degree-zero tuple alpha_i is

    T_i^R(X_a)(alpha_i) - f_a^R(X_j)(alpha_j)

at a:i->j. The arrow-to-relation part is obtained from the two terms
of the source's q map, and its failure to square to zero is exactly
canceled by the transposed h term in (5). Dropping that term is not
an adjoint computation.

This formula follows directly by applying Hom to the actual finite
rectification. It does not identify R_F with the source H^R.

There is an especially small exact testing interface. For
I_j=D(e_jB) and Z in P, tensor-Hom adjunction gives

    R_F(I_j tensor Z)=T_j^R(Z).                          (6)

Indeed I_j tensor - is the right adjoint of vertex evaluation, and
T_j=ev_j F. Therefore at exponent a the three actual maps to test are

    F^(a+1) T_j^R(Z) -> F^a(I_j tensor Z), j=0,1,2.      (7)

It suffices to use a compact generator Z of P: closure under cones,
shifts, and summands gives the entire test. At a=0, the i-th vertex
of (7) is

    T_i T_j^R(Z) -> D(e_j B e_i) tensor Z.                (8)

For i=j=2 this is the actual counit of the terminal-row adjunction
T_2 adjoint to T_2^R. Thus even the uniterated global counit requires
that particular row counit to be invertible. Its finite balanced lift
has not been expanded here, so this necessary condition is not claimed
to hold or fail.

## 3. Denominator contributions survive phantom compression

Let

    d_01=Cone(e_0B --s-> e_1B),
    d_12=Cone(e_1B --s'-> e_2B)

be the two original right-B denominator objects. They are nonzero:
the maps join distinct indecomposable projectives and have nonzero
cones (their projective classes already differ).

For any nonzero Z in P, d_01 tensor Z and d_12 tensor Z remain nonzero
over B tensor P. This follows after forgetting to complexes of vector
spaces and applying the Kunneth formula. Thus projection on the A ends
does not erase the B-denominator category.

More explicitly, for any compact kernel T on P the row functor

    N(X)=T(d tensor_B^L X)

has actual right adjoint

    N^R(Z)=Dd tensor T^R(Z).                             (9)

For T=Id_P, (9) is nonzero on every nonzero Z. These are actual dual
denominator terms, not formal objects in a quotient.

If a row refinement u:T_i->T_i' has cone N_i constructed from such
denominators, its exact contribution to the adjoint is the triangle

    N_i^R -> (T_i')^R -> T_i^R -> N_i^R[1].              (10)

The bar model in Section2 therefore explicitly retains every such
refinement term and the maps coupling them. Their later F-orbits are
not determined by their membership in the denominator category.

For comparison, selected source diagrams do not see the basic right
denominators: d tensor_B M(Y)=0. Adjunction then gives

    RHom_C(M(Y) tensor Z, Dd tensor Z')=0.                (11)

This explains why forward selected formulas alone miss them. It does
not say that F kills Dd tensor Z', nor that the entire actual adjoint
remainder is a direct sum of the basic terms (9).

## 4. A concrete normalized presentation forces nonzero actual adjoint

There is a finite source-presentation choice giving a small, explicit
adjoint discriminator before any relation-clearing matrices are expanded.
This changes B but preserves R, alpha, H, and all source witnesses.

Adjoin a dummy generator z with relation z=0. Add the redundant
relations z x_h=0, x_h z=0, and z^2=0 for every old generator x_h.
Use the same quadratic homogenization. Its two new arrows z and z'
act by zero on every selected module M(Y), and every length-two path
containing a new arrow is zero in B. In particular rho_*=z'z is an
independent relation and can be included in the relation basis.

For any finite-dimensional source modules Y,Y', the standard directed
bar complex computing Ext_B(M(Y),M(Y')) has terms in degrees 0,1,2.
The rho_* coordinate of its degree-two term is

    Hom_k(Y,Y').

For an arrow cochain (beta_a), its boundary at z'z is

    M(Y')_(z') beta_z + beta_(z') M(Y)_z = 0,             (12)

since both dummy actions vanish. There is no outgoing degree-three
term. Therefore cochains supported solely in this relation coordinate
give an injective summand

    Hom_k(Y,Y') -> Ext_B^2(M(Y),M(Y')).                   (13)

It is a direct summand of vector spaces: no boundary has any component
there, and projection to that coordinate is a well-defined retraction.
This statement uses actual bar maps and is independent of the old
generator actions and of their Hom_R spaces.

Choose a nonzero Z in P and the fixed object

    X0=M(k) tensor Z,        F X0=X0.

For any nonzero periodic counit witness Y_m, put X_m=M(Y_m) tensor Z.
Tensoring (13) with Id_Z and using Kunneth gives

    Hom_C(X0,X_m[2]) != 0.                               (14)

Consequently the ACTUAL adjoint satisfies

    Hom_C(X0,R_F^n(X_m)[2])
       = Hom_C(F^n X0,X_m[2])
       = Hom_C(X0,X_m[2]) != 0                           (15)

for every n>=1. Thus R_F^n(X_m) is nonzero for every n, although the
raw source adjoint H^R kills Y_m.

This proves that actual finite-adjoint behavior omitted by the raw
source formula really can occur in this concrete presentation. It
does not identify that behavior with a particular summand in (10),
and does not prove that F^(a+1)R_F(X_m) survives. The latter is the
direction required by the eventual counit, and is different from the
R_F-iteration in (15).

## 5. Remaining construction boundary

The compression is compact, has an explicit actual adjoint, and keeps
nonzero dual denominator terms. The normalized presentation even proves
nonzero actual adjoint values on all periodic source counit witnesses.
None of these statements proves invertibility of (7).

The unresolved datum is the action of F on the coupled terms (5) and
(10), including the relation homotopies. A successful finite side must
make their actual counit recover the nonzero target
M(H^aY_m) tensor Z for every m>a. A refutation needs a persistent
class of its cone under F, not only a nonzero value of R_F or its
powers. No such persistent class or finite counit is established here.

## Canonical implications

Claim72 gains an actual compact-adjoint model and a concrete normalized presentation where all adjoint iterates of source counit witnesses are nonzero. Forward survival of the actual counit cone remains open; nonzero adjoint values do not prove a finite side.
