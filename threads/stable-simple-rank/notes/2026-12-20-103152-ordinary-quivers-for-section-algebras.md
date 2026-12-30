# The section algebras are ordinary path algebras up to Morita equivalence

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Use [Relative category of a three-term acyclic algebra](2026-12-20-103152-relative-modules-over-a-three-term-acyclic-algebra.md) with A split basic, C=A/rad A=kⁿ identified with a vertex subalgebra, and R external projective mapping onto A by ε. The canonical map A⊗_C A→A is the projective bimodule cover since it induces an isomorphism on tops. Split off this cover in R and arrange that the remaining summand maps to zero.

For an A-module V equipped with a section s:V→R⊗_A V of ε, the underlying module is projective and the component s₀:V→A⊗_C V on the cover splits multiplication. Reduce its first factor modulo rad A. This gives an A-linear map V→C⊗_C V where A acts via C on the first factor. It factors through the top V₀ and defines a natural C-linear section h:V₀→V of the projection. Consequently multiplication induces an isomorphism A⊗_C V₀→V via h. Indeed it induces an isomorphism on tops, is onto by radical nilpotence, and splits over A so its kernel vanishes. This works also for arbitrary modules.

Now s is determined by its values on generators h(V₀). On the cover the section sends a generator v of vertex i to e_i⊗v plus an arbitrary term in

    ker(rad A ⊗_C A → rad A) ⊗_C V₀.

On the external extras the values are unconstrained. Conversely these determinations produce every section and give exactly the original chosen generators under the top prescription. All maps intertwining sections preserve h, hence are determined by their C-linear top maps. Therefore the module category is that of an ordinary finite quiver with n vertices. Its spaces of free coordinates are the components of the displayed bimodule kernel and the external extras between the corresponding vertices. Equivalently the arrow counts are determined by the Euler form on underlying projective multiplicities

    χ(i,j)=dim Hom_A(A e_i,A e_j)−dim Hom_A(A e_i,J e_j),

using J=ker ε. The simple vertex dimensions correspond to ordinary indecomposable projectives. They need not correspond to the exceptional simples of the lifted adjunction.

Over an algebraically closed field of characteristic zero, take k=ℂ for the topological Euler statement. The simple-moduli locus of a fixed nonzero dimension vector has compactly supported Euler characteristic one for a coordinate vector and zero otherwise. Indeed scale all arrows by a single torus. A fixed semisimple point has all positive path traces zero by homogeneity and so is a sum of vertex simples, for instance by degeneration to zero along the torus orbit and closedness of a semisimple orbit. Only a coordinate-vector simple can then be fixed. Torus localization for the Euler characteristic yields the assertion.
