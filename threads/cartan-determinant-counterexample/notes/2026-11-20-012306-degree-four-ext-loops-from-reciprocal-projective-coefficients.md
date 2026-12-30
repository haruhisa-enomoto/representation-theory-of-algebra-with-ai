# Degree-four endpoint loops through a right-projective coefficient

Date: 2026-11-20T01:23:06+09:00
Agent: /root/endomorphism

Status: proved/agent, unaudited. The small physical word census has been verified computationally at the stated endpoints. Work over a split field and use the dual cobar convention of the pentagon. Let J be the radical of its monomial algebra B. The simple arrow from a vertex is labelled by its sign ± and color 0,1; like signs give legal dimers precisely for unequal colors, and +− is legal while −+ is forbidden. Every path of length three vanishes.

Consider any two-degree coefficient bimodule K which contains m direct summands A=S₄⊗e₂B. Suppose the remaining bimodule has b independent simple-top coordinates at (2,4), in the quotient K_core/(JK_core+K_core J). For every compatible ternary class, the endpoint algebra Ext_R(S₄,S₄) contains a free graded subalgebra on at least mb−254 generators of cohomological degree four when this number is positive. In particular, the 25 arms and 12 reciprocal core tops of the right-rotated 54-arm unit force

    dim Ext_R^(4n)(S₄,S₄) ≥ 46ⁿ   for every n≥1.

The four modified far differentials have the stronger bound 96ⁿ, for arbitrary classes on all arms. Before these four modifications the displayed twelve differentials give 140ⁿ. The universal bound only uses the number of reciprocal tops. The four modified old quartics are from the note 2026-11-20-005656 on shared far actions.

## Lifting the first two coefficient letters

The ordinary dual cobar O is the tensor path algebra on primitive arrows a and dimer letters y_ab, all of cohomological degree one, with da=0 and d y_ab=ab. Every dual coefficient letter has cohomological degree two. A dual core top U:2→4 has dU=f_U purely in O because it annihilates both radical action images. Its ordinary cohomology class can be normalized wordwise; the change of U by a purely ordinary degree-two cochain realizes a change of representative. In the dual of a fixed projective arm let Z:4→2 be its top and Z_a,Z_ab the letters for its path-basis components at a and ab. By the invisible-simple-top theorem for right-projective coefficients, dZ can be made zero by subtracting a purely ordinary degree-two cochain. Briefly, extending a projected top class by each possible succeeding arrow is required to vanish by the first-radical action. For any physical terminal arrow of a word choose a successor of the same sign and color, making their bond forbidden. Appending that successor injects the ordinary cohomology of this flattened word, since no legal dimer crosses the seam. Thus the projected top class is zero. This applies separately to all m arms regardless of their third classes or multiplicity.

Use signs for the dimer component such that

    d Z_a = Z a + t_a,
    d Z_ab = Z_a b − Z y_ab + t_ab,

where t_a,t_ab are purely ordinary. The sign choice amounts to the suspension convention and normalization of the path-basis component. The relative signs between Z_a b and Z y_ab are forced by d²=0. The right projective path basis has exactly these two decompositions at ab; the left radical action is zero. Changes already made on Z only affect the purely ordinary terms. The same formulas work in characteristic two.

Write h_abc=y_ab c+a y_bc when both dimers are legal, so dh_abc=0. There are three identities in the full cobar:

    Z (abc) = d(Z_a b c) − t_a b c,
    Z (a h_bcd) = d(Z_a h_bcd) − t_a h_bcd,
    Z (h_abc d) = d((Z_a y_bc−Z_ab c)d) + (t_ab c−t_a y_bc)d.

They follow by the signed product rule. In the first row abc denotes an old cubic of singleton arrows. All homogeneity degrees shown are cohomological, not flattened arrow lengths.

For each pair (Z,U), begin with ZU, whose differential is Z f_U. Expand f_U in normalized cubic and quartic representatives and subtract the respective one-coefficient primitives in these identities. The remaining differential is a closed element of ordinary degree five. The support of its flattened physical words ends in bc for a cubic, bcd for a quartic a h_bcd, or cd for a quartic h_abc d. Taking the class of this remaining differential in ordinary H⁵(O) gives a linear obstruction map on the mb-dimensional space of pairs. Every vector in its kernel gives a cocycle by subtracting one further purely ordinary primitive.

There is a dg projection sending all ordinary letters to zero and all unselected coefficient letters to zero while retaining Z and U in the free tensor path algebra with zero differential. Every differentiated generator contains at least one ordinary letter. The changes of generators and the added primitives do not change the image of a lifted vector: it is just the original linear combination of ZU. Independent vectors in this space yield freely independent generators, since concatenation identifies their n-fold tensors with a subspace of the freely based words (ZU)ⁿ. This proves simultaneous survival and the stated exponential consequence, rather than just a fourth-degree vector-space estimate.

