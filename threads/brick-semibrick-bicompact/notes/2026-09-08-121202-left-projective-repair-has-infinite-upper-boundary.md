# The left projective repair has an infinite upper boundary

Date: 2026-09-08T12:12:02+09:00
Agent: codex
Status: proved/agent

## Result

For the algebra A and brick B of Claim 101, let C have dimension
(1,3,0), with its three maps from vertex 1 the basis inclusions into
k^3. The compact torsion class T(B,C) has an affine twenty-parameter
semibrick of upper-cover labels of dimension (10,7,2). Thus it is not
cocompact, although B and C are Hom-orthogonal bricks with open orbits
and C is rigid. The statement holds over every algebraically closed
field, without a characteristic restriction.

This closes the repair supported on the first two vertices. It is not
a consequence obtained by dualizing the previous T(B,J) calculation:
duality interchanges torsion and torsion-free generation. The proof
below verifies the needed upper labels directly.

## Algebra, controllers, and the perpendicular

Use left representations with composition-of-maps products. The arrows
are e_1,x_1,y_1:1 -> 2 and e_2,x_2,y_2:2 -> 3, with relations

    x_2 e_1=e_2 x_1,       y_2 e_1=e_2 y_1,
    x_2 x_1=0,             y_2 y_1=0.

The five length-two basis paths are

    p_r=e_2 e_1,   p_s=x_2 e_1,   p_t=y_2 e_1,
    p_u=x_2 y_1,   p_v=y_2 x_1.

The brick B has dimension (1,1,1), e_1=e_2=1 and other maps zero.
It is open as proved in
[the original construction](2026-09-08-112049-open-brick-with-infinite-extension-category.md).
The module C=P_1/rad^2(P_1) has the stated dimension and projective
resolution

    0 -> P_3^5 -> P_1 -> C -> 0.                            (1)

Its source space generates it, so End(C)=k. The invertible-three-columns
chart of rep_A(1,3,0) is its orbit. Applying Hom(-,C) to (1) gives
Ext^1(C,C)=0.

A map B -> C vanishes because x_1,y_1 of C have no common kernel.
A map C -> B vanishes because its vertex-3 component is zero, and the
e_2 and then e_1 equations force its other components to be zero.
Thus {B,C} is a semibrick. Write T=T(B,C) and F=T^perp.

For any X, the same projective descriptions show that X belongs to F
if and only if both maps

    a_X=(x_1,y_1):X_1 -> X_2^2,
    b_X=(p_r,p_s,p_t,p_u,p_v):X_1 -> X_3^5                  (2)

are injective. For a_X this uses the resolution of B from Claim 101;
for b_X it uses (1).

## The twenty-parameter family

Put V=k^2, Z=k, with coordinate functionals p,q:V -> k. Set

    N_1=V^5,       N_2=V^3 direct-sum Z,       N_3=V.

Write (r,s,t,u,v) for coordinates of N_1. The outgoing maps e_2,x_2,y_2
are the projections onto the three V factors, and all kill Z. Choose

    ell_e(r,s,t,u,v)=alpha(u)+beta(v),
    ell_x(r,s,t,u,v)=p(r)+a(s)+b(t)+c(u)+d(v),
    ell_y(r,s,t,u,v)=q(r)+a'(s)+b'(t)+c'(u)+d'(v),

where the ten displayed Greek or Latin coefficients are arbitrary
linear forms on V. Define

    e_1(r,s,t,u,v)=(r,s,t; ell_e(r,s,t,u,v)),
    x_1(r,s,t,u,v)=(s,0,v; ell_x(r,s,t,u,v)),
    y_1(r,s,t,u,v)=(t,u,0; ell_y(r,s,t,u,v)).                 (3)

These are twenty scalar parameters. Denote their tuple by theta and
the resulting representation by N_theta. The extra Z coordinates
are killed by every outgoing map, so all relations hold.

The map b_N is the identity V^5 -> V^5 in these coordinates. The
map a_N identifies V^5 with ker(x_2) direct-sum ker(y_2) in N_2^2:
its kernel first forces s=t=u=v=0, and then p(r)=q(r)=0, so r=0.
Both spaces have dimension ten. Hence N_theta belongs to F. Applying
Hom(-,N_theta) to (1) and to

    0 -> P_3^2 -> P_2^2 -> P_1 -> B -> 0

also gives

    Ext^1_A(C,N_theta)=Ext^1_A(B,N_theta)=0.                 (4)

## Every nonzero map to F is monic

Let f:N_theta -> X with X in F and let h=f_3:V -> X_3. Path
compatibility and injectivity of b_X give

    ker f_1=(ker h)^5.                                     (5)

If h=0, then f_1=0. The incoming images in (3) span N_2: e_1 on
the r,s,t coordinates spans V^3 with zero Z coordinate, and x_1 on
r spans Z. Therefore f_2=0 too, and f=0.

Suppose now that h is nonzero but has a kernel line L. Equation (5)
puts the r-coordinate copy of L in ker f_1. The corresponding images
under x_1 and y_1 are p(L) and q(L) in Z. At least one is nonzero,
so f_2 kills Z. For every r in V, both x_1(r,0,0,0,0) and
y_1(r,0,0,0,0) now have zero image under f_2. Injectivity of a_X
forces f_1(r,0,0,0,0)=0. Applying p_r=e_2 e_1 forces h(r)=0 for
every r, a contradiction. Thus a nonzero f has h injective.

Equation (5) then makes f_1 injective. The outgoing arrow equations
put ker f_2 inside Z. A nonzero such kernel would be all of Z and
give the same contradiction just used. Hence f_2 is injective as well.
This proves the assertion.

For any embedding N_theta -> X in F, equation (4) and the long exact
Hom sequences show that its cokernel again lies in F. Every proper
quotient of N_theta lies in T: otherwise composition with its nonzero
torsion-free quotient would contradict the monomorphism assertion.
These are exactly the torsion-free-almost-torsion conditions for an
upper-cover label (Claims 2 and 4).

## Parameters give distinct Hom-orthogonal bricks

Consider any morphism f:N_theta -> N_psi and put h=f_3. Since b_N
is the identity on five copies of V, f_1=h^5. The outgoing equations
give the block form

    f_2=(h^3 on V^3; eta on V^3 and g on Z)

for a linear form eta:V^3 -> k and scalar g. On the r-coordinate,
the x_1,y_1 equations give p h=g p and q h=g q. Thus h=g identity.
The e_1 equation on r,s,t now forces eta=0, because ell_e vanishes
there in every member of the family. Finally all three incoming
equations give g theta=g psi.

It follows that End_A(N_theta)=k and that Hom_A(N_theta,N_psi)=0
when theta!=psi. Since an algebraically closed field is infinite, the
family is an infinite semibrick of upper labels. A cocompact torsion
class has only finitely many upper canonical labels, so T(B,C) is
not cocompact.

## Canonical implications

Claim 101 now closes three natural finite lower semibricks containing
the open brick with infinite homogeneous extension category: adjoining
S_2, the rigid J supported on vertices 2,3, or the rigid C supported
on vertices 1,2. Their upper families have dimensions (4,3,1),
(10,8,3), and (10,7,2), respectively.

This does not prove that B can never be a canonical label of a
bicompact class. More general finite semibricks containing B have
not been excluded. All verifications above are direct proofs; no
computation or data files were produced.
