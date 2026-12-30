# Elliptic divisibility sequences in the self-extensions of one finite module

Date: 2026-12-16T14:04:08+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

## 1. The result

Take a smooth Weierstrass cubic E with origin O, and a point P. Over a field k there is a finite-dimensional ordinary algebra Λ, a finite module M and a positive integer t, as large as desired, with

    pd M = ∞,                 Ext^{>0}_Λ(M,Λ) = 0.

For n≥1 the only possible positive self-Ext degrees lie in the disjoint intervals

    [nt−3, nt+7].

The n-th interval is empty unless [n]P=O. When [n]P=O, its first group in degree nt−3 has dimension one. Thus **M violates ARC exactly when P is nontorsion**. The first positive self-extension for torsion P has degree t·ord(P)−3. We may take M indecomposable over a field by deleting projective summands. The multiplicities of projectives in its minimal resolution, measured by total number of indecomposable summands, grow as Θ(n⁶) in the resolution degree n, whether P is torsion or not.

There is a simultaneous version. Let R be a noetherian commutative base ring with such a smooth Weierstrass family and section. There is one finite projective R-algebra and finite projective R-module with the indicated fibre results, before deleting any projectives. At any localization at a discrete valuation ring with nontorsion generic P, we have

    Ext^{nt−3}_Λ(M,M) = 0,           Ext^{nt−2}_Λ(M,M) ≅ R/(f_n),          (1)

where f_n cuts out the intersection of [n]P with O, a unit for disjoint sections. In particular it records **all** the local multiplicities of the elliptic divisibility sequence. The same local formula holds over any local base where f_n is a nonzerodivisor. Over a PID the algebras and modules are finite free. These statements are existence results. No small dimension is claimed.

The input from geometry is simply tensoring by a line bundle on a rational surface. The role of a [degree-zero sheaf in the calculation of the integral axes](2026-12-16-140005-a-compactified-jacobian-behind-the-integral-axes-and-the-cubic-path-calculation.md) led to this question. Here we use an actual smooth elliptic curve and its full group law. We explain the construction in detail because replacing the surface by the curve alone would remove the exceptional objects we need.

Use cohomological shifts, with [1] lowering the positions of entries by one. Write D for the derived dual over R. All Hom complexes, tensor products and fibres of maps between complexes are derived. All sheaf calculations are relative to Spec R.

## 2. An exceptional line and its restriction

Blow up the plane nine times along sections of the successive strict transform of E, in the order

    O, P, −P, O, O, O, O, O, O.

Repeated or coincident points are allowed. The strict transform of E is unchanged as a curve since the centre on E is Cartier. A section in the smooth relative surface is a regular centre, and the construction commutes with arbitrary base change, as one sees in local smooth coordinates. Call the surface S, use i:E→S for the final inclusion, write D_j for the total pullback of the j-th exceptional divisor and H for the plane class. Put

    L=O_S(D₁−D₂),       A=i*L=O_E(O−P),       U=i_* O_E,       U_j=U⊗Lʲ.

The normal line N of E is pulled back from the base. Indeed E has class 3H−ΣD_j, with O_E(H)=O_E(3O), and P+(−P) is linearly equivalent to 2O up to a base line. Here we use the usual identification of a Weierstrass elliptic curve with its degree-zero Picard group by Q↦O_E(Q−O) modulo pullbacks. The last exceptional curve D₉ meets E transversely at O and L|_{D₉} is pulled back from the line L|_O on the base. From here on tensor L by the inverse of this base line, and A by the same pullback, so the evaluations at the last centre and on D₉ have fixed trivializations.

On Perf(S) use the functor

    h(V)=V⊗U.

Write B_n=RHom_S(Lⁿ,O_S) and A_n=RHom_S(U_n,U). The two-term divisor resolution gives

    B_n=RΓ(S,L^{−n}),        A_n=RΓ(E,A^{−n}) ⊕ RΓ(E,A^{−n}⊗N)[−1].      (2)

