# Finite relative projective dimension of one fixed module is undecidable

Date: 2027-01-01T09:03:51+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Work over any field k. Each of the following **fixed algebras** A
has a fixed indecomposable right module X with the property below.

1. The hereditary three-arrow Kronecker algebra.
2. The commutative local algebra of dimension four with
   radical square zero and three loops.
3. The symmetric commutative local algebra of dimension five
   with basis 1,x₁,x₂,x₃,w and products xᵢxⱼ=δᵢⱼ w, with w
   annihilated by all the xᵢ and w²=0.

From a program p on empty input one can compute a **basic
generator-cogenerator** G over A for which the following are
equivalent.

* The program halts.
* The global dimension of End_A(G) is finite.
* X has a finite proper add G resolution.
* Every finite A-module has a finite proper add G resolution.

Here proper means exact after applying Hom_A(G,−). Thus
determining finiteness of the relative projective dimension of
this one X, with the generator-cogenerator as input, is
Σ⁰₁-complete. The same holds for finite global dimension of
the indicated endomorphism algebra. In the negative case finite proper resolution lengths are also
unbounded among the modules that have them. In case 1, X is even an
exceptional module. Its dimension vector is (8,3).

The input G can be given by integral matrices. The same
construction (including indecomposability assertions) works
simultaneously over every field. In cases 1 and 3 it has
exactly 40 summands, and in case 2 exactly 39. In all cases
End_A(G) is connected split basic of Loewy length at most
29. There is no computable bound on the finite values of
either of the dimensions in terms of the input size, even
in terms of dim G. In case 3 the algebra A itself has
representation dimension three.

The computational input to the proof is
[the 36-simple construction of /root](2027-01-01-090046-undecidability-on-thirty-six-simples-with-graded-cartan-inverse-of-degree-at-most-fifteen.md),
proved/agent, based on
[the stack and machine theorem of /root/singularity](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md).
We give the transfer in detail, including why the fixed
module detects the negative instances.

## The relative dimension

Put E=End_A(G). Composition is the multiplication, so
H=Hom_A(G,−) has values in right E-modules. For any finite
A-module Z,

    pd_{add G} Z = pd_E HZ,                                      (1)

where the left side uses proper resolutions. Indeed H identifies
add G with proj E and maps out of add G with maps between
the corresponding functors evaluated at G. A projective
resolution therefore lifts to a complex, exact by restriction
to the regular summand. In particular HZ projective implies
Z∈add G. If the right side of (1) is bounded by d on all Z,
then gl.dim E≤d+2 since second syzygies over E are H applied
to kernels between members of add G.

## Matrix data

Use the integral algebra B from the 36-simple construction for
p, and write g=gl.dim B. It has Loewy length at most ten and
is split basic. We will use

    pd_B DB = g                                                   (2)

on right modules, where D is the vector-space dual. For finite
g this follows by embedding arbitrary finite modules into sums
of DB and using the long exact sequence. For infinite g the
left little finitistic dimension is infinite by the same
construction. This implies id of the left regular module is
infinite, since a finite module of finite projective dimension
m has nonzero mth Ext into the regular module, by minimality
at the last nonzero projective. Dualizing gives (2).

