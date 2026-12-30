# Faithful products on Hochschild-rigid non-normed algebras

Date: 2026-11-01T14:26:51+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent arguments, not independently
audited or owner-checked. No novelty claim. No computational certificate is
claimed or needed for these symbolic constructions.

## 1. The combined obstruction

**Theorem 1.1.** Over every algebraically closed field k there is a
finite-dimensional basic directed algebra A with all of the following:

- A has no normed multiplicative basis;
- HH²(A,A)=0, hence every one-parameter formal associative deformation of A
  is trivial;
- mod A has a k-bilinear biexact symmetric semigroupal product with
  S_i⊙S_j≅δ_ij S_i and semisimple S_i⊙M;
- its corner diagonals are injective, equivalently P embeds in P⊙P for
  a basic projective generator, and products of faithful objects are faithful;
- rad(A)^6=0 and global dimension is at most five.

There is a normed companion with the same corner dimensions, the same
corner coalgebras in the displayed coordinates, and the same HH² vanishing.
No equivalence of their module categories or full Hochschild complexes is
asserted.

Thus faithfulness together with infinitesimal or formal rigidity of the
underlying algebra is insufficient. In particular, asking that every
compatible deformation of the algebra and its diagonal have trivial
underlying algebra deformation is insufficient. This does not settle the
stronger test of rigidity of the whole pair: §8 gives a nontrivial deformation
of the diagonal on this fixed algebra.

## 2. Adding an untwisted composition channel

Let P be a finite poset and c a k×-valued normalized simplicial 2-cocycle.
Define A=A(P,c) with primitive identities e_x and, for every x<y, a
basis b_xy,a_xy of its two-dimensional corner. Radical products are

    b_xy b_yz=b_xz,       a_xy a_yz=c_xyz a_xz,
    b_xy a_yz=a_xy b_yz=0.                              (2.1)

Identities act by endpoints; noncomposable products vanish. Associativity
is precisely the cocycle equation for c. The radical is the span of all
b and a vectors, and the algebra is directed. It is the fiber product
of the ordinary and twisted incidence algebras over their common
semisimple quotient, with radicals annihilating each other.

Define cornerwise

    Δ(e_x)=e_x⊗e_x,
    Δ(b_xy)=b_xy⊗b_xy,
    Δ(a_xy)=b_xy⊗a_xy+a_xy⊗b_xy.                         (2.2)

These maps are coassociative, cocommutative and injective. For example
both iterated diagonals of a have the three terms with one a and two b
factors. A counit on an off-diagonal corner sends b to 1 and a to 0.
Multiplicativity follows directly from (2.1): the product of two primitive
diagonals is

    c_xyz(b_xz⊗a_xz+a_xz⊗b_xz),

and every mixed-channel product is zero. Radical compatibility is automatic.
The vertexwise tensor construction therefore gives the stated product on
mod A. Its off-diagonal coefficient algebra is the dual-number algebra,
with dual basis u,v and products u²=u, uv=v, v²=0.
The faithful-object conclusions follow from Lemma 2.1 of the
[faithful-square note](2026-11-01-140221-faithful-tensor-squares-for-distributive-algebras.md).

More generally, one can replace the second channel by the whole radical
of any directed algebra supported on P: add one b_xy for every strict
comparable pair, let the b's compose as above and annihilate the other
radical, and use Δ(r)=b_xy⊗r+r⊗b_xy on that corner. The same calculation
gives a faithful diagonal regardless of the original radical composition.
This observation alone does not prove non-normedness of the enlargement.
In particular the finite-character construction of Claim 87 shows that
some fiber products of twists are normed. The separate argument below is
therefore essential.

## 3. Two-channel tensors and their intrinsic lines

Consider a bilinear map μ:X×Y→Z with each space two-dimensional, having
bases in which μ(x_r,y_s)=δ_rs z_r. Nonzero scalar factors on the two
nonzero products do not change the discussion. Its two input lines in X,
two input lines in Y and two output lines in Z are intrinsic to μ, as
an unordered matched pair of channels.

To see this without any uniqueness theorem about tensor decompositions,
contract μ with a covector of Z. The resulting 2×2 matrix pencil is
diag(s,t). Its determinant has two distinct projective zeros. The two
rank-one matrices at those zeros factor into pairs of covectors of X,Y.
Their kernels, and the dual output coordinates, recover the claimed lines.
This construction is invariant under changes in all three bases.

