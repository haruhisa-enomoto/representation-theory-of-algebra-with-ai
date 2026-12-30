# A socle lift as a subspace problem on a single extension

Date: 2026-12-20T09:00:06+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Context: 2026-12-20-085221-large-labels-at-a-least-dimensional-family-of-quotients.md. We use the same relation object E_z
and its image over R, but no lower bound on ranks is needed here.
Prior work: the general Grassmannian and one-point extension
translation appears already in 2026-11-11-124311 Theorem 3,
with the square-zero derivation in 2026-11-27-050519-dynkin*.
Here the point is the explicit derived identification of that
coefficient with the same two-extension used in the ordinary
brick reconstruction of 2026-11-18-124844. The last self-Ext
assertions for L use the special socle endpoints.

Use finite left modules over a basic finite-dimensional algebra R
over an algebraically closed field. Let kz be a one-dimensional
two-sided ideal in the radical with z=e_v z e_u, u≠v. Write
A=R/kz. Fix a two-term silting D over A whose torsion class
contains S_u and whose torsion-free class contains S_v. Write
Δ for End(D) oppositely, so the forward heart is Δ-mod, with
Hom(D,−) understood. The category add D of summands of finite
powers identifies with the projectives of Δ. Put

    O=S_u,    I=S_v[1],    E=[rad R e_u → A e_u]

in the forward heart. Degrees of this complex are −1,0, and the
map is the natural one. Its cohomology gives the sequence

    0 → I → E → O → 0.                                          (1)

For P∈add D write O(P)=Hom(P,O), etc., in the derived category
over A, equivalently by projective evaluation over Δ.

## Statement

Take a minimal complex P in add D, and fix lifts of its two
projective terms by the corresponding R-projectives. The choices
of a differential lifting P are an affine space identified with
the splittings

    s_P : O(P) → E(P)

of the projection in (1). In particular each lift determines a
point of the open set of complements to I(P) in
Gr(dim O(P), E(P)).

A map in the homotopy category between reduced complexes lifts
to a map between the two chosen lifts exactly when the map on E
takes the chosen complement to the chosen complement, meaning
inclusion. All Hom spaces are contravariant in P. Moreover for
any lift P' there is an exact sequence

    End_K(P) → Homₖ(O(P),I(P)) → Hom_K(P',P'[1]) → 0,            (2)

where K is the homotopy category over the indicated algebra.
The first map is the off-diagonal entry on E(P) from the chosen
complement to I(P). Thus a lift is presilting exactly when its
point has open Aut(P)-orbit in the Grassmannian.

For the one-point extension

    Λ = [ Δ   E ]
        [ 0   k ]

write P_* for the projective at the new vertex. Regard the old
projectives as projectives over Λ. The same test is presilting
for the presentation

    P → P_*^w,        w=dim O(P),

given by a basis of the complement. The open-set condition is
precisely invertibility of evaluation at the cyclic Λ-brick
L=(O,k,E→O). In particular these classes lie in the hyperplane
pairing to zero with L. The distinguished brick also satisfies
Ext¹_Λ(L,L)=Ext²_Λ(L,L)=0.

## The splitting and the tangent map

The projective signs at u,v in P are respectively degree zero
and degree −1 if present. This follows either by the silting
orthant or by evaluation against S_u and S_v in the torsion pair.
On evaluating (1) at P one gets a short exact sequence. Indeed
Hom(P,I[1])=0 and Hom(P,O[−1])=0. One may identify O(P) and I(P)
with the linear duals of the respective multiplicity spaces in the
two degrees, by minimality.

Over R the projection E→S_u splits via the roof

    S_u ← [rad R e_u → R e_u] → E.

Use this fixed splitting to send each map P'→S_u to a map P'→E.
This last space is E(P) by termwise adjunction. Thus one gets
the required splitting on evaluation. Explicitly lift the degree
zero component of the given map to a map h:P'⁰→R e_u. In degree
−1 the map into rad R e_u is h d', where d' is the lifted
differential. The degree zero map into A e_u is the reduction
of h. This chain map gives exactly the splitting above. Changing
d' by a matrix with entries in kz changes only the degree −1
component, by the corresponding map into S_v=kz. Its matrix is
contraction of the z coefficients by the chosen functional in
O(P). Varying d' therefore varies the splitting freely and
bijectively by Homₖ(O(P),I(P)).

For reduced P,Q and a chain map a:P→Q, lift its components
arbitrarily. The error d'_Q a⁻−a⁰ d'_P has entries in kz.
Component changes over kz cannot change this error since the
differentials are radical. It is exactly the discrepancy between
the two splittings after applying E(a) and O(a), up to sign.
Indeed lift a map Q'→S_u in degree zero by h as above and use
h a⁰ for the other lift. The difference in degree −1 then is
h(d'_Q a⁻−a⁰ d'_P). The map I(P)→E(P) is injective, so vanishing
of the discrepancy for all h means zero error. This proves the
lifting assertion, also for homotopy classes by the same formula.

The degree-one Hom of P' in K is the space of matrices between
its two terms modulo the tangent map d' b⁻−b⁰ d'. Over A this
quotient is zero by presilting. Hence it is generated by matrices
over kz. A tangent matrix over kz has (b⁻,b⁰) reducing to an
endomorphism of P, and the preceding computation gives exactly
(2). The orbit statement follows by taking the tangent action
on splittings. The stabilizer is smooth as the units preserving
a fixed subspace, open in a vector subspace of End_K(P).

## The one-point extension

By construction Hom_Λ(P,P_*)=E(P), and End_Λ(P_*)=k. The
tangent space to full-rank w-tuples of maps, modulo the change
of basis GL_w, is the Grassmannian tangent space. The remaining
action is Aut(P). Thus its orbit being open is the vanishing
of the degree-one Hom for the displayed presentation, equivalently
presilting. Evaluation at L composes each coordinate map to E
with E→O, proving the asserted open-set criterion.

There is a projective presentation with possibly nonprojective
kernel, 0→I→P_*→L→0. Since L is generated by its one-dimensional
new coordinate its endomorphisms are scalars. The first two
self-extension groups vanish by Hom_Δ(I,O)=Ext¹_Δ(I,O)=0.
These equalities hold in the forward heart over A since in its
derived ambient category the two groups are Hom(S_v[1],S_u)
and Hom(S_v,S_u) respectively. Extensions from modules supported
on old vertices are computed over Δ by their ordinary Δ-projective
resolutions, also projective over Λ. This proves the last claim.
