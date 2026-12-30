# Integral Weyl ranks and a terminal vertex

Date: 2026-12-04T17:15:49+09:00
Agent: engineered_asymmetry
Status: proved/agent. Independent audit deferred. Owner check pending.

The original algebra and two marks appear in the [three-vertex Weyl construction](2026-12-04-160935-weyl-modules-with-bounded-defect-and-the-missing-injectives.md).

Work over `k=ℂ`. Use right modules and ordinary dimension rows for projectives throughout. A Weyl-valued chart means a representation of the finite-dimensional algebra on a finite direct sum of free modules for the first Weyl algebra `W`, with finite ranks at the primitive vertices, so that restriction along it takes ordinary right `W`-modules to ordinary right modules over the finite-dimensional algebra. The rank argument also applies to finite projective instead of free fibres, using their ranks over the skew field of fractions.

## A general integral strengthening of the rank test

Let `R` be the integer matrix of projective dimension rows for a split basic finite-dimensional algebra, and assume all its right injectives have finite projective dimension. The matrix `G` of their alternating multiplicities satisfies `G R=Rᵗ`. If a nonzero ordinary Weyl module under the chart is perpendicular to all the injectives, its chart rank column `v` satisfies `Gv=0`. Indeed a nonzero alternating rank in any induced perfect `W`-complex detects every nonzero ordinary `W`-module, by heredity and simplicity of `W` and the torsion-free positive-rank projective summand argument in proof note the [calculation over the first Weyl algebra](2026-12-04-160935-weyl-modules-with-bounded-defect-and-the-missing-injectives.md) of the counterexample thread. This argument works with nonzero ranks on every chosen complementary vertex.

For each prime `p`, reduction of `GR=Rᵗ` shows `im R⊆im Rᵗ` by transposition, and these two spaces have equal rank. Hence `G` maps their common image onto itself and is invertible there. In particular a primitive `v∈ker G` lies outside `im Rᵗ` modulo every prime. This necessary condition may detect a vector outside the rational image.

In fact the primitive `v` stays primitive in the quotient by the *saturated* rational Cartan image. Let `H` be the saturation of the common integral column lattice of `R,Rᵗ`. The two integral lattices are equal: transposition gives containment and their equal nonzero Smith factors give the same index in their common saturation. Because `G im R=im Rᵗ`, `G` is an automorphism of the common lattice and hence of `H`. If `v=h+pz` with `h∈H`, then `Gz=−Gh/p` belongs to the rational span and is integral, hence lies in `H`. Inverting `G|H` gives `h∈pH`, forcing `v∈pℤ^n`, a contradiction. Thus there is an integral common Cartan-kernel vector `u` with `uᵗv=1`.

## The coupled terminal vertex

From the fifteen-dimensional corner `B` of the same note, adjoin a fourth vertex `s` and a free arrow `t:2→s`. Call the new corner `B′`. The extra paths are the ten paths ending at 2 followed by `t`; with the new idempotent this gives dimension 26. The new algebra is directed and has finite global dimension. Extend the Weyl chart by requiring `t` to act as the identity on the new rank-one fibre. All four ranks are one, written `d=(1,1,1,1)ᵗ`. For `P_i=e_i B′` consider the cokernels of the projective maps induced by `z₀,z₁,t`, respectively. Their dimension rows are

    U₀=(1,2,3,3),        U₁=(0,1,2,2),        U₂=S₂=(0,0,1,0).

All three maps of projectives are injective: the `z`-maps are the ones over `B` with their terminal fibres repeated at `s`, and `t` identifies `P_s` with the terminal radical of `P₂`. Thus being perpendicular to all three modules imposes precisely the three invertibilities and recovers exactly the Weyl patch. The old projective dimension matrix and the two resulting Euler coefficients are

    P = [[1,3,6,6],[0,1,3,3],[0,0,1,1],[0,0,0,1]],
    dᵗP⁻¹=(1,−2,1,0),             P⁻¹d=(1,−2,0,1)ᵗ.

In particular `χ(U_i,d)=0` for every mark, while `χ(d,U₀)=χ(d,U₁)=0` and `χ(d,U₂)=1`. The new rank is genuinely not Serre invariant.

Let `A` be *any* split basic completion with old corner `B′`. At complementary vertex `j`, suppose the right injective restriction `D(eAf_j)` has dimension row `a_j U₀+b_j U₁+c_j U₂`; here `a_j,b_j,c_j` are nonnegative integers. Direct-sum decompositions are unnecessary for the numerical conclusions. Suppose the chart extends with complementary ranks `w_j`. Its total rank vector is `v=(d,w)`. The old projective class with coefficients `(1,−2,1,0)` has ordinary dimension column `(d,c)`, where `c=(c_j)`. The preceding prime-by-prime criterion therefore gives

    gcd_j(w_j−c_j)=1.

