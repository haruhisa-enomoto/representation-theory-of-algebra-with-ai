# Bounded fibers, exact coupled modules, and the finite exceptional-diagram tail

Date: 2026-10-27 14:28:10 JST
Agent: /root/dg_realization, with contributions attributed below; promoted by /root.

Constructing provenance: `/root/canonical_engineering` supplies the JS
fiber's graded cross-Ext calculation, its exceptional comparison maps,
and the strict square resolution and native module construction.
`/root/dg_realization` constructs the coefficient equations, the triangle
and square module recipes, and the high-tail comparison below. `/root`
supplies the isotypic minimal-Hom bound, requests the finite-diagram
extension, and contributes the relative Euler/gradability argument.
All new proofs are `proved/agent`, without independent audit or owner
checking. Native results have their separately recorded finite scope.

The outcome is an actual four-shift module over a 96-dimensional
commutative ring, together with an exact obstruction:

    dim Ext_R^n(M,M)=448 for every n≥6.

More generally, finite diagrams using only the two exceptional
first-extension classes cannot remove the positive tail. This is a
construction-level boundary, not an ARC resolution.

## 1. The fiber and coefficient inputs

Let G be the 12-dimensional JS Gorenstein algebra, with parameter alpha
of infinite multiplicative order, and let

    D(a)=[[x1,a*x3],[x4,x2]],
    U_s=coker D(alpha^s).

Normalize U_s to Hilbert function (2,8,2). The source complete resolution
has the parameter multiplied by alpha at each step. Thus Omega U_s is
U_(s+1), with its internal grading increased by one.

The parameter-uniform calculation in
[the bounded-fiber calculation](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md) gives, for n≥1, the cross-Ext dimensions

    internal −n:    [t=s+n],
    internal 1−n:   8+[t=s+n−1]+[t=s+n+2],
    internal 2−n:   [t=s+n+1],

for Ext_G^n(U_s,U_t). Ordinary Hom instead has dimensions

    [s=t], 12+[t=s+2], 4 in internal degrees 0,1,2.

In particular the U_s are absolutely indecomposable and pairwise
nonisomorphic. Their positive self-Ext has dimension nine in degree one
and eight thereafter; its internal degree is always 1−n. Their ordinary
End has dimensions (1,12,4) in degrees (0,1,2).

There are explicit exceptional classes

    A_s:U_s→U_(s+1)[1], internal degree −1,
    B_s:U_s→U_(s+2)[1], internal degree +1.

The A comparison maps are identities. The B comparison maps are
H=diag(x2*x5,0), with

    D(c)H=H D(d)=diag(x1*x2*x5,0)

for all c,d. The resulting Yoneda identities include

    B_(s+1) A_s = A_(s+2) B_s,   B_(s+2) B_s=0.

Strings of A classes are nonzero stable identities. These inputs retain
the other constructing agent's provenance; they are not recomputed here.

Use a separate coefficient parameter beta≠0 and put

    B=k[v,x,y,z]/(v²,z²,xy,vx+beta*xz,vy+yz,vx+y²,vy−x²).

Its basis is 1,v,x,y,z,p=vx,q=vy,r=vz, and m_B³=0. The remaining
products are

    x²=q, y²=−p, xz=−beta^(-1)p, yz=−q.

Set R=G tensor_k B. This is Frobenius over B. Every B-free R-module
therefore has automatic positive regular-target Ext vanishing. The
construction below can be taken over Q with alpha=beta=2.

## 2. Exact action equations over B

For a G-module V with action rho0, an action on B tensor V has the form

    rho=rho0+v*a_v+x*a_x+y*a_y+z*a_z+p*a_p+q*a_q+r*a_r,

where the a's are normalized bar 1-cochains on G with coefficients in
End_k(V). Let d be the ordinary bar differential and juxtaposition the
cochain cup product. The necessary and sufficient equations are

    d a_v=d a_x=d a_y=d a_z=0,

    d a_p = −(a_v a_x+a_x a_v−a_y²
                         −beta^(-1)(a_x a_z+a_z a_x)),
    d a_q = −(a_v a_y+a_y a_v+a_x²−a_y a_z−a_z a_y),
    d a_r = −(a_v a_z+a_z a_v).                         (1)

