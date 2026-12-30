# Exact images of wild Kronecker preprojectives

Date: 2026-11-27T13:53:17+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let H be the path algebra over an algebraically closed field of the m-arrow Kronecker quiver, with m≥3. Index its preprojectives Pₙ by their increasing dimensions (aₙ,aₙ₊₁), with a₀=0, a₁=1 and aₙ₊₂=maₙ₊₁−aₙ. Let X be a fixed nonzero module with no preprojective summands and J a fixed nonzero sum of preprojectives. There is c>0 such that for all sufficiently large n,

    Pₙ ↠ Xʳ,      Jʳ ↪ Pₙ,      r≥c dim Pₙ.

Consequently, for any exact k-linear F:mod H→mod A such that Hom(FX,FJ)≠0, one has dim End(FPₙ)≥c²(dim Pₙ)² for large n. Both constants and the threshold are independent of F. Apply F to the two maps and compose with all r-by-r matrices of multiples of one nonzero FX→FJ. In particular if a fixed exact F produces bricks FPₙ for unbounded n, then Hom(FX,FJ)=0 for every pair as above. Dually there is an obstruction along the preinjective component.

Write λ=(m+√(m²−4))/2 and w=(1,λ). Then dim Pₙ/aₙ→w, and the Euler pairings with dimension vectors v on the two sides are

    ⟨w,v⟩ = v₁−v₂/λ,      ⟨v,w⟩ = λ(v₂−λv₁).

The first is strictly positive for every nonzero module without preprojective summands, and the second for every nonzero preprojective. This follows from the root intervals and the displayed recurrence. Regular indecomposable vectors lie strictly between the two irrational boundary slopes, and vectors on the other real-root branch are preinjective. We use also that the preprojective component is closed under indecomposable predecessors and each of its vertices has finitely many predecessors. [Chen, §2](https://arxiv.org/abs/1209.0612v1).

For a proper submodule K⊊X, remove its preprojective summands, leaving K′. The removed summands have bounded dimension, hence come from a fixed finite list and receive no maps from Pₙ for all sufficiently large n. The quotient X/K′ has no preprojective summands, since X has no nonzero map to a preprojective. By hereditary Auslander–Reiten duality, Ext¹(Pₙ,X)=Ext¹(Pₙ,K′)=0. The difference hom(Pₙ,X)−hom(Pₙ,K) therefore equals ⟨dim Pₙ,dim(X/K′)⟩. Only finitely many nonzero vectors occur, so this is at least a fixed positive multiple of dim Pₙ uniformly in K for n large.

On the other side let L be a proper quotient of J. Write L′ for its preprojective direct summand. Only L′ can map to Pₙ. Projecting J onto L′ gives a nonzero kernel with preprojective summands only. For all sufficiently large n one has Ext¹(J,Pₙ)=Ext¹(L′,Pₙ)=0 by the same predecessor bound, uniformly since there are finitely many preprojectives of bounded dimension. The difference hom(J,Pₙ)−hom(L,Pₙ) is the pairing of this kernel vector with dim Pₙ. It again has a uniform positive linear lower bound. Testing failure to surject onto Xʳ against maps to simples, and failure to inject Jʳ against maps from simples, now gives the stated multiplicities by the [projective-space incidence argument](2026-11-27-133512-exact-functors-out-of-derived-euclidean-algebras.md).

If F takes each simple to zero or to a simple of an E-finite target, every brick image has length at most two. Indeed each image is an extension of copies of the source-simple image by copies of the sink-simple image. A repeated simple in top and socle excludes brickness in length greater than one. For distinct simples S,T, E-finiteness imposes dim Ext¹(S,T)≤1, since independent classes give infinitely many nonsplit pairwise nonisomorphic length-two bricks. Matrices of extensions with entries in a space of dimension at most one reduce by scalar row and column changes to the sum of simples and copies of one nonsplit extension.

For larger simple images, the obstruction still permits an exact functor for which all the indicated Hom groups vanish. Testing the regular family on just two of the arrows does not exclude that possibility. For example, its affine preprojective of vector (1,2) is regular for m≥3, as its Euler square is 5−2m. In particular this module cannot embed in an ambient preprojective.