## The endpoint count

At offset +2 the complete ordinary third classes of a simple-top coordinate have these possible physical words:

| Signs | Number | Representatives / permitted suffix |
| --- | ---: | --- |
| −−− | 2 | Equal colors throughout. The suffix consists of two identical negative arrows in sign and color. |
| ++−+ | 8 | h_abc d; the last two signs differ. |
| +++− | 8 | h_abc d or a h_bcd, as permitted by the mask; the last two signs differ. |
| −+++ | 4 | a h_bcd; the last three signs are positive and their colors alternate. |

Indeed the three-arrow mask must have no legal bonds and the four-arrow mask is 110, 011 or 111, in the normalized third-class computation. The endpoint rules and color counts give this table. The two-letter monomials in any representative of a legal triple term have the same expanded word.

The ordinary obstruction begins and ends at old vertex 4. Its cohomology separates by flat physical word. The following counts are disjoint:

| Flattened length | Last sign changes | Alternating positive last three | Equal negative last two | Other |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 0 | 0 | 2 | 2 |
| 6 | 112 | 4 | 32 | 56 |
| 7 | 48 | 40 | 16 | 72 |
| Total | 160 | 44 | 50 | 130 |

For reproducibility, on a given ordinary word list its runs of legal bonds, of lengths l. The open word complex consists of all disjoint legal dimers and is the augmented independent-set complex of that union of paths. A single run has zero reduced homology for l=1 modulo 3. For l=0 or 2 modulo 3 its reduced homology has rank one and its loss in cobar degree is floor((l+1)/3). One proof is to cover the independence complex of the path by deletion and star of its penultimate vertex: the deletion is a cone at the last vertex, the star is a cone, and the intersection is the independence complex three vertices shorter. This gives a suspension recurrence with initial lengths 0,1,2. Disjoint runs give a join, so the losses add. The sum of l+1 over the nonempty runs is at most the physical length n. Hence a nonzero word has degree at least ceil(2n/3); only n=5,6,7 can contribute in degree five. The finite replay enumerates the signed colored words of those lengths having displacement zero. The growth conclusion is independent of characteristic.

The full obstruction space is contained in the first three columns of suffix types, so its rank is at most 254. With the displayed core classes before the four modifications only the first column occurs; with the modifications the four extra terms ℓ h_p introduce only the second column. Thus the three bounds follow immediately. For a smooth variant with twelve unchanged reciprocal top dimensions one must reduce the count of (4,2) arms to at most 21, or at most 17 while the four displayed modifications are fixed. Any other direct sum coefficient choices and classes leave the proof unchanged under its stated hypotheses.

Run `uv run python experiments/cartan-determinant-counterexample/verify_five_site_projective_arm_loops.py`. The finite output records the endpoint counts.

For any pentagon arm x→y, let d=x−y modulo five, let b count the reciprocal core tops, and let m count those arms. The same argument with arbitrary compatible top classes gives the following complete table. The columns count possible old obstruction words in degrees of flattened length 5,6,7. For each legal quartic choose the representative a h_bcd if the two terminal bonds are legal, and h_abc d otherwise. This minimizes the suffix length ambiguity. A mask 111 permits either; their difference is an ordinary coboundary. Enumerate by matching the suffix of the fifth-degree old word against the resulting list of two- or three-arrow suffixes of degree-three words of displacement d.

| d | Length 5 | Length 6 | Length 7 | Capacity D_d |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | 160 | 88 | 250 |
| 1 | 4 | 72 | 64 | 140 |
| 2 | 2 | 148 | 104 | 254 |
| 3 | 4 | 184 | 112 | 300 |
| 4 | 2 | 136 | 72 | 210 |

In each case mb>D_d implies a free tensor algebra on at least mb−D_d degree-four endpoint loops. The table only uses the old quiver, the direct right-projective copies, and the reciprocal top dimension of the remaining coefficient. Excluding arm-to-arm returns over B does not affect these pairs through the core.

An opening need not end where it started. For fixed endpoints x,z consider all ordered pairs of a right-projective arm x→y and a core top y→z; retain any subset of these input pairs. Carry out the preceding lifts independently. Count the union of supported flattened ordinary degree-five words from x to z, using the suffix lists of the selected core tops; for unspecified cochains use all third-class suffixes of displacement z−y. The number of pairs minus this union size gives a lower bound on independent lifts from x to z. Such lower bounds can be used simultaneously for all endpoints, since the free projection has separate path spaces at endpoints. Multiplication embeds the tensor path algebra on the selected fourth-degree generators, for exactly the same flattening into ordinary formal monomials ZU. A directed cycle in the resulting lower-bound graph obstructs smoothness even when every diagonal bound vanishes.