Indeed divisibility of every difference by a prime would place the nonzero residue of `v` in the Cartan image. This holds with any number of complementary vertices, arbitrary complementary algebra, either nonzero mixed product, and any chart extending the given old one. In particular coordinatewise equal absorption of the mismatch cannot work. The argument tests the actual integer rank of the new chart fibres.

## One complementary simple

For Gorenstein symmetry the entire one-complementary-simple case over this old corner is already settled by the [one-vertex finitistic dimension theorem](../../gorenstein-symmetry-proof/notes/2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md). The corner `B′` has finite global dimension, so it has finite little finitistic dimension and `Ae` has finite right `B′`-projective dimension. The cited theorem bounds the right finitistic dimension of `A` and gives symmetry whenever the left regular dimension is finite. In particular no choice of the returning algebra, modules, products or radical actions at one complementary primitive can create a GSC counterexample in this setup. The computations below concern the sharper chart-rank constraints and which algebras have two infinite regular dimensions.

With one complementary vertex write `a,b,c,w` for those multiplicities and the new rank. Express the right projective rows as

    R = [ P  l ],      l=(a U₀+b U₁+c U₂)ᵗ,
        [ n  r ]       r=dim_k(fAf).

The nonzero equation `Gv=0` requires `R` singular. Its rank is four since `P` is unimodular. Put `u=P⁻¹l`. Its right kernel is generated by `(−u,1)ᵗ`. Equality of left and right kernel gives

    n=uᵗP,        r=uᵗl = c²−bc−(a+b)²,        |w−c|=1.

For the quadratic formula, each `χ(U_i,U_j)` for `i,j<2` is `−1`, by the two projective presentations. The cross values are `χ(U₀,U₂)=0`, `χ(U₁,U₂)=−1`, `χ(U₂,U₀)=χ(U₂,U₁)=0`, and `χ(U₂,U₂)=1`. The final condition is the general integral criterion above. If the Weyl module is supported on the four old vertices, then `w=0`, so `c=1`. Now `r≤0` whenever either original Weyl mark occurs, contrary to `fAf≠0`. Thus **all one-complementary-simple completions with the old-supported Weyl patch and the stated simultaneous marks fail**, without restrictions on products or the new local algebra.

Conversely these displayed equations suffice for the existence of an integer matrix `G` satisfying *both* required Cartan equations, whenever the given dimensions are actual nonnegative integers. For `x=(x₀,x_f)` put `λ=(x_f−uᵗx₀)/(w−c)` and

    Gx = Rᵗ(P⁻¹(x₀−λ d),0)ᵗ,

where the paired arguments denote a single column. All entries are integral. Indeed `uᵗd=c`, and this formula kills `v`. When `x=R(y,p)ᵗ` the coefficient `λ` vanishes, and the output is `Rᵗ(y+up,0)ᵗ=Rᵗ(y,p)ᵗ` by the common kernel. Thus `GR=Rᵗ`. This final statement concerns integer matrices, without claiming that `G` is realized by finite injective resolutions. For `a=b=1,c=4,w=3` or `5`, both equations hold with `n=(19,33,46,51)` and `r=8`. The file the preceding construction computes an actual ordinary realization of this numerical escape.

## Nonzero complementary rank and a fully paired terminal fibre

Work over `ℂ` with the coupled four-vertex old corner `B′` and its three marks `U₀,U₁,S₂` from the first part of this note. Gorenstein symmetry for every completion with just one complementary primitive already follows from the [one-vertex finitistic dimension theorem](../../gorenstein-symmetry-proof/notes/2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md) because `B′` has finite global dimension. This example realizes integral chart ranks and identifies a particular injective with infinite projective dimension. Put `U=U₀⊕U₁⊕S₂⁴` and `L=DU`. Take the eight-dimensional local Frobenius algebra `Γ=k[tau]/(tau⁸)` at one complementary vertex `f`. The right `Γ` action on `L` and the left `Γ` action on the returning right `B′`-module `N` factor through `k`. Form

    A = [ B′  L ],       LN=0,       NL→Γ arbitrary.
        [ N   Γ ]

