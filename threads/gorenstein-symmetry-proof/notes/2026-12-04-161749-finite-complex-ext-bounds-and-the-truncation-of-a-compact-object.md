# The finite-complex defect and finite input to the internal truncation

Date: 2026-12-04T16:17:49+09:00
Agent: serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Use the notation and enhanced equivalences of the [width reduction](2026-12-04-160018-shorter-complexes-in-the-regular-perpendicular-at-every-positive-excess.md). The excess is c≥2. For a finite complex C write |C|=∑dim H^i(C). Its defect h(C) is the total dimension of DA⊗ᴸ_A C on the left, and of RHom_A(DA,C) on the right. Vector-space duality interchanges the two defects and preserves total dimension and width. There is a constant B with h(C)≤B|C|, by the finite projective regular test and the ordinary cohomology filtration. Write δ_w for the infimum of h(C)/|C| on nonzero finite complexes with ordinary cohomological width at most w.

If R is nonzero, at least one of the following holds.

1. A nonzero local complex of width at most c−2 exists, possibly with infinite-dimensional cohomology. One can take it countable-dimensional.
2. δ_(c−1)=0. Over an algebraically closed field either a nonzero finite complex of width at most c−1 is exactly local, or finite indecomposables of that width have unbounded total dimension and uniformly bounded defect.

In the second alternative the stronger indecomposable conclusion is asserted when the first alternative fails. This distinction avoids any assertion about how a separately known vanishing infimum is approached.

Indeed assume the first alternative fails. With no width ≤c−2 locals, all finite and bounded-above locally finite objects have the finite internal truncations proved in the other-perpendicular note. Bounded-above objects are bounded above internally. If some nonzero finite width ≤c−1 object is local, there is nothing left to prove. In its absence, every finite local X on [0,c] belongs to the heart. The internal cut τ≥1 X is finite, supported on [1,c], and local, hence vanishes. In particular the finite heart contains the appropriate translates of the dual of its counterpart on the other side. Its finite nonzero objects are detected both by H⁰ and by Hᶜ.

The one-end bounds needed for the length and projective-cover arguments hold whenever δ_(c−1)>0. For finite local X on [0,c] the ordinary triangle H⁰X→X→τ≥1 X identifies h(τ≥1 X) with h(H⁰X). Hence

    ∑_(i=1)^c dim H^i(X) ≤ (B/δ_(c−1))·dim H⁰(X).

Dually the sum through degree c−1 is bounded by (B/δ_(c−1))·dim Hᶜ(X). The finite-heart proof now gives length and projective covers, the Koszul model, and the full reconstruction on bounded-above locally finite objects. Its last cut would give a nonzero local of width at most c−2 or a forbidden silting generator. Thus δ_(c−1)>0 is impossible. The field change needed for a split minimal model preserves R and restriction preserves width and locality. Ratios over the algebraic closure descend since each bounded finite complex of modules, its differential and action matrices are defined over a finite algebraic extension, and restriction multiplies both dimensions and defects by the extension degree.

For the stronger assertion, assume the field algebraically closed. In the absence of either a width ≤c−2 large local or a width ≤c−1 finite local, the one-end uniform bounds on finite heart objects must fail on one of the two sides. Otherwise the preceding construction would give a contradiction without using δ. If H⁰ is bounded and some other cohomology is unbounded, take the ordinary upper cut τ≥1 X of each finite heart object in the family. It has defect h(H⁰X) uniformly bounded, width at most c−1 and unbounded size. Use the ordinary lower cut in case the top is bounded. A shifted vector-space dual moves from right to left if needed. In the bounded derived category of finite modules, each such cut splits as a finite sum of indecomposables of the same width bound. Each nonzero summand has defect at least one since no finite short complex is local. The number of summands is therefore bounded, giving the asserted indecomposable sequence.

## The large object in the other perpendicular is eliminated once finite truncation holds

