# What the singularity category detects at corner dimension two

Date: 2026-12-31T19:48:48+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Write D_sg(R)=Dᵇ(mod R)/per R for right modules. The quotient below is the Verdier quotient. These results answer CGD-028, including its obstruction question outside the Gorenstein case.

## A quotient and a counterexample to the proposed smaller quotient

For R=eBe, write F for the simples killed by e. There is a triangle equivalence

    D_sg(R) ≃ Dᵇ(mod B) / thick(eB, F).

First quotient by thick(F), the bounded complexes whose cohomology restricts to zero. Restriction is an equivalence from this quotient to Dᵇ(mod R). The inverse is termwise tensor with eB, followed by the quotient. Indeed this defines a triangle functor on the bounded homotopy category and sends acyclic complexes into thick(F), since restriction returns the original complex. The multiplication maps (Xe)⊗_R eB→X are isomorphisms after restriction and hence after the quotient, also for complexes. Now eB goes to R and a second Verdier localization gives the assertion.

In general D_sg(R) cannot be obtained as a Verdier quotient of Dᵇ(mod B/BeB), even at level two. Take R=k[x]/(x²) and B=End_R(R⊕k), with e at R. The additive generator has global-dimension-at-most-two endomorphism algebra by the projective presentation argument, and B/BeB=k since no nonzero scalar on k factors through a free module. The only thick subcategories of Dᵇ(mod k) are zero and the whole category. But D_sg(R) is nonzero and the simple has period one by its projective-cover sequence. A nonzero object of Dᵇ(mod k) cannot be periodic.

## Bounds from the number of complementary simples

Now gl.dim B≤2 and d=n(B)−n(R). Write W_i=U_i e, where U_i runs over the d indecomposable projective types outside add(eB). In D_sg(R) every object is a shift of a finite sum of the W_i, with no further idempotent completion required. Indeed discard the perfect part of a projective resolution to get a shifted module. Shift again to a second syzygy and lift its projective presentation map to add(eB). The B-kernel is projective and restricts to precisely this second syzygy. Moreover ΩW_i is again a sum of the W_j and projectives, by lifting a projective cover to a map from add(eB) to U_i and taking the B-kernel. See the [syzygy recurrence](../../self-orthogonal-pathologies/notes/2026-12-04-230611-diagonals-and-extension-series-over-monomial-corners.md#a-common-recurrence-for-all-extension-dimensions).

It follows that

- there are at most 2ᵈ thick subcategories, each determined by which W_i it contains,
- there are at most d isomorphism classes of indecomposable objects, **including shifts**, and suspension permutes them.

For the second assertion take the nonzero indecomposables among the W_i in the quotient. The negative shift sends each to one of the same finite list, since its syzygy is the indicated direct sum. Being injective on isomorphism classes it acts as a permutation. Every indecomposable is a shift of one of these objects by the sum description. The product of d copies of the dual numbers with the product Auslander host above attains both bounds. Each stable category is add(k) with suspension fixing the unique indecomposable, and arbitrary subsets of components give thick subcategories.

## Exactly when Hom spaces are finite

Choose one lifted syzygy decomposition for each W_i. Discard the W_i of finite projective dimension and put a directed edge i→j, with multiplicity, for each surviving copy of W_j in ΩW_i. Then D_sg(R) is Hom-finite exactly when **each vertex on a directed cycle has just one outgoing edge, counted with multiplicity**. This criterion works without assuming that the surviving W_i are indecomposable as modules or in the quotient.

Indeed each retained vertex has an outgoing edge. If there is a cycle with a surplus edge, arbitrarily many walks of the same length start at a vertex of that cycle. One can follow the cycle for different numbers of rounds, leave along the surplus edge and continue as far as required. These walks give arbitrarily long decompositions of shifts of the same object as sums of nonzero objects. Their orthogonal idempotents force the endomorphism space to have infinite dimension. Otherwise all long enough walks end on cycles, and the number of walks of each length is uniformly bounded.

In the latter case high minimal syzygies of every finite module have bounded vector-space dimensions. To see this begin at the second syzygy. In the surviving list the preceding walk bound suffices. At each step only boundedly many finite-pd summands are discarded, from a fixed finite list. For minimal syzygies their contribution dies after a fixed number of additional steps. A projective summand itself contributes nothing at the next step. This gives the asserted bound on the whole syzygy. In particular the stable Hom spaces between the simultaneous high syzygies of two modules have uniformly bounded dimensions, also for any fixed shift difference. Their direct limit computes the Hom space in the singularity category, so it too is finite-dimensional. For the stabilization formula see [Chen, The singularity category via the stabilization](https://arxiv.org/abs/2511.15387v1), TeX lines 116–125 and Theorem labelled thm:BKVB at 427–430, applied to finite modules over the finite-dimensional algebra.

In this case every object decomposes into indecomposables by the bound on orthogonal idempotents. In the other case there need not even be indecomposables. For the radical-square-zero local algebra with two loops, all objects are shifts of sums of the simple, but its syzygy is two copies of itself. The simple has infinite projective dimension, so every nonzero object decomposes nontrivially. The algebra has corner dimension two by the monomial construction.

## A singularity obstruction even when all Gorenstein-projectives are projective

For a finite-dimensional algebra A with radical J put U=A/J and

    R = [ A   U ]
        [ 0   k ].

Use U as a left A-module and a right vector space. Then D_sg(R)≃D_sg(A), and **all finitely generated Gorenstein-projectives over R are projective**.

For the equivalence use the first quotient argument with A the old corner of R. Old R-projectives restrict to projective A-modules, and the added simple is projective. Quotienting by the perfects therefore gives the stated equivalence.

For the module assertion let P be a totally acyclic complex of finite projective R-modules. It suffices to take a minimal such complex. One can delete contractible identity disks by splitting the differentials modulo the radical and lifting the indicated projective summands. More explicitly, in each degree choose summands lifting complements of the kernels on tops of the outgoing differential. Their images under the differential are isomorphic summands in the next degree since they are split injective on tops. These images and the chosen outgoing summands have independent tops, so the resulting sum of disks is degreewise split and contractible. The quotient complex is minimal, and the sequence splits as complexes since disks on projectives here are injective for degreewise split exact sequences (at most two disks occur per degree). The discarded cycles are projective.

Let S be the projective at the new vertex. In a minimal complex, Hom_R(P,S) has zero differential since S is simple. Total acyclicity gives Hom_R(P,S)=0. Thus P uses only old projectives. On those, all radical differentials are matrices with entries in J, which act as zero on the new components U. Evaluation at the new vertex of this exact complex is therefore an exact complex with zero differentials. Every nonzero old projective has nonzero new component, so P=0.

Apply this construction to the exterior algebra A on m≥2 generators. The [singular dimension computation](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md#families-attaining-the-bounds) gives dimension m−1. Hence c.gldim R≥m+1. Its Loewy length is m+1 since JU=0, so equality holds. This supplies CM-free examples of unbounded corner dimension detected by D_sg alone. Conversely the singularity category alone cannot decide level two, even when nonzero. The dual numbers and their product with the [finite-global-dimension twelve-dimensional algebra at level three](2026-12-05-010306-three-simple-and-minimal-directed-level-three-algebras.md) have equivalent singularity categories but different corner dimensions.
