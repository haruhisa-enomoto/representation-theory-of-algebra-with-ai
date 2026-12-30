# The stable Auslander–Reiten component of a self-orthogonal module

Date: 2026-12-08T11:20:25+09:00
Agent: OpenAI Codex, stable Auslander–Reiten component construction.
Status: proved/agent, without independent or owner review. The [two-dimensional symmetric module](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md) is an application. The component calculation holds for any nonprojective indecomposable self-orthogonal module over a finite-dimensional symmetric algebra over a field.

## Integer intervals from a single module

Write `C` for the stable category of a finite-dimensional symmetric algebra over a field `k`, with suspension `[1]=Ω⁻¹`. Suppose `X` is an indecomposable nonprojective module with `Extⁱ(X,X)=0` for every `i>0`. Write

    R = End_C(X),        J = rad R,         D = R/J,
    h = dim_k R,         a = dim_k D,       V* = Hom_k(V,k).

The stable Auslander–Reiten component through `X` has an object for each nonempty finite integer interval. The object `Tₙ` of the interval `[0,n−1]` has `n` cells

    X, X[−2], …, X[−2(n−1)].

The adjacent degree-one twisting maps have the same underlying entry `λ ∈ Hom_C(X,X[−1]) = R*`. Choose a nonzero symmetric functional on `D` and let `λ` be its pullback to `R`. To see that such a functional exists over every field, use the reduced trace of the finite-dimensional central division algebra `D` over its center, followed by any nonzero `k`-linear functional on the center. The reduced trace is nonzero, as seen after splitting. A nonzero trace functional on a division algebra has nondegenerate multiplication pairing. Consequently `Jλ=λJ=0`, `rλ=λr` for all `r∈R`, and `Dλ` identifies with `(R/J)*⊂R*` as a bimodule.

Write `T_[j,j+n−1]=Tₙ[−2j]` and `T₀=0`. The almost split triangle ending at `Tₙ` is

    Tₙ[−2] → Tₙ₊₁ ⊕ Tₙ₋₁[−2] → Tₙ → Tₙ[−1].

For a general interval `[c,d]`, the two possible incoming arrows come from `[c,d+1]` by truncation and `[c+1,d]` by inclusion. Omit an empty interval. Translation sends `[c,d]` to `[c+1,d+1]`. These are actual almost split triangles in the ambient stable category.

For the symmetric example of the sprint, `R=k[δ]/(δ²)` and the stable dg endomorphism algebra of the mouth module has the formal model

    H = k[δ]/(δ²) ⊗ Λ(u),        |u|=−1, |δ|=0.

Here `λ=δu`, up to a nonzero scalar. In detail, `δu` spans the annihilator of `rad R` in `H⁻¹`. The interval is the free graded right `H`-module on `g₀,…,gₙ₋₁`, where `|gᵢ|=2i`, with `dgᵢ=gᵢ₊₁δu` and `dgₙ₋₁=0`. This model and its almost split triangles use coefficients `0,±1,δu` in every characteristic.

## Why the intervals work even without formality

The symmetric stable category has Serre functor `[−1]=Ω` and admits a dg enhancement, for instance by complete projective resolutions. For `p≤−2`, Serre duality identifies `Hom_C(X,X[p])` with the dual of `Hom_C(X,X[−1−p])=0`. Thus the graded stable endomorphism algebra of `X` has `R` in degree zero, `R*` in degree minus one, and zero elsewhere. Its binary product is the usual bimodule action and the product of two entries in `R*` is zero. The bimodule identification follows from naturality of Serre duality in both variables.

Take a minimal strictly unital A-infinity model for the stable dg algebra. Degree counting allows only one higher product, `m₃:R⊗R⊗R→R*`. It vanishes when one input lies in `R*`. The Maurer–Cartan equation for the stated twisted complex follows, since every composite of at least two entries `λ` vanishes. A twisted differential on a matrix of morphisms uses one ordinary product with `λ` on either side. A possible `m₃` correction would already contain two entries `λ`, so is zero. Twisted binary composition is ordinary matrix multiplication with coefficients in `R⊕R*`, since every correction uses at least one `λ`. The standard minimal model and twisted-object realization are described in B. Keller, *Introduction to A-infinity algebras and modules*, §§3.3, 7, arXiv:math/9910179v2 (local source `references/items/arxiv/math-9910179v2/source/`). This proves all the following statements about these objects with no assumption about the class of `m₃` for the ambient generator.

