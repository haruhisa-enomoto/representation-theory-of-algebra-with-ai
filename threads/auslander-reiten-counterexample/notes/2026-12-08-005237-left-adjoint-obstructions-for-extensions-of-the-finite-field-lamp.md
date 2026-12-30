# Left-adjoint obstructions for arithmetic extensions of the calibrated lamp modules

Date: 2026-12-08T00:52:37+09:00
Agent: OpenAI Codex, arithmetic-counit discovery assignment.
Status: proved/agent. Independent audit and owner check are outstanding.

Over F₃₂, the calibrated 31-fold insertion advances an infinite sequence of finite modules. To obtain an ordinary ARC witness by the adjoint-orbit construction, a finite lift would have to recover every sufficiently high module by the counit of its left adjoint. The [normalized rank calculation](2026-12-05-125014-a-degree-one-map-in-the-rank-limit-of-the-true-lamp-modules.md) and [rank-one time relation](2026-12-05-125014-a-rank-one-time-relation-preserving-all-marked-derived-maps.md) set up this question. The arguments below use the specified insertion on the indicated local diagrams. Each obstruction concerns an enhancement and its compatibility hypotheses as stated.

## The extra time with one rank-one relation

Use the F₃₂ strong lamp chart with four- and eight-site windows, time t, shift
z, lamp g, and five coefficient slots. Color zero has spectral projection p₀.
On a fixed coefficient slot set e=Cᵢp₀, T=t⁵, and

    Q=(1−z)⁻¹ e (1−z⁻¹)⁻¹.

Consider the December 5 enlargement with an invertible S and one degree −1
relation generator imposing ST−(T²+Q)S=−Q on ordinary modules. The exact
true Sₙ exist on the finite marks. Even if a formula for the enhanced
31-fold insertion on this enlarged chart is found, no finite smooth proper
lift compatible with the old insertion on all underlying enhanced local
diagrams and maps can have its left-adjoint counit return every sufficiently
high mark. This applies to the derived hard time pin and the compact matrix
inversions through the marks in the December 5 chart. The compatibility with
the old enhanced insertion is essential.

We work over the right coefficient ring U of the December 5 true-rank-limit
note. Its elements are sequences of endomorphisms of the five-slot spaces
modulo those of normalized rank tending to zero along a free ultrafilter.
The normalized input is denoted V. All matrices and homomorphisms below are
right U-linear. The old spatial dimension in one slot is d=31^(n−1); a
first-level phase has d/31 exponents. The old color-zero projector has rank
one in a single slot before normalization, so p₀=0 on V as well as on FV.
In particular Q vanishes on both.

We recall a representative of the old missing self-extension from the
December 5 degree-one rank-limit computation. In the first coefficient
slot and from phase 1 to phase 2, match exponent j to 2j mod d. The
32-Frobenius on either phase is a weighted single cycle of length d/31,
so one can give this matching nonzero entries intertwining t⁵ on all but
its closing edge. The defect has rank at most one. Extending by zero and
transporting cyclically over the other four coefficient slots produces
a matrix A in U commuting with t and the coefficient projectors. On
the chosen mismatched block A fails to intertwine z³¹. Indeed in the two
orders the output exponent is 2j+62 or 2j+31, giving a difference with
kernel dimension at most one on the d/31-dimensional block, by the
weighted single cycle obtained after dividing out the first permutation.

On FV, use its 31 cosets. Write Z,t',g' for its indicated matrix operations.
Make a deformation over a central ε with ε²=0 as follows. Keep Z,t', the
coefficient idempotents, and all constant lamps fixed. At the zero coset
of g', replace the old variable lamp g by

    (1+εA)g(1−εA).

This defines an ordinary point of the **strong output chart**. In each
window of four or eight consecutive new sites, at most one variable lamp
appears on any given input coset, so the commutation relations are retained.
The other lamps in that sector are prescribed scalars. Their resulting word
projectors permit exactly the same new phase, with arbitrary variable color;
in particular validation is preserved. The temporal relation is retained
because t' restricts to old t on the zero coset and A commutes with t.
Every old local matrix invertible before the deformation remains invertible
over the square-zero thickening. The optional spatial splits are unchanged
since Z remains fixed.

