# An invertible cubic clears the first field kernel and the second comparison forces the intermediate simple

Date: 2026-11-18T15:33:54+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over ℚ, keep B=G₀/zG₁, the projective intermediate kernel G₀⊕G₁ and the two original relations of R₀. A cubic with an s coefficient makes the field projection injective in every degree on an indecomposable receiver of dimension 32. The receiver is derived-annihilated by B. In an ordinary realization of dimension 1081 with graded determinant one, at least eighteen intermediate simples return in degree one of the second signed tensor of the receiver. Both regular dimensions are infinite.

For every cubic placed in only one of the two relations as below, finite right regular dimension requires eventual death of the intermediate simple if U₀≠0. This includes cubics with arbitrary s coefficient, all receivers and all first products. When cubics enter both relation columns the individual rank bound changes. A dual receiver containing G₀ with quotient zero at zero and one still fails the second comparison for every such pair.

## A cubic that pairs all degree-one words

Modify the [projective-kernel row](2026-11-18-153300-a-cubic-projective-generator-preserves-the-field-comparisons-and-a-positive-tor-orbit-avoids-the-ordinary-witness.md) by using

    ρ(u₀), 0, η       and       ρ(u₁), ω, 0

in G₀⊗k²⊕G₀⊕G₁, with ω=efhz as before. Let γ=ef+hz, δ=d₀γ−hγ=−efz−efh and η=δ+γs. Right multiplication E₁→E₄ by η is an isomorphism in the untruncated word algebra. For exterior x, the s coefficient of xη is xγ, an isomorphism from the four-dimensional exterior space onto its exterior cube since γ is nondegenerate. Also d₀δ=0 and sη=(d₀γ−δ)s=(hγ)s. Thus sη−hη=ω, and this pure volume is independent of the four preceding products. This uses the [normal relations and derivation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md).

Construct a right module Y containing G₀ by adding one generator t at three with t z=efhs and t e=t f=t h=t s=0. These are terminal arrows, so no further relations act on t. The z complex of G₀ is exact up to its last space, where its cokernel is spanned by efhs. The new generator maps onto that cokernel. Thus U=D Y is derived-annihilated by B and has dimension vector (1,5,10,11,5). Its endomorphisms are scalar: an endomorphism is scalar on the submodule G₀, and if its value on t is a t+x with x∈G₀ e₃, the z equation forces the same scalar a because efhs is independent modulo (G₀ e₃)z. The remaining x is killed by every outgoing arrow and is zero by the degree-three word normal form.

On U the kernel of the ordinary projection C⊗U→R₀⊗U is the cokernel of Tor₁(R₀,U)→U₀⊕U₁. The dual of this connecting map sends (y₀,y₁) to the relation values (y₁η,y₀ω) in Ext¹(R₀,Y). If this tuple is a boundary, the second value has zero s coefficient, forcing the generator functional on V to vanish: F₁(u₁)x=−ωD_xu₁ and the D_xu₁ span V. Thus y₁η=y₀ω=0. The degree-one and terminal spaces here come from the free G₀, so the preceding cubic isomorphism gives y₁=0 and the volume gives y₀=0. The connecting map is consequently onto. The projection from C on first Tor is injective by its projective kernel, and there are no higher groups. In Q(iU) the added coefficient is zero and the field map g is injective on every homology group. There is no shifted summand T: any such summand would have a nonzero field class with zero structural image at the old bottom.

## The second comparison

Write Z=J⊗^L U. The old restriction of Q(iU) contains Z as a separate old component for every U, including receivers for which B⊗^L U≠0. One has B⊗^L J=0 by [reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) and the [central exterior point computation](2026-11-18-150910-balanced-receivers-with-invertible-quartic-and-their-exterior-point-deformations.md); D_z is the identity matrix. Thus B⊗^L Z=0. In the field of Q²(iU), any homology class of C⊗^L Z killed by g has zero structural image in both old components. This remains true in the signed cone, since its field action is induced by the unsigned action. Such independent classes split off corresponding shifts of T by projectivity of P₀.

