# Five composition factors suffice for multiplicity-two tests

Date: 2026-11-18T15:41:43+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** In the scalar configuration test over every field, suppose both geometric tests are direct sums of configurations of multiplicity at most two. If the geometric coefficient E has ordinary composition length at most five over its action algebra, any common orthogonal of arbitrary positive multiplicity implies a finite one. The number of summands is unrestricted. If the coefficient has length six, each label on the extremal projective-line cycle of a hypothetical failure has at most one singular parameter. For a cycle with a two-fixed-point return, at least two distinct labels on any simple such cycle must then be singular. This includes positive characteristic.

## Strict inclusions between consecutive labels

Work over the algebraic closure and suppose the test fails. Choose the [projective-line cycle](2026-11-18-123424-projective-line-dynamics-for-multiplicity-two-tests.md) with [minimal incoming images and maximal outgoing kernels](2026-11-18-123915-a-single-multiplicity-two-test-excludes-projective-line-returns.md). Both kernel and image spaces vary generically on each label of this cycle. For a label C⊆E⊗k² write K_C(u) for its coefficient space of pure tensors at the line u, and I_C(v) for its image under evaluation by a functional killing the line v. Let

    J_C = span of the generic K_C(u),     H_C = intersection of the generic I_C(v).

Use any dense open where the two spaces are subbundles. Shrinking this open leaves both J_C and H_C unchanged, by closedness of containment in a fixed subspace. For u≠v one has K_C(u)⊆I_C(v), by evaluating pure tensors. Consequently K_C(u)⊆H_C for all u, and J_C⊆I_C(v) for all v, including singular parameters.

For any recurring lower label P the line configuration with coefficient H_P is torsion-free. Indeed an incoming functional image inside H_P would be contained in infinitely many distinct globally minimal images I_P(v), forcing them all to equal it. The [multiplicity-one cut](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md#the-cut-on-source-lines) now places H_P on the outgoing side. Dually, for every recurring upper Q the line configuration with coefficient J_Q is torsion. If J_Q were inside the kernel on one outgoing source line, infinitely many distinct globally maximal K_Q(w) would coincide with that kernel. The same cut places J_Q on the incoming side. It follows that

    J_Q ⊈ H_P      for every such upper Q and lower P.

Otherwise the two line configurations would admit a nonzero scalar map from torsion to torsion-free.

In an upper-to-lower transition Q→P the projective map is dominant and I_P(v)⊆I_Q(w). If equality held generically, their generic intersections would coincide, putting J_Q inside H_P. The containment is therefore generically strict. In a lower-to-upper transition P→Q the containment K_P(v)⊆K_Q(w) is likewise generically strict, since equality would identify their generic spans J_P and J_Q inside H_P. These conclusions concern the original pencil-containment cycle with extremal choices.

Write d for the composition length of E and k_C,j_C,h_C,i_C for the lengths of a generic K_C, J_C, H_C and a generic I_C, respectively. The generic lengths exist by constant vertex ranks after geometric Morita reduction to a basic algebra, where ordinary length is total vector dimension. Variation and the inclusions above give

    1 ≤ k_C < j_C ≤ h_C < i_C ≤ d−1.

For a lower P the preceding upper gives i_P≤d−2. For an upper Q the preceding lower gives k_Q≥2. Hence every cycle label has h_C−j_C≤d−5.

## Where a pencil can lose rank

For an arbitrary pencil C let C₀=C∩(J_C⊗k²). Its evaluation at every v surjects onto J_C. Indeed the pure tensors in C₀ at generic u≠v give all of J_C after taking their linear span. Hence K_C(v)∩J_C has constant composition class, and its generic value has length k_C. Since K_C(v) lies in H_C its excess over this constant kernel embeds into H_C/J_C.

In fact the sum of the excess lengths over all parameters is bounded by h_C−j_C. Let B be the image of C∩(H_C⊗k²) in (H_C/J_C)⊗k². Its pure coefficient space K_B(v) is exactly the image of K_C(v) in H_C/J_C. To lift a pure tensor of B at v, lift it first into C∩(H_C⊗k²). Its evaluation perpendicular to v lies in J_C. Subtract an element of C₀ with that evaluation, leaving a pure tensor on v. This proves equality. Choose a general line at which K_B=0. Projection along it identifies B with the graph of a map from a submodule of H_C/J_C to H_C/J_C. The other pure coefficient spaces are the eigenspaces for the distinct scalar parameters of this partially defined linear operator. They form a direct sum in H_C/J_C, as is seen by extending the operator linearly to the whole vector space. Each eigenspace is an R-submodule, so additivity of composition length gives the bound.

For d≤5 every cycle pencil thus has constant rank. A fixed point of the projective return then gives a proper self-subquotient in the bicompact heart by the projective-line theorem, a contradiction. Scalar extension and finite restriction give the claim over the original field. For d=6 the sum of excess lengths at a cycle label is at most one. Each of the two distinguished fixed points of a multiplicative return must meet a rank drop during the traversal. Their parameter values at each vertex are distinct. On a simple directed cycle each vertex occurs once, so the losses occur at different labels. [The simultaneous marks](2026-11-18-154047-all-projective-line-returns-in-a-recurrent-component-commute.md)

## Canonical implications

Claim 62 now reaches geometric coefficient length five for arbitrary sums of multiplicity-two tests. The proof also bounds the sum of the pencil defects on each recurring label in every coefficient length.
