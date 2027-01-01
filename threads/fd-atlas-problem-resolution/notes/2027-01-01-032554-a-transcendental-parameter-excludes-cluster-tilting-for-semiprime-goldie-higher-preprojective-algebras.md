# A transcendental parameter excludes cluster tilting for semiprime Goldie higher preprojective algebras

Date: 2027-01-01T03:25:54+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Statement

Let Λ be n-representation infinite over an algebraically closed
field k and let n≥2. Write

    Π=T_Λ Extⁿ_Λ(DΛ,Λ)

for its higher preprojective algebra. Use finite left modules for
Λ and grade Π by tensor degree. Write 𝒫, ℐ and ℛ for the
n-preprojectives, n-preinjectives and n-regular modules.

**Theorem.** Assume Π is semiprime and left and right Goldie,
for example semiprime and noetherian on both sides. Suppose Λ
is defined over a proper algebraically closed subfield F of k.
Then there is no n-cluster tilting subcategory of mod Λ.

More generally no additive summand-closed subcategory C between
𝒫∨ℐ and 𝒫∨ℛ∨ℐ can be covariantly or contravariantly finite
if all its indecomposable regular objects are defined over F.
Over an uncountable algebraically closed k this applies to
**every** such C having at most countably many indecomposable
regular objects. For the cluster tilting conclusion the field
condition is automatic if k has infinite transcendence degree
over its prime field.

The argument concerns the approximation property. It uses the
full preprojective algebra and does not assume that Π is finite
over a central subalgebra. It also produces a test for arbitrary
fields at the end of the note.

## The modules and a necessary embedding

