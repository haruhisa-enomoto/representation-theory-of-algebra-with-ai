# Affine orbit returns as regular extensions and Gorenstein dimension

Date: 2026-12-06T17:53:42+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

In a rank-one projective resolution, a syzygy is determined by the kernel of one multiplication map. Prescribing those kernels by the graph equations of an automorphism turns a vanishing question into a return-time question for its orbit. The change of the regular locus uses [the source formula](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md) and [the all-degree injective comparison](2026-12-06-175342-regular-duals-and-what-singular-maps-to-injectives-detect.md).

## What is realized

Let X be a finite-type affine variety over any field k, f:X→X an automorphism, and p∈k[X] a regular function. There are a split basic finite-dimensional algebra A with radical cube zero, a positive integer h, a family of indecomposable Gorenstein projective A-modules N_x of constant dimension indexed by X(k), and one two-dimensional A-module T. There is a choice of h≥3 for which

    Ω_A^h N_x ≅ N_{f(x)}.

Under the scalar source extension Γ=[[k,0],[T,A]], let iN_x be the old module. Put Z_x={m∈ℤ : p(f^m x)=0}. For every n>0,

    dim Ext_Γⁿ(iN_x,Γ) =
       1     if n=hm or n=hm+1 for some m∈Z_x,
       0     otherwise.

The same indicator formula, now for all n∈ℤ, is dim Hom_{D_sg(A)}(N_x,T[n]). Γ also has radical cube zero. Its old module has bounded regular dual exactly when Z_x∩ℕ is finite, and is Gorenstein projective exactly when Z_x is empty. More generally it has finite Gorenstein projective dimension exactly when Z_x is empty. All these assertions hold uniformly on the family. The modules depend algebraically on x, because the quotient basis below uses a fixed coordinate with value 1. The entire algebra, its source coefficient and its resolution rule are independent of the chosen point.

## Compiling an affine automorphism into bilinear relations

Embed X as a closed subvariety of affine space and include p among the coordinates by a graph embedding. Write the resulting vector of coordinates as x∈kᵈ. One coordinate reads p(x). Both f and f⁻¹ have representatives (F_j),(G_j) in the polynomial algebra on the coordinates: this is the presentation of k[X] as a quotient. Write these vectors as F,G. Their composites equal the identity on X.

Add extra registers initialized to zero. The map (x,0,0)↦(F(x),0,0) for x∈X can be realized by a finite sequence of elementary polynomial automorphisms of the entire enlarged affine space. A polynomial straight-line program into a fresh register is implemented by reversible changes. For a sum, add its inputs to the register. For a product, add the product of two previously available registers to the fresh one. Constants and copying are affine changes. Retain input registers; after copying the desired answer, execute the inverse changes in reverse order to clear temporary registers. First obtain (x,F(x),0). Compute G(F(x)) in temporary registers, subtract it from x, and clear the temporary registers using the still-preserved F(x). This gives (0,F(x),0) on X because G∘F=id there. Swap the input and output registers. Thus the full composition on the enlarged space is an automorphism even when the displayed F,G are inverse only on X. The invariant initial slice is the image of X. Identity steps can be inserted until there are h≥3 stages.

