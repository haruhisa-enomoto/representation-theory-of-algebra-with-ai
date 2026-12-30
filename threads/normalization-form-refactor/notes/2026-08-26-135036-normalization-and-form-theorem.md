# The normalization and form theorem

Date: 2026-08-26T13:50:36+09:00
Agent: codex
Status: open; the submitted proof failed independent audit

## Audit correction

The independent audit found critical gaps in the dependency chain at Claims
18--23.  This assembly is preserved as the precise target and failed proof
attempt, not as evidence that the theorem is proved.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Theorem

Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra.  Put `P=ray(A)`.

1. The algebra `A` has a normed multiplicative basis `𝔅`, and

   ```text
   𝔅∩rad^n A(x,y)
   ```

   is a basis of every radical power.
2. If `char(k)≠2`, then `A≅kP`.
3. If `char(k)=2`, the ray category intrinsically determines a finite set
   `R(P)` of critical square folds.  For every subset `Y⊆R(P)` there is a
   representation-finite normed form `P_Y` with ray category `P`.  Every form
   with an identified ray category is relatively isomorphic to exactly one
   `P_Y`; without an identification, the isomorphism classes are

   ```text
   Aut(P) \ 𝒫(R(P)).
   ```

4. For an arbitrary, not necessarily basic, representation-finite algebra,
   the same basis and radical-layer statements follow by matrix-unit
   amplification of its basic algebra.  The form theorem classifies Morita
   classes through the basic algebra; literal nonbasic isomorphism also keeps
   the projective multiplicity vector.

## Proof

### Normalization

Choose the common zero-detecting representatives of Claim 3.  At one radical
order, Claims 7--8 move unrestricted contour correction into the relative
zero-product quotient, and Claim 14 reduces that quotient to primitive binary
relations.  The AR derivative is the path-rotation incidence system of Claim
15.  Endpoint-port contraction (Claim 13) and the carrier dichotomy (Claim
18) say

```text
distinct ports  ⇒  forbidden alternating ray chain;
repeated port   ⇒  one square fold.                         (1.1)
```

Thus every current layer has ordinary unit pivots and the exact fold block

```text
(b,z)↦(b+d−2c,z+εd)                                     (1.2)
```

of Claim 12.  Radical depth makes every cross-layer effect strictly upper
triangular.  Claim 2 therefore eliminates the complete finite system.

When two is invertible, every coordinate clears.  In characteristic two, a
critical fold leaves one zero/nonzero coordinate, moved by the `d`-change to
its seam and normalized to one.  This gives a normed multiplicative basis.
The nonidentity basis elements span the radical, and products of `n` of them
span `rad^n`; multiplicativity and linear independence give radical-layer
compatibility.  This is Claim 19.  With no residue, the multiplication table
is exactly the ray table, proving `A≅kP` when `2≠0`.

### Intrinsic characteristic-two coordinates

At a critical fold, let `b` be the cubic return coordinate and `z` the seam
coordinate.  Claim 20 uses the detector

```text
κ=b−z.                                                    (1.3)
```

Port transport changes `(b,z)` by `(d,d)` and the base-loop correction by
`(-2c,0)`.  Thus `κ` annihilates the characteristic-two correction
differential.  The primitive relation at one base belongs to its own
idempotent summand, and the detectors have Kronecker values on fold residues.
Therefore no mesh consequence kills or identifies the critical lines.  Their
bases form the intrinsic set `R(P)`, and the correction cokernel is the direct
sum indexed by this set.

### Construction and relative classification

For `Y⊆R(P)`, Claim 21 defines a partial-stem multiplication on the nonzero
ray basis:

```text
p⋆q=pq       if pq≠0;
p⋆q=pr_xq    if pq=0, x∈Y, and pr_xq≠0;
p⋆q=0        otherwise.                                  (1.4)
```

A least-support associator is another binary-cut rotation carrier.  The
dichotomy (1.1) excludes distinct ports and reduces a repeated port to the
local square.  The marked square is the exact basis-change form of the
associative cubic family in Claim 17.  Hence (1.4) is associative for every
subset.  It is radial and endpoint-trivial, so Claim 1 recovers ray category
`P`; its displayed ray basis is normed and radical-compatible.

Claims 19--20 normalize any form to one of these tables and show that the
subset is invariant under every isomorphism inducing the identity on `P`.
Thus the relative classification is the full power set of `R(P)`.

### Representation type

Claim 22 completes a critical fold and proves that its cubic line `kr³` is a
simple two-sided socle ideal.  The only finite local input is an exact
three-object completion census and a fixed 12-dimensional external-product
obstruction with a certified 30-dimensional indecomposable.  The global
change `β↦β+rβ` removes all seam contexts and changes only

```text
u=r²                 to                 u=r²+r³.          (1.5)
```

Forms differing at one site therefore have a common quotient by `kr³`.

Their radical projective rows over the quotient are equal away from the base
and are identified at the base by `r²↦r²+r³`.  Claim 23 applies the transpose
formula and the extension-orbit classification to obtain a
dimension-preserving bijection of indecomposable modules and an isomorphism
of AR translation quivers.  One toggle preserves finite type.  Starting with
the original representation-finite form and toggling the symmetric
difference proves that every `P_Y` is representation-finite.

### Automorphisms and nonbasic transport

Every `φ∈Aut(P)` preserves criticality and the intrinsic multiplication rule,
so it lifts to `P_Y≅P_{φ(Y)}`.  Conversely, rayifying any unmarked isomorphism
and composing with this lift gives a relative isomorphism; relative uniqueness
then forces the same orbit condition.  This proves the orbit formula by Claim
24.

Finally, if `B` is the basic algebra and

```text
A≅End_B(⊕_i(e_iB)^{n_i})ᵒᵖ,
```

tensor the normed basis elements of `e_jBe_i` with rectangular matrix units.
Their products are zero or one such element, and the `n`th radical layer is
the corresponding matrix amplification of `e_jrad^n(B)e_i`.  This proves the
last assertion. ∎

## Proof architecture

The complete argument has four conceptual moves and one bounded certificate:

```text
mesh rotation
  → distinct/repeated port dichotomy
  → filtered fold blocks
  → partial-stem forms and simple-socle toggles.
```

The bounded certificate is used only to promote the cubic projective shadow
to a global socle line.  No conclusion of the BGRS normalization,
multiplicative-basis, standardness, or form theorem is used as an input.

## Canonical implications

- The mathematical target of the campaign is assembled at `proved/agent`.
- The next and final campaign gate is an independent audit of the entire
  dependency closure, followed by correction of any defect it finds.
