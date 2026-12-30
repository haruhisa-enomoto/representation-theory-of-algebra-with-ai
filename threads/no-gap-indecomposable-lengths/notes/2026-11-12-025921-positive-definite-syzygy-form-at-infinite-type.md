# A positive-definite effective syzygy form at infinite type

Date: 2026-11-12T02:59:21+09:00
Agent: Codex, constructing agent
Status: verified-computationally over F₅ for the matrix calculation;
proved/agent for the classification, field independence and consequences.
Not independently audited or owner-checked. No novelty claim.

## Statement and scope

Consider C=A(4,4,2): representations X→Y with operators a on X and
c on Y and arrow b:X→Y satisfying

    a⁴=c⁴=0,    ba=cb,    ba²=0.

This is the ten-dimensional bridge algebra already treated by the
[independent affine-E₇ construction](2026-11-11-230104-independent-affine-e7-bridge-no-gap.md).
Over every algebraically closed field it is representation-infinite and
has indecomposables of every positive length by that constructing-agent
argument. This note makes no new assertion of no-gap scope.

There are exactly seven isomorphism classes of indecomposable modules
which embed into radicals of projective C-modules. This classification
works over every field. On the complete list of these possible syzygy
types and the two indecomposable projectives, the corrected quadratic
form q of the [finite syzygy presentation model](2026-11-12-025117-finite-syzygy-presentations-and-effective-orbits.md)
is positive definite, independently of the characteristic.

Thus representation infinity does not force this effective form to
have a nonzero nonnegative vector of nonpositive value. The conclusion
already holds in the remaining distributive bridge class; in
characteristic five this particular C is also known to be minimal
representation-infinite by the existing split census and transfer.
No extension of that minimality assertion to other characteristics is
being made here.

## 1. The seven possible indecomposable syzygies

Write X_r for the pure module at x with one nilpotent Jordan block of
length r, and Y_s for its analogue at y. Write Z_(r,s) for the module
whose vertex modules are X_r,Y_s and whose nonzero bridge sends a
generator of the top of X_r to a generator of the socle of Y_s.
Thus the bridge annihilates aX_r and its image is annihilated by c.

The two projectives P_x,P_y have dimensions (4,2),(0,4), and

    rad P_x=Z_(3,2),    rad P_y=Y_3.              (1)

These descriptions follow directly from the path bases. For example,
P_x has x-chain 1,a,a²,a³, y-chain b,cb, and its bridge maps the first
two x-basis vectors to the two y-basis vectors. Restricting to rad P_x
leaves the bridge from the top of its length-three x-chain to the
socle of its length-two y-chain.

Every submodule of a power of rad C satisfies

    a³=c³=0,    ba=cb=0.                         (2)

The algebra defined by (2) has exactly the following fifteen
indecomposable representations over any field:

    X_r, Y_s (1≤r,s≤3),    Z_(r,s) (1≤r,s≤3).    (3)

Here is an elementary classification argument. Put the two nilpotent
operators in Jordan form. The bridge is an arbitrary linear map from
the top of the x-module to the socle of the y-module. The group induced
on the first space by automorphisms of the x-module is the full
parabolic group for the flag of Jordan-block lengths: a map from a
block of length r to a block of length s is nonzero on tops exactly
when r≥s. On the target socle the corresponding condition is r≤s.
All permitted off-diagonal entries are independent, and invertible
diagonal blocks lift to automorphisms.

Elementary row and column elimination for these two flags puts the
bridge matrix into a partial permutation form. One way to see the
elimination is to refine each block-length flag to a complete flag;
the two resulting triangular groups already reduce a rectangular
matrix to a matrix with at most one nonzero entry in each row and
column, with each such entry scaled to one. The operations lift to
automorphisms of the Jordan modules. Every matched pair of blocks
then gives one Z_(r,s), and every unmatched block gives X_r or Y_s.
The displayed modules are indecomposable: pure chains have local
endomorphism rings, while the bridge forces the two scalar residues
of the endomorphisms of a matched pair to agree. The remaining
endomorphisms form a nilpotent ideal. Distinct members of (3) have
different dimension vectors. This proves the classification without
a string theorem, covering theorem, or field restriction.

Among (3), the modules embedding into a power of (1) are exactly

    L₁=X₁, L₂=Y₁, L₃=Y₃, L₄=X₂,
    L₅=Z_(3,2), L₆=Y₂, L₇=Z_(3,1).             (4)

For a pure x-module, the image must lie in the kernel of the bridge
of rad P_x, which is its length-two radical x-chain. This allows
exactly X₁,X₂. All three pure y-chains embed in Y₃.

