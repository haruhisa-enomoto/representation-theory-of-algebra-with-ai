# The two obstructions for parallel arrows

Date: 2026-12-29T13:16:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here both alternatives of the [extension dichotomy](2026-12-29-131620-two-kinds-of-hereditary-obstruction-to-finite-counts.md) can
be seen just by making one arrow invertible. This generalizes the
[relative two-arrow example](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md).

Let k be algebraically closed, r≥1, and use representations

    X=(V,H,a₁,…,aᵣ,b),          aᵢ,b:V→H

of r+1 parallel arrows. Retain the ordinary short exact sequences
on which ker b, equivalently coker b, is exact. These are equivalent
by the snake lemma. The first test is Hom(R,−) for

    R=(k,kʳ,e₁,…,eᵣ,0),

where eᵢ(1) is the i-th basis vector. The dual test is Hom(−,R′)
for its vertex-exchanged vector-space dual R′. This gives an exact
structure with finite projective generator and injective cogenerator.
Indeed append right R-approximations to ordinary projective
surjections and left R′-approximations to injective embeddings.
The relative projectives and injectives are the ordinary ones
together with R and R′ respectively.

## The hull

Take T to be the two ordinary injectives I₁=(k,0), I₂=(kʳ⁺¹,k)
with the coordinate projections, and their sums. These are the
representations with (a₁,…,aᵣ,b):V→Hʳ⁺¹ onto, by splitting its
kernel. Thus T is deflation-closed. Its hull B consists exactly
of the objects with b onto. In fact all ordinary embeddings into
T are relative inflations for such an X, by the coker b test, and
this condition is also necessary. It passes to ordinary quotients.

On B all ordinary short exact sequences with both ends in B are
retained. Here B is hereditary with injectives T. Indeed embed
into an ordinary injective. A quotient of that injective is again
in T. By splitting the vector spaces in an extension at the two
vertices, its extension group is the quotient of the space of
off-diagonal arrow entries by the changes of splitting, whose
kernel consists of the representation maps. Thus

    dim Ext¹_B(X,X′) = dim Hom(X,X′) − vv′ − hh′ + (r+1)vh′,

where v=dim V, h=dim H. In particular B has no nonzero projectives.
For v=h use the self-extension formula. For v>h take X′ of
dimensions (1,1) with b the identity. Consequently this finite
input has no finite opposite input of the same hull, by finite
generation and radical nilpotence. Both total counts are infinite
at every positive finite size by the next construction.

## The obstruction

Inside B require b invertible. This is a biclosed extension-closed
subcategory even in the ambient relative exact structure, by
exactness of the kernel and cokernel tests. Identifying the vertices
by b gives exactly the finite-dimensional modules over the free
associative algebra on r letters. One may also require aᵣ invertible
within that subcategory to have an invertible operator as in the
pencil construction. This latter restriction is still biclosed
and extension-closed. Indeed an invariant subspace under an
invertible operator in finite dimension is invariant under its
inverse as well.

For objects of dimensions (m,m),(n,n) the formula becomes

    dim Ext¹_B(X,X′) = dim Hom(X,X′) + (r−1)mn.

When r=1, the one-dimensional modules at distinct nonzero scalars
have zero mutual first extensions and a one-dimensional space of
self-extensions. When r≥2 every ordered pair satisfies the lower
bound mn. Simple modules occur in every dimension m, for instance
choose aᵣ diagonal with distinct nonzero eigenvalues and a₁ the
cyclic permutation matrix. A common invariant subspace is generated
by a subset of the eigenlines invariant under the cycle. Varying the
spectra gives |k| choices. On sums of any of these simples all
subobjects and quotients split. Every subset is biclosed in the
original relative category.

## Comparing the actual tensor test

The T-modules in the obstruction theorem can be read directly here.
Contravariant modules on T are the original representations, since
the only arrows between the two injectives are the coordinate
projections I₂→I₁. With the ordinary projectives and R as the
relative generator, W is their direct sum as a representation.
The identification uses D Hom(X,Iᵢ)=Xᵢ for each vertex i.
The module corresponding to X∈B on the covariant side is the
diagram of dual maps of X, since T consists of the B-injectives.
Indeed every inflation X→t into T is a left T-approximation.
Conversely every passing presentation gives such a first term.

As a right T-module, R is the cokernel of T(−,I₂)→T(−,I₁)
induced by the b-projection. Thus tensoring R with the covariant
module of X gives D ker b. Vanishing imposes exactly invertibility
of b inside B. The same calculation for the quotient by the
aᵣ-projection imposes invertibility of aᵣ. These two test modules
have the same vector (1,r). They are the two coordinate points of
a pencil of extensions of (k,kʳ⁻¹,e₁,…,eᵣ₋₁,0,0) by (0,k).
Allow the last two arrows into the last coordinate to vary as a
nonzero pair. Every middle term is stable at θ=(r,−1) since the
arrows span the target. The quotient has weight one. Under the
identification by b the operator on the common vector space is
the last free generator, up to duality and choice of coordinate
on the pencil. This can be read by evaluating the last two relations
on the dual maps. Explicitly a projective cover on the covariant
side is generated at vertex 2. At vertex 1 its kernel is the
kernel of the row (a₁*,…,aᵣ*,b*). Testing a right module in the
pencil asks whether projection of this kernel along the line of
the last two coordinates is invertible. Equivalently the associated
linear combination of aᵣ* and b* is invertible.

Any further finite semistable tests in [the general construction](2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md)
keep a nonempty open in large ranks. Here the presentation terms
have multiplicities rm and m at vertices 1 and 2. Thus the
alternative in the theorem is unchanged. In the first case even
a general rank-one object passes all the tests, by diagonalizing
a general invertible matrix with simple spectrum and taking a
summand of a passing object.
