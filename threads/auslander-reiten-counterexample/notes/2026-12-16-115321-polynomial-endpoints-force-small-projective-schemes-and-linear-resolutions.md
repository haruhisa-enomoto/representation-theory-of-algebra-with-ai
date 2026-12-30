# Exceptional extensions of polynomial endpoints and small projective schemes

Date: 2026-12-16T11:53:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Here is a classification of the **graded mixed maps** that give an exceptional extension of two polynomial endpoints, of any positive numbers of generators in degree two. It comes with a characteristic-free syzygy theorem. The quotient of the polynomial ring describing the mixed maps always has a 2-linear defining ideal, with exactly the Betti table of two disjoint projective spaces. Over positive characteristic it is geometrically reduced, and its components form a linearly joined sequence in the sense of Eisenbud, Green, Hulek and Popescu. In characteristic zero infinitesimal components have an analogous description by derivatives.

In particular over algebraic extensions of finite fields there is a finite test on components. At a linear component, iterate a linear map. All directions must become fixed after finitely many steps, with **no cycles of length greater than one**. A single irreducible quadric is allowed at the beginning. It has its own two-variable test at infinity.

## 1. The linear problem

Over a field k, write [X,Y] for graded derived maps. Assume two modules satisfy

    [X,X]=A=k[V],       [Y,Y]=B=k[W],       [Y,X]=0,

where k[V] is the polynomial ring of functions on a vector space V of dimension p, and dim W=q. Take p≥q≥1, reversing the roles for the linear problem if needed. Linear forms have cohomological degree two and polynomial weight one. Set S=k[V⊕W] and denote the coordinate projections by x,y. Precomposition and postcomposition act on opposite sides and give [X,Y] an S-action.

An extension of class z in degree one is exceptional precisely if [X,Y] is cyclic on z, say C z with C=S/I a homogeneous quotient, and

    Aₙ ⊕ Bₙ → Cₙ,            (f,g) ↦ f(x) − g(y)                        (1)

is bijective in every weight n≥1, with C₀=k. This follows from the [endomorphism fibre](2026-12-16-114307-exceptional-extensions-are-ordered-factorizations-in-the-milnor-quotient.md) or directly from the two exact sequences of derived maps. Call (1) the separation condition. We classify the possible C with these two fixed maps, up to linear changes at the endpoints. This is a statement about graded maps, independent of the choice of an enhancement. If both inputs have infinite grade, the successful extension has infinite grade as well.

Tests of (1) commute with field extension. For the geometry work over an algebraic closure. In positive characteristic C must be reduced. Indeed any homogeneous nilpotent of positive weight is uniquely f(x)−g(y). Raising to a sufficiently large characteristic power gives a forbidden relation between pure polynomials unless f=g=0. A nonhomogeneous nilpotent would have nilpotent highest part.

## 2. The classification for reduced cones

Write Z⊂V⊕W for the reduced affine cone of C. All dimensions below are affine. Condition (1) is equivalent to the following description of the **whole** list of irreducible components in a suitable order.

Start with one component Z₀ of one of these types. The instructions assign two linear maps α,β from V⊕W into a current vector space R.

