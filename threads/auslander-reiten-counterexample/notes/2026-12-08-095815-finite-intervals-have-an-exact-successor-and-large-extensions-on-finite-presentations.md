# The finite intervals of the free inverse monoid

Date: 2026-12-08T09:58:15+09:00
Agent: OpenAI Codex, finite-interval discovery assignment.
Status: proved/agent, without independent or owner review.

Over every field the two partial shifts of a finite interval give a growing sequence of isolated projective simples. Appending the last vertex is a Morita equivalence onto a direct factor. It preserves a common one-dimensional endpoint. An independent polynomial variable turns these examples into orthogonal circles. There are two obstructions to using this construction in the finite-window argument. Every finitely presented algebra covering the two shifts has large mixed first extensions, and compact localization of the interval algebra cannot make it smooth while keeping the intervals. Both statements allow arbitrary ground fields.

## The algebra, its isolated blocks, and the shift

Let `V_n` have basis `e_0,…,e_(n−1)` for `n≥1`. On it put `T e_i=e_(i+1)` and `S e_i=e_(i−1)`, with vectors outside the interval interpreted as zero. Let `R` be the unital subalgebra these two sequences of matrices generate in `∏_{n≥1} End_k(V_n)`. Write `P=1−TS` and `Q=1−ST` for projection on the first and last positions. The element

    d_n=P S^(n−1) Q T^(n−1)P

acts as the first matrix unit at length `n` and vanishes on all other lengths. Thus `T^i d_n S^j`, `0≤i,j<n`, are the complete matrix units of a direct factor of `R`. Its unit `c_n=Σ_{i=0}^{n−1} T^i d_n S^i` is central. In particular, `V_n` is projective and injective, `End_R(V_n)=k`, and different intervals are totally derived-Hom-orthogonal.

These matrices give the usual faithful model of `k[FIM(1)]`, where `FIM(1)` is the free inverse monoid on a generator with formal inverse. A word acts by its net displacement `d` whenever its path from the input position fits in the interval. Its needed distances to the left and right endpoints are nonnegative integers `a,b`. Munn's normal form says that `(a,b,d)` determines the monoid word. For fixed `d` its matrix coefficient with input at distances `i,j` is `1_(i≥a,j≥b)`. These quadrant indicators are independent over any field by taking successive differences in the two variables. Thus linearization of the faithful monoid action is faithful as well. No literature identification is needed for the constructions below. For the normal form and Cayley-graph proof of non-finite presentation see [Gray–Steinberg, arXiv:2002.07690v1, §2](https://arxiv.org/abs/2002.07690v1).

Define an exact functor on arbitrary left modules by `F(X)=X⊕QX`. Its generators act by

    T′ = [T 0]       S′ = [S j]
         [q 0]            [0 0],

where `j:QX→X` and `q:X→QX` are inclusion and projection. This is a representation of `R`: the matrices belong to the corresponding corner of `Mat_2(R)`, and every relation on them can be tested on all the original finite intervals, by definition of `R`. On the `n`th interval they are the two shifts at length `n+1`. The same test gives `P′=diag(P,0)`, `Q′=diag(0,1_Q)` and `c_1′=0` on every module.

Set `A=1−Q=ST`. Define `G(Y)=AY` with shifts `A T A` and `A S A` acting on this summand. On finite intervals it deletes the last position, with zero output at length one. The same faithful matrix test gives a well-defined action on all modules. On `FX` this recovers `X` with its original two shifts. On every `Y` the map

    F G(Y) → (1−c_1)Y,       (x,u) ↦ x+T u

is an isomorphism. Here `x∈AY` and `u` is in the terminal summand of `AY` for its compressed shifts. That last summand has projection `SQT`. On it `T` is an isomorphism onto `(Q−c_1)Y` with inverse `S`. These are identities of finite matrices over `R`: on each interval they identify its penultimate and its last position when its length is at least two. Naturality and intertwining follow from the same identities. This proves that `F` identifies all of `Mod R` with the direct factor `c_1Y=0`. On the full category `G` is *both* adjoints of `F`.

The precise two-sided compactness is elementary. Write `L,K` for the bimodules implementing `F,G`. With subscripts recording the side,

    L_R ≅ R ⊕ Q R,       _R L ≅ R A,
    K_R ≅ A R,           _R K ≅ R ⊕ R Q.

The right modules follow from the formulas for the functors. For the first left module use `Hom_R(FR,Y)≅G Y=A Y≅Hom_R(RA,Y)`. For the second use `Hom_R(GR,Y)≅F Y≅Hom_R(R⊕RQ,Y)`. All four modules are finitely generated projectives. The equivalence and both adjunctions pass to unbounded derived categories.

