# Principal blocks in characteristic two and at the Sylow group C₃ × C₃

Date: 2027-01-01T04:52:06+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k be **any** field of characteristic p. Let G be a finite
group with a nontrivial abelian Sylow p-subgroup P of rank r.
Write r_q for the multiplicity of q among its elementary divisors.
The principal block B of kG has the following bounds.

* If p=2 and P has at most one cyclic factor of order greater
  than two, then
  `c.gldim B = gen.dim B = rep.dim B = r+1`.
* If p=2 without further restriction then rep.dim B < 4r. If
  r_q≤3 for each q≥4 and h=r₂, the upper bound improves to

      2(r−h) + h + 1_{h>0}.

  In particular all three dimensions are four for any abelian
  Sylow 2-subgroup of rank two with both elementary divisors
  at least four.
* If P=C₃×C₃ then all three dimensions equal three.

These conclusions also hold for kG and every full-defect block
if distinct conjugates of P have trivial intersection, including
normal P. For p=2 the first conclusion applies to **every**
block with a normal defect group of the indicated kind. For
p=3 the last conclusion applies to every block with normal
defect group C₃×C₃ over a field splitting all subgroups.
As usual these normal-defect conclusions extend to blocks
derived equivalent over k to their Brauer correspondents.

The proof also gives a bound for higher rank elementary abelian
Sylow 3-subgroups. Suppose that distinct conjugates of P have
trivial intersection and that the image of N_G(P) in Aut(P)
is a 2-group. Then

    rep.dim kG ≤ ⌈3r/2⌉,

with equality also for corner and generator dimensions at ranks
1, 2, 3, 4 and 6. The bounds and equalities apply to each
full-defect block as well. At rank three the equality holds
without the 2-group assumption when k contains 𝔽₂₇.

## Reduction to the normalizer

