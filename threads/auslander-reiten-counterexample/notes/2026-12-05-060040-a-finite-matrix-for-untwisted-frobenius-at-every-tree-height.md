# A uniform finite matrix for an untwisted Frobenius on the tree orbit

Date: 2026-12-05T06:00:40+09:00
Agent: OpenAI Codex, graded-realization assignment.
Status: proved/agent, without independent or owner check.

Use the rooted spectral trees of [the accompanying construction](2026-12-05-050357-frobenius-on-rooted-spectral-trees.md). Write ℓ for the branching prime and k for the coefficient field. Assume char(k) divides neither ℓ nor ℓ−1. In particular ℓ=3, k=F₅ works. The untimed algebra is A, the positive Frobenius mapping torus is S, and Wₙ is its height-n module, n≥1. Put

    R = S ⊗ A ⊗ A,       Mₙ = Wₙ^S ⊗ Wₙ^A ⊗ Wₙ^A.

One can use tensor products of the three finite directed dg windows for this chart. Their filtered localizations commute and the product map is homological. Additional finite matrices below are inverted by derived universal localization; all Mₙ are local for every indicated matrix, so their existing derived Homs are preserved. The untimed Wₙ have scalar derived endomorphisms in degree zero only. The Künneth formula and the timed first factor consequently give RHom(Mₙ,Mₘ)=0 off the diagonal, and k in degrees 0 and 1 on it. The same construction transports arbitrary scalar twists of time on the first factor, on which all the following expressions are independent of this scalar.

In each tree factor, use the total position space Vₙ with basis vⱼ for j modulo N=ℓⁿ. The operators X vⱼ=v_{j+1} and U vⱼ=v_{ℓj} are present. Invert X and the matrix Θ of the tree note on each factor, obtaining also Y vⱼ=Σ_{a:ℓa=j}v_a, ℓ times the first coordinate of Θ⁻¹. Let r,i,d denote the root, live nonroot, and leaf projections. In the splitting Fourier basis f_α=Σⱼα^{-j}vⱼ, Y f_α=f_{α^ℓ}, and U f_α=Σ_{β^ℓ=α}f_β at a live point, including the root; U vanishes at a leaf. The root is the line of the vector v̄=N⁻¹Σⱼvⱼ. Use roots or vertex sums as finite idempotent corners; all rectangular maps below are between such finitely generated projectives.

## Reading exactly n iterations

On coordinate three set D=Y(1−r) and use the fixed root-to-leaf map

    L=d (1−Ui)⁻¹ (U−r)r.

Here Ui lowers the remaining distance from an internal node to the leaves, and is nilpotent on each height. Applying L to f₁ gives Σ_{ord α=N}f_α: the initial map supplies the first nonroot generation and successive Ui supply its descendants; each node has a unique parent. D sends a nonroot to its parent and kills the root. Hence

    r Dʲ L = 0 for j≠n,       r Dⁿ L = ℓⁿ⁻¹(ℓ−1) r.

The scalar is a unit in k. If T is any fixed matrix of operations on coordinates one and two (including a fixed finite state-vector multiplicity), the third-coordinate root corner of

    r (1−D⊗T)⁻¹ L

therefore acts as ℓⁿ⁻¹(ℓ−1) Tⁿ. The inverse exists on all Mₙ since D is nilpotent and acts on a distinct coordinate. Inverting also its root-corner scalar at T=1 removes the factor ℓⁿ⁻¹(ℓ−1). Thus one fixed expression with finitely many matrix inversions reads Tⁿ at every height. One can use the same clock independently on the output of a first read by composition. All the matrix inversions used for any fixed finite list of T may be made at once.

## Moving base-ℓ digits

On a single position factor put C_b=YX^{-b}/ℓ and S_b=XᵇU, 0≤b<ℓ. The operator C_b kills vⱼ unless j=ℓa+b. In that case it gives the uniform average of the ℓ basis elements with residue a modulo ℓⁿ⁻¹. On a uniform average of all residues extending a word of k low digits, S_b produces the uniform average of its extensions after adjoining new low digit b (when k<n). These conclusions follow by counting the ℓ preimages of U.

The operator Σ_b C_b⊗S_b transfers one low input digit from coordinate one to coordinate two. Starting from vⱼ⊗v̄, after n applications the first coordinate is v̄ and the second is v_{revₙ(j)}, the reversal of the n base-ℓ digits, including leading zeroes. More generally any deterministic finite carry transducer reading the low digits b and emitting digits b′ is implemented by Σ_{c,b} E_{c′,c}⊗C_b⊗S_{b′} on its finite state multiplicity, where c′ and b′ are its transition and output. Initialize a fixed state and sum the final states if no final constraint is imposed. The clock makes n applications one fixed rational matrix operation. A second n-step plain digit transfer in the reverse coordinate direction reverses the emitted digits back; the auxiliary factor returns to v̄.

For multiplication by a fixed positive integer a, start with carry c=0, emit b′=(ab+c) mod ℓ and take c′=⌊(ab+c)/ℓ⌋, with 0≤c,c′<a. Discarding the last carry computes modulo N. We obtain in the r₂r₃-corner the operation

    vⱼ ⊗ v̄ ⊗ v̄  ↦  v_{a j mod N} ⊗ v̄ ⊗ v̄

for all n. When a is prime to ℓ it is invertible at every Mₙ and its inverse can be adjoined in the same way. In particular taking a=char(k), or the Frobenius exponent used in S, gives the *untwisted position permutation* implementing the arithmetic Frobenius independently of the time operator of S.

This is a finite matrix construction on one enlarged finite derived chart. It does not assume that Frobenius is an entrywise linear operation on arbitrary modules. New polynomial relations on the old tree representations are not needed; the only extra operations after taking the tensor powers are derived matrix inversions already invertible on these modules. The construction by itself is a detector at the chosen corner. An exact adjoint kernel realizing the forward and backward transitions still has to be supplied.