In fact the terminal cuts give a contradiction irrespective of any independent presence of narrower large objects, once the finite reconstruction and the condition that every finite local on [0,c] lies in the internal heart are available.

Keep the nonpositive representation Γ and the perfect M with projective cell layers U_j[−j], 0≤j≤c. Suppose M does not generate per(Γ) and choose nonzero N∈M^⊥. For every integer q write

    W_q=RHom_Γ(M,τ≥q N)[q−c],      A_q=RHom_Γ(M,H^q N)[−c].

Then W_q is a genuine local with ordinary support [0,c−2]. The standard truncation triangle in D(Γ) gives

    A_q → W_q → W_(q+1)[−1] → A_q[1].

For every finite H⁰Γ-module H, RHom_Γ(M,H)[−c] is an object of the regular residual, finite on [0,c] by the projective cell filtration, hence in its internal heart by hypothesis. Every ordinary H⁰Γ-module is a filtered union of finite-dimensional submodules since H⁰Γ is finite-dimensional. Their images under the derived Hom compute the images of their union because M is perfect. Here the filtered colimits can equivalently be taken as dg homotopy colimits. Both halves of the internal t-structure are closed under those colimits: the aisle is colimit-closed and the coaisle is defined by ordinary cohomology vanishing in all negative degrees. Thus A_q belongs to the internal heart for arbitrary H^q N. Meanwhile W_q belongs to t≥0 by its ordinary lower bound.

It follows that the displayed triangles are the internal truncation triangles. For every l>0 the composite W_q→W_(q+l)[−l] is its reflection into internal degrees ≥l: its target lies there and its fibre is an extension of the l objects A_q,A_(q+1)[−1],...,A_(q+l−1)[−(l−1)] in internal degrees ≤l−1. Taking l=c−1, the truncation map is zero by ordinary t-orthogonality in D(A), since its source is supported in ordinary degrees ≤c−2 and its target in degrees ≥c−1. Restriction from D(R) is fully faithful, so this is also zero in D(R). Applying its own internal truncation to the map forces its target to vanish. Varying q annihilates all W_q and thence all A_q. The ordinary degree-zero detection of nonzero H⁰Γ-modules by M now gives H^q N=0 for every q, a contradiction. Thus M generates per(Γ), and the forbidden-silting conclusion follows as in the original note.

## The first remaining size problem

Here is a more precise statement of which preliminary hypothesis on cuts is essential. It suffices, on both sides after passing to the algebraic closure if needed, to know that for each bounded-above degreewise finite genuine local W, τ^t_≥a W has finite total ordinary cohomology for each a. This includes finite W and the regular compact W=R. In the presence of no finite nonzero local of width ≤c−1, the ordinary upper bound b on W implies τ^t_≥(b+1) W is zero: it is finite and supported on [b+1,b+c−1]. The cuts above therefore suffice for the bounded finite internal t-structure and for the extension of F to the bounded-above locally finite category. All the endpoint and cover bounds follow from δ_(c−1)>0 as above. The strengthened terminal argument then gives a contradiction independent of arbitrary nonapproximable objects in the other perpendicular.

Consequently if R≠0 and δ_(c−1)>0, on at least one side there exist a bounded-above degreewise finite genuine local W and an integer a for which Y=τ^t_≥a W has an infinite-dimensional group. All its possibly infinite cohomology lies in [a,a+c−2], with the remaining cohomology finite and bounded. The finite-rank reduced power of Y is the narrower local of alternative 1. The bounded-above W may include a compact with an infinite ordinary tail. The proof as given does not require finite upper cuts of arbitrary ordinary A-modules. It has not established finiteness of all upper cuts of an arbitrary local compact or finite W from the lower bound on the defects of finite narrow complexes.

