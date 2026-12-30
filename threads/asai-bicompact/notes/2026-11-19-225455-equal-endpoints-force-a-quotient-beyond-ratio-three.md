# Equal endpoints force an incoming quotient beyond ratio three

Date: 2026-11-19T22:54:55+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the rational elliptic graph algebra let G restrict a native module to its four-arrow endpoints. Any failure on the two-length residues with the middle simple torsion satisfies both statements:

- Every subrepresentation of GN of dimensions (a,b) satisfies a≤3b.
- Some quotient of GM of dimensions (x,y) satisfies y>3x, possibly with x=0.

Consequently every coinduced outgoing submodule with positive sink and at least as many sources as sinks rules out a counterexample in this placement, even after enlarging both generators. This includes every positive-degree coinduced symmetric outgoing module used to cover the cyclic points. The incidence module without full fibres avoids this particular obstruction.

### A common open with equal endpoints

For any four-arrow endpoint representation Z let I(Z) have free first slots and C(Z) have full joint last evaluation. At equal source and sink dimensions n the canonical map I(Z)→C(Z) is square at the middle. Its invertibility is a nonempty open condition at every positive even n. At n=2 take two source vectors and two sink vectors t_X,t_Y. In each colour send the corresponding two-by-two array of corner values to its diagonal entries times t_i and zero off the diagonal. The four first slots of that colour then give the four independent last functionals over t_i, by the matrix-unit presentation. Take direct sums for all even n.

Suppose every endpoint quotient of GM satisfies y≤3x and every endpoint subrepresentation of GN satisfies a≤3b. The [rectangular Kronecker criterion](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md#a-rectangular-rank-calculation-on-a-kronecker-quiver) gives a nonempty open with Hom(GM,Z)=0 and another with Hom(Z,GN)=0, each after finite amplification at the equal ratio. Take a common even multiple. Both opens meet the preceding invertibility open in the irreducible affine parameter space. By the two adjunctions I(Z)≅C(Z) is a nonzero finite common orthogonal. Over ℚ a nonempty open in the affine parameter space has a rational point when the data are rational; a geometric finite witness also descends by restriction of scalars.

### The outgoing bound in the torsion placement of the middle simple

Use any endpoint subrepresentation S,B of GN. The middle is sink-cogenerated. Let q be the codimension of its saturated middle above B, let b₀ count its full sink fibres, and let a₀ count sources supported on those fibres. The proof of the [mixed-point placement](2026-11-19-222828-all-mixed-cyclic-elliptic-points-are-torsion-free.md#a-large-submodule-on-each-single-colour-quotient) gives a₀≤5b₀/3, 4q≥b−b₀, and 5(a−a₀)+4q≤16(b−b₀). These bounds used only compatibility, sink cogeneration and the necessary incoming endpoint quotient; none needs the chosen endpoint subrepresentation itself to have large ratio. Hence

    5a ≤ 16b−16b₀+5a₀−4q ≤ 15b−(20/3)b₀.

This proves the outgoing assertion. The equal-endpoint argument now forces an incoming quotient with y>3x. If the outgoing generator contained the coinduction of any endpoint subrepresentation with a≥b>0, the Euler pairing of this quotient with it would be xa+(y−4x)b>0. Coinduction would contradict compatibility. The same argument shows the incoming module has nonzero Hom into every coinduced module with one source and one sink.

In the other placement, when the middle simple is torsion-free, the incoming generator is source-generated. For any mixed elliptic corner line ℓ a map into the coinduced point with endpoint ℓ then lands in its generated mixed cyclic submodule, which is torsion-free by the placement theorem. Hence the endpoint Hom into this line vanishes and the Euler formula gives y≤3x on every quotient. The [free-first-arrow bound](2026-11-19-174530-free-first-arrows-inside-the-mixed-elliptic-bricks.md) already requires an outgoing endpoint of ratio greater than 16/5 there. Thus the two middle-simple placements impose different directions of endpoint excess.
