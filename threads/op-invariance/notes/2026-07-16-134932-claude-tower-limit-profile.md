Date: 2026-07-16T13:49:32+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The tower limit profile (proved) and the corner's final shape

## Limit-profile lemma (proved)

In the base-case tower (`2026-07-16-134732`), write
`Y_n = (+)_S S^(a_n(S))` over the finitely many indecomposables.  Any
accumulation point `alpha` of `a_n / n` satisfies, exactly:

    sum_S alpha(S) . dvec(S) = dvec(Y)                (dimension),
    sum_S alpha(S) . u_S     = u_Y                    (trace averaging),
    [Z, T_Y] <= sum_S alpha(S) [Z, S] <= [Z, Y]  for all Z
                                                (Hom-profile sandwich),

with equality on `E` throughout.  (The upper bound uses
`delta_n <= n delta`, the lower `T^n <=_Hom Y_n`; trace averaging
applies `H_EE^{-1}` to the `E`-rows.)  So the tower manufactures a
nonnegative rational solution `alpha` interpolating between the fake
trace and the violation, with the violation's own trace as the exact
average of its summands' traces.

## Where this leaves the corner

The non-rigid corner now demands a configuration carrying
simultaneously: a non-rigid violation, the full numerical package, and
a rational Hom-profile interpolant `alpha` as above.  The remaining
collision candidates: (i) integrality — `alpha` arises from integer
towers, and unimodularity forces integral traces; periodic Hom-columns
(as in `k[x]/x^2`, where the package indeed breaks at `H_EE = [2]`)
suggest interpolants force non-integral or non-unimodular data; (ii)
the interpolant collapsing to `alpha = e_Y` and the tower then living
inside `add(Y)`-self-extensions, where stable-endomorphism finiteness
(rep-finite local algebras are self-injective Nakayama-like) may close
it.  Both are sharply-posed finite questions; neither is resolved in
this note.

## Honest position

Proved today on this gate: the criterion's exactness scope, the defect
identities, the E-exact Zwara sandwich, non-rigidity of violations
(directed case as corollary; rigid-world base case closed), tower
persistence, and the limit profile.  Open: the two collision candidates
above (non-rigid corner), the `N'`-induction, and the valid-mesh
reciprocity.  These are the campaign's remaining fronts.

## Proposed ledger changes

- Record the limit-profile lemma at `proved/agent`; the corner's open
  collisions (i)-(ii) replace the bare tower-arithmetic phrasing.
