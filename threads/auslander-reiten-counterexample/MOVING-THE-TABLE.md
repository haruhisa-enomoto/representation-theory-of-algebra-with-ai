# Can a counterexample appear at just one point of a plane?

A guide starting with ordinary modules, projectives and Ext, 24 December 2026

Take a fixed vector space with basis b₁,…,b_n. Let its
multiplication table depend polynomially on two scalars
x,y, with associativity and a unit over the polynomial
ring. For each pair we obtain a finite-dimensional algebra.

**Can the algebra have finite global dimension everywhere
except (0,0), and an Auslander–Reiten counterexample
at (0,0)?** Yes, over every field.

**Can there be a symmetric family with a Tachikawa II
counterexample just at (0,0)?** No, if we test all
geometric points. But we can do this along the line x=0,
with a split semisimple algebra everywhere else.

The precise result in any number of parameters is below.
Here a symmetric family has a fixed linear trace, allowed
to depend polynomially on the parameters, with a perfect
symmetric multiplication pairing over the polynomial ring.
A geometric point allows values in **any algebraically
closed extension field**. This includes parameters which
are algebraically independent.

| Family | Which closed sets can be exactly the points admitting counterexamples? |
| --- | --- |
| Ordinary, Auslander–Reiten | Every common zero set of finitely many polynomials |
| Symmetric, Tachikawa II | Exactly the zero sets of single polynomials |

Zero and one are allowed as polynomials. This concerns
the closed sets among the possible answers. There is no
claim that the set of failures is always closed.

The arguments have status `proved/agent` without an independent
audit or owner check. The [guide to changing fields](CHANGING-FIELDS.md)
considers a different question, keeping one multiplication
table fixed and allowing new scalar entries in the modules.

## 1. A small linear algebra observation

Suppose a module M over A is a candidate for violating
Auslander–Reiten. This means that

    Extⁱ_A(M,M⊕A)=0 for every i>0,

and the remaining question is whether M is projective.
For a symmetric algebra A the Ext into A is automatic.

Use left modules and write D for vector space duality.
There is a linear map

    Hom_A(M,A) ⊗_A M → End_A(M),           φ⊗v ↦ (u ↦ φ(u)v).

Its image consists exactly of maps factoring through
projectives, since each projective is a summand of
a sum of copies of A. Thus M is projective exactly
when the map is onto. This is just the question whether
the identity factors through a projective.

If A is symmetric then A≃DA as a bimodule. Therefore

    Hom_A(M,A) ≃ DM,            DM ⊗_A M ≃ D End_A(M).

For the second isomorphism, dualize the tensor product
and use the adjunction between tensor and Hom. We have
proved that **the matrix testing projectivity is square**.
One determinant suffices. For an ordinary algebra the
matrix can be rectangular, so surjectivity may involve
several different minors.

A first guess would now be that a determinant gives
the second row of the table. There is a serious objection.
It is a determinant for **one module**, whereas the module
at the exceptional point may have no apparent relation to
any module nearby.

## 2. How a point gives a whole family of modules

Suppose we have a counterexample M over an algebraically
closed field F at the origin. Work with matrices over the
power series ring F[[x,y]]. Using series lets us construct
the new action one degree at a time. We want to solve

    ρ(a)ρ(b)=ρ(ab)

for an action ρ of the varying algebra, reducing to M
at the origin. Assume we have solved it through total
degree n−1. Choose any linear lift to degree n and write
E(a,b) for the degree n error, left side minus right side.
Expanding the two products of three matrices shows that

    a E(b,c) − E(ab,c) + E(a,bc) − E(a,b)c = 0.

The actions on the two ends are just those at the origin.
The degree n correction we need is a linear function h
of a whose change to the error is

    a h(b) − h(ab) + h(a)b.

This is exactly the calculation of Ext²(M,M) by the
bar resolution. The bar resolution is the free resolution
which uses tensor powers of A, with differential summing
the neighboring multiplications with alternating signs.
Since Ext²(M,M)=0, every error satisfying the displayed
identity can be corrected. This produces a module over
the power series ring.

Next all the positive self-extensions remain zero. In a
complex of free modules computing those extensions, at
each positive degree the two ranks at the origin add to
the middle dimension. The minors witnessing those ranks
are units in the power series ring. Pivoting on them
splits the calculation of exactness, so it remains exact
under every specialization. In degree zero this also gives
a free space of endomorphisms with a basis valid after
specialization.