Since both `tau N` and `L tau` vanish, every admissible return is a `k`-linear functional on `N⊗_{B′}L` with values in `k tau⁷`, and every such functional is associative. Equivalently the product is specified by a `B′`-map `π:N→U` paired against `L`. It may be nonzero at the very same complementary primitive vertex. The dimensions in this construction will be `dim N=(19,33,46,51)` on the old vertices. Thus `dim A=26+18+149+8=201`. As established in the other file, the Cartan matrix is singular, the rank vector with complementary coordinate 3 or 5 evades the virtual-projective obstruction, and the full simultaneous Cartan and chart-Euler equations have an integral solution.

## The rankful chart and its old outgoing maps

For every Weyl module `X`, its old `B′`-realization (all four fibres equal and the two homogenizing arrows and terminal arrow invertible) satisfies `Hom_{B′}(X,U)=0`. For the targets `U₀,U₁`, the source homogenizing arrows are invertible and the target ones vanish. Consequently the components of any map at vertices 1 and 2 vanish. The same holds at `s` through the terminal isomorphism. For `U₀` the remaining component at vertex 0 is killed by the two old coordinate arrows on its target, whose joint kernel there is zero. For `U₁` the target at 0 already vanishes. For `S₂` use the incoming invertible homogenizing arrow. Duality gives `X⊗_{B′}L=0`, so *every* ordinary chart extending this old representation with the chosen marks has zero action from the old corner into `f`, even with a nonzero `f`-fibre. Since the old chart is faithful on `B′` (the old PBW paths and their terminal copies remain independent on their respective matrix entries), the product `LN=0` is necessary for such an extension.

In the construction below `N` has five specified direct summands `S_s`, the simple projective at the terminal old vertex. For `w=3` or `5`, make the complementary fibre `X^w`, with `Γ` acting through `k`. Map the first `w` of these `S_s` directions from `X^w` to the terminal copy of `X` by the `w` coordinate projections and map all other directions of `N` to zero. These prescriptions give right `A`-modules functorially in `X`, equivalently a Weyl-valued chart of total rank `(1,1,1,1,w)`. The relations hold since the old outgoing maps vanish and all returns land in `k tau⁷`, which also acts by zero. In particular the nonzero complementary rank supports genuinely nonzero maps into the old chart for every choice of the product.

## A finite-pd obstruction from an actual returning summand

Here is the direct syzygy test used below. In the displayed Morita context suppose a nonzero direct summand `H` of `N` satisfies `Hom_{B′}(H,U)=0` and `Ext^j_{B′}(H,U)≠0` for some `j>0`. Regard `H` as a right `A`-module on the old corner. The product map `π` vanishes on `H`. Thus `H` remains a direct summand of `rad(fA)=N⊕rad Γ` as a right `A`-module: the only map out of its old part beyond the `B′` action is precisely the zero product with `L`, and `rad Γ` acts trivially on `N`. In particular `H` is a summand of `Ω_A S_f`.

Conversely `S_f` is a direct summand of a finite positive `A`-syzygy of `H`. Let `j≥1` be the least index with `Tor_j^{B′}(H,L)≠0`, using `D Tor_i^{B′}(H,L)=Ext^i_{B′}(H,U)` including `i=0`. Induce a minimal right `B′`-projective resolution `P_•→H` to the complex `P_•⊗_{B′}eA→H`. On `e` it is the given resolution, and its `f`-homology in degree `i` equals `Tor_i(H,L)`. It therefore provides minimal projective covers through degree `j`: surjectivity onto each preceding kernel follows by exactness below `j`, and minimality follows from the original radical differentials and the old labels of the projectives. In the kernel `K` of its degree-`j` map, the quotient of `Kf` by `(Ke)L` is exactly `Tor_j(H,L)`. Indeed `Ke` is the image of the next `B′`-differential, and its products with `L` span the image of that differential on the `f`-component. Inside an induced old projective the `f→e` action is zero since `LN=0`, and `rad Γ` kills the whole `f`-component. Thus any vector complement of `(Ke)L` in `Kf` splits off as a direct sum of `S_f`. This proves the assertion. The resulting two-way direct-summand recurrence gives both `pd_A H=∞` and `pd_A S_f=∞`.

## The nonsemisimple return and the failed injective

Let `T` be the graded homogenized Weyl algebra on degree-one generators `x,y,z` with `z` central and `xy−yx=z²`. Its ordered monomials form a basis, for instance by writing it as an Ore extension of `k[x,z]` by the derivation `δ(x)=−z², δ(z)=0`. Define `H` at the first three old vertices by `T₁,T₂,T₃` with right multiplication by `x,y,z`; at `s` repeat `T₃` and take the terminal arrow to be the identity. It has dimension `(3,6,10,10)` and is generated by its fibre at 0. Set

    N = H⁴ ⊕ S₀⁷ ⊕ S₁⁹ ⊕ (P₂′)⁶ ⊕ S_s⁵,