For the principal block statements we use Craven and Rouquier,
[*Perverse equivalences and Broué's conjecture*](https://arxiv.org/abs/1010.1378v1),
arxiv-source.tex lines 318–322 and 2270–2298, published
[Theorem 4.36(a)](https://www.math.ucla.edu/~rouquier/papers/construction.pdf#page=31).
They give a splendid Rickard equivalence of principal blocks
over the p-adic integers for G and N_G(P) when p=2, and for
p=3 when |P|≤9. The published theorem credits Marcus for
p=2 and Koshitani–Kunugi for p=3.

Reduction and scalar extension preserve the two inverse complexes,
since the tensor identities up to homotopy persist and the terms
are projective on both sides. They give the principal blocks
over k. To see this last point, central idempotents modulo p
lift over the p-adic integers by completeness and the class-sum
basis of the center. Thus the principal idempotent remains
primitive modulo p. The corresponding local center over 𝔽ₚ has
residue field 𝔽ₚ by the augmentation. Its scalar extension
remains local since the radical extends to a nilpotent ideal
with quotient k. This proves the assertion.

We can therefore pass to a group with normal Sylow subgroup
in each principal-block assertion, using the
[self-injective derived transfer](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md#reduction-to-a-wreath-product).
The lower bound in every case is
[the abelian-defect bound](2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md)

    2r+1 − ⌈2∑_q r_q/q⌉ ≤ c.gldim B ≤ gen.dim B = rep.dim B.

It suffices for the upper bounds in the Sylow case to construct
generators over kP invariant up to additive closure under N_G(P).
Indeed the normalizer acts through a group H of order prime to
p since P is abelian Sylow. Under the intersection hypothesis
the [Mackey transfer](2027-01-01-031033-block-bounds-and-groups-with-trivial-intersections-of-sylow-subgroups.md#trivial-intersections)
then works both for the full group algebra and for every block
of full defect. For p=2 and the uniform strict bound 4r one
simply uses the [normal abelian defect construction](2027-01-01-043347-a-uniform-linear-bound-for-normal-abelian-defect.md)
at the normalizer, whose generator has this invariance in the
Sylow case. Explicitly one can lift the variable spaces in that
proof by averaging over H over 𝔽₂ itself, then use the weak flags
over 𝔽₂.

## Choosing variables and generators

Use the variable-space construction of the normal abelian defect
proof. In the Sylow case choose the H-equivariant sections already
over 𝔽ₚ. Thus kP is the tensor product of truncated polynomial
algebras on the variable spaces E_q over 𝔽ₚ, with q-th powers
zero. The action on each space is linear. We can work over a
finite Galois extension K/k provided that the resulting additive
closure is also invariant under the field action. Restriction
of scalars then gives a generator with the same bound, since
extension back gives the sum of the field twists, and global
dimension bounds descend by faithful flatness on Ext.

In characteristic two with P elementary abelian the radical
truncations give the desired invariant generator. If there is
exactly one larger factor, let I be the ideal generated by E₂.
Then Iʳ=0 and kP/I is cyclic uniserial. As in
[the invariant ideal argument](2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md#the-upper-bound-from-cyclic-factors)
the ideal filtration gives an invariant generator with bound r+1.
The same argument works for arbitrary normal defect, using the
semilinear sections and scalar descent in the normal abelian
defect proof. Indeed I is invariant under its stabilizer T and
the whole ideal construction uses just submodules of sums of
the dual layers and projective epimorphisms onto them. These
are preserved up to isomorphism by the semilinear action too.

Now let p=2 and r_q≤3 for q≥4. Each odd-order group on at
most three variables over 𝔽₂ is monomial in coordinates over
𝔽₆₄, with the set of coordinate lines stable under the field
group. In dimension two this follows from |GL₂(2)|=6 and
diagonalizing the cyclic subgroup of order three over 𝔽₄.
In dimension three |GL₃(2)|=168 and the odd part is 21.
If the group has order three, diagonalize as before. Otherwise,
apart from the trivial group, it has a normal Sylow subgroup
of order seven by Sylow counting. This subgroup has three
distinct eigenlines over 𝔽₈, since the Frobenius orbit of
any primitive seventh root has size three. Its normalizer
permutes those lines. This proves the assertion. Over K=k𝔽₆₄
take the cyclic additive generators in those coordinates and
the radical truncations on E₂ if h>0. The tensor product of the
generators has the required invariances and the stated bound
by tensoring resolutions of split simples.

## Pairing cubic variables

The [symmetric cubic generator](2027-01-01-044302-a-symmetric-generator-for-two-cubic-variables-and-weight-two-hecke-blocks.md)
is invariant under coordinate permutations, separate nonzero
scalings and field twists in its chosen coordinates. It has
endomorphism global dimension three. It can be tensored on
several pairs with additive bounds: indeed its endomorphism
algebra has separable semisimple quotient when constructed over
a finite field, and we may construct it first over 𝔽₉, then
extend. We justify that this suffices over arbitrary extensions.
The generator over 𝔽₉ contains all compressed flag types over
that field and the extra module E. After extension its
endomorphism bound persists by separability of the semisimple
quotient. Its additive closure is invariant under the finite
coordinate changes used below, all defined over 𝔽₉, and under
the Frobenius action on 𝔽₉.

Identify the 𝔽₃-plane with 𝔽₉. Its invertible scalar
multiplications together with the map z↦z³ form a group of
order 16, a Sylow 2-subgroup of GL₂(3) since the latter has
order 48. The cyclic subgroup of order eight has two
eigenlines over 𝔽₉, permuted by the whole Sylow subgroup and
by the field group. Hence an arbitrary group of order prime
to three on the plane admits exactly the coordinate choice
we need, by Sylow conjugacy. This proves the C₃×C₃ assertions
for the Sylow case.

For arbitrary normal defect C₃×C₃ over a splitting field, the
reduction in the normal abelian defect proof gives a block of a
subgroup with image of order prime to three on P. In fact the
primitive block idempotents of kC_G(P) are already split so that
no semilinear stabilizer is needed in making this reduction.
The preceding invariant generator applies to that subgroup,
with scalar extension to k𝔽₉ and descent if needed. Transfer
through the same Morita equivalence proves the claim.

In rank r=2a+ε, ε∈{0,1}, the wreath product of the plane Sylow
subgroup with a Sylow 2-subgroup of Sₐ, together with a sign on
the last line if present, is a Sylow 2-subgroup of GLᵣ(3).
Indeed the 2-adic valuation of 3ⁱ−1 is one for odd i, and
three plus the valuation of j for i=2j, by successive
factorization of differences of squares. Summing gives
4a+ε+v₂(a!), as required. Take identical coordinates and
generators on the pairs and the ordinary cyclic additive
generator on a remaining line. The tensor product is invariant
and gives bound 3a+2ε. Comparison with the stated lower
bound gives the indicated equalities.

Finally the prime-to-three part of |GL₃(3)| is 32·13. If the
acting group has order divisible by 13 then its Sylow subgroup
of order 13 is normal, since the only divisor of 32 congruent
to one modulo 13 is one. Its three eigenlines over 𝔽₂₇ are
distinct, since three has order three modulo 13. The action
on them comes from conjugation on the cyclic group preserving
this triple of characters. Those characters have exponents
u,3u,9u modulo 13 for a unit u, so only multiplication by
1,3,9 can occur in the stabilizer. The acting group has order
prime to three and therefore preserves each line. Over a field
containing 𝔽₂₇ take any two lines for the cubic pair and the
third for the cyclic generator. In this case construct the pair
over 𝔽₂₇ to have invariance under all the required scalings.
The bound is five as claimed.
