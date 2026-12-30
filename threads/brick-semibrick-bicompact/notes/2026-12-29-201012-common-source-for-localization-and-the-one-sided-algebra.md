# A common source for the finite localization and the one-sided subalgebra in F

Date: 2026-12-29T20:10:12+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner review. No independent audit.

Use the notation of the [one-sided algebra at a positive ray](2026-12-29-184821-the-action-of-the-one-sided-algebra-at-a-positive-ray.md)
in the minimum model. Thus B⊂F, σ:P₁→P₀ is an indecomposable
presilting resolution of G, R=τG, W is the semistable category,
and D denotes k-duality. Put

    Γ=End_B G,     M=Ext¹_B(G,B)=DR,    Z=ker(G→F⊗_B G).
    A/B=the right Fac M-radical of F/B,      L=B_σ.

Take the original late ray over B, so M is nonzero. Here Γ acts by composition on G and Z, and on the right of M by
precomposition. We have A⊗_B G=Y=G/Z, with A⊗_Bσ a resolution.
Let n=rank B, d=rank A−n. The one-sided result gives rank n−1 for
W and for its subcategory W_A of objects admitting A. Every W-simple
admits A. We use F⊗σ monic, with no surjectivity assumed.

There is a finite algebra E with maps under B

    L ← E ↠ A,            E/B ≅ M⊗_Γ Z                         (1)

and the displayed isomorphism is one of B-bimodules. Write
I=ker(E→A), J=ker(E→L). Then

* E⊗_Bσ is a presilting resolution of Y with precisely the
  A-action pulled back to E. Its semistable category is all W,
  and its universal localization is L.
* E has rank n+d and I⊆rad E. As a right E-module I is the
  restriction of a right L-module, so IJ=0. The image of I in
  L is a right ideal contained in rad L.
* With H=im(E→L), one has

      L/H ≅ M⊗_Γ Y,           A/im(J→A) ≅ H/im(I→L).

  The canonical quotient of L corresponding to W_A is
  L / L im(I→L). In particular this ideal is in the radical.

These assertions do not identify A with a subalgebra of L.

## Construction

Use the [one-inverse presentation](2026-12-07-045610-a-linear-presentation-of-a-presilting-localization.md)
with the following change. For old projectives X,X′ allow a formal
symbol f r h only for h:X→P₀ whose composite X→G takes values in Z,
and f:P₁→X′ arbitrary. Thus the base vector space is Hom(X,X′)
plus the tensor of the two indicated spaces over the algebra of
chain endomorphisms of σ. The admissible h form a module since Z
is preserved by Γ. Impose exactly the two relations

    s σ r h = s h,          f r σ t = f t.

Use the original composition formula. For the intervening map h f′
write h f′=σ a+b σ by presilting, and set

    (f r h)(f′ r h′) = (f a) r h′ + f r (b h′).

The only extra point is that b preserves the allowed vectors.
For c∈P₀ mapping into Z write 1⊗c=(F⊗σ) v. Then

    1⊗b c = (F⊗h f′)v − (F⊗σ)(F⊗a)v

is in im(F⊗σ), since this holds on every value of h. Thus b c is
allowed. The verification of well-definedness and associativity in
the one-inverse presentation now applies verbatim, including the
two consecutive products of such b's for three symbols. Composition
with old morphisms poses no restriction.

Take E to be the opposite endomorphism algebra of the old regular
module in this category. It maps into L by evaluation using σ⁻¹.
It also maps into F. On tensoring with F, each allowed h has a
unique partial inverse lift through F⊗σ by projectivity of X and
injectivity of F⊗σ. Use this lift for r h. Both relations and
the product follow directly, using the displayed identity for b.
This map ensures B embeds into E, and has image A by the
[partial inverse evaluation](2026-12-29-184821-the-action-of-the-one-sided-algebra-at-a-positive-ray.md). On dividing by old maps,
the two imposed relations give exactly M⊗_Γ Z, since the action
of chain endomorphisms on the two cokernels factors through Γ.
This proves (1). The same quotient calculation for L and right
exactness of the tensor give the displayed formula for L/H.

## The induced resolution

For each right B-module C there is a natural identification

    Tor₁^B(C,G) = Hom_(Bᵒᵖ)(M,C),