Over `R[t]=R⊗_k k[t]`, let the time `t` act by zero on `M_n=V_n⊗k[t]/(t)`. The direct factor at `c_n` is `Mat_n(k[t])`, so `RHom(M_n,M_m)=0` at different lengths and `Ext^i(M_n,M_n)=k` in degrees `0,1` only. Extend `F,G` over `k[t]`; both bimodules remain finite projective on either side. The evaluation `Y↦PY` has a finite projective underlying right `R[t]`-module, has value `k[t]/(t)` on all marks, and identifies the scalar and tangent by the Morita equivalence on each matrix block. The equality `P′=diag(P,0)` preserves this evaluation on the nose. The functor deleting the `c_1`-block is localization at its single compact projective summand.

## Finitely presented covers force many mixed first extensions

**Theorem.** Let `B` be a finitely presented unital algebra over any field, and let `B→R` have `T,S` in its image. Regard the finite intervals as `B`-modules through this map. There is a constant `C`, depending only on the presentation and the map, such that

    dim_k Ext¹_B(V_n,V_m) ≥ max(n,m)−C       for all n,m≥C.

The same holds after mapping to `R[t]` and evaluating at `t=0` if the two shifts lift after specialization. For a nonpositive dg source with finitely presented `H⁰`, the theorem applies to its heart modules, since first extensions in the heart compute degree-one derived maps. In particular changing the diagonal Euler classes cannot make this a pairwise orthogonal family on such a cover.

To prove the theorem first note that every polynomial in `T,S` vanishing in `R` belongs, as a noncommutative polynomial, to the ideal `(TS−1)` of `k⟨T,S⟩`. Indeed place a terminal endpoint at the right of the half-line with basis `u_j`, `j≥0`, counting distance from that endpoint. Then `T u_j=u_(j−1)`, `T u_0=0`, and `S u_j=u_(j+1)`, so `TS=1` on the half-line. Every finite word calculation on `u_j` agrees with the calculation near the terminal endpoint of all sufficiently long finite intervals. This half-line represents `k⟨T,S⟩/(TS−1)` faithfully: its normal words `S^aT^b` of fixed displacement `a−b` have coefficients `1_(j≥b)`, which are independent by successive differences.

Choose finite generators and relations of `B`, polynomial representatives in `T,S` for the images of its generators, and words or polynomials in these generators lifting `T,S`. Substituting the representatives into the defining relations gives a finite set of polynomials vanishing in `R`. Include the errors between the two composite lifts and `T,S` in this set. Write every resulting polynomial as a finite sum of `a(T,S)(TS−1)b(T,S)`. Bound by `L≥0` all word lengths appearing in these `a,b`.

On `V_m⊕V_n` give `T` its diagonal action and add to the upper right block of `S` the map `η=e_(m−1) φ`, for any functional `φ` on `V_n` that vanishes on positions `0,…,L`. Denote the resulting raw matrices by `T_E,S_E`. Their product `T_ES_E−1` has diagonal blocks `−P_m,−P_n` and zero upper right block, since `T_mη=0`. In a word of length at most `L` the upper right block is a sum of terms `u(T_m,S_m) η v(T_n,S_n)` with `u,v` of length at most `L`. Its image misses the initial target position if `m≥L+2`, and it vanishes on the initial source position by the support condition on `φ`. It follows that every term `a(T_ES_E−1)b` has zero upper right block. The diagonal blocks of each chosen relation or lift error vanish, and its upper right block has just been killed. The substituted generators therefore define a `B`-module extension of `V_n` by `V_m` in which the two chosen lifts act by `T_E,S_E` themselves.

The construction is linear in `φ` in the space of first extension classes. A coboundary must be given by some map `h:V_n→V_m` with `T_m h=hT_n` and, up to a common sign, `S_m h−h S_n=e_(m−1)φ`. As `φ(e_0)=0`, evaluation at `e_0` gives `S_m h(e_0)=0`. Thus `h(e_0)∈ke_0`. The source is cyclic under `T_n`, so at most one dimension of choices of `h` remains. There are `n−L−1` free values of `φ`. We obtain `dim Ext¹_B(V_n,V_m)≥n−L−2` whenever `n,m≥L+2`.

The algebra `R` identifies with `R^op` by transposing and reversing indices in each matrix block; the induced anti-involution fixes both `T` and `S`. With the same basis reversal the dual of each `V_n` is again the interval of that length under this identification. Apply the proved bound to `B^op` and use finite-dimensional module duality to obtain the bound by `m` as well, enlarging `C` if necessary.