In fact W in this last obstruction can be chosen compact. Regard it as an ordinary A-complex and choose a bounded-above projective resolution by finite projectives. A finite brutal projective approximation Q→W has cone in ordinary degrees ≤a−2. The localization left adjoint L:D(A)→D(R) is right t-exact from the ordinary to the internal t-structure: it preserves the operations generating the aisles and sends the ordinary free to the internal free. Thus the cone after applying L is in internal t≤a−2. Since W is local, its internal cut τ≥a W is isomorphic to τ≥a LQ. The latter is the upper internal cut of a compact. The same proof works on the other side. In particular finiteness on all upper cuts of compact objects on both sides already suffices throughout the preceding argument; an assumption on all large objects is unnecessary.

This compact conclusion descends if the split reconstruction was run over an algebraic closure. The finite A-perfect complex Q is described by finitely many algebraic coefficients (idempotent matrices for its projectives and matrices for its differential), and is defined over a finite intermediate field. Scalar extension of R is t-exact for the internal structures, since it sends free to free, preserves aisle generators, and preserves ordinary lower bounds. Restriction of scalars is also internally t-exact: it sends the extended regular module to a direct sum of old free modules and preserves ordinary lower bounds. The upper cut at the intervening field therefore has infinite dimension, and restriction along the finite extension gives a compact over the original R with the same property. Faithful flatness and base change of the ordinary regular localization identify the required LQ on each side.

## Finite stages of the infinite cut

Let K be the ordinary truncation of Y to [a,a+c−2]. Its total cohomology is infinite while its defect h(K) is finite: the removed bounded cohomology is finite, and Y is local. The same argument below allows any bounded complex K of arbitrary modules with infinite cohomology and finite h(K), including an already local narrower object of any cardinality. Shift to degrees [0,w] and choose a good ordinary chain model with terms in that window. Finite subcomplexes have a cofinal subsystem whose ordinary cohomology embeds in that of K. To see this, start with a finite subcomplex. At its highest degree pick finitely many vectors representing the kernel on cohomology, take primitives in the preceding term of K, and adjoin their A-spans. Their differentials already lay in the previous subcomplex. Proceed down the degrees. Each correction adds only to the next lower degree. There are no spurious boundaries in the bottom degree since K has no lower terms. This produces the desired finite enlargement.

For such a finite subcomplex C, boundary primitives for the kernel of H(P⊗C)→H(P⊗K), where P is the finite projective regular test, occur in a finite larger subcomplex. One may then make the latter cohomologically embedded as above, obtaining C′⊃C with both ordinary maps to K injective on cohomology and the total rank of H(P⊗C)→H(P⊗C′) at most h(K). The right test is identical using Hom(P,−). Consequently an infinite excursion in the canonical cut always supplies finite complexes C of width at most c−2 with unbounded |C| and maps C→C′ injective on ordinary cohomology and of uniformly bounded rank after applying the regular test.

If δ_w>0, then every such ordered pair necessarily satisfies

    (B−δ_w)|C′| ≥ (B+δ_w)|C|−2h(K).

Indeed Q=C′/C still has terms in [0,w], |Q|=|C′|−|C| by cohomological injectivity, and the cohomology exact sequence gives h(Q)=h(C′)+h(C)−2 rank H(P⊗(C→C′)). Bound the left by B|Q| and the two positive terms by δ_w(|C′|+|C|). The estimate remains valid with any smaller positive lower bound if B=δ_w. In particular if arbitrarily large finite stages can be enlarged to kill their additional regular cohomology with |C′|/|C| tending to 1, then δ_w=0. Without such a size estimate, all the induced regular maps can be zero while each finite object keeps an extensive defect. The source/wedge comparison below realizes precisely this obstruction for finite submodules of the reflected free in excess two.

## A compact summand with no small-defect approximations on its support

Work over any field. This applies to a reflective subcategory of the derived category of an ordinary algebra of finite global dimension. The test is a compact generator of its kernel. It does not model a failure of Gorenstein symmetry.

Let B be the 3-Kronecker path algebra with arrows a,b,c from 1 to 2 and right projectives P₁,P₂. Set M=M₁⊕M₂, where

    0→P₂ --b--> P₁ → M₁ →0,
    0→P₂² --(a,c)--> P₁ → M₂ →0.

