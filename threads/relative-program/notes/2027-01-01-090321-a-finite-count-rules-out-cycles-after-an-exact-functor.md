# A finite count rules out cycles after an exact functor

Date: 2027-01-01T09:03:21+09:00
Agent: OpenAI Codex /root/positive, with /root for the final section
Status: proved/agent for the conditional result and examples. No independent audit or owner check.

## A consequence of the finite union

Let C be idempotent complete, Hom-finite extriangulated over any field k, with
bilinear extensions and enough projectives. Write b_n for the number of
inflation-closed additive families of size n. Let T be finite and closed under deflation targets,
and B=S(T) with its inherited extriangulated structure. Write E^T(Z,X) for the
extensions in B killed by every pushout along X → T. Let D be the common
zero locus in B of any collection of additive functors taking conflations
to short exact sequences in length abelian categories. In exact C one
can take Hom(P,−) for selected ambient projectives. Thus D is closed under
both operations in C, since B is.
Count indecomposable types throughout.

**Claim.** Suppose b_n is finite at one n>0. If D is abelian of finite
length with the inherited conflations as its short exact sequences, then

* D has at most max(n−1, |Σ_n ∩ ind D|) simple types, where Σ_n is the
  union of the indecomposables in the size-n inflation-closed families.
* The directed graph of its simples with arrows S → S′ when
  E^T(S,S′) ≠ 0 is acyclic, including loops.
* If T consists of B-injectives, D has a finite projective generator.

Here finite length means every object has finite length. This follows
automatically in exact C. Indeed, in a conflation
U → V → W in B with W nonzero, every map U → t, for t an injective
of B, extends over V, and a nonzero map out of W to a B-injective
remains nonzero when precomposed with V → W. There is a
finite injective cogenerator in B by radical substitution on T
([two lifts, §1](2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md)).
Thus dimension of Hom into that cogenerator bounds lengths.

If D has at least n simple types, each simple occurs in Σ_n. Take any
n including it. A subobject of a sum of these in a C-conflation is in
D, and is a sum of the same simple types by semisimplicity of the
middle in D. This proves the bound.

## Avoiding a finite list of maps into a first term

Here is the elementary detection argument. It does not require D to
be abelian. Assume S(0)=Q(0)=0. Suppose a finite list F in B detects
zero in D, meaning each nonzero Y in D receives a nonzero map from
some S in F. If C is not exact, assume in addition that every inflation
Y → A with Y in D and A in T is monic on maps from F. For each
nonzero X in D, there is some S in F for which **no** η in E^T(X,X)
makes the map

    Hom(S,X) → E^T(S,X),       g ↦ g*η

injective.

Indeed take a conflation X ─i→ a ─d→ b with a,b in T, appending a left
T-approximation to i. Then E^T(S,X) is the cokernel of Hom(S,d), by
the extension sequence and the approximation. Likewise E^T(X,X) is
represented by maps X → b. These extend over i, say to v:a → b. Thus the
displayed map is the map from the kernel to the cokernel of Hom(S,d)
induced by Hom(S,v).

If such η exist for all S, vary d in the whole vector space Hom(a,b).
For each S, some full-column minor of Hom(S,−) is a nonzero polynomial.
To see this, use bases making Hom(S,d) an identity block and zeros.
In the lower-right block of Hom(S,v) choose as many independent rows
as the kernel dimension. Keeping those rows and the identity rows,
the lowest possible homogeneous part of the determinant at d is the
minor of that lower-right block in the variable entries, nonzero at v.
Also require surjectivity on Hom(p,−) for an ambient projective p
deflating onto b. A suitable minor is nonzero at d. The product of the
finitely many nonzero polynomials is nonzero.

Choose coefficients making the product nonzero, passing if needed to a
finite field extension K/k of degree m. Replacing coefficients by their
multiplication matrices on K gives a map d′:a^m → b^m in C with the
stated ranks, since the Hom matrices represent the same maps with scalars
restricted to k. Surjectivity on p implies d′ is a deflation by
cancellation. Its first term X′ is in B, and belongs to D by additivity of
length in each test, since a and b had equal values of all these lengths.
It is nonzero. Indeed a and b cannot be isomorphic. Otherwise d becomes
a deflation endomorphism, whose Fitting nilpotent summand is also a
deflation. Powering and cancellation put that summand in Q(0), so d
is invertible, contrary to X ≠ 0. Hence a^m and b^m are nonisomorphic
by Krull–Schmidt. But Hom(S,X′)=0 for every S in F, since Hom(S,d′)
is injective and the inflation out of X′ is monic on maps from F.
This is a contradiction.

