# The least ordinary Cartan determinant over finite fields

Date: 2026-12-27T15:43:28+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be a finite field and let U and W be the permutation lattices
of the geometric projective and relative injective types of a
contravariantly finite resolving category over k. Use a common finite
splitting extension with cyclic group G. Let p and i be the two
ordinary counts. Assume p≤i, using the counterpart pair if necessary.
Write C for the ordinary ambient Cartan matrix over k with composition
columns. For each prime ℓ define the following integer L_ℓ.

* Take two copies of the list of orbit lengths of U.
* Match these 2p entries injectively into the list of orbit lengths
  of U⊕W. Charge |v_ℓ(m)−v_ℓ(n)| for matching m to n.
* Let L_ℓ be the minimum total charge, allowing independent
  matchings at different primes.

**Theorem.** The product of ℓ^L_ℓ over the primes divides (det C)².
There is a pair over k with *doubled* discrepancy at every orbit
length and absolute ordinary Cartan determinant exactly this product.
Only primes dividing |G| contribute.

This is a simultaneous sharpness statement after doubling. It makes
no assertion that a nonzero discrepancy occurs. It controls only the
ordinary determinant, with independent changes of row and column bases.

## Proof

The lower bound is the [orbit matching estimate](2026-12-27-154023-ordinary-cartan-determinants-and-prime-power-orbits.md#the-cost-of-moving-between-different-lengths).
For the converse take the product with the dual orientation Vᵒᵖ of
the right class, which transposes the projective Cartan matrix and
retains the projective and relative injective permutation lists.
The resulting projective lattice is 2U and its exact group is
X⊕X* ≅ U⊕W by the integral presentations. By the
[diagram prescription](2026-12-27-153802-prescribing-projective-classes-and-evaluation.md) of /root/fresh it suffices to
prescribe equivariant arrows

    2U → U⊕W → 2U

whose composite on invariants has the indicated absolute determinant.
Adjoining common identity diagrams does not change this determinant.
All list differences remain those of the doubled pair.

In the orbit sum bases a matrix of integers is realizable on
invariants exactly when each entry from an orbit of length m to
one of length n is divisible by m/gcd(m,n). Necessity follows by
summing the rectangular block. Conversely put ones on a single
diagonal G-orbit of ordered pairs in that block and zeros elsewhere.
This orbit has size lcm(m,n) by cyclicity, so gives the required
generator. Blocks vary independently.

For each ℓ dividing |G| choose an optimal matching, numbering its
edges 1,…,2p independently at that prime. For edge j from m to n put

    α_{ℓj}=max(0,v_ℓ(m)−v_ℓ(n)),    β_{ℓj}=max(0,v_ℓ(n)−v_ℓ(m)).

Take rectangular diagonal matrices P₀ of size (p+i) by 2p and Q₀
of size 2p by (p+i). On the diagonal put respectively the products
over ℓ of ℓ^α_{ℓj} and of ℓ^β_{ℓj}. We will use the matrices

    P=B P₀ A⁻¹,                 Q=A Q₀ B⁻¹

on invariants. Here A and B are integral matrices of determinant one.
Modulo ℓ^v_ℓ(|G|) choose them to be signed permutation matrices
sending the first 2p coordinates to the source and target positions
of the numbered edges. Complete arbitrarily on unused positions and
choose signs for determinant one. At this prime both resulting
matrices have the requisite divisibility, by construction of the
two diagonal valuations and the choice of modulus.

These prescriptions can be met integrally. Each signed permutation
of determinant one is a product of elementary matrices over ℤ.
For example a signed transposition acting by (x,y)↦(y,−x) is
the product of three shears and its square changes both signs.
For each such factor at one prime replace the shear parameter by
an integer with the same residue there and zero at all other
specified prime powers. Multiplying all the resulting shears gives
the required matrix. The inverses satisfy the corresponding inverse
congruences. This proves simultaneous realizability of P,Q.
Since QP is conjugate to Q₀P₀ the claimed determinant follows.

## A necessary shape for a counterexample

Suppose counting fails over a finite field. Pass to the fixed field
of a smallest cyclic subgroup on which the permutation characters
differ. Write m for the group order, c for the projective minus core
fixed-label count at a generator. Thus m>1 by geometric counting.
After taking the counterpart if needed c<0. As in the
[smallest discrepancy calculation](2026-12-27-153253-modular-cartan-tests-for-galois-descent.md#a-smallest-cyclic-discrepancy),
the projective minus core difference at orbit length j dividing m
is μ(j)c/j. Hence b=i−p=−c φ(m)/m is positive.

For ℓ dividing m, cancel all possible equal-valuation matches.
The only excess of source slots is at valuation one, of size

    Σ_{ℓ|j, j|m} μ(j)c/j = b/(ℓ−1).

Indeed the differences vanish at higher valuations and the source
has b fewer slots overall. Match this excess to valuation zero.
This is optimal since all excess slots have to move. Thus L_ℓ=b/(ℓ−1).

Consequently any failure over any finite field would give one over a
finite field with i′>p′ and h=(i′−p′)/2 satisfying

    |det C′| = ∏_{ℓ|m} ℓ^{h/(ℓ−1)}.

Here i′ and p′ count relative injective and projective types after
the replacement, so h=b. The fixed-count difference is still
supported on generators. In particular, when m is a power of two
the new absolute determinant is 2^h. No assertion about the
dimension of the replacement algebra is made.
