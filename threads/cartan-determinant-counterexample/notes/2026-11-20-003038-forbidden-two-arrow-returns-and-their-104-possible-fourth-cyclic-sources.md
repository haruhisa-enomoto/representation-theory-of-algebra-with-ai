# Five ordinary sources per protected color pair in cyclic degree three

Date: 2026-11-20T00:30:38+09:00
Agent: /root/dg and /root
Status: proved/agent over ℚ, unaudited.

Let B be the two-color five-site monomial algebra with J³=0, equal-sign bonds legal exactly on different colors, +− always legal and −+ always forbidden. For any finite B-bimodule K and any third class put D=B⊕K[1]. Write T=K/(JK+KJ) for the semisimple bimodule top. At x fix a negative arrow b_α from x to x−1 and a positive arrow a_β back to x. Define

    p_(x,α,β) = dim image in T_xx of
                  { v∈K_xx : v b_α=0 and a_β v=0 }.

Then, without any symmetry assumption on K or its operations,

    dim HC̃₃(D) ≥ ∑_(x,α,β) max(0, p_(x,α,β)−5).

All homology groups here are relative to the primitive idempotents. The bound applies after identifying the paired far producers in the [localized construction](2026-11-20-002624-two-missing-one-sided-socles-and-full-low-cyclic-detection-on-a-negative-unit.md) and giving each of the eight merged far tops both color actions. It gives **at least 132 independent third cyclic classes for every third class** on that merged bimodule, or on the original isolated-pair version. Adding passive far cells or changing the ternary readings on those cells does not affect the bound.

## Protected primitive-arrow coordinates

Choose representatives v of independent elements in the specified image for fixed x,α,β. Their degree-three cyclic words [v|b_α|a_β] in D are strictly closed, since the two exterior actions on v vanish, the product b_α a_β is zero, and there are only two ordinary blocks. Quotient the coefficient by JK+KJ, sending D to the square-zero extension with coefficient T and projected cocycle. In the kernel of its cyclic projection to B fix the coordinates [t|b_α|a_β] using the primitive tails and a marked coefficient at x. These coordinate functionals vanish on every boundary within this kernel. Producing t by a radical action is impossible for semisimple T, and producing a primitive arrow as a product of two radical inputs is impossible. A ternary face cannot map a word already containing a coefficient to another one-coefficient word. Thus the maps given by projecting the displayed cycles have joint rank ∑p_(x,α,β) in the homology of this kernel. Factors with different colors or sites are on distinct cyclic word summands because the unique coefficient fixes the root.

For detecting these coordinates one may choose the usual [flattened-word representative](2026-11-20-000524-third-hochschild-classes-on-monomial-radical-cube-zero-algebras.md) of the *projected* semisimple cocycle: in a given endpoint type its nonzero ordinary third classes have only length three or four. In the diagonal block there is no three-step old return to x, so only length four occurs. Changing to these representatives preserves the projection to B and the one-coefficient homology comparison. More concretely the gauge correction on a chain [t|b|a] could replace the two ordinary inputs by another coefficient. It has no effect on the primitive-pair coordinates in the one-coefficient quotient. Thus every old connecting source contributing to such a coordinate must have expanded length exactly six.

## The five predecessors

A closed six-arrow word has three arrows of each sign. Its ordinary degree-four sector is the reduced degree-zero cohomology of the independent sets of legal cyclic bonds. At least a −+ bond is forbidden. The independence complex is connected whenever the legal positions split into at least two runs, since in that case it is a join of at least two nonempty complexes. If there is only one run, it has length at most five, and gives nonzero reduced degree-zero cohomology exactly at lengths two and three, of dimension one in either case. For lengths one, four and five the independent-set complexes are connected. This rooted calculation descends to signed cyclic words over ℚ. All surviving words described next have a unique positive run and are primitive.

Each +− transition is legal and different +− transitions are separated by a forbidden −+ transition. Thus the word must have signs +++---. Its single legal run contains the central +− transition, together with r consecutive legal equal-sign bonds immediately preceding it and s consecutive legal equal-sign bonds immediately following it. The ordered pair (r,s) is one of

    (1,0), (0,1), (2,0), (1,1), (0,2).