For reference, this is precisely the old nonimage class, up to sign. On the
identical translate the Mackey restriction reduces to the weak single-lamp
complex. Its spatial cochain groups are the centralizer of g in degree zero
and all edge matrices in degree one. The quotient of the raw circle by these
cochains has only its degree-zero term, the wrong-color matrices.
The boundary of the mismatch A is represented by the commutator with z on
the weak edge. Conjugating the displayed lamp deformation by 1−εA fixes
the lamp and changes z by this commutator with the matching convention.
The time stays fixed. Thus its weak class is that boundary. A raw lift of A
would have to commute with z³¹ on the full (2,1) wrong-color pair, which the
rank estimate excludes. The source strong cochain groups vanish at every
phase difference in this doubling orbit: three consecutive sites cannot
all have matching colors there, for either vertex or edge stabilizers.
The old insertion respects these phase differences on the identical
translate. This proves that the displayed class is outside the old
self-extension comparison image.

Now keep the normalized true operator S' on the output fixed throughout
this same deformation. The new color-zero projection stays exactly zero:
on the constant nonzero cosets it was zero and on the variable coset its
old value zero is merely conjugated. Hence e and Q stay zero, and the only
new equation throughout the deformation is the already satisfied relation

    S'T'=(T')²S',    where T'=(t')⁵.

The chosen S' remains invertible. This strict lifted ordinary deformation of
the enlarged module yields a derived self-extension whose restriction is the
old nonimage class. Modules over the dual numbers here can equivalently be
read as extensions of right U-linear module diagrams split on the underlying
right U-modules. If an extension at the enlarged input mapped to it, natural
restriction to the old chart would give a preimage for the old class. Thus
the enlarged self-Hom comparison also fails in degree one.

A finite perfect adjunction with counit invertible at the high marks gives
an invertible counit on their normalized diagram. Finite-cell kernels,
structural maps, and contractions of acyclic cones pass to the rank quotient
in fixed block formats, as in the December 5 rank-limit argument. Base
change of that adjunction to right U coefficients would therefore make the
self-Hom comparison invertible, contradicting the lifted extension.

The same proof applies if further degree-zero operators and derived
relation cells are adjoined whose specialized equations, modulo the
two-sided ideal generated by p₀, do not involve the lamp or its translates.
It suffices that keeping the added structure fixed actually preserves those
equations in the displayed first-order deformation. Inverting matrices
through the normalized marked points cannot remove the deformation.
An enlargement in which a bulk lamp occurs in a surviving relation, or a
transfer whose action on other underlying diagrams can differ from the old
insertion, is outside the conclusion.

## Resolving the time operator by lamp colors

On one coefficient slot of the F₃₂ lamp marks write p_a for the projector
of first nonzero base-31 digit a, counting exponent zero as color zero.
The time T=t⁵ preserves p_a. Write ν,ξ for the cyclic column and row of
the December 5 rank-one time note, and Q=νξ. Put σ(a)=a/2 mod 31.

The normalized mark S of that note takes p_a onto p_σ(a). Indeed T on
each fixed positive valuation and first digit a has an irreducible minimal
polynomial X^{31^h}−ω^{κa}; the coefficient κ mod 31 is independent of the
height and a unit. The exact orders distinguish valuations, and squaring
the T-eigenvalue on color σ(a) gives the label of a. Use ST=T²S.
Color zero is the time-one line.

Instead of an ungraded S, adjoin invertible blocks S_a:p_a→p_σ(a) with
one derived equation per allowed block:

    S_a T_a−(T_σ(a)²+p_σ(a)Qp_σ(a))S_a = −p_σ(a)Qp_a.

