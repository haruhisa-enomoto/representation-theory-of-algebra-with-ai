# A two-generator Morita encoding preserving the augmentation data

Date: 2026-10-25T00:44:05+09:00
Agent: /root
Status: proved/agent for the construction below; not independently audited
or owner-checked. No algebra or module computation is used. The scalar
size formulas can be checked separately.

Checkpoint status: the original two-nilpotent-action algebra constructed
below has infinite global dimension by the [actual loop proof](2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md).
The [idempotent-action repair](2026-10-25-005812-an-idempotent-terminal-action-removes-the-loop-but-retains-a-derived-socle-defect.md)
chooses the nonzero diagonal eigenvalues of x at least2 and replaces u,v
by f,h. It preserves every Hom-block count and the complete Cartan matrix
below. Its global dimension is also infinite, by the subsequent
[attached-row return](2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md).
The [complete terminal-pair boundary](2026-10-25-012243-every-terminal-pair-in-the-encoded-regular-family-construction-is-singular.md)
also excludes every other allowed pair in the fixed encoded source.

The coefficient input is the constructing package of
/root/geometric_orientation and /root/field_reductions: the ordinary
full-row algebra Gamma of dimension69, its augmentation-row simple D,
and the one-point algebra A=[[Gamma,0],[D,Q]]. Their actual proofs establish

    dim A=71, gldim A=5, det C(A)=1,
    End_A(D)=Q, Hom_A(D,A)=Q,
    Ext_A^r(D,D)=Q for r=0,3 and zero otherwise.

The augmentation is the old D vertex. These are source inputs, not
independently audited here. The earlier ordinary Gamma construction is
recorded in the canonical full-row completion note dated 2026-10-25-001427.
The present task is to realize this input with two augmentation-zero
coefficient generators and two independent terminal left actions, while
preserving the numerical data used by the balanced determinant formula.

## 1. The two small corners and the chosen amplification

Use the seven primitive idempotents of A, with f the D vertex and g the
new one-point vertex. The source construction gives

    fAf=Qf, gAg=Qg, gAf=Q, fAg=0.

There is a nonzero element h in fAe_0, where e_0 is the old P0 vertex
of Gamma: it is the actual map P0->Q_f of the original row modules.
Every primitive corner has residue field Q. The only indecomposable
projective containing D in its socle is gA, and its multiplicity there
is one. In particular Hom_A(D,fA)=0 despite End_A(D)=Q.

Put N=dim A+3=74. For each of the other five primitive idempotents use
multiplicity N, and use multiplicity one for f and g. Set

    P = (direct sum over i different from f,g of (e_i A)^N)
          + fA + gA,
    T = End_A(P).

The multiplication convention is ordinary composition. Matrix entries
in copy position (i,p),(j,q) lie in e_i A e_j. Every old projective is
retained, so the usual Hom_A(P,-) equivalence identifies mod A and mod T.
The simple corresponding to D remains one-dimensional because its
projective multiplicity is one; it defines an augmentation epsilon:T->Q.

The regular right T module corresponds under this equivalence to P.
Consequently

    gldim T=5, det C(T)=1,
    dim Hom_T(D,T)=dim Hom_A(D,P)=1,
    Ext_T^r(D,D)=Ext_A^r(D,D).

The equality of Hom dimensions uses the specified multiplicities: only
gA contributes, and gA is used once. Thus the two coefficient invariants
needed below remain a=1 and q=1-1=0. No dimension of a nonsimple module
is being treated as Morita invariant.

## 2. Two explicit augmentation-zero generators

Label every primitive copy of every e_i by a distinct integer. Assign
the value zero to the sole f copy, and distinct nonzero rational values
to every other copy. Let x be the resulting diagonal element of T.
Lagrange interpolation in x recovers every primitive copy idempotent.
In particular epsilon(x)=0.