The same argument works for a first-order deformation over
R=k[ε]/(ε²). The determinant pencil reduces to a nonzero multiple of st.
Its two simple projective roots lift uniquely over R: in a chart, solve
z+ε f(z)=0 at a simple root by substituting z=z_0+ε z_1.
At each lifted root, a unit matrix entry and zero determinant factor the
matrix as a rank-one outer product. The two pairs of covectors remain
bases, since their reductions are bases. Hence every first-order
deformation of this tensor has unique lifted channel lines and is again
a two-channel tensor in suitable R-bases. This argument works in
characteristic two as well; it divides by a nonzero derivative at a simple
root, not by the integer two.

There is also a descent fact for multiplicative tables. If μ is written
in bases for which every product is zero or one output basis vector,
then its output-contracted matrix has entries in {0,s,t}. Its determinant
is the difference of two monomials in {0,s²,st,t²}. Whenever that determinant
has two distinct projective roots, both roots lie in the prime field F.
Indeed the possible nondegenerate forms factor using only s, t, s−t,
and s+t. In characteristic two, the form s²−t² has a repeated root and
is excluded by the distinct-root hypothesis. The corresponding rank-one
matrices factor over F. Thus all six intrinsic lines are defined over F
in such coordinates.

## 4. Associativity glues the channel lines

Take a strict four-chain 0<1<2<3, and abbreviate the six corners by
X=H_01, Y=H_12, Z=H_23, U=H_02, V=H_13, W=H_03.
Suppose its four composition tensors are two-channel tensors and satisfy
associativity. Work either over k or over R=k[ε]/(ε²) with their original
two-channel special fibers.

Choose z_0 such that multiplication by z_0 gives isomorphisms Y→V and
U→W. Such a choice exists over k by avoiding finitely many lines, and
lifts to R. Associativity identifies X×Y→U with X×V→W through these
isomorphisms, acting as the identity on X. Thus their two X-lines agree.
Choose channel generators x_i, and write

    μ_XY(x_i,y)=α_i(y)u_i,
    μ_XV(x_i,v)=γ_i(v)w_i,          i=0,1,

where the α_i and γ_i are dual bases and the u_i,w_i are bases.
Associativity gives

    α_i(y) μ_UZ(u_i,z)=γ_i(μ_YZ(y,z))w_i.

Taking y with α_i(y)=1 shows that μ_UZ(u_i,z)=β_i(z)w_i. Hence

    γ_i(μ_YZ(y,z))=α_i(y)β_i(z).

The β_i form a basis of Z*, since the special-fiber tensor is nondegenerate.
This identifies the channel lines of the other two triangles with the same
lines in all shared corners. Thus all four triangles agree.

Assume now that every edge of the order complex of P has a nonempty
connected link. Triangles containing an edge correspond to vertices of
its link, and adjacent link vertices give a four-chain containing that
edge. The preceding argument makes the intrinsic lines independent of
which triangle is used to define them. For a deformation of A(P,c), the
two lines in each corner can be labelled by their reductions b and a.
This avoids any discrete interchange of channels during a first-order
deformation.

**Proposition 4.1.** Under this link condition,

    HH²(A(P,c),A(P,c)) ≅ H²(|P|;k) ⊕ H²(|P|;k).          (4.1)

**Proof.** The separable identity algebra S=⊕ke_x permits the normalized
relative Hochschild complex to compute ordinary HH². Its 2-cocycles are
exactly first-order associative products fixing S and the corner spaces,
modulo changes of coordinates equal to the identity modulo ε. No diagonal
corner can acquire a radical part, since it has dimension one; all other
corners remain directed.

For any such product, §3 and the link argument give intrinsic lifted lines
on every corner. A change of basis equal to the identity modulo ε aligns
them with the original b and a lines. All mixed-channel products are then
zero and the two same-channel products have coefficients

    1+ε f_xyz,       c_xyz(1+ε g_xyz).

Associativity says precisely that f and g are additive simplicial
2-cocycles. A coordinate change between two aligned products preserves
all their intrinsic labelled lines. It is therefore a scalar change
1+ε h_xy on each channel, which changes f or g by a simplicial
coboundary. Conversely those scalar changes give exactly these equivalences.
Every pair of cocycles defines an associative first-order product. All
operations at order ε are linear, giving (4.1). □

The calculation concerns degree two. It is not an assertion that all
Hochschild cochains of the fiber product split into two incidence complexes.

## 5. Ensuring the link condition without changing homology

For any finite poset Q put P=Q×{0<1<2}. Projection to Q is a homotopy
equivalence of order complexes: the section q↦(q,0) has composite
pointwise below the identity, giving the usual order homotopy.

Every edge u<v in |P| has link

    |P_<u| * |(u,v)| * |P_>v|,                          (5.1)

