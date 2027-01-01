# Rigid presentations in odd characteristic and the sixteen-point blowup

Date: 2027-01-01T01:21:51+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Scope

Let k have odd positive characteristic. As in the [Kummer obstruction](2027-01-01-004731-rigid-presentations-and-points-on-kummer-surfaces.md)
let Λ=A₁⊗ₖA₂ for two canonical algebras of type (2,2,2,2) with
four distinct k-rational marks on each line, and Γ=Λ⋉DΛ.
Neither algebra has a 2-cluster tilting subcategory if either of the
following holds.

* k has positive transcendence degree over the prime field.
* k has characteristic three and the marks on each line are
  projectively equivalent to ∞,0,1,−1. This includes the finite
  fields of characteristic three and their algebraic closure.

The first case extends the ramification argument. The second uses a
stronger geometric restriction on rigid complexes coming from these
algebras. In the second case one may take **any** pair of unmarked
points s,t with t outside the orbit of s under PGL₂(𝔽₃), after
normalizing the marks, as an obstruction to a resolution by two
rigid terms over Λ or by two jointly rigid terms over Γ. Here the
ordinary 36-dimensional module is taken over a finite extension of
k containing s,t, with restriction of scalars if necessary. In
particular over 𝔽₃ take s of degree two and t of degree three,
both inside 𝔽_{3⁶}. The corresponding tester restricted to 𝔽₃ has
dimension 216.

## Compatibility with positive characteristic

Write K for an algebraic closure of k. In the cited proof, the double
covers Eᵢ of the two lines, the actions of G={±1}² on B=E₁×E₂
and its diagonal subgroup H, and the blowup and quotient

    B ←ᵖ B̃ →ᑫ Y = B̃/H

all apply over K. The group orders are invertible. In particular the
invariant pushforward calculations, the Serre duality decomposition,
and the vector bundle proof of full faithfulness using the negative
eigenspace at a blown-up point are unchanged. So we still have a
triangle functor from Dᵇ(mod Λ_K) to Dᵇ(coh Y) carrying rigid
complexes to rigid complexes and an ordinary point module to the
sum of the two skyscrapers above the pair of unmarked points.
The arguments on rigid sheaves on the smooth K3 surface Y, using
Serre duality, Riemann–Roch, adjunction and the local double dual,
are valid in this characteristic. In particular each cohomology
sheaf of a rigid complex is rigid, with locally free torsion-free
quotient and with no nonzero subsheaf of finite length.

The use of an Euler derivation to produce a grading over Γ in
characteristic zero can be replaced as follows. If U is rigid over
K, then all its twists by λ∈Kˣ, scaling degree j by λʲ, are
isomorphic to U. Indeed the orbit of a rigid module in the
representation variety is open, by the tangent space description
of self-extensions, so the stabilizer of the isomorphism class in
the multiplicative group is open and hence all of it by
irreducibility. Work first over an algebraically closed extension
with an element λ of infinite order. Rigidity persists. The linear
isomorphism h satisfying

    h(ua)=λʲ h(u)a                  (a homogeneous of degree j)

is invertible, and multiplication by a carries the generalized
μ-eigenspace to the generalized λʲμ-eigenspace. Choose one
representative for each orbit under λ of the nonzero eigenvalues
in the ambient multiplicative group and assign degrees by integer
exponents from that representative. This gives a grading. To
descend existence of a grading to K, specify the same finitely many
degrees and dimensions, and impose the corresponding zero matrix
blocks after an invertible change of basis. This is a finite
polynomial system with an inverse matrix variable. A solution over
the larger field gives a solution over K since K is algebraically
closed. The homogeneous component argument of the Kummer obstruction
now applies: a jointly rigid presentation over Γ_K of a degree-zero
inflation gives a triangle with two rigid terms in Dᵇ(mod Λ_K).

In descending the tester to k we also allow an inseparable finite
extension L/k of definition. After restriction to k and extension
to K the tester is filtered by ordinary point modules for the
various embeddings L→K, including the chosen one. Indeed tensor
with a composition series of the Artin ring L⊗ₖK, using freeness
of the extended tester over this ring. After the triangle functor
to Y we still have a zero-dimensional sheaf containing the chosen
point in its support, by extension closure and the cohomology long
exact sequence. The local obstruction only needs such a support
point where all cohomology sheaves of both rigid terms are locally
free. The kernel of a right approximation would belong to the
2-cluster tilting subcategory just as in characteristic zero.

## Positive transcendence degree

