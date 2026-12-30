# What gluing a node does to the category at a point

Date: 2026-12-20T16:45:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be a finite-dimensional bound quiver algebra over a field k
with a source c and a distinct sink b. Assume c has outgoing arrows
and b has incoming arrows. Identify them to a vertex v, keep the
old relations and kill all paths of length two through v. Call
the new algebra A. We allow an arrow c→b, which becomes a loop.
We use representations with arrows acting forward.

This is the inverse of Martínez-Villa's node splitting. See
[Kinser–Lőrincz](https://arxiv.org/abs/1810.10997v4),
node_splitting-20210526.tex lines 611–626, and the internal
[module and morphism calculation](../../brick-conjectures/notes/2026-09-11-192349-node-splitting-and-simple-configuration-coordinates.md#splitting-modules-and-morphisms)
for a different application over ℂ in finite type. We give the
needed elementary comparison below.

Write L:mod B→mod A for gluing by direct sum at v. A profile g
in the closed convex hull of the boundary of B gives h at A
by gluing. It has the same normalization since |LX|=|X|.
Set D=D_g, the quotient of coherent B-tests by g-null tests.
Let P and Q in D be evaluation at c and b respectively.

**Theorem.** The category D_h is determined by D and its two
objects P,Q as follows. Take objects X of D with a finite tensor

    δ_X = Σ_i a_i⊗b_i ∈ Hom_D(Q,X) ⊗_k Hom_D(X,P)

satisfying

    Σ_{i,j} a_i ⊗ (b_i a_j) ⊗ b_j = 0.                               (1)

A map u:X→Y in D is a morphism if

    Σ_i (u a_i)⊗b_i = Σ_j a'_j⊗(b'_j u),                              (2)

where the primed maps give δ_Y. The category is abelian with
exact faithful forgetful functor to D, and sizes are read in D.
The zero tensors give a full exact section. Between two objects
of that section one has naturally

    Ext¹_{D_h}(X,Y) ≅ Ext¹_D(X,Y)
                         ⊕ Hom_D(Q,Y) ⊗_k Hom_D(X,P).               (3)

In particular the additional extensions involve a tensor over
the ground field even if the endomorphism rings in D are much
larger fields. For a simple S in D the identity of its endomorphism
ring and (3) are compatible with both actions on extensions.

## 1. The two module categories

Let R(Z) at v be the sum of the incoming arrow images of an
A-module Z. The outgoing arrows kill it. Separating Z uses
Z_v/R(Z) at c and R(Z) at b, keeping the other spaces. Write
S for this functor, whose spaces are coherent. On the B side
let C be the subcategory with the incoming images spanning at b,
equivalently without a summand the projective simple at b.
Then SL is naturally the identity on C and LSZ≅Z by choosing
a complement. For M,N in C we have

    Hom_A(LM,LN) = Hom_B(M,N) ⊕ Hom_k(M_c,N_b).                      (4)

Indeed a map at v preserves R, its diagonal blocks are the
B-map, and the remaining block is arbitrary. The last summands
constitute a square-zero ideal under composition. This gives
the bijection on indecomposables between C and mod A since
the endomorphism kernel is square zero and the diagonal maps
lift. On all B-modules, even with the deleted summand, the
diagonal and extra maps still exist and satisfy the same
composition rules.

Separation gives an additive stable equivalence. The extra maps
in (4) factor through projectives: a vector in R(N) is the
image of an incoming path of positive length in a projective
cover and the path is killed by outgoing arrows at v. Thus a
map supported from the top at v into R(N) lifts through that
cover on a sum of copies of the simple at v. The B-projectives
other than the deleted simple glue to the A-projectives by
the path bases. A map from C to the deleted projective simple
is zero since any nonzero map onto it splits. This proves the
assertion by (4). Thus [boundary transport](./2026-12-20-164049-boundary-transport-through-additive-quotients.md)
identifies the two boundaries with translation and preserves
mass. The maps on points are given by S and L, since their
coherent spaces give continuous formulas and the deleted
summand has negligible density. In particular h[G]=g[G∘L].
Precomposition by S is an exact section on the test quotients.

## 2. Tensors on tests

For a coherent A-test G let H=G∘L. On the extra maps in (4)
we have a linear action

    ε:M_c→N_b    ↦    G(ε):H(M)→H(N)

natural in the two B-module variables. Here ε denotes the map
with zero diagonal. Since all spaces are finite, this is the
same as a natural transformation

    Q(N)⊗H(M) → H(N)⊗P(M)

where P,Q for the moment denote the actual vertex tests. These
transformations are exactly the tensors

    Σ a_i⊗b_i ∈ Hom(Q,H)⊗_k Hom(H,P)

in coherent B-tests. Indeed Q is representable by the projective
at b, so use Yoneda first in N and then a basis of the finite
value of H at that projective. The action on ε is
Σ a_i(N) ε b_i(M). Composition of two extra maps is zero,
which gives (1). Explicitly evaluate on three independent
modules and arbitrary two intervening matrices. Their elementary
entries test every coefficient of the threefold tensor after
evaluation. Evaluation on all modules separates morphisms
and hence also their algebraic tensors in independent variables.
Naturality of a morphism of A-tests gives (2).

Pass to D on every factor. The construction is exact. To see
the abelian assertion intrinsically, take a tensor expression
of minimal length, so both lists are linearly independent.
Then (1) says b_i a_j=0 for all i,j. A subobject W⊂X is
preserved precisely when

    Σ_i (π a_i) ⊗ (b_i|W)=0,            π:X→X/W.                      (5)

In that case δ restricts to W and descends to X/W, uniquely.
This follows from left exactness of the Hom functors and
exactness of tensor over k. For example the restriction with
second leg b_i|W belongs to Hom(Q,W)⊗Hom(W,P), and (1) follows
by restriction and the monomorphism on the first leg. Dually
for the quotient. Equation (2) implies (5) for kernels and
images of morphisms. Thus kernels and cokernels are computed
in D and coimage maps isomorphically to image. This proves the
assertion. The zero-action section comes from S by §1, since
it kills the extra maps on C. The possible defect supported at
the deleted simple does not affect this assertion. Indeed in
each Hom space of tests divide out the transformations zero
on C. The resulting spaces are separated by evaluations on C,
so their tensor products are separated by independent such
evaluations. Any transformation zero on C has image supported
at the deleted simple, hence vanishes in D. Thus the tensor
of the section becomes zero in D.

The forgetful evaluation of the comparison D_h→the tensor
category is faithful since the sizes are exactly those of H,
by §1. We show it realizes all subobjects and then all objects.

## 3. Lifting invariant subobjects

Let W⊂H in D be a subobject satisfying (5). Lift it to a
subobject W₀ of the coherent test H before quotienting, using
the usual lifting of subobjects in a Serre quotient. Take a
minimal tensor expression for the original test G. Change the
basis of its first list and dually of the second so that
πa₁,…,πa_s are independent in D and πa_i=0 there for i>s.
Then b_i|W=0 in D for i≤s. In the original functor category
replace W₀ by

    (W₀ ∩ ⋂_{i≤s} ker b_i) + Σ_{i>s} im a_i.

It has the same image W in D. It satisfies (5) already before
quotienting, since every b_i a_j=0. Call it W₁. Thus W₁ is
invariant under the action on all extra maps.

Restricted to C it is a subfunctor of G on glued modules by (4),
and hence determines a subfunctor of G on all A-modules. This
is coherent. In detail W₁ has finite generators by Yoneda.
Generators at the deleted projective simple may be replaced
on C by finitely many generators using a left almost split
map out of that simple, since all maps from it to C are
nonsections. Equivalently use the fixed incoming arrows to
generate the vertex space at b on C. We can choose the other
terms of these generators in C, discarding any summands of
the deleted simple in an almost split target by irreducibility.
The finitely many elements at glued modules now generate the
subfunctor in G by (4), so it is the image of a map from a
finite sum of representables to a coherent functor. Its
restriction back to B agrees with W₁ on C. The intersection
with W₁ differs from each only by functors supported at the
deleted simple, hence gives exactly W after quotienting.

Thus all subobjects are attained. Applying this to graphs
proves fullness, since projection of a lifted graph to its
domain becomes invertible by faithfulness and exactness.

## 4. Realizing all extensions

For zero-action ends X,Y, a tensor on a middle object compatible
with the two extension maps is exactly a tensor in
Hom(Q,Y)⊗Hom(X,P) transported by inclusion and projection.
Indeed the two conditions require the first factor to land
in Y and the second to kill Y. Equation (1) then holds
automatically. This proves (3) in the tensor category, including
Baer addition by pushout and pullback.

The original vertex test at v gives the split underlying
extension of P by Q with tensor 1_Q⊗1_P in these coordinates:
its value on LM is M_b⊕M_c and the extra block is ε itself.
The extension maps come from the incoming image and quotient.
Therefore every pure tensor in (3) is obtained by pushing
and pulling that extension along maps of zero-action objects.
The other summand comes from the exact section. By fullness
and exactness all these operations lift to D_h.

Finally for any minimal expression of δ_X, the subobject
⋂ ker b_i contains Σ im a_i and both it and the quotient
carry zero action, by (1). Every object is therefore an
extension of the preceding kind. This proves essential
surjectivity and the theorem.
