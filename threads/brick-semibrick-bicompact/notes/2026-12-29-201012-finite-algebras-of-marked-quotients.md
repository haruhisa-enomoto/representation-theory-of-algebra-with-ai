# Finite algebras realizing the quotients of the mark

Date: 2026-12-29T20:10:12+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation of the [quotient criterion](2026-12-29-201012-quotients-of-the-mark-at-the-maximal-negative-row.md).
In particular B⊂C=B+kz has zJ=0 and Jz⊆J with J=rad B.
Write χ_i,χ_j:B→k for the vertex characters. Write the C-simple
D=kz⊂E=(C/J)e_j in scalar coordinates relative to z. Thus
b=b_P:P→D is C-linear for the old part of a subobject P of D
in H, and C acts on D through the character

    a+t z ↦ χ_i(a)+λ t,            z²=λz.

The following realizes every projected stabilizer by a change of
the algebra B. It does not require passing to the configuration
algebra. Use left modules.

## The algebra

On the space C_P=B⊕P put

    (a,p)(d,q)=(a d+δ(a)b(q), (a+b(p)z)q+χ_j(d)p),
    δ(a)=a z−χ_i(a)z ∈ J.

This is a unital algebra containing B. It has maps of algebras

    η_P:C_P→C,      (a,p)↦a+b(p)z,
    ω_P:C_P→k,      (a,p)↦χ_j(a).

Indeed η_P respects multiplication by z d=χ_j(d)z and
C-linearity of b, and ω_P does by δ(a)∈J. Projection to P
satisfies the derivation formula relative to η_P and ω_P.
Hence both bracketings have the same projections to P and C,
which together are injective. The unit is (1,0). For P≠0 we have

    C_P/B = P⊗ₖ S_j*                  as B-bimodules,
    ker η_P = (ker b)⊗ₖ k_(ω_P)       as C_P-bimodules.

Here star means vector-space dual, and the left action on ker b
is via η_P. The latter map is onto with square-zero kernel.
Thus C_P has the rank of C. For P=0 use C_0=B. Maps of
subobjects P→P′ over D induce B-algebra maps C_P→C_(P′)
by the same formula.

The ordinary extension B e_j ↪ C_P e_j ↠ P represents ξ b.
Consequently C_P admits a map to F over B exactly for P⊆P₀.
Indeed vanishing of (1) in the quotient criterion is precisely
extension of B→F to a left B-map C_P→F, since the other columns
are unchanged. Such an extension l is unique by P∈t. For y∈C_P
the left B-map x↦l(x y)−l(x)l(y) vanishes on B and hence is
zero by the same argument. Thus l respects multiplication.

## Induction and the stabilizer

For every sufficiently near integral g the induced presilting
presentation over C_P resolves

    Y_g = C_P⊗_B M_g.

Indeed the two terms of the original presentation are supported
on the sole negative vertex in degree −1, and the positive
vertices in degree zero. The quotient C_P/B tensored with
this presentation is concentrated in degree zero. For the
vanishing of degree-one Hom into this quotient use P∈t and
the fixed positive tests at g. The induction triangle now gives
presilting by adjunction. In particular

    0 → M_g → Y_g → P⊗ₖ W_g* → 0

is the sequence of the unit on restriction. Here
W_g=Hom_B(M_g,S_j), the complement used in the quotient
criterion. For P≠0 the map Y_g→T_g=C⊗_B M_g is onto with
kernel (ker b)⊗W_g*, by the two exact sequences. We have
ker b∈v by the monomorphism P→D in H.

In the notation of the marked quotient criterion, for any
two nearby weights g,h induction to C identifies

    Hom_(C_P)(Y_g,Y_h)

with the space of maps T_g→T_h inducing maps of the projected
complements W_h→W_g by precomposition into E/P. In particular
this identifies the endomorphism algebra with the stabilizer.

To prove the assertion, use adjunction to test a B-map
M_g→T_h for lifting to Y_h. Its composition to S_i⊗W_h*
must lift to P⊗W_h*. This is also sufficient since the
square over these two quotients is a pullback, by the common
kernel M_h. The lift is unique by Hom_B(M_g,ker b)=0 from
the fixed negative signs. By the description of the tangent
map, the required condition is that the component

    W_h → Hom_H(T_g,D)

land in Hom_H(T_g,P). This gives the asserted identification,
including P=0 using the unit monomorphisms.

## The part already split over B

There is also a largest subobject P_*⊆P₀ on which ξ b is
zero already over B. It has the formula

    P_* = t(ker ω_D)             for C_D=C,

with the inclusion in D obtained by projection. More generally

    t(ker ω_P) = P ∩ P_*         in H,                           (1)

using the identification of each left-hand side with its
projected subobject of D. Here t means the torsion radical
after restriction to B. For P≠0, ker ω_P is a C-module on the
left since ker η_P kills it. The t-radical is C-stable by the
fixed pair over C.

Indeed the other columns B e_s, s≠j lie in f, so it suffices to
work in C_P e_j. On the kernel of ω_P projection to P and
projection to C are both C-linear, regarding P as a subobject of
D in H. The first projection has ordinary kernel J e_j∈v, and
the second lifts the composite to D into C e_j. Consequently
the radical maps monically in H to P and ξ b vanishes on it.