## The centralizer calculation

For `m,n≥1`, allow entries of a map `Tₘ→Tₙ[p]` only between the source and target degree positions where its internal coefficient exists. If `p=2s`, its entries lie in `R` at the positions `i→i+s`. If `p=2s−1`, its entries lie in `R*` at those same positions. Put

    Iₛ = {i : 0≤i<m, 0≤i+s<n},    dₛ = |Iₛ|,    rₛ = min(dₛ,dₛ₊₁).

The differential from degree `2s` to `2s+1` has entry `(cᵢ−cᵢ₊₁)λ` for `i∈Iₛ₊₁`, with missing entries set to zero. The differential from every odd degree vanishes. The difference map from the `D`-entries of `Iₛ` to those of `Iₛ₊₁` has rank `rₛ` over `D`. For unequal nonzero lengths there is either a consecutive difference on a list with no pinned end, which is onto, or a difference with both exterior ends pinned to zero, which is injective. At equal nonzero lengths one end is pinned, giving a triangular invertible matrix. Zero lengths give rank zero. Since `c↦cλ` has kernel `J`, this yields

    dim_k Hom_C(Tₘ,Tₙ[2s])   = h dₛ   − a rₛ,
    dim_k Hom_C(Tₘ,Tₙ[2s+1]) = h dₛ₊₁ − a rₛ.

For the binary algebra of self-maps there is a shorter answer. Let `N` be the shift on `Dⁿ`, taking vertex `i` to `i+1` until the last vertex. Form the algebra

    Bₙ = {C∈Mₙ(R) : N C̄=C̄ N} = Mₙ(R) ×_{Mₙ(D)} D[N].

The bars denote reduction modulo `J`, and entry `i→j` has degree `2(j−i)`. To verify the right-hand description, a matrix commuting with this Jordan block is determined by the image of its first standard vector and gives an arbitrary polynomial of degree less than `n` with coefficients in `D`. For a noncommutative `D` use matrices acting on columns of a free right module, with `D` acting on the left and commuting with the shift.

Then the entire even Tate endomorphism algebra of `Tₙ` is `Bₙ`. Indeed, the equation on each homogeneous diagonal is exactly the differential displayed above and even boundaries vanish. The odd Tate self-maps form its dual bimodule, placing the dual of `Bₙᵖ` in degree `−1−p`. This follows from Serre duality and naturality with respect to even homogeneous maps. It is also the trace pairing of matrices: a matrix of `R*`-entries evaluates against the opposite matrix of `R`-entries and one sums the diagonal. Its annihilator is the commutator differential, since a commutator is skew-adjoint under the trace pairing. The odd product is zero. Hence the full graded Tate endomorphism algebra is the graded trivial extension of `Bₙ` by this shifted dual.

For `0≤s<n`, the degree-`2s` piece is the space of `n−s` elements of `R` with common residue in `D`. For `0≤s<n−1`, the degree-`2s+1` piece is `(J*)^{⊕(n−s−1)}`, since `R*/Dλ=J*` by restriction. All higher degrees vanish. In particular

    End_C(Tₙ) = R ×_D ⋯ ×_D R                 (n factors),
    Ext¹(T₂,T₂) ≅ J*,
    ext.deg(Tₙ) = 2n−2,    Hom_C(Tₙ,Tₙ[2n−2]) ≅ R.

The radical of the displayed degree-zero ring consists of arbitrary `n` entries in `J`, and the quotient is the division algebra `D`. The ring is local, so every `Tₙ` is indecomposable. Their distinct top self-extension degrees distinguish the different lengths. No interval is isomorphic to a nonzero shift of itself, since its nonzero graded self-maps have bounded support. This also distinguishes the different even translates for fixed length.

For `R=k[δ]/(δ²)` these become

    Bₙ = k[N] ⋉ δ Mₙ(k),               dim_k Bₙ = n + n²,
    End_C(Tₙ) = k ⋉ kⁿ,                 dim_k TateExt*(Tₙ,Tₙ) = 2n(n+1).

