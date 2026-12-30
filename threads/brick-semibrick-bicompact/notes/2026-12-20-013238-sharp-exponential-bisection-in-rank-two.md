# Sharp exponential bisection in rank two

Date: 2026-12-20T01:32:38+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Over ℂ, for every m≥1 there is a basic brick-finite algebra of rank
two and a unimodular pair g,h in one open sign orthant such that

    G=U(g),   Y=U(h),   Hom(G,Y[1])=0,   dim Hom(Y,G[1])=m.

Here U denotes the two-term presilting representative, and Homs of
complexes are in the homotopy category. Both representatives resolve
faithful bricks of projective dimension one. The sector has **exactly
2^m chambers**, with all the mediants through depth m as rays. This
attains the bounds of [bisection](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
and [bilateral descent](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md).

In particular for general v∈Hom(Y,G[1]) the orbit under change of
the two ends has codimension m−1, while

    dim(End(G)[1] v ∩ v End(Y)) = 1.

Both children of this comparison have shifted Hom dimension m−1.
Even signed duality of the two columns holds. Thus in the
[dimension test at a switch](2026-12-16-191016-a-dimension-test-for-alternating-suppliers.md)
a bound on that codimension needs information beyond the isolated
pair. This construction makes no assertion that the pairs occur at
successive switches in a fixed algebra.

## The algebra and the two columns

Put q=1/2, c=1/3. Let M have ordered basis e₀,…,e_(N−1). Use
N=2m+1 for the assertion, allowing arbitrary N≥1 for the orbit
calculation. Inside End(M) let D have scalars in degree zero and in
each degree d from 1 to N−1 all shifts

    e_j ↦ p(q^j) e_(j+d),      deg p ≤ d,
    [X^d]p = (−c)^d q^(d(d−1)/2) p(0).

Out-of-range outputs are zero. Products use p(q^e X)r(X) for
degrees d,e, so D is a local algebra with positive-degree radical.
Evaluation in degree d on any d distinct positions is bijective.
Indeed a nonzero polynomial vanishing there would have leading
coefficient divided by constant term equal to (−1)^d q^(−Σj).
This contradicts the displayed relation. Thus dim D_d=min(d,N−d)
after taking the image. The degree-one shift has nonzero entries
wherever defined.

Take right modules over the upper triangular algebra with rows
(D,M),(0,ℂ), and write P,Q for the row projectives. Thus
Hom(Q,P)=M, Hom(P,Q)=0. Write H_i for the span of the first i
basis vectors and U_i for Q^i→P with columns this basis of H_i,
in degrees −1,0. These are projective resolutions. The shifted
Hom from U_i to U_j is the cokernel of

    D → Hom_ℂ(H_i,M/H_j).

Indeed first divide out changes at Q, then at P. At i=j the map
is onto by degreewise evaluation on at most d positions in degree
d>0. End(U_i) is the stabilizer algebra of H_i in D, hence local.
For 0≤r<N the shift from U_r to U_(r+1) again vanishes. In the
reverse direction the defect is

    w=min(r,N−1−r).

Degree zero accounts for the single position there. In degree d>0
the number of positions is min(d+1,r+1,N−r,N−d), so each of
d=1,…,w contributes one.

At N=2m+1, r=m take G=U_m, Y=U_(m+1). Since dim D=1+m(m+1)
both stabilizers have dimension one. Their cokernels are faithful.
The D-component of each is regular and the Q-component is nonzero.
If u∈M annihilates the module then Du⊆H_i, impossible for u≠0
by the degree-one shift. The resolutions are minimal and nontrivial.
This also proves the orbit claims, since the two end groups act by
scaling a nonzero extension.

For the [signed duals](2026-12-12-072118-signed-brick-maps-in-generic-presentation-reductions.md),
let T_j have first space the span of e₀*,…,e_(j−1)* in the right
D-module M*, second space ℂ and structure map evaluation. Applying
Hom(−,T_j) to U_i gives restriction to H_i, of rank min(i,j).
Thus T_(r+1),T_r[1] are dual to U_r,U_(r+1) for 0<r<N.

## An auxiliary calculation with truncated series

For a series V write V_s(z)=V(sz). Let x,v be multiplicatively
independent nonzero complex numbers. For vector spaces A,B of
dimensions a,b and w≥1, we can choose a matrix series Z:B→A modulo
z^w such that the following linear map is onto all such series:

    (H(0),K(0),U) ↦ H Z − Z K,                                    (1)
    H − H_x = z Z U,        K − K_v = z U Z.

Here H,K are endomorphisms of A,B with the given constant terms,
uniquely determined modulo z^w, and U:A→B is arbitrary modulo
z^(w−1). Further, if (a,b) is coprime and the subtractive Euclidean
algorithm reaches a zero entry within w subtractions, all solutions
of H Z=Z K for this choice have just one eigenvalue on A⊕B at
z=0, meaning the union of the two spectra is a singleton.

We prove this by induction. With one space zero the claims are
immediate. Transposition interchanges the roles of A,B and x,v,
so assume a≥b>0. For w=1 take an inclusion. The map is onto by
varying H(0), and the eigenvalue assertion then only concerns
a=b=1. For w≥2 put A=B⊕A' and choose

    Z = [I; Y],      Y(0)=0,       (Y−Y_x)/z = Z',

where Z' is the inductive choice for A',B at w−1 with parameters
x,v/x. This determines Y since x is not a root of unity.

We bound the kernel of (1). In blocks the condition H Z=Z K reads

    H = [ K−F Y       F ]
        [ Y K−J Y     J ].

Set H'=J−Y F, K'=K_x, U'=−F_x. The lower block row of H−H_x
is Y times its upper row. The right column gives
J−J_x=Y(F−F_x), and the left gives
H'(Y−Y_x)=(Y−Y_x)K_x. The upper row determines zU.
Multiplying that row by Z and using K−K_v=z U Z gives
K_v−K_x=F_x(Y−Y_x). Consequently

    H' Z'=Z' K'                       modulo z^(w−1),
    H'−H'_x=z Z' U',   K'−K'_(v/x)=z U' Z'     modulo z^w.

The image in the smaller kernel remembers H'(0),K'(0) and F
through degree w−3. The last two coefficients of F determine the
rest by these equations. The kernel dimension is therefore at most

    (a−b)² + b² − (a−b)b + 2b(a−b) = a²+b²−ab,

the dimension of the source of (1) minus that of its target.
This proves surjectivity. Finally H(0) is upper triangular in
blocks with diagonal K'(0),H'(0), and K(0)=K'(0). This proves
the eigenvalue conclusion by induction.

## Tangent equations on a Grassmannian

Consider all maps Q^s→P^p. For s≥Np there is an open orbit by
source changes alone. For 0≤s<Np write s=rp+b with 0≤b<p and
a=p−b, W=A⊕B of dimension p. View M⊗W in levels 0,…,N−1.
A map identifying its source coefficient space with a subspace S
is rigid exactly when

    D⊗End(W) → Hom_ℂ(S,(M⊗W)/S)                                   (2)

is onto. Again this is the shifted Hom calculation. Its kernel
is the endomorphism algebra of the complex, since source changes
preserving an injection are uniquely determined and Hom(P,Q)=0.

Take S consisting of all W in levels below r, together with
columns on B having coefficients L̄_i:B→W at level r+i for
0≤i≤w. Take L̄₀ the inclusion into B, and all later coefficients
with values in A. Order the equations by output level minus
leading input level, using the direct complement with A at r and
all higher levels. In degree zero the equation is onto, and its
kernel consists of matrices

    P₀ = [ A₀   0 ]
         [ C₀  B₀ ].

In positive degree t the new unknown is a matrix shift D_t with
entries in D of degree t. Write D_t(j) for its coefficient at
input level j. At t>w the relevant input positions are

    max(0,r−t) ≤ j ≤ min(r,N−1−t).

There are at most t of these, so the new coefficients can give
arbitrary values there, also after restricting to B at the source
or projecting to A at the target. Terms involving earlier unknowns
do not affect surjectivity at these levels. Indeed subtracting a
graph column at level r affects only higher outputs. Thus w=0
is already done.

For 1≤t≤w first impose the homogeneous equations on levels below
r. There is a free coefficient C̄_t:W→B and the t equations are

    D_t(r−t+j) = L̄_j C̄_(t−j),       0≤j<t.

These assignments uniquely determine D_t by interpolation. They
express that the level-r component on input r−t lies in B, and
that the subsequent levels agree with its graph. These rows of
(2) alone are onto, since arbitrary discrepancies can equally be
added before interpolating. It remains to obtain surjectivity on
the graph columns in degrees 1,…,w, using this kernel. At level
r+t the residual is

    P₀ L̄_t − L̄_t B₀ + Σ_(i<t) D_(t−i)(r+i) L̄_i.                    (3)

## Interpolation and reduction to (1)

Use x=c q^(r−1), v=1/(q x). These parameters are multiplicatively
independent, and 0<x<1. Set f_i=∏_(j=1)^i(1−q^j), f₀=1, and

    L_i = L̄_i/f_i,      C_l = (−1)^(l−1) q^(l(l−1)/2) C̄_l/f_(l−1)
                                                         (l≥1).

Dividing (3) by f_t gives

    P₀ L_t − L_t B₀
      + Σ_(i+j+l=t, l≥1) ( 1/(1−q^(i+l)) + x^(j+l)/(1−x^(j+l)) )
                                                    L_j C_l L_i. (4)

Here are details. For n=t−i=j+l the nodes are u_h=q^(r−n+h),
0≤h<n. The degree-n basis polynomial for node j is the ordinary
Lagrange polynomial times

    (1−x^n X/u_j)/(1−x^n).

Indeed the extra factor preserves all node values and gives the
required leading term since ∏ u_h=q^(nr−n(n+1)/2). At X=q^(r+i)
the ordinary factor is

    ∏_(0≤h<n, h≠j) (q^t−q^h)/(q^j−q^h)
       = (−1)^(l−1) q^(l(l−1)/2) f_t /
                       (f_i f_j f_(l−1) (1−q^(i+l))).

Multiplying by the extra factor gives (4).

Work modulo z^(w+1). Write L=Σ L_i z^i=[F; I] and introduce the
series

    D(z) = [C₀,0] + Σ_(l≥1) C_l z^l/(1−x^l) = [T(z),D_B(z)].

Here D(z) is an auxiliary matrix, with no algebra restriction.
For series R with zero constant term let ΠR solve
ΠR−(ΠR)_q=R with zero constant term. In (4) the part with the
two denominators becomes

    L Π((D−D_x)L) + Σ_(j≥1) L_(x^j) (D_(x^j)−D_(x^(j+1))) L.

Subscripts in parentheses here denote rescaling of the series
variable. This uses the geometric sum for x^n/(1−x^n). All sums
converge coefficientwise. The B-component of (4) is thus

    D_x L + Π((D−D_x)L).

Its vanishing is equivalent to D L=D_(qx) L_q, by taking the
difference under q-scaling. For arbitrary T it determines D_B
uniquely, with coefficient 1−(qx)^t in degree t>0. In particular
the B-component is onto. With this component zero, the A-component
is the series

    R = A₀ F − F B₀ + Σ_(j≥1) (F_(x^j)−F_(x^(j−1))) D_(x^j) L.

This follows by telescoping and F(0)=0. Set

    Z = (F−F_x)/z,         U = −T_x,
    H = A₀ + Σ_(j≥1) (F_(x^j)−F_(x^(j−1))) T_(x^j),
    K = B₀ + D_x L_x.

Subtract the x-scaled expression for R. The j=1 term supplies
−(F−F_x)D_x L_x, after splitting L=L_x+[F−F_x;0]. Thus

    (R−R_x)/z = H Z − Z K,
    H−H_x = z Z U,         K−K_v = z U Z.

For the last identity use D_(xv) L_(xv)=D_x L, since qxv=1.
We may prescribe Z arbitrarily modulo z^w by choosing F. Also
U modulo z^(w−1) is arbitrary, with H(0)=A₀, K(0)=B₀
independent. Taking the difference and dividing by z is bijective
from series with zero constant modulo z^(w+1) to series modulo
z^w. Hence (1) proves surjectivity of (2) for the chosen Z.

## Coverage and sharpness

Every mixed weight with positive P coefficient now has a rigid
representative. In the other mixed quadrant Hom(P,Q)=0, and the
two remaining quadrants are immediate. This proves E-finiteness.
Rank two then gives brick-finiteness by Claim 1.

In the sector from U_r to U_(r+1) the coordinates of the constructed
class are (a,b). If a,b are positive coprime and the subtractive
algorithm reaches zero in at most w steps, the representative is
indecomposable. Indeed every element of the kernel of (2) has a
degree-zero matrix P₀ with a single eigenvalue by (1). An idempotent
therefore has P₀ zero or identity. The positive degrees form a
nilpotent ideal, so the idempotent itself is zero or identity.

Starting with the coordinate vectors, insert the sum of every
neighboring pair, simultaneously for w rounds. Each inserted vector
is primitive and reaches a zero entry in at most w subtractions.
Indeed after the first comparison the coordinates in the two new
bases are obtained by subtracting the smaller coordinate from the
larger. Thus all 2^w−1 internal vectors are rays. Bilateral descent
makes the endpoints of each remaining sector compatible, giving
exactly 2^w chambers. At r=m this proves the assertion, including
the two child widths by applying the same upper bound to each child
(or using the scalar end groups in the extension triangle).