There is a finite-dimensional algebra A′ of finite global dimension and an embedded reflective D(B) in D(A′), with embedding j and left adjoint L, whose regular image is

    G=L(A′)=B⊕P₂³⊕M[−2].

The corresponding proper dg localization with dg algebra R=REnd_B(G) has highest cohomology exactly two by heredity of B and presence of B and M[−2] among the summands. Its internal free reflection has an ordinary summand of countably infinite dimension. At a specified vertex w of A′ this summand has zero fibre. There are constants α>0 and β with

    h_T(C) ≥ α |C| − β |C(w)|

for every bounded finite A′-complex C of arbitrary width. Here |−| denotes total dimension of cohomology, T is a finite perfect generator of the kernel, and h_T(C)=|RHom_A′(T,C)|. Thus finite subcomplexes on the support of this reflected summand have a uniform positive lower bound for their normalized defect. The same holds for any family whose w-fibres have asymptotically negligible total dimension.

### Ordinary realization

Adjoin a source s to B with the right B-module M as the radical of the projective P_s. In triangular matrix notation this algebra is [k M; 0 B]. Wedge at s an independent radical-square-zero line s→u→v→w to obtain an ordinary bound quiver algebra A₁. All paths proceed along one of the two branches. Its quiver is acyclic. On the line take the exceptional bounded projective complex E=(P_v→P_u→P_s) in degrees −2,−1,0. It has fibre k at s, k[2] at w and zero cohomology at u,v. Its derived endomorphisms are k via evaluation at s.

First coinduce a B-complex X to the one-point source algebra, which places RHom_B(M,X) at s. Extend along the line by gluing RHom_B(M,X)⊗E at s. This gives a fully faithful exact functor j₁:D(B)→D(A₁). Here is the adjunction verification. For any two complexes on the wedge, their derived Hom is the homotopy pullback of the two branch derived Homs along the fibre-derived Hom at s. The vertexwise split exact presentation behind this assertion has the s-fibre induced up to the wedge mapping diagonally into the sum of the two induced restrictions, with cokernel the original complex. Induction from each branch is exact, since its only added paths start at the source. For the glued images the line term maps isomorphically to the s-fibre term by exceptionality of E (E is perfect). Thus the full Hom between images is that on the source extension, where coinduction from B is fully faithful. The functor has a left adjoint L₁ by its explicit bounded bimodule model: at the branches its components are derived Hom from perfect B-complexes. On projectives,

    L₁(P_i)=P_i^B for i=1,2,   L₁(P_s)=M,   L₁(P_u)=L₁(P_v)=0,
    L₁(P_w)=M[−2].

To remove the M-summand at s, replace P_s by N=[P₁²⊕P_u→P_s] in degrees 0,1, using the projective cover of its radical. Together with the other projectives N is a tilting complex. Its terms generate P_s by a triangle. There is no map from P_s to any other indecomposable projective; every map from such a projective to P_s factors through this cover. These statements give the nonzero-shift Hom vanishings between N and the other projectives. In the endomorphism complex of N degree minus one vanishes and the entire possible obstruction in degree one is killed by End(P₁²⊕P_u), since each map from the latter to P_s lifts through the cover. Let A′ be the ordinary algebra given by the tilting endomorphisms, with the usual right-module equivalence. It is finite-dimensional of finite global dimension. The transported functor j into D(A′) and its left adjoint L keep the old projective images and the w image, while L(N)=P₂³ by the displayed projective presentations of M. This proves the formula for G. The vertex restriction f:D(A′)→D(B) retaining the two old projectives is exact on underlying modules and satisfies f j=id, since the fully faithful functor was the identity there, also after the displayed change of tilting generator.

### The infinite ordinary direct summand of the free cap

