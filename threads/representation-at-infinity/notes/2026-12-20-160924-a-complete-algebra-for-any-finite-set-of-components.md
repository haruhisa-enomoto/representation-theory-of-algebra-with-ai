# A complete algebra for any finite set of components

Date: 2026-12-20T16:09:24+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite connected acyclic wild quiver over an algebraically
closed field k. Keep [the notation N, ω_C and b_C](./2026-12-20-160705-bounded-tests-detect-finite-support-in-wild-type.md)
for the tests of zero normalized size on the segment and their
stable evaluations in regular components. Write fl F for the
finite-length coherent functors.

**Theorem.** For any nonempty finite set J of regular components
there is a complete topological k-algebra Ω_J with

    N / ⋂_{C∈J} ker ω_C  ≃  finite-dimensional discrete left Ω_J-modules.

Its semisimple quotient is k^J. Each simple has endomorphism
field k, and the multiplicity of the simple indexed by C in
the image of G is b_C(G). In particular any nonnegative integral
values can be prescribed on a finite set of components by one test.

On the other hand N/fl F has **no simple objects**. Every G in N
that survives on one component survives on infinitely many.
Here surviving means b_C(G)>0. Finite sets of components can be
distinguished arbitrarily well using coherent functors, while
no such functor isolates a single one among all of them.

## 1. Construction and equivalence

Use [the results on finite windows](./2026-12-20-160823-finite-windows-and-maps-between-regular-components.md) for J.
Write ω=⊕_{C∈J} ω_C, Y_n=⊕_{C∈J} X_C[−n,n]. For each finite
list of objects of N take their direct sum G and the stable
image E_G of End(Y_n) on ω(G). Enlarging a list gives a
surjection of algebras by restriction, since a common n works
for both lists. Work in a small skeleton and put

    Ω_J = lim← E_G

with the inverse limit topology of discrete algebras. Projections
are onto. For example dualize the directed union of the dual
spaces and use extension of linear functionals. This algebra acts
naturally on ω since a common sufficiently large n works for any
morphism and its two objects. It contains the orthogonal idempotents
projecting to the individual components.

Each finite image E_G is a quotient of the endomorphism algebra of
a sum of pairwise distinct indecomposables with residue fields k.
The diagonal idempotent of a summand survives precisely when
ω_C(G)≠0. An idempotent in the radical must be zero. Thus the
semisimple quotient of E_G is the product of copies of k indexed
by precisely these surviving summands. Each C occurs for some G
by §2 of the finite windows note. The scalar coordinates agree
under restriction, as is also seen on common sufficiently large
Y_n. The kernel of Ω_J→k^J lies in the Jacobson radical, since
1 minus any multiple of such an element has compatible inverses
in every E_G. The quotient proves equality with the radical.

The exact functor ω induces a faithful exact functor from the
indicated Serre quotient to discrete Ω_J-modules of finite
dimension. It is full. For a module map ω(G)→ω(H), its graph
is a submodule on G⊕H, so is realized by a subobject by §3
of the finite windows note. Projection of this subobject to G
becomes invertible in the quotient. The induced morphism has
the required graph. For essential surjectivity, a finite-dimensional
discrete module factors through some E_G by considering a finite
basis. Its regular left module E_G embeds in finitely many copies
of ω(G) by evaluation on a basis of ω(G). All submodules of these
sums are attainable by the same subobject theorem, and every finite
E_G-module is a quotient of a finite sum of regular modules. This
proves the equivalence. The multiplicities follow by applying the
component idempotents to a composition series.

## 2. A description using only regular modules

The algebra just constructed has a description of its underlying
topological vector space in each pair of idempotents e_i,e_j:

    e_j Ω_J e_i ≅ lim←_{r→∞} W_{ji}(−r,r).                            (1)

Here W_{ji}(a,d) is the stable value of
Hom(X_i[a,n],X_j[−n,d]) for n large, with inclusions of spaces
given by projection in the source and inclusion in the target.
The inverse maps in (1) restrict the source and project the
target. They are surjective by the lifting in §1 of the finite
windows note. For clarity, the individual windows are only
linear quotients. Their kernels need not be ideals.

Indeed the action on each finite list factors through sufficiently
large windows, with the factor maps independent of n by the grid
identifications. Conversely a test P as in §4 of the finite
windows note determines any specified window. To see compatibility
in this latter assertion, take a still larger window through which
the action on P factors. Every value there lifts to a map on Y_n
for all large n. The kernel inclusion in §4 says that projecting
to the specified window factors through that action. The two
linear constructions are inverse in the limit. Multiplication
can therefore be computed to any finite precision by lifting to
sufficiently large Y_n and composing there, using a test controlling
the desired precision for both factors. In particular one gets
an explicit dimension formula at window size r:

    Σ_{p≥−r, q≤r} hom(S_{i,p},S_{j,q}) − 2r·1_{i=j}.

These dimensions tend to infinity for every pair by the forward
regular Hom estimate. The diagonal correction is the one from
the almost split meshes. The full diagonal scalar, including
the unit of each corner, survives.

## 3. The global category

Suppose first that G∈N has finite nonempty support J for the
numbers b_C. In N/fl F its image has finite length. Indeed on
all its subquotients Σ_{C∈J} b_C is a faithful integer size by
the [finite support theorem](./2026-12-20-160705-bounded-tests-detect-finite-support-in-wild-type.md). Choose a simple
subquotient, represented by H in N. It maps to a simple in the
finite-set quotient for J. In fact subobjects in a Serre quotient
lift to subobjects before the quotient by taking the image in a
roof and then its inverse image in the original object. A simple
therefore either becomes zero or remains simple. The faithful
size on these subquotients excludes zero.

Consequently b_C(H)=1 for some C and all other values are zero.
We show this is impossible. In C take X=X[a,b] deep enough that
H(X) is one-dimensional and all further left inclusions and right
projections are isomorphisms on H. Choose maps

    B_X → H → D_k Hom(−,X)

by a basis of H(X) and its dual, using Yoneda and its dual. The
second target is coherent by an injective copresentation of X.
The first image has infinite support by following the inclusions
X→X[a−m,b]. The second image also has infinite support, by the
projections X[a,b+m]→X. Hence the first map has image of finite
codimension in H in the sense of a finite-length cokernel, and
the second has finite-length kernel, by simplicity modulo fl F.
For Y=X[−n,n] and n sufficiently large, the first map is therefore
onto and the second injective on evaluation. There are maps
f:X→Y and g:Y→X with H(g)H(f) nonzero on H(X). But X,Y are
nonisomorphic indecomposables and gf lies in the radical of
End(X). It is nilpotent and cannot act by a nonzero scalar.
This rules out G with finite nonempty support.

Finally if any simple in N/fl F existed, it would survive in
a quotient for a single component by the finite support theorem.
It cannot survive at two components, since it would stay simple
in the quotient for those two. This contradicts the result just
proved. Thus N/fl F has no simple objects. In particular the
infinite family of integral additive functions b_C is linearly
independent by finite prescription and jointly detects zero, yet
no finite subfamily can serve in its place.