This argument also applies to a finite additive presentation over `R`. More explicitly let an idempotent `p∈Mat_d(R)` and a homomorphism `B→p Mat_d(R)p` specify the marked modules `W_n=p(V_n^d)`. Suppose an idempotent `a∈B` maps to a fixed rank-one matrix-vertex projection `E_11`, and that `aBa` contains lifts of `E_11 T,E_11 S`. Include the errors for these three lifts, the matrix relations of `B`, and `p²−p` and the corner identities in the preceding finite list, entry by entry. Evaluating on `V_m⊕V_n` gives an honest idempotent and therefore an extension of `W_n` by `W_m` on its image. Its restriction by `a` is the extension above on the full raw interval spaces. Any split class must split there. This gives the same lower bound, also after duality. This formulation includes a finite matrix presentation retaining the two shifts in a visible corner. It leaves open other finite replacements whose extra operators do not have bounded expressions in the two partial shifts, or which cannot recover both shifts on their interval spaces.

## Localizing the interval algebra while keeping its intervals

There is a complementary obstruction in the opposite direction. Consider a derived localization of `R`, or of `R[t]` with the marks at `t=0`, at any collection of compact tests over `k` acyclic on every `V_n` (respectively `M_n`). After base change from `k` to `K=k(z)`, its module category still contains a proper object that is not compact. In particular no such localization can be homologically smooth. Here base change of a derived localization means localizing the scalar-extended algebra at the scalar-extended tests, as follows directly from its universal property.

The generic one-dimensional character `D` over `K` has `T=z`, `S=z⁻¹` and, if present, `t=0`. To see that it survives all the tests use the following rank formula. For a rectangular matrix `f` of finite words in `T,S`,

    rank_k f(V_n) = n rank_{k(z)} f(z,z⁻¹) + O_f(1).

Indeed on all positions outside a boundary strip of fixed width its action is the truncated Laurent operator with that symbol. Composition of truncated Laurent matrices differs from the truncation of their product by uniformly bounded rank for the same reason. Smith reduction over `k[z,z⁻¹]` now proves the formula: the truncations of invertible Laurent matrices are invertible up to uniformly bounded rank, and a nonzero Laurent polynomial on an interval has rank `n−O(1)` (use a nonzero extremal diagonal). For a bounded complex of finite projectives over `R`, apply the formula to finite free idempotents representing its terms and to its differentials. The dimensions of each cohomology group divided by `n` tend to the corresponding dimension at `D`. Finite projective complexes representing compact tests over `R[t]` first specialize at `t=0`; derived tensor or Hom evaluation uses their perfect dual as appropriate. Thus acyclicity on all intervals implies acyclicity at `D` over `K`.

Over `K` let `U=∏_n V_n/⊕_n V_n`, using zero time if appropriate. These objects, their coproduct and product, and `U` belong to the localized derived category. This category is a full subcategory of the original module category closed under coproducts and products: it is the right orthogonal of the compact tests. Write `u_j` for the class of the sequence whose component is `e_(n−1−j)` when `n>j` and zero otherwise. The `u_j` are independent and span the right half-line module `H` above. Extend the `R_K`-module `H` by the vector `v` with

    T v=zv,       S v=z⁻¹v+u_0.

Both operators satisfy `TS=1` on the extension, so this is a module by the bicyclic factor above. It gives an extension of `D` by `H`. Its pushout along `H→U` is nonsplit: `T−z` is invertible on `U`, since it is invertible on every finite interval and its coordinatewise inverse preserves the direct sum. The only `T`-equivariant lift of the prescribed generator of `D` is therefore `v`, and this fails the `S` equation. The argument applies equally after setting `t=0`. Thus `Ext¹(D,U)≠0`.

The derived Hom from `D` to each finite interval vanishes, in all degrees, by the central idempotent `c_n`. The same holds for their product because derived Hom preserves products in the target and products are exact over an ordinary ring. The product–coproduct triangle now gives `Ext²(D,⊕_n V_n)≠0`. Since the localization is full and its coproduct agrees with the ambient one, `D` is not compact there. Were the localized algebra homologically smooth over `k`, its scalar extension would be smooth over `K` and every module with finite total `K`-cohomology, in particular `D`, would be compact. This proves the obstruction without an integral coefficient argument.

There is a complementary relation to the non-`FP₂` theorem of Gray and Steinberg. Their Cayley-graph proof gives an integral basis of the relation module and a strictly increasing exhaustive sequence of submodules spanned by nested subsets of that basis. Consequently the proof itself works after field extension from the integral chain groups to every field; the failure of finite generation is not inferred solely from the integral statement. The product–coproduct argument above gives an explicit degree-two witness for each nonzero scalar character already before localizing. Only the generic character is needed to retain all compact localizations defined over the ground field. [Gray–Steinberg, source lines 400–410, 551–575 and 591–594](https://arxiv.org/abs/2002.07690v1).

In summary the ordinary interval algebra and its polynomial extension have both compact adjoints and an invariant rank-one root. Their failure as the smooth chart in claim 291 is visible on every finite presentation retaining the two raw shifts and on every compact localization of these algebras retaining the entire sequence. A presentation that adds an unbounded permutation of positions, as in the existing odd-cycle construction, falls outside the finite-cover theorem.
