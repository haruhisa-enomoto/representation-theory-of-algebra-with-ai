Date: 2026-07-13 04:30 JST
Agent: claude
Type: proof

# Theorem T-I2: the corank-2 law of R_I

Completes the arc of notes 2026-07-13-0340/0405. A rep-finite artin
algebra, N = #ind, P/I = projectives/injectives, C_{X,Y} =
add(ind ∖ {X,Y}); E_X (E^X) = the AR middle ending (starting) at X.

> **THEOREM T-I2.** [q^{N−2}] R_I(A;q) = C(|P∪I|, 2) + #S_gen + #S_cog
> + #S_C, where the disjoint classes are:
>
> S_gen = pairs {Z, X}, Z ∈ P∪I, X ∉ P∪I, such that X is Gen-blocked
>   in C_{X,Z}; by the AR trace formula this holds iff Z | E_X (an
>   irreducible map Z → X) together with the explicit trace condition
>   — for Z projective (the only case occurring in any census):
>   X ∉ Gen(E′_X ⊕ rad Z), a one-step condition since t_C(Z) ⊆ rad Z
>   is then exact.
> S_cog = the dual class (Z | E^X, X Cogen-blocked).
> S_C = pairs with BOTH members outside P∪I. Any such pair carries
>   irreducible maps in both directions, and by the no-sectional-
>   cyclic-paths theorem of Bautista–Smalø both members are
>   τ-PERIODIC OF PERIOD ONE (X ≅ τX, Y ≅ τY) with mutual AR middles,
>   and additionally the joint least-fixpoint of the two-variable
>   trace system must be proper on both coordinates.
>
> In every verified census S_C = ∅ — including the self-injective
> cyclic Nakayama algebras, which are saturated with τ-period-1
> modules and genuine 2-cycles (k[x]/x³ has M₁ ⇄ M₂ both
> non-projective, yet the fixpoint fills and the pair does not count).
> CONJECTURE: S_C = ∅ for every rep-finite artin algebra, i.e.
>
>     [q^{N−2}] R_I = C(|P∪I|, 2) + #S_gen + #S_cog.

STATUS. The decomposition and the S_gen/S_cog characterizations are
proved/agent (trace formula + mutual-dependence, note 0340; the
one-step evaluation for Z projective uses t_{C}(Z) = ⊕(non-X summands
of rad Z) ⊕ t_C(X)^r with r = 0 in all observed cases). The
Bautista–Smalø constraint on S_C is a literature-standard cite (exact
source check pending for proved/literature). S_C = ∅ in general is
open; it is the only gap between the displayed formula and full
proved/agent status.

VERIFICATION (recorded, `experiments/enumeration/ri_corank2_check.py`
+ paired artifacts): 22 algebras — all A₃–A₅ orientation classes,
linear Nakayama truncations, and five cyclic Nakayama algebras
including the τ-periodic self-injective ones — every special pair has
exactly one member in P∪I, on the failure side with the irreducible
adjacency and partner blockage the theorem asserts; zero exceptions.

INTERPRETATION OF THE ROUND-4 DATA. The universal "corank-2 = 53"
across D5 orientations and non-linear A5 decomposes as C(10,2) + 8
with 8 = #S_gen + #S_cog counted by AR-local data (P/soc-type and
soc-quotient-type neighbours avoiding P∪I); the orientation
sensitivity at the linear/Boolean edge (6, resp. 0, special pairs) is
exactly the collision of these neighbours with P∪I. The corank-2
law is thereby an AR-quiver-local statement, as the corank-1 law
(T-I1) was — supporting the extreme-coefficient program for R_I
(ledger rows 17/19) one level deeper.

## Proposed ledger changes

1. Row 21 → add T-I2: statement as above; decomposition +
   characterizations proved/agent; S_C = ∅ open (Bautista–Smalø
   constraint recorded); verification 22/22.
2. Frontier: prove S_C = ∅ (the period-1 fixpoint question); corank-3
   next (the 200-universality); source-check Bautista–Smalø.