For a K3 surface over K, the automorphism group is finitely generated
and has finitely many orbits on classes of smooth rational curves by
[Lieblich–Maulik](https://arxiv.org/abs/1102.3377v7),
arxiv-source.tex lines 603–619. Each such curve is the unique
irreducible representative of its class by its negative square.
In spreading out the surface, representatives, generators and
inverses, an initial point in the required open and étale
coordinates there, take a finitely generated subfield of K
containing the data **and at least one transcendental element**.
An integral normal finite type model over the prime field still
has dimension at least one after any shrinking. Use a discrete
valuation at a codimension-one point of this model. The argument
with t⁴ a uniformizer of the original discrete valuation ring and
coordinates t²,t³ now works verbatim: all translates have smooth
special fiber, while substitution into a local equation with
nonzero relative linear term cannot give zero modulo t⁴. Hence a
point on no smooth rational curve exists in the unbranched open.
The preceding compatibility proves the first assertion.

## An additional restriction on torsion

This section works in every characteristic different from two.
Write σ for the involution on Y induced by the first sign alone,
and let π:Y→Z=Y/⟨σ⟩. Then Z is the blowup of ℙ¹×ℙ¹ in the grid
of sixteen pairs of marked points. Indeed off that grid we simply
have the quotient by both signs. At a grid point choose odd local
parameters u,v on the two double covers. On the chart v=uw the
quotient of the blowup by both signs has parameters u²,w²,
which is exactly the corresponding blowup chart in the quotient
coordinates u²,v². The other chart is the same with the variables
exchanged. This identifies the quotient morphism to the blowup
(the ideal of the grid becomes locally principal) and shows π
is a finite double cover branched along the eight strict transforms
of marked fibers.

Every complex in the image on Y is isomorphic to its pullback by
σ: the original object is G-equivariant and both the blowup and
the operation of taking H-invariants respect the residual action.
Let F be any of the rigid cohomology sheaves of such a rigid image.
For a component D of its torsion take the largest subsheaf U supported
on D∪σD. This has nonzero generic length on D and is σ-invariant
up to isomorphism, so it has the same generic length on σD. Its
quotient in F has no nonzero subsheaf supported on that union.
Mukai's lemma in the cited proof therefore gives rigidity of U.
Riemann–Roch on Y yields

    −c₁(U)² = χ(U,U) = 2 dim End(U) > 0.

The divisor c₁(U) is a positive rational multiple of π*π(D),
where π(D) denotes the reduced image curve. This follows from the
orbit description of the components over π(D), allowing also
ramification multiplicity two. Thus **π(D) has negative square on
Z**, by the projection formula. Consequently any ordinary point
of Z outside all negative curves gives the two-term obstruction:
the rigid cohomology sheaves are locally free at its inverse images.

## The characteristic-three grid

Normalize both sets of marks to ℙ¹(𝔽₃). The blowup Z is the Coble
surface of type MII studied by Dolgachev and Kondō. See
[Kondō](https://arxiv.org/abs/2102.00591v2), CobleFinal.tex lines
1630–1638, 1694–1706 and 1854–1859 for the quotient, configuration
and attribution. Here is a short direct proof of the negative-curve
list needed here.

The eight marked fibers, sixteen exceptional curves and strict
transforms of all 24 graphs of elements of PGL₂(𝔽₃) have squares
−4, −1 and −2 respectively. The graphs realize all permutations of
the four marks, since a projective transformation is determined by
three distinct points and PGL₂(𝔽₃) has order 24.

Suppose C is any other irreducible curve of negative square.
Let B₀ be the sum of the eight marked strict transforms. Its class
is −2K_Z by the blowup formula. Thus B₀·C≥0, and adjunction gives

    −2 ≤ C² + K_Z·C = C² − (B₀·C)/2.

Since C² is a negative integer we have B₀·C≤2. Write a,b for the
intersection numbers of the image curve on the product with fibers
of the two projections and M=(mᵢⱼ) for its nonnegative multiplicities
at the grid. The row deficits a−∑ⱼmᵢⱼ and column deficits
b−∑ᵢmᵢⱼ are all nonnegative by intersection with the corresponding
marked fibers on Z. Their total is B₀·C and the difference of
their two sums is 4(a−b). Hence a=b=t>0. Either all deficits
are zero or exactly one row and one column have deficit one.

In the latter case add a unit at the intersection of that row and
column. In the former case do nothing. The resulting matrix N≥M has
all row and column sums t. It is a sum of t permutation matrices.
Indeed the positive entries support a perfect matching by Hall's
condition, since the full row sums on any row subset cannot fit in
fewer columns. Subtract the matching and repeat. For every permutation
matrix P, intersection with the corresponding graph gives

    ∑ᵢⱼ mᵢⱼ Pᵢⱼ ≤ 2t.

It follows that ∑mᵢⱼ² ≤ ∑mᵢⱼ Nᵢⱼ ≤ 2t², contradicting
C²=2t²−∑mᵢⱼ²<0. This proves the entire list. A pair of unmarked
points not related by any of the 24 transformations misses that list.
In particular, elements of degrees two and three over 𝔽₃ cannot
be related since an invertible rational transformation over 𝔽₃
preserves the generated field. This finishes the proof.