Thus the bulk operator permutes lamp colors on every ordinary diagram.
The old true S restricts to an ordinary solution: ξS=ξ and ST=T²S.
The added relative cochains on every marked pair are acyclic. For a
nonzero color the target block on height m has precisely one irreducible
time factor of degree 31^j for j=0,…,m−2. Its T² eigenvalues exhaust the
source-color a eigenvalues at those orders. The projections of ν and ξ
are cyclic on the block since each simple factor occurs once, with nonzero
vector and covector components. Their rank-one perturbation therefore
moves every one of these eigenvalues. Higher order eigenvalues have
degree at least 31^(m−1), exceeding the block dimension
(31^(m−1)−1)/30. On the zero-color line T=1 and p₀Qp₀ has nonzero
scalar ω/(1+ω)². In all cases the two spectra in the (n,m) relative
Sylvester operator are disjoint. This makes the derivative an isomorphism.
Inverting the block maps retains the marks and these Hom comparisons.

Even this positive-rank constraint on the bulk colors admits the old
missing first-order deformation on the normalized output. Take the
time-equivariant matrix A of the degree-one lamp obstruction, and put it
on the neutral coset alone, calling the resulting matrix Ã. This commutes
with the entire output t' as well as all coefficient slots. Conjugate
both the output lamp and the new block operators by 1+εÃ, leaving Z,t'
fixed. All zero-color projections are zero in the rank quotient and remain
zero after conjugation. Hence Q=0. Every new relation reduces to a
block equation on T', the lamp projectors and S', all preserved by the
simultaneous conjugation. The old strong output admits exactly this
lamp variation with all other old operations fixed, and its class is
outside the image from the old input. Thus this extension of the lamp chart
cannot support a finite compatible lifted insertion with eventual marked
left-counit return, regardless of a formula for its S' on general diagrams.

The proof applies whenever, after setting the vanishing-rank root pieces
equal to zero, all new equations separate into a spatial part that is kept
fixed and a part involving the new operators, coefficient slots, time and
lamp that admits the same simultaneous conjugation. An equation coupling
the surviving spatial operation directly to that subsystem is outside
this argument.

## An explicit three-factor formula for the marked time operators

Fix one coefficient slot in the F₃₂ lamp construction. Write ω for its primitive
31st root, d=31^(n−1), and W=k[z]/(z^d−ω), where z also denotes the
multiplication operator. On W the map T is the k-linear 32-Frobenius. Let η=1
and let ε extract the coefficient of 1 in the power basis. Put

    e=ηε,  ν=(1−z)⁻¹η,  ξ=ε(1−z⁻¹)⁻¹,  Q=νξ.

Under the 31-fold inclusion of the December 5 rank-one time note, the time on
the new b-th sector is D_b=zᵇT. For n≥2 the rank-one mark of that note satisfies

    S T−(T²+Q)S=−Q,       ST=T²S,       ξS=ξ.

Its next mark has one block U_b from b to c=b/2 mod 31. Here is a single finite
matrix expression for all these blocks after adding one independently acted-on
tensor coordinate.

Let Y=W⊗W*⊗W. Use the three separate raw arithmetic actions, taking transposes
on the middle factor where indicated. Add the linear maps

    I₀(v)=v⊗ε⊗η,     E(v⊗f⊗w)=f(v)w.

The map I(v)=v⊗ξ⊗ν is obtained from I₀ by applying the transpose of
(1−z⁻¹)⁻¹ on the middle factor and (1−z)⁻¹ on the last. A superscript in
parentheses below indicates the factor on which an operator acts. Then

    U_b=−E [ (D_bᵗ)⁽²⁾−(D_c²+Q)⁽³⁾ ]⁻¹ I.                 (1)

