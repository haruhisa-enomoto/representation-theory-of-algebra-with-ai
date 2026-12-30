# A missing extension class can force the quotient by projectives and injectives to vanish

Date: 2026-12-24T02:55:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use a split basic directed finite-dimensional algebra A over an
arbitrary field k. Let F=J⊗_A− be an exact matrix substitution
on left modules with strictly positive multiplicity matrix T. Thus
J is a bimodule, finite projective and a generator on the right.
Write J^r=Hom_{Aᵒᵖ}(J,A), D for k-duality, and Aᵉ=A⊗ₖAᵒᵖ.
Consider the **ordinary** algebras

    R_m = A⋉J^m       (m≥1)

where the ideal J^m is the m-fold tensor power over A, given
square-zero multiplication in R_m. In particular F^m is exact.
These algebras are distinct from the ordinary Gorenstein symmetry
counterexamples obtained by lifting F to a dg category.

**Theorem.** For each of the following inputs and every m≥1,
Δ_{R_m}=0. All Gorenstein-projectives are projective and all
Gorenstein-injectives injective on either side, in arbitrary
dimensions. Every finite module is generated from the regular
module and its dual under summands and two out of three in
short exact sequences. The algebras are virtually Gorenstein.

* The [three-vertex embedding](../../gorenstein-symmetry-counterexample/notes/2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md)
  with all its multiplicities equal and greater than one.
* The original [five levels with the terminal binary sum](../../gorenstein-symmetry-counterexample/notes/2026-12-16-180609-a-padded-equation-forces-infinite-third-extensions-in-the-five-levels.md).

For these and indeed all the inputs of the first paragraph the
left little and big finitistic dimensions of R_m are both gldim A.
This last statement requires no full faithfulness.

We use the two earlier constructions at their proved/agent status.
For the ordinary singularity categories of the second example at
m=1 see [the two limits](../../gorenstein-symmetry-counterexample/notes/2026-12-16-133220-the-two-singularities-of-a-square-zero-extension-give-the-two-limits.md).
In particular vanishing of Δ here is compatible with the occurrence
of the entire infinite predecessor ring in the graded right
singularity category.

## 1. The part of the diagonal that suffices

Take

    E = J^r⊗ᴸ_A J,                 ε : E → A

with ε evaluation. Its tensor action on the right is the counit
of −⊗ᴸ_A J and its right adjoint, evaluated on the regular module.
If cone ε generates the perfect right modules after forgetting its
left action then Δ_{R₁}=0 by [the quotient formula](2026-12-24-025337-forcing-an-adjunction-to-be-an-equivalence-computes-the-quotient-by-projectives-and-injectives.md).
It suffices that E have the free bimodule A⊗ₖA as a summand
in strictly positive homological degree b, written (A⊗ₖA)[b].
Indeed any map from this summand to A is zero by negative Ext,
so the cone contains a further shift of the summand.

Having this free summand also suffices for **all** R_m. For each m
the dual of J^m is (J^r)^m, by finite projectivity, or by iterating
the adjunction. The derived tensor powers here are ordinary since
J is projective on the right and J^r on the left. Tensor the
summand of E on the left with (J^r)^{m−1} and on the right
with J^{m−1}. This gives a summand

    ((J^r)^{m−1}⊗ₖJ^{m−1})[b]

of the corresponding E for J^m. It contains the free bimodule
shift since both outside factors are projective generators on
their respective sides and A is basic. The consequences of Δ=0
are [the counting and duality results](2026-12-24-002328-how-large-a-minimal-approximation-must-be.md)
and [the orthogonal criterion](2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md).

## 2. Global dimension two

Here is a general calculation. Suppose gldim A≤2 and F is fully
faithful with extension-closed image. Put N=fib(ε). Then

    N ≅ M[2]             for a finite projective A-bimodule M.           (1)

For simples S_i,S_j and Euler matrix H with entries
H_{ij}=χ_A(S_i,S_j), the multiplicity of A e_j⊗ₖ e_i A in M is

    (Tᵗ H T − H)_{ij}.                                                  (2)

Indeed for any finite left modules X,Y the map

    RHom_A(X,Y) → RHom_A(FX,FY) ≅ RHom_A(E⊗ᴸ_A X,Y)

is induced by ε, by the adjunction for J^r. It is bijective
through degree one and injective in degree two. For injectivity,
if the splice of two short extensions becomes zero then the
first extension class lifts across the middle of the second
in the usual Ext exact sequence. The required lift is an Ext¹
between image objects, hence comes from before applying F. Thus
the cone RHom_A(N⊗ᴸ_A X,Y) has cohomology only in degree two,
the cokernel there. Its dimension at simples is (2).

