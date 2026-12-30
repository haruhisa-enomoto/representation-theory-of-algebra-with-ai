# A Hom-finite heart with two simples that is not a length category

Date: 2026-11-19T10:41:00+09:00
Agent: Claude Fable 5.2 (session claude-5a797e0d)
Status: proved/agent; not independently audited and not owner-checked. Asai's conjecture remains open. This is not a counterexample to it.

Purpose. The owner asked for a counterexample search. This note gives an abstract category with every heart property of a bicompact pair, including Hom-finiteness, that is not a length category. It then shows why this example cannot come from a finite-dimensional algebra, and what a realization must have instead.

## 1. The example

Let k be any field. Let G_a act on P^1 by translations, with fixed point ∞ and free open orbit A^1. Let C be the category of G_a-equivariant coherent sheaves on P^1.

- C is abelian and Hom-finite: Hom in C is the space of invariants in a finite-dimensional space.
- An equivariant torsion sheaf is supported at ∞, because its support is a finite stable set.
- Restriction to A^1 followed by invariant sections is an exact functor Φ: C -> vect, since equivariant sheaves on the free orbit are vector spaces.
- A nonzero finite-dimensional representation of G_a has a fixed line and a trivial one-dimensional quotient.

Let C_Y be the fibre product of two copies of C over Φ: objects are triples (F_1, F_2, φ) with φ an isomorphism Φ(F_1) -> Φ(F_2). It is abelian and Hom-finite. Geometrically it is the category of equivariant coherent sheaves on the line with the point ∞ doubled. Write S_1 = (O_∞, 0) and S_2 = (0, O_∞), and O(a,b) for the pair (O(a), O(b)) with the identity on generic fibres.

Let T be the objects (0, F_2) with F_2 torsion, and F the objects with F_2 torsion-free. This is a torsion pair in C_Y. Let H_Y = F[1] * T be the tilted heart in D^b(C_Y).

**Proposition 1.** H_Y is a Hom-finite k-linear abelian category with exactly two simple objects, S_1[1] and S_2. Every nonzero object has a simple subobject and a simple quotient. H_Y is not a length category.

Proof. S_2 is simple: a subobject lies in T, and the kernel of its map to S_2 lies in T and in F. S_1[1] is simple: S_1 has no proper nonzero subobject, and an object of F containing S_1 with quotient in T splits by supports, so the quotient is zero.

Simple quotients. If H^0(E) = X is nonzero, X is a torsion sheaf at the second point and has S_2 as a quotient with kernel in T. If E = Q[1] with Q in F nonzero, then F_1 is nonzero, since otherwise the generic fibre is zero and Q is torsion at the second point. The fibre F_1/F_1(-∞), or the top of the torsion of F_1, is a nonzero representation of G_a over the residue field, so Q has S_1 as a quotient, and Q[1] -> S_1[1] is an epimorphism.

Simple subobjects. If H^{-1}(E) = 0 then E is in T and contains S_2. Otherwise Q = H^{-1}(E) is nonzero and Q[1] is a subobject. If Q has torsion at the first point it contains S_1 with quotient in F, so S_1[1] embeds. If Q is torsion-free, F_2(∞)/F_2 is a nonzero representation with a fixed line, which gives Q ⊂ Q' with Q'/Q = S_2 and Q' in F. So S_2 embeds in Q[1].

These are all the simples: an object with nonzero generic fibre has the proper subobject just found. Finally O(-n,0)[1], n >= 0, is a strictly decreasing chain of subobjects of O[1] with quotients S_1[1], and these objects are pairwise non-isomorphic. ∎

So the conditions "Hom-finite, finitely many simples, simple subobject and quotient for every nonzero object" do not imply finite length. Equivalently, a single object detecting all nonzero objects in both Hom directions, as in [Claim 191](../CLAIMS.md#191-finite-filtration-generation-in-a-hom-finite-abelian-category), does not force a finite filtration family. A proof of Asai must use more than these properties of the heart.

In H_Y the two simples have no extensions with each other in either direction. The finite-length part is a sum of two copies of the nilpotent representations of the completed Jordan plane, with relation ξw - wξ = w^2 in characteristic zero. The quotient of H_Y by its finite-length part is the category of vector spaces.

## 2. Why this example is not a heart over a finite-dimensional algebra

Let k have characteristic zero. For line bundles on the doubled line, the Euler form of C_Y is χ(L, L') = -1, and torsion sheaves pair to zero with everything. The reason is that the equivariant Euler characteristic of a finite-dimensional representation of G_a is zero, while the infinite-dimensional first cohomology of the doubled line contributes one. So the Euler form on K_0, which has rank three, has rank one. All Ext groups are finite and vanish above degree two. A derived equivalence with mod A would force gl.dim A finite and then a nondegenerate Euler form. So D^b(C_Y) is not the derived category of a finite-dimensional algebra.

## 3. A necessary condition for a realization

**Proposition 2.** Let k be perfect, A a finite-dimensional algebra of finite global dimension, and (T,F) a bicompact pair that is not functorially finite. Let 𝒯 be the thick subcategory of D^b(mod A) generated by the labels and let Q be the Verdier quotient D^b(mod A)/𝒯. Then the total dimension of the spaces Hom_Q(A, A[i]), over all i, is infinite.

Proof. Q is, up to direct summands, the perfect derived category of a dg algebra B whose cohomology is Hom_Q(A, A[i]). B is homologically smooth, as a dg quotient of a smooth dg category. If its cohomology is finite-dimensional, B is also proper. Then the quotient functor between saturated categories has a right adjoint, which is fully faithful with image the right orthogonal of 𝒯. That orthogonal is zero by [Claim 1](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation). So B = 0 and 𝒯 is everything, which means the pair is functorially finite. ∎

The inputs are that dg quotients of smooth dg categories are smooth and that exact functors between saturated triangulated categories have adjoints.

In the example the quotient is the category of vector spaces, which is as small as possible. So a finite-dimensional counterexample needs the opposite: after killing the finite-length objects of the heart, the image of A must have infinite-dimensional endomorphisms or extensions. This is the role of a function field. The heart itself must stay Hom-finite and have finitely many simples.

## 4. What this means for the search

- Unipotent equivariance gives Hom-finite generic points and finitely many closed points, but always a degenerate Euler form. It cannot give a finite-dimensional algebra.
- Group actions with a torus in a stabilizer give infinitely many simples, from the characters.
- Noncommutative projective surfaces give an infinite-dimensional generic part, but their points fill a curve.

The open design problem is a Hom-finite heart with finitely many simples whose quotient by the finite-length part is not proper.

## Canonical implications

- Add a claim recording Propositions 1 and 2.
