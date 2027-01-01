# A point with no two rigid terms, even over the algebraic numbers

Date: 2027-01-01T00:47:31+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

Let k be **any field of characteristic zero**. For i=1,2 let Aᵢ be
the canonical algebra of type (2,2,2,2) at four distinct k-rational
points of the projective line. Put

    Λ = A₁ ⊗ₖ A₂,                  Γ = Λ ⋉ DΛ.

Here D is k-duality. Neither algebra has a 2-cluster tilting
subcategory of finite right modules. This includes the 256- and
512-dimensional algebras of the [precluster construction](2026-11-26-090416-infinite-tubular-precluster-tilting-and-completions.md)
over the algebraic numbers. Allowing infinitely many new
indecomposable classes cannot complete that construction.

More precisely, a finite Λ-module M, inflated to Γ in the second
case, has the following properties.

* No exact sequence 0→U₁→U₀→M→0 over Λ has both Uᵢ rigid.
* No such sequence over Γ has U₀⊕U₁ rigid.

Rigid means Ext¹ from the object to itself vanishes. Over an
algebraically closed field M can be taken to have dimension 36, the
product of two ordinary point modules, and the allowed pairs are
Zariski dense. The bound 36 is not claimed over the ground field
before algebraic closure.

Indeed a 2-cluster tilting subcategory C would contain all projectives.
A right C-approximation U₀→M would therefore be surjective. Its kernel
U₁ has Ext¹(C,U₁)=0 by the approximation property and rigidity, so
would also belong to C. This inference requires approximations. The
argument does **not** rule out the two perpendicular equalities alone
in [Atlas Problem 13.48](../QUESTIONS.md#fda23-050-infinite-maximal-ext-orthogonal-family),
or settle Iyama's general question.

The obstruction uses three features. Rigid complexes on a K3 surface
are locally built from vector bundles away from smooth rational curves.
Those curves miss some algebraic points, even over a countable field.
Finally the two canonical algebras allow a passage to a Kummer surface
which preserves rigidity.

## Avoiding all smooth rational curves

**Lemma.** Let Y be a smooth projective K3 surface over an
algebraically closed field K of characteristic zero. In every nonempty
open subset there is a K-point lying on no smooth rational curve.

By the cone theorem of Sterk, Aut(Y) is finitely generated and has
only finitely many orbits of classes of smooth rational curves. See
[Brandhorst, Theorem 2.2(2),(4)](https://arxiv.org/abs/1609.02348v2),
salem22.tex lines 156–169, for the statement over algebraically closed
fields. A smooth rational curve has square −2 by adjunction, so its
class contains just one irreducible curve, by nonnegative intersection
of distinct irreducible curves. We consequently have a **finite list
of curves** and a **finite list of automorphisms and inverses** whose
translates give all the curves in question.

Choose a K-point in the prescribed open and étale coordinates u,v on a
neighborhood inside the open, vanishing at the point. Descend these
data, the surface, the listed curves and automorphisms to a finitely
generated subfield F of K, including the chosen point. Spread them out
over a nonempty open of an integral normal finite-type ℤ-scheme with
function field F. After shrinking, the surface and listed closed
curves are smooth over the base, the point gives a section with the
stated étale coordinates, and all the listed automorphisms and
inverses act on the model. This only requires spreading finitely many
data and identities. Every word in these automorphisms thus carries
every listed curve to a closed relative curve with smooth fibers,
with no further shrinking. There is a codimension-one point on the
base since F has characteristic zero. Work over the discrete
valuation ring R there, with uniformizer π.

In the completion adjoin t with t⁴=π, giving a complete discrete
valuation ring with uniformizer t and the same residue field. Lift the
residue point of the section using u=t², v=t³. The étale lifting
property over a henselian ring supplies this point. Its generic point
is defined over a finite algebraic extension of F: the étale fiber at
(t²,t³) is of dimension zero and finite type over F(t). Embed the
residue field of this generic point into K over F.

If this K-point lay on a smooth rational curve, the same would hold
for the generic point in the complete extension with respect to one
of the F-defined translates. By closedness its special point lies
on that relative curve. In the completed local coordinates
`R̂[[u,v]]`, a local equation of this smooth relative divisor is

    a + b u + c v + terms of degree at least two in u,v,

with a∈πR̂ and at least one of b,c a unit of R̂. This follows from
smoothness of the special fiber, or by choosing any element of its
ideal with nonzero relative linear part. Substitution gives
b t² + c t³ modulo t⁴. It cannot vanish since coefficients from R̂
have t-orders divisible by four. This contradiction proves the lemma.

## Rigidity on a K3 surface

Let E be a bounded complex of coherent sheaves on Y with
Hom(E,E[1])=0. Each cohomology sheaf F is rigid. In fact the
hyper-Ext spectral sequence

    E₂^{p,q} = ⊕ᵢ Extᵖ(HⁱE,Hⁱ⁺ᑫE)  ⇒  Hom(E,E[p+q])

has columns 0,1,2 by surface Serre duality. The entry (1,0) survives
unchanged. We show that F is locally free near every point outside
the smooth rational curves.

We use the following form of Mukai's lemma. In a short exact
sequence 0→B→F→C→0 with Hom(B,C)=0, rigidity of F implies rigidity
of B and C. Indeed write hom, ext and end for vector-space
dimensions (using ext for degree one). Each endomorphism preserves B,
and a pair of endomorphisms of B and C lifts exactly when their two
actions on the extension class agree. The kernel of the map to such
pairs is Hom(C,B). Thus

    end F ≥ hom(C,B) + end B + end C − ext(C,B).

On a K3 surface the Euler pairing χ is symmetric,
χ(C,B)=hom(C,B)−ext(C,B) in this situation, and
χ(F,F)=2 end F−ext(F,F). Expanding χ(F,F) proves the claim.

Apply the lemma to the torsion of F and its torsion-free quotient.
A maximal zero-dimensional subsheaf of the torsion must itself be
rigid by the same lemma, and hence zero: a nonzero such sheaf has
self-Euler pairing zero and a nonzero identity. For each curve
component D of the support of the torsion take its largest subsheaf
supported on D. This is nonzero by localization at the generic point
of D (use the kernel of a sufficiently high power of the ideal of D).
Its quotient has no subsheaf supported there, so it is again rigid
by the lemma. Its self-Euler pairing is −m² D² by Riemann–Roch,
where m>0 is its length at the generic point. This pairing is positive,
so D²<0. Adjunction gives arithmetic genus zero. Thus D is a smooth
rational curve.

Finally a torsion-free rigid sheaf G is locally free. Set V=G** and
Q=V/G. On a smooth surface V is locally free and Q has finite length l.
If l>0, writing r for the rank, one has

    end V − end G ≤ hom(V,Q) − end Q = r l − end Q < r l.

Indeed endomorphisms of G extend to V, and the stabilizer of G in
End(V) is the kernel of the map to Hom(V,Q) modulo the compositions
V→Q→Q. Riemann–Roch now gives

    2 end G = χ(G,G) = χ(V,V) − 2 r l ≤ 2 end V − 2 r l,

a contradiction. This proves the local freeness assertion.

In particular **no triangle of two rigid complexes with third term a
zero-dimensional sheaf supported in part off those curves can exist**.
At such a support point x the cohomology sequence would give an
injection of finite free local modules H⁰E₁→H⁰E₀ whose cokernel is a
nonzero finite-length module: the next map into H¹E₁ is zero because
that module is free. A nonzero finite-length module over a regular
local ring of dimension two has projective dimension two, a
contradiction.

## Two elliptic curves and one surface

Continue over K, taking K to be an algebraic closure of k. For i=1,2
take the double cover Eᵢ of the projective line branched at its four
marks, an elliptic curve with origin at a ramification point. Its
involution is −1. Write B=E₁×E₂, G={±1}² acting by the two signs
and H⊂G for the subgroup of simultaneous signs.

There is a fully faithful triangle functor

    Dᵇ(mod Λ_K) → Dᵇ_G(B),

where the target denotes the derived category of equivariant
coherent sheaves. We recall the construction to specify exactly which
points it sees. On Eᵢ let L be the equivariant pullback of O(1),
and let Lⱼ be O(pⱼ) with its divisor linearization for each of the
four ramification points. Use the sum Tᵢ of O, the four Lⱼ and L.
The canonical sections satisfy Lⱼ²≅L, with squares the pullbacks
of the four linear forms cutting out the marks. For a difference
of two of the six divisors the invariant pushforward is the line
bundle of the coarse divisor obtained by rounding each ramification
coefficient down after division by two. This follows by testing the
orders of invariant rational functions, which come from the base.
In particular the degrees of the differences after this rounding
are ≥−1 (one may represent L by the pullback of an unmarked point).
There are no higher extensions between these summands. The Hom
spaces are the identities, the sections on the four length-two
arms, and the two-dimensional space from O to L spanned by the four
composites. This gives End(Tᵢ)=Aᵢ over K, the canonical presentation
at the marks. See also [Barot–Kussin–Lenzing](https://arxiv.org/abs/1208.3761v2),
arxiv-source.tex lines 303–318.

The external product T₁⊠T₂ has endomorphism algebra Λ_K and no
higher self-extensions by Künneth and exactness of finite group
invariants. Sending projectives to its additive closure gives the
claimed fully faithful functor on bounded complexes, by the Hom
calculation on projectives followed by triangles. All finite modules
are perfect since the quivers are acyclic with the arrows increasing
the vertex order, also in the product. On the unbranched part, a
free orbit skyscraper of one curve is the cokernel of a map O→L
given by a section vanishing at its base point. It therefore belongs
to this subcategory. It corresponds to its Hom from Tᵢ concentrated
in degree zero by vanishing of higher cohomology of point sheaves,
and has dimension one at each vertex. Thus a free G-orbit point of B
from two unbranched coordinates corresponds to a 36-dimensional
module for Λ_K.

Restriction from G to H preserves rigidity of complexes. Indeed the
equivariant canonical bundle of B is the character σ given by the
product of signs. For a G-equivariant complex E, the H-invariants in
Hom(E,E[1]) on B split into the G-invariants and the σ part. The
latter is Hom in the G-category from E to E⊗σ[1], dual to its first
self-extension space by Serre duality. This proves the assertion.

Blow up B at the sixteen fixed points of H, with maps

    B ←ᵖ B̃ →ᑫ Y = B̃/H.

Here Y is the smooth projective Kummer K3 surface. Locally the
involution on the blowup sends (z,w) to (−z,w) and q is given by
(z²,w). The invariant two-form on B pulls back with a simple zero
along each exceptional curve and descends to a nowhere zero form on
Y. Also H¹(Y,O)=H¹(B,O)ᴴ=0. This gives the K3 assertions directly.

For completeness the required fully faithful part of the surface
McKay construction is particularly short. Use the functor

    E ↦ (q_* Lp* E)ᴴ  from Dᵇ_H(B) to Dᵇ(Y).

For equivariant vector bundles V,W on B, write V' for the image of
V. The map q*V'→p*V is injective and its cokernel along each
exceptional curve D is O_D tensored with the negative eigenspace at
the blown-up point. Indeed equivariant local frames of both signs
exist by averaging and Nakayama, and on a negative frame the invariant
sections are multiples of z in the above chart. The cokernel has no
derived Hom to p*W: for the divisor D this is the vanishing of all
cohomology of O_D(−1), since the normal bundle is O_D(−1) and
p*W restricts to a trivial bundle. Hence by adjunction

    RHom_Y(V',W') ≅ RHom_{B̃}(q*V',p*W)ᴴ
                  ≅ RHom_{B̃}(p*V,p*W)ᴴ ≅ RHom_B(V,W)ᴴ,

using Rp_*O=O for the blowup. The comparisons are induced by the
functor, so extend over complexes of bundles, which suffice here.
This gives the needed assertion without a claim of essential
surjectivity. For background on the Kummer diagram see
[Krug–Meachan](https://arxiv.org/abs/1402.1651v2), SphericalKummer3.tex
lines 37 ff.

Off the exceptional locus this functor is ordinary descent along a
free double cover. A free G-orbit skyscraper therefore becomes the
sum of two distinct skyscrapers on Y. Choose a point x in the open
corresponding to unbranched coordinates outside all smooth rational
curves of Y, by the lemma. The corresponding 36-dimensional module
M₀ maps to a sum containing the skyscraper at x. Shrinking the open
arbitrarily gives density of these choices. For **any finite direct
sum of ordinary point modules containing M₀**, even with
multiplicities, a triangle of two rigid objects with this third term
in Dᵇ(mod Λ_K) is impossible by the preceding sections.

## The graded passage and descent

Over K use degree zero for Λ and degree one for DΛ in Γ. The stable
category of finite graded Γ-modules is triangle equivalent to
Dᵇ(mod Λ) by Happel (base change implicit). We use the equivalence
which identifies a degree-zero inflation with the corresponding
ordinary Λ-module. See [Chan–Darpö–Iyama–Marczinzik](https://arxiv.org/abs/2012.11927v4),
arxiv-source.tex lines 499–520 and 894. Here are also details of this
convention. The equivalence from bounded complexes of Λ-modules can
be taken to be degree-zero inflation followed by passage to the
graded singularity category, identified with the stable category by
the Frobenius case of the Buchweitz–Happel equivalence. Γ is graded
Frobenius by the perfect degree-one pairing from the trivial extension.
Between degree-zero modules, positive graded Ext agrees with ordinary
Λ-Ext by using a graded resolution with generators in nonnegative
degrees and taking degree zero. Stable Hom agrees with ordinary Hom,
and maps into any positive syzygy vanish in degree zero: the syzygy
embeds into a graded projective with generators in nonnegative degrees,
whose degree-zero part has no nonzero element killed by DΛ. This
proves full faithfulness by triangles, including negative shifts.
For generation use 0→DΛ in degree one →Γ→Λ→0, also on idempotent
summands. The image therefore contains all injective Λ-modules in
degree one, hence all modules there by finite global dimension.
In the other direction it contains the projective Λ-modules in
degree −1 by the shifted same sequences. Iterating and filtering by
degrees proves generation.

Every rigid Γ-module U over K has an integer grading. For a direct
proof, the Euler derivation δ acting on degree j by j defines a
self-extension with off-diagonal action x↦xδ(a) for a∈Γ. A splitting
gives an operator f on U satisfying f(xa)=f(x)a+xδ(a). Multiplication
by a degree-j element takes the generalized λ-eigenspace to that
at λ+j. In each coset of ℤ in K choose a representative and take
integer differences as degrees. This uses characteristic zero.

Let M' be any finite direct sum as at the end of the previous section,
inflated in degree zero. Suppose there is a sequence over Γ

    0→U₁→U₀ →ᵖ M'→0,                   Ext¹(U₀⊕U₁,U₀⊕U₁)=0.

Grade U₀ as above. Split p into homogeneous components and make
the sum of those components a single degree-zero map from a direct
sum of appropriately shifted copies of U₀. This is surjective since
the sum of the maps before shifts is p. After forgetting degrees,
an invertible change of coordinates makes the first entry p. Every
other entry factors through p by Ext¹(U₀,U₁)=0, so it can be cleared
by further column operations. The underlying kernel is consequently
U₁ plus copies of U₀. Thus both the graded source and the graded
kernel are rigid (an ungraded splitting of a graded extension gives
a graded splitting by taking the degree-zero component). In the
stable category their sequence gives the forbidden triangle from
the previous section. This eliminates Γ as well as Λ.

Finally choose a finite extension L of k over which M₀ is defined,
including the two unbranched points and the data of the orbit
skyscraper construction. Restrict the module to k to obtain M.
Extending scalars to K gives a sum of conjugate ordinary point
modules including M₀, since L/k is separable. Exactness and rigidity
are preserved by field extension. The contradictions over K apply
to this sum and therefore prove both assertions over k.

## Canonical implications

The [deformation bound](2026-11-26-090208-deformation-classes-obstruct-cluster-tilting-in-tensor-products.md)
for rational testers and its broader tensor and corner results retain
their own scopes. The characteristic-zero existence question for the
two tubular examples is now negative even if arbitrarily large
approximations are allowed. The infinite 2-precluster tilting
subcategory remains an example for that weaker notion.
