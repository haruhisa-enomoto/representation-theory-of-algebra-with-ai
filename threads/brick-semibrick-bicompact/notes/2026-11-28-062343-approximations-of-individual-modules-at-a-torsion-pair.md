# Approximations of individual modules at a torsion pair

Date: 2026-11-28T06:23:43+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over any field k. Fix a torsion pair (t,f) in finite left A-modules. Its core D consists of all A-modules H such that Hom(t,H)=0=Hom(H,f). A left t-approximation of a finite X is a map X→T₀ with T₀ in t through which every map X→T with T in t factors.

**Theorem.** For any finite X the following are equivalent.

1. X admits a left t-approximation.
2. Hom(X,H)=0 for all H in D.
3. There is one finite N in f such that, given M in f and a nonzero h:X→M, some g:M→N has gh≠0.

The modules admitting left t-approximations therefore form a torsion class. The modules Y admitting right f-approximations form the torsionfree class defined by Hom(H,Y)=0 for all H in D. At a torsion class t maximal among those which are not functorially finite, the finite modules admitting left t-approximations are exactly t.

There is a version for coherent functors. Write F for a finitely presented covariant additive k-linear functor on mod A, extended to all modules by filtered colimits. Suppose F is half-exact, meaning that F(L)→F(M)→F(N) is exact at the middle of every short exact sequence 0→L→M→N→0. The following are equivalent.

- The restriction of F to t is finitely generated as a functor on t.
- F vanishes on D.
- There is one finite N in f such that for every M in f and every nonzero x in F(M), some g:M→N satisfies F(g)x≠0.

This applies in particular to Hom(X,−), Extⁱ(X,−) and tensor and Tor functors with a finite right module.

## Products of finite torsion modules

Put V={}^⊥f in all modules. Its members are precisely the modules all of whose finite-dimensional quotients belong to t. The class V is the definable closure of t. Indeed Hom(M,F₀) is the vector-space dual of (DₖF₀)⊗_A M for finite F₀, so V is definable. For the reverse inclusion embed each M in V diagonally in the product of its finite quotients. This map is pure. Given a finite right module C and a nonzero element of C⊗_A M, choose a linear functional nonzero on that element. By adjunction it comes from M→DₖC, which factors through a finite quotient of M. Thus C tensored with the diagonal map is injective. This proof works for every M. In the present case all the factors belong to t.

Let U=Gen t in all modules and write uM for its torsion radical. Every member of U is a directed union of finite submodules in t, since finite sums of images of its finite torsion generators belong to t. The class V is quotient-closed. In particular if M belongs to V, then M/uM is in D. These are the two lifts of the small torsion class used in the [torsion-core theorem](../../large-torsion-fibers/notes/2026-11-25-000722-fiber-cores-elementary-duality-and-e-finiteness.md).

## Finite generation on one side and detection on the other

A coherent functor preserves products and filtered colimits and sends pure exact sequences to exact sequences. The first two assertions follow from a presentation by finite representables. The last follows by writing a pure short exact sequence as a filtered colimit of split short exact sequences. We may test finite generation on t using one element of F(T₀), by taking finite direct sums in t.

If y in F(T₀) generates on t, the natural transformation Hom(T₀,−)→F is surjective on t. Its cokernel is coherent, hence vanishes on V by definable closure, and Hom(T₀,−) vanishes on D. This implication holds for every coherent F.

Conversely form the product P with a coordinate T for every pair (T,y) with T in a small skeleton of t and y in F(T). Let e in F(P) have those coordinates. The product belongs to V, so P/uP belongs to D. When F vanishes there, half-exactness lifts e to F(uP). Since F commutes with directed unions, the lift comes from F(T₀) for some finite submodule T₀ of uP in t. Composing T₀→P with all the projections proves finite generation on t.

For the other side let dF on finite right modules C have value DₖF(DₖC). It is the coherent elementary dual. Concretely, dualizing a presentation Hom(Y,−)→Hom(X,−)→F→0 gives the kernel of −⊗_A X→−⊗_A Y. For an arbitrary left module M one has (dF)(DₖM)=DₖF(M) by finite presentation of X,Y. Duality on finite modules and passage to filtered colimits of finite short exact sequences show that dF is half-exact. Vector-space duality takes D into the opposite core for (Dₖf,Dₖt) and conversely, by the tensor-Hom identities with finite modules. Together with the pure double-dual inclusion this shows that F vanishes on D precisely when dF vanishes on the opposite core. [Elementary duality of cores with its stated scope](../../large-torsion-fibers/notes/2026-11-25-074446-audit-corrections-and-euclidean-reduction.md).

