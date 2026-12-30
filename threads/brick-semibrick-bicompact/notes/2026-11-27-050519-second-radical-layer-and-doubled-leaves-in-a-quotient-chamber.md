# A second finite test in a square-zero lift, with doubled leaf arrows

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, radical-space discovery agent

Status: proved/agent, pending independent audit and owner check.

Use the notation and tangent criterion (1) of the [square-zero chamber note](2026-11-27-050519-dynkin-tests-for-lifts-through-an-arbitrary-square-zero-ideal.md). Work over an algebraically closed field. Write S=⊕k e_i, E=S⊕J, W=JV+VJ. Suppose

    JW=WJ=0,       δ(J)⊂W,

and δ vanishes on S with the chosen lifts. Let Γ be the ordinary quiver of U=V/W. Suppose first that Γ is Dynkin. We give a second finite sufficient test, even when no derivation hits W.

## The residual spaces at the Dynkin roots

Fix a subset of the indecomposable representations R_α of Γ with Ext¹(R_α,R_β)=0 for all members in both orders, including self-extensions. There are only finitely many subsets. Attach arbitrary positive multiplicities n_α and let Y=⊕R_α^{n_α}; this is the rigid, hence generic, orbit at its dimension vector. Conversely all generic top data are obtained this way, by Dynkin finiteness. Fix a linear S-bimodule splitting s:U→V and use it entrywise on quiver matrices, including rectangular mixed blocks. Write y_α=s(R_α). The slice above Y is the set s(Y)+W_m with m=dim Y.

For S-bimodules D, use D_{βα} for the direct sum of the spaces of matrices with coefficients in e_j D e_i from (R_α)_i to (R_β)_j over all i,j. Define

    C_{βα} = W_{βα} / {δ(z)+z y_α−y_β z : z∈J_{βα}}.

The denominator lies in W_{βα}. Its dimension does not depend on the splitting because JW=WJ=0. The formula makes sense for every pair of top roots simultaneously, including α=β.

Indeed at x=s(Y)+w radical units act on the slice by all the translations with components in these denominators. In the affine action attached to δ the change from x by a unit 1+z is `(δ(z)+zx−xz)(1+z)⁻¹`. Here its bracket belongs to W_m, is independent of w, and multiplying on the right by (1+z)⁻¹ acts identically. The formula also follows by direct term changes on the square-zero lift. Conversely every 1+z is a unit. The image of these translations decomposes into the displayed rectangular blocks, with arbitrary independent entries in multiplicity spaces. Thus the residual space is

    C_n = ⊕_{α,β} Mat_{n_β×n_α}(C_{βα}).

The remaining acting group is Aut_Γ(Y). Its ordinary vertexwise action carries s(Y) to itself since s commutes with all changes of bases at vertices; thus it acts linearly on C_n. The product of the multiplicity groups GL(n_α) is a subgroup giving ordinary base changes on these mixed blocks. Any total orbit that is open must project to the unique open top orbit. An open top orbit with an open stabilizer orbit in the residual space gives an open total orbit: the homogeneous base orbit is transitive, and orbit dimensions add in the fibre. Alternatively the surjectivity of the tangent follows first for U, then on W modulo the translations just computed. For the multiplicity subgroup, ordinary quiver stabilizers are smooth in all characteristics, so an open orbit obtained from this subgroup suffices for the original presilting test without any separability assumption on more general actions.

For each compatible subset form the secondary quiver with dim C_{βα} arrows α→β. If all these finitely many quivers are Dynkin, the ordinary multiplicity subgroup has an open orbit in each C_n. Thus every integral class in the original quotient chamber is covered. A direct sum decomposition of the generic secondary representation lifts: first make changes only in the multiplicity spaces of the R_α, then choose entrywise linear representatives for C_{βα} and add them to the block diagonal s(Y). Translation by the radical units accounts for all alternate representatives. Hence every indecomposable presilting class is the sum of the classes of the R_α weighted by the coordinates of a single secondary positive root. This is a finite list independent of the input multiplicities. If rad End_Γ(⊕R_α) annihilates C on both sides, the secondary image of Aut_Γ(Y) is exactly the multiplicity base-change image. Indeed the stabilizer is a product of the multiplicity groups and its units congruent to 1 modulo the radical. These latter act trivially by the hypothesis. In this case a non-Dynkin secondary graph supplies a missing vector by its usual nonpositive graph form test, allowing zero multiplicities by restriction to the support. Failure of the sufficient test alone in the general case need not produce a missing vector, as the next result illustrates.

## Doubled arrows from leaves

Brüstle gave the single doubled-arrow matrix reduction in *Matrix-finite bimodules: an algorithm*, §2, pp. 1142–1143, including the nongeneric ranks. The argument here uses the full-rank stratum on several independently doubled leaves and applies the Dynkin classification after the reduction. See the [general reduction and literature reference](2026-11-27-054913-generic-matrix-reduction-scalar-loops-and-quadratic-corner-growth.md).

There is a direct cancellation for which the residual automorphisms matter. This result also supplies examples with a nonzero positive radical layer missed by all derivation tests.

Suppose the ordinary part of the chamber lift has a quiver Γ, a set of arrows a_l:l→j(l) whose sources are distinct degree-one vertices, and an additional parallel matrix b_l for each of these arrows. The ordinary vertex changes act simultaneously on every matrix. Besides them the radical transformations give exactly the independent translations

    b_l ↦ b_l + D_l a_l,       D_l∈End(k^{m_{j(l)}})

