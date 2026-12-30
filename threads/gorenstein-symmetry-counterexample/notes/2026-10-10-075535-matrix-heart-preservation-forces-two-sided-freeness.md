# Matrix heart preservation forces two-sided freeness

Date: 2026-10-10T07:55:35+09:00
Agent: /root/adjoint_construction; recorded by /root.
Status: `proved/agent` for the constraints and freeness theorem;
the projected kernel question remains open. No independent audit,
large bimodule allocation, or new computation.

Let A=A25 over Q, B=thick(E,F,G), P=B^perp, and l⊣j⊣r. Fix a positive
integer d and an actual unital algebra homomorphism

    rho:A→M_d(A),     rho(e_i)=e_i I_d.                   (1)

Set N=A^d as a right A-module, with left action rho. Its ordinary tensor
functor T=N⊗_A− is exact. Assume

    T(B)⊆B.                                             (2)

Then N is also free of rank d as a LEFT A-module. In particular T sends
each projective Pi to Pi^d, and its actual right adjoint
R=Hom_A(N,−) is exact. This theorem does not assert that T is a direct sum
of automorphisms, that R preserves B, or that U=lTj is conservative.
For d=2 those are precisely additional questions, not consequences of
the scalar rigidity theorem.

## 1. Actual finite action equations

Put V=k^d. Use source matrices from
`results/gorenstein-symmetry-counterexample/liu-shen-phantom-seed-maps.md`
and the embedded paper-left matrices in its standalone verifier. Write

    rho(a_i)=sum_j a_j A_ji,
    rho(b_i)=sum_j b_j B_ji,     A_ji,B_ji∈End_k(V).       (3)

For every source relation sum_ji r_ji b_j a_i=0, the actual condition is

    sum_ji,lk r_ji b_l a_k (B_lj A_ki)=0 in A⊗End(V).    (4)

The order B_lj A_ki in(4) is essential. The coefficient matrices are not
assumed to commute. These equations use only the thirteen-dimensional
path quotient, not a full endomorphism algebra of N.

By the ordinary-heart theorem and the determinant-one dimension matrix
of E,F,G, condition(2) is equivalent to the three ordinary isomorphisms

    T(E)≅E^d, T(F)≅F^d, T(G)≅G^d.                       (5)

Indeed (1) multiplies every vertex dimension by d. Conversely (5) makes
the exact functor preserve the thick category B.

Explicitly, for each X=E,F,G, (5) asks for invertible vertex matrices
S_i^X such that

    S_2^X (a_i^X⊗I)= (sum_j a_j^X⊗A_ji) S_1^X,
    S_3^X (b_i^X⊗I)= (sum_j b_j^X⊗B_ji) S_2^X.          (6)

For d=2 the largest matrix in(6) is8×8. Equations(4),(6) are a finite,
source-faithful candidate interface; no solution beyond the stated
constraints is asserted here.

## 2. The a-arrow coefficients have an invertible triangular form

The source zeros a2(G)=a4(G)=0 force the a1,a3 coefficients of
rho(a2),rho(a4) to vanish. The source zero a3(E)=0, together with linear
independence of a1(E),a2(E),a4(E), forces rho(a3)=a3 H.
The additional zero a4(F)=0 now forces rho(a4)=a4 K.

Write the two remaining initial coefficients of rho(a1) as a1 C+a2 C',
and write rho(a2)=a2 C2+a4 F0. Since a1(F)=2a2(F), condition(6) gives

    C'=2(C2−C).

The rank of a4 on T(E) is2d, so K is invertible. Thus its kernel is
exactly the second source coordinate of E tensored with V. The source
a1 and a2 agree on ker a4, and (6) preserves this condition. On that
coordinate it says C+C'=C2, hence C2=C and C'=0.

Consequently the exact necessary shape is

    rho(a1)=a1 C+a3 D+a4 E0,
    rho(a2)=a2 C+a4 F0,
    rho(a3)=a3 H,
    rho(a4)=a4 K.                                       (7)

The combined a1,a3 map on G is an isomorphism from two copies of its
first vertex to its second. Applying (6) shows C and H invertible.
Thus C,H,K∈GL(V), while D,E0,F0 remain arbitrary at this stage.
The aggregate arrow operator alpha on span(a_i)⊗V has matrix

    [ C  0  0  0 ]
    [ 0  C  0  0 ]
    [ D  0  H  0 ]
    [ E0 F0 0  K ],                                     (8)