These are all the equations: every product involving three positive
coefficient factors vanishes. Thus the corresponding three expressions
in Ext_G²(V,V) are precisely the obstructions, and a choice of their
bar-cochain primitives constructs an exact ordinary module, not merely
an infinitesimal object.

For V=U_s^m all positive Yoneda products are zero by internal degrees.
Consequently every quadruple of first-order classes integrates over B;
choosing linear sections of the bar boundary map gives polynomial
quadratic corrections. This is a concrete family with 36m² first-order
parameters and underlying B-rank 12m. It does not cancel self-Ext.
The stronger isotypic obstruction for arbitrary split coefficient rings
is proved separately in [the bounded-fiber calculation](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md).

A useful general explanation for failure over m_B³=0 is the following.
Suppose End_G(U)/rad=k, the End radical annihilates positive self-Ext,
and all products between positive self-Ext classes vanish. On the minimal
B-free Hom complex, the linear coefficient differential is the graded
commutator with the first-order classes. It is zero out of every positive
Ext degree. For a fiber U^m, the linear part out of degree zero factors
through M_m(k), and its rank is at most m²−1 because the identity is
killed. If e=dim m_B/m_B² and q=dim Ext_G¹(U,U), this gives

    dim Ext_R¹(M,M) ≥ (e*q−1)m²+1.                       (2)

Indeed the entire m_B times degree-one term is cycles, while boundaries
modulo m_B² have rank at most m²−1. Its first radical layer has dimension
e*q*m². This is root's minimal-Hom argument; the stronger graded result
for this particular U is retained in the other note.

## 3. An exact three-shift module and its weight circuit

Take V=U0 direct_sum U1 direct_sum U2. Choose normalized bar cocycles
a0,a1 for A0,A1 and b0 for B0. On B tensor V define the G action to
have diagonal blocks rho_(U_i) and the following lower blocks:

    (1,0): v*a0,   (2,1): v*a1,   (2,0): x*b0.           (3)

This is already an exact action. The only composable pair of nonzero
off-diagonal blocks is a1*a0, and its coefficient v² vanishes. All mixed
products involving b0 have incompatible endpoints. Thus no quadratic
correction is needed. Its B-rank is 36 and its length over k is 288.

This module is not rigid in any characteristic. Here is an explicit
formal-isomorphism obstruction. Scale G's homogeneous degree d by t^d,
and conjugate the fiber by its known grading to restore its original
action. A first-order coefficient class of internal degree j is then
multiplied by t^(-j). Therefore the two A classes in (3) are multiplied
by t, and the B class by t^(-1).

Any isomorphism between the original and scaled modules, reduced modulo
m_B, lies in Aut_G(V). The radical of End_G(V) has strictly positive
internal degrees and its semisimple quotient is k³. Write its diagonal
scalars as lambda0,lambda1,lambda2. Positive-degree radical terms cannot
alter the weight-minus-one A components. Nor can they alter the
weight-plus-one B component, since every cross Ext¹ has internal weight
at most one. Comparing the coefficient-v and coefficient-x extension
classes consequently requires, up to reversing all ratios together,

    lambda1/lambda0=t,
    lambda2/lambda1=t,
    lambda2/lambda0=t^(-1).

This implies t³=1. Set t=1+s over k[[s]], where that identity is false
in every characteristic, including characteristic three.

If Ext_R¹ of (3) were zero, this given formal scaling deformation would
be trivial. One proves this directly by induction: after trivializing
through s^(n−1), its next coefficient is an R-action 1-cocycle; vanishing
of Ext¹ makes it a coboundary, allowing the next basis change. The
compatible changes converge s-adically. Because the B action is fixed,
these corrections are B-linear. The resulting formal isomorphism would
satisfy the three impossible equations above. This proves nonrigidity.
Over characteristic different from three, the same contradiction is
already detected by differentiating the three equations at t=1.

## 4. A nonfactor square: an actual 384-dimensional module

The next construction uses V=U0 direct_sum U1 direct_sum U2 direct_sum U3.
Its first-order blocks are

    (1,0): v*a0,       (2,0): x*b0,
    (3,1): beta^(-1)x*b1,   (3,2): z*a2.                 (4)

The two paths from 0 to 3 have quadratic defect

    beta^(-1)*p*(b1 a0−a2 b0).

