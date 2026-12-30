Date: 2026-09-09T12:10:30+09:00
Agent: /root/extension_criterion_audit

# Audit of bridge-one finiteness and the remaining minimality check

Verdict: PASS; proved/agent, not owner-checked.

Audited candidate:
[2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction.md](2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction.md).
The triangular matrix reduction, the ideal lattice of A(4,4,2), and the
conditional minimality reduction are correct. No substantive repair is
needed. The field can be arbitrary; modules throughout are finite-dimensional.

## Bridge-one module description and actual automorphisms

For A(p,q,1), the relations ab=0 and ab=bc imply bc=0 as well. Thus
the arrow map f:X→Y kills tX and has image in soc Y. Conversely any
k-linear map top X→soc Y, with t^pX=t^qY=0, defines such a module.
This verifies the asserted description in both directions.

Use column coordinates for top X and row coordinates for soc Y, with
the Jordan summands ordered by increasing length. A homomorphism
L_i→L_i′ can induce a nonzero map on top exactly when i≥i′: a
generator can have a nonzero constant coefficient in L_i′ precisely
when t^i kills it. Consequently an elementary source automorphism
sending the generator of a length-i′ summand to itself plus λ times
the generator of a distinct length-i summand, where i≤i′, induces
addition of λ times the shorter column to the longer column of f.
The map is well-defined, and its off-diagonal part squares to zero.
The use of inverse precomposition in a change-of-basis convention
does not change the permitted operations, since inverses are in the
same triangular group.

A homomorphism L_j→L_j′ can be nonzero on socle exactly when j≤j′.
For j≤j′, the elementary target automorphism

    y_j ↦ y_j+λ t^(j′−j)y_j′

maps the shorter socle vector to itself plus λ times the longer one.
It therefore adds the shorter row to the longer row of f. Again its
off-diagonal part squares to zero. In either group, equal-length
summands allow arbitrary elementary operations and invertible diagonal
blocks. All triangular coefficients are realized by the corresponding
module maps; their invertible diagonal blocks ensure an invertible
map on module top and hence an automorphism by Nakayama's lemma.

Thus both directions stated in the candidate are correct: shorter
columns can be added to longer columns, and shorter rows can be added
to longer rows. These are actual source and target module automorphisms.

## Pivot reduction and finiteness

Choosing a nonzero row of smallest length ensures that all other
nonzero entries of the pivot column occur in rows to which the pivot
row can legally be added. After clearing that column, the pivot row
is unchanged. Choosing within this row a nonzero column of smallest
length ensures that the pivot column can legally be added to each
other column having a nonzero entry in the pivot row. Since the
pivot column has already been cleared elsewhere, this second stage
affects no other rows.

At subsequent stages, operations on the remaining rows preserve old
pivot columns because all those rows are zero in those columns.
Operations on the remaining columns preserve old pivot rows for the
dual reason. The algorithm therefore terminates in a partial
permutation matrix, with no assumption about distinct summand lengths
or the field.

Each isolated pivot pairs one entire cyclic summand of X with one
entire cyclic summand of Y. The arrow sends its source generator to
the chosen target socle generator. Unpaired summands are pure cyclic
modules. This is an actual direct sum decomposition of the module.
An indecomposable module must be isomorphic to one of the p+q+pq
displayed nonzero pieces. It is unnecessary to prove that every
listed piece is indecomposable or that the list has no repetition.
The claimed finite bound on indecomposable isomorphism classes follows.

## Complete ideal lattice of C=A(4,4,2)

Every two-sided ideal J is the direct sum of its e_uJe_v corners,
since multiplication on both sides by vertex idempotents preserves J.
The diagonal algebras are k[a]/a⁴ and k[c]/c⁴, with ideals (a^i)
and (c^j), 0≤i,j≤4. Here exponent zero denotes the entire corner and
exponent four its zero ideal.

The bridge corner e₁Ce₂ has basis b,ab, with the left action of a
and right action of c both the same single nilpotent Jordan block.
Its stable subspaces are exactly (a^ℓb), 0≤ℓ≤2, with ℓ=2 denoting
zero. This remains true over an arbitrary field.

Multiplication of the first diagonal ideal by the bridge requires
ℓ≤i whenever i<2 and imposes no extra restriction when i≥2.
Multiplication of the bridge by the second diagonal ideal similarly
requires ℓ≤j whenever j<2. No reverse bridge corner exists. These
are all the compatibility conditions, exactly

    0≤i,j≤4, 0≤ℓ≤2, and ℓ≤min(i,j,2).

For admissible triples, ideal sums take componentwise minima and
intersections take componentwise maxima. Both results remain
admissible. The lattice is thus a sublattice of a product of three
chains, and is distributive.

The three nonzero lines ka³, kc³, and kab are two-sided ideals. They
are annihilated on both sides by the radical, directly from the
relations. If a nonzero ideal has a nonzero first diagonal corner,
it contains ka³; if it has a nonzero second diagonal corner, it
contains kc³. If both diagonal corners vanish, its nonzero bridge
corner contains kab. Thus the claimed list detects every nonzero
ideal and consists exactly of the three minimal nonzero ideals.

## Exact minimality reduction and its limit

Assume separately that C is representation-infinite. It is minimal
representation-infinite if and only if its quotients by each of the
three minimal nonzero ideals are representation-finite. Necessity
is immediate. For sufficiency, every nonzero ideal contains one of
these three lines; its quotient is a quotient of the corresponding
finite-type algebra. Inflation identifies modules of any quotient
with the full subcategory of modules annihilated by the quotient
ideal, so representation-finiteness passes to further quotients.

The three presentations are exactly

    C/(a³)=A(3,4,2),
    C/(c³)=A(4,3,2),
    C/(ab)=A(4,4,1).

The last quotient is finite by the proved bridge-one reduction.
Reversing arrows and exchanging the two vertices identifies
A(3,4,2)^op with A(4,3,2); the commuting relation transports the
bridge-truncation relation to the displayed convention. Finite-dimensional
k-duality preserves indecomposability and gives the same
representation type for opposite algebras. Therefore, conditional
on infinitude of C, its minimality is equivalent to the sole
remaining assertion that A(3,4,2) is representation-finite.

The candidate does not prove this remaining assertion or claim that
the reduction itself certifies minimality. Its separate infinitude
input was not audited here. No classification theorem, covering
result, literature input, or algebra computation is needed for the
claims that were audited. This report changes no canonical files
and produces no data outputs.
