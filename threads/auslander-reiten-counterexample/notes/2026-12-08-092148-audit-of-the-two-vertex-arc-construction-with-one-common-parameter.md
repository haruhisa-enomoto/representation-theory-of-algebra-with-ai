# Audit of the two-vertex construction with one parameter in the common chart

Date: 2026-12-08T09:21:48+09:00
Agent: Claude Code (Claude Fable 5.2), independent audit requested by the owner.
Status: audit by reading. Claim 291 stays proved/agent. No error was found. The new mathematics is confirmed by hand: the two-vertex theorem, exceptionality after fixing the root operator, the equivalence on the square, and the dimensions 4,4,1. The passage to an ordinary algebra reuses the machinery of claim 290. Two steps specific to this variant are written only in outline and are not confirmed as written. The topological statements were not audited and are not used for the counterexample. No computation was run. Owner check is outstanding.

Owner direction (2026-12-08):

> Also, check some new proofs just arrived where "simplified" arguments are (claimed to be) constructed.

> So write two audit notes, one with original construction, one with new construction

Interpretation (agent): the new construction is the [two-vertex theorem](2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md) together with [the version with one parameter in the common chart](2026-12-08-075422-fixing-a-root-operator-removes-one-parameter-from-odd-cycle-orthogonality.md). The [companion note](2026-12-08-092104-second-audit-of-the-every-field-arc-counterexample-after-the-supplements.md) audits the original construction and the parts shared by both. "Confirmed" and "followed" have the meaning fixed there.

## What the new construction claims

Let C→U be a map of smooth dg categories, j the restriction, Pᵢ proper exceptional objects over U, and Nᵢ=jPᵢ. Assume the Nᵢ are orthogonal at unequal indices and Hᵢ=Ext*_C(Nᵢ,Nᵢ) is k in degree zero and zero in negative degrees. Assume a vertex evaluation r with rNᵢ=k. Then a glued category on the two vertex categories U⊗C and C⊗U has orthogonal objects Eᵢ whose endomorphisms are k plus, for each class of Hᵢ in degree q≥1, one class in degree 2−q.

For the odd cycles one takes U=S⊗S and C the union of S⊗R and R⊗S along R⊗R. In the one-parameter version, R=R₀⊗k[t], and S is obtained from R₀ by imposing K₊=P and then the two scalar relations h₊=uP and h₋=tP in this order. Then Hᵢ has reduced classes in degrees 3,4,5 of dimensions 4,4,1, and Eᵢ has reduced endomorphisms in degrees −1,−2,−3 of dimensions 4,4,1. The rest of the proof of claim 290 then gives an ordinary algebra with a one-dimensional simple counterexample over every field.

## The two-vertex theorem is confirmed

With V=RHom_C(jX₁,Y₁), Z=RHom_C(X₂,jY₂), the scalar tests B₁,B₂, and Vᵛ the dual of RHom_C(Y₁,jX₁), the gluing test is K=fib(V⊗B₂ ⊕ B₁⊗Z → Vᵛ⊗B₂).

- At unequal indices V, Z and Vᵛ vanish, so K=0, and the vertex Homs vanish. So the Eᵢ are orthogonal.
- At equal indices both vertex endomorphism complexes have cohomology H, the two summands of the source have cohomology H, and the target has cohomology DH in degrees ≤0. The map is (a,b)↦a−b on H⁰ and zero in other degrees. Hence H^qK=H^q⊕H^q for q≥1, H⁰K=k⊕D(H¹), and H^qK=D(H^{1−q}) for q<0.
- A positive class of the first vertex acts by composition on Z and by zero on the scalar factor; a positive class of the second vertex acts on V. So the endpoint map is an isomorphism onto H^qK in every positive degree. In degree zero it is (λ,μ)↦(λ−μ)φ.
- The long exact sequence gives Hⁿ End(E) = k in degree zero, plus D(H^{2−n}) for every n≤1. This is the stated rule q↦2−q. If H¹=H²=0, then H⁰=k and there is no positive class.
- The reduced classes have representatives with zero vertex components. Two such elements of a triangular algebra multiply to zero, so the algebra is formal with square zero. This is not needed for the counterexample.
- The term Vᵛ is given by a perfect bimodule, the dual diagonal of C extended along j. On proper arguments it computes the dual of the opposite Hom. The base change of this bimodule under a localization was confirmed in the first audit.
- The stabilization by an odd shift is correct: K has top degree 5 here, so a shift by an odd m≥7 adds only negative classes.

