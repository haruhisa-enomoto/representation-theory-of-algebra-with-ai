# Two moved pairs in a quasi-hereditary algebra

Date: 2026-12-12T22:29:56+09:00
Agent: Codex
Status: proved/agent, no independent audit or owner check.

Let A be a finite-dimensional split basic algebra over any field. Use
path order A(i,j)=eᵢAeⱼ and Cᵢⱼ=dim A(i,j). A heredity order lists
vertices in deletion order. At each deletion the pivot b has scalar
corner, all the multiplication maps through it are injective, and we
take the quotient by its ideal. Suppose the permutation g of the
labels consists of at most two transpositions and any number of fixed
points. Assume that

- C commutes with g, and
- there is a complete heredity order whose translate by g is also a
  complete heredity order of the same algebra.

Then det C on the space spanned by orbit sums is +1. This applies in
particular to any linear or semilinear symmetry of a split basic
quasi-hereditary algebra with this label action. It also applies if
the two orders hold at a common point of a family with the numerical
symmetry, irrespective of isomorphisms at that point.

The proof uses the first two pivots of the
[orbit calculation](2026-11-20-041439-one-complementary-orbit-and-interleaved-heredity-vertices.md).
The [ordinary commutation argument](2026-12-03-064239-commuting-a-fixed-heredity-vertex-past-two-exchanged-pairs.md)
handled a restriction on the crossed spaces. Here we change the
order of the projections in the homotopy category. Keeping the higher
homology in that comparison removes the restriction.

## The first two moved pivots

All determinants on eigenspaces are taken over ℚ. The full determinant
is one by the unit pivots. It suffices to prove positivity on the
minus space, where the determinant is an integral unit since g preserves
the integral lattice and C is unimodular and commutes with g.

A common first fixed pivot can be deleted. It changes no difference
block, by the rank-one formula for its Schur complement, and the quotient
dimensions still commute with g. At the first moved pivot a the other
order starts with its mate a′. Both have scalar corner. The dimensions
between them are equal, hence both zero by injectivity through a and
the scalar corner at a′. This proves the result if there is just one
moved pair.

Any fixed vertex c immediately after a and after a′ can be moved to
the beginning of both orders. Indeed, after deleting a one of the two
directions between a′ and c is zero, by heredity of c and the scalar
corner at a′. These two spaces were unchanged by deleting a, so the
same direction also vanishes between a and c. Suppose c has no maps
to either, taking the opposite algebra for the other case. Its row
and its scalar corner are unchanged by either deletion. Products
through c on row a are injective upstairs by the order starting a′,c,
since none of the spaces in that test change on deleting a′. Products
through c on any row are now injective. In fact, reduce a relation
modulo the ideal of a. Its incoming legs lie in the subspace through a,
and injectivity follows on this subspace by first multiplying through
c on row a and then through a. Moreover the intersection of the two
ideals is exactly the span of products through a and then c, by this
same reduction. Thus a is hereditary modulo c. Its incoming legs are
unchanged and precisely the tensors with outgoing leg through c are lost
from its products. The same holds for a′. Both swaps leave the subsequent
quotients unchanged.

Commute out and delete all such c. If the first two moved pivots are
mates, eliminate them in order. Their block is the identity, the new
table still commutes with g and the one-pair conclusion applies. We
may therefore suppose that the two orders begin a,y and a′,y′, with
g exchanging both pairs.

Write u,v,w,x for the dimensions from a to y, from a′ to y, from y to a,
and from y to a′, respectively. The spaces between a′ and y do not
change on deleting a. Thus vx=0, since y is then hereditary. The
y-diagonal is 1+wu, and the common dimension between y and y′ has
the form r+wv+xu for an integer r. The minus block in the difference
basis has rows (1,u−v) and (w−x,1+wu−r−wv−xu). Its determinant is
1−r. If the sign is negative, r=2.

Work henceforth with r=2. In the quotient by a alone, the dimensions
from y′ to y and from y to y′ are r+wv and r+xu. After both a and y
the surviving moved block on a′,y′ is

    [ 1     U          ]
    [ W     1−r²+UW    ],         U=u−vr,  W=w−xr.             (1)

This is the successive Schur complement, using vx=0. The translated
order gives the identical block on a,y. Neither surviving moved vertex
can be next. The products through a′ would need UW dimensions in a
radical of dimension UW−r². If y′ has scalar corner, UW=r²>0 would
give radical products through y′ in the scalar a′-corner. We show that
no string of intervening fixed pivots can ever change (1).

## Computing projections in two orders