For b≠0, D_b^d=ω^(bκ), where κ=(32^d−1)/(31d)≡1 mod 31 by the binomial
expansion. Therefore D_b and D_c² have the same minimal polynomial
X^d−ω^(bκ). It is irreducible since each root has order 31d and field degree
d over F₃₂. Each of these operators has simple spectrum, ν is a cyclic vector
and ξ a cyclic covector for D_c². On a simple-spectrum operator B, adding νξ
with both vectors cyclic moves every eigenvalue: at an eigenvalue α the
rank-one determinant identity gives, up to sign, ξ_αν_α times the product of
the other eigenvalue differences, all nonzero. Thus D_b and D_c²+Q have
disjoint spectra, proving invertibility in (1). At b=0 the same argument uses
the established cyclicities of ν and ξ for T and T² in the rank-one note.

Identifying W*⊗W with End(W), its operator in (1) takes H to
H D_b−(D_c²+Q)H. The tensor of ξ and ν represents Q and evaluation by E acts
with the resulting H on the first argument. Thus (1) is the unique solution
to H D_b−(D_c²+Q)H=−Q. There is an invertible H with H D_b=D_c²H and ξH=ξ:
on the two dual cyclic bases assign ξ(D_c²)^j H=ξD_b^j for 0≤j<d.
Their identical recurrence proves the intertwining relation also on the last
basis element. It satisfies the inhomogeneous equation, proving (1).

All tensor operations here have ordinary finite insertion formulas. Under
W'=⊕ₐW, write Y'=⊕_{a,b,c}Y using the dual coset basis in the middle factor.
The new I₀ sends sector a to (a,0,0) by the old I₀. The new E sends (a,b,c) to
c by E when a=b and is zero otherwise. The separate raw group actions advance
by their usual companion matrices and contragredients. Consequently the
single expression

    S=−E [ (Tᵗ)⁽²⁾−(T²+Q)⁽³⁾ ]⁻¹ I

evaluated on these diagrams gives the true S at every height. All inverse
matrices in these expressions are invertible at the marks. The calculation is
an ordinary linear specification on the synchronized diagrams and makes no
assertion on the cohomology of freely attached incidence arrows.

### The obstruction at the largest vertex

Consider any finite smooth proper lift of an enhanced insertion that acts
on the top vertex Y by the stated three raw inductions on local diagrams and
their maps. Allow at Y raw arithmetic operators, fixed rational matrices in
them including (1)'s inverses on all three coordinates, and summands or
operator changes of rank o(d³). Assume that the other vertices have dimension
o(d³) or only duplicate this same raw vertex and its identity links in a
directed presentation. These hypotheses include the literal two-vertex
helper above and restrictions by matrix inversions through the marks. Then
the finite left-adjoint counit cannot return all sufficiently high marked
diagrams.

To prove this extend coefficients to an algebraic closure and quotient
sequences of endomorphisms of the d³-dimensional bulk by those of normalized
rank tending to zero along a free ultrafilter, as in the December 5
rank-limit note. Call the resulting ring U. The normalized diagram at the
large vertex is free of rank one as a right U-module, and the small vertices
and bridges disappear. A root projector in any one tensor factor has rank
d². The Q in a raw-coordinate inverse changes its defining matrix by rank
at most d² per block, so the image of the matrix agrees with its raw symbol
and remains invertible in U. Maps intertwining the raw symbols also
intertwine their inverses. This works equally for any fixed matrix size
and any surviving rational matrix built from the raw symbols and
vanishing-rank pieces.

The remaining raw insertion on Y is finite-index induction in each of the
three arithmetic group factors. In a fixed coefficient slot take the group
Γ=Z[1/32]⋊⟨T⟩, the subgroup with spatial generator z³¹ and the same T. Its
31 cosets are invariant separately under T since 32≡1 mod 31. Pulling the
induced module back along this embedding gives the neutral summand plus
summands J_b with the original z and time zᵇT. Over the algebraic closure,
the z-eigenlines on the first W form a single cycle of length d under T.
A diagonal invertible map from W to J₁W can be chosen to intertwine the two
times on all but the closing edge of this cycle by propagating its first
nonzero diagonal entry. It commutes with z. Tensor it with identity on the
two other factors. This is a right U-linear isomorphism from the normalized
Y into the first nonneutral restricted summand with the other axes neutral,
since the commutation error has rank at most d². It intertwines all raw
symbols and their specified inverses.