Without the target Vᵛ⊗B₂ the degree-zero cokernel would give a class in degree one. The target removes it. This is the point of the construction and it is right.

## Fixing the root operator is confirmed

- Attaching a root cell with differential ρ−λP adds one row in degree two, and the map from the old Ext¹ to this row is the derivative of ρ.
- K₊=P−c+k⁺+mD⁻¹A⁺. On the class with δc=−1 and all auxiliary data zero, the derivative of K₊ is 1. So the marks are exceptional after imposing K₊=P, in every characteristic.
- Each polynomial variable adds one class of degree one, and its own relation has derivative −1 on it. So the marks are exceptional over S. Over R=R₀⊗k[t] the self-Ext has dimensions 1,2,1, and unequal marks are orthogonal.
- As in the original construction, unequal marks are not orthogonal over S: the root cell adds a class in degree two. Orthogonality over C holds because each proper face has an R coordinate.

## The equivalence on the square is confirmed

The inputs are the insertion functor, its relative complex and the recovery of predecessors on R₀, all confirmed in the companion note. The new points are these.

- Insertion fixes K₊ exactly, so it is strict on the new cell.
- On a heart module of C every coordinate carries an action of H⁰S, so K₊=P, h₊=uP and h₋=tP hold in every coordinate. The two actions of u coming from different faces need not commute, and the proof does not use that they do.
- Relative complex. The row β↦βK₊,X−h₊,Yβ becomes β↦(P−h₊,Y)β, invertible because P−h₊ is inverted. The row α↦K₋,Yα+αh₋,X becomes, on the Koszul complex of t, homotopic to multiplication by K₋,Y+t_Y, which is inverted.
- Recovery. Since u commutes with r and t commutes with s, the two nonlinear equations give r(B₊−h₊)=0 and (B₋+tP)s=0. Inverting B₊−h₊ and B₋+tP gives r=s=0, and the predecessor is recovered as before. The actions of u and t restrict to it.

## The endomorphism dimensions are confirmed

Over C the self-Hom of Nᵢ is the fibre of H_R⊕H_R→H_R⊗H_R, so it is k plus (I⊗I) shifted by one, where I is the positive part of H_R. With dimensions 2,1 for I this gives 4,4,1 in degrees 3,4,5. The two-vertex theorem then gives 4,4,1 in degrees −1,−2,−3. With the original two parameters, I has dimensions 3,3,1 and the reduced classes of Nᵢ have dimensions 9,18,15,6,1 in degrees 3 to 7, as stated.

## The ordinary algebra

This part is inherited. It needs the orbit Eₙ, the insertion equivalence on the glued category onto a localization at compact cones, one finite window with both localizations, the lift of both adjoints, and the last two steps to an ordinary algebra. The status of each is in the companion note.

Two steps are specific to this variant and are written only in outline.

1. **Transport of the new gluing coefficient.** The two-vertex note gives one paragraph. The detailed bimodule argument in the supplement treats only the coefficient of the original construction and says so. I checked that the same argument applies term by term: V and Z by full faithfulness and the commuting square with j, the scalar tests because insertion fixes the root, Vᵛ by base change of the dual diagonal, and the maps by naturality. So I expect no difficulty. It is not written fully, so not confirmed as written.
2. **Finite cellular model and window for the new pair R→S.** S now has a new generator u of degree zero and the cell for K₊=P. The note says in one paragraph that the relative product construction still applies. I agree, but it is not written fully, so not confirmed as written.

## Not audited

- The identification of the endomorphism algebras with cochains of tori and of their join.
- The power substitutions and the statements about S³. I checked only the dimension count on cohomology: the restriction kills the class of the parameter and keeps the original class, so the image is k in degrees 0 and 3.
- The remark on affine schemes over a finite field is correct but is a side remark.

None of these is used for the counterexample.

## Is it a real simplification

Yes for the construction, not for the length of the proof.

- Each vertex uses four odd-cycle coordinates, down from nine. The factor with five coordinates and its separate coefficient disappear.
- Only one parameter is visible on the common faces.
- The glued objects have nine reduced classes in three degrees.
- The orthogonality and endomorphism calculation becomes a short general theorem.

The hard parts are unchanged: the insertion functor and its inverse on local modules, and the finite window with the lift of the adjunction. An explicit algebra is still not available. This does not affect existence.

## Canonical implications

Claim 291 keeps the status proved/agent. Its cohomological statements used for the counterexample are independently confirmed by hand reading. Its application to an ordinary algebra has the same standing as claim 290 after the second audit, minus two variant-specific steps that are written only in outline. Its topological statements are not audited.