Choose a rational basis of each corner e_i A e_j. For a diagonal corner
use e_i together with a basis of its radical; omit e_i from the following
list of extra generators, since the copy idempotents are already obtained
from x. Such bases exist because the input A is split basic. Their sizes
are at most dim A. Fixed ordered bases in the source modules, and reduced
row echelon solutions of their R-linearity equations, are one deterministic
way to choose them; the argument is independent of this choice.

Define y as a sum of the following matrix entries.

1. In each large N-copy block, put the coefficient e_i in positions
   (1,2),(2,3),...,(N-1,N),(N,1). These are a directed cycle of matrix units.
2. For the r-th extra basis element of e_i A e_j, use position (1,r+2)
   when j is a large block. If j is f or g and i is large, use (r+2,1).
3. For a corner between the two small blocks, use its unique position
   if the corner is nonzero. The two diagonal scalar units were omitted.

There are enough positions: r+2<=dim A+2=N-1. In a diagonal large
block the extra positions (1,r+2) do not coincide with a cycle position.
Off-diagonal blocks have no matrix-unit cycle entries. The small-small
corners have dimension at most one. Thus no entry contains two prescribed
generators whose separation would be required.

Multiplying y on its two sides by the primitive copy idempotents isolates
every prescribed entry. The cycles generate all matrix units within each
large block. Transporting an extra corner-basis entry by these matrix units
generates that same basis element in every copy position. The small blocks
already have size one. Hence x,y generate the whole algebra T as a unital
Q-algebra. The f,f entry of y is zero, so epsilon(y)=0.

This is an explicit finite construction, not a generic-generation
assumption. It neither requires nor preserves a basic coefficient algebra;
the balanced Schur formula includes the regular multiplicities.

## 3. Independent terminal actions

Use the nonzero h in fAe_0 from Section1. Put it in two different column
copies of the large e_0 block, with row the sole f copy, and denote the
resulting elements of T by u and v. Then

    xu=xv=0.

Indeed left multiplication by the chosen diagonal x is zero on that row.
Both elements are nonzero, and their different column supports make them
linearly independent. They are off-diagonal, whereas 1 and x are diagonal;
1,x are independent because x has both zero and nonzero eigenvalues. Thus

    1,x,u,v are linearly independent over Q.

These are actual elements of the two-generated algebra T. The construction
does not require u,v to be images of x,y under a coefficient endomorphism.

## 4. The resulting ordinary and balanced algebras

Use the ordinary three-vertex source R(T;x,y;u,v) of the active-terminal
construction. Its coefficient ideal has T at all positions except (2,0),
where it has I=ker epsilon. Its left actions are b=x,c=u,d=v; its right
actions are b=0,c=x,d=y; a,a' are identity transports. The coefficient ideal
has square zero, and the return products are bc=z02(1), bd=z02(y).
The relations xu=xv=0 make the bimodule relations hold. The source
associativity proof in the active-terminal construction therefore applies.

Let

    X=rad P2, U=(I tensor_Q P0)+P1, K=ker(U->X),
    B=R semidirect Hom_left-T(X,K).

For one representative C_i of each indecomposable right T-projective,
form the balanced module E_(C_i), and let Z_path=(0,Q,Q), with a' the
identity and all other radical actions zero. The final algebra specified
by this construction is

    Lambda=End_B(R_inflated + direct sum_i E_(C_i) + Z_path).

All objects are finite. The actual operator theorem makes each E_(C_i)
indecomposable and distinct, with residue field Q, and noninflated.
Z_path is an inflated brick distinct from all old projectives. Therefore
this is a split basic algebra with 3+7+1=11 simples.

The regular-family Tor-carrier determinant theorem of
/root/field_reductions gives

    det C(Lambda)=-det C(T) [2-a(1+q)]=-1.

The use of all indecomposable coefficient projectives is the regular
family with its repeated regular multiplicities handled by that theorem;
it is not an assertion that T is basic. The independent-action criterion
also says that K has no terminal S2 direct summand.