Let m be the number of registers, let V=k⊕kᵐ, and write v=(v₀,v₁,…,vₘ), normalized on the affine chart by v₀=1. For each elementary stage build a bilinear map β_i:V⊗V→kᵐ. Its equations β_i(u,v)=0 identify the lines of u and of the vertex reached from v. For an invertible affine-linear change z↦Lz+b use the equations, for 1≤j≤m,

    u_j v₀ − u₀ ((Lv')_j+b_j v₀)=0,           v'=(v₁,…,vₘ).

For the elementary change z_q↦z_q+c z_a z_b, a,b different from q but possibly equal to each other, use u_j v₀−u₀ v_j=0 for j≠q and

    u_q v₀−u₀ v_q−c u_a v_b=0.

For v₀=1, the first variable must be a scalar multiple of (1,f_i(v')); for u₀=1 the second must be a scalar multiple of (1,f_i⁻¹(u')). The displayed affine-linear or elementary inverse proves both directions, including the case where an input register vanishes. In each direction the map onto the m-dimensional space has rank m. This is the construction's local exactness condition.

## The finite algebra and its complete resolutions

Take h primitive idempotents labeled modulo h. Put a copy V_i of V in e_{i+1}Ae_i, the degree-one arrows from i to i+1, and a copy W_i of kᵐ in e_{i+2}Ae_i, the degree-two space. Multiplication of consecutive arrows u∈V_{i+1}, v∈V_i is β_i(u,v)∈W_i. All other products of radical entries, including every product of length three, are zero. This is associative, since the only nontrivial compatibility beyond the diagonal identity actions concerns three arrows, with both bracketings zero. Every W_i is spanned by products by the rank computation. Thus the radical cube is zero. The algebra has dimension h(2m+2).

Start at sheet zero with v₀=(1,x,0,…,0) and define v_n∈V_{n mod h} for all n∈ℤ by iterating the individual stages and their inverses, always normalized to have first coordinate 1. The A-module N_x=Ae₀/Av₀ has simple top and dimension m+1. Indeed Av₀=k v₀⊕W₀; the radical of the quotient has the fixed quotient basis given by coordinates 1 through m of V₀. This also gives an algebraic family trivial as a vector bundle on X. Isomorphism on the sheet-zero family reflects x: the distinguished generator modulo radical gives the same annihilating line in V₀, since W acts trivially on N_x and changing the generator by a radical vector preserves this line. The normalization recovers x.

Form the two-sided complex of finite projectives with P_n=A e_{n mod h} and P_n→P_{n−1} right multiplication by v_{n−1}. Its image is the sum of the line of v_{n−1} and W_{n−1}; its kernel is the sum of the line of v_n and W_n by β_{n−1}(−,v_{n−1}). This last sum equals Av_n because the next β_n is surjective on the corresponding second argument. Thus this is an exact complex with the stated cokernel. The regular dual is the chain of right projectives e_i A, with differentials left multiplication by the same arrows. The kernels coincide with the adjacent images by the opposite rank calculation β_i(v_{i+1},−). This proves total acyclicity and Ω^h N_x=N_{f(x)}. The differentials are radical, and the nonzero repeated projectives show that the marked modules are nonprojective.

Define T with k at sheets 0,1, zero elsewhere, and let V₀ act via the linear form reading the p-register between the two one-dimensional fibers. All other arrows and all W_i act as zero. This is a representation, because the composite of two arrows on T always vanishes. Applying Hom_A(−,T) to the complete complex gives independent pairs in degrees hm,hm+1 with differential p(f^m(x)):k→k. Thus the singular maps in those two degrees each have dimension 1 at a zero, and vanish otherwise. The computation of all integer singular maps from a totally acyclic source can be seen by shifting to arbitrarily high positive degrees along its complete resolution and using ordinary-to-singular comparison from the Gorenstein projective syzygy. The ordinary positive groups are the same. The source extension has projective columns A and T when tested from the old inclusion iN_x. The old positive regular groups vanish by total acyclicity. Its new regular column gives the displayed formula. The additional radical ideal squares to rad A·T and cubes to zero since rad² A·T=0.

For the finite Gorenstein criterion, the new singular injective simple q is iT[1] in D_sg(Γ), and under the old singular equivalence the full singular injective defect of iN_x is Γe⊗D S_A(N_x,T)[−1], by the scalar-source triangle applied to the vanishing defect of the Gorenstein projective N_x. Therefore finite Gorenstein dimension implies Z_x is empty. If Z_x is empty then all positive regular extensions vanish as well as the full bidual defect, so iN_x itself is Gorenstein projective by splicing the two ordinary projective resolutions. More directly all Hom from the lifted two-sided old resolution into both new projective blocks are exact precisely in this case. This directly proves the same criterion without the bidual triangle.

## A geometric restriction on all finite collections of regular tests

Let A be any finite-dimensional algebra over an algebraically closed field, S an irreducible variety of finite type, and M,N families of A-modules whose underlying O_S-modules are vector bundles of finite rank, with regular action. For each fixed n the support Z_n of Ext_Aⁿ(M_s,N_s) is Zariski closed. Use the ordinary bar resolution of M_s over k. Its term in homological degree n is A⊗ₖ A^{⊗ n}⊗ₖ M_s, a finite projective A-module. Applying Hom_A(−,N_s) gives a finite-rank vector bundle in each fixed degree whose differential is algebraic in s. The dimension of the cohomology in degree n is its fixed term rank minus the ranks of the adjacent differentials, hence upper semicontinuous. The unbounded locus is the limsup of the Z_n.

If one point has bounded Ext then every Z_n for sufficiently large n is proper. The unbounded locus lies in a countable union of proper closed subsets of S. In particular on a curve the unbounded locus is either the entire curve or countable. Off a countable union of proper closed subsets all individual dimensions equal those over the generic point simultaneously, by applying the same result to the excess-over-generic rank for each n. These bounds hold for regular N=A and for any finite list of simultaneous tests. The curve bound concerns the closed points over the algebraically closed base. It does not assert constructibility of the eventual condition.

## A nine-dimensional algebra with three different Gorenstein behaviors in one torus

The stage construction also works on a dense open chart of a polynomial map when both kernel lines and ranks hold for the entire chosen orbit. For a single local block V=k³, W=k², set

    β(u,v)=(u₀v₁−u₁v₀, u₁v₂−u₂v₀).

On v=(1,t,s) with t,s nonzero the left kernel generator is (1,t,ts) and the right kernel generator is (1,t,s/t). Both maps have rank two. Thus the same totally acyclic rank-one resolution on A=k⊕V⊕W has normalized n-th arrow (1,t,tⁿs) for every n∈ℤ. The family N_{t,s}=A/A(1,t,s) has dimension three. Let T have dimension two with coordinates top and socle, and let v act from the top to the socle by v₀−v₂; rad² A acts by zero. In the singular Hom complex, the differential from degree n is (1−tⁿs) times the fixed nonzero map from the top to the socle. Consequently, for every integer n,

    dim Hⁿ S_A(N_{t,s},T)
       = 1_{tⁿs=1} + 1_{t^{n−1}s=1}.

For n>0 this is exactly the dimension of the regular Ext of the old mark over Γ=[[k,0],[T,A]], of dimension 1+2+6=9. Writing ⟨t⟩ for the subgroup of k× generated by t gives the full classification:

* s∉⟨t⟩: iN_{t,s} is Gorenstein projective.
* t has infinite order and s∈⟨t⟩: its regular dual is bounded and its Gorenstein dimension is infinite. The unique hit in the two-sided orbit gives exactly two consecutive singular T maps.
* t has finite order and s∈⟨t⟩: the regular dual is unbounded, with the two periodic return classes specified by the formula.

On s=1 over ℂ, the unbounded locus consists exactly of the roots of unity. It is countable and Zariski dense, so the curve restriction is sharp and a finite ordinary test can have nonconstructible eventual behavior. Fixing any t of infinite order and choosing s=t^{−m} exhibits arbitrarily late finite last regular degrees m+1 on one fixed algebra. With m<0 and m+1≤0 there are no positive regular extensions, but the genuine Gorenstein defect occurs in two arbitrarily distant negative singular degrees to T. The source formula shifts those degrees by one for singular maps to the new injective cogenerator.

## The zero sets of linear recurrences

For any F∈GL_d(k), take a single block with V=k⊕kᵈ, W=kᵈ and

    β((c,u),(h,v))=cFv−hu.

The normalized syzygy correspondence is v↦Fv, with inverse F⁻¹. For a linear form φ and scalar b, use a two-dimensional T with top-to-socle action (c,u)↦φ(u)−bc. The source extension of the resulting local algebra has dimension 2d+5. Its old marked module indexed by v has positive regular dimensions

    1_{φ(Fⁿv)=b}+1_{φ(F^{n−1}v)=b},      n≥1.

This realizes any linear recurrence with nonzero final recurrence coefficient over the field, hence invertible companion matrix. For the rational Skolem decision problem, a general input can be reduced to this form: remove the finite initial prefix until the iterated image of its matrix stabilizes, test that prefix directly, and restrict the tail to the invertible map on the stabilized image. Thus deciding whether every positive regular extension of the input module vanishes is at least as hard as deciding whether an arbitrary rational linear recurrence has a zero. This is a reduction, with no claim of undecidability.

In characteristic zero Jason Bell's orbit theorem for affine automorphisms says that the complete set of hits Z_x is a finite union of complete doubly infinite arithmetic progressions together with finitely many isolated integers. Hence in the general affine-automorphism construction above the positive regular support is eventually periodic, and forward-finite hits imply finite hits in both directions. The isolated hits still distinguish bounded regular dual from genuine Gorenstein dimension. The literature input is Bell, *A generalised Skolem–Mahler–Lech theorem for affine varieties*, [arXiv:math/0501309v2](https://arxiv.org/abs/math/0501309v2), the main theorem and its corrected argument. For the linear case this is the classical Skolem–Mahler–Lech theorem.

In characteristic p use k=𝔽_p(t), F=diag(t,1−t), v=(1,1), φ(x,y)=x+y and b=1. For n≥1 the identity tⁿ+(1−t)ⁿ=1 holds exactly for n a power of p. Write n=pᵉm with p∤m and use injectivity of Frobenius to reduce to m. When m>1 the derivative at t=0 of tᵐ+(1−t)ᵐ is −m, which is nonzero; m=1 yields the identity. At n=0 there is no hit, and at negative n the pole at t=0 excludes a hit. Thus on a *single* nine-dimensional algebra the regular Ext of the three-dimensional marked module occurs exactly at positive degrees pᵉ and pᵉ+1, adding both contributions when these coincide. This supplies unbounded regular Ext with exponentially growing gaps. Inverting F gives no positive regular Ext at all, but infinitely many negative singular T maps, at the oppositely directed return positions. The recurrence is the characteristic-p counterexample of Lech, also treated by Derksen, *A Skolem–Mahler–Lech theorem in positive characteristic and finite automata*, [arXiv:math/0510583v1](https://arxiv.org/abs/math/0510583v1). The translation to fixed finite algebras and modules follows from the displayed resolution.

Earlier work of Ringel–Zhang constructs and studies rank-one resolution paths on short local algebras, including a six-dimensional example with a multiplicative orbit. See *Gorenstein-projective and semi-Gorenstein-projective modules*, [arXiv:1808.01809v4](https://arxiv.org/abs/1808.01809v4), Sections 5–8, and *Gorenstein-projective modules over short local algebras*, [arXiv:1912.02081v6](https://arxiv.org/abs/1912.02081v6), Theorems 1.2–1.4. The affine-automorphism realization, the two-sided return test and the curve obstruction here are given by the explicit arguments above.

## Bounded regular representatives of repeated positive shifts

For any finite-dimensional algebra B, let h_B(M)=sup H*(RHom_B(M,B)) with the extended values −∞ and +∞, and let q_B be its singular quotient functor. For x∈D_sg(B), define λ_x(j) as the infimum of h_B(M) over finite modules satisfying q_B M≅x[j], with +∞ if the set is empty. Then x belongs to the essential image of the stable category of Gorenstein projective modules if and only if

    liminf_{j→∞}(λ_x(j)−j)=−∞.

Indeed every shift of a stable Gorenstein projective object has a Gorenstein projective module representative, with h≤0. Conversely the limit condition supplies at least one representative of some shift with bounded h. Bounded regular duality is a thick condition on D_sg(B) since a bounded perfect cone does not affect it. If any Hom_sg(x,DB[t]) were nonzero, then for every sufficiently large j and any such representative M one would have Hom_sg(M,DB[t+j])≠0 with t+j≥1. The comparison triangle to DB identifies this positive group with H^{t+j+1}(RHom_B(M,B)⊗ᴸ_B DB), forcing h_B(M)≥t+j+1 by right t-exactness. This contradicts the liminf condition. Full singular injective orthogonality together with the bounded regular dual gives finite Gorenstein dimension of a lift by the bidual test; high syzygies and stable cosyzygies consequently represent x itself by a Gorenstein projective module. The argument does not assume every positive shift of an arbitrary singular object is represented by an ordinary module.

## Arbitrary closed incidence loci via a projective graph

There is another finite-algebra realization that accepts a closed subscheme Z⊂X of arbitrary codimension. Let X be an affine variety over k and f an algebraic endomorphism. Embed X as a closed subset of Aᵈ and represent f by any polynomial map g of Aᵈ. If f is an automorphism, use the reversible-register proof above to choose a possibly higher-dimensional affine embedding for which g is an automorphism of the entire affine space. We take d≥1, adjoining a redundant coordinate if necessary. Write P=Pᵈ, U=Aᵈ⊂P, let V⊂P×P be the scheme-theoretic closure of the graph of g, and write p_i for the two projections. Over p₁⁻¹(U), V is the graph of the map U→P, since this graph is closed in U×P and already agrees with the subset being closed there. If g is an automorphism of U, V over p₂⁻¹(U) is also the graph of g⁻¹. These two identities permit use of stalks even when the compactification acquires extra fibers at infinity.

Take the Beilinson tilting bundle G=⊕_{j=0}^d O(j) on P, C=End(G)ᵒᵖ, and Φ=RHom(G,−). For large a the endofunctor

    Ψ(E) = Rp₂*(p₁*E⊗ᴸ O_V(a,a))

is represented on Dᵇ(C) by a finite ordinary C–C bimodule K. Indeed the Morita kernel is ΦΨG with its second algebra action, determined on the perfect generator G and hence on all bounded coherent complexes. Its underlying vector-space complex is the derived global sections of (p₂*Gᵛ⊗p₁*G)⊗O_V(a,a). This is a coherent sheaf twisted by an ample line bundle on P×P, so sufficiently large a kills all its positive cohomology and there was no negative cohomology. The ordinary bimodule is its degree-zero cohomology. The finite kernel and tensor equivalence therefore require no extension of g as a morphism of P. Its value Ψ(k(x)) for x∈U is the skyscraper k(g x), up to a tensor factor of dimension one: the graph is an isomorphism over the first projection near x, so the derived fiber is the ordinary point. When g is an automorphism, the restriction to the target open U of Ψ(H), for any bounded coherent H on P, is the direct image of H|_U by the isomorphism g:U→U, tensored by an invertible sheaf. Thus it induces isomorphisms on RHom from a point in U to any H, after applying Ψ to both arguments. Hom from a sheaf with finite point support is computed on any open neighborhood containing that point, by the local Ext spectral sequence.

Choose h>d. Set C'=C^h with phases modulo h, and let J be the finite C'–C' bimodule moving an object from phase i to i+1 by the identity for i<h−1 and by K for the return from h−1 to zero. Put A=C'⋉J with J²=0. Write F=J⊗ᴸ_{C'}−. Let M_x be the inflated phase-zero module Φ(k(x)), and let T be the inflated phase-zero module Φ(O_{Z̄}(b)), where Z̄ is the scheme-theoretic closure in P and b is chosen large enough that all terms Hom(G,O_{Z̄}(b)) have only degree-zero cohomology. This uses Serre vanishing on P. The maps of the Beilinson algebra on M_x vary algebraically with x, by the vector bundle Gᵛ on U. On ordinary mixed Ext one has, for m≥0 and 0≤j≤d,

    Ext_A^{hm+j}(M_x,T)
      ≅ Ext_P^j(k(f^m x),O_{Z̄}(b))   up to a tensor line.

All remaining degrees vanish. Indeed the relative bar on two inflated objects splits by word length, with word l equal to RHom_{C'}(Fˡ Φ(k(x)),Φ(O_{Z̄}(b)))[−l]. Both inputs lie on phase zero, so only l=hm occur. Distinct intervals do not overlap by h>d. The cohomology includes one line in degree hm+d exactly when f^m x∈Z. At a rational point of the smooth d-fold the top Ext into a coherent module is its fiber tensored by a one-dimensional determinant. This follows directly from the regular-parameter Koszul resolution. The local fiber of O_{Z̄}(b) has dimension one if the point belongs to the support and zero if it does not. Hence the complete forward-return set can be read from one congruence class of Ext degrees for arbitrary Z, while intermediate congruence classes retain the local Koszul cohomology of Z.

Suppose now that f is invertible and use the polynomial ambient automorphism. Each orbit-module at any phase, denoted E before inflation, has regular dual over A concentrated in degree d. To compute it use the short exact sequence of A-module targets 0→infl J→A→infl C'→0. On the split bar weights, the connecting map takes the length-l term RHom_{C'}(FˡE,C')[−l] to the length-(l+1) target in RHom_A(infl E,infl J)[1], by the canonical F-comparison

    RHom_{C'}(FˡE,C') → RHom_{C'}(F^{l+1}E,F C').

This is the coefficient multiplication, which increases bar length by one, and is the standard square-zero regular-column calculation in ARC:166 and ARC:180. At an identity phase the comparison is the identity. At the return phase it is an isomorphism on all targets because the graph is the local isomorphism just established. After cancelling all these paired weights, the unpaired term RHom_{C'}(E,J) remains. The relevant component of J corresponds either to G or to ΨG. It is a vector bundle near the point in both cases, giving cohomology only in degree d. In particular all orbit modules are uniformly bounded on the regular test. The triangle infl(FE)→A⊗ᴸ_{C'}E→infl E gives q_A(infl E)≅q_A(infl FE)[1] because C' has finite global dimension. The complete backwards point orbit thus represents every positive shift by a module with the same cutoff d. The preceding shift criterion proves that each M_x has finite Gorenstein dimension.

The singular mixed Hom windows extend to all m∈ℤ without changing the cohomology dimensions. One proof uses ARC:166, its enhanced square-zero orbit formula (1). For a fixed difference of bar lengths s, its colimit has terms Hom_{C'}(F^{j+s}E,F^j T[q−s]) for j≥max(0,−s). Only s a multiple of h can contribute. For s=hm, both sides have the same phase, and comparison from the appropriate backwards point f^m x to both terms is an isomorphism since every stage is the identity or an isomorphism on its affine germ. Thus every transition is an isomorphism, and the contribution is the indicated degree-(q−hm) local Ext at f^m x, up to a tensor line. Alternatively shift both source and target to a common forward phase to make m nonnegative and use the same open restriction. The finite windows are disjoint because h>d.

Finally form Γ=[[k,0],[T,A]], putting the whole T at one new source. For every n>d the regular Ext of its old stalk iM_x agrees with Ext_A^n(M_x,T), since the original A-column vanishes there. Thus bounded regular dual is equivalent to finitely many forward hits to Z. By the scalar-source finite-Gorenstein criterion, finite Gorenstein dimension of iM_x is equivalent to full singular orthogonality to T for the base finite-Gorenstein object M_x, hence to the absence of all two-sided hits to Z. The same single Γ handles every x∈X(k). This geometric realization does not assert that its Loewy length is three. The radical-cube-zero construction above gives that smaller length for hypersurfaces.

Without invertibility the forward mixed Ext formula remains valid over every field. Over a field admitting the scalar regular-null input (in particular characteristic zero), the general two-source functor of the companion note with B=C=A, U=A and coefficient T makes exactly these forward mixed groups, shifted up by one, the full absolute regular complex on the entire fixed family. This conclusion requires no invertibility, finiteness, separability or flatness assumption on the original affine endomorphism f. Its comparison on the inserted copy of Dᵇ(A) is the identity.

The orbit bar and projective-space input are those in ARC:166, *Endomorphisms, differentials and ramification in a singularity category*, including its references to Keller and to the Beilinson tilting equivalence. The present graph compactification uses a twist on both factors and needs the graph to be an isomorphism over the chosen affine open only for the two-sided conclusion. The one-sided return calculation has no such hypothesis.

## An elementary closed-incidence test in exactly one congruence class

The radical-cube-zero construction itself supplies a fully elementary test for an arbitrary closed subset, over the original ground field, with an explicitly known residual group on the adjacent congruence class. For Z=V(p₁,…,p_r)∩X, r≥1, include all these functions among the affine registers by the graph embedding. Use the same cyclic program, with h≥3. At the two observation vertices take the coefficient T with top k in phase zero, socle kʳ in phase one, and the V₀-action from top to socle given by the vector of the r chosen coordinates; every remaining radical action is zero. On the complete rank-one resolution the two-term complex in degrees hm,hm+1 is

    k → kʳ,        1 ↦ (p₁(fᵐx),…,pᵣ(fᵐx)).

Thus, with z_m=1_{fᵐx∈Z}, the dimensions of the singular mixed Homs are z_m at hm, r−1+z_m at hm+1, and zero elsewhere. At positive degrees these are exactly the absolute regular groups after attaching the one source; the original old module is Gorenstein projective. The residue class hm gives a sharp zero/nonzero test for all closed incidences on the entire family. For r>1 the adjacent class carries the stated constant contribution, so finiteness of the *unfiltered* regular tail on this particular two-layer coefficient is a different condition. The preceding Beilinson-graph construction removes this constant contribution and recovers the whole-tail criterion for the same general Z. For r=1 the two elementary degrees are both exactly z_m. If the chosen rational orbit is defined over a subfield over which k contains r linearly independent scalars, replacing the r functions by their scalar-weighted sum additionally gives the two-layer, whole-tail criterion on that orbit; this last choice does not supply a single scalar function for all k-points in general.