so alpha is invertible. All further relations and b-arrow constraints
still apply; (7) alone is not asserted sufficient for (1),(2).

## 3. G forces the b-arrow operator invertible

Let beta be the aggregate coefficient operator on span(b_j)⊗V.
Choose an isomorphism in(6) for G, and write its first vertex map as
L∈GL(V). Because a1(G)=-2(1,0)^t and a3(G)=-(0,1)^t, (7) forces
its second vertex map to be

    S_2 = [ C L       0  ]
          [ D L/2    H L ].                              (9)

Suppose beta(sum_j b_j⊗x_j)=0. By linear independence of the five
source b matrices on G, this means

    sum_j b_j^{T(G)}(v⊗x_j)=0  for v=(1,0),(0,1).

Conjugating with S_3 and S_2, the v=(0,1) equation becomes the equation
for the second columns of the original b_j matrices, with common
invertible coefficient L^-1 H^-1. Those second columns are

    2g1, g1, g2+g3, −g2−2g3, −2g4.

Hence

    x2=−2x1,       x3=x4=x5=0.                           (10)

For v=(1,0), the inverse of(9) has two common coefficient matrices,
with first component L^-1 C^-1. The second-column contribution cancels
by(10). The first columns of b1,b2 are g2 and g2+g3, so their remaining
combination is (−g2−2g3)⊗L^-1 C^-1x1. Thus x1=0. All x_j vanish.
Beta is injective and therefore invertible.

This argument retains the noncommuting coefficients in(9); it does not
use a scalar determinant or simultaneous diagonalization.

## 4. The actual projective images and ordinary adjoint

For each i there is the canonical left A-linear map

    Pi⊗V → T(Pi),     p⊗v ↦ rho(p)(e_i⊗v).             (11)

It is an isomorphism for P3 immediately, and for P2 by invertibility of
beta. For P1, its second-vertex map is alpha. Before imposing the seven
relations, its third-vertex map on span(b)⊗span(a)⊗V is the composition
of alpha on the a/coefficient positions followed by beta on the
b/coefficient positions. It is invertible. Equation(4) makes the
relation subspace R⊗V invariant. An invertible operator preserving this
finite-dimensional subspace maps it onto itself, so the quotient
operator on the thirteen-dimensional path space tensored with V is
also invertible. Thus (11) is an isomorphism for P1 as well.

We have proved T(Pi)≅Pi^d for every i, hence N=T(A)≅A^d as a left module.
Therefore R=Hom_A(N,−) is an actual ordinary exact functor, not merely
a bounded derived right adjoint. On the Grothendieck group both T and
R act by d times the identity; for R this follows from Euler adjunction.
Exactness then implies that both multiply the ordinary dimension vector
of every module by d. This does not prove R(B)⊆B.

## 5. The unresolved kernel test, without scalar shortcuts

Exactness gives a precise reduction:

    U X=0 iff T(H^h(jX))∈add(E,F,G) for every h.           (12)

If a single ordinary M satisfies T(M)∈add(E,F,G), the determinant-one
dimension matrix shows

    T(M)≅E^(da)⊕F^(db)⊕G^(dc),
    dim M=a dim E+b dim F+c dim G                         (13)

for nonnegative integers a,b,c. It does not imply M≅E^a⊕F^b⊕G^c.
Reflection of this ordinary additive category is the remaining concrete
question. A failure of reflection would still need to occur among the
cohomology of an actual nonzero X∈P to produce a killed phantom object.

For such a candidate, the bridge coefficient is F=D_k N and the compact
right adjoint is exactly rRj. The two evaluations

    N⊗_A^L DN→DA,        DN⊗_A^L N→DA

and the complete two-evaluation forward seed from claim67 remain
compulsory. Unlike an invertible d=1 twist, their isomorphism is not
asserted for d=2. No regular-dimension conclusion is drawn here.

Upper-triangular matrix actions extending scalar automorphism twists are
not a new positive mechanism: their corresponding bimodule filtrations
give the previously controlled same-type cases when the diagonal twists
are fixed. Conversely, (7) permits genuinely noncommuting coefficient
matrices; the current argument neither constructs such a solution of
all (4),(6) with a killed object nor proves simultaneous triangularity.
No broader matrix-section exclusion is claimed.

## Canonical implications

Claim69 now gives necessary two-sided-freeness constraints for every vertex-repeated matrix action preserving the exceptional block. The rank-two matrix equations and ordinary-heart reflection test are a concrete open interface. No killed phantom object or finite regular side is established.
