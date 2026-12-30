# Periodic specializations of skew rational endomorphisms of generic bricks

Date: 2026-11-18T16:35:04+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be the algebraic closure of a finite field. Let A be
finite-dimensional and G a generic A-brick: D=End_A(G)ᵒᵖ is a
division algebra, m=dim_D G is finite, and dimₖ G is infinite.
Let F be a finitely generated commutative field over k and σ a
k-automorphism. Write K=F(z;σ) for the Ore fraction division ring
of skew polynomials with zf=σ(f)z.

* If D embeds over k in K, A has an infinite semibrick of one
  ordinary dimension vector.
* If D embeds over k in Mat_q(K) for finite q, A has an infinite
  semibrick. This conclusion allows unbounded dimensions.

Over an arbitrary algebraically closed field the same proofs apply
if every nonempty open in a model of F meets a finite orbit of σ
wholly contained in that open, along which the birational map and its
inverse are defined. Over the algebraic closure of a finite field this
orbit property is automatic.

## Specializing a finite list of skew rational expressions

Choose an irreducible variety V with function field F and let h be
the birational self-map inducing σ by pullback. Given any finite list
of functions required to be regular and of nonzero functions required
to be units, shrink to a nonempty open U where this holds. Also
shrink the graph of h to where h and its inverse are defined, with
both endpoints in U. Both projections of this graph are dominant
over U. Enlarge the finite field of definition to F_q₀ so all these
data are defined there. Hrushovski's correspondence theorem gives
h(x)=Frob_q₀ⁿ(x) on this graph for some n>0. The Frobenius translates
are still on the same graph, and x has finite orbit under Frobenius.
Thus x₀,…,xₑ₋₁ is an h-orbit in U with h(xⱼ)=xⱼ₊₁ modulo e.
[Varshavsky, Intersection of a correspondence with a graph of Frobenius, Theorem 0.1](https://arxiv.org/abs/1405.6381v3)
(versioned source lines 251–271).

For each coefficient f send it to the diagonal of its values at
the e orbit points. Send z to uP, where u is a central indeterminate
and P is the cyclic permutation with Peⱼ=eⱼ₋₁ on the coordinate
basis. Conjugating by P transforms the diagonal of f into the
diagonal of σ(f). Evaluation is a homomorphism on skew polynomials
with coefficients regular along the orbit, a ring stable under σ
and its inverse since h is a local isomorphism at these points.

Any specified finite list of rational expressions, polynomial
identities between them, and inverses of nonzero scalar entries
can be evaluated consistently in Matₑ(k(u)). To see this before
choosing U, express all scalar elements as right fractions PQ⁻¹ of
skew polynomials. Carry each finite calculation out using common
right multiples: for addition use a common multiple of the two
denominators, for Q⁻¹R in a product use QV=RW when R is nonzero,
and for a nonzero inverse interchange numerator and denominator.
Record all auxiliary polynomials, including those used to compare
the two sides of an identity. For every nonzero polynomial require
both its highest and its lowest nonzero coefficient to be a unit
along the orbit, and all other coefficients to be regular. These are
finitely many open conditions. Its evaluated leading matrix is a
product of an invertible diagonal and a power of P. It is therefore
invertible over k(u), so every recorded fraction manipulation is
valid. The cleared equalities are polynomial identities already
valid on the orbit. Matrix identities of any fixed size are handled
entrywise. Finally u can take any scalar value outside a finite
set of poles and determinant zeros.

There is additional control at u=0. A skew polynomial whose lowest
nonzero term has degree a evaluates to uᵃ times a matrix regular
and invertible at zero. A nonzero skew fraction of positive z-adic
valuation therefore evaluates to a matrix regular and zero at u=0,
and invertible over k(u).

## A single orbit for a division subalgebra

If D is commutative the [commutative generic-brick theorem](../../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md)
of Claim 14 already gives the fixed-vector family. For noncommutative
D⊆K some nonzero element s∈D has positive z-adic valuation. Otherwise
the valuations of every nonzero element and its inverse would both be
zero, and reduction in the valuation ring of K would embed D into the
commutative residue field F. The valuation and residue follow also by
expanding skew fractions in the skew Laurent series field at z=0.

Use the [finite matrix identities for a generic brick](2026-11-18-075148-matrix-specializations-of-generic-bricks.md)
for the distinguished element sIₘ of Matₘ(D). Recall their role.
The ring map A→Matₘ(D) is a ring epimorphism because restriction
is fully faithful on arbitrary sums of G. For b=sIₘ, the identity
b⊗1=1⊗b in Matₘ(D)⊗_A Matₘ(D) has a finite certificate consisting
of matrix additions and multiplications over k. In any two finite
specializations of this certificate every A-map H satisfies b₂H=Hb₁.
The same certificate includes the A-action and its multiplication table.

Specialize all these entries on one orbit as above, including the
positive-valuation s and its inverse. Its value B(u) is generically
invertible and B(0)=0. For every λ∈k the rational function
det(B(u)−λI) is nonzero: for λ=0 use generic invertibility, and for
λ≠0 evaluate at u=0. Consequently any prescribed finite set of
eigenvalues can be avoided by changing only u. Inductively choose
infinitely many values of u whose B-matrices have pairwise disjoint
spectra and satisfy all original domain conditions. The resulting
ordinary A-modules each have total dimension me. Disjoint spectra
and the intertwining identity force zero Hom in both directions
between distinct modules.

In each module take the image of a nonzero endomorphism of minimum
rank. It is a brick: a nonzero endomorphism of this image can be
composed with the epimorphism onto it and its inclusion back into
the module; minimality forces full rank on the image. These image
bricks remain pairwise Hom-orthogonal by the same inclusions and
epimorphisms. Their ambient vectors have total dimension at most me.
Infinitely many thus have one ordinary dimension vector. This proves
the first conclusion.

## Matrix embeddings and the field restriction

For D⊆Mat_q(K) choose any s∈D outside k. For every λ∈k, s−λ is
nonzero and invertible in D. Given a finite list of previously
obtained eigenvalues, include the matrices of the inverses of all
these s−λ and their identities in the finite specialization problem.
A new periodic orbit and an allowed value of u give another module
whose distinguished matrix avoids every previous spectrum. Minimum
endomorphism images again yield an infinite semibrick. The orbit
length can grow in this proof. The fixed dimension in the division
subalgebra case comes from extracting a positive-valuation element
and using one orbit for every value of u.

This treats generic bricks with a single geometric skew rational
function variable in positive characteristic over the algebraic
closure of the prime field. There is no hypothesis of tameness or of
finite dimension over the center. An arbitrary brick-infinite algebra
has yet to be shown to supply a generic brick, or one with this form
of its endomorphism division algebra.
