# Pencils of quotients and joint injectivity across a wall

Date: 2026-12-16T09:38:48+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work with finite left modules over a finite-dimensional algebra B over
an algebraically closed field. Use a strictly separated torsion pair
(t,f) with separator θ. A negative label U is a nonzero module in f
all of whose proper quotients are in t. A positive label P is a
nonzero module in t all of whose proper submodules are in f. Put
p(X)=|θ[X]|, where [X] is the composition vector. Write |X| for
k-dimension and hom for k-dimension of Hom.

Assume the [equal-class test](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
for sources in t. Thus for 0≠X∈t and [Y]=[X] one has Hom(X,Y)≠0.
This holds in particular in E-finite type and in the minimum model
with t⊆K.

## The two assertions

1. Take a negative U and a positive P with |U|<|P| and hom(U,P)≥2.
   For this assertion also assume the equal-class test with source U.
   Then p(U)>p(P). There are two negative labels V₁,V₂ receiving
   proper embeddings of U, and two positive labels W₁,W₂ receiving
   proper epimorphisms from P, with

       |V_i|<|P|,             [V₁]+[V₂] ≤ [P]+[U],
       p(V₁)+p(V₂) ≤ p(U)−p(P),
       p(P)<p(W_i)<p(U),     [W₁]+[W₂] ≤ [P]−[U],
       p(W₁)+p(W₂) ≤ p(P)+p(U).

   Repetitions are allowed. Also Ext¹(P,U)≠0.

2. Let d⊆t be a functorially finite torsion class and take distinct
   negative labels U_i with U_i[1] simple in the finite-length HRS
   heart H=d^⊥[1]*d. These include the negative labels on upward
   covers of d as in [Claim 90](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md).
   Let P be positive and |U_i|<|P| for all i. In a minimal family
   of maps from the U_i jointly surjecting onto P each type occurs
   at most once. In particular for a single type U the map

       U ⊗ Hom(U,P) → P

   is injective. Its image is proper. This part uses the equal-class
   test only for sources in t.

Both statements have duals under the dual assumptions. In the minimum
model the hypotheses for the first and its dual hold for all sufficiently
long labels. Indeed choose a fixed [stage](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
whose simples belong to K. For the dual proof the relevant kernels of
epimorphisms U→P must be in K. All sufficiently long labels
admit the fixed stage, with all B-maps between them linear over it,
by the defect test in Claim 95. Thus each such kernel is a stage
module and belongs to K by extension closure. The dual equal-class
test at the single label P uses P as target in the original category.
Here the other object is a quotient of the negative label U in the
original category, hence belongs to K as well.

## The pencil calculation

Suppose π,q:X→C are independent maps with π onto and kernel U a
brick. Suppose on a nonempty open subset of the parameter line
the kernel of r=sπ+tq is isomorphic to U, and every nonzero map
U→X is monic. If every r for [s:t]∈ℙ¹ is onto, then

    [C]=m[U]     for some integer m≥0.                            (1)

Indeed Hom(U,r) has generic nullity one. A generator of its kernel
can be chosen as a vector v of homogeneous polynomials of the same
degree m, by maximal independent rows and signed minors. Divide
out the common factor, so the coordinates never vanish simultaneously
on ℙ¹. The equation rv=0 holds identically. Thus v:U→X is monic
at every point. If r is always onto we have a short exact sequence
of families on ℙ¹

    0 → U⊗O(−m) → X⊗O → C⊗O(1) → 0.

Applying Hom from each indecomposable projective and taking degrees
gives (1).

## Intermediate labels

A nonzero map U→P is monic, since otherwise its image would be a
nonzero member of t and hence all of P, impossible by size.
Choose independent a,b:U→P. Put C=P/aU and let π:P→C be the
quotient. Take q equal to the projection onto P/bU followed by
a nonzero map to C from the equal-class test. It is independent
of π because πb≠0 by brickness of U. Also q cannot lift along
π since P is a brick. This proves the assertion on Ext.

At every surjective member r of the pencil the kernel is isomorphic
to U. It has class [U] and receives a nonzero map from U, necessarily
injective. The signs in (1) are impossible. Take a nonsurjective
member r, necessarily nonzero, and put

    K₁=ker r,       K₂=π⁻¹(im r),       Q_i=P/K_i.

Both K_i are nonzero proper submodules of P. Each contains a copy
of U, by equal class at the generic point and the everywhere monic
family v for K₁, and by a for K₂. We have

    [K₁]+[K₂]=[P]+[U],            [Q₁]+[Q₂]=[P]−[U].

Since K_i∈f and Q_i∈t, this gives
p(K₁)+p(K₂)=p(U)−p(P)>0 and p(Q_i)=p(P)+p(K_i)<p(U).

For each K_i let L_i be the inverse image of the t-radical of
K_i/U. Then L_i and K_i/L_i are in f. Choose a shortest nonzero
f-quotient V_i of L_i. It is a negative label and receives a
nonzero map from U since L_i/U∈t. This map is monic. It is proper
as p(V_i)≤p(L_i)≤p(K_i)<p(U). Dually, quotient Q_i by a maximal
proper t-submodule to get W_i. It is a positive label with
p(W_i)≤p(Q_i), and p(W_i)>p(P) since it is a proper quotient of
P. This proves all bounds.

## Repeated types

For any K∈f and independent maps from copies of the U_i to K
(independence for each type), evaluation is monic, with quotient
in d^⊥. Indeed after shifting, the maps give a monomorphism of a
sum of simples into K[1] in H. Taking ordinary cohomology of the
cone proves both assertions. This is the
[lower-wall trace](2026-12-07-001002-relative-simple-traces-in-a-tilted-heart-and-a-limit-on-propagation.md).

In a minimal family generating P the maps are independent for each
type. If U occurs twice, let L be the image of the other summands,
including any remaining copies of U. Every proper subfamily has
proper image in P and hence maps into a member of f. In particular
L is the direct sum of the remaining terms. Write X=P/L. The two
chosen maps give copies A,B' of U in X which sum to X, with each
copy proper. Thus |U|<|X|. For every proper submodule Y⊂X the
inverse image in P belongs to f. Apply the lower-wall trace to
L inside that inverse image. This proves Y∈d^⊥.

Consequently every nonzero map U→X is monic, by applying simplicity
of U[1] to the shifted map to its proper image. Moreover every
submodule of X of class [U] is isomorphic to U. Indeed it shifts
into H with the class of a simple, using the identification of
Grothendieck groups for a bounded heart. Put C=X/A, a nonzero
quotient of P in t and a proper quotient of U via B'. Take π:X→C
the projection and q:X→X/B'→C nonzero by equal class. They are
independent because A+B'=X. The generic member of the
pencil is onto and its kernel is isomorphic to U.

The polynomial family v from the pencil calculation embeds U into
ker r at every point. Even without surjectivity everywhere it gives
the inequality [C]≥m[U]. To see this, apply each indecomposable
projective Hom and take the determinant of the generically invertible
map from the quotient by v to C⊗O(1). The determinant has
nonnegative degree. Since q does not kill A, the family v cannot
be constant. Thus m≥1, contradicting that C is a proper quotient
of U. This excludes the repeated type. For one type no single map
can surject by size, so the whole image is proper and the trace
argument gives injectivity.
