# Common factors of the two ideal quotients

Date: 2026-12-16T12:51:49+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. What survives on the omitted objects

Let T,U be a matched pair of deflation- and inflation-closed
subcategories of C in the [costable proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). Use the same
finite extriangulated hypotheses, over a commutative Artinian base.
Consider the two additive categories

    L = C/[T],                    R = C/[U].

They need not be equivalent, even at the level of the bounded
derived categories of their functor categories. They nevertheless
have the same ordered list of factors in the following sense.

Write C_j for the successive ambient categories, B_j for their
chosen hulls in the left presentation of the recursion. Put

    W_j = C_j/[B_j].

**Theorem.** Each of L and R has a descending sequence of full
additive subcategories, starting at the whole category and ending
at zero, with successive ideal quotients W_j in order. The
identifications match the objects by the recursive matching of
omissions. For the image filtrations of original radical powers,
the equivalences of the factors respect degrees up to the differences
of the accumulated displacements of their objects.

Write mod for finitely presented contravariant functors. All factors
after the first have

    gl.dim mod W_j ≤ 2.

If all projective sinks of C are monic, this holds for the first
one too. In this case both Dᵇ(mod L) and Dᵇ(mod R) admit
semiorthogonal decompositions with the same pieces Dᵇ(mod W_j)
in order. The pieces come from the indicated corners and quotients
with fully faithful exact embeddings of the hearts. Each gluing
uses an idempotent ideal projective on both sides.

In general the first derived piece is the full subcategory of
complexes whose cohomology is supported on the first outside
set. Its heart is mod W₀ on both sides. It can fail to be
the derived category of that heart via inflation. All subsequent
pieces are as before. Here and below an empty piece can be omitted.

## 2. The decomposition

Write B for the first hull. In L take the full subcategory
E = B/[T]. Killing it gives C/[B]. On the other side take
E′ = B/[U] in R, with the very same quotient. Inside B we have
I_B ⊆ T and P_B ⊆ U. Hence E is the ideal quotient at the next
input in B⁺ and E′ identifies by τ_B with the quotient at the next
output in B⁺. This proves the assertion by iteration, with no next
piece if the boundary is empty. On Homs the identifications are
the ones of [the shift theorem](2026-12-16-124421-the-actual-ar-equivalence-has-the-predicted-shifts.md). For example if an
object x on the left ultimately matches y on the right by
travelling a total degree d_x, maps from x to x′ change their
degree by d_{x′}−d_x under transport from left to right in that
factor. This follows by reversing the accumulated translations on
the right and using the inherited filtration on each quotient.

Here is a useful general observation. Let A be finite extriangulated
as above with monic projective sinks and H a deflation-closed set.
Then

    gl.dim mod(A/[H]) ≤ 2.                                          (1)