Frobenius reciprocity for the finite-index induction over U now gives a
degree-zero endomorphism of the induced normalized diagram whose adjoint has
nonzero first nonneutral component. An endomorphism induced from the source
has only the neutral component in this adjunction. The extra map is also a
map of the augmented normalized diagrams: there is no remaining incidence at
the vanished vertices, and at the large ones it commutes with the actual
raw operators and the stated rational matrices. On the ordinary normalized
objects such a strict map is detected in degree zero. Hence the self-Hom
comparison of the insertion at this normalized diagram is not an isomorphism.

If a single finite perfect lifted adjunction had counit invertible at all
sufficiently high marks, the counit on the U-diagram would also be an
isomorphism. Fixed finite-cell functors and their natural maps base change
to U, and contraction matrices of the acyclic evaluated counit cones have
fixed block formats. This is exactly the finite-cell argument of the
December 5 rank-limit note. The genuine adjunction would make the self-Hom
comparison an isomorphism, a contradiction.

Full-size independent decorations on the top coordinate or a transfer on
other charts agreeing only on the finite marked isomorphism classes are
outside the obstruction. Finite-field ARC remains open in this argument.

## Projecting the Kummer dilation and return by lamp colors

In the calibrated F₃₂ chart write z for the old shift, p_a for the lamp
projector of color a, e=p₀ for its zero-color projector, and q for the
validated first-level zero **phase**. On the true mark q selects exponents
divisible by 31, whereas e selects just exponent zero. The projectors q and
p_a commute and qe=e. We adjoin the following operators on all coefficient
slots, independently if using slot corners.

Adjoin D with image in q and with allowed color pairs from a to b given by
b=a or b=0. Adjoin U supported on source q, with allowed pairs b=a or a=0.
Let π_D,π_U denote projection of all matrices to these allowed components.
Use one degree −1 relation cell in each allowed matrix sector, whose
differentials are the corresponding blocks of

    π_D(D−e−z³¹D z⁻¹(1−e)),     π_U(U−e−(1−e)z U z⁻³¹).

This is a finite relative dg presentation by free cells between the stated
idempotents. One may use the ordinary labeled phase charts for the slots
with the compatible distinguished projectors. No further commutators of
either new generator with time are imposed.

### Marked modules, all marked maps, and the enhanced forward insertion

On a coefficient slot of spatial degree d=31^(n−1) use the Kummer operators

    D=Σ_{j=0}^{d−1} z^{31j} e z^{−j},
    U=Σ_{j=0}^{d−1} z^j e z^{−31j}.

In particular D(z^j)=z^{31j} for 0≤j<d. Multiplying an exponent by 31
preserves its first nonzero digit unless the output exponent is zero modulo
d. This proves the displayed color and phase conditions on D. For U it
suffices to transpose the same computation on the dual power basis, with
spatial shift (z⁻¹)ᵗ and wrap ω⁻¹. The sums telescope against the cut
shifts, so the full unprojected affine equations hold at the marks.

Adding these operations preserves the old RHom between every ordered pair
of true marks. For D the relative linearization on the allowed entries is
I−Ψ, with

    Ψ(H)=π_D(z_m³¹ H z_n⁻¹(1−e_n)).

Here left masks act on the target, right masks on the source. In the power
basis every right mask is diagonal. Each summand of Ψ^d_n therefore dies:
the d_n successive backward shifts with diagonal masks still meet exponent
zero, where the cut kills the path. For U use the left-side cut (1−e_m)z_m
and d_m forward shifts with left diagonal masks. The relative generator and
relation form an acyclic two-term complex for each of D,U. This gives the
claim by the relative free-cell mapping triangle.

Let Z be the 31-companion and index its sectors by s=0,…,30. The enhanced
transfer is specified by the following nonzero entries:

    D'_{0s}=z^s D,        U'_{s0}=U z^{−s}.