omitting empty factors. If at least two factors are nonempty, this join
is connected. If only the middle factor is nonempty, u is minimal and
v maximal, so u=(p,0), v=(q,2). Every element (r,j) of the open interval
is connected by comparability to (r,1), and (p,1) is comparable with all
such middle-layer vertices. The interval is nonempty and connected.

If only the lower factor is nonempty, v is maximal and u<v is a cover.
A cover in the product changes one coordinate by a cover. Thus the layer
of u is 1 or 2. Every (r,j)<u is connected to (r,0), and the latter
vertices have the common upper vertex (p,0), where u=(p,i). This lies
strictly below u, so the lower factor is connected. The upper-only case
is dual, using layer 2. All three factors cannot be empty: minimal u and
maximal v have layers 0 and 2 and admit (p,1) between them. This proves
the required nonempty connected links for every edge.

## 6. The torsion example and exclusion of a normed basis

Let F be the prime field of k. Choose a prime ℓ different from char k
such that F× has no element of order ℓ. In characteristic zero any odd
prime works; in characteristic p choose ℓ not dividing p(p−1).
There is a finite three-dimensional simplicial complex K with

    H_1(K;Z)=0,       H_2(K;Z)=Z/ℓ,
    all other reduced integral homology zero.

Use the explicit suspension of a Moore complex from §6 of the
[Hochschild obstruction note](2026-11-01-100928-canonical-composition-lines-and-Hochschild-recognition.md).
For completeness, before suspension the complex has vertices a_i
(i modulo 3ℓ), b_j (j modulo 3), and v, and triangles

    {a_i,a_(i+1),b_(i+1)},
    {a_i,b_i,b_(i+1)},
    {v,a_i,a_(i+1)}.

The first two families triangulate the mapping cylinder of the degree-ℓ
map between the two polygonal circles; the last cones off its source.
Its reduced homology is Z/ℓ in degree one. Suspension gives K and the
claimed homology by the two-cone Mayer–Vietoris sequence.

Let Q be its nonempty-face poset and P=Q×{0<1<2}. Barycentric subdivision
and §5 preserve the homology. The universal coefficient theorem gives

    H²(|P|;k)=0,
    H²(|P|;F×)=0,
    H²(|P|;k×)≅μ_ℓ(k)≠0.                              (6.1)

For the second equality H_1=0 removes the Ext term and there is no
homomorphism Z/ℓ→F×. For the last, k is algebraically closed and ℓ is
invertible in k. Choose a cocycle c representing a nonzero class and
form A(P,c). Proposition 4.1 gives HH²(A,A)=0.

Suppose A had a normed basis. Its primitive idempotents define an algebra
model over F with zero-or-one structure constants. After labelling and
aligning these primitive idempotents over k, every strict corner has
dimension two and every triple has the two-channel tensor of §3.
The descent calculation there shows that its intrinsic pair of lines is
defined over F. Every edge lies in a triangle, so this applies to all
corners. The lines are the original b and a lines, since those are the
intrinsic lines of the displayed multiplication.

Choose an F-vector on the line corresponding to b and one on the line
corresponding to a in every corner. This does not require a canonical
labelling over F: each of the two individual lines is already F-rational,
and the given k-isomorphism identifies which is which. Products within
each channel are nonzero F-multiples of the corresponding vector, and
mixed products vanish. Thus the scalar class of the a channel lies in
the image of H²(|P|;F×). By (6.1) that image is zero, contradicting [c]≠0.
This proves non-normedness. Vertex permutations do not affect the argument:
they transport the poset and a nonzero cohomology class isomorphically.

The cocycle c=1 instead gives a normed companion directly from (2.1).
It also has HH²=0 and the same formulas (2.2) for its corner coalgebras.
The longest strict chain in Q has three edges, and that in P has five.
Consequently J^6=0. In a minimal projective resolution of a simple, each
successive nonzero syzygy moves strictly upward in P, so its length is at
most five. Thus global dimension is at most five.

HH²=0 implies formal rigidity by the usual recursive argument: the first
nonzero coefficient of a formal associative deformation is a Hochschild
2-cocycle; remove it by a coordinate change when it is a coboundary, then
repeat. The coordinate changes converge in the parameter-adic topology.
This proof works in every characteristic and does not divide by factorials.

## 7. What rigidity does hold for a normed diagonal

A useful positive comparison has unrestricted algebraic scope. Let (B,Δ)
be obtained from a normed basis, and let R be a commutative local Artinian
k-algebra with residue k. A free R-deformation of its multiplication and
corner diagonals, fixing the primitive identities and satisfying the same
coassociativity, cocommutativity and multiplicativity equations, is
isomorphic as a pair to the constant deformation.

