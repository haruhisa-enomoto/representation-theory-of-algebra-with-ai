# The 75-dimensional pencil has only one nonzero Morita-context deformation

Date: 2026-12-02T05:49:00+09:00
Agent: Codex (finite_gluing)
Status: verified-computationally for the space of rational pairings, the compatible grading and the third syzygy. The consequences for all parameters are proved/agent.

Keep the diagonal algebras A,B and cross bimodules M=D(Be), N=D(eB) from the 75-dimensional pencil. Fix both bimodule actions and allow arbitrary products MN→A and NM→B over ℚ. The entire space of associative choices has dimension one. All nonzero choices are isomorphic. In both the zero and nonzero cases the left and right regular injective dimensions are infinite.

A direct calculation uses the 75 homogeneous corner-basis vectors in the two-sheet cover already constructed for the zero pairing. Write its multiplication as juxtaposition and the correction as d. Relative to the six idempotents, d can be nonzero only on composable pairs of crossings. Each output lies in the diagonal span with the prescribed starting and ending vertices. There are 282 scalar coordinates. Associativity is exactly

    d(a,b)c + d(ab,c) − a d(b,c) − d(a,bc) = 0.

The two nominally quadratic terms vanish because d always lands in a diagonal and vanishes on any pair with a diagonal input. Checking this equation on triples of positive-length basis elements suffices, since idempotent compatibility has already been imposed. Removing zero rows, duplicate rows and duplicate rows with opposite signs leaves 1,212 equations of rational rank 281. The generator has 30 nonzero structure constants, each supported on a distinct input pair. Its two images have dimensions one and 25. Scaling just one of the two cross bimodules identifies all nonzero parameters.

On the upper diagonal the image is ℚε. On the lower diagonal it is the full ideal of degree-one endomorphisms in the original grading deg ε=1, deg a=deg b=0. Indeed the old dual-number component of V is free of rank five, and these endomorphisms are exactly the matrices εM₅(ℚ), acting by zero on the f-component. Both image ideals square to zero. In the native basis the 25 independent lower outputs all contain the unique old degree-one arrow a6. The two source bimodules have unshifted weights zero and −1. The nonzero returns pair two inputs of weight −1 to an output of degree one. Hence give the two dual bimodules shifts three and zero and keep the old grading on both diagonals. This makes every multiplication homogeneous for every scalar parameter.

With t recording this grading, the Hilbert determinant is

    det H(t) = −2(3t³−5t²−t−1).

It is not reciprocal up to a Laurent unit: the absolute values of its first and last coefficients are 2 and 6. Finite injective dimension on either regular side would express the graded regular dual by a finite graded projective resolution on the opposite side, since the graded and ungraded minimal resolutions have the same finite length. Taking determinants would make det H(t⁻¹)/det H(t) Laurent with Laurent reciprocal. This is impossible.

The nonzero choice changes the actual simple-summand calculation. In the usual endomorphism orientation the third syzygy of the right injective at W still has dimension vector (2,0,2,0,4,4), but its top is now (2,0,0,0,0,0) and QPA finds no simple direct summand. The second syzygy of the L-injective is still the lower f simple. Thus the loss of the simple summand of infinite projective dimension reflects an actual change of modules, even though the same residual grading excludes both regular sides.

The [verifier and reproduction commands](../../../results/gorenstein-symmetry-counterexample/two-layer-pencil.md) cover the association equations, the grading and the change to the third syzygy.
