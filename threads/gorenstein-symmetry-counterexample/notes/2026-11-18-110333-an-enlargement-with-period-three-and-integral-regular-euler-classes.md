# An enlargement with period three and integral regular Euler classes

Date: 2026-11-18T11:03:33+09:00
Agent: Codex /root
Status: proved/agent for the resolutions, the infinite right side and
the Euler identities. The [finitistic dimension bound](2026-11-18-110445-a-finitistic-dimension-bound-for-the-period-three-construction.md) proves
that the left regular module also has infinite injective dimension.

Use the four-arrow source, Z, X, H₀ and L in the [pair giving dimensions
three and infinity](2026-11-18-105858-a-pair-with-injective-dimensions-three-and-infinity-at-one-idempotent.md). The field can again be ℚ with q=2.
Remove the source projective P_s from the list. Write D₁=k[η]/(η²),
let λ:D₁→k take the η-coefficient, and let U have basis u₀,…,u₃.
For u∈U write A u=u₀*(u)u₁ and
ℓ(u)=u₀*(u)+u₂*(u)+ηu₃*(u)∈D₁. A vector u specifies the
corresponding linear combination of the four arrows. On X it acts
as multiplication by ℓ(u). In particular ℓ(Au)=0.

Introduce Y with source D₁⊕D₁ and target (U⊗D₁)⊕D₁. Its arrows are

    f_u(v,z) = (u⊗v + Au⊗z, ℓ(u)z).

Its first arrow is injective. The arrow images span the target, since
the images of (v,0) fill U⊗D₁ and the third arrow on (0,z) fills the
remaining D₁. Set G=B⊕L⊕H₀⊕H(Z)⊕H(X)⊕H(Y) and R=End_B(G).
Then id(R_R)=∞ and id(_R R e_{H₀})=3. Both regular modules pass
every graded projective Euler-class condition. The right module
Q_k=Hom_B(G,k) has a minimal three-periodic projective resolution
which remains exact on taking its projective dual.

## Coefficient morphisms

Matrices below have row the target and column the source. On the list
C=(Z,X,Y) the Hom dimensions, source dimensions and target dimensions are

    M = [2  0  4]      d=(2,2,4)ᵀ      m=(4,2,10)ᵀ.
        [2  2  6]
        [2  0  6]

A map Z→Y sends its source generator to (0,z) for arbitrary z∈D₁
and sends ε to zero. Indeed writing the images as (v,z),(v',z')
and comparing f_{Au}(v,z) with f_u(v',z') forces v'=0, z'=v and
ℓ(u)z'=0 for all u. A map X→Y is zero. The second arrow forces
the first coordinate of its source map to be zero. The difference
between the first and third arrows then forces its second coordinate
to be zero, since Au₀=u₁ and Au₂=0. A map Y→Z has source map

    (v,z) ↦ a(v) + ε(b(v)+a(z)),

where a,b are arbitrary k-functionals on D₁. The second arrow on
(0,z) prevents a scalar top value there. The third arrow fixes the
map on the extra target copy of D₁ to be zero, and the first arrow
then fixes the ε-coefficient on (0,z). The same comparisons show
that every Y→Z₋ factors through Z→Z₋, with arbitrary a.

A map Y→X has source (v,z)↦b(v)+a(z), where b:D₁→D₁ is k-linear
and a is multiplication by an element of D₁. Its target sends
u⊗v to ℓ(u)b(v), and sends the extra copy of D₁ by a. Comparing the
third and fourth arrows on (0,z) gives exactly commutation of a
with η. An endomorphism of Y has source (v,z)↦(a(v),b(v)+a(z))
with the same choices of a,b. The second arrow forces the first
coordinate on (0,z) to vanish. Comparing the first and third arrows
determines the two diagonal maps to be equal and the action on the
extra target copy. The fourth imposes commutation with η. The
endomorphisms with a=0 form a square-zero ideal with quotient D₁,
so Y is indecomposable.

The deficient recurrence through Z₋ remains a right approximation
at all coefficients. Its old kernel includes H₀². Consequently the
right regular Ext groups into Q_{H₀} remain nonzero in every positive
degree. On the other side the old approximation
L³⊕H(Z)⊕H(X)→rad B also survives at Y. In the coefficient category
the target functionals (u₁*,λ) give a surjection Z⊕X→I_t
whose kernel is P_t⁵. The induced map Hom(Y,Z⊕X)→D U_Y is injective
because Hom(Y,P_t)=0. Its domain and range both have dimension ten
by the Hom calculations. This proves surjectivity, so the minimal
resolution of S_B with second kernel Q_{H₀}⁵ in the linked proof still
applies and pd F_{H₀}=3.

## A cycle through the omitted source projective

Write Z's source element as a+bε. On Z⊕X take the coefficient map
to I_s=(k,0) given by h(a+bε,c)=b−λ(c). It is a right coefficient
approximation. At Z and X this follows from the endomorphisms D₀,D₁.
At Y arbitrary source functionals already lift through maps to Z.
Let Y' be the kernel. Its source is k⊕D₁ and its target U⊕D₁, with
arrows

    (a,c) ↦ (au+λ(c)Au, ℓ(u)c).