Here `δ Mₙ(k)` and `kⁿ` are square-zero ideals; the actions in the first ring are left and right matrix multiplication by `k[N]`. Below the highest nonzero self-extension, the degree-`2s` groups have dimension `n−s+1` for `0≤s<n`, and the degree-`2s+1` groups have dimension `n−s−1` for `0≤s<n−1`.

## The almost split triangles

Define `σₙ:Tₙ→Tₙ[−1]` to have the single entry `λ` at vertex zero. It is closed and nonzero in homotopy. Indeed, boundaries on this diagonal are `λ` times the consecutive differences of a list extended by zeros at both ends, and their sum is zero. Composition with any radical endomorphism of `Tₙ` is zero in both orders, since its entries belong to `J`.

For clarity this gives an almost split triangle in the entire symmetric stable category. If `f:Y→Tₙ` is not a retraction and `g:Tₙ→Y`, then `fg` is a nonunit in the local endomorphism algebra and `σₙfg=0`. The Serre pairing with all `g` proves `σₙf=0`. Completing `σₙ` to a triangle makes the map ending at `Tₙ` right almost split. The dual argument gives a left almost split map, and the end terms are indecomposable. In particular all indecomposable immediate predecessors in the ambient stable category occur in this triangle.

The cone calculation is integral. The middle term has cells `pᵢ` of degrees `2i` and cells `qᵢ` of degrees `2i+2` for `0≤i<n`. The differential is multiplication by `λ` along each row, together with the additional arrow `p₀→q₀` with coefficient `λ`. The sign of the additional arrow is fixed by choosing the sign of the second row. Write `pₙ=0`. The long string has cells

    p₀, p₁+q₀, …, pₙ₋₁+qₙ₋₂, qₙ₋₁.

The short string has cells `p₁,…,pₙ₋₁`. They form a basis in each degree, including in characteristic two. This proves the displayed mesh. The projection from the cone to `Tₙ` forgets the `q` row, giving the long-string truncation and the short-string inclusion. Translation by `[−2]` and its inverse give all incoming and outgoing neighbors. The distinct intervals therefore constitute the whole stable component, of translation-quiver type `ℤA∞` with residue division algebra `D` at each vertex and multiplicity one along every edge. The component translated by `[1]` is distinct, by the same self-Hom support argument.

## Which morphisms lie in the infinite radical?

For `I=[a,b]` and `L=[c,d]`, a degree-zero map `T_I→T_L` is a list of `R`-valued entries on `I∩L`, constrained only by the requirement that their residues give a map between the two usual oriented interval representations over `D`. These representations have one-dimensional right `D`-spaces at their vertices and identity maps along the arrows `i→i+1`. Composition is pointwise multiplication, and there are no boundaries. A nonzero residual map exists precisely when `c≤a≤d≤b`; it has the same coefficient on the entire overlap. Any such map lifts by choosing a representative in `R` of the common coefficient. The kernel of reduction consists of arbitrary `J`-valued entries at the vertices of `I∩L`.

This kernel equals the **ambient** infinite radical on each pair of component objects. Take a kernel element, extend its entries by zero to obtain a map into `[c,d+q]`, and compose with `q` successive truncations. The extension is a map since all of its residues vanish. Taking `q` arbitrarily large puts the original element in every radical power.

Conversely, a map in the ambient `r`th radical power into `T_L` is a sum of composites of arbitrary maps into predecessors, followed by `r` irreducible component arrows ending at `T_L`. In fact one factors the last radical factor through the right almost split map and absorbs the preceding radical factors into each summand. Iterating proves the assertion even for an original factorization through objects outside the component. Each such predecessor `[c′,d′]` satisfies `c′≥c, d′≥d, c′+d′=c+d+r`. A map from `I` into this predecessor with nonzero residue requires `c′≤a, d′≤b`. Once `r>a+b−c−d` this is impossible, so reduction modulo `J` kills the original map.

Consequently the component is generalized standard (the infinite radical vanishes between all its vertices) exactly when `R` is a division algebra. Its quotient by the infinite radical is the full category on the finite nonempty interval representations of the oriented integer line over `D`; taking additive closures gives the corresponding additive equivalence. A scalar stable mouth over `k` would therefore give a generalized standard `ℤA∞` component in this setting. When `R=k[δ]/(δ²)` the component is instead the split square-zero extension of the ordinary interval category by the arbitrary vertexwise scalar coefficients times `δ`. In particular the stable endomorphism `δ` of the mouth factors through intervals of arbitrarily large length. This describes how the nonzero square-zero endomorphism persists along the ray.