We use the conventions and results of
[Herschend–Iyama–Oppermann](https://arxiv.org/abs/1205.1272v1)
(HIO, arxiv-source.tex lines 864–922, 967–1031, 1307–1348).
Write νₙ for the derived Serre functor followed by [−n]. Then

    P_j = Π_j = νₙ^(−j)Λ,          I_j = D Π_j = νₙ^j DΛ,

as left modules for j≥0, using the right action on Π_j for
the dual. They additively generate 𝒫 and ℐ respectively.
For i,j≥0,

    Hom_Λ(P_i,P_j) ≅ Π_{j−i}

by right multiplication, using zero for negative indices.
These identifications also follow directly from the derived
tensor expression for νₙ⁻¹. Indeed its value on Λ is concentrated
in degree zero with bimodule Π₁, so νₙ⁻¹ is derived tensor by
Π₁. Its positive powers on Λ are modules, giving the displayed
products. Applying the equivalence to maps out of Λ gives the
description of maps between P_i,P_j for i≤j. For i>j the
vanishing follows from νₙ^s Λ being a module shifted by [−n]
for s>0. The opposite algebra gives the dual descriptions and
has preprojective algebra Πᵒᵖ by dualizing the defining bimodule.

For a finite module Y set

    Q(Y)=Π⊗_Λ Y,           Q(Y)_j ≅ D Hom_Λ(Y,I_j).

If Y is in ℐ this graded module is finite-dimensional, by
the opposite version of the Hom calculation. If Y is in ℛ,
then Hom_Λ(Y,𝒫)=0. By adjunction this gives

    Hom_Π(Q(Y),Π)=0,                                           (1)

even without preserving degree. Also Q(Y) is finitely presented,
by applying Q to a finite presentation.

Take a homogeneous element f of degree d>0 which is a
nonzerodivisor on both sides. Form

    X = coker(Λ → P_d),             x ↦ x f.

By right multiplication in the Hom formula, Hom_Λ(X,𝒫)=0.
Any left approximation of X by C may therefore be taken with
target R⊕I where R is in C∩ℛ and I∈ℐ. Applying D Hom_Λ(−,I_j)
gives injections in all degrees. It follows that the map

    Q(X) → Q(R)                                                (2)

is injective in all sufficiently high degrees, and

    Q(X)_j = Π_{j+d}/Π_j f.                                    (3)

The last formula follows from multiplication
Π_j⊗_Λ Π_d≅Π_{j+d} in the tensor algebra. In particular (2)
is an injection on the entire tail as a graded left module.
This conclusion uses only a single left approximation.


## Finding a parameter in the graded quotient ring

We give details of a ring observation used to construct f. Let B
be a nonnegatively graded, locally finite F-algebra over an
algebraically closed F. Assume that B is semiprime left and right
Goldie, has no nonzero finite-dimensional graded right ideal, and

    dim_F B_j → ∞    as j→∞.

Here the Goldie conditions mean finite uniform dimension and the
ascending chain condition on annihilators on the indicated sides.
Write H for the classical quotient ring. We use the ordinary
Goldie theorem that the nonzerodivisors on both sides give a
left and right Ore localization which is semisimple artinian for
such a B. Call a nonzerodivisor on both sides regular in this
section.

**Lemma.** There are homogeneous a,b of the same positive degree
such that a is regular and b a⁻¹ in H is transcendental over F.

First, any graded right ideal J meeting every nonzero graded right
ideal nontrivially contains a homogeneous regular element of
positive degree. Here is a proof. Every nonzero graded right ideal
L contains a homogeneous u of positive degree such that
uB∩ann_r(u)=0. Choose a nonzero homogeneous x in L of positive
degree with maximal right annihilator among these elements. Such
an x exists because of the finite-dimensional ideal exclusion
and the annihilator condition. Take homogeneous y with xyx≠0,
possible by semiprimeness. Then ann_r(xyx)=ann_r(x), so xy
acts injectively on xB by left multiplication. Take u=xy.

Choose such elements u in J, then in J intersected with the common
right annihilator of the elements already chosen, for as long
as this annihilator is nonzero. Their generated right ideals
are independent and their sum is disjoint from the current
common annihilator. Indeed this holds inductively since the
new right ideal is in the old annihilator and is disjoint from
the new one. Finite uniform dimension forces termination. Raise
the elements to positive powers giving a common degree. Their
annihilators do not change, by injectivity on the right ideals
just proved. The sum of the powers therefore has zero right
annihilator. It is invertible in H, since its right annihilator
in H remains zero by clearing right denominators, and H is
semisimple artinian. This proves the assertion.

The homogeneous regular elements admit common homogeneous right
denominators. Indeed for regular homogeneous a,a′ the right ideals
aB,a′B are essential since each is isomorphic to B as a right
module and B has finite uniform dimension. Their intersection is
graded and essential, so contains a homogeneous regular element.
Its right factors after a and a′ are homogeneous and regular,
as can also be seen in H. For homogeneous b of the same degree
as a the graded right ideal

    {v∈B | b v ∈ aB}

is essential by taking the preimage of the essential right ideal
aB under left multiplication by b. Thus one can also write
a⁻¹ b = w v⁻¹ with v homogeneous regular and w of its degree.
For products of two degree-zero fractions, first put the fractions
over the same denominator and then use this last calculation
on the two inner factors. These observations show that

    H₀ = {b a⁻¹ | a homogeneous regular, b of its degree}

is a subalgebra of H.

In fact H₀ is von Neumann regular. Given b as in the display,
take a graded right ideal J maximal disjoint from bB. Then
bB⊕J meets every nonzero graded right ideal, so contains a
homogeneous regular element u=b y+z with z∈J, y homogeneous
of the needed degree. One may take the degree large enough
by taking a power. Write u⁻¹ b=v w⁻¹ by ordinary right Ore
localization. Since u v=b w∈bB, we have z v=0 and hence
b y u⁻¹ b=b. For h=b a⁻¹ this gives

    h (a y u⁻¹) h=h,             a y u⁻¹∈H₀.

Thus H₀ is semisimple artinian. Indeed the number of nonzero
orthogonal idempotents is bounded by the corresponding bound
in H. Split 1 into primitive idempotents in H₀. Each of their
right ideals is simple, since a nonzero element generates a
direct summand by von Neumann regularity.

For any fixed homogeneous regular c in positive degree l,
the subspace B_{jl} c^(−j) of H₀ has unbounded dimension as
j increases. So H₀ is infinite-dimensional over F. If all
its elements were algebraic over F, each division ring in its
matrix decomposition would consist of scalars, since every
polynomial over F splits. This would give finite dimension.
A transcendental element therefore exists in the indicated
fraction form. Its denominator may be taken of positive degree
by multiplying numerator and denominator on the right by c.


## The parameter test

Write Λ₀ for the given F-model and B for its higher preprojective
algebra. The defining n-representation infinite conditions descend
to F. Indeed the global dimension bound follows by Ext base
change, and the same applies to concentration in degree zero of
the successive derived tensors. A product decomposition would
also persist after extension. We have Π=B⊗_F k. The semiprime
Goldie conditions descend to B. A nonzero nilpotent ideal would
remain such an ideal. Independent ideals remain independent under
scalar extension, and ascending chains of annihilators extend to
such chains with the same strict inclusions. For the latter one
may take annihilators of whole subsets of B on either side,
since writing a vector in a basis of k over F makes the
annihilator condition coefficientwise.

There are no nonzero finite-dimensional graded right ideals of B.
Indeed for nonzero homogeneous x, multiplication x B_j cannot be
zero, by the Hom formula over the opposite algebra applied to
the right linear map of right modules given by left multiplication
by x. Also dim_F B_j tends to infinity. The P_j are rigid modules
with pairwise disjoint indecomposable labels by HIO, and there
are only finitely many rigid modules in each dimension over an
algebraically closed field. Each such orbit is open on a component
of the corresponding variety of representations, by the tangent
space calculation for first extensions.

Take a,b as in the lemma and t∈k transcendental over F. Set

    f=a+t b,                    h=b a⁻¹ ∈ H.

This f is regular in Π. Indeed over F[t] multiplication by f on
either side is injective by looking at the lowest power of t,
since a is regular. Pass to F(t), then k. We will use that

    s a^m ∉ Π f     for every regular s∈B and every m≥1.        (4)

Otherwise s a^m=p(t) f for p(t)∈B⊗_F F(t), by faithful flatness
of the linear equation over F(t). In H⊗_F F(t) this gives

    1 = (s a^{m−1})⁻¹ p(t) (1+t h).

Expand into Laurent series with central variable t. The inverse
of 1+t h has coefficients (−h)^i for i≥0. On the other hand
the coefficients of (s a^{m−1})⁻¹ p(t) lie in a finite-dimensional
F-subspace of H, because an algebraic tensor is a finite sum
of pure tensors. This contradicts the transcendence of h and
proves (4).

Suppose a left approximation of the corresponding X exists as
in (2), and write R=R₀⊗_F k. Then Q(R) is the extension of the
finitely presented left B-module V=B⊗_{Λ₀}R₀. We have

    Hom_B(V,B)=0,                  H⊗_B V=0.

The first follows by (1) and scalar extension. For the second,
any nonzero module after localization would have a nonzero
map to H by semisimplicity. Its restriction to V would be
nonzero and one could clear common right denominators on a
finite set of generators, contrary to the first vanishing.
Thus any finite set of vectors in V is killed by a common
regular element s of B on the left, by the criterion for
vanishing in an Ore localization and common left denominators.
The same is true for any one vector of V⊗_F k, by taking the
finite list of its coefficients in V.

Choose m with (m−1)d sufficiently large for the injection (2).
The image of the class of a^m in (3) is killed by some such s.
All degrees of s times this class remain in the range of
injectivity. This contradicts (4). Thus there is no left
approximation. The corresponding assertion on the right follows
by k-duality and the argument for the opposite algebra.

For an n-cluster tilting subcategory the inclusions between
the two stated subcategories follow from the [higher
translation argument](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md#consequence-for-cluster-tilting).
Every object is rigid, hence has a model over F. Indeed the
open orbit on a component meets its dense set of F-points since
the varieties and their components are defined over this
algebraically closed field. Finally, for uncountable k and a
countable list of regular modules one can include the coefficients
of all their action matrices and those for Λ in a countable
algebraically closed subfield. With only the coefficients for Λ,
the same procedure leaves a proper subfield even over countable
k of infinite transcendence degree. This proves the theorem.


## Geometric version over fields which need not be algebraically closed

Let k₀⊂k with k/k₀ transcendental. Suppose Λ has a k₀-model
Λ₀ such that its extension to the algebraic closure F of k₀
is n-representation infinite, with semiprime left and right
Goldie higher preprojective algebra B over F. Then n-cluster
tilting is still impossible over k.

Here take an algebraic closure Ω of k containing F, and take
t∈k transcendental over k₀, hence over F. If base change splits
Λ into finitely many components, the same argument applies as
long as the stated hypotheses hold over F on the chosen component,
the others have the same n-representation infinite property, and
the original Λ is n-representation infinite. We explain the
argument in the single-component case. In the split case one
can use the same proof with the tester supported on that component,
projecting all calculations over F and Ω to the chosen factor.

The parameter test constructing X and obstruction (4) holds
over Ω with the same a,b in B. The module X is already defined
over a finite extension k′ of k inside Ω, by retaining the
finitely many coefficients defining f, and in the split case
the central idempotent. Denote that model by X′. For a putative
n-cluster tilting C over k, take a left C-approximation of
the restriction of X′ to k, with target C₀. After extension
to k′ the resulting map induces a map

    X′ → C₀⊗ₖ k′

universal for maps into I_j⊗ₖ k′ for every j. Indeed use
adjunction of restriction with coinduction Homₖ(k′,−),
identified with scalar extension since Dₖ k′≅k′ as a k′-module.
This identification uses any nonzero linear functional, so
separability is unnecessary. Surjectivity on these Hom spaces
persists over Ω.

Each indecomposable regular summand of C₀ becomes a regular
module over Ω by the Ext conditions for regularity and flat
base change. It is rigid and has an F-model by the same open
orbit argument. Preprojective and preinjective summands remain
in those classes by their definitions. Consequently the map
over Ω still yields the forbidden tail injection (2). For the
construction of the P_j and I_j the global dimension bound over
k follows from that over F, since after passing to Ω the simples
of the algebra over the algebraically closed F remain all the
simples. The remaining vanishing and concentration statements
follow by faithful flatness. This proves the geometric version.


## An all-field test using the Auslander condition

There is another way to contradict (2). Let k now be any field,
Λ n-representation infinite and n≥2. Assume both of the following.

* Π has a homogeneous nonzerodivisor of positive degree on both
  sides. This holds for semiprime left and right Goldie Π by the
  first part of the ring argument, which uses no condition on k.
* For each finitely presented graded right Π-module V with a finite
  resolution by finite graded projectives and each finitely generated
  graded submodule U of Extⁿ_{Πᵒᵖ}(V,Π) one has Ext¹_Π(U,Π)=0.
  This follows, for example, from the Auslander condition on the
  right since n≥2. Ext here includes maps of all internal degrees.

Then **no** subcategory C between the stated bounds is covariantly
finite, without any cardinality hypothesis. The opposite Auslander
condition similarly excludes contravariant finiteness. In particular
a semiprime Auslander-regular Π excludes n-cluster tilting over
any field. Here Auslander-regular includes two-sided noetherianity.

First, for a finite-dimensional graded left Π-module Z we have

    Extⁱ_Π(Z,Π)=0      for i≤n.                                (5)

We recall a direct calculation to avoid any restriction on the
ground field. By filtering by degrees we need only take a finite
Λ-module Y placed in degree zero. Use the triangle

    Π ⊗ᴸ_Λ Π₁ ⊗ᴸ_Λ Y → Π ⊗ᴸ_Λ Y → Y →

with Π₁ placed in internal degree one on the left. Indeed in
every positive degree the first map is an isomorphism by the
derived multiplication Π_j⊗ᴸ_Λ Π₁≅Π_{j+1}, and the degree-zero
part gives Y. This is also the result of tensoring the sequence
for the positive-degree ideal of the tensor algebra with Y in
the derived sense.

Apply derived Hom into Π with maps of internal degree r.
For r≥0 the first map induces the equivalence

    RHom_Λ(Y,Π_r) → RHom_Λ(νₙ⁻¹Y,Π_{r+1})

on cohomology by applying νₙ⁻¹, so nothing remains. For r<−1
both terms vanish. For r=−1 only the second Hom complex occurs.
It is RHom_Λ(Y,νₙΛ)=RHom_Λ(Y,DΛ[−n]), concentrated in
cohomological degree n, and contributes in degree n+1 in the
triangle. This proves (5).

Now take the homogeneous nonzerodivisor f in the first assumption,
and write L=Π/Π f. Then Ext¹_Π(L,Π)≠0 by the two-term free
resolution, since the image in the dual differential misses 1.
Every sufficiently high tail of L still has nonzero Ext¹ into
Π by (5) applied to the finite-dimensional quotient. Such tails
are finitely generated, by generation of the tensor algebra in
degrees zero and one.

On the other hand, for R regular in the representation-theoretic
sense, Q(R)=Π⊗ᴸ_Λ R because every νₙ^(−j)R is a module.
It therefore has a finite resolution by finite graded projectives.
Its derived dual has cohomology only in degree n. Indeed by
adjunction the groups to check are Extⁱ_Λ(R,Π_j), and they
vanish in all other degrees by the HIO perpendicular and Hom
formulas above. By dualizing the resolution twice we get

    Q(R) ≅ Extⁿ_{Πᵒᵖ}(Extⁿ_Π(Q(R),Π),Π),

where the inner Ext likewise has a finite resolution by finite
graded projectives. Thus the second assumption forbids a graded
submodule isomorphic to any shifted tail of L. This rules out
(2) by (3) and completes the proof.