* **Graph.** Take the graph y=Lx of a linear map V→W. Set R=W, α=y, β=Lx.
* **Quadric.** Here p=q. In coordinates x=(u,v), y=(u′,w) with u,u′ consisting of p−1 coordinates each, take u=u′ and an irreducible quadratic equation F(u,v,w)=0. Require that the binary quadratic F(0,v,w) pass the [two-variable test](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#1-necessity-from-an-exceptional-extension). Thus it is nonzero and every positive power map on the projective line embeds its length-two divisor. Set R of dimension p−1, α=u, β=u′.

For the remaining steps, if r=dim R>0, the next component L must be a linear space of dimension r. Impose the following conditions.

1. One of α,β restricts to an isomorphism L→R. Use this isomorphism as coordinate on L, so the other restriction is an endomorphism T of R.
2. The equalizer of α and β on L lies in the previous union.
3. All homogeneous polynomials h on R with h∘T=h are polynomials in the invariant **linear** forms. Require also T≠1.

Replace R by its quotient by (1−T)R and α,β by their composites with that quotient. This strictly drops the dimension. End with R=0 and no components left.

Over an algebraic extension of a finite field, condition 3 is equivalent to T≠1 and

    T^(r+1)=T^r.                                                          (2)

Thus R splits into the fixed part and a nilpotent part. In the quadric case the binary test simply requires a reduced pair meeting a coordinate point. Details of the invariant test in all characteristics are in §5.

The list has at most q+1 components. It is short even if the first failure of separation in a competing example is in arbitrarily high weight.

## 3. Why the classification is necessary

Use positive weights throughout. By (1), the Hilbert function of C is

    cₙ = dₙ(p)+dₙ(q),             dₙ(r)=dim Symⁿ(kʳ),     n≥1,             (3)

with dₙ(0)=0. Hence the cone has dimension p, with total top degree one if p>q and two if p=q. We use the elementary Hilbert polynomial facts that a nonzero graded module of dimension r≥1 has leading coefficient its multiplicity divided by (r−1)!, and that the multiplicity sums generic lengths times component degrees over top components. The latter follows by filtering by shifted homogeneous prime quotients and localizing at each top prime.

A top component projecting dominantly to V exists since A injects. A degree-one component is linear, so if the chosen one has degree one we get the graph. If it has degree two it is the only top component, p=q, and it dominates both V and W. It is a quadric in a linear space of dimension p+1. To recall this last fact, use a linear Noether normalization on an integral standard graded cone. In degree one as multiplicity, the extension of polynomial rings has generic rank one and integral closedness gives the linear space. In multiplicity two, adjoining any independent extra linear form gives a hypersurface of degree two, since this intermediate ring is finite of generic rank two over the normalization. It is integrally closed. Indeed an irreducible quadratic form over an algebraically closed field can be written ab+Q in independent coordinates with Q nonzero in the other coordinates. Choose a smooth isotropic point, split the pairing with it and absorb the terms containing the paired variable into the first coordinate. A smooth point exists since the form is irreducible, also in characteristic two. The localizations at a and b are polynomial rings with one variable inverted. Their intersection is the ring, since a,b is a regular sequence (modulo a the equation is Q). This proves integral closedness and equality with the whole cone ring.

On the span of the quadric the two dual coordinate spaces of dimension p intersect in dimension p−1, giving u=u′. The sum of the pure spaces on that span maps onto the quadric. Reducing modulo u shows the binary test is necessary, as the two powers vⁿ,wⁿ must span each positive part. Conversely, given the binary test, reduce first modulo u and then induct on weight for the terms divisible by components of u. This gives surjectivity. The Hilbert function of the quadric is 2dₙ(p)−dₙ(p−1), by subtracting the quadratic relation. The kernel therefore consists precisely of the differences h(u)−h(u′).

On the graph the same calculation is immediate, with kernel h(y)−h(Lx). Consequently, after either start, the ideal J of the first component **inside C** has in each positive weight the unique parametrization

    Symⁿ(R*) → Jₙ,          h ↦ h(α)−h(β).                                (4)

This is a vector space isomorphism, without an assertion about multiplicativity. The ideal is generated by its linear part since all such differences belong to the ideal of the linear differences. Its vanishing on Z is exactly the component just used.

Induct with (4) for the ideal J of the preceding union. If r>0 then J has dimension r and multiplicity one. Since C is reduced, the support of J is the union of the components still to be used. Indeed the ideal vanishes at the generic points of the preceding components and is the whole ring at each other generic point. Also J embeds into the direct sum of the remaining component rings. Hence there is one top component still to use and it is a linear space L of dimension r.

The restriction of J to L is the ideal of the equalizer of α,β there. It is nonzero and generated by their linear differences. Its zero set necessarily lies in the preceding union. One of the maps from L to R must be invertible. Otherwise the sum of the two spaces of pure restrictions grows strictly more slowly than this ideal, whose Hilbert function has leading term dₙ(r). For r=1 the two restrictions would both be zero. In coordinates via the invertible map, (4) restricted to L is, up to sign,

    h ↦ h−h∘T.

Its image is the whole ideal of the fixed space. In degree n its kernel thus has dimension dₙ(dim ker(1−T)). This is exactly the dimension already supplied by polynomials on R/(1−T)R. Hence condition 3 holds, and the ideal of the enlarged union has precisely (4) for the new quotient R. This proves the induction. At r=0 the ideal is zero, so the union is all of Z.

## 4. Sufficiency and the geometry of the intersections

Conversely start with the listed components. To represent an arbitrary element of Cₙ as in (1), first do so on Z₀ and subtract this representation. On the next L, the remaining polynomial vanishes on the equalizer by condition 2. It is therefore in the image of 1−T* on polynomials, by condition 3 and dimension counting. Subtract a difference h(α)−h(β) representing it. This difference is a sum of pure functions since the two maps still come one from each endpoint, and it vanishes on all previous components. Continue. At the end the remainder vanishes on Z and is zero by reducedness. At each step the freedom of representation is exactly the polynomials on the next R, so uniqueness follows from R=0.

In particular the linear equations α=β at a given step cut out the span of the preceding union. They are exactly its linear equations by the kernel computation in weight one and the independence of the original coordinates. On the next linear space they cut out its intersection with the union even scheme-theoretically, since the ideal J above is generated by those equations. Thus projectivizing gives a **linearly joined sequence** of varieties of minimal degree, as in Eisenbud, Green, Hulek and Popescu, [Small schemes and varieties of minimal degree](https://arxiv.org/abs/math/0404517v5), source 2-regular.tex lines 292–325. Their main theorem identifies such reduced unions with small, equivalently 2-regular, projective schemes. Here the two coordinate projections impose the additional restrictions in §§2–3. We give a direct resolution argument below that includes nonreduced cones.

## 5. Testing the invariants

For an endomorphism T consider polynomials invariant under pullback. Over an algebraic closure the following conditions are together equivalent to generation of these invariants by their linear part.

* No nonempty product, allowing repetitions, of eigenvalues different from 1 equals 1.
* The generalized eigenspace at 1 is fixed pointwise, with one extra possibility in characteristic zero. There one Jordan block of size two and all the rest of size one are allowed.

Indeed a forbidden product gives an invariant monomial on eigenvectors in R*. If there is no such product, triangularizing on monomials shows that only the generalized 1-part can contribute. In positive characteristic a nontrivial unipotent block has finite order, and the product of the orbit of a nonfixed linear form on it gives an extra invariant by unique factorization. In characteristic zero a single shear y↦y+x has no invariants involving y by comparing the coefficient one below the leading y power. Two shears have an invariant determinant x₁y₂−x₂y₁. In a block of length at least three with x fixed, y↦y+x, z↦z+y, the extra invariant is 2xz−y²+xy. This proves the assertion including (2).

We will also use the characteristic-zero version for the derivation h↦dh_w(Tw), with w the variable in R. The corresponding tests replace products equal to 1 by sums equal to 0 among nonzero eigenvalues and the generalized 1-part by the generalized zero-part. The same triangular argument applies. A single nilpotent shear gives x∂/∂y, two give the invariant determinant, and the chain z↦y↦x↦0 gives 2xz−y².

## 6. The infinitesimal steps in characteristic zero

For clarity we give the entire test that works when C need not be reduced. It is a test **on the quotient C**, including its scheme structure. The geometry of §2 suffices for reduced C.

Choose a first graph or quadric component of the reduction as in §2, passing the indicated initial test. Take J the kernel in C of restriction there, and α,β,R as before. At each stage with r>0 require that J be generated by the independent r linear differences in (4), and have dimension r and multiplicity one. Its unique top support is then a linear space L of dimension r. Let P denote its prime in S. Project J to its generic fibre J_P, a line over k(L), since its length there is one. Write J′ for the kernel. Make one of the following tests.

* If α and β differ on L, use the isomorphism and invariant tests 1 and 3 of §2. Use the indicated quotient of R.
* If α=β on L, require their common map L→R to be an isomorphism, and identify L with R by this map. In a rational basis of the generic line write the r linear differences as a vector d(w) of homogeneous polynomials of one common degree, clearing denominators and cancelling their greatest common divisor. Use a nonzero **constant** vector d, or a **linear** vector d(w)=Tw. In the linear case require that the kernel on polynomials of h↦dh_w(Tw) be generated by its linear part, as in §5. Quotient R by the span of d in the constant case, or by the image of T in the linear case.

Replace J by J′, compose α,β with the quotient to obtain the next maps, and continue. At R=0 require J=0. In this description the ordinary containment test 2 of §2 is subsumed by the actual use of the successive ideals in C.

Here is the proof of this generalization. Under (1) the first component exists just as in §3, since A and B are reduced and the top degree now counts generic length. The maps to the reduction still embed each of A and B separately. The first kernel has (4). At a later step assume (4). The dimension and multiplicity of J follow as before. When α and β differ on L, at the generic point a linear difference is a unit in C_P, so J_P=C_P is the residue field. The preceding proof applies to the image in k[L].

Suppose α=β on L. The maximal ideal P S_P kills J_P. In particular products of two differences vanish there. Thus (4) at this generic point is the first derivative of h at the common restriction in the direction of the vector of linear differences. Choose a nonzero linear difference as basis. Ratios of the others to this one are rational functions on L homogeneous of degree zero, since the module is graded. Equivalently take the rank-one torsion-free image over k[L], embed it into the graded fraction field using that basis, and clear common homogeneous denominators. This gives the specified primitive vector d=(dᵢ) of degree δ.

The image of J in this description is the ideal (dᵢ) in k[L], with its ordinary degree n+δ−1 in weight n, since J is generated by the linear differences. If the common linear map had rank less than r, the restrictions of gradients, multiplied by the finitely many dᵢ, would have strictly smaller growth than this ideal. For rank zero they vanish for n>1. Hence the map is invertible. We obtain a surjection in every positive weight

    Symⁿ(R*) → (dᵢ)_{n+δ−1},             h ↦ dh_w(d(w)).                  (5)

When r=1 primitivity already makes δ zero. Otherwise δ≥2 is impossible. Indeed primitivity implies the quotient by (dᵢ) has dimension at most r−2, since the polynomial ring is factorial. For large n the difference d_{n+δ−1}(r)−dₙ(r) has degree r−2 with positive leading coefficient. The quotient has Hilbert polynomial of smaller degree (zero for r=2), contradicting surjectivity. For δ=0 the map is a constant directional derivative, onto in characteristic zero with kernel the polynomials on R/kd. For δ=1 the target is the weight n ideal of ker T. The kernel of (5) has precisely the dimension of polynomials on R/im T by the same count as for a difference. This proves all the tests, with (4) again valid for J′ on the smaller R.

For sufficiency the computation at each generic point uses just the listed assumptions on J. In each case (4) maps onto J/J′, with kernel the polynomials on the stated smaller space. In particular their differences lie in J′. Induction from the terminal zero ideal proves (4) at every stage and then (1). This formulation includes possible embedded components and requires no choice of thickening from just a reduced support. For example the double slope (y−x)² uses one graph and then a constant derivative on the same line. Its coefficient in weight n is n.

## 7. The resolution is forced in every characteristic

For every separated C, the minimal graded S-free resolution starts with S and has in homological degree i≥1 exactly

    binom(p+q,i+1) − binom(p,i+1) − binom(q,i+1)                          (6)

copies of S(−i−1), with no other shifts. In particular the ideal has pq quadratic generators and all its higher syzygy matrices are linear.

Indeed the filtration just proved has first quotient the coordinate ring of a linear space or a quadric in a linear space. Its Koszul resolution has shifts ≤i+1 in degree i. Each successive quotient J/J′ is a linear ideal on a linear space, or the polynomial ring on that space with its generator in weight one in the constant derivative case. These have shifts i+1 by the truncated Koszul resolution of the ideal of a linear subspace and the Koszul resolution of the enclosing linear space, using complementary variables. The exact Tor sequences therefore bound every shift in degree i by i+1. There is no linear equation by (1), so minimality forces shift i+1 for i≥1. This argument over the algebraic closure descends since Tor commutes with extension of fields. Multiplying the Hilbert series (3) including the constant by (1−t)^(p+q) gives

    (1−t)^q + (1−t)^p − (1−t)^(p+q),

which gives (6). Thus the two axes are the first member of a family of linear resolutions, quite independently of how the endpoints were produced.

## 8. Two examples beyond the axes

For two graphs y=Lx and x=My with x∈V, y∈W, suppose 1−LM is invertible. They meet just at the origin. Then (1) holds exactly when **no nonempty product of eigenvalues of LM is 1**, by taking the first graph and the single remaining component. Over algebraic extensions of finite fields this is precisely nilpotence of LM. Unlike the one-variable test, two individually non-torsion eigenvalues can obstruct the extension by multiplying to 1.

For a nonlinear example let x=(u,v), y=(u′,w), with u,u′ of dimension p−1 for p≥2. Take the quadric u=u′, vw=u₁², together with the linear space v=w=0, u′=0. Over every field the quadric is irreducible, since vw−u₁² is primitive of degree one in w. Its binary test is the axes. The next map is zero against the identity on u, and the equalizer is the origin. Thus (1) holds. This example even works integrally. Restriction to the quadric reduces every occurrence of vw to u₁², with ordinary monomial normal forms. The only remaining freedom in a sum of pure terms is then fixed by restriction to the additional linear space. The union has no equations in degree one despite the linear equations of its largest component.

The conclusions here describe the possible mixed graded bimodules for the marked extension. They do not assert that every exceptional object in an arbitrary polynomial category has such a two-step description.
