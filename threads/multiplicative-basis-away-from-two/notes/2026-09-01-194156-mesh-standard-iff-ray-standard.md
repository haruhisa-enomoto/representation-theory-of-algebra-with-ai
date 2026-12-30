# Mesh standardness is equivalent to ray standardness

Date: 2026-09-01T19:41:56+09:00
Agent: Codex
Status: proved/agent

## Statement

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field, in arbitrary characteristic, and put
`P=ray(A)`.  Let `Γ_A` be the polarized Auslander–Reiten quiver with its
scalar mesh relations.  Then:

1. `kP` is representation-finite;
2. there are equivalences

   ```text
   add k(Γ_A) ≃ gr_J(mod A) ≃ mod kP;
   ```

3. the second equivalence identifies the full subcategory on the projective
   vertices with `(kP)ᵒᵖ`;
4. the equivalences preserve the τ-sequences, so `A` and `kP` have isomorphic
   Auslander–Reiten quivers; and
5. `A` is standard in the mesh-category sense if and only if
   `A≅k ray(A)`.

Consequently, for the characteristic-two marked normal form `A≅kP_Y`,

```text
A is mesh-standard  ⇔  A≅kP  ⇔  Y=∅.
```

## Proof

Write `M_A=mod A`, let `J` be its categorical radical, and put
`G_A=gr_J(M_A)`.  The finite graded-mesh comparison obtained from Iyama's
strict τ-category results gives

```text
add k(Γ_A) ≃ G_A.
```

The τ-sequences of `G_A` have the same terms as the almost split sequences of
`M_A`, and its τ-projective objects are the indecomposable projective
`A`-modules.

Let `D_A` be the full subcategory of `G_A` on these projective objects.  The
projective ray-layer argument gives one homogeneous basis element of `D_A`
for every nonzero ray of `P`.  Products are zero exactly when their ray
products are zero; a nonzero product differs from the basis element of the
product ray by a nonzero scalar.  Induction through nonzero proper ray ideals
makes `P` mild.  The scalar ratios are therefore a multiplicative contour
function, and contour exactness removes them by rescaling the ordinary-arrow
basis.  Hence

```text
D_A ≅ (kP)ᵒᵖ.
```

Finite Auslander realization reconstructs the graded τ-category from its
τ-projectives:

```text
G_A ≃ mod(D_Aᵒᵖ) ≃ mod kP.
```

The left side has the same finite object set as `M_A`; thus `kP` is
representation-finite.  The realization equivalence preserves radicals,
minimal weak kernels and cokernels, and τ-sequences.  It follows that the
Auslander–Reiten quiver of `kP` is isomorphic to `Γ_A`.  This proves (1)--(4).

If `A≅kP`, the displayed equivalences give

```text
add k(Γ_A) ≃ mod A,
```

and restriction to indecomposables proves that `A` is mesh-standard.
Conversely, if `A` is mesh-standard, then

```text
mod A ≃ add k(Γ_A) ≃ mod kP.
```

Thus `A` and `kP` are Morita equivalent.  Both are basic, so they are
isomorphic.  This proves (5).

For a characteristic-two marked form, the marked-normal-form theorem already
proves `A≅kP` if and only if `Y=∅`; substitution gives the last equivalence.

## Relation to the current manuscript

The proof is already present in substance.  The theorem currently titled
“Representation-finiteness of the ray linearization” constructs
`D_A≅(kP)ᵒᵖ` and `G_A≃mod kP`, but records only representation-finiteness as
its conclusion.  The manuscript should promote the full conclusion, derive
the mesh–ray theorem from it, and state the equivalence of ray and mesh
standardness explicitly.  No technical argument needs to be reordered.

This route does not use the BGRS theorem that characteristic-two forms with a
common ray category have the same Auslander–Reiten quiver.  Rather, the
AR-quiver comparison follows from the graded τ-equivalence above.

## Evidence

- [Finite radical-layer graded mesh presentation](2026-08-28-221839-finite-radical-layers-and-graded-mesh.md).
- [Finite layered mesh lift and ray-grade additivity](2026-08-28-221132-finite-layered-mesh-lift-and-grade-additivity.md).
- [Finite Auslander realization](2026-08-28-222505-finite-auslander-realization-of-graded-category.md).
- [Standard ray fiber is representation-finite](../../multiplicative-basis-characteristic-two/notes/2026-08-29-221031-standard-ray-fiber-is-finite.md).
- Current manuscript proof, especially the graded mesh comparison, products and categorical ray degrees, finite realization, and representation-finiteness theorem.

## Canonical implications

- Strengthen Claim 11 in this thread from the one-way mesh–ray comparison to
  the all-characteristic equivalence of mesh standardness and ray
  standardness.
- The characteristic-two marked form is mesh-standard exactly when its marked
  set is empty; this is self-contained and does not require a literature
  theorem about shared Auslander–Reiten quivers.
- The former statement that AR-quiver comparison was deferred must be narrowed:
  local classification of arbitrary marked forms remains deferred, but the
  comparison of a representation-finite algebra with its ray linearization is
  already a consequence of the proved graded τ-equivalence.