In fact let D be the omitted set and take the ordinary graded
mesh K. The normalized Hom matrix of A/[H] is K_DD(1)⁻¹, by
[the approximation theorem, (5)](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#4-computing-the-actual-filtration).
The inverse series is polynomial so specialization is valid.
The projected AR sink presentations of simples in the quotient
are exact through the middle. At a missing projective term use
the boundary presentation, which remains exact by the same
factorization before taking a weak kernel. A surviving pair
cannot lose its entire middle since that would give a negative
inverse entry. Multiplication of the Hom matrix by K_DD(1)
therefore says precisely that each possible kernel at the
leftmost term has length zero. Here multiply the entry at row
x and column y by √(c_x c_y) to undo the normalization. This
gives the required resolution of every simple. Duality gives
(1) on the other side. The hypotheses for the dual follow from
the equivalent boundary condition of the approximation theorem.
This proves all the dimension bounds since every C_j after
the first satisfies that condition. It also applies to the
first inner corners E,E′ by their descriptions in B⁺.

## 3. Derived gluing

For the first step on the left use restriction

    r : mod L → mod E

and on the right the corresponding restriction for R,E′.
Both are exact. They have both derived adjoints j_!,j_* on the
bounded categories since mod E, mod E′ have finite global dimension.
For example apply ordinary induction to bounded projective
resolutions on E, and dually use injective resolutions for
coinduction. Both derived adjoints are fully faithful by restricting
back. Their images are the left and right orthogonals to the
kernel of r by the adjunction triangles. The kernel consists
precisely of complexes with cohomology supported off the corner.
The standard truncations preserve it and its heart is mod W₀.

Even in this generality, on the left j_* is t-exact and on
the right j_! is t-exact. For the latter observe that every
module over E′ is a contravariant defect of B since U contains
P_B. Inducing such a module to C is exact by
[the wide embedding](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#2-a-wide-subcategory-of-defects).
It still vanishes on U by restriction back to B. Thus it is a
module on R and gives ordinary induction from E′ to R by adjunction.
For the left use the covariant defects, since T contains I_B,
and dualize. In particular each side admits the stated
decomposition with its first supported subcategory, with either
semiorthogonal order available by the two adjoints.

Suppose the original boundary hypothesis holds. Then B is
rejective in C by [the one-sided tests](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md).
It stays rejective after killing T or U. For example a monic
right B-approximation stays monic after killing T, since if a
composite with it factors through T one can lift the final
map from T through the approximation and then cancel the monic.
Approximation itself descends immediately, and the left statement
is dual. Consequently the restrictions of both kinds of
representables to E are representable. Both j_! and j_* are now
t-exact. The ideal [E] in L is projective on both sides. Indeed
each `[E](−,x)` is represented by the source of a monic approximation,
and dually for `[E](x,−)`.

The inclusion of mod W₀ by inflation is fully faithful also on
bounded derived categories. Resolve each inflated representable
by

    0 → [E](−,x) → L(−,x) → W₀(−,x) → 0.

Hom out of the first term into every inflated module is zero.
Thus the inflated projectives compute exactly the same derived
Hom into inflated modules as downstairs, and (1) gives the
conclusion by generation. Its image is the kernel of r by
truncation. This works on the right too. Repeat inside the
corners, using the common ordering from the adjunction triangles.
After the first stage the boundary hypothesis is automatic.
This proves the theorem.

## 4. The two categories need not be derived equivalent

Already take the ordinary module category of 1 → 2 → 3 over a
field. Denote an interval by its endpoints, using a single digit
for a simple. With B the intervals supported on 1,2 the matched
full-boundary choices are

    T = {12,1},               U = {2,12}.

They are the injectives and projectives of B. The ambient
irreducible maps form the two paths

    3 → 23 → 2 → 12 → 1,
            23 → 13 → 12.

This follows by the interval Hom test in
[the abelian proof, §7](2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md#7-some-small-distinctions).
Killing vertices deletes just their incident arrows since
factorization through other vertices lies in the radical squared.
The quotient on {3,23,2,13} is connected. That on {3,23,13,1}
has the isolated 1. A product decomposition of the bounded derived
category partitions the indecomposable projectives into mutually
orthogonal sets. They generate by (1), so the connected side
has no nontrivial decomposition while the other does. The
common pieces here are the quotient on {3,23,13} and one vertex.
They retain no information about the difference of the two gluings.

## 5. What an extra boundary relation can change

We give a small way to see the need for the qualification at the
first derived piece. First a general construction. For a finite
k-linear abelian category M as above and a k-linear right exact
functor H : M → fdVect, add one object r with

    Hom(r,X) = H(X),        Hom(X,r) = 0,        End(r) = k

for X in M. Use the additive category on M and r, with composition
given by H. An object is (X,V) and a morphism has blocks

    [ f   s ]                s : V → H(X′)
    [ 0   h ]

to (X′,V′). This category is idempotent complete: after splitting
the two idempotents on the diagonal, an off-diagonal block in an
idempotent goes only between the 0 and 1 parts and is removed by
a triangular conjugation. Use extensions of the M-parts, realized
by direct sum of ordinary short exact sequences and split vector
space sequences. This is extriangulated, with r both projective
and injective.

For verification, the extension bifunctor is pulled back along
projection to M. To realize a morphism of extensions complete the
two diagonal diagrams first. In the middle off-diagonal block,
the restriction to the initial vector space is prescribed via
the first map of the target exact sequence. On the final vector
space lift along H of the target epimorphism. This is possible
by right exactness. Conversely, given a square on the first
maps, the induced map at the last M-object and vector space is
the usual one. The last off-diagonal block is obtained by applying
H of the last target map to the middle block and descending to
the quotient vector space. For a square on the last maps the
middle block on the initial vector space lands in the kernel
of H of the target epimorphism. Lift it along H of the initial
map by right exactness. This proves both (ET3) axioms. For
(ET4) first put the first realizing pair in the stated direct
sum form by an isomorphism at the middle. Transport the second
pair along this isomorphism at its first end and then put it
in direct sum form by changing its middle. Transport along an
endpoint isomorphism is justified by the already proved lifting
of morphisms of extensions: the lifted middle map is invertible
on both diagonal blocks and hence invertible. Now apply (ET4)
in the two diagonal categories, with zero off-diagonal blocks.
Extension equalities are read on the M-part. The same argument
in reverse proves the dual. This verifies the construction.

Take now M the representations of 1 → 2 ← 3 and
H(X) = coker(X₃ → X₂). This is right exact by the cokernel
description using two evaluation functors. With a = 2, b = 12,
s = 23, c = 13, y = 1 and p = 3 the original arrows are

    a → b → c → p,       a → s → c → y.

The meshes
are a → b ⊕ s → c, s → c → y, b → c → p as checked in
[the two-layer example](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md#5-one-braid-in-type-a₃-and-unbounded-degrees-in-type-a).
The only nonzero values of H are a,b, each k, with the map
a → b giving an isomorphism. Thus adjoining r gives one new
irreducible r → a and makes r → a → s zero.

The same T,U,B as in §4, on the labels 1,2,12, are still
matched. Indeed a sequence whose middle lies in M has both
ends there, so its closure tests are unchanged. The left
quotient L has the line

    r → a → s → c → p

with consecutive composites r → a → s and a → s → c zero.
The latter factors originally through b. The path s → c → p
survives, since the projection to the simple at 3 is nonzero
and cannot factor through either removed interval. These are
all relations: each remaining nonidentity Hom has dimension
at most one by the interval maps and the listed values of H,
and all the surviving arrows and the one longer path are
nonzero. The inner corner is a.

In mod L the simple at s has minimal resolution by representables
with labels r → a → s, because r → a → s is zero and r has
no incoming arrow. Thus Ext² from the simple at s to the simple
at r is k. In the first outside quotient the vertex r is isolated.
Inflation is therefore not fully faithful on bounded derived
categories. On the right r is isolated even before taking the
outside quotient, since a and b were both killed. This example
separates the common hearts from the full derived gluings.

## Canonical implications

The matching of omissions comes with common ordered ideal-quotient
factors. Under the boundary hypothesis these give identical lists
of derived pieces, with different gluings possible already for
ordinary modules. The first supported derived subcategory in the
unrestricted case cannot generally be replaced by the derived
category of its heart.