Indeed multiplication by the equation of E vanishes on U. For n=0, B₀=R and A₀ has locally free cohomology of ranks 1,2,1 in degrees 0,1,2, with the restriction map B₀→A₀ the unit. Rationality here can be used in the elementary form that pulling back the structure sheaf through the blowups preserves its derived sections.

Over a field, for n≠0, B_n has cohomology in [0,1]. Its degree-two part vanishes by duality since K_S+n(D₁−D₂) has plane degree −3 and the plane pullback is nef. Riemann–Roch gives χ=1−n² from (D₁−D₂)²=−2 and K_S·(D₁−D₂)=0. Its H⁰ is at most one-dimensional. Every effective divisor of plane degree zero is supported on the exceptional curves and they are independent in the Picard group. These amplitude bounds carry over in the sense of perfect complexes by base change.

For a degree-zero line on a smooth genus-one curve, a nonzero global section trivializes it, and Riemann–Roch then gives the H¹ test also. More precisely A^{−n} is O_E([n]P−O) up to a base line. For a section Q use

    0→O_E(Q−O)→O_E(Q)→O_E(Q)|_O→0.

The sections of the degree-one middle term form a line with canonical generator and there is no H¹. Evaluation on O is exactly the local equation of Q=O. Thus for n≠0 the first summand of A_n in (2) is, locally, the complex R ─f_n→ R in degrees zero and one. The second is another copy raised by one. The negative index has the same equation up to units by inversion. This description already sees infinitesimal intersections. For example the ideals satisfy (f_n)+(f_l)=(f_{gcd(n,l)}) locally since over any base change [n]P and [l]P are both zero exactly when [gcd(n,l)]P is zero, by Bézout.

## 3. Forming the join

To keep notation distinct from duality, now denote Perf(S) by V and the tensor product of two copies by W. Use exterior tensor products, denoted ⊠. Let P_j=Lʲ⊠Lʲ in W.

Here is the elementary gluing convention used twice below. Given two enhanced categories and a perfect bimodule U′ of maps from the first to the second, glue them by adjoining these maps, with zero maps back. A pair of objects X,Y and a closed degree-zero crossing α defines its cone. Maps between two cones are the fibre

    fib( Hom(X,X′) ⊕ Hom(Y,Y′) → U′(X,Y′) ),
                (a,b) ↦ α′a − bα.

This is the triangular matrix complex. Evaluating on the two endpoints is functorial, with the cone shift removed on the first. All statements work with dg functors represented by bimodules, replacing sources by free cells to calculate the fibres.

For the first gluing take two copies of W, with crossing

    Hom_W( (h⊠1)X, (1⊠h)Y ).

Write C for the resulting perfect category. There is a functor H:W→C taking Z to the cone for

    X=(1⊠h)Z,     Y=(h⊠1)Z,      α=identity of (h⊠h)Z.

Indeed the two functors commute, and their canonical identification gives that arrow naturally. Write C_j=H(P_j). For the maps from C_n to C₀, the fibre is

    K_n=fib( (B_n⊗A_n) ⊕ (A_n⊗B_n) → A_n⊗A_n ),                       (3)

using h on the B terms and a difference. Tensoring simultaneously by L in both coordinates gives an autoequivalence of W and C sending index j to j+1 and commuting with H.

For n=0 the two terms in (3) hit the parts with a unit factor. They have just a common scalar, and the rest of the target contributes the tensor of the two positive parts of A₀ raised by one. Therefore K₀ has its scalar in degree zero and the ranks 4,4,1 in degrees 3,4,5. These are the cohomology groups of the join of two two-tori. We use only this split additive calculation. For n≠0, K_n is zero where [n]P≠O, and in general has perfect amplitude in [0,5]. The last group in degree five is

    H²(A_n)⊗ H²(A_n),

since the domain in (3) ends in degree three. Thus it is one-dimensional on a torsion fibre and locally R/(f_n) on the base. This top group is why the arithmetic signal will have multiplicity one.

## 4. Moving the diagonal into nonpositive degrees

