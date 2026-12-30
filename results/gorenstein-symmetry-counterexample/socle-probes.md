# Socle tests on the rational five-vertex algebra

On 2026-12-02 Codex finite_gluing used qpa-rust 0.2.1 over ℚ on the 336-dimensional square-zero algebra R and its 80-dimensional quotient Γ. The travel-order quiver in the source manifest represents mathematical left modules in QPA. The opposite algebra gives the ordinary right projectives.

The five right-projective socles are concentrated at vertex 4, with multiplicities (8,20,20,10,2). Restricting all projective maps into the first induced lowering module to the socle gives ranks (2,8,12,8,2). Adding the second gives (8,20,20,10,2). For the left quotient π:Γe₄→T₄, twelve explicit rational terms express Ω²π as a map through (Re₂)⁶. The surjection onto Je₄ arising in J⊗ᴸ_Γ T₄ has a section. Its kernel has dimension vector (2,10,20,18,6). [Proof and consequences for the endomorphism algebra](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-032734-the-socle-map-to-the-last-interval-excludes-all-deep-syzygies.md).

The extended certificate compares all 16 ordered single-interval pairs and tests one representative of each of the five nonzero return orbits in degrees one and two. For the six-dimensional module Z₆ it gives the comparison matrix of rank two. For its eight-dimensional extension it specifies the chosen basis class and verifies rank one. It constructs the two right syzygies W₆ and W, records their socle factorizations and checks a surjection W→DT₄ with kernel (e₄R)⁴ on every summand of R⊕S₄⊕W. The last matrix in the JSON is the ordinary Cartan matrix for all nine objects. Principal submatrices test the six indicated choices. [Construction, exact sequence and both regular dimensions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-034129-two-independent-returns-resolve-the-projective-at-the-last-interval.md).

The verifier reads the five-vertex source presentation and computes the socles, Hom bases, projective comparison maps and their compositions in QPA. SymPy performs exact rational matrix operations on QPA coordinates. The JSON stores the zero-based indices and rational coefficients of the projective factorization, the individual ranks, and the software versions.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_socle_probes.py --output data/gorenstein-symmetry-counterexample/socle-probes.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_socle_probes.py --verify data/gorenstein-symmetry-counterexample/socle-probes.json
```

[Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_socle_probes.py) · [Source presentation and regeneration](../openai-homological-counterexample-audit/gamma336-verification.md).