Indeed, the dual coefficient algebras specialize to products of k. Adjoin
units if necessary. Idempotents lift uniquely through a nilpotent ideal
in a commutative ring. Their factors are finite free R-modules of rank one,
hence copies of R. Removing the extra unitization factor gives products
of R, so the coalgebras have group-like bases lifting the old ones.
A group-like element in a direct sum of rank-one group-like coalgebras
over local R has coefficients that are pairwise orthogonal idempotents.
They are 0 or 1, so it is zero or one basis vector. Multiplicativity then
forces exactly the original zero-or-one product table, since reduction
already fixes which case occurs. The lifted bases give the desired
isomorphism. This does not assert uniqueness of that isomorphism.

This establishes formal rigidity of the diagonal pair, rather than
rigidity of the underlying algebra, which a normed algebra need not have.
The same proof applies to compatible formal deformations by inverse limits.

## 8. The counterexample's diagonal still has a deformation

Choose a cover x<y in P. Change only its formula to

    Δ_t(a_xy)=b_xy⊗a_xy+a_xy⊗b_xy+t a_xy⊗a_xy,             (8.1)

and leave Δ_t(b_xy)=b_xy⊗b_xy and all other formulas unchanged.
This is a coassociative cocommutative free deformation: its dual corner
algebra has unit u and relation v²=t v. Multiplicativity persists. The
chosen cover cannot be the output of a product of two radical corners.
If it is an input, the extra term in (8.1) multiplies to zero against
every primitive diagonal term on the neighboring corner, by the mixed
zero products in (2.1). Two copies of this same cover cannot be composable.
Products involving identities are unchanged.

The deformation is not induced by an algebra automorphism equal to the
identity modulo t, even to first order. Such an automorphism preserves
the intrinsic labelled channel lines in every corner, by §§3–4, and
therefore rescales b_xy and a_xy separately. Transport by such rescalings
cannot introduce an a_xy⊗a_xy term in the diagonal of a_xy. Every edge
lies in a triangle, so the intrinsic-line argument applies also to covers.

Thus the example refutes an underlying-algebra rigidity criterion but does
not refute a possible criterion requiring rigidity of the entire auxiliary
structure. Whether every nonreduced faithful product must have such a
nontrivial compatible deformation remains open here. No universal statement
is inferred from the explicit cover deformation.

## 9. Literature and provenance

The incidence-cohomology and torsion mechanisms are retained from Claim 84,
whose evidence gives the precise Gerstenhaber–Schack and topological
comparisons. The fiber-product interpretation and finite-character caution
are retained from Claim 87. They explain why adjoining an untwisted channel
alone is not a proof of non-normedness.

The determinant-pencil method for 2×2×2 tensors is classical. Vin de Silva
and Lek-Heng Lim, *Tensor rank and the ill-posedness of the best low-rank
approximation problem*, arXiv:math/0607647v2, give the pencil discriminant
and factorization argument in local source
`references/items/arxiv/math-0607647v2/source/dSL18c.tex`, lines 2441–2500
and 2568–2600; identity is at lines 62–70. Their displayed discussion is
primarily over the reals. The all-characteristic first-order argument and
the zero-or-one descent calculation used here were supplied in §3, not
attributed to an unchecked extension of their statement.

Yuming Liu, Lleonard Rubio y Degrassi and Can Wen, *On the first Hochschild
cohomology of finite dimensional quiver algebras under gluing idempotents*,
arXiv:2211.05435v3, study radical embeddings and gluing. Local source
`references/items/arxiv/2211.05435v3/source/HH-cohomology-20260516.tex`,
lines 122–140, 154–157 and 175–201, identifies the work and states its
first-cohomology comparisons. The current version concerns HH¹, with
specified hypotheses, not the HH² formula (4.1). Older search results
include higher-degree statements for radical-square-zero cases; those are
not being applied to this algebra. Section 4 provides a separate proof.

The formal-rigidity implication from HH²=0 and idempotent lifting are
classical; their needed arguments are included. No exhaustive priority audit
or novelty claim is made. No QPA computation or independent proof audit
was performed.

## Canonical implications

- Record that HH²-rigidity and faithful auxiliary tensor products can
  coexist with non-normedness over every algebraically closed field.
- Preserve the first-extension trace test: ordinary HH² vanishing does
  not replace its additional multiplication on Ext¹.
- Keep rigidity of the whole diagonal pair distinct from rigidity after
  forgetting the diagonal; only the latter candidate is refuted here.
- Keep the full intrinsic-characterization program active and unresolved.