with all other matrices fixed. Multiple designated leaves may share a target. If Γ is Dynkin, this chamber has only finitely many indecomposable presilting classes and every integral class is covered.

For each l consider input source size q and target size p. On the dense open of maximal-rank a_l, if q≤p, choose D_l extending the prescription D_l a_l=−b_l; then the only remaining data on that edge are the ordinary injective map a_l. If q>p, use a source basis to put a_l=[1,0] on k^p⊕K with dim K=q−p, and kill b_l on k^p by its translation. The remaining edge is b_l|K:K→k^p. For a stabilizer of a_l the source change has diagonal blocks given by the target change (or its inverse, depending on the convention) and an independent GL(K), zero block from K to k^p, and arbitrary off-diagonal block from k^p to K. This last block can only change the eliminated part of b_l, which is removable again. All other edges avoid l. Thus the remaining problem is the ordinary Γ at this source size q−p. Simultaneous cancellations at different leaves only use source changes and the independent D_l, so sharing a target introduces no restriction on its base changes.

The residual space consists of ordinary Γ representations at the changed dimensions, with the maps for nonsurplus leaves restricted to the open injective locus. It meets the ordinary open orbit: the simultaneous injective locus is nonempty and the affine arrow space is irreducible. Each ordinary indecomposable summand then has those same injections. One reconstructs originals respecting direct sums: at a surplus leaf replace the ordinary source X_l by X_{j(l)}⊕X_l, take a_l=[1,0] and b_l=[0,X_{a_l}]. At every other leaf retain a_l and take b_l=0. Hence a generic original lift splits into reconstructions of the ordinary positive-root representations of Γ. The finitely many choices of which leaves have a surplus yield a finite list of indecomposable presilting classes, because any presilting representing a particular class is its unique open orbit. This proof works before any reduction to secondary root-pair graphs.

For an example where the secondary Dynkin test itself applies, take Γ equal to 1→2←3 and double only 1→2. Choose dual numbers at 2 on its doubled edge as described below. Then J²=0, W is one-dimensional on 1→2 and δ=0, so the first positive layer map J²/J³→W is zero. For an individual pair of ordinary interval roots the residual space is

    C_{βα}=Hom_k(ker((R_α)_1→(R_α)_2),(R_β)_2).

This follows from b↦b+D a on any rectangular block (mixed D is arbitrary). Only R_α=S₁ has a kernel. If S₁ is present in the rigid support, Ext¹(S₁,R_β)=0 forces (R_β)_1→(R_β)_2 to be surjective by the ordinary projective resolution of the leaf simple. Among the intervals meeting 2 this leaves only [1,2] and [1,3]. The secondary graph thus consists of a star with at most two leaves and isolated vertices and is Dynkin in every case. By contrast, in the similarly marked A_n, the intervals [1,t] for 1≤t≤n form a rigid support: for two distinct such intervals there is one scalar Hom in exactly one direction (the direction is decided by the arrow just beyond the shorter interval); their symmetric Euler pairing is one, hence both Ext spaces vanish. Their secondary graph is the star with n−1 leaves at S₁. This is non-Dynkin for n≥5 although the elementary cancellation still proves finite refinement. The additional stabilizer maps are therefore substantive.

## Algebra realization and a full class

Take any finite bipartite quiver Q oriented from its sources to its sinks. Mark any subset of its source leaves (incident to a single arrow apiece). At every sink j use the local coefficient algebra k⊕⊕_{l→j marked} kx_l with square-zero radical, and at other vertices use k. For each marked arrow l→j take a 2-dimensional arrow bimodule with k-basis (a_l,b_l) and x_l a_l=b_l, all other radical products zero. All other arrow bimodules are one-dimensional scalar bimodules. Let A be the tensor algebra of these data; its arrow ideal I has square zero by bipartiteness. The quotient by I is the product of the local rings and the extension splits. The basic two-term chambers of this quotient are the sign orthants, whose summands are the individual projectives or their shifts. Indeed a nonzero minimal differential over a local factor has radical image and cannot have surjective endomorphism tangent, since its source and target endomorphisms preserve the radical maps. Thus the top quiver in each orthant is the subgraph of arrows available from negative to positive projectives (or its opposite for the opposite global module convention); one may work directly with the displayed directed category of projectives. Its extra arrows and its independent translations are exactly those in the cancellation lemma, restricted to the surviving edges. If a marked arrow is absent, its extra ray of maps is absent as well. The derivation is zero, while JV+VJ is nonzero at any surviving marked arrow.

Consequently this whole algebra is brick-finite when the underlying graph of Q is Dynkin. If the graph is non-Dynkin, killing the x_l kills the b_l and leaves the ordinary hereditary algebra kQ, which is E-infinite by its affine-or-negative graph-form test. Thus E-finiteness, brick-finiteness and the Dynkin graph condition coincide for this family. At a sink shared by three marked leaves the local ring has three-dimensional square-zero radical; its bimodules are not projective on that side. This example is outside the separate-projectivity tensor classification.

In general, when JW+WJ≠0, even 1+z sends w to a value depending on w. The displayed fixed translation quotient C_{βα} no longer describes the fibre. Even with one radical layer, radical maps of End_Γ(Y) can survive on C and make a non-Dynkin secondary quiver prehomogeneous. A second reduction requires controlling these actual stabilizer actions; nilpotence of the original J alone gives no bound on the radicals of the new endomorphism algebras of the reduced root sums.