Here is the [two-reading construction](2026-12-16-111558-the-two-readings-split-into-a-product-ideal-and-a-square-zero-ideal.md#1-a-calculation-with-dg-categories) with its functors on the surface. We use the actual fibres of maps, so the calculation also applies at torsion parameters, where maps between distinct labels need not vanish.

On V let a evaluate at the last centre on the strict transform E, and let b take derived restriction to D₉ followed by derived sections. Both give perfect complexes over R. The transverse intersection gives b h=a. On C let ρ evaluate the first endpoint X by a⊠b. Thus ρ H=a⊠a=:ε on W. All these evaluations commute with the translations by the chosen normalization of L. They take the respective marks C_j,P_j to R.

Use T′=C⊗W and the two functors to C

    r(C′⊠Z)=C′⊗ε(Z),          s(C′⊠Z)=H(Z)⊗ρ(C′).

Then ρr=ρs naturally. Glue C to T′ using the bimodule

    U′(X,Y)=fib( Hom_C(X,rY) ⊕ Hom_C(X,sY) → D Hom_C(rY,X) ).

The map takes the difference after ρ, then pairs with the evaluation of the reversed map by trace on perfect complexes over R. This is a bimodule map by naturality of the identification and cyclicity of trace. Put T_j=C_j⊠P_j. Both rT_j and sT_j identify with C_j, compatibly at ρ. Use the two identities and the constant nullhomotopy in the fibre as the crossing from C_j to T_j and denote its cone by Z_j. Denote the new perfect category by B. The same translation by L on all the factors acts by an autoequivalence F on B carrying Z_j to Z_{j+1}. Indeed the three functors and the identification at the root are equivariant, so the crossing bimodules are identified and the inverse translation gives the inverse equivalence.

Write R_n=RHom_B(Z_n,Z₀). We have the two exact fibre descriptions

    V_n=fib( K_n ⊕ K_n → D K_{−n} ),
    R_n=fib( K_n ⊕ (K_n⊗B_n⊗B_n) → V_n ).                             (4)

On the diagonal the projection from the second domain to K₀⊕K₀ via V₀ is (x,y)↦(y−x, aug(y)−x) up to the overall sign, where aug is evaluation at the root followed by the unit. On the positive parts this is an isomorphism. In degree zero the first map in (4) is the difference onto the dual scalar, and the second one maps onto its kernel. The terms dual to positive degrees of K₀ survive raised by two. It follows that

    Hⁱ R₀ = R for i=0,        with ranks 4,4,1 for i=−1,−2,−3,

and zero elsewhere. The terms are locally free and the unit is the stated generator in degree zero.

For n≠0 there is no need to choose splittings or compute the arrows in (4). The amplitude is [−3,7]. If A_n=0 and A_{−n}=0 the whole answer vanishes. Over a field the term in degree −3 is dual to H⁵ K_{−n}, giving exactly the criterion in §1. Locally over a base on which f_n is a nonzerodivisor, the first possible cohomology of D K_{−n} is in degree −4 and there it is

    Ext¹_R(H⁵ K_{−n},R) ≅ R/(f_n).

For example truncate at the top cohomology. The lower truncation has dual with no cohomology before degree −3, since H⁴ is killed by a power of f_n and has no maps into R. The top cohomology has the length-one resolution by multiplication by f_n. Both domains in (4) have no negative cohomology. This proves (1) at the level of individual returns after raising degrees by nt.

## 5. Finiteness and transfer to an ordinary algebra

We give the details of uniformity. The categories are generated by finite directed collections with endomorphism ring R on each generator. On the plane take the three consecutive line bundles. At each blowup keep the old generators by derived pullback and add the exceptional sheaf O(−1) of the exceptional projective line. This is the projective bundle and blowup formula in [Khan, Theorems B and C in the introduction](https://arxiv.org/abs/1810.12858v3), local `references/items/arxiv/1810.12858v3/source/docs/intro.tex` lines 63–90. Here the centres are smooth sections of codimension two and the projective bundle and blowup squares are classical as well as derived. On products use exterior products, by applying the formulas relatively to the other factors. All mapping complexes are perfect over R and commute with base change, by proper flat perfect base change (see [Stacks Project, Cohomology and base change, VI](https://stacks.math.columbia.edu/tag/0A1G)). The divisor maps used in h and b are perfect and their restrictions are calculated by the indicated Koszul resolutions. In the gluing, keep the two collections in order. The crossings are perfect objectwise by their definitions, and a finite directed resolution of their bimodules is obtained by the vertex bar, which terminates since nonidentity strings strictly increase. This gives the same assertions on the two gluings and on the translation kernels.

For detail on strict models, for a finite directed collection take the dg Hom complexes forward, scalar identities on the diagonal and zero backwards. This maps by a quasi-equivalence onto the generating subcategory with full Hom complexes. One obtains a finite projective directed model by proceeding in order of distance between vertices. For a new pair the old paths form a bounded finite projective complex P′ mapping to the actual Hom complex H′. Choose a bounded finite projective representative W′ mapping quasi-isomorphically to the cone of P′→H′. Adjoin W′ as new letters, with the component into P′[1] giving the attaching differential and that into H′ the comparison, with the cone signs. The new Hom is quasi-isomorphic to H′ by the triangle. No smaller distance changes, and the construction terminates. This works also on a single crossing. Functors are represented by their Hom bimodules on these generators, with the same finite replacements. In particular the natural isomorphisms of functors used above are identifications of the derived bimodules. To see the gluing compatibility directly, glue with a projective replacement of the crossing and use lifted maps into the two comparisons. A quasi-isomorphism on the crossing gives a quasi-equivalence, and fibre constructions use homotopies lifting the stated natural identifications. Thus extending an equivariant equivalence does not require any choice of an automorphism of a particular finite quiver presentation.

We have a finite directed dg algebra for B and a finite projective cell bimodule J₀ for F. For the marks the amplitudes at the generators are bounded independently of j. On the surface this follows from the fixed bounded generators, sheaf dimension two and the fixed length of the resolutions of U_j by line bundles. For a cone in each gluing, restriction to the blocks uses the endpoints and the crossing tensored over one block with an endpoint. This only adds a fixed bound by the finite cell property. A finite common amplitude interval for representatives follows by the same vertex filtration, taking a perfect representative in the required interval at each vertex. For a perfect complex the fibrewise amplitude bound allows truncation to a bounded complex of projectives in that interval by splitting off the exact ends.

Shift vertex projectives to make the finite directed model nonpositive with just scalar vertices in degree zero. Take the square-zero dg extension by J₀[t−1] for large t, and its finite ordinary differential line with the translated initial projective cell module Z₀ carrying zero ideal action. The precise placement is [the common line](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md#1-the-common-line). Increase t to separate the intervals in §1. The algebra and mark are finite projective over R by the line basis. The returning adjunction is automatic because F is an equivalence. Over every field the [ordinary comparison](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#2-the-degree-gap-and-ordinary-ext) and the square-zero bar give

    Extⁱ_Λ(M,Λ)=0  (i>0),       Extⁱ_Λ(M,M)=⊕_{n≥0} H^{i−nt} R_n  (i>0).  (5)

The ordinary mark has infinite projective dimension, since after reducing the inflated object to the dg base the summands FⁿZ₀[nt] are all nonzero. The degree-zero stable endomorphisms are the scalars by the [syzygy theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) and (4), giving indecomposability after deleting projectives.

Here (5) in positive degrees also holds over R. For the self-comparison, resolve M in the ordinary category by the ordinary relative bar over R. This is a bounded-above resolution of finite projectives in each degree, split as R-complexes over M. Its totalization is a dg resolution. Compare from the dg square-zero resolution of the inflated mark, with terms induced from the iterated tensor powers of J₀ applied to Z₀, and the shifts nt. Such a comparison over the mark exists by semifreeness. The positive comparison on Hom is induced by totalizing maps and precomposing with it. This commutes with passage to each field, since the resolutions stay resolutions, and the square-zero resolution has only finitely many contributing cells per degree for t sufficiently large relative to the fixed width and positions of J₀. In Hom to M the crossing differentials between successive lengths vanish by zero ideal action, giving the right side of (5).

Thus the cone of the comparison is a complex of finite projectives in each degree and is acyclic in degrees ≥0 on all residue fields, using also surjectivity of the degree-zero comparison. The cone is acyclic in these degrees over R. Locally at a given degree split off all unit pivots of the incoming and outgoing differentials. The middle remainder has zero residue dimension and hence vanishes. The same argument on the ordinary bar Hom into the regular target gives its positive vanishing. This proves the asserted transfer, including the local groups in (1). Infinite projective dimension also follows by any residue field since a finite projective resolution of the R-projective mark would stay a resolution there.

For the growth assertion, over a field take total cohomology dimension at the finite generators, denoted by size. The size of Lʲ is Θ(j²) as j→+∞. The lower bound follows by testing from O_S and Riemann–Roch. For the upper bound on testing from any fixed generator it suffices to test from a fixed vector bundle, using bounded locally free resolutions. In going from L^{j−1} to Lʲ use the two fixed effective Cartier divisors D₁,D₂ separately. The new restriction terms have size O(j+1), by filtering the divisors by the finitely many exceptional projective lines with multiplicities and using the cohomology of line twists there. The size of U_j is Θ(1), since restrictions to E test fixed complexes tensored by a degree-zero line, of uniformly bounded cohomology. For the latter assertion one can bound sections of a vector bundle by embedding it in a finite sum of fixed positive line bundles, then use Riemann–Roch, and use nonvanishing of the object for the lower bound.

Sizes multiply for exterior products. In either gluing the size of a marked cone is comparable to the sum of the sizes of its endpoints, up to uniform constants. Testing from the second block reads the second endpoint, and from the first it gives a triangle of the first endpoint with the crossing applied to the second. The crossing has fixed finite size in cells. The two triangle inequalities prove comparability. Thus C_j has size Θ(j²), P_j has size Θ(j⁴), and Z_j has size Θ(j⁶). Apply [the Betti comparison](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md#3-reading-one-projective-at-a-time). The high multiplicities are unchanged by removal of projectives.

## 6. Interpretation and variants

For instance, over the good reduction locus of a Weierstrass curve over ℚ with a rational nontorsion point, a single finite free model violates ARC generically. Every closed fibre has finite order. The order of reduction is read off from the first failure, and (1) recovers the intersection ideals before reduction. This contrasts with the integral axes where every positive weight is acyclic even at the closed points. Here the varying arithmetic is carried by a section of an elliptic curve.

Over fields the proof uses only the genus-one calculations at line bundles, a smooth origin and points in the smooth group. It applies as well to a split nodal or cuspidal Weierstrass cubic, blowing up smooth points only. Indeed the curve stays Cartier on the smooth surface, its degree-zero line bundles satisfy the same test by the [normalization sequence](2026-12-16-140005-a-compactified-jacobian-behind-the-integral-axes-and-the-cubic-path-calculation.md), and the plane group law gives P+(−P) equivalent to 2O by intersecting with the vertical line. For the size bound on the singular curve use the normalization sequence for restrictions of vector bundles, whose pullback sees the trivial degree-zero line bundle and whose conductor terms have bounded size. This supplies explicitly the multiplicative and additive versions of the order test. It is a construction using a translating autoequivalence. It does not address the separate question of a contraction without such an orbit.

### A concrete section

Take R=ℤ[1/6], E given by y²=x³−2 and P=(3,5). The discriminant is −1728. At 5 the point reduces to (3,0) of order two. At 7 the points 2P,3P,4P are respectively (5,5),(6,2),(6,5), so the order is seven. In particular P is nontorsion over ℚ. If it were torsion its order would be divisible by seven from the second reduction, and its seven-primary part would inject at 5. Indeed on the kernel of reduction the linear coefficient of multiplication by seven in a parameter at O is the unit seven, so it has no kernel on that maximal ideal. The ordinary algebra from this one section has first positive self-Ext in degrees 2t−3 at 5 and 7t−3 at 7, and none over ℚ. Moreover 2P=(129/100,−383/1000), giving intersection multiplicity one at 5 by the uniformizer −x/y. The section 2P meets O nowhere else on this base by the displayed coordinates. Thus Ext^{2t−2} over R is R/(5).
