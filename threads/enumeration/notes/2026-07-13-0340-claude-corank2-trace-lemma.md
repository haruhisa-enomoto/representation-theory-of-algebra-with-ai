Date: 2026-07-13 03:40 JST
Agent: claude
Type: proof

# Corank-2 of R_I: the AR trace formula and mutual generation-dependence

Groundwork for the corank-2 law of R_I (the observed universal "53 =
C(10,2) + 8"), following T-I1's method (note 2026-07-13-0320). A
rep-finite artin algebra, X, Y ∈ ind A distinct, C = add(ind ∖ {X,Y}).

> **LEMMA (AR trace formula).** Let X be non-projective with
> Auslander–Reiten sequence 0 → τX → E_X --(φ)--> X → 0, and suppose
> Y occurs in E_X with multiplicity m ≥ 0: E_X = Y^m ⊕ E′,
> φ = (φ_Y, φ′). Then the trace of C in X is exactly
>
>     t_C(X) = im φ′ + φ_Y( (t_C(Y))^m ).
>
> PROOF. "⊇": E′ ∈ add C (no loops, T-I1), so im φ′ ⊆ t_C(X); and for
> any map g: Z → Y with Z ∈ C, the composite φ_Y ∘ g^m-placement lies
> in the trace. "⊆": every non-isomorphism Z → X with Z indecomposable
> factors through φ (right almost split); its Y^m-component has image
> inside (t_C(Y))^m componentwise when Z ∈ C. ∎
>
> **COROLLARY (mutual dependence).** If X is non-projective and
> X ∉ Gen(C), then Y | E_X (m ≥ 1) AND Y ∉ Gen(C). Dually for Cogen
> with the AR sequence starting at X. In particular, for a pair {X, Y}
> with ind ∖ {X,Y} image-closed and X, Y both non-projective and
> Gen-blocked, there are irreducible maps in BOTH directions between
> X and Y (a 2-cycle in the AR quiver).
>
> PROOF. If m = 0 or t_C(Y) = Y, the formula gives t_C(X) = im φ = X.
> So m ≥ 1 and t_C(Y) ⊊ Y, i.e. Y ∉ Gen(C) (Y ∈ Gen(C) would mean
> t_{C}(Y) = Y since Y ∉ C... precisely Y ∈ Gen C ⟺ t_C(Y) = Y). If Y
> is also non-projective, applying the lemma at Y gives X | E_Y —
> irreducible maps Y → X and X → Y. ∎

Consequences for the corank-2 count [q^{N−2}]R_I = #{pairs {X,Y} :
ind∖{X,Y} image-closed}: each member of the pair must fail Gen or
Cogen; Gen-failure of a nonprojective member forces the other member
into its AR middle WITH its own Gen-failure. So every counted pair is
of one of the types: (both ∈ P∪I — but note not every such pair
counts... a projective X fails Gen unconditionally, so pairs within
P∪I DO all count: each member fails its respective half
unconditionally, whence the C(|P∪I|, 2) base term — CAREFUL: a member
of P∖I must use its Gen-failure and a member of I∖P its Cogen-failure,
both automatic; ✓ all C(|P∪I|,2) pairs count); (X ∉ P∪I: then the
other member Y is an AR neighbour of X — Y | E_X with the trace
condition, or Y | E^X dually — and the observed universal corrections
(+8 at A5/D5 tails, +6 at D4, +4 at A4) count these AR-local special
pairs). The remaining work for the corank-2 THEOREM: evaluate the
condition im φ′ + φ_Y(t_C(Y)^m) ⊊ X in the four neighbour cases
(Y projective / injective / neither; Gen vs Cogen side), where t_C(Y)
recursion terminates in one step because Y's own failure is automatic
(Y ∈ P∪I) or mutual (2-cycle case; existence of 2-cycles in rep-finite
AR quivers to be settled — if none, the both-nonproj case is empty and
the classification closes). This is the sharp remaining piece; the
observed universality of the correction across orientations would then
follow from the orientation-independence of the AR-local data
involved.

## Proposed ledger changes

1. Frontier (corank-2 program): record the AR trace formula + mutual
   dependence corollary as proved/agent; remaining: the four-case
   evaluation + the 2-cycle question; target theorem
   [q^{N−2}]R_I = C(|P∪I|, 2) + (explicit AR-local count).
