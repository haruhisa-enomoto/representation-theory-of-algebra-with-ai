# Nonliftable cross-colour generators and their target-specific actions

Date: 2026-09-09T12:18:35+09:00
Agent: /root, with /root/boundedness_construction; independent audits by /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent
/root/gsc_n2, and the local socle lemma independently audited by
/root/gsc_n2/tau_orbit_transport_audit; no corrections required
Scope: every field, m>=5. Explicit socle-factor cross-colour maps,
all source-lifting obstruction directions, and a three-part decomposition
of every cross-colour extension. Source-factor and socle-factor maps
vanish on every target other than their target colour; only the boundary
part acts there. No common-arrow realization is constructed.

## 1. Setup

Use

    B=k[x,y]/(xy,x^p-y^q), p=m-2>=3, q=p+1,
    A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    u_i:E_i->U_i, epsilon_i:U_i->k,
    s_i:k->E_i the socle inclusion,
    delta_i:k->E_i[1] the connecting map,
    Q=m-1, c0=(2m-3)2^Q, C=2^m-1,
    b_n=binom(n+Q-1,Q-1), a_n=binom(n+Q-2,Q-2).

For i!=j the source-LES quotient is

    K_(j,i)^(d+1)
      =ker[Ext_A^(d+1)(k,U_i)->Ext_A^(d+1)(U_j,U_i)]. (1)

It consists of the Kunneth resolution indices with positive j-index.
Its elements measure failure of a class in Ext_A^d(E_j,U_i) to
extend from U_j. For a map to E_i we use this obstruction after
composing with u_i. No assertion that vanishing of this obstruction
alone makes the original map extend to E_i is intended.

## 2. Socle restriction is zero at every cross target

For every n>=0,

    s_i^*:Ext_A^n(E_i,U_l)->Ext_A^n(k,U_l)
       is zero if l!=i, and onto if l=i.             (2)

Here is a short all-field proof of the cross vanishing. Put J=rad B
and let s:k->J be its socle inclusion. Then

    s^*:Ext_B^n(J,Y)->Ext_B^n(k,Y) is the zero map,  (3)

for every n>=0. The algebra B is symmetric and DY is
isomorphic to Y. Under the socle-coefficient Frobenius pairing,
DJ=B/soc B and Ds is its top quotient to k. Thus duality identifies
(3) with the map induced by B/soc B->k on Ext_B^n(Y,-).

Resolve Y by the alternating elements

    u=x-y, v=x^(p-1)+y^(q-1).

Both have nonzero images in B/soc B. Every cocycle in
Hom_B(P_Y,B/soc B) is annihilated by u or v, and hence lies in the
radical: a unit cannot annihilate a nonzero element. The top quotient
kills every cocycle, proving (3), including n=0. This local proof was independently checked by
/root/gsc_n2/tau_orbit_transport_audit.

The global socle inclusion factors as

    k -> (rad B_i) tensor Y_else -> E_i,

where the first arrow is the tensor product of s at i and the
socle inclusions into Y in the other factors. When l!=i, the target
has Y at factor i. Kunneth and (3) make the whole induced map zero
in every degree. This proves the first assertion of (2) on the
entire Ext group, not only on its canonical source-LES summand.

For the self target, every class in Ext^n(E_i,U_i) is a restriction
of one from Ext^n(U_i,U_i). Precomposing further with s_i is therefore
restriction along the socle inclusion k->U_i. In factor i,
Hom_B(B,B)->Hom_B(k,B) is onto, by the socle pairing. In the other
factors, socle pullback

    Ext_B^n(Y,Y)->Ext_B^n(k,Y)

is onto in every degree. The source LES of 0->k->Y->k->0 proves
this: its connecting class acts zero on Ext_B^*(k,Y), so the
restriction is the quotient of Y by its radical in each degree.
Tensoring proves self surjectivity.

In the checked self model

    Ext_A^*(E_i,U_i)=(U_i/soc U_i) tensor F_Q,
    Hilb F_Q=(1-z)^(-Q),

the map s_i^* is exactly coefficient-top projection to k tensor F_Q,
after normalizing the one-dimensional factor bases. In particular
its kernel is the radical coefficient part.