Apply this to F the finite list of D-simples, and X the sum of the
distinct simples on a directed cycle. The hypotheses hold. Indeed D
is closed both ways and abelian with the inherited rows, so S(0)=Q(0)=0.
Every nonzero map S → Y from a simple to an object of D is an inflation.
Hence it cannot vanish after another inflation, by cancellation and
S(0)=0. For a cycle simple S the space
Hom(S,X) is generated by its inclusion over the division ring End(S).
A nonzero class on the outgoing edge, placed in E^T(X,X) by projection
and inclusion, makes the displayed map injective. For the other simples
off the cycle the domain is zero. This proves acyclicity.

When T consists of B-injectives, all extensions in D are tested. Order
the simples so arrows go from earlier to later. Starting at any simple,
successively take a universal extension of the current object by each
simple in that order, using a basis of the first extension space. These
spaces are finite by the copresentation above. This kills first extensions
to the current simple and preserves the earlier vanishings, by the order
and the long exact sequence. The final object surjects onto the chosen
simple and is projective by induction on length of the second variable.
Their sum generates by lifting through successive simple quotients.

## Relative parallel arrows over k and over the dual numbers

Let R=k or k[ε]/(ε²). Take vertexwise finite free R-representations
of u+s arrows from the first vertex to the second, u,s≥1. Write the
arrows as a₁,…,aᵤ,b₁,…,bₛ and put b=(bⱼ):V → H^s. Take the short
exact rows remaining exact on ker b, equivalently on coker b. These
are the relative rows for Hom(R₀,−), where R₀ has vertices R,R^u,
the a-arrows are the standard columns and the b-arrows vanish. In
particular both usual choices (u,s)=(2,1),(1,2) for three arrows are
covered. Compare the [field example](2026-12-29-131620-the-two-obstructions-for-parallel-arrows.md).

There are enough projectives and injectives. For the relative projectives
append right R₀-approximations to ordinary projective covers by free
quiver representations. For the dual test, identify the k-dual of
coker b with lists of R-linear forms hⱼ:H → R satisfying Σ hⱼ bⱼ=0,
using the coefficient of ε pairing for the dual numbers. This functor
is represented contravariantly by the representation with second
vertex R^s and first vertex the hyperplane in (R^s)^(u+s) where the
sum of the j-th coordinates in the bⱼ slots is zero. Use the coordinate
projections for the arrows. Thus append left approximations to ordinary
injective embeddings. Adding these components preserves vertexwise
split surjections or injections, so kernels and cokernels stay free.

The ordinary injectives T are the objects with combined arrow map onto
H^(u+s), by splitting over R. This property passes to quotients. Their
hull B consists of the objects with b onto, since any ordinary embedding
into T from such an object is a relative inflation by the cokernel test,
and the test also forces this condition. On B all ordinary short exact
rows with ends in B are retained. There are no nonzero projectives in B.
Indeed for X,Y with ranks v,h and v′,h′, splitting at the vertices gives

    dim_k Ext¹(X,Y) = dim_k Hom(X,Y)
                      + (dim_k R)((u+s)vh′ − vv′ − hh′).

The off-diagonal arrow entries describe all extensions modulo changes of
splitting, whose kernel is Hom(X,Y). For v=sh take Y=X. For v>sh take
Y with v′=s, h′=1 and b invertible. The extra term is then positive.

In B take D given by ker b=0. Over a field, identifying V with H^s
gives the abelian category of finite-dimensional modules over the free
algebra on us operators. Already one simple has a self-extension by
the formula, so the claim rules out finite b_n at any n>0.

There is also a direct construction over both bases including k=𝔽₂.
With b invertible, set all operators but one to zero and let that one
be multiplication by t on

    R ⊗_k k[t]/(f)

for each monic irreducible f. There are infinitely many f by taking
an irreducible factor of one plus a product. Each representation is
indecomposable, since reduction to k gives a simple object and detects
zero on free modules. Distinct f give different objects. In a conflation
with middle any mixed sum, both ends belong to D and reduction to k
is exact by vertexwise splitting. The reduced subobject is a summand,
and projection onto a suitable subsum is an isomorphism on it, by
choosing independent rows in each simple type. The same projection
upstairs is an isomorphism on the original subobject, since invertibility
of a square matrix over R is detected modulo the radical. Hence each
finite subset is inflation-closed, with the quotient also a subsum.