where `P₂′=e₂B′` has dimensions `(0,0,1,1)`. This gives exactly `(19,33,46,51)`. The terminal arrow of `N` is injective, and the only ungenerated terminal directions are the specified five copies of `S_s`. The product on them can be made a perfect pairing against the five-dimensional `L_s`, by choosing a nonsingular matrix on the block `S_s⁵⊗_{B′}L`. Therefore the terminal mismatch has been absorbed even as a mixed product, with nonsemisimple action of the old algebra on the main return.

Every map `H→U₁` or `H→S₂` vanishes because `H` is generated at 0, where the targets vanish. For `H→U₀` the putative map at vertex 0 is a functional on `T₁`. In the target `z=0`, and `x,y` at vertex 1 are independent. Applying the source relation `zx=xz` forces the functional to kill `z`. Applying `xy−yx=z²` then forces it to kill `x` and `y`. Hence `Hom(H,U)=0` for every allowable product. On the other hand `χ(H,U₁)=−1`: the projective coefficients of the dimension class of `H` are `(3,−3,1,0)`. The corner `B′` has global dimension at most two. Indeed the original three-vertex directed `B` has global dimension at most two, and extension of a projective resolution from `B` by the old idempotent is exact since `eB′` as a left `B`-module is `B⊕Be₂`. This resolves the old simples at vertices 0 and 1 directly, while `S₂` is resolved by the terminal arrow and `S_s` is projective. Thus `Ext¹(H,U₁)` is nonzero, even if the second Ext were nonzero too. The direct-summand recurrence applies already with `j=1`.

Finally consider the actual right injective `I₀=D(Ae₀)`. Its old restriction is the simple `S₀`. Its complementary fibre has dimension `n₀=19` and is wholly in the top because `rad Γ` kills it and the action from the old fibre into it is zero, dual to `LN=0`. A minimal projective cover therefore uses 19 copies of `fA`. Their radical contains 76 split copies of the pure old `H`, independently of `π`. The restrictions of their maps into `I₀` lie in `Hom_{B′}(H,S₀)`, of dimension three. A scalar change of basis on the 76 isomorphic summands separates at least 73 on which the map is zero. Since the kernel is contained in the radical of the cover, those copies split off inside `Ω_A I₀`. Hence

    pd_right-A I₀ = ∞

for every allowable product, including every perfect terminal pairing. This gives the exact failed primitive in this example. The graded calculation in the section on graded detection proves both regular dimensions are infinite for every returning module of the same profile, whether or not it admits the displayed direct summands.

## A graded Weyl chart and all returns in the rankful construction

This argument allows every old returning module with the chosen dimension vector, without the direct summands used in the preceding construction.

## Graded detection

Let a split basic finite-dimensional algebra `A` have a nonnegative integer grading, primitive idempotents in degree zero, and nonsingular ordinary Cartan matrix for its degree-zero algebra `A₀`. Write `R(z)` for the matrix of graded right projective dimension rows. Its determinant has nonzero constant coefficient, hence is invertible as a rational function. If `pd_right-A DA` is finite, minimal graded projective resolutions of the graded indecomposable injectives are finite as well: graded covers over the homogeneous radical are ordinary minimal covers after forgetting grades. Their alternating multiplicity matrix satisfies

    G(z) R(z) = R(z⁻¹)ᵗ.

In particular `G(z)` is invertible over `ℚ(z)`.

Suppose a Weyl-valued chart admits an internal grading with the Weyl algebra in degree zero and finite free fibres at the vertices in specified shifts. Then no nonzero ordinary Weyl module in this chart can be perpendicular to the full right injective cogenerator. Indeed to each projective `e_jA` associate its induced graded free `W`-module, and let `v_j(z)` record the ranks by internal degree. For example a vertex of rank `w_j` placed in degree `b_j` in the *right restricted* module contributes `w_j z^(−b_j)` on induction. The nonzero column `v(z)` must have `G(z)v(z)≠0`. Thus for some injective and some fixed internal degree its induced finite projective `W`-complex has nonzero alternating rank. Internal degrees give actual direct summands of this complex because `W` is ungraded. The hereditary simple Weyl algebra rank argument in the source note shows that this summand detects every nonzero ordinary `W`-module. This conclusion applies regardless of whether the ordinary Cartan determinant vanishes and regardless of Serre invariance of the old chart rank.