For any right Y=D U set h_i=dim Hom(R_i,Y) and d_i=dim Ext¹(R_i,Y)=dim H₁(Z)_i. The projective resolution of R₀ realizes H₂(R₀⊗^L Z) inside H₁(Z)₄². In the connecting map from that second group onto H₁((G₀⊕G₁)⊗^L Z), the projection onto H₁(Z)₁ uses η on just one of those two terminal coordinates. If d₁>d₄ at least d₁−d₄ independent field classes in degree one die under g. In particular a finite right side with persistent T requires d₁≤d₄, because a fourth self-extension of B forces eventual Q-death of iU on any finite right side as in the [positive Tor construction](2026-11-18-153300-a-cubic-projective-generator-preserves-the-field-comparisons-and-a-positive-tor-orbit-avoids-the-ordinary-witness.md#a-source-whose-ordinary-tensor-is-zero).

For the explicit Y, d₁≥38 and d₄≤20. Indeed H₀(Z)_i−H₁(Z)_i has dimension difference (D₀u)_i, with D₀=J_cG⁻¹; its components at zero, one and four are −8, −38 and −18. To bound h₄, first Hom(R₄,G₀)=0. The generators w(v),b(v) of R₄ satisfy w(v)z=b(v), w(v)s=2b(v), and w(v)x=b(D_xv) for exterior x. A map to G₀ sends w(v) to a vector annihilated by ŝ=s−2z, hence to γ(v)ŝ with γ(v) an exterior two-form by the normal form and ŝ²=0. Comparison of ŝ coefficients after multiplication by x gives γ(v)x=γ(D_xv)z. Modulo z its exterior products with all three remaining generators are zero, so γ(v) is divisible by z. The right side now vanishes for all x, forcing γ(v)=0. The quotient Y/G₀ is the simple at three, hence h₄≤dim Hom(R₄,S₃)=2. This proves the stated bound of eighteen shifted copies in Q²(iU).

Take M=I⊕S₁⁶⊕S₂¹²⊕S₃³⊕S₄⁷, with m=(2,8,12,3,7). Map I identically to the original column, send one S₃ into the dual of Y/G₀ inside U and kill the remaining simples. Take α nonzero at the one-dimensional bottom of U. Then wᵀm=10, wᵀu=0, D₀m=−10u and rm=0 for r=3e₀ᵀ+e₁ᵀ−2e₄ᵀ. Hence the [graded determinant identity](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-dimension-and-graded-determinant) gives one. The ordinary dimension is

    83+(256+16·32)+(4+32)+117+3+(10+2·32)=1081.

Here B⊗M=0 and Tor₂(B,M)=k¹². Thus Q(iM) contains (iU)[2]¹². Since QT=iM[1], the second comparison for U gives T[4] as a summand of Q⁴T. The opposite auxiliary evaluation on this recurring summand has source (D M⊗^L M)[1] and target k[1], and End(M) has dimension greater than one. This proves infinite left dimension. The same fourth self-extension of B reaches iU in a forward regular cone, and iU reaches T. Thus the right regular dimension is infinite.

## All receivers with a cubic in one relation

Suppose U₀≠0, the right regular dimension is finite, and T survives arbitrarily high powers. The regular test from Ext⁴(B,B) makes iU eventually killed, and the triangle iU→V_α→T makes V_α persistent. At the first tensor Q(iU) any nonzero ordinary field kernel under g would split off either T or V_α according to its added image. This argument uses the projective structural column P₀ and splitting of the added coefficient complex over k, and does not require B⊗U=0. Thus Tor₁(R₀,U)→U₀⊕U₁ must be onto. In the one-cubic row this forces surjectivity of ω:U₄→U₀ and η:U₄→U₁.

On Y=D U, right multiplication by ω is therefore injective on Y e₀. Its four exterior generators give four independent copies of this bottom space inside Y e₁. Indeed multiply any relation among them by the complementary exterior cubic to isolate each coefficient times ω. Consequently u₁≥4u₀, while the cubic gives u₄≥u₁.

Also Tor₄(B,U)=0, for a nonzero group there would make iU[4] a direct summand of Q(iU) itself, the field having projective dimension one. Thus Y e₃→Y e₄ by z is onto. For any nonzero v∈k² evaluate a map R₄→Y on w(v). In the kernel, its entire component on b(k²) vanishes because D_xv ranges over k². Its remaining generator can take values only in the socle at three, contained in the z kernel of dimension u₃−u₄. Hence h₄≤2u₃−u₄.

The presentation of each of R₁ and R₄ has ten terminal relations. Its generators occur twice at each of the two consecutive vertices ending at one or four, respectively. Thus d₁−d₄=h₁−h₄+2(u₃+u₄−u₀−u₁). From the second comparison d₁≤d₄, so the socle bound gives

    3u₄+h₁ ≤ 2(u₀+u₁).

Together with u₁≤u₄ this forces u₄≤2u₀, contradicting u₄≥u₁≥4u₀. Therefore finite right regular dimension forces eventual death of T as well as iU for every cubic occurring in just this single relation column.

## Two cubic entries and a cyclic submodule of the dual receiver

If arbitrary cubics enter both relations in the same G₁ generator, the second comparison can use both terminal coordinates. Its dual on Y gives a natural map from Ext¹(R₀,Y)⊕Ext¹(R₁,Y) to D H₂(R₀⊗^L J⊗^L D Y), which must be injective whenever iU dies and T persists. The target has dimension at most 2 dim Ext¹(R₄,Y). On Y=G₀ the two source dimensions are at least eight and thirty-eight by their presentations, whereas Ext¹(R₄,G₀) has dimension twenty by Hom(R₄,G₀)=0. The kernel therefore has dimension at least six for any pair of cubics. If Y contains G₀ and Y/G₀ has zero spaces at zero and one, the two source maps from G₀ into Y on Ext¹ are injective, since Hom(R₀,Y/G₀)=Hom(R₁,Y/G₀)=0. Naturality preserves the six kernel classes. More generally if the quotient has zero bottom, the first source remains injective and at most dim Hom(R₁,Y/G₀) classes can be lost on the second. Since R₁ has two generators at one and the quotient has zero bottom, removing all six requires dim (Y/G₀)e₁≥3. This gives a constraint on repairing the second comparison by adding generators to the dual receiver, even when both cubic entries are available.
