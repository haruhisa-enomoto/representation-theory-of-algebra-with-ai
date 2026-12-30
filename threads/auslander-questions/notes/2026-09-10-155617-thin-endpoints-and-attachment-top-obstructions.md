# Thin endpoints and restrictions on attachment tops

Date: 2026-09-10T15:56:17+09:00
Agent: /root
Status: proved/agent, using the stated finite certificate for the thin forms

This continues existing allocation 43, AUS-047. The 28-dimensional
algebra A=B[N], vertex order (o,a,b,c), right-module convention, and
traversal-order path products are those in the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
The question still requires a global bound α(A)≤2. The local failure
α(S_o)=2 with rad P_o=N indecomposable was already proved.

## Every thin endpoint is controlled

A module is thin if each vertex space has dimension at most one.

**Theorem.** Over every field of characteristic five, a thin
indecomposable A-module with nonzero o-space is either P_o, S_o, or
has an indecomposable almost split middle term. The module P_o is
projective and α(S_o)=2. Every defined nonprojective member of the
τ-orbit of any such module has α≤2. Over an algebraically closed
field of characteristic five, α≤2 holds for every thin indecomposable
nonprojective A-module, including those supported on the old vertices.

**Proof.** The [thin-module classification](2026-09-10-021414-generated-parts-and-the-exceptional-thin-framing.md)
reduces a thin indecomposable with nonzero o-space, by isomorphism and
an algebra automorphism, to one of its 27 constant forms or to M_λ
with λ nonzero. That is a covering list, not a claim that its forms
are pairwise inequivalent under all automorphisms.

The certificate
`data/auslander-questions/three-graded-two-middle-candidate/thin-forms.json`
checks all 27 constant forms over F₅. Its numbering follows the table
in the classification note, expanding each j into 0 and 1:

| Forms | Endpoint | Number of middle summands |
|---|---|---:|
| 1 | S_o | 2 |
| 2–26 | The other nonprojective constant forms | 1 each |
| 27 | P_o | No ending almost split sequence |

Every seed, translate, and indecomposable middle summand has
endomorphism algebra with one-dimensional semisimple quotient over F₅.
Thus they remain indecomposable over every extension field. The
scalar-extension argument in the construction note applies: minimal
presentations and DTr commute with scalar extension, and the almost
split class remains the nonzero socle class under AR duality. The
computed sequences are therefore almost split after every extension
of F₅, with the same middle counts. Isomorphisms and twisting by
algebra automorphisms preserve those counts.

Each M_λ lies in the two-operator family after normalizing its two
invertible old arrows. [Claim 20's graded proof](2026-09-10-084150-two-operator-framings-have-indecomposable-middle-terms.md)
gives α(M_λ)=1 over every field, including λ=−1. This proves the
assertion for all thin modules with nonzero o-space.

Here is the τ-orbit extension. The complete finite boundary certificate
from the construction note bounds every ending sequence containing a
projective or injective middle summand. Write p(X), i(X) for the
respective counts in the sequence ending at X. When both terms are
defined and nonprojective, the translation identity is

    α(τX) = α(X) − p(X) + i(τX).

Away from the certified boundary, α is constant along consecutive
τ-iterates. When τX is outside the boundary and X is in it, the
identity gives α(τX)≤α(X)≤2. When X is outside and τX is inside,
it gives α(X)≤α(τX)≤2. Hence the bound propagates along the whole
defined orbit from the thin endpoint. For P_o, its orbit is already
covered by the projective/injective boundary argument. Finally,
Claim 18 supplies the old-endpoint bound over algebraically closed
fields of the stated characteristic. QED.

The numerical scope is the 27 F₅ forms. Arbitrary scalar extensions,
the parameter family, and the τ-orbit conclusion use the separate
arguments above; they are not inferred from a sample of parameters.
The [computation record](../../../results/auslander-questions/three-graded-two-middle-candidate.md)
provides commands and replay details.

## Repeated top simples obstruct the global bound

The local attachment obstruction in Claim 17 extends vertex by vertex.

**Proposition.** Let B be a finite-dimensional split basic k-algebra,
N a finite right B-module, and A=B[N]. Let S_j be an old simple whose
indecomposable injective envelope I_j over B is not simple. If

    r_j = [top N:S_j] ≥ 2,

then α(A)≥r_j+1. Consequently, for a self-injective B with no
semisimple direct factor, α(B[N])≤2 forces top N to be multiplicity-free.

**Proof.** The corresponding A-injective is
J_j=(Hom_B(N,I_j),I_j,evaluation), with socle (0,S_j). Its new-vertex
dimension is at least r_j≥2. It cannot be projective: indecomposable
old projectives have zero new-vertex dimension, and P_o has dimension
one there.

The r_j-dimensional subspace Hom_B(N,S_j) maps into the removed
socle. It therefore supplies S_o^r_j as a submodule of J_j/soc J_j.
Since S_o is injective, this submodule splits. The complementary
module has nonzero old restriction I_j/S_j. Thus J_j/soc J_j has
at least r_j+1 indecomposable summands. None is projective, since a
surjection from the indecomposable nonprojective J_j onto a nonzero
projective would split.

The standard injective-endpoint formula writes the almost split
middle ending at J_j as an injective summand plus τ(J_j/soc J_j).
This is the dual of Auslander–Reiten, *Uniserial functors*, Lemma 4.4,
whose source and use are checked in [Claim 17's proof](2026-09-09-232539-simple-quotient-reduction-and-local-extension-obstruction.md).
Translation preserves the number of the nonprojective quotient
summands. Hence α(J_j)≥r_j+1. For a self-injective B without a
semisimple direct factor, every I_j is nonsimple, giving the last
assertion. QED.

The nonsimple-injective hypothesis matters: a semisimple base with a
two-dimensional attachment gives the Kronecker algebra and does not
force a three-middle sequence. For the current candidate, top N has
two distinct simple types, so this obstruction does not reject it.

## Canonical implications and remaining work

Claim 17 is strengthened by the vertexwise obstruction. Claim 21
records the thin-endpoint theorem. The global bound for A remains
unproved, and AUS-047 remains unresolved; counts stay at 45 allocations
and 33 resolutions. The remaining class consists of larger proper
framings whose τ-orbits have not been connected to old endpoints,
coinduced endpoints, the complete boundary, the self-extension
framings, the two-operator family, or thin endpoints.

The two-operator family was already controlled by Claim 20 before
this checkpoint. A redundant M_1 probe completed and replayed; an
M_2 run was stopped with exit 143 before its decomposition completed.
Neither adds a new assertion. Their temporary mode was removed, and
their scratch record identifies the stopped session. No process from
that probe remains live. No new attack on an excluded pool was made.
