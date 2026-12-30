# Extending a motion from an exceptional pair to the ambient algebra

Date: 2026-12-25T12:16:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

An automorphism of a full subcategory can suffice for the
[ordinary construction](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md). There need be no
automorphism of the ambient algebra moving the chosen objects.
This matters for hereditary algebras of tree type. It also
explains why the two inputs of that construction have different
hypotheses.

## 1. The ordinary square-zero ideal

Use finite-dimensional algebras A,H over k and finite left modules.
Suppose

    j = P⊗_A − : A-mod → H-mod

is exact and fully faithful on all Ext groups including degree zero.
Suppose P has finite projective dimension over H and

    Extⁱ_H(P,H)=0 for i≠a,              Q=Extᵃ_H(P,H),

for a≥0. Write σ for an automorphism of A, also denoting the
twist by precomposition, and take X of finite projective
dimension d over A such that

    Ext*_A(X,X) = k·1 ⊕ k·x,    |x|=1,
    Ext*_A(σ^i X,σ^j X) = 0     for i≠j.                               (1)

Form the ordinary algebra and inflated module

    N=P⊗_A σQ,         R=H⋉N,         M=jX.

Here Q is a left A, right H bimodule by the two right actions
on P and H. Twist its left A action. We claim that M is a
circle in the sense of [the period construction](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#1-statement)
of regular height at most d. If σ commutes with a derivation
giving x, we can use as the first circle the one over A⋉σA
and as the second this one over R. Only the first circle needs
a bimodule lift of its degree-one extension.

The case A=H and j the identity gives the original twisted
square-zero extension, with a=0. For an exceptional pair inside
a hereditary category a can instead be 1. The ideal then uses
Ext¹ in place of Hom. All algebras and modules in the recipe
are ordinary.

## 2. Proof of the regular calculation

Use cochains and derived tensor products in this section. Write
j* = RHom_H(P,−) for the right adjoint, so

    F = N⊗_H − ≃ j σ j* [a].

Indeed j* is represented by RHom_H(P,H) by the finite resolution
of P. Its only cohomology is Q in degree a, so it is Q[−a]
as a bimodule complex by truncation. Also P is projective as a
right A-module by exactness of j. Thus the expression for F
follows. We have j* j=1 on perfect objects by full faithfulness
on the projective generator and extension to finite complexes
and summands. For H itself j* H need not be perfect. In that
case j* j=1 still holds there, either using the assumed Ext
isomorphisms for finite modules or using that j* preserves sums
by perfection of P.

Put Y_i=j σ^i X and write M_i for its inflation, so M₀=M.
We have F Y_i=Y_{i+1}[a]. The ideal sequence gives triangles

    M_{i+1}[a] → R⊗_H Y_i → M_i → .

From positive i the middle terms have no maps to M in any degree
by (1). Dimension shifting reduces the degree by a+1 and proves
the same for M_i. At i=0 this gives Ext*_R(M,M)=Ext*_A(X,X)
by restriction.

The key to the regular calculation is that for Y=Y_i the map

    RHom_H(Y,H) → RHom_H(FY,N)                                         (2)

induced by F is an isomorphism. In fact N=FH. Applying j* to
the source pair and then applying σ and j preserves these
maps by adjunction, since Y is in the image of j.

The comparison

    c_i : RHom_R(M_i,R) → RHom_H(Y_i,N)

by restriction and projection to N is an isomorphism as well.
Here is the dimension shift from [the adjunction proof](2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#1-the-regular-dual-by-dimension-shifting).
Map the triangles to R. On the middle term one obtains the
direct sum of RHom_H(Y_i,H) and RHom_H(Y_i,N). The next map
followed by c_{i+1}[−a] is (2) on the first summand and zero
on the second, by N²=0. Thus c_{i+1} is surjective for i≥0.
In every degree a class coming from M_i has zero first component,
and its second component is c_i. Injectivity of c_i in degree n
now follows from injectivity of c_{i+1} in degree n−a−1. Indeed
that makes the preceding map from the middle term onto in the
long exact sequence. This induction begins in negative degrees.
For i=0 the same argument also gives surjectivity, since the
zero first component suffices for a class to lift by injectivity
of c₁. This proves the comparison, retaining the right H action.

For i=0 its target is RHom_A(X,σQ), of height at most d.
Finally Y₀ is perfect over H, by the hypothesis on P. Hence
pairing the regular dual of M with the middle terms gives

    RHom_H(Y₀,N) ⊗_H Y_i ≃ RHom_H(Y₀,Y_{i+1})[a] = 0.

The same triangles now identify the pairing with M with the
pairing with M_i shifted by i(a+1). Its upper bound goes to
−∞ since the regular dual has height at most d. This proves
the claim.

## 3. Where the exceptional pair comes from on a tree

Let H=kQ' for any finite connected acyclic non-Dynkin quiver
whose graph is a tree, with no multiple edges. Use A the ordinary
two-arrow Kronecker algebra. We construct j as above with a=1.
This uses the [extending-vertex construction](../../representation-at-infinity/notes/2026-12-20-163034-regular-embeddings-separated-by-translation.md)
but requires no assumption on the field.

Take a full subtree of Euclidean type. To recall why this is
possible, a vertex with at least four neighbors gives the
four-leaf star. Two trivalent vertices give two forks joined by
a shortest path. In the remaining non-Dynkin case the three arm
lengths plus one, in increasing order, dominate one of

    (3,3,3),          (2,4,4),          (2,3,6).

Indeed a path is Dynkin and the remaining triples are precisely
the finite D,E cases. Cut the arms to that triple. The positive
null vector δ is two on the path between the forks and one at
its four leaves, including the case of one center with four
leaves. For the triples put the least common multiple at the
center and decrease linearly to zero one step beyond each leaf.
In each case twice each entry equals the sum at its neighbors.

Choose a leaf p with δ_p=1. Its neighbor v has δ_v=2. On the
tree left after removing p take the exceptional representation
B of dimensions given by the remaining δ. Here is an elementary
way to obtain it over k. The quadratic Euler form on the smaller
tree is positive definite, since on the Euclidean tree the
symmetric form becomes a connected weighted Laplacian after
rescaling by δ. The shortened vector has Euler square one by
direct subtraction. Reflecting at sinks in repeated full turns
must eventually give a negative entry. Indeed a full turn
preserves a positive definite integral form and thus has finite
order. It has no fixed vector except zero. A fixed vector would
keep each coordinate unchanged at the one step changing it,
so would be in the nullspace of the symmetric form. Thus the
sum over one period of the full turns is zero. A mixed-sign
integral vector has square at least two by separating positive
and negative parts. Consequently just before the first negative
entry the vector is a vertex simple. Reflect the simple back by
source reflections. The inverse kernel and cokernel operations
preserve indecomposability and scalar endomorphisms away from
the simple killed by the reflection. That simple never occurs
at a reverse step since both neighboring vectors are nonnegative.
The Euler formula gives zero self-Ext.

Suppose p is a source in the chosen subtree. For a Kronecker
representation (U,V,f,g) put U at p and B⊗V on the remaining
tree. The arrow to v is

    U → B_v⊗V,         u ↦ b₁⊗f(u) + b₂⊗g(u)

for any basis b₁,b₂ of B_v. Extend by zero to the full quiver.
If p is a sink put V at p and B⊗U on the remaining tree, and
use the row (f,g) on B_v⊗U→V. In either case the functor is
exact and fully faithful since End(B)=k. Its image is closed
under extensions. Indeed every extension splits on restriction
to the tree without p by Ext¹(B,B)=0 and the arrow at p is
unrestricted. The same support condition holds in the ambient
quiver since the subtree is full. Thus all Ext groups agree
by heredity. This functor is tensor with the image P of the
regular module and its right action, as one sees on projective
presentations.

When p is a source both indecomposable projectives of A go to
indecomposables of dimension at least two at v. All indecomposable
projectives of H have dimensions at most one at each vertex
because the graph is a tree. A nonprojective indecomposable has
no maps into H, since the image would be projective by heredity
and the projection onto the image would split. This gives a=1.

When p is a sink the image may contain a projective. In that
case first observe that there are no injective summands of any
object in the image. On indecomposables with U≠0 this follows
from the same dimension test for injectives. The remaining
indecomposable is the simple at p, with an incoming arrow.
Compose the embedding with one full turn of source reflections
in the ambient quiver. This is exact on the image with values
having no projective summands. For detail, on indecomposables
other than the current source simple the outgoing column is
injective, since its kernel would split off copies of that
injective simple. Cokernels are exact on such sequences and
invertible there by the sink kernels. The indecomposables
killed on a full turn are precisely the injectives. Indeed
reversing the earlier reflections from a source simple
restores the spaces of paths ending at that vertex, adding
one starting vertex at a time. Dually the inverse turn kills
the projectives. Thus the forward turn on this image is
invertible by the reverse turn and has no projective summands.
Extension closure survives since the reverse kernel operations
are exact on extensions of objects on which each incoming row
is surjective. This again gives the required j and a=1.

Now take X=(1,0) and translate the second arrow by the first
in characteristic zero. For a field with an infinite-order unit
one may use X=(1,1) and scale the second arrow by that unit.
These have (1) by the two scalar equations. The two resulting
circle modules use the small and the ambient algebra respectively.
The first has the derivative lift. Both regular heights are at
most one. Thus in characteristic zero the third syzygy of the
ordinary construction violates ARC. In positive characteristic
the same two inputs admit the join and two twists as in [§3
of the automorphism argument](2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#3-a-twisted-square-zero-extension).