Neither of these statements proves finite global dimension of Lambda.
The finite global dimension5 of T is only a coefficient input. The actual full approximation kernels, including the additional Z_path
maps, require separate arguments. The later loop proof rules out this
original Lambda; the subsequent attached-row proof also excludes the
idempotent repair. No finite-global-dimension conclusion for R, B, or
either Lambda follows from the coefficient input alone.

## 5. Size without a size constraint

The basic source-Hom matrix of Gamma is the one in the full-row note.
Its first five-object block has sum58; the cross sums to and from the
D vertex are respectively4 and6, and the D diagonal is1. Adding the
one-point projective contributes one extra cross entry and one diagonal.
With the prescribed multiplicities this gives

    dim T=58N^2+10N+3=318351,
    dim R=9 dim T+11=2865170.

The full ordinary Hom calculation below gives the dimension of Lambda.
The large size is a consequence of a convenient universal generator
encoding, not an objective or an optimization claim.

## 6. Complete Cartan assembly of the eleven-object algebra

Let H be the seven-by-seven source-Hom matrix of A. It is the six-by-six
matrix of Gamma with a final column equal to the augmentation coordinate
vector e_f, a final row zero on the old objects, and final diagonal one.
Let m=(74,74,74,74,74,1,1)^tr. For the seven indecomposable right
T-projectives C_i, put

    n=H^tr m, t=H m, c=e_f, r=n-c,
    p_i=(r_i,c_i,0)^tr, x_i=(r_i,n_i,n_i)^tr.

Here n_i=dim C_i, t_i=dim Hom_T(C_i,T), and c_i=dim(C_i/C_iI).
These modules are projective over T, so their augmentation Tor is zero
and U_(C_i)=P0^(r_i)+P1^(c_i). No nonbasic regular-module determinant is
used: the seven C_i are distinct indecomposable representatives.

Write A_R for the three-by-three old-projective Hom block,

    A_R=[[d+1,d,d-1],[d+2,d+1,d],[d+4,d+3,d+1]], d=318351.

In the order P0,P1,P2,E_(C_0),...,E_(C_6),Z_path, all blocks of the
source-Hom matrix are specified by the actual balanced Hom formulas:

    P -> E_i: 2 A_R p_i-x_i,
    E_i -> P: t_i(1,1,1)+p_i^tr A_R,
    (E_i,E_j): H_ij+2t_i n_j+2p_i^tr A_R p_j-p_i^tr x_j,
    P -> Z: (0,1,1)^tr,   Z -> P: (1,1,1),
    E -> Z: 2c,          Z -> E: 2n^tr,       End(Z)=Q.

The row and column conventions agree with the Tor-carrier border proof.
All residue division algebras are Q. Thus this is the actual basic Cartan
matrix up to the thread's harmless transpose convention.

The exact scalar program

    experiments/cartan-determinant-counterexample/encoded_regular_tor_carrier_cartan.py

embeds H, m and these formulas. It verifies the full eleven-by-eleven
matrix, its old-projective Schur complement, and gives

    dim Lambda = 13468285894425,
    rank C(Lambda)=11,       det C(Lambda)=-1.

Its Schur matrix is

    [[H+t c^tr, c-t], [c^tr,0]],

whose determinant is one. This scalar check is not a computation of
projective resolutions. The original Lambda is excluded by the later loop proof. For the
specified idempotent repair, whose Cartan blocks are identical, finite
global dimension remains the missing CDC requirement.

Source inputs:

- [The actual augmentation simple and small corner maps](2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md)
- [One-point transformation and regular-family determinant](2026-10-25-004405-a-one-point-coefficient-extension-realizes-the-negative-unit-border.md)
- [All carrier cross-Hom spaces](2026-10-25-004405-adjoining-the-tensor-carrier-has-an-exact-cartan-border.md)
- [Exact scalar Cartan record](../../../results/cartan-determinant-counterexample/2026-10-25-encoded-regular-tor-carrier-cartan.md)

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `fd3a7625f6e8d42d39992e5a14928e1118d73ebf847107e41823cee7a6c1af02` before date, link, and
record normalization.
