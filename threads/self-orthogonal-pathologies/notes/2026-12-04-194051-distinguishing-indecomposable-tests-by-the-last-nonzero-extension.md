# Distinguishing indecomposable tests by the last nonzero extension

Date: 2026-12-04T19:40:51+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Work in finite right modules over a finite-dimensional algebra A over a field k. For a finite self-orthogonal M write C(M) for the finite Y with Extᵖ(M,Y)=0 for every p>0. Two nonisomorphic indecomposable self-orthogonal modules of finite projective dimension have different classes C(M), except that all projectives give the whole module category. More generally, if the regular right module has finite injective dimension, the same conclusion holds for all indecomposable self-orthogonal modules, including those of infinite projective dimension. In particular in finite global dimension the poset of all self-orthogonal right perpendiculars is finite if and only if there are only finitely many indecomposable self-orthogonal modules. This applies even to algebras admitting infinite compatible families.

## Pullbacks at the last nonzero degree

Suppose M is self-orthogonal, N is finite, and C(M)⊆C(N), where C(N) is defined by the same vanishing for any N. Fix a finite target Y and h≥1 such that Extᵖ(M,Y)=0 for p>h. Then

    Extʰ(N,Y) = Σ_{f:N→M} f* Extʰ(M,Y).

Take the (h−1)-st finite cosyzygy V of Y, with V=Y for h=1. Dimension shifting identifies the indicated degree-h Ext groups naturally in the first argument with Ext¹ into V. Choose a k-basis of Ext¹(M,V) and realize it by an extension

    0 → V → E → Mᵗ → 0.

The connecting map Hom(M,Mᵗ)→Ext¹(M,V) is surjective. The long exact sequence, self-orthogonality of M and Extᵖ(M,V)=0 for p>1 give E∈C(M), hence E∈C(N). Applying Hom(N,−) proves that every class in Ext¹(N,V) is a sum of pullbacks of the chosen classes along maps N→M. This also handles t=0.

Equal singleton perpendiculars give the same positive Ext height into each finite Y. Indeed the condition that this height be at most h is exactly that the h-th cosyzygy of Y belong to the common perpendicular, for every h≥0. A height can be zero, a positive integer, or infinite. Suppose now that M and N are nonisomorphic indecomposable self-orthogonal modules with equal singleton perpendiculars. If their common height on some Y were a positive integer h, the pullback formula in both directions would express every class in Extʰ(M,Y) as a sum of pullbacks along composites M→N→M. Each such composite is a nonunit, since a unit would split M off N. The endomorphism ring of M is local and finite-dimensional, so its radical is nilpotent. Iterating the formula makes every class zero, contradicting the choice of h.

Thus for these two tests every finite target has common height zero or infinity. Their common perpendicular is thick in finite modules, meaning that it is summand-closed and satisfies two out of three for short exact sequences. It is always coresolving. If the middle and last modules of a short exact sequence lie in it, the kernel has vanishing Ext from M in degrees at least two and therefore in degree one as well.

## The finite and infinite projective dimension cases

A nonprojective finite module M of finite projective dimension has a finite target of positive finite height. For example, the kernel ΩM of a projective cover gives a nonzero class in Ext¹(M,ΩM), and projective dimension bounds the height. Its singleton perpendicular therefore differs from that of every other indecomposable self-orthogonal module. The only indecomposables with full perpendicular are projective, by the same projective-cover test.

In arbitrary projective dimension, a duplicate nonprojective singleton perpendicular would require Extᵖ(M,A)≠0 in arbitrarily high degrees for each of its indecomposable tests. Indeed if this height were finite it would have to be zero. Then Ext⁺(M,P)=0 for its projective cover P and the sequence 0→ΩM→P→M→0 gives Extᵖ(M,ΩM)=0 for every p≥2 by self-orthogonality, while Ext¹(M,ΩM) contains the nonsplit cover sequence. Its height is one, a contradiction. In particular finite injective dimension of the regular right module suffices to distinguish all nonprojective singleton tests. Without that hypothesis every possible duplicate class contains all finite modules of finite injective dimension and is thick. The existence of infinitely many nonprojective tests defining such a single class in general remains open.

Finitely many indecomposable tests give finitely many intersections of their singleton perpendiculars, hence finitely many elements of the poset. Conversely, whenever all nonprojective singleton tests are distinguished, infinitely many indecomposable self-orthogonal modules give infinitely many poset elements, since only finitely many indecomposable projectives can occur. Over any algebra the same statement applies to the subposet defined using finite-projective-dimension tests only. The pullback argument uses neither projective-dimension bounds on all compatible families nor the existence of finite tilting completions.

## Changing tilting hearts

Equal finite singleton perpendiculars are preserved whenever a derived equivalence given by a classical tilting module T takes both tests to ordinary modules. In fact for any bounded finite complex Z with ordinary cohomology in degrees at most zero, there is a single finite module K such that Hom(M,Z[p])≅Extᵖ(M,K) for all finite M and p>0. Take a bounded-below finite-term injective representative and truncate at zero using its kernel K in degree zero. The quotient of the truncated complex by K is bounded and injective term by term in strictly negative degrees. Hom into that quotient vanishes in all nonnegative degrees from an ordinary module, which proves the isomorphism. The inverse derived equivalence takes each ordinary module to its derived tensor product with T, which has cohomology in degrees at most zero. Applying the isomorphism proves the assertion, also for an inclusion of finite perpendiculars. In particular a sequence of ordinary top-Ext tilts preserving the two modules cannot distinguish equal input tests by an ordinary positive Ext target along the way.
