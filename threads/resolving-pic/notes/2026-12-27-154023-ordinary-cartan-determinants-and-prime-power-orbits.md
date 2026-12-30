# Ordinary Cartan determinants and prime-power orbits

Date: 2026-12-27T15:40:23+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be a finite field or ℝ. For a finite-dimensional k-algebra A
and a contravariantly finite resolving category in mod A put
B=End_A(T)ᵒᵖ where add T is the relative injective list. Use the
**ordinary** Cartan matrix C_A, whose columns are composition
multiplicities of projective covers over k. Define C_B likewise.
For a prime ℓ let p_j and i_j count the simple types of A and B,
respectively, whose residue division algebra has center of degree
with ℓ-adic valuation j. Write p=Σ p_j and i=Σ i_j.

**Theorem.** For every prime ℓ, with v_ℓ(0)=∞,

    2 v_ℓ(det C_A) ≥ Σ_j max(p_j−i_j,0),
    2 v_ℓ(det C_B) ≥ Σ_j max(i_j−p_j,0).                    (1)

If every center degree on the A side is a power of ℓ, including 1,
and ℓ does not divide det C_A, then the two multisets of center
degrees coincide. This requires no splitting hypothesis on B. The
prime ℓ may even vary among the nontrivial degrees, provided the
determinant is nonzero and prime to every prime occurring. The same
conclusion holds with the roles reversed. In particular over
ℝ an odd determinant on either side suffices. In the real case this
even gives separate equality for types of residues ℝ, ℍ and ℂ.

The prime in this criterion is independent of the field characteristic.
All arguments apply also over a perfect field with a common cyclic
splitting extension, except the last assertion separating real signs.

## Doubling the matrix