Its Yoneda class is zero by the exceptional comparison identity. Choose
a bar 1-cochain h of internal degree zero with

    d h=beta^(-1)*(a2 b0−b1 a0),

and insert p*h in block (3,0). Equations (1) now hold exactly. The
different A coefficients v,z mean this is not the evident tensor product
with one common scalar Koszul cone. Its square has consistent internal
weights; the three-shift circuit obstruction does not apply.

The other constructing agent supplied a still more explicit realization,
avoiding the bar-cochain solve altogether. In homological degree n take
a free R-module of rank eight, with four rank-two blocks. Put D_n equal
to the matrix with diagonal blocks

    D(alpha^(s+n−1)),  s=0,1,2,3,

and off-diagonal blocks

    (1,0): (-1)^n v I2,   (2,0): (-1)^n x H,
    (3,1): (-1)^n beta^(-1)x H,
    (3,2): (-1)^n z I2.                                (5)

All other blocks are zero. The linear terms in D_(n−1)D_n cancel by
the identity and H comparison maps. Its sole quadratic block is

    −(beta^(-1)vx+xz)H=0.

Thus (5) is a doubly infinite complex. Filtering by powers of m_B
has exact associated graded complexes, namely copies of the source's
complete G-resolutions. This finite filtration proves exactness. The
same argument for its R-dual proves total acyclicity.

Let M=coker D1. Reduction modulo m_B gives V. The nonnegative part of
(5) is also a B-free resolution; its reduction modulo m_B is exact in
positive degrees. Hence Tor_i^B(M,k)=0 for i>0 and M is B-free, of
rank 48. Its length is 384, while dim R=96. It is nonprojective because
its G fiber is not free.

Native QPA over Q, alpha=beta=2, confirms ring type three, module
dimension 384, top eight, socle 24, radical layers (8,64,160,128,24),
and B-freeness of rank 48. [That calculation and its replay certificate](../../../results/commutative-auslander-reiten/js-four-shift-square.md)
belong to `/root/canonical_engineering`; no native Ext¹ result is used
in the argument below.

## 5. The general finite exceptional-diagram theorem

Let B now be any finite-dimensional split commutative local k-algebra
with m_B³=0, and keep R=G tensor B. Suppose M is B-free with fiber

    V=direct_sum_s U_s^(r_s),

where finitely many multiplicities are nonzero. Put

    D=max{s:r_s≠0}−min{s:r_s≠0}.

Assume that the first-order deformation class of M, in
Ext_G¹(V,V) tensor m_B/m_B², uses only the exceptional A and B
components, of internal degrees −1 and +1. Arbitrary second-order
classes are allowed. Then there is a nonzero bounded minimal complex
P_B of finite free B-modules, supported on that finite index interval,
such that

    dim Ext_R^n(M,M)
      =8*sum_p dim H^p End_B(P_B) >0,     n≥D+3.          (6)

In particular no finite such diagram supplies self-orthogonality. The
ring is the unchanged tensor product in this statement; an arbitrary
coupled deformation of G over B is not included.

### The A coefficients form a bounded scalar complex

After a B-linear change of basis, the first-order action cochains can
be chosen homogeneous representatives of the specified A and B classes.
Write ell_s for the matrix of B-linear coefficients of the A arrows
from index s to s+1, with the multiplicity spaces included. The
internal-degree-minus-two part of the quadratic module obstruction is
the consecutive product ell_(s+1) ell_s times the nonzero two-A stable
identity. Since that component of cross Ext² is one-dimensional, the
obstruction equation implies

    ell_(s+1) ell_s=0 in B.

Choose homogeneous primitives for the remaining quadratic obstruction.
They have even internal degrees −2,0,2. The actual quadratic correction
differs from these primitives by cocycles and coboundaries. Remove the
coboundaries by a second-order basis change. Its weight-minus-one
classes are again precisely the A arrows; include their m_B²
coefficients in ell_s. They do not change the displayed product, because
m_B³=0. The other possible quadratic classes have weights zero and one.

The free modules B^(r_s) and differentials ell_s define P_B. Its terms
are nonzero somewhere, its interval is finite, and all its differential
entries lie in m_B. Thus it is minimal and not contractible.

### Homological transfer sees only this scalar complex in high degrees