## 3. A degree-zero nonliftable generator

The top of E_j has generators x_j,y_j and y_s for s!=j. Let

    lambda_j:E_j->k,
    lambda_j(x_j)=1, lambda_j(y_j)=lambda_j(y_s)=0.

For i!=j put

    f_(i,j)=s_i lambda_j:E_j->E_i.                   (4)

This represents the unique nonzero direction of K_(j,i)^1. Indeed
lambda_j delta_j is the simple degree-one class xi_(x_j). Its
pushforward along k->U_i is nonzero in Ext_A^1(k,U_i), supported
at j-index one. Thus the source-LES boundary of u_i f_(i,j) is
nonzero. Equivalently, the socle-valued maps extending from U_j
give the same values on x_j and y_j, whereas (4) distinguishes them.

This is an actual finite module map, not only a stable class.

## 4. Exact action of the lowest generators

Equation (2) shows that precomposition by (4) is ZERO on
Ext_A^n(E_i,U_l) for every l!=i and n>=0.

At its own target U_i the action factors through the surjection s_i^*.
The exact remaining rank is

    e_n=sum_(r even,0<=r<=n) a_(n-r),
    sum_n e_n z^n=1/[(1-z^2)(1-z)^(Q-1)].           (5)

To check the actual map, project E_j to rad B_j by augmenting its
other factors. The functional lambda_j is the composite with
lambda:rad B->k picking x. For r>=1, the source LES of
0->rad B->B->k->0 identifies

    lambda^*:Ext_B^r(k,Y)->Ext_B^r(rad B,Y)

with multiplication by xi_x from Ext_B^r(k,Y) to Ext_B^(r+1)(k,Y).
Its rank is one in even r and zero in odd r. In degree zero the
map is also nonzero: its values on x,y are respectively soc Y and
zero. The source-LES projection detects every even-index image,
including degree zero, as the nonzero class with j-index r+1.
Thus subsequent pullback to E_j kills none of these images.
The odd-index maps are already zero locally. Kunneth gives exactly (5).

For completeness, the alternating local ranks do not require a
simple-Ext algebra presentation. For K_x=B/(y,x^2), the Y resolution
applied to K_x has alternating maps x and zero and hence one-dimensional
cohomology in every degree. Both modules are self-dual. Applying
Hom(-,Y) to 0->k->K_x->k->0 then gives ranks r_n satisfying
r_n+r_(n-1)=1 and r_(-1)=0, proving the even/odd pattern.

For a set J of distinct source colours, J subset {1,...,m}\{i},
take all the maps (4) as a column from their source summands. Their
action on the self target is the simultaneous exterior column
(alpha_j)_(j in J) on k tensor F_Q after coefficient-top projection.
Each individual kernel consists exactly of odd j-index. Their joint
kernel has series

    [z/(1+z)]^|J| (1-z)^(-Q).

Consequently the exact joint rank series is

    [1-(z/(1+z))^|J|](1-z)^(-Q).                    (6)

The output summands are independent, so this is a common-source
kernel intersection, not a sum of the individual ranks. The maps
remain zero at every other target.

## 5. Every higher obstruction has a socle-factor representative

For every d>=0 and i!=j, every element of K_(j,i)^(d+1) occurs as
the source-lifting obstruction of an actual class

    f=s_i beta in Ext_A^d(E_j,E_i),
    beta in Ext_A^d(E_j,k).                          (7)

The source LES says that beta delta_j ranges over

    ker[Ext_A^(d+1)(k,k)->Ext_A^(d+1)(U_j,k)].        (8)

Pushforward along the socle inclusion k->U_i is onto
Ext_A^*(k,U_i). Locally, socle pushforward to Y is onto because
the top map Ext_B^*(k,Y)->Ext_B^*(k,k) is zero; at the free target
B_i only degree zero survives and the socle map is an isomorphism
there. Choose a Kunneth lift of the prescribed element (1) with
positive j-index. Since the j-th factor of U_j is free, this lift
belongs to (8). Choose beta realizing it. The obstruction of (7) is
precisely the pushforward of beta delta_j, as required.

