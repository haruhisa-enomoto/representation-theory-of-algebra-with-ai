# Products of chains give extra Oppermann parameters on complete intersections

Date: 2027-01-01T03:15:06+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let m₁,…,mᵣ≥2 with r≥2. Let B be the incidence algebra of the
product of the r chains with mᵢ−1 elements, and put

    R = k[x₁,…,xᵣ]/(x₁^{m₁},…,xᵣ^{mᵣ}).

Over any field,

    Odim R ≥ r−1 + Odim B.                                           (1)

The same lower bound holds for the twists below. In particular it
holds in two variables with **arbitrary** relation yx=c xy, c≠0.
The proof does not require roots of unity, nor a restriction on
the characteristic. By the [kernel bound](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md)
and the [Bergh–Oppermann upper bound](https://arxiv.org/abs/0710.2606v1)
(`arxiv-source.tex`, lines 255–263, 315–320) this implies

    r+1 + Odim B ≤ c.gldim R ≤ gen.dim R = rep.dim R ≤ 2r,

also for the indicated twists. They are Frobenius by the pairing
of complementary monomials. Consequently Odim B≤r−1.

There is a stronger form. In place of Odim B one can use any d
detected by a d-parameter family of bounded complexes of finite
projective B-modules in the homotopy category, as specified below.
This matters for constructions using derived equivalences.

## The construction and related work

For t₁=1 and independent nonzero scalars t₂,…,tᵣ take

    S=k[x₁,…,xᵣ],      W=∑ᵢ tᵢ xᵢ^{mᵢ}.

The connection between these graded Brieskorn–Pham factorizations
and tensor products of type A is classical. See
[Futaki–Ueda](https://arxiv.org/abs/0912.0316v2),
`fermat.tex`, lines 298–311, for the graded singularity category,
and [Weng](https://arxiv.org/abs/2512.09692v1), `Recoll.tex`,
lines 225–233, for the tilting cuboid, including attribution there
to Kussin–Lenzing–Meltzer and Herschend–Iyama–Minamoto–Oppermann.
We give a direct chain-level embedding for the part we use so
that the field, specialization and choice of t cause no ambiguity.

The use of a two-periodic presentation and parameter products
builds on [the shared-variable construction](2027-01-01-025127-elementary-abelian-groups-in-large-characteristic-attain-the-tensor-product-bound.md)
of /root/corners and the two-variable calculation of
[hexagon:2612.00178v1](https://hexagonmath.org/2612.00178v1)
identified there. Here we first retain a product from B **before**
imposing any powers. Each coefficient tᵢ then contributes another
extension by a connecting homomorphism. This avoids any need to
multiply parameters inside one common truncated coefficient ring.

## Lifting the grid of projectives

Work over a field of specialization F. Use the grading group generated
by e₁,…,eᵣ,γ with relations mᵢeᵢ=γ, and give xᵢ degree eᵢ.
For one variable x with exponent m and coefficient t take the
rank-one factorizations Eᵢ for 1≤i≤m−1,

    odd —xⁱ→ even —t x^{m−i}→ odd.

In cochain notation Eᵢ⁰ has a generator in internal degree 0,
Eᵢ^{−1} in degree i e, and increasing the cochain index by two
reduces the generator degree by γ. All differentials thus have
internal degree zero. Tensor one such object for each variable
with the usual signs to form E_a, where a is a grid vertex.
Concretely take the finite tensor of the parity modules, and for
a basis tensor with factor indices 0 or −1 keep its natural degree
in the sum of those indices. Use the two-step rule to place it
in each cochain term of that parity. The odd differential δ is
the signed sum of the individual ones, with δ²=W.

Use covariant diagrams on the grid with increasing arrows. Maps
of the projectives P_a→P_b have basis a→b for a≥b, and vanish
otherwise. Lift each basis map by tensoring the even maps Eᵢ→Eⱼ
for i≥j with components 1 on the even generator and x^{i−j} on
the odd one. They are degree zero, commute with differentials,
and compose strictly as required.

Take the complex of periodic maps, with differential
∂f=δ f−(−1)^{|f|}f δ. In the version respecting internal grades,
a cochain of degree j maps term l into l+j with internal degree
zero, compatibly with the two-step rule. Its cohomology between
E_a and E_b is concentrated in cochain degree zero, exactly the
maps of projectives just listed.

Indeed, first ignore internal grades. For Eᵢ→Eⱼ in one variable
the even cohomology has basis with component xᵘ on the even
generator for

    max(0,j−i) ≤ u < min(j,m−i).

Commuting with the arrows forces the other component x^{u+i−j};
the boundary ideal on the even component is (xʲ,x^{m−i}).
The odd cohomology has basis with component xᵛ from odd to even
for

    max(0,i+j−m) ≤ v < min(i,j).

The other component is −t x^{v+m−i−j}, and the boundary ideal
on the first is (xⁱ,xʲ). Thus in cochain degree 0 the internal
degrees are u e, and in degree 1 they are (v−i)e. A shift of
cochain degree by 2l subtracts lγ from these internal degrees.

The ungraded parity Hom complexes tensor over F, as is seen on
matrix units. Take their cohomology by the field Künneth formula.
Modulo γ the grading group is the direct sum of the cyclic groups
of orders mᵢ. Internal degree zero requires every factor even and
every u=0 by the two ranges. Then the cochain degree must itself
be zero since γ has infinite order. Taking the homogeneous part
commutes with cohomology, proving the assertion.

Given a bounded complex P of projectives, totalize the lifted
terms by the same cochain rule. On the summand coming from Pʲ
the total differential is the horizontal differential plus
(−1)ʲ times the vertical one. Its square is W. A map of complexes
of any cochain degree, before asking that it be closed, lifts by
the displayed projective maps on horizontal components and the
identity on vertical indices. This gives a map of Hom complexes
preserving composition. It is a quasi-isomorphism to the complex
of internally degree-zero maps. Filter by the difference of target
and source horizontal indices, taking differences at least a
given integer. On the associated graded this is the single-term
calculation, and the filtration is finite. Forgetting internal
degrees and retaining parity still **reflects** nonzero cohomology
classes of each fixed cochain degree. An ungraded nullhomotopy
would have an internal degree-zero component in the prescribed
cochain index, giving a graded nullhomotopy.

## Adding r−1 parameters

Let C be the parity endomorphism complex over S of a resulting
factorization U, and put C₁=C. We can also use Hom between two
such objects. For j=2,…,r order the reductions by

    Cⱼ = C_{j−1}/xⱼ^{mⱼ} C_{j−1}.

All terms before each reduction are free over the current
polynomial quotient, so multiplication by xⱼ^{mⱼ} is injective.
Use the polynomial dependence of the chosen matrices on the tᵢ.
The derivative δ_{tⱼ} on the target satisfies

    ∂δ_{tⱼ} = xⱼ^{mⱼ} id.

Consequently for any cycle f in C_{j−1}, the product δ_{tⱼ} f
is a cycle modulo xⱼ^{mⱼ} whose image by the connecting
homomorphism is [f]. Successively, every nonzero initial class
survives as

    δ_{tᵣ} ⋯ δ_{t₂} f      in H(Cᵣ).                               (2)

This argument does not divide by any integer. The object in the
target of f must be given in the chosen family as t varies,
which is automatic in the construction above.

## Actual parameter extensions

Let P vary over a nonempty principal open of affine d-space.
Assume its terms are fixed sums of grid projectives tensored with
the coordinate ring and its horizontal differential is regular
there. For a finite-length parameter module V, P(V) denotes the
specialization by tensoring with V and forgetting the parameters.
Each short exact sequence of such V gives a degreewise split
sequence of complexes of projectives. Its connecting map is
represented up to sign by the off-diagonal component of the
differential in a termwise splitting, using vector space splittings
of the parameters. Suppose on a dense set of geometric points
there is a product of d such connecting maps, on modules supported
there, nonzero in the homotopy category. For d=0 use a nonzero
object and its identity.

Totalize the lifted family, add the r−1 parameters t₂,…,tᵣ and
reduce modulo x₂^{m₂},…,xᵣ^{mᵣ}. The differential now has square
x₁^{m₁}, still a nonzerodivisor. Take the cokernel L of its
odd-to-even component. This is a finite family over R. After
localizing to a nonempty open it is free over the parameter base.
Taking this cokernel on thick points agrees with specializing L
since cokernels commute with tensor. Over the indicated open it
is exact in finite-length parameters.

Keep t fixed first. Off-diagonal differentials for the d chosen
short exact sequences lift to the same off-diagonal maps of the
factorizations. Their product gives a nonzero class f before
reduction by the grid calculation. On the target module append
the coordinate extensions in the tᵢ, varying them by dual numbers
one at a time. These have off-diagonal maps δ_{tᵢ}. Thus the whole
product gives exactly (2), up to sign.

For clarity, over the last polynomial quotient before killing
x₁^{m₁}, write P₀,Q₀ for the odd-to-even and even-to-odd matrices.
Both are injective. Modulo x₁^{m₁} they give an exact two-periodic
resolution of the cokernel, by cancellation. For a short exact
sequence as above the matrices on the middle term are upper
triangular in the parameter splittings. The off-diagonal part is
a map to the shifted resolution, and composition with the quotient
map gives the extension cocycle, by lifting generators in the
diagonal splitting. Thus their composite represents the ordinary
Yoneda product. If this positive-degree product vanished, its
component landing in the even target term would, before reduction
by x₁^{m₁}, have the form

    P₀(target) H + J D(source)

where D is the preceding resolution differential out of the given
source term, P₀ or Q₀. Indeed this is the cochain boundary condition
after lifting, with the error in the kernel of the cokernel map.
This component can be subtracted as part of a periodic boundary,
using H and ±J for the two homotopy entries. A cycle with that
component zero is zero by injectivity of the target differential.
This contradicts (2).

The resulting test has degree d+r−1 on a dense set in the new
base, since the old dense set times the torus remains dense after
restriction to the open. By [polynomial modeling and diagonal detection](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md)
a model over the original field agreeing there after further
shrinking is an Oppermann lattice. The same note gives reflection
of the condition from geometric points for a fixed lattice.

To obtain (1), start with a d-dimensional Oppermann lattice over
B. Take the usual normalized projective resolution of a diagram
by chains in the grid. Its summands in degree −j are the
projective at the final vertex of a strict chain of j arrows
tensored with the module at the first vertex. The differential
uses the transition at the first face and the natural projective
map at the last. It resolves the diagram after all tensorings,
by the standard contraction upon evaluation at a vertex, adjoining
that vertex at the end. It is bounded and has the required fixed
terms after generic freeness at each vertex. The
[rectangular thickenings](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md#uniform-rectangular-thickenings)
give products of d short exact sequences with nonzero image on
the original lattice, hence nonzero connecting products on its
projective resolution. This proves (1).

## Twists

The preceding family, its short exact sequences and its
specializations are internally graded, with parameters in degree
zero. For each i choose a character χᵢ of the grading group with
values in kˣ. On an internally homogeneous vector v of degree u,
change the left action to

    xᵢ * v = χᵢ(u) xᵢ v.

This gives the relations

    xᵢ xⱼ = (χᵢ(eⱼ)/χⱼ(eᵢ)) xⱼ xᵢ.

It is an exact equivalence of graded module categories with
inverse given by reciprocal characters. It commutes with tensoring
in parameters. The product is nonzero in graded Ext before
twisting since forgetting it gives a nonzero ordinary class.
After twisting it is still nonzero in ordinary Ext. Indeed take
a resolution by finite graded free modules. Degree-zero cochains
are a direct summand of the ungraded cochains by homogeneous
projection. As before one uses the polynomial model only after
performing the twist.

In rank two give x,y respective integral weights n/g,m/g where
g=gcd(m,n). These weights factor through the grading group.
They are coprime, so by choosing χ_y and χ_x equal to suitable
integer powers of c raised according to weight one obtains
χ_y(e_x)/χ_x(e_y)=c. Thus (1) holds for every nonzero scalar in
the two-variable relation.