## A converse criterion for a scalar stable brick

For a finite-dimensional symmetric algebra over `k`, the following are equivalent.

1. There exists a nonprojective module `X` with `End_C(X)=k` and `Extⁱ(X,X)=0` for every positive `i`.
2. The stable module category has a generalized standard component of type `ℤA∞` with residue algebra `k` at every vertex and one-dimensional irreducible arrow spaces.

The forward implication was proved above. For the converse, label the vertices of the translation quiver by intervals and let `X` be a mouth vertex. For a fixed source and target, all directed paths between them have the same length, since every arrow subtracts one from the sum of the left and right endpoints. In the radical-graded category, the classes of length-`r` paths generate the `r`th piece. Indeed, successively factor radical maps through the almost split maps; any remaining radical before the first arrow contributes to the next filtration level. The filtration on each Hom is separated by generalized standardness and finite because the underlying Hom is finite-dimensional. In particular the endomorphism algebra of `X` consists of the residue `k`, since no directed path of positive length returns to its source.

Consider two distinct mouth vertices. In one direction there is no path. In the reverse direction any directed path enlarges at the left and shrinks at the right until it returns to length one. The first shrinking step occurs after at least one enlargement. If it is immediately preceded by an enlargement from a length-one interval, the two-step composite vanishes in the radical-graded category by the boundary mesh. Otherwise the enlargement and shrinking step form half of an interior diamond. Exchange their order using the mesh relation, multiplied by a nonzero scalar if necessary, and move the first shrinking step one place nearer the beginning. The mesh coefficients are nonzero because both components of the corresponding maps of an almost split triangle are irreducible and the arrow spaces are one-dimensional. Repetition gives the zero boundary composite. All associated graded morphisms between the two mouth vertices therefore vanish and the finite filtration gives `Hom_C(X,τʲX)=0` for every `j≠0`. Now `τ=[−2]` handles every positive even self-extension of `X`. Serre duality and `[−1]=Ω` handle every positive odd one. This proves the converse.

There is an important distinction in applying this criterion to ordinary module categories. Skowroński, *Generalized standard Auslander–Reiten components*, Theorem 2.3, proves that an ordinary generalized standard component of an Artin algebra has only finitely many nonperiodic translation orbits. See also Malicki–Skowroński, arXiv:1802.02773v1, introduction and start of §3, local source `references/items/arxiv/1802.02773v1/source/`. The stable interval quiver has infinitely many such orbits. Thus the ordinary component containing these nonprojective modules cannot be generalized standard, even when their component in the stable module category is. Their stable radical powers are the images of ordinary radical powers: projection preserves radical factorizations and stable radical maps between nonprojective indecomposables lift to ordinary radical maps. Finite-dimensionality gives the same statement for the intersection. In the scalar stable-brick case, ordinary infinite-radical maps between vertices of the stable interval component consequently factor through projectives.

## A faithful exact functor from the category of a negative spherical object

Let `L=k⊕kv` with `|v|=−1` and `v²=0`, and let `S=per(L)`. This is the category generated by a (−1)-spherical object. Holm, Jørgensen and Yang, *Sparseness of t-structures and negative Calabi–Yau dimension in triangulated categories generated by a spherical object*, arXiv:1108.2195v1, §2, identify its polynomial model and both `ℤA∞` components over an algebraically closed field. It is the thick subcategory generated by the residue field in the dg polynomial ring with generator of cohomological degree 2. Under that description the intervals correspond up to shift to its truncated cyclic polynomial modules. See the local source `references/items/arxiv/1108.2195v1/source/arxiv-source.tex`, lines 719–751, 764–804 and 876–896, and its general standing field hypothesis at line 558.