In the connecting map the two retained arrows must be b_α followed by a_β. The six-word has a unique −+ seam, fixing the last negative and first positive arrows and their base sites. Thus fixing (x,α,β) fixes these colors and both end positions. Each of the five allowed masks now determines all other colors: along each constant-sign run change color exactly at the legal positions. There is at most one possible necklace per mask. Conversely a single incoming necklace can enter only one of these color/site groups, by uniqueness of the −+ seam. This is sharper than simply summing the dimensions of all one hundred old degree-four necklaces of this expanded length.

An arbitrary old cycle can change the protected classes only by its connecting image. For each (x,α,β) this image has dimension at most five, with distinct source groups for different (x,α,β). To be explicit, first quotient the cyclic kernel by words with at least two coefficients; this quotient has only the ordinary one-coefficient differential. In the full algebra modulo that subcomplex, the long exact sequence identifies the possible boundaries among our one-coefficient classes as the connecting image from old cycles. Naturality from the original D suffices for detection. Hence at least the sum of positive differences in the statement survives in HC̃₃(D).

## Action ranks and the localized coefficient

For a Loewy-two bimodule with (rad Bᵉ)²K=0 the two tested action maps on K_xx factor through T_xx. Hence p_(x,α,β) is dim T_xx minus the rank of the joint map t↦(t b_α,a_β t). Writing τ_x=dim T_xx, smoothness would require this joint rank to be at least τ_x−5 for each of the four color pairs. In particular the sum of the separate ranks of the two indicated right and two indicated left actions must reach 2(τ_x−5) whenever τ_x>5. For arbitrary K, every diagonal summand in the image of the two-sided socle in T_xx is available in all four color pairs. Such subspaces split off as bimodules by choosing an E-bimodule projection killing JK+KJ.

The localized model has twelve passive diagonal generators rooted at each of old sites 2,3,4, plus the twelve contributions rooted at 1 opened at site 2. They give at least 24 protected coordinates at vertex 2 in each color pair, and at least twelve at each of vertices 3,4. The lower bound is therefore 4(24−5)+2·4(12−5)=132. The five far identifications and additional arrows acting on those far tops do not alter the forty-eight passive diagonal sources. For instance keeping these same diagonal top multiplicities while avoiding the bound would require total separate action ranks of at least 38 at vertex 2 and fourteen at vertices 3 and 4, on the indicated arrow directions.

## Other forbidden two-arrow returns

The same test uses any composable forbidden physical pair ba, with a top coefficient from the end of a to the start of b. Use representatives annihilated by right b and left a and project to the bimodule top as above. Besides the four diagonal −+ choices at each site, there are two monochromatic same-sign returns for each oriented far cell. Their ordinary third reading can have flattened length three or four. Thus possible old degree-four sources expand to lengths five or six.

At five arrows one needs a class on all five singleton blocks, hence no legal bond. The physical five-cycle has all arrows of the same sign and color, so the entire donor pool is four necklaces, one per sign and color. At six arrows the one hundred necklaces in the preceding count are the only possibilities. A donor can hit a retained forbidden pair only if the complementary open path supports an ordinary third class. For length four this requires the first two or last two complementary bonds to be legal.

For example write the six letters P₁P₂P₃M₁M₂M₃ in the +++--- order. For a fixed retained negative pair of equal colors there are two positions. If one retains M₁M₂, equality of their colors forces s=0. The complementary quartet M₃P₁P₂P₃ starts at the forbidden −+ seam. Thus it needs the two consecutive legal positive bonds, giving (r,s)=(2,0). If one retains M₂M₃, their color equality gives s≤1. The complementary P₁P₂P₃M₁ needs r≥1. The masks are now (1,0),(2,0),(1,1). For each of these four mask/position choices the given anchor and retained color determine all three negative arrows, leaving two possibilities for the positive-run colors. Thus this coordinate group sees at most eight old six-arrow sources and one old five-arrow source. The corresponding positive-pair claim follows by reversing words and signs together, which preserves the ordinary legal-bond rules. In particular finite simple Tor requires protected rank at most nine per such far group.

More sharply, for any collection of physical forbidden pairs, sum their protected ranks and subtract the number of distinct eligible donor necklaces touching at least one selected pair. This difference is a lower bound on HC̃₃, if positive, by applying the same coordinate projection simultaneously. In all there are only 104 donors. This count allows ordinary words sending different contractions to several selected groups.
