# One fewer flag position gives the complete two-variable formula

Date: 2027-01-01T03:10:47+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

For arbitrary k and m,n≥2 let R=k[x,y]/(xᵐ,yⁿ). Then

    c.gldim R = gen.dim R = rep.dim R
              = 3   if 1/m+1/n > 1/2,
                4   if 1/m+1/n ≤ 1/2.

This finishes the missing case (3,5) of [the previous table](2027-01-01-030800-separate-powers-in-two-variables-and-a-weighted-bound.md).
The upper bound three in the first line also holds when yx=c xy
for any c∈kˣ, and will be an equality.

The construction adapts the flag resolution of
[hexagon:2612.00178v1](https://hexagonmath.org/2612.00178v1)
(source lines 315–358, provenance in the preceding note).
For the last case its full flag category has infinite type. Requiring
a projective first term on the long flags and adding arbitrary
shorter flags saves one position in the finite type hypothesis.

## Short and long flags

Let D be any finite-dimensional k-algebra, σ an automorphism, and
A=D[y;σ]/(yⁿ) with yd=σ(d)y. Work with left modules, so y acts by
a σ-semilinear operator. Assume that chains of n−1 finite D-modules
with epimorphic arrows have finite representation type. Then there
is a generator G over A with gl.dim End(G)≤3.

Consider chains with surjective σ-semilinear arrows. Their
morphisms have D-linear components and commute with the arrows.
Twisting the D-action on component i by σⁱ identifies these with
ordinary chains, numbering components from 0. Write E(V) for the
sum of the terms, with y given by the arrows and zero on the last
term. Use two classes of chains.

* Short chains have n−1 terms.
* Long chains have n terms and the first is projective over D.

Both have finite type. For long chains take a projective cover of
the first term of the tail, after untwisting the arrows. Any
projective epimorphism onto this term is the cover plus a
projective summand mapping by zero. Since covers respect finite
direct sums, there are only finitely many indecomposables. Let
G be the sum of the E(V) for all the indecomposable chains in the
two classes. The regular A-module is in add G by its decomposition
in y-degrees, so G is a generator.

## The approximation

For any finite A-module X put Yᵢ=yⁱX, K=ker(y^{n−1}:X→X) and
Kᵢ=yⁱK. Choose a D-projective epimorphism π:P→X. Use the map

    E(P→Y₁→…→Y_{n−1}) ⊕ E(K→K₁→…→K_{n−2}) → X.

The initial long arrow is yπ and every other arrow is y. The map
to X uses π on P and the inclusions on all other components. It is
an A-linear epimorphism.

Any map E(V)→X from a long chain lifts. Its initial component lifts
along π by projectivity. Its higher components land in Yᵢ by the
surjectivity of each chain arrow, hence lift by placing them in their
own positions of the long chain. The resulting components commute
with the arrows, including the first by choice of the lift. For a
short chain the initial component lands in K and every subsequent
one in Kᵢ, giving the analogous lift to the short chain. This proves
the right approximation property.

## Its kernel is a short flag

Put

    U = {(p,u)∈P⊕K | πp+u∈Y₁}.

The kernel is the compression E of the short chain

    U → Y₂⊕K₁ → Y₃⊕K₂ → … → Y_{n−1}⊕K_{n−2}.

The first map sends (p,u) to (y(πp+u),yu), the others are
componentwise y. The first is onto. Lift the desired second
component to u, then choose πp+u in Y₁ mapping onto the desired
first component, using surjectivity of π. For n=2 the chain is
just U.

Explicitly, send (p,u) to entries p,u in the two initial positions
and −(πp+u) in Y₁. For i=1,…,n−2 send (v,w)∈Y_{i+1}⊕Kᵢ to

    −v in Y_{i+1},    v−w in Yᵢ,    w in Kᵢ.

This is a D-linear isomorphism onto the kernel. Indeed the
initial components and the short components recover p,u and
all w. Successive subtraction starting at Y_{n−1} recovers every
v, with the Y₁ entry then forced by the kernel equation. The
inclusion Kᵢ⊆Yᵢ justifies the entries. The first pair maps under
y to the prescription for (y(πp+u),yu), since its Y₁ entry
becomes yπp. The remaining pairs commute with y by inspection,
including the last since yY_{n−1}=yK_{n−2}=0.

This gives a one-step add G resolution exact on applying Hom(G,−).
The kernel in any projective presentation over End(G) is Hom(G,M)
for the kernel M of the corresponding module map in add G, so
gl.dim End(G)≤3.

## The two-variable consequence

Take D=k[x]/xᵐ and σ(x)=c x. The algebra A is Frobenius by
pairing complementary monomials into x^{m−1}y^{n−1}. Thus G is
also a cogenerator. The argument on the opposite algebra, or
ordinary duality, gives the same bound on the other side. One can
exchange m,n on replacing c by c⁻¹.

For 2≤m≤n the inequality 1/m+1/n>1/2 is equivalent to m=2 or
to m=3 and n≤5. The [finite flag classification](2027-01-01-030800-separate-powers-in-two-variables-and-a-weighted-bound.md#the-finite-flags)
applies to n−1 positions in each case, including the single-term
case by the classification of nilpotent operators. This proves
the upper bound. The quotient by the radical square has two loops
and infinite representation type over every field. For example take
two spaces of the same arbitrary dimension as top and radical, the
two arrows the identity and one nilpotent Jordan block between them.
The endomorphism ring modulo the square-zero maps from top to
radical is the local centralizer of that block. So these modules
are indecomposable. For a self-injective algebra every finite module
is a second syzygy, hence level two is excluded by
[the syzygy obstruction](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md).

For c=1 the other cases, m≥4 or m=3 and n≥6, have already
been proved to give four in the previous table. This proves the
formula.