For a symmetric family it follows that the map of §1
really has a determinant δ in F[[x,y]]. It vanishes at
the origin because M there is nonprojective. A nonunit
in this ring cannot have the origin as its entire zero
set on geometric points. Indeed it would then divide
a power of x and a power of y. The two are relatively
prime. More explicitly take a prime ideal containing δ
other than the maximal ideal (x,y), then use the field
of fractions of the quotient and an algebraic closure.
At least one of x,y is nonzero there. The module has
zero positive self-Ext and its determinant is zero,
so it is another counterexample.

This proves the impossibility on the plane. Notice how
the argument uses all geometric points. A power series
cannot simply be evaluated at an arbitrary pair of
scalars. The field of fractions above is legitimate
because it comes from an actual homomorphism of rings.

In more variables, remove the hypersurface components of
a proposed closed set. If a component remains, a plane
through an appropriate point meets the remainder in a
finite set. One sees this by choosing two defining equations
without a common factor and eliminating one variable.
The plane argument applies near the chosen point, giving
a contradiction. [The full determinant and plane argument](notes/2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md#3-the-determinant-on-a-symmetric-family)

## 3. How to make a line of failures

We next construct a symmetric family with a single scalar
t. The idea is to start with a split semisimple algebra
P. It has no counterexamples since every module is projective.
We change the basis by different powers of t and keep
the resulting multiplication table at t=0.

For a first example of this operation, take any subalgebra
K⊆P containing 1 and choose a vector space decomposition
P=K⊕U. Keep the basis of K and multiply the basis of U
by t. Products in this new basis have polynomial entries.
Indeed a product of two K-elements stays in K, a product
involving tU has at least one factor t and a product
of two such elements has two. For t≠0 we have simply
changed the basis. At zero all products of two elements
of the second group vanish. The algebra is

    K ⋉ (P/K),

with the quotient a square-zero ideal carrying its usual
left and right actions of K. Both vector spaces survive
at zero. We are keeping the multiplication table in the
new basis, so no basis vector is erased.

### Keeping symmetry

Give P a trace Θ with perfect symmetric pairing Θ(ab)
and choose K with Θ(K)=0. Then the orthogonal complement
K^⊥ contains K and is stable under left and right
multiplication by K. Use a basis respecting

    K ⊆ K^⊥ ⊆ P.

Multiply the three successive groups by 1,t,t².
The fibre at zero has three terms

    K,              K^⊥/K,             P/K^⊥ ≃ DK.

The trace t⁻²Θ has polynomial values in the new basis,
since Θ vanishes on K^⊥. It still gives a perfect pairing.
The first and last groups pair perfectly, and the middle
group pairs perfectly with itself. In the full matrix
these are the three blocks on the antidiagonal and all
blocks above that antidiagonal vanish.

So far this is just a construction of symmetric algebras.
What should K and P be to get a counterexample?

## 4. The choice of two projectives

For this construction switch to **right** modules for
the character. We use an algebra K with a one-dimensional
right module X, given by a character χ:K→k. Require

    Extⁱ_K(X,K)=0 for i≥0,      Extⁱ_K(X,X)=0 for i>0.

Choose two projective **left** modules V,W with

    X⊗_K V = X⊗_K W = 0,
    tr(a on V) − tr(a on W) = χ(a)          for every a in K.

Take P=k × Endₖ(V) × Endₖ(W). Use the character and
the two matrix actions to include K in P, requiring them
together to be faithful. The trace on P is

    Θ(c,F,G)=c−tr F+tr G.

The difference of the two traces gives exactly the
condition Θ(K)=0. Apply §3.

Why does X give a counterexample over the new algebra
R₀ at t=0? Take a resolution of X and tensor it with
the three successive groups of §3. Tensoring with DK
gives an exact complex, since it is dual to the maps
from the resolution into K. Tensoring with P leaves
only one copy of k in homology in degree zero, since
the two matrix terms are sums of V,W and X kills them.
The scalar term is the left character DX and uses
the self-extension calculation. The inclusion of K
into P induces an isomorphism on that one copy of k.

Now use the two short exact sequences with quotients
P/K^⊥ and K^⊥/K. They show that the middle group of §3
also gives an exact complex. Thus tensoring the resolution
with R₀ gives a projective resolution of the same character
inflated to R₀. By adjunction it has exactly its previous
self-extensions. It cannot be projective, since extending
back along R₀→K would make X projective over K.

### Where do the two projectives come from?

Start with an algebra Δ having an injective simple S
of dimension one with no maps or extensions to the
regular module. The [first guide](../representation-at-infinity/REALIZATION.md)
explains such inputs. For one table working integrally
we use [the two-axis construction](notes/2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md).

The small auxiliary quiver is

    1 → 2 ⇄ 3,          all products of two arrows zero.

Use paths from i to j in e_i L e_j, where L is this
quiver algebra. Write T for the right simple at 1.
The dimensions by vertex of the three **left**
projectives are the columns

    (1,0,0),         (1,1,1),         (0,1,1).

The first and third add to the second. The same identity
holds for traces since the arrows all have trace zero.
It persists after tensoring L with Δ.

Set A=Δ⊗ₖ L and use the triangular algebra

    K=( k     S⊗ₖ T )
      ( 0       A   ).

Use X the right character at the first vertex. Its
projective cover has kernel S⊗ₖ T supported on A,
an injective simple of infinite grade there. Applying
Hom from the cover sequence into the old projectives
gives zero in all degrees. Into the new projective the
only map to check is the map k→k sending 1 to the
identity on the kernel, so here too all derived maps
from X vanish. As a right module X is injective.

For V take the first and third old left projectives
together, using the whole Δ factor, and for W the
second. They are annihilated by X under tensor. Now
the first old column has gained one extra line from
S⊗ₖ T. The other two columns are unchanged. Thus
the difference of the traces is exactly χ. Together
with the new scalar the three columns see all of K.

This gives a symmetric family of rank

    1 + (m+1)² + m²,              m=3 dim Δ,

split semisimple when t≠0. The determinant for the line
in §1 is especially simple. The central element
t²(1,0,0) corresponds to the character under the trace
pairing. Its value on the character is t². So the
composite from the line into the regular module and
back to the line is multiplication by t², even though
neither of the two maps disappears at zero.

Substitute any polynomial for t to obtain its zero set.
The [proof with the integral table](notes/2026-12-24-162333-a-self-orthogonal-nonprojective-in-a-degeneration-of-split-semisimple-algebras.md)
works over ℤ. Substituting t=6 gives, for example, an
algebra split semisimple over every field except those
of characteristics two and three. In both exceptional
characteristics the one-dimensional module violates
Tachikawa II.

## 5. Why ordinary algebras allow more equations

We finish with the idea of the ordinary construction for
the origin of the plane. This step uses complexes with
a multiplication, called differential graded or dg
algebras. We include it to explain why two parameters can
be tested at once. It is the only part of the guide using
a change of generator in a derived category.

The small complex we need is

    k  ──(−y,x)ᵗ──→  k²  ──(x,y)──→  k,

in degrees −2,−1,0. If either scalar is nonzero it
is exact. At (0,0) its differential vanishes.
One can multiply its elements using two generators
z₁,z₂ in degree −1 with squares zero and z₁z₂=−z₂z₁,
using 1 in degree zero. Take dz₁=x and dz₂=y and the
signed product rule. Call this dg algebra D. Its
elements are precisely the three terms just displayed.

Take Δ,S from §4. Replace A in the triangular matrix
there by Δ⊗D and its upper right entry by S⊗D, keeping
the new scalar vertex. Away from the origin all that
survives in cohomology is the scalar vertex. At the
origin the calculation of maps from the new character
into the regular module now uses

    k → D

in place of k→k. This is still an isomorphism in
degree zero and has no positive cohomology on either
side. The character has zero positive regular and
self-extensions and is nonperfect at the origin.
Indeed perfection would make S⊗D perfect on the old
block, then S perfect after setting z₁=z₂=0. A perfect
module here means one built from the free module by
finitely many shifts, cones and summands. For an ordinary
module it is equivalent to finite pd.

A [shortening procedure](notes/2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md#2-ordinary-free-tables)
adds a scalar vertex and replaces a generator by a
complex of projectives so that the lowest degree rises
by one. The character keeps its positive vanishings.
It stays nonperfect at the origin. Away from the origin
all bounded finite objects are perfect, and this property
persists as well. After two steps we have an ordinary
algebra. In the good fibres every simple module now has
finite pd, so the global dimension is finite. At the
origin we have the required ARC witness.

With d scalars use d exterior generators in place of
two and shorten d times. This gives the other row of
the opening table.
[The construction and proof](notes/2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md#1-making-a-character-projective-where-any-one-scalar-is-nonzero)

The part I find most striking is that a student can see
the source of the symmetric obstruction in the very first
calculation. The identity factors through the regular
module exactly when one square matrix is invertible.
The remaining work is to prove that one can follow the
module while the algebra changes. For sets of failures
which are not closed, determining the full range of
possibilities is a further question.