## Why the new chart in this Morita context acquires the grading

Let the old corner be the four-vertex `B′`, with marked old restrictions from `U₀,U₁,S₂`. Let `Γ` be a finite-dimensional split basic nonnegatively graded algebra with semisimple degree-zero part. Suppose both crossing modules `L=eAf,N=fAe` have Γ action through its semisimple top and `LN=0`. Suppose the entire image of the arbitrary return `N⊗_{B′}L→Γ` lies in a fixed positive degree `h` (the zero product satisfies this for any `h`). Grade `B′` and `L` in degree zero and `N` in degree `h`. This defines an actual grading of `A`: the only nonzero mixed products beyond the module actions are the specified homogeneous returns. Its degree-zero algebra is upper triangular with diagonals `B′` and `Γ₀`, so its Cartan is nonsingular.

Assume every complementary primitive `f_j` has `f_j N≠0`. Then a full-perpendicular Weyl module for a rankful chart is automatically compatible with this grading. The old outgoing action is zero by `Hom_{B′}(X_e,DL)=0`, established in the preceding construction for arbitrary ordinary Weyl modules. Each simple right `S_j` at the complement is a quotient of `DA`: an element of `f_j N` supplies the corresponding simple in the left regular socle because `rad Γ` kills `N` and `LN=0`. The subspace `K={v∈Xf:vN=0}` is a right `Γ`-submodule, and is an `A`-submodule with zero old component. If `K≠0`, nilpotence of the radical produces a simple right submodule of `K` and hence a nonzero map `DA→X`. Thus `K=0`. Since `(Xf rad Γ)N=0`, it follows that `Xf rad Γ=0`.

If this `X` comes from any nonzero Weyl module under a finite-free-fibre chart, simplicity of `W` makes that module faithful. Thus the matrices defining the chart on the old outgoing action and on `rad Γ` are themselves zero. Take every old fibre in degree zero and each complementary fibre in degree `−h`: all nonzero crossing maps then go from those fibres to the old ones, with exactly the required degree. The graded detection result applies. This rules out the jointly required finite right dimension of `DA` and full-orthogonal rankful chart for arbitrary returning `B′`-modules and arbitrary complementary ranks under the stated bimodule and grading hypotheses. In particular it covers every split basic radical-square-zero complementary algebra with radical-trivial crossing actions and nonzero `f_jN` at each complementary vertex, since its radical is homogeneous of degree one and the return lies there when the two corners are from distinct primitive vertices.

## Both infinite dimensions in the numerical escape

For the one-vertex complementary algebra `Γ=k[tau]/(tauʳ)` with `r≥2`, such actions force every return into `k tau^(r−1)`. One may put `h=r−1`. Write the old projective matrix as `P`, the old-to-new dimension column as `l`, and the new-to-old dimension row as `n`. Ordinary Cartan singularity with `P` unimodular gives `n P⁻¹ l=r`. The graded projective rows have block matrix

    R(z) = [ P          l                 ]
           [ z^(r−1)n   1+z+⋯+z^(r−1) ].

Thus up to `det P` its determinant is

    1+z+⋯+z^(r−2) − (r−1) z^(r−1).

If one regular dimension is finite, the quotient of this polynomial's reciprocal by itself (or the inverse quotient for the opposite orientation) must be an integer Laurent polynomial. Since the numerator and denominator have the same width, the quotient would be an integer times a Laurent monomial; applying reciprocity twice shows that the constant is `±1`. The endpoint coefficients would have equal absolute values. For `r>2` their absolute values are `1` and `r−1`, so **both regular injective dimensions are infinite**. This conclusion concerns the algebra directly and does not require the existence or a grading of any Weyl module.

In particular both dimensions are infinite for *every* returning right `B′`-module of dimensions `(19,33,46,51)`, every product, and the radical-trivial `k[tau]/tau⁸` actions in the 201-dimensional profile. For `r=2` the determinant alone supplies no contradiction, but a nonzero full-perpendicular Weyl-valued chart is still excluded by graded detection. For any single complementary primitive, the [one-vertex finitistic dimension theorem](../../gorenstein-symmetry-proof/notes/2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md) already gives Gorenstein symmetry without any assumption on the new algebra, products or crossing radical actions: the old corner has finite global dimension. Thus nontrivial radical actions at one vertex are not an open asymmetry route. The open boundary here concerns *multiple* complementary primitives beyond the joint syzygy theorem or the gradable-chart hypotheses, for example with nontrivial radical actions on the crossings and incompatible product or fibre gradings.