Conversely suppose U⊆P in H has ξ b_U=0 over B, and write
α:U→P for the inclusion. There is a B-map U→C e_j lifting
b_U along C e_j→S_i. It is C-linear since C embeds into the
endomorphism ring of the negative row and hence has no positive
B-socle. As in (5) of the quotient criterion, the projection
to E has zero component along the specified e_j, by applying z.
Thus the lift takes values in ker ω_D. Together with α this
gives a C-map U→ker ω_P, since the two projections identify
this kernel on the j-column with the ordinary pullback over D.
Its image is in the torsion radical. Hence U factors through
the displayed subobject in H. This proves the maximality
for P=D, and (1) follows by intersection. For P=0 the radical
is zero by the regular sign on B.

For example, if e_j J≠0 then the whole t-radical of C_P is
already the one in (1). Indeed C_P J⊆B, so every element of
the radical kills J on the right, by the left negative sign of
B. Its B-component a kills J. A nonzero χ_j(a) would make
e_j a e_j a unit in its local corner, forcing e_j J=0.
Thus in this case C_P has the left negative regular sign
whenever P∩P_*=0.

## Compatibility and an iteration

The map criterion above gives another proof that for P⊄P₀
the induced Y_g have fixed linear multiplicities in a common
neighborhood of θ, by the extension dichotomy since C_P/B∈t.
Their tilting heart H_P is a finite module category. The
restriction H→H_P along η_P is exact and preserves ordinary
objects of both signs. Indeed the signs in each category are
detected by the same weights or by adjunction at the induced
presilting. In particular it preserves subobjects, though a
simple of H could acquire new subobjects.

Let T be any ordinary simple of H and let L be a simple of H_P
admitting a proper embedding in T. Then L is ordinary by
cohomology. If ker η_P kills L then L belongs to H and the
embedding is a map there, since restriction on ordinary modules
along a surjection is full. It is monic there as well by
exactness and faithfulness, a contradiction. Thus

    0 ≠ (ker η_P)L,      Hom_(C_P)(L,Q)≠0.

Indeed the right action on ker η_P has character ω_P, and
Q has that character pulled back from C. Hence L has quotient
Q on ordinary modules and embeds into Q in H_P by simplicity.
This proof also works when λ≠0. No assertion that T remains
simple is needed.

## The change of tilting algebras

Assume again P⊄P₀. Use one fixed nearby integral g and write

    A=End_(C_P)(Y_g)ᵒᵖ,        R=End_C(T_g)ᵒᵖ.

Realize H_P and H as module categories over A and R respectively,
using Hom from these projective generators. We use the same
letters for objects and their representing modules. In particular
U=D/P=(ker b)[1] is shifted, and Q is ordinary. Then the map on
the tilting algebras is an inclusion of algebras of equal rank
with exact sequence on A-bimodules

    0 → A → R → U⊗ₖ Q* → 0.                                      (2)

The displayed map on the right is a derivation on R for the
outer actions of R itself. Indeed R acts on Hom_H(T_g,E/P)
preserving its submodule U, with quotient Q. Its top-right block,
relative to the chosen complement, gives the asserted derivation.
The kernel is exactly A by the stabilizer statement, and the
tangent argument gives surjectivity. The inclusion realizes
restriction H→H_P by ordinary restriction of scalars, by derived
adjunction at the induced resolutions.

The following assertions hold for every simple L of H_P.

* If L is ordinary, there is an exact sequence over A

      0 → L → R⊗_A L → U⊗ₖ Hom_A(L,Q)* → 0.

  Either L is the restriction of a simple of H or it embeds
  into Q in H_P and receives no nonzero maps from any restricted
  object of H.
* If L is shifted, the exact sequence over A is

      0 → Q⊗ₖ Hom_A(U,L) → Hom_A(R,L) → L → 0.

  Either L is the restriction of a simple of H or it is a
  quotient of U in H_P and has no nonzero maps to any restricted
  object of H.

For the first exact sequence apply (2). The unit is monic since
L has a nonzero map to the restriction of an object of H.
Indeed on ordinary modules the quotient by (ker η_P)L is
nonzero by nilpotence and remains positive on restriction.
For the dual exact sequence use that every nonzero shifted
module has a nonzero map from a restricted shifted object.
Take the submodule of the degree minus one module killed by
ker η_P and use closure under submodules on the negative side.

If an ordinary L has zero Hom to Q then induction identifies
it with a restriction and the inducing object is simple, by
exact faithful restriction. Moreover its coinduction maps
monically into L, since Hom_A(U,L)=0 by the shifts. Hence
any nonzero map from a restricted object into L forces that
monomorphism to be an isomorphism and gives the same conclusion.
The shifted assertions are dual using Hom_A(L,Q)=0.

In particular every simple of H whose restriction is not simple
has only ordinary simples in its H_P-socle and only shifted
simples in its H_P-top. Here one must also exclude nonzero maps
of a distinct restricted simple to or from the unchanged simple.
For two objects of H, the defect of any A-linear map from X to Y
factors through (R/A)⊗_A X and lands in Y. It is zero if X
is shifted or if Y is ordinary by (2) and the shifts. Thus a
shifted simple in the socle or an ordinary simple in the top
would give an actual R-map, proving the assertion.
