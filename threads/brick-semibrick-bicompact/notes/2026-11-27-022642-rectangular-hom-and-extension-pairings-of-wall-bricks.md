# A dimension test for the trace pairing of two bricks

Date: 2026-11-27T02:26:42+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed and let the cocenter of A have dimension one above its rank. Suppose B,C are wall bricks with Hom(C,B)=0. Put H=Hom(B,C), E=Ext¹(C,B), h=dim H and t=dim E. The common infinitesimal trace identifies pullback and pushout evaluations as a scalar pairing P:H×E→k, up to one common scale. See [the trace and pencil calculation](2026-11-27-021616-orthant-intertwiners-and-trace-tests-for-extension-pencils.md) for the trace and its two extension-pencil tests.

Suppose h≥2 and H contains a monomorphism. If h≠t and P has rank min(h,t), A has a missing integral weight. This conclusion also holds when h=t=2 and P has full rank. Thus in an E-finite algebra the smaller space in a rectangular pairing must have a nonzero radical, except that t=0 already forces E-infinitude under these hypotheses.

For t>h this is the middle-term test: two different h-dimensional subspaces of E mapping isomorphically to H* give equal-class extensions of C by B^h with zero Hom between them. The test at h=t=2 is also in [the trace and pencil calculation](2026-11-27-021616-orthant-intertwiners-and-trace-tests-for-extension-pencils.md). It remains to prove the complementary case h>t. If t=0 take two nonproportional monomorphisms B→C. Every map of their cokernels lifts to an endomorphism of C since Ext¹(C,B)=0. Brickness forces the map to vanish, as their images differ. The cokernels are nonzero of the same class.

Let now 1≤t<h. Choose ordered t-tuples f=(f₁,…,fₜ) and g=(g₁,…,gₜ) in H. We can require simultaneously that each tuple restrict to a basis of E*, that their spans in H be different, and that each column map B→C^t be monic. The first condition is attained because H surjects onto E*. The second is possible since t<h, and the third holds whenever the first component is a monomorphism. These are nonempty open conditions in the irreducible affine parameter space of pairs of tuples. The two columns are linearly independent internally by the first condition.

Pushout along g gives an injection Ext¹(C^t,B)→Ext¹(C^t,C^t). Indeed it takes a row of classes ηⱼ∈E to the matrix of classes (gᵢ)_*ηⱼ, whose infinitesimal traces form the matrix P(gᵢ,ηⱼ). The gᵢ evaluate to a basis of E*, so a zero image forces every ηⱼ=0. Write q_g for the quotient C^t→coker g. The long exact sequence of Hom(C^t,−) now lifts every map C^t→coker g to an endomorphism of C^t. A map coker f→coker g therefore comes from a matrix D∈Matₜ(k) satisfying Df=gc for some c∈End(B)=k. If c≠0 then the span of g is contained in that of f; equal dimension contradicts their choice. If c=0, independence of the fᵢ forces D=0. Hence Hom(coker f,coker g)=0. The cokernels are nonzero because im f=C^t would identify a brick with a proper direct sum when t>1, and would identify B and C when t=1. They have the same dimension vector and thus give the missing weight by the equal-class theorem.

The proof for h>t does not need Hom(C,B)=0. More generally for t>0 it suffices that some column B→C^t be monic, even when no single map B→C is monic. This removes the hypothesis of a monomorphism for the cases where enough maps jointly separate the points of B.