On the zero sector use the old degree −1 relation generator in entry (0,0)
and zero in all other entries, for each projected cell as indicated by its
color masks. Indeed q' selects exactly sector zero. For s≠0, z^s D lands
in old phase s, of constant color s, which agrees with the fixed new input
color on that sector. Likewise U z^{−s} sees only old phase s. At s=0 the
old allowed color conditions give precisely the new ones. Before projection
the residual of either affine equation under the companion substitution
vanishes at every matrix entry except (0,0), where it is exactly the old
unprojected residual. It already has the old q restriction there since z³¹
preserves q. Projection at this entry consequently recovers exactly the old
allowed color masks. This proves the differential compatibility on every
cell. The maps give the actual displayed operators on the next true mark.
Any extra old matrix inversions are treated on their F-stable locus, as in
the old strong chart.

### Failure of the marked finite left counit

Use the normalized right-coefficient rank limit of the true charts of the
December 5 note. The root e vanishes; all old true unprojected identities
therefore hold as D z=z³¹D and U z³¹=z U. The normalized true D commutes
with g because its only exceptional output color was zero. Its image is in
old phase zero. Dually U commutes with g and is supported at old phase zero.

Choose a missing lamp cocycle as in that note, now pairing exponents j to
2j in phases r→s=2r. Take r=3 in one coefficient slot and transport through
the time cycle, so r and s both range over {3,6,12,24,17}. In particular
the chosen phases avoid 0 and ±1. Denote the resulting time-invariant
matrix by A. Its initial normalized rank is positive, and its commutator
with z³¹ on a mismatched block has positive normalized rank, as in the
original cocycle. The wrong-color matrices A and zAz⁻¹ have zero
color-diagonal projection: the latter runs between distinct nonzero phases
r+1 and s+1, which have their phase as their color. The analogous assertion
holds for the transposed reversed pair on the dual bases.

Let K=1+εA, ε²=0. In the output define B=diag(K,…,K) on all 31 cosets.
Conjugate g',D',U' by B and keep Z,t' fixed. On nonzero new cosets the
lamp was scalar, so its only variation is the old missing cocycle on the
neutral coset. This obeys the old window and time relations. The new q
remains the fixed zero-coset projector by validation, so all generator
phase and color restrictions are respected. We check both projected affine
equations.

For this check conjugate all terms by B⁻¹. The old g',D',U' are restored.
The new Z is now the companion with wrap
ż=K⁻¹ z K=z+εh, h=zA−Az. Its 31st power has ż on each diagonal.
The root terms vanish throughout. For a nonzero input coset b, the sole
possible D residual is its (0,b) entry

    z^bD−ż z^{b−1}D=−εh z^{b−1}D.

Projection tests the old output color b, because the input new lamp is
scalar ω^b. Since z^{b−1}D has old phase b−1, a nonzero Az contribution
has output phase s with input b=r, and a nonzero zA contribution has
output phase s+1 with b=r+1. Either output phase is nonzero and differs
from b. Hence both contributions disappear in the required projection.

For input coset zero the unprojected residual is D−ż z³⁰ D ż⁻¹. The term
h z³⁰ D z⁻¹ vanishes because h is zero on phase 30. Up to the overall
sign, the remaining linear term is

    z³¹D (z⁻¹A−A z⁻¹)=D(A−zAz⁻¹).

Its required color-diagonal part is zero since D commutes with g and both
matrices in parentheses have zero color-diagonal projection. Thus every
projected D relation holds. For U, take the transpose of the D argument
on the dual bases with shift (z⁻¹)ᵗ, the dual companion, and gauge
1−εAᵗ. The transposed projected source/target cuts are exactly π_U and
its degree −1 relation. The reversed ordered phases and their +1 translates
are still nonzero and distinct. This gives precisely the proposed B
conjugation of U' on the original bases.

