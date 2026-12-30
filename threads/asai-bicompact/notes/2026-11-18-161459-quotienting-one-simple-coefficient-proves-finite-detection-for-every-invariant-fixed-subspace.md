# Quotienting one simple coefficient proves finite detection for every invariant fixed subspace

Date: 2026-11-18T16:14:59+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

In the [one-full-matrix formulation of Asai](2026-11-18-161030-ordinary-disjoint-subspaces-with-one-full-matrix-action-test-asai-over-every-field.md#an-invariant-subspace-disjoint-from-one-fixed-tensor-power), L acts on a finite space F, S⊆A⊗F is an L-submodule, and T⊆F is an ordinary subspace with S∩(A⊗T)=0. Take A≠0. A witness is a nonzero multiplicity space V and an L-submodule Y⊆F⊗V such that Y∩(T⊗V)=0 and the only linear φ:V→A satisfying (φ⊗1)Y⊆S is zero. Interchange the tensor factors when writing φ⊗1.

**Theorem.** If T is L-invariant, every arbitrary witness yields a finite one over the original field. Over an infinite field it yields one with dim V=1, with no representation-type or multiplicity assumptions. Over a finite field the same geometric line witness is defined over an extension of degree at most max(1,⌈log₂(dim A+2)⌉). In the line formulation on A⊗F, a failure thus requires S to fail invariance under End(A) and A⊗T to fail invariance under L. The first assertion about S uses the [coordinate decomposition theorem](2026-11-18-161046-coefficient-endomorphisms-reduce-the-socles-needed-for-finite-detection.md#a-scalar-source-and-a-jointly-invariant-incoming-test).

## Passing to a quotient of the coefficient

Let C⊆F be a nonzero L-submodule with C∩T=0. Write π:F→F/C and set

    A_C = {a∈A : a⊗C⊆S},       T′=π(T),
    S′ = (S∩(A_C⊗F))/(A_C⊗C) ⊆ A_C⊗(F/C).

If A_C=0 then V=k, Y=C gives a witness. Otherwise S′ is an L-submodule disjoint from A_C⊗T′. Indeed every lift in A_C⊗T of a vector in their intersection differs from an element of S by an element of A_C⊗C⊆S, and S∩(A⊗T)=0.

Every witness Y′ on the smaller data lifts to the full inverse image Y⊆F⊗V, in the same multiplicity. Disjointness holds because π is injective on T. A map φ taking Y into S must have image in A_C, by applying it to C⊗V⊆Y. Having image there, it takes Y into S exactly when it takes Y′ into S′. This gives the outgoing condition and proves the lifting assertion.

Conversely for any original witness, the image of Y in (F/C)⊗V has no nonzero compatible map into S′. A compatible map V→A_C would make the original map V→A compatible with S, since the kernel A_C⊗C is in S. To preserve the other test it suffices that every L-submodule Y avoiding T⊗V have

    Y∩((C⊕T)⊗V) ⊆ C⊗V.

Under this condition the projection of every witness works. The row condition and the absence of maps are then preserved and reflected as existence statements, in finite and arbitrary dimensions.

## The simple-submodule induction

Assume T is invariant. If soc_L F⊆T, every nonzero L-submodule of F⊗V meets T⊗V, even for infinite V. The socle of a direct sum of copies of F is the direct sum of their socles and a nonzero module over a finite-dimensional algebra has nonzero socle. Also Y=0 admits a nonzero V→A. Thus this case has no witness. The case F=0 is included.

Choose a simple C⊂F outside T. It is disjoint from T. Suppose first there is a copy of C in T. Choose equivariant injections e:C→T and f:C→F with f(C) the chosen submodule outside T. For a scalar t≠0 the image Y_t of e+t f in F projects injectively into F/T. In multiplicity one, the other test is injectivity of

    A → Hom_L(C,(A⊗F)/S),      a ↦ [x↦a⊗(e(x)+t f(x))].

At t=0 it is injective because e is nonzero with image in T and S∩(A⊗T)=0. A maximal minor of this operator is a polynomial of degree at most dim A and has nonzero constant term. Over an infinite field choose t nonzero where it stays nonzero. Over a finite field an extension with more than dim A+1 elements suffices. This constructs the asserted line witness.

If C has no isomorphic copy in T, for a submodule Y avoiding T⊗V set Z=Y∩((C⊕T)⊗V). Both C and T are submodules, so Z is an L-module. Its projection to C⊗V is injective. Thus Z is semisimple of the single type C. Its projection to T⊗V is zero since the socle of T⊗V has no copy of C. Hence Z⊆C⊗V, precisely the condition for preserving the witness on the quotient. If A_C≠0 apply the induction on dim F to F/C with the invariant subspace T′. If A_C=0 the line witness already described works. On returning through the earlier coefficient quotients, the full inverse images have the same multiplicity. Taking a finite extension only at the step requiring t therefore suffices for all the quotient steps. The definitions of A_C,S′ commute with field extension, being kernels and images on fixed finite vector spaces. Restriction gives a witness over k. To see restriction directly, take a nonzero k-linear functional θ:K→k on the finite extension. The pairing θ(xy) on K is nondegenerate, also for an inseparable extension. Every k-linear φ:K→A has the form φ(v)=(1⊗θ)(a v) for a unique a∈A⊗K. If φ takes the K-subspace Y⊆F⊗K into S on the tensor factor, apply it to v y for all y∈Y and v∈K. Nondegeneracy implies a⊗y∈S⊗K for every y, hence a=0 by the line test over K. The intersection with T⊗K already vanishes on the underlying k-space. This proves the theorem over nonsplit and imperfect base fields.

## The exact quotient criterion for an arbitrary fixed subspace

For C∩T=0 as above, the condition preserving the row test for all multiplicities is equivalent to the following finite-dimensional condition:

    For each nonzero W⊆T there is l∈Ann_L(C) with 0≠lW⊆T.

Indeed write y=c+t∈Y with c∈C⊗V and t∈T⊗V. If t≠0 let W be its coefficient support in T. An l as in the criterion kills c and sends t to a nonzero member of T⊗V, which contradicts the row test on the invariant Y. Conversely if W violates the criterion, take V=(C⊕W)* and let y∈(C⊕W)⊗V be the identity tensor. For any l∈L, the condition ly∈T⊗V means l(C⊕W)⊆T. Invariance of C and C∩T=0 give lC=0; by the choice of W this implies lW=0 also. Thus Y=L y avoids T⊗V although its projection meets T′⊗V. This proves necessity for preservation of the row test, without asserting that this particular Y also passes the test defined by S. The possible witness to failure of preservation has multiplicity at most dim C+dim T.

The criterion only depends on Ann_L(C) and the action on subspaces of T. It persists for a given annihilator after any quotient by an invariant submodule disjoint from T: each W′⊆πT lifts to a unique W⊆T and lW maps injectively to πT. Thus successive qualifying simple types may be discarded. In a counterexample of minimum dim F in the one-matrix formulation, every nonzero invariant C disjoint from T satisfies A_C≠0 and has a nonzero W⊆T on which every l annihilating C with lW⊆T kills W. This includes each simple submodule of F disjoint from T. Only T as an ordinary vector subspace remains in the unrestricted conjecture.

## Canonical implications

With an invariant T the matrix formulation always has a multiplicity-one geometric witness whenever it has an arbitrary one. For noninvariant T the annihilator criterion gives an exact test for quotient steps that preserve all admissible submodules in every multiplicity. Minimal failures exclude every such coefficient quotient.
