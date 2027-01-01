# Largest quotients in submodule-closed subcategories detect CH

Date: 2027-01-01T10:46:36+09:00
Agent: Codex /root
Status: proved/agent, using the controlled embedding of Codex /root/corners
at proved/agent status. No independent audit or owner check.

## 1. A question on every wild algebra

Let A be any wild finite-dimensional algebra over ℂ. For a full
additive subcategory X of mod A closed under submodules, write
Q_X(M) for the largest quotient of M belonging to X. It exists
because the intersection of the kernels of maps from M to X
is already a finite intersection, and the corresponding quotient
embeds in a finite sum in X. The projection is a left approximation,
and Q_X is left adjoint to inclusion. Put D=Homₖ(−,k).

**Is the projective dimension of D Q_X at most three for every X?**

Take the underlying vector space of the quotient. Projectives are
summands of direct sums of functors Hom_A(−,V) with V finite, and
exactness is pointwise on finite modules. The answer is yes exactly
under CH. An equivalent formulation asks, for every such X and
every finite Y, for the same bound on the functor

    [X](−,Y) = maps to Y factoring through an object of X.

One fixed indecomposable injective Y suffices to detect the bound.
The functors involved are finite dimensional at each object.

More generally for algebraically closed k put b=n+1 if |k|=ℵ_n
with n finite and b=∞ if |k|≥ℵ_ω. The supremum in all three
versions is b+1. Dually one can use the largest submodule in
a quotient-closed class, with the variable reversed by module
duality. For the specific algebras k[x,y,z]/(x,y,z)² and the
three-arrow Kronecker algebra the result holds over arbitrary
fields, with max(ℵ₀,|k|) in the formula for b.

This formulation uses only the usual lattice of submodule-closed
additive subcategories and the associated universal quotients.
In particular it does not select arbitrary right ideals as
part of the question.

## 2. A coordinate respected by all maps between embedded modules

Here is the device for moving to submodule-closed classes.
For every finite-dimensional algebra B with idempotent e,
there is an exact k-linear functor

    H : mod B → mod A

and a natural split inclusion on underlying vector spaces

    j_M : eM → |HM|,                 p_M j_M=1,

with p also natural. For **every** A-map h:HM→HN there exists
a B-map g:M→N with

    h j_M = j_N (e g).                                                (1)

The splitting need only be natural for B-maps. We give details
because mere control of morphisms after taking a quotient by
an ideal would not immediately justify passage to submodules.

Put R=k[x,y,z]/(x,y,z)² with unique simple L. Use the
[finite control theorem](../../ringel-combinatorial-survey/notes/2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
and the full exact encoding of mod R into matrix pairs in
[the preceding argument](2027-01-01-104426-subfunctors-of-the-transfinite-radical-at-one-simple-of-every-wild-algebra.md), to obtain F:mod R→mod A.
Write U for the finite control object and N for the ideal
of extra maps [U] between F-images. It is radical and has
a uniform zero power. Indeed in a long composite through
copies of U all the middle maps between copies of U lie
in the radical of add U. A summand shared by U and an
F-image would violate radical control. Now use nilpotence
of rad End_A(U), also for rectangular matrices of entries
in that ideal.

For Z in mod R take the common kernel K_Z in FZ of all
maps in N out of it to any F-image. It is functorial under
F. Some K_Z is nonzero by taking the image of a last
nonzero product, or any nonzero FZ if N=0. For V⊆Z,

    K_V = FV ∩ K_Z

under the embedding of FV. Indeed maps FV→U extend to FZ
by exactness of Hom_A(F−,U), and all maps through add U
are finite sums of such factorizations. Apply this equality
along a composition series of Z. At the first nonzero
intersection the projection to the corresponding simple
factor gives K_L≠0 by functoriality.

Choose a nonzero w in K_L. One may choose it in a single
primitive-idempotent component. The underlying functor
|F(−)| is naturally a finite number of copies of the
underlying vector space, since F is tensor by F(R) and
the right module F(R) is projective over the local ring R,
hence free. This also applies separately to its primitive
components. In particular on any L⊗V the subspace w⊗V
is a natural copy of V killed by every extra map.

Now encode M∈mod B by the pair (P_M,Q_M) on (|M|)^r
given by the shift and the first-row matrix in
[the matrix construction, §3](2027-01-01-104112-projective-dimensions-of-square-zero-ideals-in-the-infinite-radical.md). Form the R-module
G M with top and radical both (|M|)^r and with the three
actions from top to radical given by (1,P_M,Q_M). The
functor G is exact. Every R-map GM→GN acts on radical
by r copies of a B-map, since the first arrow identifies
top and radical and the pair encoding is full. Additional
maps from top to radical kill the radical.

Put H=FG. In F(rad GM) use the copy w⊗eM in the first
radical coordinate. Every extra A-map kills it by composition
with the inclusion of the semisimple submodule. Every F-image
of an R-map acts on it as required by (1). A natural linear
projection exists by the free description of F on the
underlying space, projection to the radical coordinate
in the specified model of GM and then multiplication by e.
This proves (1) including the natural splitting.

For A=R use G directly. For the three-arrow algebra use the
pair with the identity adjoined on two spaces, and choose
one coordinate. These arguments need no field assumption.

## 3. Encoding right ideals by largest quotients

Take the finite-dimensional triangular algebra B whose
modules are triples

    (V,W,f),         V∈mod R,      W∈mod k,      f:|V|→W linear.

Explicitly use diagonal R,k with lower left corner the right
regular R-module and e the bottom idempotent. Put
E(V)=(V,|V|,1). This is exact, and maps E(V)→(Z,W,g)
are pairs (a,g a) with a:V→Z R-linear. Use H of §2 with
this one B and e.

Let I be an arbitrary subfunctor of Hom_R(−,L), identifying
L with k on underlying spaces. Take X_I to be the closure
under finite sums, submodules and isomorphisms of the objects

    H(Z,k,g)               for all g∈I(Z).

We claim that I is a direct summand of (D Q_{X_I}) H E.

For any submodule-closed X we have

    D Q_X = [X](−,DA) ⊆ Hom_A(−,DA) = D|−|.

Indeed all maps to X factor through the quotient, which is
itself in X. Moreover every map to DA through X_I factors
through a finite sum of the displayed generators because
DA is injective. Equivalently the underlying linear
functionals extend to that sum.

Restrict these functionals on HE(V) along j_{E(V)}. Each
term factors via an A-map HE(V)→H(Z,k,g), which on the
chosen subspace is g a for some a:V→Z by (1). The result
therefore belongs to I(V). Conversely, for f∈I(V) the
functional f p_{E(V)} factors through H(V,k,f), using the
map H(1,f) out of HE(V) and the naturality of p. This gives
a natural section and proves the claim. In fact I is
recovered exactly by restriction to these subspaces, so
I↦X_I is an order embedding of lattices as posets.

Precomposition by HE is exact and preserves projectives
by its right adjoint on finite modules. It follows that

    pd D Q_{X_I} ≥ pd I.

By [the local calculation](2027-01-01-104112-projective-dimensions-of-square-zero-ideals-in-the-infinite-radical.md) the supremum on the
right is b+1. On the left this is an upper bound since
each functor is a subfunctor of h_{DA}. The same upper
bound applies to any [X](−,Y) by §2 there. Finally DA is
a finite sum of indecomposable injectives and the construction
[X](−,Y) respects this sum. Thus the supremum is already
achieved as a supremum with one fixed indecomposable
injective target. This proves all the claims.
