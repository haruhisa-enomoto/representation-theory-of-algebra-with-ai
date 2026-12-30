# An ordinary simple with projective cover and injective envelope of length two tests full Asai

Date: 2026-11-18T12:20:28+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over each fixed field k, full Asai is equivalent to finite tilted-heart length for every ordinary simple with projective and injective dimension one, in its heart shift, in every bicompact pair. It suffices to test a vertex x with just one incoming arrow w→x and one outgoing arrow x→z, where w is the unique source and z the unique sink. Both the ordinary projective cover and the ordinary injective envelope of S_x have composition length two. The syzygy is the simple projective S_z and the cosyzygy is the simple injective S_w. The algebra has global dimension at most two. In each test algebra below, for *every* bicompact pair, finite length of this particular S_x in its heart shift is equivalent to functorial finiteness of the pair.

One can restrict further to pairs whose entire torsion half vanishes at x. In that test S_x belongs to the torsion-free half, and S_x[1] has simple injective head in each failing lifted pair. Dually one may test pairs whose torsion-free half vanishes at x, where S_x has simple projective socle. The fixed-field test permits a common finite extension as vertex field, viewed as a k-algebra.

## Adding a quadratic path to the relation

Take B=lQ/(ρ) from the [one-relation test](2026-11-18-120731-one-relation-socle-quotients-test-asai-over-each-field.md), over the vertex field l. Write H=lQ. Adjoin a vertex x and arrows a:w→x and b:x→z. Denote by A the path algebra of this larger quiver modulo the single relation ab−ρ, written in traversal order. Give the old arrows degree one and a,b degree two in the quartic test if a homogeneous positive grading is desired.

With e the sum of the old vertices, eAe=H. Indeed the only new nontrivial path with both endpoints old is ab. Replacing it by ρ gives a path basis of H for the corner, since the defining relation spans a one-dimensional ideal. The quotient by Ae_xA instead sets ab and hence ρ equal to zero, giving B. The ideal Ae_xA has basis e_x,a,b,ab; the multiplication Ae_x⊗_l e_xA→Ae_xA is an isomorphism. A has global dimension at most two by the unique source-to-sink simple resolution for one relation. At x the resolutions are

    0 → P_z → P_x → S_x → 0,       0 → S_x → I_x → I_w → 0.

Here P_z=S_z and I_w=S_w. The maps correspond to the unique outgoing and incoming arrows. Neither sequence splits. In particular both middle terms are uniserial of ordinary length two and S_x has both homological dimensions exactly one.

For an arbitrary bicompact pair on A, suppose S_x has finite tilted length in its heart shift. Over the algebraic closure of l, this remains the case by [algebraic extension of heart length](2026-11-18-121319-specialization-of-heart-subobjects-and-the-two-relation-endpoints.md#returning-to-the-original-field). Thus e retains all infinite-length ordinary simples there. Its corner is the free acyclic path algebra, whose framed representation varieties are affine spaces. The [corner specialization theorem](2026-11-18-121545-specialization-modulo-finite-length-and-infinite-simple-corners.md#passing-to-the-corner) implies functorial finiteness. Descent gives the assertion over l. Conversely every functorially finite pair has a length heart.

## The lifts over the vertex quotient

Let (T,F) be a bicompact pair on B, with finite generators M,N for its two halves. Regard T itself as a torsion class on A. Its modules vanish at x, and they are closed under ordinary quotients and extensions in mod A because the entire subcategory of modules vanishing at x is closed under these operations. Its finite torsion generator is the inflated M. Its torsion-free half is generated as a torsion-free class by the inflated N together with I_x. In fact for X with Hom_A(M,X)=0 the largest submodule X₀ vanishing at x lies in F. It is the common kernel of the maps from X to I_x, by Hom_A(X,I_x)=D_l X_x and adjunction at the vertex. Hence X/X₀ embeds in a finite sum of I_x, proving the generating assertion by extension closure. Both proposed generators receive no map from M. The functorially finite property of the inflated T is exactly its original one: generation by quotients of finite sums of a single T-module is the same in the two module categories.

The exact inflation functor on ordinary modules sends each original half to its corresponding lifted half. Its functor on bounded derived categories is exact on the two tilted hearts, by the ordinary cohomology description of their objects. It detects zero objects by ordinary cohomology. It therefore carries every strict finite chain in the original heart to a strict chain in the new one.

In a failing pair on B the [endpoint theorem](2026-11-18-121319-specialization-of-heart-subobjects-and-the-two-relation-endpoints.md#quotienting-the-generic-hereditary-representation) puts S_w in T with infinite tilted length. Write C for the lifted heart. The injective sequence at x is the following exact sequence in C:

    0 → S_w → S_x[1] → I_x[1] → 0.

The object I_x[1] is simple injective in C. Injectivity follows by testing extensions from the pure halves. From a torsion object the relevant group is Ext²_A(T,I_x)=0, and from a shifted torsion-free object it is Ext¹_A(F',I_x)=0. For simplicity, a pure torsion subobject would map into I_x[1] through Ext¹_A(T,I_x)=0. A pure shifted torsion-free subobject corresponds to an ordinary submodule with torsion-free quotient. The only proper nonzero ordinary submodule is S_x, whose quotient is S_w in T. These exhaust the possible subobjects, since every C-object has a shifted torsion-free subobject and pure torsion quotient.

Indeed every proper C-subobject of S_x[1] lies in the displayed S_w. Its shifted torsion-free part, being a pure shifted subobject, would have to be zero or all of S_x[1] by ordinary simplicity of S_x. In the proper case the subobject is pure torsion, and its map to I_x[1] vanishes. Thus S_w is the largest proper subobject and exhibits the full infinite-length obstruction in this lift. Applying the dual construction with the torsion-free half supported off x gives a heart exact sequence 0→P_x→S_x→S_z[1]→0 with simple projective socle P_x. In this lift every nonzero heart subobject of S_x contains P_x.

Every k-field failure supplies B over a finite extension l/k by the quartic theorem. These lifts are again failures, and viewing A as a k-algebra preserves its module category, both simple resolutions and the tilted hearts. In the opposite direction any failing test is itself a failure over k. This proves all fixed-field equivalences.