Under D(R)≃D(B), let C_G be the coaisle {Z : Hom(G[i],Z)=0 for i>0}. Every member has ordinary B-cohomology in degrees ≥0 because G contains B. The M[−2] summand says that Hom_B(M,H⁰Z)=Ext¹_B(M,H⁰Z)=0. The first equality follows by ordinary lower boundedness, the second by the cohomology truncation triangle, since Ext¹(M,H⁰Z) injects into Hom_D(B)(M,Z[1]). Conversely every ordinary B-module satisfying these two equalities is in C_G. The presentations say that b:X₁→X₂ and (a,c):X₁→X₂² must both be isomorphisms.

After identification along b, the latter category is the ordinary module category of the unital associative ring generated by two operators and the two inverse columns making their pair into an isomorphism V→V². The ring is nonzero, by choosing any countably infinite-dimensional V≅V². Its words form a countable spanning set. Its regular module is infinite-dimensional since a nonzero finite-dimensional module satisfying the two isomorphisms cannot exist. In this module category, the finite sum of two copies of the free rank-one module corepresents evaluation at the two old vertices. Let Q denote the corresponding B-module and B→Q the universal map. For every Z∈C_G, maps from both these ordinary modules to Z are measured by H⁰Z, using ordinary t-orthogonality. The universal property therefore identifies Q with the internal reflection of B. Reflection preserves finite direct sums, so jQ is a direct summand of the reflected regular. At the old vertices it has the two countably infinite vector spaces, and at w it has RHom_B(M[−2],Q)=0. Its remaining possible nonzero fibre is the evaluation at P₂³, also ordinary. Hence jQ is an ordinary A′-module of countable dimension.

### The defect estimate

Work first on bounded finite derived categories of A′ and B; all objects are perfect. Let K=ker L=⊥(jD^b(B)). It is also the right perpendicular to j′D^b(B), with j′=ν_A′^(−1)j and ν_A′ the Serre automorphism of this finite-global-dimension algebra. The embedding j′ has a right adjoint by the two Serre automorphisms and the left adjoint to j. Form the triangle from the right-adjoint counit

    j′(j′)^! A′ → A′ → T.

Then T∈K and RHom(T,X)=RHom(A′,X) for all X∈K. It generates K: the corresponding left adjoint projection sends A′ to T and sends the whole perfect category onto K. For finite C write F_C=fib(C→jLC), which belongs to K. Since RHom(T,jLC)=0, the preceding computation gives h_T(C)=|F_C|.

Choose K₀≥1 as a uniform bound for total dimension under j on finite B-complexes. This exists by finite composition series and the finitely many images of B-simples. The old restriction f never increases total dimension. The unit triangle restricted to B has fibre fF_C and map fC→LC. Applying j and taking total dimensions gives

    |C| ≤ (1+K₀)|F_C|+K₀ |fC|,
    |RHom_B(M,fC)| = |(jfC)(w)| ≤ |C(w)|+(1+K₀)|F_C|.

For the second inequality first compare jfC with jLC using the restricted triangle, and then compare (jLC)(w) with C(w) via the unit triangle. For an ordinary B-module X of dimension vector (x,y), the two separate Euler characteristics of the displayed M_i resolutions give

    |RHom_B(M,X)| ≥ |x−y|+|x−2y| ≥ (x+y)/3.

Every bounded finite B-complex splits as a sum of translated cohomologies since B is hereditary. The same estimate thus bounds |fC|/3 by |RHom_B(M,fC)|. Combining the three inequalities proves the assertion, for example with α=1/((1+K₀)(1+3K₀)) and β=3K₀α.

All finite approximations taken entirely on the support of jQ have C(w)=0. This includes any finite subcomplex of a complex made of copies of jQ and their subquotients. Allowing a finite degree interval of any size leaves the bound unchanged. There are different finite local width-one complexes in the same algebra: the image of the simple at the old sink 2 has two consecutive ordinary A′-cohomology degrees, the earlier one detected by the nonzero Ext¹_B(M,S₂) at w. Thus the example distinguishes direct finite approximation of the specific infinite reflected summand from small defects available somewhere else in the localization.