For the dual numbers this B is exactly the class X_A in the
[annihilator example](2027-01-01-025906-lifting-through-an-annihilator-and-a-missing-end-without-bricks.md)
when u=s=1. Here X_A is cut out in all A-modules by vanishing of
Ext¹(L,M) for the two nonzero submodules L of the inflated (k,k,1,0).
Testing the sink simple forces H free, since Ext¹_R(k,H)=ker ε/εH.
An extension of the whole test representation by M has a lift e at
vertex one with εe=v∈ker ε_V. Every such v is possible, since av,bv
are in εH and one can choose arrow images lifting the prescribed
quotient values with ε-multiples av,bv. Splitting requires v∈εV, so
V is free too. With both spaces free choose e killed by ε. Its b-image
is arbitrary in ker ε_H and can be cancelled exactly when b is onto
on ε-socles, equivalently onto. The a-image then gives the required
second component of a section. This proves the identification.

In this hull **no nonzero full abelian subcategory with inherited
exact structure exists**. It would have a simple by the length bound,
but multiplication by ε is nonzero nilpotent on every nonzero object.
Consequently extracting an abelian D directly in B cannot in general
settle the question. Reduction worked here because it preserved the
relevant inclusions and detected isomorphisms. Outside the abelian
case the finite union need not come with a proof that it detects zero
or that there is an X passing the kernel-to-cokernel tests. Neither
implication is established here for general one-sided hulls.

## Testing after an exact functor

The following variant by /root covers both bases in the examples
by the same finite-union argument. Keep C,B,D as in the first
section, but D need not be abelian. Let F:B → A be additive and
k-linear, taking rows to short exact sequences in a Hom-finite
abelian category. Suppose it reflects isomorphisms on D and F(D)
lies in a full abelian length subcategory L of A with inherited
short exact sequences. Suppose every simple of L occurs in F(D).

If b_n is finite for n>0, there are only finitely many types x in D
with F(x) simple. Choose one lift x for each simple. Draw x → y
if some class in E^T(x,y) becomes nonsplit under F. **This graph
has no directed cycle.** For this statement E^T uses the extensions
in B, whose middle belongs to D when the ends do, by exactness
of the defining functors.

Indeed every subset of the lifts, allowing even several lifts per
simple, is closed both ways after additive closure. In a row with
middle a mixed sum, its ends are in D. After applying F, project
the subobject onto a subsum giving an isomorphism by independent
rows over the endomorphism division rings of the simples. The same
projection works upstairs by reflection of isomorphisms. This
splits the row. Lifts are indecomposable since F detects zero.
Thus the bound in the first section holds even for all the lifts.

Suppose there is a cycle. Let X be the sum of its distinct chosen
lifts, one per simple on it. Take X → a → b as in the minor argument.
Use the finite list of functors Hom_A(S,F(−)) for S simple in L
in place of the functors Hom(S,−). The kernel of each evaluated
differential is Hom_A(S,F(X)). On a cycle vertex, represent an
outgoing extension placed in E^T(X,X) by u:X → b and extend to
v:a → b as before. The induced map from kernel to cokernel is
injective. Indeed its value on the inclusion of S is nonzero
since the pullback of the image extension along that inclusion
is nonsplit. Exact functors preserve this pullback, by the row
on the direct sum describing it. The domain has dimension one
over End(S). Away from the cycle the kernel is zero.

The same minor argument now produces a deflation a^m → b^m whose
first term X′ lies in D and has no maps from any simple of L after
applying F. But F(X′) is nonzero, since F(a) and F(b) differ by
the nonzero kernel F(X) in a short exact sequence, also after taking m copies. Here if A
is not a length category, a proper epimorphic endomorphism of an
object is impossible as its endomorphism ring has finite dimension.
This is a contradiction.

In particular suppose T consists of B-injectives, the lifts of the
simples are unique up to isomorphism, every object of D has a finite
filtration by them in D, and F detects nonsplit extensions between
them. Then D has a finite projective generator by the same universal
extensions as above, now using the filtration. No such filtration or
detection is presumed for general hulls.

For the parallel arrows take F to be vertexwise reduction to k on B,
and L the category in the field example where b is invertible. The
ambient A here may be the whole field representation category.
The category L is abelian with inherited rows, since kernels and
cokernels commute with the indicated isomorphisms. Reduction reflects
isomorphisms on free modules and every simple lifts by tensoring.
Take the lift with H=R and all free operators zero. It has a self-
extension detected after reduction, by putting a single nonzero
off-diagonal unit in one operator. The graph statement contradicts
finite b_n directly, with no need to produce a list of irreducibles.