Finite generation of dF on Dₖf is equivalent to the detection by one N asserted in the theorem. Indeed its generators are functionals on F(N), and their pullbacks along maps M→N must span the full dual of F(M). These spaces are finite-dimensional. Conversely if one N detects every nonzero vector by such maps, a basis of the dual of F(N) gives the required generators. Specializing to the representable Hom(X,−) yields all three pointwise criteria. Applying the result to the opposite algebra gives the assertion about right approximations.

The torsion class a of left-approximable modules contains t. The core at a contains D since Hom(a,D)=0 and its finite torsionfree class is contained in f. Recall that a small torsion class is functorially finite precisely when its core is zero. This also follows here since a zero core gives left approximations for every finite module, and every torsion class has right approximations by torsion radicals. If t is maximal non-functorially finite, D is nonzero, so a cannot properly contain t. The dual holds for a minimal non-functorially finite class and right approximations by its torsionfree partner.

## A uniform factorization test for an individual morphism

For a finite map s:X→Y, all maps from Y to objects of D kill s if and only if there is a single finite map b:X→T₀, with T₀ in t, through which hs factors for every h:Y→T with T in t. The map b need not be specified on Y.

For necessity form the product of the targets of all h, with evaluation e:Y→P. The preceding product construction gives P/uP in D. Thus es lands in uP and its finite image lies in one finite torsion submodule. For sufficiency the inclusion of the image of Hom(Y,−)→Hom(X,−) in the image of Hom(T₀,−)→Hom(X,−) holds on t. It holds on its definable closure by preservation of products and purity, or by taking the coherent quotient of the sum of the two images by the second. On D the second image is zero. This proves the criterion without half-exactness of either image functor.

## Consequences for simple quotients and finite maps

Suppose a finite X admits a left t-approximation, and N in f is its finite detector. Any infinite torsionfree almost torsion G lies in D. Indeed G belongs to t-perp and all its finite quotients are proper and in Gen t, hence in t. Therefore every shifted simple G[1] visible from (X/tX)[1] comes from a finite G. For each such G choose a map G→N nonzero on a given nonzero map X→G by the detection criterion. For any finite list of distinct visible simple types the combined map from the sum of their shifts to N[1] is monic in the heart, since its restrictions to the mutually nonisomorphic simple summands are nonzero. Ordinary degree-minus-one cohomology then gives an injection of their module sum into N. Consequently the full list is finite and

    Σ_G dim_{End(G)} Hom(X,G) ≤ dimₖ Hom(X,N).

Over an infinite field the [pencil formula](2026-11-28-061026-simple-quotients-and-pencils-of-epimorphisms.md) gives the same bound on exceptional scalars. In particular a left approximation of a finite source mapping nontrivially to an infinite shifted simple is impossible for every algebra, including E-infinite algebras.

Let J(X,Y) be the subspace of finite-module maps factoring through some object of D. It is an ideal with J²=0, because a map H→L→H′ with H,H′ in D and L finite is zero. The image in L of the first map belongs to t. The row J(X,−) is finitely generated if and only if X admits a left t-approximation, and in that case the row is zero. Indeed a nonzero X→H, H in D, is detected by some finite quotient of H, giving a nonzero row. If a:X→Y generated the row, every composite of X→H with a finite quotient would factor through a. The pure diagonal embedding of H in the product of its finite quotients then makes X→H factor through a. To see the lifting explicitly, the factorization equations along the finite map a have a solution in that product, hence have one in H by purity. But a factors through an object of D, and a subsequent map from Y to H kills that composite by the same finite-image argument. Thus every finitely generated row is zero. The same conclusion for columns follows by finite duality, since a finite map factors through a core exactly when its dual factors through the opposite core. In one direction dualize the factorization. The reverse follows by dualizing again and identifying the finite double-dual endpoints.

## Canonical implications

Claim 254 detects failure of a finite approximation at its individual source or target and gives the corresponding finite-generation criterion for coherent half-exact functors. For Démonet the absence of a left approximation can always be witnessed by some module in a torsion-pair core. An endofinite witness at some cut would give E-infinitude. There are nonzero cores in the wild Kronecker algebra without any such witness at that cut. [Wild preinjective core](../../large-torsion-fibers/CLAIMS.md#7-wild-preinjective-obstruction-to-generic-brick-realization-eno-021).