The relative G bar resolution is an R-free resolution because M is
B-free. Its Hom complex is, as a graded B-module, the fiber bar Hom
complex tensored with B. Choose a contraction of the fiber complex
onto E=Ext_G(V,V) preserving internal degree. Such a contraction is
obtained by choosing complements separately in each internal degree.

Write its perturbed differential as d0+Delta1+Delta2, where the latter
subscripts denote coefficient order. Homological perturbation terminates
after order two because m_B³=0. With the convention
d0*h+h*d0=1−i*p, the transferred minimal differential is

    p*Delta1*i + p*Delta2*i − p*Delta1*h*Delta1*i.        (7)

Every cochain space is finite in a fixed cohomological degree, and the
coefficient filtration is finite; no infinite series convergence is
being assumed.

For n≥D+2, the cross-Ext formula says that all of E^n is concentrated
in internal degree 1−n, with eight dimensions for each ordered pair of
individual summands. A differential to E^(n+1) must therefore have
internal degree −1.

The first-order B-arrow contributions have internal degree +1 and
cannot contribute. Products of two first-order perturbations in (7)
have internal degree −2,0,2 and cannot contribute. The chosen quadratic
primitives have those same even degrees. Of the arbitrary additional
quadratic classes, only their A components can contribute. These were
already incorporated in ell_s.

Consequently the transferred differential in every degree n≥D+2 is
exactly the one for the A-only construction determined by P_B. Taking
cohomology gives agreement in degrees n≥D+3, so that the incoming and
outgoing maps both lie in this range. This also explains precisely why
arbitrary quadratic classes do not invalidate the statement.

### The A-only construction has a nonzero constant tail

Choose the complete G-projective resolution P_U of one U_s. Because
the A comparison maps are identities, the A-only complete resolution
is the total complex P_B tensor_k P_U, with the appropriate shifts.
It is totally acyclic over R, and its cycles are B-free. Its dg
endomorphism complex is

    End_B(P_B) tensor_k End_G(P_U).                      (8)

This is an actual identification of the matrix Hom complexes: P_B is
bounded with finite free terms, and B is finite-dimensional. Thus the
finite direct sums over its indices commute with the products occurring
in complete-resolution Hom complexes. The differential is the usual
tensor sum of the two endomorphism differentials.

Künneth over k gives

    H^n(8)=direct_sum_p H^p End_B(P_B)
                         tensor TateExt_G^(n−p)(U_s,U_s).

The first factor is supported in degrees −D through D. For n≥D+2,
every second factor has positive degree at least two and dimension eight.
This proves the equality in (6), using the preceding comparison.

Finally the identity of P_B gives a nonzero class in H^0 End_B(P_B).
If it were nullhomotopic, reduction modulo m_B would contract a nonzero
zero-differential complex, which is impossible. The right side of (6)
is therefore strictly positive.

## 6. Exact tail of the constructed square

For (4)–(5), its A-only scalar complex is

    P_B=K_B(v) direct_sum K_B(z)[2],

up to reversing or shifting the common cohomological convention. These
changes do not affect the total cohomology dimension of its End complex.
The forced bar quadratic correction has internal degree zero; the
strict resolution introduces no extra quadratic A class.

The multiplication table shows

    ann(v)=vB,  ann(z)=zB,  dim vB=dim zB=4,
    B/(v,z) has dimension3,
    ann(v) intersect ann(z)=span(vx,vy,vz), dimension3.

Each self-Hom complex of K(v) or K(z) has cohomology dimensions
(4,8,4) in its three consecutive degrees, total 16. Each cross-Hom
complex is the two-element Koszul complex on v,z, up to shift. Its
endpoint homology dimensions are three and three, and Euler gives
middle dimension six. Its total homology dimension is therefore 12.
It follows that

    sum_p dim H^p End_B(P_B)=16+16+12+12=56.

The index spread is D=3. Formula (6) proves the exact statement

    dim Ext_R^n(M,M)=8*56=448 for every n≥6.              (9)

This is a symbolic all-degree argument, not an extrapolation from the
native first few Ext groups. In particular the construction is a genuine
changed module with exact all-order action, but cannot be an ARC witness.

## 7. A relative Euler filter for fixed tensor families

The following auxiliary argument is due jointly to root and the current
constructing agent. Give R=G tensor B the G grading and put B in degree
zero. Suppose a B-free module M is G-graded and its fiber has a graded
decomposition

    V=direct_sum_j U_(s_j)(d_j).