Choose a finite cyclic splitting field with group G. Let U and W
be the integral permutation lattices of geometric projective and core
types. Write X and Y for the exact groups of the two classes over
the splitting field. The [integral presentations](2026-12-27-153253-modular-cartan-tests-for-galois-descent.md#an-integral-splitting)
give

    X⊕Y ≅ U⊕W,                 Y ≅ X*,

equivariantly. If D is the geometric Cartan matrix, D=JᵗP for
the projective and ambient injective class maps P:U→X, J:U→Y.
Consequently D⊕Dᵗ factors by integral equivariant maps

    U⊕U → U⊕W → U⊕U.                                       (2)

Indeed first take P⊕J then Jᵗ⊕Pᵗ, identifying the middle term
by the stated isomorphism. This uses the integral geometry of both
classes together and needs no permutation basis for X individually.

On invariant lattices use the basis of orbit sums. The determinant
of D there equals det C_A. To see this, extend scalars on the ordinary
projective and simple groups. For each label, both its projective
cover and its simple yield the corresponding orbit sum times the
same integer, the Schur index. This follows by splitting its matrix
block and using preservation of radicals for separable extension.
Thus the matrices are similar over ℚ. The transpose has the same
determinant on invariants because the geometric dot product is
nondegenerate on invariant rational vectors. The composite in (2)
therefore has determinant (det C_A)² on invariants.

## The cost of moving between different lengths

An integral equivariant map induces a matrix on orbit sums. An
entry from an orbit of size m to one of size n, multiplied by n,
is a multiple of m. Indeed the product is the sum of the entries
of the rectangular block, whose column sums coincide. Thus the
entry is divisible by ℓ^max(0,v_ℓ(m)−v_ℓ(n)).

On invariants expand the determinant of (2) by Cauchy–Binet. Each
summand uses 2p distinct middle orbits. If there are too few orbits
the determinant is zero. Otherwise order the source valuations,
with repetitions, as a₁≤⋯≤a_{2p} and the selected middle valuations
as b₁≤⋯≤b_{2p}. The valuation of the summand is at least

    Σ_s |a_s−b_s|.                                          (3)

Indeed for the first minor the least cost of a permutation matching
is attained by the sorted matching, for cost max(0,a−b). Exchanging
an inversion cannot increase cost, since for a≤a′ the difference
max(0,a′−b)−max(0,a−b) is nonincreasing in b. The reverse minor
has the reverse bound. Adding proves (3), which can be sharper
than (1).

At valuation j there are 2p_j source slots and at most p_j+i_j
middle slots. Thus at least Σ_j max(p_j−i_j,0) matches have distinct
valuations, proving (1) for A. Interchange the two algebras using
the [counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
to get the other inequality.

If det C_A is an ℓ-unit we get p_j≤i_j for every j. When the A
degrees are powers of ℓ we conclude

    geometric count for A = Σ ℓʲ p_j ≤ Σ ℓʲ i_j
                          ≤ geometric count for B.

The ends are equal by [geometric counting](2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md).
Equality forces all the multiplicities to match and all the degrees
on the B side to be powers of ℓ too. In the cyclic case this also
identifies the two permutation sets, hence gives counting after
every scalar extension.

## Allowing different primes on different labels

Suppose each nontrivial center degree on A is a prime power, with
the prime allowed to vary. Assume det C_A is prime to every prime
in these degrees, and nonzero if all degrees are 1. The multiset
conclusion still holds. We know p≤i from (2) by taking ranks, and
for every prime ℓ and positive valuation j the number of A degrees
of valuation j is at most the corresponding B count by (1), or
trivially if ℓ is absent on A. For every integer n≥1 one has

    n ≥ 1 + Σ_{ℓ|n} (ℓ^v_ℓ(n)−1),

with equality precisely for 1 and prime powers. Indeed expand the
product of 1+(ℓ^v_ℓ(n)−1). Summing first on B and then using all
the multiplicity inequalities gives at least the sum on A, where
the formula is exact. Equality of geometric counts forces equality
throughout. Thus B also has only prime powers and ones, and the
multiplicities of all degrees agree.

## Real and quaternionic types

At ℓ=2 use p₊,p_c,p₋ for counts of types with residues ℝ,ℂ,ℍ
and i with the same subscripts on the other side. If det C_A≠0
then p≤i by (2) and p_c−i_c=i−p geometrically. In fact

    v₂(det C_A) ≥ a+2d,       a=(i−p)/2,
    d=Σ_{ε=+,−} max(0,(p_ε−i_ε)/2).

Use the [signed fixed-label calculation](2026-12-27-153253-real-and-quaternionic-fixed-labels.md#the-two-sign-parts-of-the-exact-groups)
of /root/fresh. The arrows of (2) between opposite fixed signs
have even entries since both preserve signs in the fixed-label
quotient modulo two. Put the types +,c,− at 0,1/2,1 on a line.
An entry from t to s has valuation at least

    distance(t,s) + (1_{t=c}−1_{s=c})/2

by this parity and orbit-sum divisibility. The indicators cancel
in total over both minors. In a matching of doubled source to
chosen middle slots let x count c slots matched to fixed ones, y
fixed slots matched to c, and z slots matched across fixed signs.
Then x−y≥p_c−i_c=2a by the supply of c slots, and y+z≥2d
by the supply of each fixed sign. Thus the distance sum is
(x+y)/2+z≥a+2d. The reverse matching has the same bound, proving
the valuation estimate after dividing by two. Odd determinant
forces a=d=0 and therefore all three counts agree individually.
Apply the counterpart for det C_B.

## Sharpness and a reduction over ℝ

For any pair with p≤i, the lower bound a+2d for the ordinary
determinant valuation can be attained without changing any of the
three discrepancies. More precisely there is a replacement with

    |det C_A| = 2^(a+2d).

Use the [signed integral normalization](2026-12-27-153803-integral-normalization-for-real-labels.md#realizing-the-bounds-by-real-tests)
of /root/fresh. In its case e≤0 the d fixed mismatches are each
matched across signs by multiplication by two on both arrows.
The a two-cycles go by augmentation and back by the orbit sum.
On invariants each fixed mismatch thus gives 4 and each two-cycle
gives 2. All other factors are identities. The integral equivariant
changes of basis on the two ends induce unimodular changes on
invariants, and the determinant is the ordinary one up to sign as
proved above. This proves the assertion independently of the
number of matched labels.

In particular any real failure would yield a real failure with the
same absolute counting discrepancy, more relative injectives than
projective types and absolute ordinary Cartan determinant a power
of two. First use the counterpart to choose this orientation.
This does not establish that any such failure exists.