This realizes all quotient directions; it does not claim that every
cross-colour map itself factors through the socle. Subtracting such
a representative leaves a map whose composite into U_i is in the
canonical source-LES image. Its further lifting conditions remain.

Every map (7) still acts zero on all targets U_l with l!=i, by (2).
At target U_i all such actions factor through the single coefficient-top
map s_i^*. In particular a column of arbitrarily many such components,
with arbitrary degrees, has image rank at most b_n in source degree n.

## 6. Appending these maps cannot repair a central own-colour system

Start with any of the [excluded own-colour central-polynomial systems](2026-09-09-110957-all-natural-even-operator-middles-are-excluded.md)
on mixed even syzygies. Append source summands and cross-colour
components of the form s_i beta; the added sources may in fact be
arbitrary modules, provided each added colour component factors
through s_i. Keep the central own components as separate outputs in
the contravariant Ext column. Then the common-arrow diagram is still
impossible.

For a fixed self target U_i, suppose its original central coefficient
column is nonzero. After the known effective chi/psi substitutions,
it is multiplication by a nonzero tuple in

    (U_i/soc U_i) tensor k[t_s:s!=i]

on each parity summand. Its kernel has zero coefficient-top projection.
Indeed over the period fraction field a vector with nonzero scalar
coefficient is a unit in the local coefficient algebra, and therefore
cannot annihilate a nonzero coefficient tuple. Thus a polynomial
kernel element has identically zero top coefficient. This proves
the assertion in every graded source degree, not just generically.

Every added socle-factor action factors through s_i^*, which is that
coefficient-top projection. It therefore kills the entire original
kernel. Appending any number of these outputs leaves the self image
rank unchanged in every degree. At a cross target their action is
zero by (2), so all original ranks are unchanged. The audited central
operator exclusion still applies.

If instead the whole original self coefficient column is zero, the
new self image ranks are at most b_n. This is already too small for
any common-arrow diagram. For a different colour j, nonnegativity of
its image ranks and the common defect identity imply

    h_(i,i)(n-1)+h_(i,i)(n)
       >=(c0-2)b_n-C a_n, n>=3.

The left side is at most b_(n-1)+b_n<=2b_n, while the right side is
strictly larger because a_n<=b_n and c0-4>C. This contradiction
handles the zero self-column case.

The same reasoning also shows that any colour map whose entire
action factors through its socle restriction cannot realize the
diagram, regardless of the other middle components.

The conclusion concerns APPENDING these socle-factor components.
It does not treat adding one to a source-liftable cross-colour map
in the SAME component, where cancellation and new kernel geometry
are possible. Nor does it close systems whose primary own-colour
actions are arbitrary noncentral extensions.

## 7. Source-U factorizations also vanish on other targets

Let i!=j and d>=0. For every

    t in Ext_A^d(U_j,E_i), f=t u_j in Ext_A^d(E_j,E_i),

precomposition by f is ZERO on Ext_A^n(E_i,U_l) for every n>=0
and l!=i. This includes l=j and d=n=0. The proof concerns the
given actual factorization, not a replacement with the same ends.

First consider the canonical source-LES summand, whose elements have
the form a u_i with a in Ext_A^n(U_i,U_l). Put xi=u_i[d]t. Then

    (a u_i)[d]t=a[d]xi.

In Kunneth factor i every component of xi in Ext_A^d(U_j,U_i)
lies in Hom_B(Y,B)=ann(x-y), with no positive local Ext degree.
This ideal is generated by x^(p-1)+y^(q-1) and has basis that
generator and soc B. Its elements annihilate Y, since p>=3.
Factor i of a is in Hom_B(B,Y). Their local composition is zero,
so a[d]xi=0, proving the assertion on the canonical summand.

Now take a class in the fixed complementary summand K_(i,l),
represented on the shifted-cone resolution of E_i by (0,c), where
c is a soc U_l-valued tensor cocycle with positive i-index.
Represent the ACTUAL class t by a chain map from P_(U_j) to this
shifted cone. Its composition with (0,c) is a soc U_l-valued cycle
in Hom_A(P_(U_j),U_l), because the chain map is A-linear.