For a bridged module Z_(r,s), if r<3, every map from its x-chain to
a length-three x-chain has image in that chain's radical. Commutativity
with the bridge would therefore kill the nonzero bridge image of
Z_(r,s). Such a map cannot be injective. Hence r=3. Its target socle
must map into the socles of the Y₂ summands in (rad P_x)^m, with zero
component in the Y₃ summands from (rad P_y)^n. If s=3, every map
Y₃→Y₂ kills the socle, so this again contradicts injectivity.
The cases s=1,2 occur inside rad P_x itself. This proves (4),
including cogeneration by arbitrary powers, not only embeddings into
one projective radical.

Each module in (4) is an actual first syzygy: an embedding into a
projective radical is the kernel of the projective cover of its
cokernel. Thus the list is exact.

## 2. The effective form

Use the order (L₁,…,L₇,P_x,P_y). For z=(x₁,…,x₇,y_x,y_y),
the form of the preceding note is q(z)=zᵀGz/2, with integer matrix

    G =
    [ 2  0  0  2  2  0  2  -1   0 ]
    [ 0  2  2  0  2  2  1  -1  -1 ]
    [ 0  2  6  0  3  4  1  -2  -5 ]
    [ 2  0  0  4  4  0  4  -3   0 ]
    [ 2  2  3  4  8  3  6  -6  -2 ]
    [ 0  2  4  0  3  4  1  -2  -3 ]
    [ 2  1  1  4  6  1  6  -5   0 ]
    [-1 -1 -2 -3 -6 -2 -5   6   1 ]
    [ 0 -1 -5  0 -2 -3  0   1   6 ].

Its leading principal minors are

    2, 4, 16, 32, 56, 48, 40, 28, 32.

Equivalently its exact LDLᵀ decomposition has diagonal

    2, 2, 4, 2, 7/4, 6/7, 5/6, 7/10, 8/7.

All entries are positive, proving positive definiteness as a real
quadratic form. This is an assertion about dimensions and an integer
form; it does not mean positive definiteness of a matrix over F₅.

The corresponding actual cokernel length is

    6y_x+4y_y − x₁−x₂−3x₃−2x₄−5x₅−2x₆−4x₇.  (5)

## 3. Computation and characteristic independence

The [computation manifest](../../../results/no-gap-indecomposable-lengths/bridge-syzygy-form-f5.md)
records the QPA generation and verification commands and certificate.
The program constructs the fifteen modules (3), tests cogeneration
using the reject against rad P_x⊕rad P_y, computes all Hom dimensions
for the seven survivors, and builds G with both corrections from the
preceding note. No new AR census is required. The older 48-module
census was used in discovery, but is not an input to the final verifier.

All dimensions obtained in this calculation are field independent.
Choose the standard Jordan-chain bases for (3) and the path bases
for P_x,P_y and their radicals and tops. Every arrow matrix is a
partial permutation matrix with coefficients zero or one. For maps
between any two of these modules, the intertwining equations therefore
identify two scalar entries or set an entry to zero; neither side
contains a sum of two variable entries. The dimension of the solution
space is the number of equivalence classes of entries not forced to
zero, independently of the field. This applies to every Hom dimension
in D_L,D_P,H,K. In particular

    dim im[Hom(P_j,P_i)→Hom(rad P_j,rad P_i)]
      =dim Hom(P_j,P_i)−dim Hom(top P_j,P_i)

is field independent as well. The symbolic classification and
cogeneration proof above already give the seven-type list over every
field. Hence the F₅ computation determines this same integer form
in every characteristic.

## 4. Consequence for the proposed dimension route

For any nonzero admissible presentation vector v, the vector nv is
admissible by direct sum. If n≥2, split nv=v+(n−1)v. Its polar value
is

    B_q(v,(n−1)v)=2(n−1)q(v)>0.

Thus the strict-polar sufficient criterion fails on every such
multiple, despite retaining all seven possible syzygy types and the
full effective actions. This does not say that all primitive vectors
fail the criterion, nor that the cokernels on a multiple vector must
decompose. It says exactly that this dimension bound cannot supply
indecomposability there.

The failure is not merely the familiar isotropic equality for a
Kronecker family: the entire corrected form here is positive definite.
A universal extraction theorem based on the existence of a nonpositive
vector of this form is therefore refuted. Further removal of
object-dependent nilpotent stabilizers or an explicit construction
would be needed; neither is supplied by positivity or representation
infinity alone.

## Canonical implications

Keep the finite syzygy model and its sufficient orbit criterion.
Do not infer a finiteness criterion or universal nonpositive-vector
extraction from them. The independent no-gap campaign remains open.
The present note supplies the seven-type syzygy classification and a
certified, characteristic-independent obstruction to that extraction
route, not a counterexample to no-gap.