In the bounded homotopy category of finite projectives use the objects
representing the vertices with morphisms A(i,j), for example the
right projectives eᵢA. Use homological indexing and the complexes of
maps, with tensor products over the ground field. If an object b is
exceptional, meaning that the identity spans the homology of its
endomorphism complex in degree zero with no other homology, replace
each remaining object j by

    L_b j = Cone(Hom(b,j) ⊗ b → j).

This is the evaluation map. The new objects have acyclic maps from b.
For the maps between new objects one obtains, up to quasi-isomorphism,

    Hom(L_b i,L_b j)
        ≃ Cone(Hom(i,b) ⊗ Hom(b,j) → Hom(i,j)).                 (2)

Indeed one can drop L_b from the first argument since the second is
right orthogonal to b. These cones use the convention that the source
is shifted up one homological degree. In particular they preserve
vanishing in negative homological degrees. A heredity order gives
successive exceptional projections whose morphisms have homology only
in degree zero and whose degree-zero category is the ordinary quotient.
This follows by (2), injectivity and the quotient description of the
map from old morphisms to new ones.

For any sequence of such projections the final objects, with the maps
from the originals, depend up to isomorphism only on the set eliminated,
provided that each projection was exceptional at its step. Indeed they
are right orthogonal to the original objects in that set, and the cone
of each original-to-final map belongs to the thick subcategory generated
by the set. Both facts follow inductively from the evaluation triangles.
These two properties give uniqueness by applying Hom into the orthogonal
subcategory. Thus whenever we can perform the projections in another
order, the final morphism homologies are known from the given order.

## Moving a whole string of fixed vertices

Let F be the common list of fixed vertices already treated after the
first two moved pivots, initially empty. Inductively these vertices can
be projected out first, in their listed order, by exceptional projections,
leaving all four moved objects with their original mutual morphisms
up to quasi-isomorphism. In particular we may still perform a,y or
a′,y′ next. By uniqueness the results agree with the given orders up
through F. Thus the surviving moved block is (1), so another fixed
vertex c is required.

After F alone put Hᵢ=Hom(i,c) on the four moved objects, referring
throughout to the projected objects. Write a₀=a, a₁=a′, y₀=y, y₁=y′,
and put j=1−i for i in {0,1}. The following computations concern both
orders. After projecting out aᵢ and yᵢ the dimensions between c and aⱼ
are the same for i=0,1, by ordinary pivot elimination in the two
numerically translated orders. The corner at aⱼ is scalar. Hence
heredity of c forces a common zero direction. We treat vanishing from
aⱼ to c. For the opposite direction one can run the entire argument
with the map complexes into the moved objects, reversing the factors
in (2) and exchanging u with w and v with x.

Let Tᵢ=Cone(H_{aᵢ}^{⊕w} → H_{yᵢ}), the complex from yᵢ to c after
removing aᵢ. All complexes are bounded with homology in nonnegative
degrees. After also removing yᵢ, the complex from aⱼ to c is acyclic,
so (2) gives

    Tᵢ^{⊕v} ≃ H_{aⱼ}.                                          (3)

The complex from yⱼ to c after just aᵢ is the cone on a map
H_{aᵢ}^{⊕x} → H_{yⱼ}. Its source is acyclic by (3) and vx=0. After
both projections the complex from yⱼ to c therefore fits in a triangle

    Tᵢ^{⊕(r+wv)} → H_{yⱼ} → Zᵢ → Tᵢ^{⊕(r+wv)}[1],                (4)

where Zᵢ has homology only in degree zero, since the two orders are
genuine through F. The computation uses (2) with the known dimensions
of the moved spaces, which have homology only in degree zero.

For every n≥0 let tᵢ be the dimension of the n-th homology of Tᵢ.
The vanishing of H_{n+1}(Zᵢ) and the defining triangle of Tⱼ give

    (r+wv)tᵢ ≤ dim Hₙ(H_{yⱼ}) ≤ tⱼ + wv tᵢ.

For the upper bound use (3) for H_{aⱼ}. Thus 2tᵢ≤tⱼ in both directions.
All these numbers vanish. By (3) and the definitions all four Hᵢ
are acyclic.

Consequently c after F alone has no maps in one direction to the
whole moved set, in any degree. Its endomorphism complex is unchanged
up to quasi-isomorphism by the projections a,y, by (2). It is therefore
exceptional already after F alone, and projecting it out there leaves
all the moved morphisms unchanged. This proves the induction step.
The finite list of fixed vertices must end, contradicting (1).
This proves the sign assertion.

## Canonical implications

The two-transposition case with any number of fixed labels needs no
condition on crossed spaces, or on products among the fixed labels.
Numerical symmetry and the two actual orders suffice. In particular
a semilinear descent with this action from a split quasi-hereditary
algebra cannot give a negative fixed determinant.