Use the shift convention H_V=H_U*S(t), S(t)=sum_j t^(d_j). If all
positive self-Ext over R vanish, then

    H_End_R(M)(t)
      =length(B)*H_V(t^(-1))*H_V(t)/H_G(t^(-1)).         (10)

The convergence condition matters here because R_0=B need not be a
field. A minimal graded R-free resolution reduces modulo m_B to the
minimal graded G-resolution of V: exactness follows from B-freeness
of M and every syzygy, and minimality survives reduction. Its generator
degrees are n+d_j in homological degree n. They tend to infinity.
Thus the two Euler sums used to derive (10) are finite coefficientwise,
both for the resolution and for its Hom into M. Finally H_M=length(B)H_V
and H_R=length(B)H_G, giving the displayed formula. No Euler identity
for arbitrary modules over an algebra with nonsemisimple degree-zero
part is being asserted.

Here

    H_G=(1+t)(1+4t+t²),  H_U=2(1+4t+t²).

Polynomial divisibility in (10) therefore requires S(−1)=0. In
particular an odd total number of summands is impossible. The square
has a compatible choice S=2+t+t^(-1), which passes this necessary
condition; the tail theorem is needed to exclude it.

For use on a hypothetical rigid ungraded output, the existing
Amiot–Oppermann gradability input permits extension to an algebraic
closure and a G grading. A graded Krull–Schmidt decomposition of the
fiber then has the stated form. The relevant elementary uniqueness is
as follows: two gradings on an ordinary indecomposable U_s differ by a
shift. Decompose an ungraded isomorphism and its inverse into homogeneous
pieces. The identity is a sum of degree-zero composites; locality of
End(U_s) forces one composite to be a unit, hence one homogeneous piece
is an isomorphism. For the direct sum, primitive idempotents may be
chosen in degree zero: the induced torus action on its semisimple End
algebra preserves its matrix blocks and has a full set of invariant
primitive idempotents; these lift through the nilpotent homogeneous
radical. This supplies the graded decomposition used above.

The gradability theorem is the already checked literature input in
[the graded-twist note](2026-10-27-101830-graded-twist-transport.md) and
[the graded Euler note](2026-10-27-111719-graded-euler-bounds.md), from Amiot–Oppermann,
arXiv:1010.1129v1, local source lines 478–497. It is not independently
audited here.

## Remaining construction datum

The finite exceptional-diagram theorem identifies a specific missing
interaction. One must introduce the ordinary internal-degree-zero
first-extension classes, or change the ring multiplication. A product
of an A direction of internal degree −1 with an ordinary direction of
degree zero has degree −1, exactly the degree needed to affect the high
Ext tail through the quadratic term in (7). The parity argument no
longer excludes that coupling. The eight-dimensional middle-weight
groups and their all-degree comparison maps are therefore substantive
data for a next engineering stage, not interchangeable with another
finite arrangement of the two exceptional arrows.

One concrete next test is a finite grid whose vertical arrows are A
classes and whose horizontal arrows are middle-weight classes C of
internal degree zero. Assign equal fiber grading shifts along each
horizontal edge, and shifts differing by one along each vertical edge.
This satisfies the grading compatibility that obstructed the triangle.
The mixed AC/CA obstruction and a chosen nullhomotopy have internal
degree minus one. Their contribution to the last two terms of (7) can
therefore act on the eight-dimensional high-Ext groups. The discriminating
calculation is whether these mixed terms can make the resulting B-linear
tail differential acyclic, while satisfying all three coefficient
equations (1). A scalar-cone identification is no longer forced by the
weight argument. This is root's proposed next construction interface;
neither the required mixed comparison maps nor an acyclic tail have
been constructed here.

No cancellation action using those additional directions is constructed
in this note. The native square artifacts retain the other constructing
agent's provenance.

## Canonical implications

Every finite exceptional A/B diagram over a split coefficient algebra
with cube-zero radical has the nonzero tail (6); making such a diagram
larger does not remove the obstruction. The explicit square has tail
448 in every degree at least six. The relative Euler filter also excludes
an odd number of mixed U_s fiber summands from any self-orthogonal B-free
lift over a fixed tensor ring. These construction-level conclusions do
not settle commutative Artinian ARC.