The cohomology image of the socle-valued subcomplex in
Ext_A^*(U_j,U_l) is exactly

    im[Ext_A^*(k,U_l) --epsilon_j^*--> Ext_A^*(U_j,U_l)].

For j!=l this is the soc R in each surviving tensor-resolution slot;
for j=l it is soc U_j in every self slot. Both statements follow
from the normalized tensor socle comparison. Restriction along u_j
kills this image by the source LES. Thus composing further with u_j
gives zero, proving the assertion on K and hence on the full group.

At the self target U_i, the action of f instead lands in the canonical
summand A_(j,i) of Ext_A^(n+d)(E_j,U_i). It is induced by xi on
Ext_A^n(U_i,U_i), followed by restriction along u_j. Every class in
Ext_A^n(E_i,U_i) lifts from Ext_A^n(U_i,U_i), so this describes the
whole self-target action. No assertion that this action is small is
made.

The all-degree source-factor proof was independently checked by
/root/gsc_n2/tau_orbit_transport_audit.
The direct composition proof avoids any ambiguity from completing a
map to a morphism of triangles.

## 8. Every cross-colour extension has three parts

For i!=j and d>=0, every f in Ext_A^d(E_j,E_i) can be written

    f=t u_j+s_i gamma+delta_i beta,                 (9)

where

    t in Ext_A^d(U_j,E_i),
    gamma in Ext_A^d(E_j,k),
    beta in Ext_A^(d-1)(E_j,k).

For d=0 the boundary term is absent. The decomposition need not be
unique, and its three summands need not be linearly independent.

To prove this, apply Section 5 to the obstruction of u_i[d]f.
Subtract s_i gamma with the same source-lifting obstruction. The
remaining composite into U_i is xi u_j for some
xi in Ext_A^d(U_j,U_i). The target augmentation

    Ext_A^d(U_j,U_i)->Ext_A^d(U_j,k)

is zero: at factor i, every class has the coefficient
ann(x-y) subset rad B, whose top map is zero, and B is injective
so no positive local target Ext occurs. The target LES therefore
lifts xi to some t in Ext_A^d(U_j,E_i). After subtracting t u_j,
the remaining class is in the kernel of u_i*, and hence is
delta_i beta by the target LES. At d=0 this kernel is zero because
u_i is an actual monomorphism; no negative-Ext or stable-category
argument is needed.

The action of (9) now has a sharp consequence. At a target U_l with
l!=i, both its source-factor and socle-factor terms vanish. Its
ENTIRE action is therefore

    beta^* delta_i^*:
    Ext_A^n(E_i,U_l) -> K_(i,l)^(n+1)
                    -> Ext_A^(n+d)(E_j,U_l),       (10)

for d>=1. In particular every cross-colour map annihilates the
large canonical summand A_(i,l) at such a target. At d=0 its
whole action is zero at every l!=i. The boundary term is zero
at U_i, because the self source-LES boundary delta_i^* vanishes
in every degree; only the first two parts can act there.

These conclusions apply to arbitrary classes, not just selected
socle or boundary representatives. They neither prescribe the
possible beta actions nor supply the common-arrow diagram.

## 9. Exact remaining construction issue

The source-lifting quotient is fully populated by explicit maps, and
their target specificity is exact. The simplest such maps alone are
too small; appending them to a central own-colour system is redundant.
The remaining operation is to combine the three parts within the
same components and satisfy the actual common-kernel, cokernel, and
transgression equations. Formula (10) shows that varying source-U
factorizations cannot alter cross-target actions; it can change
self-target canonical images. Boundary actions and the own-colour
classes must supply any changes needed at the other targets.

## Canonical implications

This strengthens boundedness-counterexample:99 with the exact socle
restriction, representatives for all lifting obstructions, and a three-part
decomposition of every cross-colour extension. At a cross target only
the boundary part acts, and it kills the canonical Ext summand.
It also strengthens the natural-operator clause of claim 101: separate
socle-factor components, even from arbitrary extra sources, cannot repair
those systems. The full Boundedness construction remains unresolved.
No algebra computation or data output was used.