by the presentation of M dual to σ. Applying it to E/B, the map

    Z → Hom_(Bᵒᵖ)(M,M⊗_Γ Z),            z ↦ [m↦m⊗z]            (2)

is onto. Indeed take a k-basis of Z to get M^s→M⊗_Γ Z with
kernel generated over B on the right by images of copies of M,
using the balancing relations. The module M is τ-rigid on the
right, by projective duality of the two-term presilting. Hence
Ext¹_(Bᵒᵖ)(M,Fac M)=0. Every Hom in (2) therefore lifts to M^s.
Every endomorphism of M is induced by a chain endomorphism, by
lifting to its dual projective presentation, so these lifts lie
in the stated image.

The connecting map Tor₁^B(E/B,G)→G takes (2) to the inclusion
of Z, up to a global sign. This can be evaluated after mapping
to F/B, where the partial inverse evaluation gives precisely the
cycle for z. Thus (2) is bijective and Tor₁^B(E,G)=0. Moreover
(E/B)⊗_B G=0 by Hom(G,R)=0. The unit onto E⊗_B G consequently
has kernel Z. Its comparison to A⊗_B G is an isomorphism by the
two units, proving the asserted action. Induction gives presilting
by adjunction, since the ordinary module is a quotient of G.

Over E the semistable category is the inverse image of W by the
evaluation test. All W-objects admit E by its map to L. Every
B-map out of such an E-module into any E-module is E-linear
by (E/B)⊗_B W=0. Thus restriction gives the claimed equivalence.
Likewise every algebra under E inverting E⊗σ gets the L-action
by the universal property over B. The two E-actions on its regular
module agree, either by the partial inverse formulas directly or
by the same tensor test. This proves the localization assertion.

The number of indecomposable types of Y over E equals that over
A, namely d+1, since E→A is surjective. By the semistable rank
formula at E its rank is (n−1)+(d+1)=n+d. Therefore the surjection
to A has radical kernel.

## Where the kernel acts

Tensor 0→I→E→A→0 on the right over B with σ. The two resolutions
have the same cokernel by the comparison just proved, so I⊗_Bσ
is invertible. Hence DI belongs to W, and the left E-action on
DI is the restriction of the corresponding L-action. This gives
IJ=0. The map I→L is right E-linear and therefore right L-linear
by the right-module version of restriction along a ring epimorphism.
Consequently im(I→L) is a right ideal. It kills every simple left
L-module since every W-simple has A-action and the two E-actions
agree. Thus it is contained in rad L. The modules admitting A are
exactly the L-modules killed by the two-sided ideal generated by
this image. The quotient description follows. Finally the two
images H and A have common quotient E/(I+J), proving the remaining
isomorphism.

## Both kernels are radical

In fact J⊆rad E as well. Its action on Y satisfies

    J Y ⊆ (rad Γ) Y.                                           (3)

To see this, identify H/B with the image in L of the partial
inverse coefficients, using im B instead of B if B→L has kernel.
If z∈G maps to zero in H⊗_B G, lift z to b∈P₀. The unique inverse
of 1⊗b through L⊗σ then has all coefficients in H. Its individual
coefficients in L/H are precisely m⊗ȳ in M⊗_Γ Y for all m∈M,
where ȳ is the image of z in Y, by the one-inverse formula.
Thus m⊗ȳ=0 for every m. Passing to the two Γ-tops proves
ȳ∈(rad Γ)Y, since Γ is local with residue k and M≠0. Indeed
the resolution has both terms nonzero at the
original late ray, with Hom_B(G,B)=0 by the regular test.

The kernel just examined maps onto JY, because H⊗_B G=Y/JY.
This proves (3). Since the Γ-action on Y commutes with E,
iteration gives J^l Y=0 for large l. Also J kills all W-objects.

To conclude, the family consisting of Y and W_A is sincere over A.
Indeed DA lies in the weak positive class of the induced presentation,
since A on the right embeds in F and hence its dual restricts into t.
For a two-term presilting, the strict positive class is generated
by its cokernel, and every weak positive object is an extension
of a semistable object by a strict positive object. Hence every
simple type occurring in DA occurs in Y or a member of W_A.
This family stays sincere over E since I is radical.
The ideal J acts nilpotently on all these modules, hence trivially
on every simple. This proves J⊆rad E. Consequently H and the
common quotient E/(I+J) also have rank n+d.
