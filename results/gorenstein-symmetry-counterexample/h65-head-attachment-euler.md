# Two ordinary H65 head attachments have an infinite right side

Date: 2026-10-10T06:27:12+09:00
Agent: /root
Status: verified-computationally for two exact rational matrix inputs.

Use the [non-product coefficient interface](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-062712-nonproduct-selforthogonal-coefficients-and-complete-seeds.md)
with B0=Γ=A25⊗k(1→2→3)^⊗4, L0=H65, and A=End_Γ(H65)^op.
The first inclusion is rad_Γ(H65)⊂H65. The second is the trace
Γ(1−e)ΓH65⊂H65, where e is old vertex1 and auxiliary vertex(3,3,3,3).
Their quotient dimensions are434 and3. The [module and right-action identifications](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-062924-h65-head-action-and-two-excluded-trace-quotients.md)
are constructing-agent inputs, not matrix verification.

Write C for the ambient Cartan matrix, G for the243×198 ordinary class
matrix, and E=GᵗC^(-t)G for the source-row endomorphism matrix. Let T
be the head class matrix. For the trace case retain only row240 of T,
with zero-based indexing. In either case put

    K_* = Gᵗ C⁻¹ (G−T) E⁻¹,
    [D Q0] = Tᵗ.

Both exact198×198 return matrices have determinant−5. Each dual quotient
seed is nonzero, so every power of K_* on that seed is nonzero over Q.
The complete forward test therefore proves an infinite right regular
injective dimension. This is permanent survival, not a bounded resolution
prefix. No conclusion about the left side is asserted by this certificate.

The radical seed first has entry35 at(0,2); the trace seed has entry3 at
(0,240). The exact staircase head terms and all65 auxiliary word heads
are reconstructed by the standalone program. It also reconstructs C,G,E,
checks the supplied inverse E⁻¹, and recomputes the determinant and seeds.
It performs only exact integer/rational matrix operations.

```text
uv run python experiments/gorenstein-symmetry-counterexample/h65_head_attachment_euler.py --output data/gorenstein-symmetry-counterexample/h65-head-attachment-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/h65_head_attachment_euler.py --verify data/gorenstein-symmetry-counterexample/h65-head-attachment-euler.json
```

Both generation and the separate verification passed. The deterministic
inputs require no random seed. The field is Q, despite the determinant
being an integer; no unverified specialization of H65 is asserted.

Backend: Python3.12.11, SymPy1.14.0. Run: 2026-10-10T06:23:58.207192+09:00.
Data: `data/gorenstein-symmetry-counterexample/h65-head-attachment-euler.json`.
SHA-256: `32beaa425a33aa5d5de7c0623fb7317cb229800e84f6c4fe1b51bb49f666d2d4`.