Here is a field-independent description. In any finite semifree `L`-module first cancel unit entries in its differential by a homogeneous change of basis. The remaining differential on a generator of degree `i` is `v` times a list of generators of degree `i+2`. The finite family of coefficient vector spaces is therefore a pair of finite-support representations of the oriented integer line, one in either parity. Each representation decomposes into intervals over every field: equivalently apply the graded cyclic decomposition to the corresponding finite-length graded `k[t]`-module with nilpotent `t` taking degree `i` to degree `i+2`. Thus the indecomposables of `S` are exactly the shifts of the intervals with entry `v`. Idempotent completion adds no indecomposables, since the finite sums already decompose into intervals with local endomorphism rings and finite-dimensional Hom spaces. The graded endomorphism calculation for `R=k` also gives the Serre shift `[−1]`, using the bilinear trace on `L` which pairs `1` with `v`. The triangle calculation above applies inside `S`.

For any symmetric self-orthogonal `X` with split residue `R/J=k`, send `1↦1` and `v↦λ` in its minimal stable endomorphism algebra. This defines a strictly unital A-infinity morphism with only its linear part nonzero. Indeed, the images multiply as in `L`, and the only possible higher product `m₃` vanishes both with an input `λ` (by degree) and with scalar inputs (by strict unitality). Extension to twisted objects gives an **exact faithful functor**

    S → thick_C(X)

which sends each interval with entry `v` to the interval with entry `λ`. Indeed, even scalar matrices inject in the corresponding cycles with no boundaries. The odd matrix entries map to the multiples of `λ`. The target boundaries on these diagonals are exactly the differences of scalar matrices times `λ`, because multiplication by `λ` factors through `R/J=k`. Thus the old odd classes also inject. Additivity, shifts and the interval decomposition give faithfulness on all of `S`. The functor induces a bijection between indecomposables of `S` and the union of the two ambient components through `X` and `X[1]`, and takes every almost split triangle there to an ambient almost split triangle. It is fully faithful precisely when `R=k`: already the endomorphisms of the generator detect necessity, and when `R=k` the minimal model is exactly `L`. In particular the nonsymmetric input of the single-sphere construction, whose actual singular endomorphism dg algebra is quasi-isomorphic to `L`, already has this classical negative spherical category as its full thick closure in its own singularity category. Its singular category need not have a global Serre functor for that last internal equivalence.

For the symmetric example, this faithful exact functor sends `v` to `δu`; the larger stable category has additional degree-zero arrows given by the infinite radical described above. The faithful functor admits no exact retraction if `J≠0`. In fact the connecting map `λ` belongs to both `J R*` and `R*J`: the annihilator of `JR*` under evaluation is `{x∈R:xJ=0}⊂J`, since an element outside `J` is a unit; use `λ(J)=0` and then the opposite version. Any `k`-linear exact functor taking `X` to an object `Y` with scalar endomorphism ring kills `J` and hence `λ`. In the concrete example this is immediate from `λ=δu`. Its first almost split triangle consequently becomes split. If moreover `Hom(Y,Y[d])=0` for every `d<−1`, all the images of its intervals split into their individual cells. Induct on the triangle

    X[−2(n−1)] → Tₙ → Tₙ₋₁ → X[−2(n−1)+1].

Choose the inductive splitting of the earlier interval compatibly with its last-cell inclusion. The earlier cells have zero maps to the final target by the degree bound. On its last cell, the connecting map is `λ`, already killed. The triangle therefore splits compatibly at this step as well. A symmetric self-orthogonal stable brick satisfies the required degree bound by Serre duality. This explains both the persistence of the spherical meshes inside the example and the loss of those meshes under scalarization.

## Published results used for comparison

K. Diveris and M. Purin, *Vanishing of self-extensions over symmetric algebras*, arXiv:1309.1088v1, Theorem A and the theorem labelled `thm:ZAinfty` in §3, prove the `ℤA∞` constraint for any component of finite extension degree and identify the top group at distance `l` from the mouth: the top degree is `m+2l` and its stable self-extension group is the degree-`m` group at the mouth. They use distance zero at the mouth. Here `m=0` and `l=n−1`. Local source `references/items/arxiv/1309.1088v1/source/arxiv-source.tex`, lines 150–157 and 415–428. They also credit Hoshino's Theorem 1.5 for the boundary condition under vanishing of the positive even self-extensions, and cite Erdmann–Kerner on extensions in quasi-serial components. The explicit complexes, full Tate algebra and description of the infinite radical above are derived directly; no claim of literature priority is made.