The resulting strict first-order deformation of the enhanced output
restricts to the old nonimage self-extension. The normalized input-to-output
comparison therefore still misses a degree-one class. As in the December 5
rank-limit argument a single finite perfect lifted adjunction with eventual
counit return would give an invertible counit on this normalized diagram.
This contradicts the comparison. Thus the stated genuinely spatial, colored
insertion preserves all finite marked Hom groups and still fails the
regular-target requirement.

## Finitely many commuting arithmetic dilations

Use the F₃₂ calibrated strong lamp chart, its four- and eight-site spatial
windows and its prescribed 31-fold insertion. The original time t multiplies
exponents by 2 and permutes five coefficient slots. Fix any finite list of
positive integers m₁,…,m_s prime to 31 whose residues belong to ⟨2⟩ in
F₃₁×. Adjoin commuting invertible times τ_i. In addition to their mutual
commutation and commutation with t, require their indicated action on the
coefficient slots and

    τ_i z τ_i⁻¹=z^{m_i},         τ_i g τ_i⁻¹=g^{1/m_i},

where the lamp exponent is taken modulo 31. The time with multiplier m may
be chosen as an actual field automorphism on the true modules: 2 generates
the whole inverse image of ⟨2 mod 31⟩ in (Z/31ⁿ)×, since ord₃₁(2)=5
and v₃₁(2⁵−1)=1. Thus ζ_n↦ζ_n^m gives a field automorphism on the inner
factor of F₃₂⊗_{F₂}F₂(ζ_n). These commuting actions fix the external
ground field. We use these true marks and this particular untwisted choice
of time actions.

Assume the chosen enhanced chart admits ordinary diagrams satisfying these
relations and the old spatial window relations (or their time transports).
We do not assume extra contiguous windows long enough to contain two
variable new lamps. Matrix inversions through the marks, including their
forward pullbacks, are allowed. The enhanced insertion is required on
underlying local diagrams and maps to restrict to the old lamp insertion.
For these extra times use their ordinary 31-coset actions: τ'_i maps
sector b to m_i b mod 31 by z^{⌊m_i b/31⌋}τ_i. Such formulas satisfy the
ordinary time relations since the two-stage carries give the integer
quotient for the product of the two multipliers. In particular each τ'_i
preserves the neutral new sector and there agrees with τ_i. Explicit
homotopies can be chosen in a model if needed; the obstruction requires
only that a proposed finite enhanced lift have these compatibilities.

Then no such finite smooth proper lifted adjunction has its left counit
invertible at all sufficiently high marks.

### Nearly equivariant seams on the full temporal orbit

Let H be the subgroup of the positive rationals generated multiplicatively
by 2 and m₁,…,m_s. It is free abelian of finite rank h, via prime
factorization. Rational multiplicative relations among the specified
multipliers act exactly as the identity on the actual marked modules.
Fix in one coefficient slot a unit phase r, say r=3, and put s=2r.
There are d=31^(n−1) monomial basis vectors in each slot. The H-orbit of
the basis **positions** of exponent r visits one phase per coefficient
slot, with d/31 positions in each. Indeed 32 acts transitively on the
positions of that phase and t acts transitively on the five slots. The
residue of any multiplier determines its permutation of the slots. The
same description holds starting at s. The equivariant bijection of the
underlying position sets is (slot,j)↦(slot,2j mod d).

For n≥2 the common position stabilizer is H_n={a∈H : a≡1 mod d}, with
denominators interpreted as units modulo d. The phase is a unit so a
return of exponents necessitates this congruence; it also gives the
correct coefficient slot as 31 divides d. These finite-index subgroups
are descending and their intersection is trivial: a fixed nonidentity
positive rational cannot equal 1 modulo every 31-power. Choose an integral
basis of H=Zʰ. In the Euclidean norm the length of a shortest nonzero
vector of H_n tends to infinity by finiteness of each bounded set.

