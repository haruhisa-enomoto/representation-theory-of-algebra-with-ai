# Kernels of epimorphisms over tame algebras

Date: 2027-01-01T00:54:26+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be finite dimensional over an algebraically closed field k. Use
finite left modules. Write |X| for dimension, hom, end and ext¹ for
the dimensions of the indicated spaces, and m(X) for the number of
indecomposable summands with multiplicities. Include representation-finite
algebras in the tame case. The ordinary translates τ and τ⁻ kill
projectives and injectives, respectively.

The problem motivating this argument is
[Butler's question on exponential AR orbits](../../fd-atlas-problem-resolution/status/FDA23-061.md).
We obtain a general inequality and a positive answer for self-injective A.

The starting point is Rickard's use of kernels of simple quotients of
syzygies and a dimension count in [*The representation type of self-injective
algebras*, Theorem 2, pp. 542–544](https://doi.org/10.1112/blms/22.6.540).
The conclusion of that theorem is that one simple with minimal projective
terms growing beyond a linear bound forces wildness. The issue with using
Lemma 1 there is that infinitely many kernels need not give infinitely
many indecomposables with the required growth. See
[Farnsteiner, §1](https://www.math.uni-kiel.de/algebra/de/farnsteiner/material/Complex-Grps.pdf)
and [Feldvoss–Witherspoon](https://arxiv.org/abs/1105.2439v1),
arxiv-source.tex lines 110–115 and 311–314, who recover the criterion
under finite generation hypotheses. The argument below proves the
conclusion directly. We make no claim about priority of a repair.

## Counting all kernels

For fixed X and Y, consider a constructible family of submodules K⊂X
with X/K≅Y and with m(K), hom(K,X) and end K constant. Tameness gives

    dim family ≤ m(K) + hom(K,X) − end K.                           (1)

Indeed for each partition of the kernel dimension into m positive parts,
all sums with those summand dimensions come from finitely many families
on bases of dimension ≤m. Take products of the one-parameter families
and the exceptional points in the definition of tameness. Keep the
indecomposable loci on the factors. These are constructible since each
decomposition type by dimensions is an image under direct sum and
change of basis. Hom dimensions stratify by matrix ranks. Over each
base the embeddings into X belong to solution spaces of dimension
hom(K,X), and mapping to their images has fibers of dimension at least
end K from changing the identification of K. Indeed Aut K is open in
End K. Conditions on the image are constructible, using the tautological
quotient on a Grassmannian and the orbit of Y. This proves (1), also
for K=0. These arguments give the same finite stratifications when
working with a constructible family of epimorphisms. For epimorphisms
add end Y on the right of (1), the dimension of the choices of an
identification X/K≅Y.

## The jump of a top multiplicity

Let X be indecomposable, S simple, p=hom(X,S), and let e be the
dimension of the image of End X acting by precomposition on Hom(X,S).
Put a=ext¹(S,X). Then

    r(p−r) ≤ e + r a                     (1≤r≤p),                  (2)
    p ≤ hom(τ⁻X,S) + floor(√(4e+1)).                               (3)

For p>0 the kernels of epimorphisms X→Sʳ form a Grassmannian of
dimension r(p−r) in the semisimple top. For any such K the exact
sequence gives

    hom(K,X) ≤ end X − r hom(S,X) + r a.

The endomorphisms annihilating Hom(X,S) have codimension e in End X.
Each maps X into K and is nilpotent, since this ideal is proper and
End X is local. Their restrictions to K have dimension at least

    end X − e − r hom(S,X).

They intersect the m(K)-dimensional span of the coordinate projections
of an indecomposable decomposition of K in zero. Every nonzero element
of that span has a nonzero eigenvalue. Thus end K is at least the
displayed bound plus m(K). This extra term pays for every parameter of
the decomposable kernel in (1). Applying (1) on the finitely many strata
proves (2).

Auslander–Reiten duality gives a=hom(τ⁻X,S). Indeed τ⁻X has no projective
summand, so every map into a projective lands in its radical and has
zero composite to S. The same observation bounds e by the dimension
of the stable endomorphism ring if X is nonprojective. For positive
d=p−a, maximizing r(d−r) over integers gives floor(d²/4)≤e, including
d=1. This gives (3), which is automatic when d≤0.

## Linear growth without finite generation assumptions

Suppose A is tame self-injective and X is indecomposable nonprojective.
Write b_n(S)=hom(ΩⁿX,S), use minimal syzygies, let ν be the Nakayama
autoequivalence, and put s=dim End in the stable category at X.
For every simple S and n≥2,

    b_n(S) ≤ b_{n−2}(νS) + floor(√(4s+1)).                         (4)

Indeed Ω is an autoequivalence of the stable category. Minimal syzygies
remain indecomposable nonprojectives with the same stable endomorphism
dimension. Since τ=Ω²ν, (3) gives precisely (4). For simple X the
increment is at most two.

In particular there is a constant C_A, independent of X, such that
for all finite modules and n≥0,

    |P_n(X)| + |ΩⁿX| + |Ω^(−n)X| ≤ C_A(n+1)|X|,                   (5)

where P_n is the nth term in a minimal projective resolution and
Ω^(−n) uses minimal injective envelopes. Indeed s≤|X|² and b₀ and b₁
are bounded by a constant times |X|, since X has a free epimorphism of
rank ≤|X|. Iterate (4), sum over the simples with weights the sizes
of their projective covers and use the epimorphism P_n→ΩⁿX.
Include projectives directly, extend by additivity and apply the
result over the opposite algebra for cosyzygies. Tameness passes to
the opposite algebra by vector-space duality. This proves Rickard's
criterion by the tame–wild dichotomy.

The permutation of simple classes by ν bounds |νⁱX|/|X| uniformly
for arbitrary i and X≠0. Thus both |τⁿX| and |τ^(−n)X| satisfy the
same linear bound up to a constant. This proves Butler's assertion
for self-injective algebras, also for limsup. By
[translation on the boundary](2026-12-20-145434-translation-on-limits-of-hom-dimensions.md)
the norm at A of either translated normalized profile on B is
O_A(n+1) uniformly. Indeed iterating the linear formulas on a finite
module gives its translate, and the bound passes to limits and convex
combinations. Every positive eigenvalue on B is therefore one.

## Coherent tests

We give a version for every finite X over tame A. Let F be a finitely
presented contravariant functor vanishing on projectives. Write

    F = coker(Hom(−,B) → Hom(−,Y)),     b:B→Y,

so b is epic by evaluation at A. Write f(X)=dim F(X), f⁻(X)=f(τ⁻X),
and e_F(X) for the dimension of the image of End X on F(X). Then

    f(X) − f⁻(X) ≤ 2√( e_F(X) (f(Y)+f⁻(B)) ).                     (6)

In particular one can divide out every ideal acting trivially on the
test before measuring the endomorphism dimension.

Take t≥1 and let T=X⊕Bᵗ, W=Yᵗ. Vary u in Hom(X,W) and consider

    g=(u,bᵗ): T→W,        K=ker g.

Saturate the family by Aut T and Aut W. Work on a dense open of u
where the discrete data in (1) are constant. The conditions descend
to the saturation. The dimension of the saturation is at most

    m(K)+end W+hom(K,T)−end K.                                       (7)

By the exact sequence of g,

    hom(K,T) = end T − hom(W,T) + dim ker Ext¹(g,T)
             ≤ end T − hom(W,T) + t f⁻(T).

Indeed a class killed by g is killed by bᵗ, and AR duality identifies
the dual of ker Ext¹(b,T) with F(τ⁻T). Passing to stable Hom in this
cokernel does not change it because b is surjective.

Let L⊂End T consist of endomorphisms preserving K and R⊂End K be
its image on restriction. The differential of the group action has
rank end T+end W−dim L. Its kernel consists of endomorphisms in L
paired with their induced map on W. Also

    dim L = hom(W,T)+dim R,       end K−dim R ≥ m(K)−m(T).

For the inequality intersect R with the algebra of diagonal scalars
on the individual summands of K. The intersection is a unital
subalgebra of k^m(K), hence given by a partition. Its block idempotents
lift simultaneously to orthogonal idempotents in L. Indeed for any
surjection of finite-dimensional algebras this follows by taking a
complete primitive decomposition of 1 in the source. Each nonzero
image is primitive since its corner is a quotient of a local algebra.
Group such images to match the desired decomposition up to conjugation
by Krull–Schmidt. Units lift by reducing modulo the Jacobson radicals,
where the surjection is projection on factors, then correcting by a
lift of a radical element. Thus the number of blocks is ≤m(T).
Quotienting the diagonal space by its intersection with R gives the
bound, also immediate for K=0.

The directions varying u add at least

    t f(X) − e_F(X) − t² f(Y)

to the differential rank. In fact project the X-component of Hom(T,W)
onto F(X)ᵗ. Variations of u cover this space, whereas the projected
orbit directions from End T only use precomposition by End X since
bᵗ kills the other contribution there. Postcomposition by End W
uses at most t² f(Y) dimensions, since matrices with entries factoring
through b give zero. Differential rank bounds image dimension from
below here, using the smooth open parameter space times the two
automorphism groups and the generic differential, also in positive
characteristic.

Comparing with (7) now gives

    t(f(X)−f⁻(X)) ≤ e_F(X)+t²(f(Y)+f⁻(B))+m(X)+t m(B).

Replace X by q copies, so its action dimension scales by q². Divide
by qt and take t/q approaching an arbitrary positive real as q grows.
Minimizing the resulting bound gives (6), including zero factors.

For example, on a positive eigenprofile h with Th=λh and λ>1,
write h[F] for the normalized value of F. For any net of modules X
with h_X→h we have

    (1−1/λ) h[F] ≤ 2√( (f(Y)+f⁻(B)) liminf e_F(X)/|X|² ).

Here f⁻ is continuous in homogeneous coordinates by the kernel formula
above or by the inverse translation formula. Thus every stable test
with positive size would see an endomorphism action of positive
quadratic density. A positive-size example always exists. The stable
Hom tests into simples give the ordinary top multiplicities on
nonprojective indecomposables and their sum is at least a fixed
positive multiple of the module dimension there. The conclusion
persists on the closed convex hull of the boundary. This condition
does not by itself rule out λ>1 for a general tame algebra.
