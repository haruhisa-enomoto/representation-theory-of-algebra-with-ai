# Durable claims on the mechanism of bounded self-extensions

### 1. A two-column obstruction over a central truncated polynomial ring

Status: proved/agent

Statement: Let A be finite-dimensional and free over a central k[t]/(tᵐ), m≥2, and set R=A/tA. For finite right R-modules U,V with Extⁱ_R(U,V)=0 for i≥2, the inflated modules satisfy dim Extⁿ_A(U,V)=dim Hom_R(U,V)+dim Ext¹_R(U,V) for every n≥1. In particular a simple U with bounded self-Ext over A must have some nonzero self-Ext over R in degree at least two.

Evidence:

- [The repeated rows of the change-of-rings spectral sequence](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md#why-cancellation-is-possible-in-a-central-nilpotent-extension)

Dependencies: none.

### 2. Simple-pair Ext under scalar deformation

Status: proved/agent

Statement: Scaling Tang’s central cubic parameter gives a flat family of dimension 387 over the affine line over any characteristic-zero field. Its zero fibre is k[t]/(t³)⊗R with R=A/tA, and its nonzero fibres are isomorphic to A. For vertex simples S_i,S_j set W=e_iFe_j in Tang’s graded Koszul algebra F and L equal to left multiplication by the i-th component of δx. Their Ext Hilbert series is Hilb(W)/(1−q) at zero and (1+q)Hilb(W/LW)+q²Hilb(ker L/im L)/(1−q) elsewhere.

Evidence:

- [Family and cochain calculation](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md)

Dependencies: extension-conjecture-proof:100 (Tang’s algebra and resolution).

### 3. Projective multiplicities after the last marked return

Status: proved/agent

Statement: In Tang’s characteristic-zero algebra the n-th minimal projective term for the right simple at 11 has multiplicities (1,2,3,3,2,1,0) at vertices (1,3,5,6,8,9,11) for every n≥9. The threshold is sharp.

Evidence:

- [Restriction of the six pairs to the seven coefficient spaces](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md#where-the-minimal-resolution-goes)

Dependencies: 2.

### 4. The regular module target and generalized Auslander–Reiten

Status: proved/agent

Statement: For Tang’s characteristic-zero A, let B=k[t]/(t³) and R=A/tA. A finite right A-module has finite projective dimension precisely when it is B-free. Every finite right R-module N inflated to A satisfies Extⁿ_A(N,A)≅Extⁿ_R(N,R) for n≥0. The marked simple S has infinite projective dimension and Extⁿ_A(S,S⊕A)=0 for n>10, so numerical GARC fails.

Evidence:

- [Restriction, change of rings and the GARC witness](notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md)

Dependencies: extension-conjecture-proof:100.

### 5. The syzygies are nonrigid and have infinitely many summand types

Status: proved/agent

Statement: Let S be the marked right simple of Tang’s characteristic-zero algebra. For every r≥0, ΩʳS has nonzero first self-Ext and vanishing self-Ext in degrees above ten. Its syzygies have bounded dimensions and involve infinitely many isomorphism classes of indecomposable summands. No ΩʳS is an ordinary ARC counterexample.

Evidence:

- [Restriction of the first extension and the obstruction to periodicity](notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md#why-passing-to-syzygies-cannot-produce-an-arc-witness-here)

Dependencies: 3, 4.

### 6. Arbitrarily late last extensions with bounded-dimensional targets

Status: proved/agent

Statement: For Tang's marked right simple S, write Yᵣ=ΩʳS. For r≥1 the last nonzero degree of Ext*(S,Yᵣ) lies in [r,r+10], and for r>10 the same bounds hold for the last self-extension of S⊕Yᵣ. Both families have bounded dimension. More generally, over a finite field any module M of infinite projective dimension with Extⁿ(M,M⊕A)=0 for n≫0 over a finite-dimensional algebra A has dim ΩʳM tending to infinity.

Evidence:

- [The resolution extension and dimension shifting](notes/2026-11-30-225618-moving-the-last-extension.md)

Dependencies: 3, 4.

### 7. Modular reduction gives exact syzygy periods and changes the Yoneda algebra

Status: proved/agent

Statement: For Tang's ordinary presentation in characteristic p≥5, the dimension is 387 and the marked simple has least eventual syzygy period 2p. Its self-Ext Hilbert series is h(q)(1+q^(2p+1))/(1−q^(2p)), for h(q)=(1+q)(1+q²+q⁴)(1+q³). The full Yoneda algebra of the semisimple quotient is finite on both sides over a polynomial subalgebra generated in degree 2p. It is left and right Noetherian in these characteristics and neither left nor right Noetherian in characteristic zero.

Evidence: [Specialization of the finite resolution and the comparison of degree 2p](notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md).

Dependencies: extension-conjecture-proof:100, gorenstein-symmetry-counterexample:20.

### 8. Truncated polynomial parameters over locally finite fields force eventual periodicity

Status: proved/agent

Statement: Let k be algebraic over a finite field and A finite-dimensional and free over a central k[t]/(tʰ) with h≥2 and gldim(A/tA) finite. Every finite right A-module has eventually periodic minimal syzygies, allowing the zero tail. Every module of infinite projective dimension has nonzero self-extensions in infinitely many degrees.

Evidence: [A bound from the two scalar Tor groups and descent to finite fields](notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md#a-restriction-on-changing-the-finite-field).

Dependencies: gorenstein-symmetry-counterexample:20.

### 9. A cyclic cover has a self-orthogonal simple with nonrigid Gorenstein-projective syzygies

Status: proved/agent

Statement: For the length-grading cover of Tang's characteristic-zero algebra modulo m≥9, the weight-zero lift L of the marked simple has infinite projective dimension, Extⁱ(L,L)=0 for every i>0, and nonzero degree-ten Ext into the regular module. For every r≥10, G=ΩʳL is nonprojective and Gorenstein-projective, with dim Ext¹(G,G)=1 and Extⁱ(G,G)=0 for all i≥2.

Evidence: [Weights in the ordinary and complete projective resolutions](notes/2026-12-01-093807-ordinary-and-stable-self-extensions-in-a-cyclic-cover.md).

Dependencies: 4, gorenstein-symmetry-counterexample:20.
