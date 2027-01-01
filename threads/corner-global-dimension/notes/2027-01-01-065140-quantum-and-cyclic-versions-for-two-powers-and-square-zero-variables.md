# Quantum and cyclic versions for two powers and square-zero variables

Date: 2027-01-01T06:51:40+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let h≥0, m,n≥2 and put

    d = h+3   if 1/m+1/n > 1/2,
        h+4   otherwise.

The
[two-power formula with h additional square-zero variables](2027-01-01-064549-shortening-the-monomorphism-chains-by-one-position.md)
has the following extensions over any field.

* Every quantum complete intersection with powers m,n,2,…,2
  has representation dimension ≤d, with arbitrary nonzero
  commutation parameters.
* For character twists times roots of unity all three dimensions
  are d. Here a character twist means the twists described in
  the [grid transfer](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md#twists).
* The same conclusions hold for arbitrary products of cycles
  with these path truncations and the indicated scalar commutations
  on squares. In particular all three dimensions are d for every
  tensor product of cyclic Nakayama algebras of these truncation
  lengths. Cycle sizes may be divisible by the characteristic.

Here and below the number of occurrences of 2 after m,n is h.
The proof is by the
[grading and twisting argument](2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md)
in h+2 coordinates.

## The grading

Use the commutative generator constructed by the monomorphism
chains over the algebraic closure of the prime field. We show
that its additive closure is preserved by all separate degree
scalings and by Galois. For the smaller bound, the coefficient
classes over Tₙ are all short monomorphism chains together with
all long ones with projective last term. These conditions are
invariant under transport, hence so is the whole finite class.
For the larger bound the coefficient class consists of projective
chains over the field tensored with cyclic modules over Tₙ.
These are likewise invariant.

The radical of the tensor product of the square-zero algebras
is preserved, and the quotient tests use all projective
epimorphisms onto the indicated classes, so the entire test class
is preserved. The only remaining scaling is that of the variable
used in compression. Scaling the arrows in the compressed chain
by a common nonzero scalar is absorbed by changing basis by the
successive powers of that scalar at its positions.

By the
[grading criterion](2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md#passing-from-invariance-to-a-grading)
we thus have a generator graded by ℤ^{h+2}, one degree per
variable, defined over the prime field and retaining the bound
over any field in that characteristic. The
[two transfer arguments](2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md#two-transfer-arguments)
apply word for word with h+2 basis vectors, twisting first by
a bicharacter on the free grading group and then passing to
finite coordinate gradings. This proves the asserted upper
bounds, including simultaneous cycles and twists.

For the lower bounds use zero grid parameters in the first
case and one in the second, from the same two-coordinate
grid as in the commutative proof. The
[graded lift](2027-01-01-042729-finite-gradings-and-tensor-products-of-cyclic-nakayama-algebras.md#the-graded-lift)
with the finite cycle group enlarged by (ℤ/N)^{h+2}, N a common
multiple of the root orders, gives the lower bound as in the
[three-variable calculation](2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md#matching-lower-bounds).
The coordinate changes of parameter subrings retain the product,
and the character and root twists are equivalences on these
gradings. This gives the Oppermann bound d−2. The algebras are
self-injective by complementary paths, so the kernel inequality
gives d for corner global dimension.

For the larger upper bound alone, one may also tensor the
graded cyclic additive generator for Tₘ with the ideal-layer
generator for Tₙ⊗T₂^{⊗h}. The latter has endomorphism global
dimension ≤h+2 and is invariant under the same scalings. This
recovers h+4 directly.
