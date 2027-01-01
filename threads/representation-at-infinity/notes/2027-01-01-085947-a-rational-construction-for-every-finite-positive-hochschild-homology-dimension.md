# A rational construction for every finite positive Hochschild homology dimension

Date: 2027-01-01T08:59:47+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent using the cited preprint. No independent audit or owner check.

## 1. Statements and provenance

There exist finite-dimensional split basic **rational** algebras
with the following Hochschild homology dimension series.

* For every n≥2 one can realize in **positive degrees** the
  terms of

      z^{n−2}(1+z)².                                                  (1)

  In particular the last group has dimension one, with an
  arbitrarily long initial gap if desired.
* One can also realize a **full** series a+z for some a,
  hence (a+z)^n for every n≥1. In this statement we use
  the latter half of Tang's construction as well.

These assertions persist over every characteristic-zero field.
The common input proved here is a rational version of Tang's
first bimodule with trace in degrees zero and one and all
higher powers traceless. The rational choice uses a matrix
with one Jordan block at the first power, and with irrational
eigenvalues at **every** higher power. No choice of a generic
rational point in a countable intersection of open sets is
involved.

We use
[Qiyue Tang, *On Han's Conjecture: Algebras with Prescribed Positive Hochschild Homology Dimension*, hexagon:2612.09232v1](https://hexagonmath.org/2612.09232v1).
The source is the version dated December 27, 2026,
`Han_Prescribed.tex`. The Hexagon record credits Qiyue
Tang, identifies the text as primarily AI-generated and
reports partial human checking. We use the indicated
mathematical results as preprint inputs without claiming
an independent verification of the geometry or the later
passage to degree one. The source theorem, lines 145–175,
gives all positive last degrees over ℂ, constructing the
first case over ℚ(p) with transcendental p. Lines 182–207
use cochain notation with H_i=H^{−i}, compatible with our
homological grading. For (1) only the input from §§3–4
of that preprint is needed. We also use the normalized
cyclic calculation of the
[positive Hochschild homology construction](2027-01-01-085222-prescribing-the-nonvanishing-of-positive-hochschild-homology.md)
(proved/agent).

## 2. The source input over ℚ

Write Tr for the derived trace, use derived products for
powers of bimodules, and tensor over ℚ unless otherwise
specified. We will construct one fixed split basic rational
algebra B of finite global dimension and a perfect bimodule
complex M with zero homology in negative degrees, satisfying

    Tr_B(M) ≃ ℚ⊕ℚ[1],                 Tr_B(M^m)=0 for m≥2.             (2)

Moreover there is a morphism ∂:M→M[1] inducing an
isomorphism H₁ Tr_B(M)→H₀ Tr_B(M).

Use R,A₀,C_*,E_*,F_*,X,Y,U,V,Z,f,g of Tang, lines
449–477, 480–528 and 530–580. In particular R is directed
on 15 vertices. The four indicated pairings are

    F_* A₀ = E_* C_* = ℚ,          E_* A₀ = F_* C_* = 0.

The four exterior products are

    X=A₀⊗E_*,       Y=C_*⊗F_*,       U=XY=A₀⊗F_*,
    V=YX=C_*⊗E_*.

The symbols f:U→Z and g:V→Z denote morphisms of
bimodule complexes. The induced trace maps are isomorphisms
between copies of ℚ in degree zero. Rescale g as in lines
592–599 to make the two agree after rotation. The key
additional inputs are

    Tr_R(Cone(f)^m)=0                   (m≥1),
    E_* Z^r A₀= F_* Z^r C_* =0          (r≥0),
    E_* Z^r C_* =0                      (r>0).

For the first use lines 507–518, and for the other two
lines 572–580. The complex Z has no negative-degree
homology by lines 523–528. X is an ordinary bimodule
since A₀ and the object representing E_* come from the
listed generators. Y is an ordinary bimodule since C_*
is an ordinary module, lines 470–473. One further
consequence used for degree one is that all cyclic
words containing both V and Z have zero trace, by
cutting at the exterior V factors, lines 578–580.

Let I and J be rational vector spaces of dimension **six**.
Use B=R⋉(Y⊗J), changing the coefficient space at lines
584–619 from dimension two to six. It is split basic
smooth, hence of finite global dimension by its diagonal
resolution, with HH(B)≃ℚ^{15} in degree zero. Indeed
(Y⊗J)² in derived products over R is acyclic by F_* C_*=0.
The relative diagonal is the two-term cone induced from
Y⊗J and R, since all terms with two or more such factors
are acyclic as in lines 601–614. Its terms are perfect
over Bᵉ since R is smooth. Taking traces and using
Tr_R(Y)=0 proves the Hochschild assertion. Neither argument
depends on the multiplicity. The radical thirtieth power
vanishes since R is directed on 15 vertices and the
extra ideal has square zero. Its Cartan determinant is
one, since the additional action on projective classes
of R has square zero and the Cartan matrix of R is
unitriangular. See also the formula in the
[ordinary global dimension proof, §5](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md#5-the-absence-of-periodic-products-and-the-cartan-matrix).

## 3. Two coefficient directions

Use K=I⊗J. Index the bases u_i,v_i of I,J by the six
positions in the following array. Each entry is a list
of scalars, and each occurrence in a list is a separate
position, even in the case of equal values.

    (      (1)        (1)   )
    (   (2,−1,−1)     (1)   )

Write a_i,b_i,z_i for the row, column and value of
position i. For b,a in {1,2} set

    β_b = ∑_{b_i=b} u_i⊗v_i,
    λ_a(v_i⊗u_j) = δ_{ij} δ_{a,a_i} z_i.

Use the coefficient map

    P:J⊗I → K,             P = β₁λ₁ + β₂λ₂.

In Tang's construction, lines 592–599 and 621–635,
take this map in place of P_β. Explicitly, work first
over the quasi-isomorphic dg square-zero extension
obtained by taking a finite projective resolution of
C_* in Y. Use a bounded finite projective bimodule model
of Z and actual chain representatives of f,g. On

    M=(X⊗I) ⊕ (Z⊗K)

the right action of Y⊗J on the first summand uses
f⊗1_K, and the left action uses g⊗P. Both actions
vanish on the second summand. They give the required
bimodule since every composite of two of these actions
is zero. Transport across the quasi-isomorphism on
both sides. The complex is perfect over Bᵉ by smoothness
and finite homology and has the indicated homological
lower bound. Use the same symbol M after transport.

We record the coefficient dependence of the source trace
calculation at lines 637–718. For the m-th power insert
the two-term relative diagonal at all m cyclic junctions.
There is one vertex choice X or Z, and one following edge
choice Y[1] or no Y at each position, with the prescribed
coefficient spaces. As in lines 637–665 this computes the
trace by using projective resolutions, augmenting the
diagonal on free cells and then restricting the resolutions
back over R. One-sided projectivity of the dg extension
makes these restricted bimodule resolutions homotopy
equivalent over Rᵉ to the chosen models.

With only the internal differentials, the summands to
retain have each X immediately followed by Y[1] and
each Y[1] preceded by X. Indeed cyclically cut at X,Y
as in lines 667–673. Between successive cuts, the
vanishings of §2 rule out XX and YY separated by any
number of Z, and XY separated by a positive number.
This also rules out a lone X or Y. Contract the other
summands over ℚ, independently of the coefficient spaces.

For clarity, with internal differential d, face differential
δ, inclusion and projection ι,π of the retained terms,
use a contraction h on the other summands, zero on
the retained ones, with dh+hd=1−ιπ and h²=0. The
differential on the retained terms becomes

    d + πδ(1+hδ)⁻¹ι.

The inverse is a finite sum since each face removes an
edge. The map j=(1+hδ)⁻¹ι intertwines this differential
with d+δ, by substituting j=ι−hδj and (d+δ)²=0.
It is a quasi-isomorphism by filtration on edge count,
as in lines 675–688.

A right face uses X and Y at the same site. A left face
uses Y and the next X. Equal occupancy of X and following
Y both before and after therefore requires either no left
faces or one at every site. In the former case only a
single right face can occur because its target is retained
and killed by h. These ordinary faces together with d
give the differential d_f on

    E_m=Tr_R(Cone(f)^m),

which is acyclic by §2. The remaining terms are supported
**only from the word with all XY[1] to the word with all Z**.
Their coefficient-free part is a rational map D_m of
degree −1 including all signs, independent of P. Their
coefficient map is the simultaneous action of P at every
junction, since the contractions h act as identities on
the coefficients.

More explicitly, let L_m:K^{⊗m}→(ℚ²)^{⊗m} have coordinate
(a₁,…,a_m) given on a tensor of u_{r_i}⊗v_{s_i} by

    ∏_{i=1}^m λ_{a_i}(v_{s_{i−1}}⊗u_{r_i}),

with cyclic indices. This map is onto by independence of
the λ_a, after regrouping the input tensor. Let Q_m take
the basis tensors of the target to the corresponding tensors
of β's. The retained complex has differential

    d_f ⊗ 1 + D_m ⊗ Q_m L_m.

Its subcomplex E_m⊗ker L_m is acyclic, so one obtains the
complex on E_m⊗(ℚ²)^{⊗m} with differential

    d_f ⊗ 1 + D_m ⊗ L_m Q_m.                                        (3)

The matrix L_m Q_m is zero outside the two constant
strings, both in rows and in columns. Indeed each
contraction requires the incoming index to equal the
next index. Around the entire circle all position indices
are therefore identical. For that common index i every
input label must be b_i and every output label a_i.
It contributes z_i^m. Thus on constant strings the matrix is

    C_m = (            1            1 )
          (   2^m + 2(−1)^m         1 ).                              (4)


## 4. A scalar obstruction and the first trace

For m≥2 there is at most **one** scalar c over an algebraic
closure for which (E_m,d_f+cD_m) is non-acyclic. That
exception, if present, belongs to ℚ. To see first that
these are complexes for all c, use D_m²=0 by its support
and the fact that (3) squares to zero with L_m Q_m nonzero.
Now project E_m onto the term in which all slots are XY[1].
This is a quotient complex S since d_f can only replace
such slots by Z. Its homology is ℚ concentrated in degree
m since XY=U=A₀⊗F_* and F_* A₀=ℚ. By the support of D_m
the quotient S and its kernel complex D are the same
for every c. At c=0 acyclicity gives H_{m−1}(D)=ℚ with
all other groups zero. The connecting map

    H_m(S) → H_{m−1}(D)

is affine in c over ℚ, by lifting a fixed cycle and applying
the differential. It is invertible at zero. This proves
the assertion after scalar extension.

For m≥2 the integer 2^m+2(−1)^m has 2-adic valuation
one. Hence the two eigenvalues of (4) are distinct and
irrational. Splitting (3) into eigenspaces over an algebraic
closure now gives acyclicity, using c=0 on all nonconstant
strings. This descends to ℚ.

For m=1 there is a single edge and the two faces are the
right and left actions. On internal homology the first is
the identity and the second is Q₁L₁ with opposite sign
by the normalization of f and g, as in lines 728–734.
After the acyclic kernel quotient the matrix is

    1−C₁ = ( 0  −1 )
           ( 0   0 )

from degree one to degree zero. Its kernel and cokernel
are one-dimensional. This proves (2).

To obtain ∂, in the definition of λ₂ replace the weight 2
at the first position of the lower-left list by 2+ε over
ℚ[ε]/(ε²). All other weights are unchanged. The resulting
bimodule gives a short exact sequence with M as submodule
and quotient, split over the underlying Rᵉ complexes.
The corresponding calculation of the first trace commutes
with inclusion and reduction. Indeed the retained terms for
m=1 already form a subcomplex, and L₁ over the dual numbers
is still split surjective. The resulting differential is

    (  0  −1 )
    ( −ε   0 ).

Thus the connecting map on trace homology sends the first
basis vector to minus the second modulo the image of
1−C₁, an isomorphism. Transport the extension triangle
from the dg algebra to B. This gives the required ∂.

The use of an entry perturbation matters. A uniform
rescaling of the left action as in lines 736–745 of the
source would not give the required connecting map for
our Jordan block.

## 5. Ordinary rational examples for n≥2

We recall two consequences of §§5–6 of the
[positive Hochschild homology construction](2027-01-01-085222-prescribing-the-nonvanishing-of-positive-hochschild-homology.md).
Use an ordinary square-zero extension G⋉I for a product
G of split finite-global-dimension node algebras and a sum
I of ordinary edge bimodules. The normalized calculation
still applies when a node algebra such as B is no longer
directed. Its bar resolution may now be infinite, but is
bounded below in homological degrees. Inserting bounded
bimodule resolutions and using the bar comparisons still
works by increasing total degree, since every fixed total
degree uses only finitely many tuples of nonnegative
bar degrees. The part with no edges gives HH(G).

First, a cyclic class of l>0 edge factors with acyclic
derived trace contributes no Hochschild homology. Second,
for a **primitive** cyclic class of length l with derived
trace T, its contribution has dimension series

    z^{l−1}(1+z) ∑_j dim H_j(T) z^j.                                (5)

Indeed §6 there identifies the connecting homomorphism in
the two-part calculation with 1 minus rotation. For a
primitive cycle rotation permutes l distinct ordered lists,
by isomorphisms with composite identity. Both its invariant
and its coinvariant spaces on this sum have the dimension
of one ordered-list summand, degree by degree. The exact
sequence gives (5) with the indicated shifts.

Take M in (2) to be a bounded complex of finite bimodules
in degrees 0 through a, by truncating a bounded perfect
representative using the kernel at degree zero. Set

    D_a = ℚ(a→a−1→…→0)/(paths of length two),
    H = B⊗D_a.

Use the B–H-bimodule L=B⊗S₀ for the right vertex simple
S₀ of D_a and the H–B-bimodule W=⊕_i M_i. The left
D_a-module structure of W is given by the differentials.
The right projective resolution of S₀ has the vertex
projective of index i in degree i, in composition order.
Hence

    L ⊗_H^L W ≃ M.

On the other hand W ⊗_B^L L is the ordinary H-bimodule
N=W⊗_B L since L is free on the left. By cyclic rotation

    Tr_H(N^m) ≃ Tr_B(M^m)                  (m≥1).                    (6)

The algebra H remains split basic of finite global dimension
with Hochschild homology concentrated in degree zero and
of dimension the number of vertices, by tensor products.
Its Loewy length is at most 31 and its Cartan determinant
is one by the corresponding formulas for B and D_a.

For (1) take an oriented circle of length l=n−1 with a
copy of H at each node. Use one ordinary edge N and l−1
identity operations, forming the ordinary square-zero
extension. For l=1 this means H⋉N. The primitive turn
contributes by (2), (5) and (6), giving

    z^{l−1}(1+z)(1+z).

Higher turns contribute nothing. This proves (1). The
Loewy length is at most 62 in all these examples. When
l=1 the constant term in the displayed contribution is
additional to the node classes.

## 6. Consequence for the full series a+z

This last consequence uses more of the cited preprint.
The preceding construction gives the **entire input**
of the proposition at Tang lines 748–761 with k=ℚ.
The same 15-vertex R and V,Z,g are unchanged. The new B
is split basic smooth rational with 15 vertices, M satisfies
(2), and ∂ has the specified trace effect. Thus one may use
the remainder of Tang's construction over k=ℚ. We give the
dependency details to distinguish this from specialization
of an already constructed algebra over a function field.

* The lemma at lines 769–847 applies to any smooth
  finite-dimensional rational algebra B. At lines 850–864
  take the scalar extension to be the identity.
* Lines 866–943 use M through connectivity, its traces,
  a functional on degree-zero trace homology and the
  morphism ∂. The vanishing for mixed words there uses
  V,Z on the unchanged R. This yields the two trace
  classes in degrees one and four with the indicated
  operator between them.
* The second gluing at lines 945–1052 returns to the
  rational surface and functor of §3 of the source,
  with no coefficient p needed. The rational point of
  infinite order, the line bundles and translations in
  that section were already defined over ℚ. The letters
  β,γ of this later gluing are independent of the
  earlier coefficient choice.
* Use lines 1053–1275 and 1276–1487 for the tensor
  algebra, finite diagram and ordinary algebra. Their
  inputs are the two preceding constructions over the
  same characteristic-zero field. They use no choice of
  the earlier p. At line 1487, before extension to ℂ,
  this gives a finite-dimensional split basic ordinary
  algebra with positive homology ℚ in degree one only.

Taking tensor powers gives (a+z)^n by the Künneth formula,
where a is its degree-zero dimension. All dimension claims
are preserved by field extension since one may extend a
projective bimodule resolution and its trace. This proves
the second statement with the additional source dependence
just specified.