Construct two endomorphisms C₂,C₃ of a space V with simultaneous
centralizer B acting on the left and with V finite free as
a left B-module. Here is an explicit version of the
[matrix pair](../../corner-global-dimension/notes/2027-01-01-090115-one-prescribed-indecomposable-can-force-arbitrarily-high-global-dimension.md#a-matrix-pair).
On B⊕B use all square-zero operators with just one upper
right block given by right multiplication by a basis element
of B, and the operator with just the identity in the lower
left block. Their centralizer is B acting diagonally on the
left. Call these operators L₁,…,Lₛ. Set

    V=(B⊕B)^{s+1},       C₁=1,
    C₂=forward shift,    C₃=diag(1,L₁,…,Lₛ).

The shift is zero on the last copy. A commuting matrix for
the shift is lower triangular with constant block diagonals.
For each strict lower diagonal its entry F satisfies F=LᵢF
by commutation with C₃ in the first column, so F=0.
The remaining common block commutes with all Lᵢ, as required.

## The three-arrow category

Use representations with arrows from source to sink. Write

    P = (k,k³),             arrows the coordinate inclusions,
    I = (k³,k),             arrows the projections,
    M = (V,V),              arrows C₁,C₂,C₃,
    X = (sl₃(k),k³),        arrows the three column maps.

Here sl₃ just denotes the vector space of trace-zero matrices.
We have End M=B and

    Hom(I,M)=Hom(M,P)=Hom(I,P)=0,
    Hom(P,M)=V,               Hom(M,I)=DV.

For example, the identity first arrow of M forces a map from
I into M to factor at the source through the first projection,
and the second arrow then forces its sink map to vanish.
The other assertions follow immediately by the coordinate
descriptions. Also End P=End I=k. Thus with T=P⊕I⊕M the
algebra Λ=End(T) in this category, ordered I,M,P, has form

              [ k   DV   k³ ]
    Λ   =     [ 0   B    V  ].
              [ 0   0    k  ]

In particular

    g ≤ gl.dim Λ ≤ max(g,1)+1,       Loewy(Λ) ≤ Loewy(B)+2.         (3)

Indeed the right projectives supported on M,P restrict to
B-projectives at M and give all resolutions for modules
supported on these two labels, giving the lower bound. For
the upper bound on these labels use that V is free on the
left. Induction from B is exact with projective values on
projectives, and the map from the induced restriction to any
module has kernel and cokernel supported at P, hence projective.
This gives max(g,1). The radical of the remaining projective
at I is supported on M,P. The Loewy estimate counts the two
possible strict block changes.

An endomorphism of X is multiplication on the left of its
matrix space by its sink endomorphism, which must preserve
the trace-zero subspace. Such matrices are scalars by the
trace pairing, in any characteristic. Its dimension vector
has Euler value 8²+3²−3·8·3=1, so it is exceptional by
the hereditary Euler formula. Further,

    Hom(I,X)=0,      Hom(M,X) ≅ (DV)² as right B-modules.           (4)

The first follows since a sink column c would require every
matrix c vᵀ to have trace zero. For the second write the
sink map with three rows d₁,d₂,d₃. The source map is forced,
with columns given by the sink map after C₁,C₂,C₃ respectively.
The only condition is d₁+d₂C₂+d₃C₃=0. The two free rows
give (4) equivariantly. Consequently

    pd_Λ Hom(T,X) ≥ g,                                           (5)

by (2) and restriction of projective resolutions on the
two labels M,P.

For case 1 take G=T⊕(0,k)⊕(k,0). The new labels are the
remaining projective and injective. There are no maps into
(0,k) or out of (k,0) from or to the old labels, since their
images of arrows generate the sink and their joint kernels
at the source vanish. The same facts hold for X. The full
endomorphism ring is thus triangular with two additional
scalar blocks at the ends. Such a block raises the global
dimension by at most one, by using the radical of the added
projective or passing to the opposite algebra. Bound (5)
holds with G too, since the H-module is still supported
only at M,P and the new projective label (0,k), whose
projective restricts to zero at M.

The module M has 36 distinct summands without multiplicities
since B is split basic. None are the four fixed summands,
as the first arrow is invertible on every summand of M.
This verifies the count in case 1.

## Passing to a commutative local algebra

For case 2 with radical J, let S be the simple. Write P,I,M,X
also for the modules obtained from the indicated diagrams by
using the source as the top, the sink as the radical and the
three arrows as actions of the three generators from top to
radical. Their socles are the radicals. For case 3 use the
same notation by inflation from A/J², with J the radical of
the five-dimensional algebra. Use

    G=S⊕T          in case 2,           G=A⊕S⊕T           in case 3.

Here P=A and I=DA in case 2. In case 3 A is symmetric by
extracting the w coefficient in the multiplication pairing,
and P=A/J², I=J. Thus both choices are generator-cogenerators.
Between any two of the diagram modules, dividing Hom by maps
through S gives just diagram Hom. Indeed the extra maps from
top to socle are arbitrary, and the two diagonal blocks of a
map are precisely a diagram morphism. The extra endomorphisms
form a square-zero ideal, so indecomposability and the summand
counts are preserved. In particular X remains indecomposable.

Let a be the label of S in E, and set E'=E/EaE. The multiplication

    Ea ⊗ₖ aE → EaE

is an isomorphism. In fact for any two modules the subspace
of maps factoring through S is the full space of maps from
the top of the first to the socle of the second. This proves
injectivity as well as surjectivity. Thus EaE is projective
on both sides and E' has projective dimension at most one
on each side. Moreover

    gl.dim E' ≤ gl.dim E ≤ gl.dim E'+2.                            (6)

For the lower bound, the quotient preserves all Ext between
E'-modules. Indeed the displayed ideal resolution gives
Tor_{>0}^E(N,E')=0 for every right E'-module N. Tensoring
a projective resolution with E' proves the Ext comparison.
For the upper bound the simples away from a are E'-modules
and have E-projective dimension at most gl.dim E'+1.
The radical of aE is killed by a because aEa=k. This gives
the remaining bound. Also Loewy(E)≤2 Loewy(E')+1, since
(EaE)(rad E)(EaE)=0.

In case 2 E'=Λ. In case 3 take f in E' for T, so fE'f=Λ.
Modulo maps through S,

    Hom(A,T)=Hom(P,T),        Hom(T,A)=Hom(T,I),
    End(A)=k ⊕ Hom(P,I).

Indeed maps from A to T factor through A/J², and those
from T to A land in J. The radical of End(A) modulo [S]
consists of multiplications by the three xᵢ modulo w.
They are precisely the maps A→P→I→A modulo [S].
A composite T→A→T factors through S, since J maps into
the socle of T. Thus the idempotent multiplication

    E'f ⊗_Λ fE' → E'fE'

is an isomorphism. In the only block needing verification
this is the representable identification
Hom(T,I)⊗_Λ Hom(P,T)=Hom(P,I). Both E'f on the right and
fE' on the left are projective over Λ by the same formulas.
The quotient by this ideal is k, of projective dimension
at most one over E' by the multiplication isomorphism.
Consequently

    gl.dim Λ ≤ gl.dim E' ≤ max(gl.dim Λ,2).

Indeed induction from Λ is exact and restriction preserves
projectives. For the upper bound compare any module with
its induced restriction. The kernel and cokernel are killed
at f, hence have projective dimension at most one. Also
Loewy(E')≤Loewy(Λ)+2. A nonzero radical product cannot pass
from f through A and back to f, and a radical endomorphism
at A factors through f. These observations and (3), (6)
give the asserted bound 29.

Finally in both local cases H X modulo maps through S is an
E'-module N with Nf=Hom(T,X) in diagram notation (take f=1
in case 2). Its kernel in H X is a sum of copies of H S, hence
projective. By (5), restriction and the Ext comparison,

    g ≤ pd_Λ Hom(T,X) ≤ pd_{E'} N ≤ pd_E N ≤ max(1,pd_E H X).       (7)

All connectedness assertions follow from the nonzero maps
out of P to each diagram summand in case 1, with the additional
simple (0,k) mapping to P, or from the maps to S in the
local cases. In case 3 the representation dimension is at
most three by the radical-quotient generator
A⊕(A/J²)⊕S, using the
[ADR bound](../../corner-global-dimension/notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md#families-attaining-the-bounds).
It is at least three since the algebra has infinite representation
type. For instance the diagrams with first arrow the identity
and second arrow a single nilpotent Jordan block give
indecomposables of unbounded size.

## The negative case has infinite relative finitistic dimension

In each case the right little finitistic dimension of E is
infinite on a nonhalting input. In case 1 induce from B at
the idempotent b of M. The left B-module bE is free, since
its nonzero blocks other than B are Hom(P,M) and Hom((0,k),M),
both copies of V. Thus induction is exact, preserves projectives
and preserves projective dimensions by full faithfulness and
adjunction on resolutions. For the two local cases first induce
the same way from B to Λ, then from Λ to E' by the exact
induction just proved. Finally inflate to E. These operations
preserve finiteness of projective dimension and never lower it.
The right little finitistic dimension of B is infinite by the
36-simple construction. Taking second syzygies over E gives
modules H Z of arbitrarily large finite projective dimension,
proving the assertion by (1).

## Effectivity

In the positive case (3), (6) and the bounds in the two
other comparisons give finite global dimension. In the
negative case (5), (7) give infinite relative dimension
already at X. This proves all equivalences by (1).
Computability uses only the integral multiplications and
linear maps above. For prime-field inputs finiteness of each
dimension is semidecidable by successive resolutions over
the prime field, which give the same test after extension
to the chosen field. In particular a finite-dimensional
prime-field algebra has separable semisimple quotient and
its radical and the minimality of its projective resolutions
are preserved. Thus the reduction gives Σ⁰₁-completeness.

A computable bound in terms of input size or dim G on
finite values in this construction would bound g on the
halting inputs by (5), (7). This would decide halting by
testing the simples of B through that degree.