Testing with X=A and Y=DA gives the asserted concentration of N.
For projectivity compute on simples using a minimal bimodule
projective resolution of N. Tensor on the right with S_i and
map into S_j. Every differential vanishes since bimodule
radical entries have a radical factor on at least one side.
The remaining dimensions count exactly the indicated summands.
All bimodule simples are covered by the pairs since A is split.
This gives (1) and (2). Equivalently one can use a bounded
resolution since A is directed, using the finite bar resolution
over its vertex algebra.

For the three vertices, all T_{ij}=r>1 and the diagonal of H
is 1. The integer e=Σ H_{ij} satisfies r² e≥1 by (2) on the
diagonal. Thus e≥1. Even without positivity off the diagonal,
M already generates as a right module by the three positive
diagonal entries of (2). The argument applies to every positive
power of F, since the image of each power is extension-closed
and all entries are again equal and greater than one. Since
cone ε=N[1], this proves the theorem here. A free bimodule
summand of E itself is not needed in this calculation.

## 3. The five levels

We use the explicit degree-three identity from Sections 1–2 of
[the overlap calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-16-180609-a-padded-equation-forces-infinite-third-extensions-in-the-five-levels.md).
Let Q→A be the bimodule projective resolution starting with the
vertices, arrows and displayed relation symbols in homological
degrees 0,1,2. Relations need not be minimal. Put V=ker(Q₂→Q₁).
We spell out precisely what is used from the overlap.

* There is an element v of V with fixed input and output vertices
  on the line. In Q₂ it is a sum of terms w s w' with s a relation
  symbol and at least one of the two path coefficients acting by
  zero on J. Indeed in the notation there these terms have c as
  an outer factor on one side, and F(c)=0.
* For arbitrary finite X,Y, evaluation at v, restricted to the
  common block of the input vertex and projected to the common
  block of the output, maps

      Hom_{Aᵉ}(V,Homₖ(FX,FY)) → Homₖ(H⊗ₖX,H⊗ₖY)

  onto. Here H is the common coordinate space of the line,
  and X,Y in the right hand side use their underlying total
  spaces. This is exactly the two-variation calculation with
  value D L(a) B there. Only this single-stage assertion is used.

Choose a lift ṽ to Q₃ with the same endpoints. A complex computing
E is J^r⊗_A Q⊗_A J. Use one common coordinate at each endpoint.
Projection off J to that copy of A at the output is an element
p of J^r. Inclusion of 1 from A on the input gives an element
w of J. Consequently

    ξ=p⊗ṽ⊗w

is a cycle by the first property. Sending 1⊗1 to ξ gives a map
(A⊗ₖA)[3]→E of bimodule complexes.

To split this map, apply the second property to **X=DA and Y=A**
with the usual left actions. Prescribe the selected coordinate
of the evaluated map to be

    DA → A,            l ↦ l(1) 1.

Precompose the resulting bimodule map with Q₃→V. It kills the
differential from Q₄. By adjunction it is a map on E₃ with values
in Homₖ(DA,A)=A⊗ₖA. Explicitly at p'⊗q⊗w' apply the chosen map for
q to w'⊗l, then apply p' to the result in F(A)=J. The left action
is on the output, and the right action comes from the left
A-action on DA. This verifies balancing and both outer actions.
The map defines a chain map E→(A⊗ₖA)[3] and takes ξ to 1⊗1.
Hence the desired summand exists, giving all powers by Section 1.
No passage from infinite dimension of an extension group alone
to a splitting is being used.

## 4. The two left finitistic dimensions

Write R=R_m and U=J^m. For a left R-module X take a minimal
projective resolution P in nonnegative homological degrees. This
exists also in arbitrary dimensions using projective covers.
Let C=A⊗_R P. The short exact sequence of complexes

    0 → U⊗_A C → P → C → 0

gives H_i C≅F^m H_{i−1} C for i≥2 since F^m is exact. It detects
zero because its matrix is strictly positive, also for arbitrary
modules. Thus finite projective dimension implies H_i C=0 for
every i>0. Conversely this vanishing makes C a minimal A-projective
resolution of H₀ C. It is minimal since the radical of R maps
into the radical of A. The projective terms of P disappear exactly
when their reductions do. Thus for nonzero X,

    pd_R X<∞  ⇔  H₁ C=0,          then pd_R X=pd_A(A⊗_R X).

Every projective dimension on the left over A is attained by
inducing along A→R, since R is right A-projective and reduction
recovers a minimal resolution. The finite global dimension is
attained already by a simple, and bounds arbitrary dimensions
by the finite radical filtration. This proves the assertion.
