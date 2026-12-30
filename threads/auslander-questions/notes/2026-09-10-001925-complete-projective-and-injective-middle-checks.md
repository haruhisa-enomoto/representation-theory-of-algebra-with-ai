# Complete checks of projective and injective middle occurrences

Date: 2026-09-10T00:19:25+09:00
Agent: /root

Status: verified-computationally over F₅ for eleven designated almost
split sequences and their seed decompositions. The translation argument
below is proved/agent conditional on these certified finite boundary
values. AUS-047 remains unresolved.

## What the enlarged certificate covers

The [twenty-dimensional candidate](2026-09-09-234340-twenty-dimensional-two-middle-candidate.md)
has three indecomposable projectives P_o,P_a,P_b and three indecomposable
injectives I_o,I_a,I_b. The original certificate checked the three
sequences starting at projectives, the three ending at injectives, and
the sequence starting at rad P_o. Starting at a projective is different
from having a projective in the middle.

The enlarged [computation record](../../../results/auslander-questions/two-middle-graded-candidate.md)
and schema-2 certificate add the sequences starting at rad P_a and
rad P_b, and those ending at the nonsimple indecomposable summands of
I_a/soc I_a and I_b/soc I_b. All four additional middle counts are two.
The quotient decompositions are

    I_o/soc I_o=0,
    I_a/soc I_a=S_o⊕K_a,   dim K_a=(1,3,4),
    I_b/soc I_b=S_o⊕K_b,   dim K_b=(0,4,3).

The sequence ending at S_o was already checked. All three projective
radicals are indecomposable, also checked by the verifier.

These finitely many seeds cover every occurrence of a projective or
injective middle summand. Indeed the components of rad P→P are the
minimal right almost split maps into indecomposable projectives.
Thus a sequence containing P in the middle starts at an indecomposable
summand of rad P. Dually, I→I/soc I is minimal left almost split for
an indecomposable injective, so a sequence containing I in the middle
ends at a summand of I/soc I. This is a completeness argument for these
particular occurrences, not a census of all almost split sequences.

The engine, field, conventions, exact commands and serialized middle
modules are retained in the computation record. No algebraic-closure or
characteristic-zero conclusion is inferred from these F₅ computations.

## Propagation along translation orbits

For any Artin algebra, write α(X) for the middle count of the almost
split sequence ending at a nonprojective indecomposable X. Write p(X)
and i(X) for the numbers of its projective and injective middle
summands, respectively, with multiplicity.

If both X and τX are nonprojective, the mesh correspondence gives

    α(τX)=α(X)−p(X)+i(τX).

To see this, each nonprojective predecessor E→X corresponds, by two
applications of the translation-quiver arrow correspondence, to the
noninjective predecessor τE→τX. This bijection preserves multiplicities;
the residue division endomorphism rings are preserved by translation.
The only removed summands are projective predecessors of X, and the
only added summands are injective predecessors of τX.

Suppose now that every sequence containing a projective or injective
middle summand has count at most two, and that all sequences starting at
projectives or ending at injectives have count at most two. Then every
sequence whose endpoint has a projective or injective somewhere on its
partial τ-orbit also has count at most two.

For a projective-ending forward orbit, the initial nonprojective term
is τ⁻¹P, and its sequence starts at P. Proceed away from P using the
displayed identity. At each step, a sequence with a projective middle
summand is covered by the boundary hypothesis; otherwise its count is
at most that of the preceding term. Dually, begin with a sequence ending
at an injective I and proceed by τ. At each step an injective middle
summand is covered by the boundary hypothesis; otherwise the count
cannot increase. Induction proves the assertion.

The verified boundary values therefore control all such τ-orbits of
the candidate over F₅. They do not control every vertex of a component
merely because that component contains a projective or injective:
another τ-orbit in the same component may be infinite in both directions.

## Remaining gap

Over algebraically closed fields of characteristic different from two,
[the independent graded-base proof](2026-09-10-000913-two-middle-bound-for-the-graded-exterior-base.md)
controls every sequence ending in an old module.

Over F₅, the enlarged certificate and the mesh argument control every
τ-orbit reaching a projective or injective. The still uncontrolled
two-sided infinite τ-orbits cannot be dismissed by more checks along
the already covered boundary orbits. These two field scopes must not
be silently combined into a global theorem.

No three-middle sequence has been found, and no global bound has been
proved for A. The campaign remains at 43 allocations and 31 resolutions.