We construct a common section of H/H_n which commutes with every fixed
generator off a proportion tending to zero. Let P_n be the Voronoi cell of
the origin for the lattice H_n in Rʰ, and choose a lattice representative
in P_n for every coset, breaking boundary ties arbitrarily. Its volume is
N_n=[H:H_n], and it contains the ball of radius R_n equal to half the
shortest-vector length. For a generator v, a representative x with x+v
not equal to the chosen representative of its coset must lie within
distance |v| of the boundary of P_n. To bound their number, place disjoint
unit cubes centered at these integral x. Their union lies between the
outer parallel body of P_n at distance c=√h/2 and its erosion by
|v|+c (boundaries may be ignored in measuring volume). Convexity and the
contained R_n-ball put the former inside (1+c/R_n)P_n and the latter
around (1−(|v|+c)/R_n)P_n once R_n>|v|+c. Thus the bad proportion is
at most

    (1+c/R_n)^h − (1−(|v|+c)/R_n)^h → 0.

The same section works for every member of the fixed finite list.

On each marked space, use its k-linear monomial H-action ρ_n. If x is
the chosen representative of a coset, send ρ_n(x)v_r to ρ_n(x)v_s,
where v_r,v_s are the initial power-basis vectors in the common slot.
These source vectors form a basis of the source orbit up to nonzero
scalars, so this defines an isomorphism onto the target orbit. Extend by
zero elsewhere, obtaining a matrix A_n. On every good position it
intertwines ρ_n(v) on source and target by the group law, including all
coefficient wrap factors. Hence the commutator with every τ_i and with t
has rank o(d). This proof treats the scalar holonomy of the local lines,
not merely their permutation actions. The coefficient idempotents commute
with A_n since the two positions of each matched pair have the same slot.

In contrast A_n fails to intertwine z³¹ on the initial (s,r) block.
The image positions in the two orders are 2j+62 and 2j+31. All coefficients
are nonzero, and after division by the first weighted permutation the
second gives a weighted cycle of length d/31. The kernel of their
difference has dimension at most one. Thus its rank divided by d stays
bounded below by 1/31−1/d. This argument is independent of the chosen
Voronoi sections.

### The output deformation

Pass to the normalized right-coefficient ring of the December 5 true-rank
limit. The resulting A commutes with all the times and coefficient slots.
At the neutral new coset conjugate the old variable lamp by 1+εA, with
ε²=0, leaving every other output operation fixed. In particular Z and all
the τ'_i are unchanged. The other first-level lamps are scalar. Thus the
old window relations remain satisfied and the relation with each τ'_i
holds since it preserves the neutral coset and commutes with A there.
Spatial windows transported by a time also keep their distinct residues
because every multiplier is a unit mod 31. The old hard pin is unaltered
since zero-color projection vanishes in the normalized ring. Invertible
matrices remain invertible over the square-zero thickening.

Upon forgetting the extra times the resulting strict first-order self-
extension is the missing old degree-one class: its restriction to the
identical Mackey translate is the wrong-color boundary of A in the weak
single-lamp cochains. A raw lift would have to commute with z³¹ on the
entire wrong-color block, contrary to the rank estimate. The old strong
cochains vanish in its nonzero phase differences, since any three
consecutive sites include two distinct fixed nonzero colors on some site.
Therefore the old insertion has no preimage. Compatibility after
forgetting the extra times rules out a preimage in the augmented
self-Hom comparison as well. A finite perfect left-adjoint counit that
returns the individual high marks would remain invertible on their
normalized right-coefficient diagram, by the finite-cell contraction
argument of the December 5 note. This would make the comparison invertible,
proving the claimed obstruction.

The argument does not treat arbitrary nonmonomial actions, noncommuting
arithmetic directions, extra long contiguous spatial relations, or a
pointwise transfer unrelated to the old insertion away from the marks.

## Canonical implications

The rank-one time relation and the projected Kummer maps preserve the marked derived comparisons, while their compatible finite lifts still miss a positive-rank degree-one class. The same obstruction survives finitely many commuting monomial time operations of the specified kind. An insertion with a different action on local diagrams remains open.