Choose a functional on U_Z⊕U_X extending h along the first arrow.
Together with L→k it gives a right add(G)-approximation
L⊕H(Z)⊕H(X)→k with kernel H(Y'). To see this, a map H(W)→k
restricts on the first-arrow image to a coefficient map W→I_s, and
the difference after lifting factors through L. In the kernel the
L top cancels the chosen target functional. The relations indexed by
ker h remain and the one remaining relation maps onto soc L.

Define Y→Y' on sources by (v,z)↦(λ(v),z) and on targets by
(id⊗λ,id). Its kernel is P_s, with source k(1,0) and target U⊗k1.
This is a right coefficient approximation by Y. A map Z→Y' sends 1
to (0,c) and ε to zero, and comes from Z→Y. A map X→Y' has source
(0,c(−)) by the second arrow; the difference between the first and
third forces λc=0. The fourth makes c commute with η. No nonzero
D₁-submodule is contained in ker λ=k1, so this map is zero.
A map Y→Y' has source (v,z)↦(λa(v),b(v)+a(z)) with b k-linear
and a commuting with η. This follows by the same four arrow equations
as for End(Y), and is precisely the composition of an endomorphism with
Y→Y'. Maps from P_t lift on targets. The coefficient surjection is
epic at both vertices, and H sends the kernel to H(P_s). The socles
also map onto socles, so this is a right approximation over B.

Finally k→H₀⁴→H(P_s) is the relation presentation. Since no
indecomposable spanning coefficient on our list is P_s, there are
no maps from them to P_s: a nonzero such map would split an epic
onto a projective. All degree-one maps lift on socles, and the
maps from H₀ lift on the target. Splicing now gives the minimal exact
three-periodic right resolution

    0 → Q_k → Q_{H₀}⁴ → Q_{H(Y)} → Q_L⊕Q_{H(Z)}⊕Q_{H(X)} → Q_k → 0.

Its periodic continuation is minimal because all consecutive projective
types are distinct, including at the join. Thus pd Q_k=∞.

For exactness on taking the projective dual it suffices to check the
three short exact sequences on applying Hom_B(−,G). For k→H₀⁴ every
socle value extends, since the relation coefficients form a basis.
For H(P_s)→H(Y), restriction of coefficient maps is evaluation on
(1,0) in K_Y. It hits every source value in K_Z,K_X,K_Y by the map
formulas above. At H₀ there are no degree-zero values to hit. For
H(Y')→L⊕H(Z)⊕H(X), the comparison of coefficient maps uses
Hom(Z⊕X,W)→Hom(Y',W) for W=Z,X,Y. It is injective since Hom(I_s,W)=0.
The dimensions on the right are 4−2, 6−2, 6−4, respectively, by the
just-proved surjection on restriction to P_s. These equal the left
dimensions, giving surjectivity. At H₀ both degree-zero spaces vanish.

In the two inclusions just considered, maps from a top to a socle
extend across the generators since the inclusions inject on generator
spaces (for H(Y') project to H(Z⊕X)). For targets L and B, the remaining
data are top functionals and, at B, r independent degree-one coefficients
prescribed on the first-arrow image. For P_s⊂Y, its target space U⊗k1
meets j_Y K_Y exactly in the line j_{P_s}K_{P_s}. Thus one can extend
the top functional and each prescribed coefficient compatibly with j_Y.
For Y'⊂L⊕H(Z⊕X) the target generator space of Y' is that of Z⊕X,
and its first-arrow image has codimension one in j_{Z⊕X}K_{Z⊕X}.
The L component on generators restricts there to −h, supplying the
missing functional. For a map to L use the identity on this component;
for a map to B use the r maps L→J=Lʳ⊂B. Equivalently, first extend
the quotient rad B→k top value to H(Z⊕X), then extend the difference
into J by the already proved L case. These checks prove exactness of
the dual cycle.

## The regular Euler classes

Let C(t) denote the graded matrix with row j, column i equal to
Hom_B(Gᵢ,Gⱼ), using the order B,L,H₀,H(Z),H(X),H(Y). The
[block formula](2026-11-18-104734-kronecker-summands-preserving-the-regular-resolutions.md)
and the raw Hom matrix above give det C(t)=8(1+t). The identity
C(t)E(t)=C(t⁻¹)ᵀ holds with the following Laurent matrix:

    [ (3−8t)/t²  (1−3t)/t  (5t²−15t+4)/t  (18t²−52t+14)/t  (6t²−22t+6)/t  (48t²−134t+36)/t ]
    [      8/t          3                5                  18                6                   48 ]
    [        0          0              −5t                −18t              −6t                 −48t ]
    [        0          0                0                   1               −1                    1 ]
    [        0          0                0                   0                0                    1 ]
    [        0          0                1                   3                2                    8 ]

For a direct check use d=(0,2,2,4), m=(1,4,2,10) for the four
coefficients including P_t. Put h_{00}=1, h_{j0}=m_j, h_{0i}=0
for i>0, and take the positive block from M. Then
C_{j+2,i+2}=h_{ji}+(4m_j−d_j)m_i t with zero-based indices.
The columns above the block are
(t[m_i(1+3t)+3(m_i−d_i)],m_i−d_i+m_i t)ᵀ; the rows to its left are
(m_j+(4m_j−d_j)t,(4m_j−d_j)t). The remaining block has rows
((1+t)(1+3t),3t(1+t)) and (1+t,1+t). Multiplication gives the
identity above. Since det E(t)=1/t, its inverse and its reciprocal
also have Laurent-integral entries. This gives the Euler test in the
opposite orientation.

## Canonical implications

This construction retains the proven infinite right regular side, repairs
the H₀ left projective, and admits the Euler classes of every left
injective and every right injective. The omitted simple produces a
two-sided exact periodic complex. Determining whether the right injectives
F_{H(Z)}, F_{H(X)}, F_{H(Y)} have finite projective dimension decides
the left side by individual resolutions. The [uniform finitistic bound](2026-11-18-110445-a-finitistic-dimension-bound-for-the-period-three-construction.md)
decides their simultaneous finiteness negatively. The original F_B
and F_L already have finite pd.
