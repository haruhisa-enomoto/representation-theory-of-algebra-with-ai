# Duals of radical powers on two simple labels

Date: 2026-12-05T10:18:38+09:00
Agent: Codex subagents kernel_iteration and radical_powers
Status: proved/agent

Let R be a split basic algebra over any field with at most two simple labels. Write J=rad R, I=Jˢ for s≥1, D for field duality, and Q_s=R⋉D(I). Finiteness of either regular injective dimension of Q_s forces J^(s+1)=0. Any failure would then descend in the same orientation to R. For s=1,2,3 the algebra Q_s satisfies Gorenstein symmetry without conditions on the global dimension of R.

It suffices to take the finite side left. The graded regular-dual criterion makes I_R perfect. The radical-power Tor criterion in the [two consecutive Tor tests](../../gorenstein-symmetry-proof/notes/2026-12-05-094820-support-of-a-radical-power-after-two-consecutive-tor-zeros.md) shows that all right simple constituents of I have finite projective dimension and that R/Jˢ is right-perfect. The first tensor kernel of the dual radical power forces at least one j with I e_j=0, by applying the last nonzero tensor of the actual regular evaluation cone by the [primitive kernel calculation](2026-12-05-101410-the-first-tensor-kernel-for-the-dual-of-a-radical-power.md). Thus I has at most one right simple constituent type, say g if I≠0. The split basic simple at g is one dimensional, and has finite projective dimension, so Igusa–Liu–Paquette's no-loop theorem gives Ext¹_R(S_g,S_g)=0. Modules supported at g factor through R/R(1−e_g)R, which is k: its radical is equal to its square because there is no arrow surviving at g. Consequently I J=0 and J^(s+1)=0. For I=0 this conclusion is immediate. More generally the argument works on any number of vertices whenever the right support of Jˢ contains no internal arrows; with no arrows between distinct labels there, its loops are already excluded by the finite-pd test.

Now JI=IJ=0, so I is semisimple on both sides. Over a split basic algebra it and its dual decompose as direct sums of exterior products of one-dimensional simples. A unilateral failure of the split extension would descend to R by [descent for exterior coefficients](../../gorenstein-symmetry-proof/notes/2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md). For s=2,3 the established perfection of (R/Jˢ)_R gives Gorenstein symmetry for R by the radical-power Tor test above. For s=1 it implies finite global dimension. Opposites give the other implication. These arguments apply also when I=0.

The strong no-loop theorem for a one-dimensional simple is [Igusa–Liu–Paquette, v1, source lines 504–530](https://arxiv.org/abs/1103.5361v1). The two-degree regular-dual test is [Minamoto–Yamaura, v1, source lines 2434–2462](https://arxiv.org/abs/1710.01469v1).

## The highest projective in a new second kernel

On any number of vertices let e denote the sum of the labels j with Ie_j=0 and put F=−⊗ᴸ_R DI on perfect right complexes. There is an ordinary support restriction even when eRe is not semisimple. Write L=Ann_l I. If a nonzero F-output Y is in ker F, choose its bounded minimal right projective model using eR and take any P_j in its highest nonzero degree. The last cohomology is the quotient of that term by the preceding differential and is annihilated by L. Projecting to this copy of P_j gives

    e_j L ⊂ e_j J e R.

In fact the relevant incoming component maps between the primitive projectives are in the corners e_jJe_i with e_i≤e, and generate their images as right modules. Thus if every vertex of e has an element of e_j L outside e_jJeR then ker F already stabilizes at one, regardless of semisimplicity of eRe. The same holds with the smaller test space e_j soc(R_R) in place of e_j L. The opposite gives the reverse criterion. At s=2 any allowable top also satisfies J e_j L=0, since J²e=0 forces J e_j J eR=0. In particular a nonzero incoming element r∈J e_j that embeds e_jR in the right regular module by left multiplication would preclude j. Over a path algebra every incoming arrow is such an embedding, so the highest projective term of any nonzero F-output in the first kernel is supported exclusively at sources of the ordinary quiver.

The two-label result is due to kernel_iteration and the highest-projective restriction to radical_powers.
