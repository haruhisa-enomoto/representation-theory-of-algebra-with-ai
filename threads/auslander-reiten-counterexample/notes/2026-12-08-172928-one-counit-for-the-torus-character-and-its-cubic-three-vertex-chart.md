# The torus character, the tridiagonal defect and its single counit

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent with the range and extraction qualifications stated below. No independent or owner review.

A torus character satisfies H(zt)=H(z)H(t) and H(1)=1. In the common chart a grading-preserving invertible coefficient g twists the character, so its two equations become H(z)H(t)=gH(zt) and H(1)=g. The ordinary group law without corrections is represented exactly by the natural pair of triangular registers in [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md), whose weight-n state dimensions are 1,n,binom(n,2). To get the needed derived mapping complexes, let the two group-law factorizations differ by a tridiagonal matrix, but retain the usual counit exactly. This gives a three-vertex chart over ℤ with a positive cubic presentation and a 12-vertex polynomial window. The resulting localized finite counterexample construction is valid over every field, by the existing signed compact-transfer theorem; a direct finite-size bound on its final compact kernel remains open.

## Two equations on the gates

Keep the thirteen positive components of W,V,U,g, with these four entire maps invertible. Put S=W⊕V, T=g⊕F(V), Ξ=W⊕U. For a column I:E→B require the equilibrium equation

    W (1,I)^t = (g,I)^t.

When 1−d_W is invertible on a realization, this is exactly H_W(1)=g. It also makes sense when that inverse does not exist. Order the source summands as C_state,E,B_state,B_port, as in [the tridiagonal group law argument](2026-12-08-172928-the-torus-character-equation-has-a-tridiagonal-comparison.md). Require Ξ⁻¹T⁻¹ΞS to be tridiagonal in this order with identities on the three diagonal blocks other than E. Its E diagonal is 1+v, where v:E→E. Initially prescribe 1+v to be invertible in addition to the four gates. This condition holds on all marks and is inherited in both directions along insertion. In the full chart also impose g=1. No inversions involving the state matrices d_W,d_V or any additional steady evaluation are needed in this model.

For a wholly polynomial presentation take seven signal blocks, with v and the four B/E-valued signals plus the previous Z_B,Z_C columns instead of their U⁻¹ transforms. The six off-diagonal signals give L by the same four terms as before,

    i_T(Z_C,Z_B)^t e*p_S* + i_T U e_B D_+ b₀*p_S*
    +p_T W e(w_B,w_C)i_S* +p_T W b₀D_- e_B*i_S*.

The degree-minus-one boundaries are the 16 entries of

    Φ_v=ΞS−T(Ξ+L+p_T W e v e* p_S*)

and the two entries of the equilibrium equation. There are 13+6+1+1=21 ordinary letters, 18 common degree-minus-one rows and three vertices. Add one further root row g−1 on the full side. Multiplying the comparison on the left by (TΞ)⁻¹ and eliminating the seven entries of the tridiagonal matrix gives the nine intrinsic matrix equations and the two equilibrium rows. The elimination is exactly the one-sided unit change and free-pair deletion in [the tridiagonal group law argument](2026-12-08-172928-the-torus-character-equation-has-a-tridiagonal-comparison.md), including in a derived localization. The structural localizations make no finiteness assumption on coefficient modules.

## Why the single counit gives exactly the required self and cross cochains

At the standard marked lines the state operators are nilpotent. In the following calculation the steady column a_A=(1,I_A)^t and row o_A=(1,O_A) for a gate A=(r,b;c,d) mean I_A=(1−d)⁻¹c and O_A=b(1−d)⁻¹. Write H_A=r+bI_A. At each such mark and along any first-order deformation between two of them these inverses exist: the inverse of a block triangular endomorphism with invertible diagonal blocks is obtained by ordinary block multiplication. They are used to compute marked cochains, without imposing their inversions on the source.

For arbitrary structural gates where these steady values exist there is the exact identity

    o_W o_T (ΞS−TΞ) a_S a_W = (H_W−g) H_W.

Indeed S a_S=(H_S,I_S)^t and o_T T=(H_T,O_T). Thus the inside output/input contraction is W H_S−H_T W: its two state terms O_T U I_S cancel. Here H_S=diag(H_W,H_V) and H_T=diag(g,H_V), since adding an output delay changes no value at 1. Now o_W W=(H_W,O_W) and W a_W=(H_W,I_W)^t. The two occurrences of O_W H_V I_W cancel as well, proving the formula with the displayed noncommutative order. Put λ(L)=o_W o_T T L a_S a_W and θ=o_W o_T T p_T W e. Then

    o_W o_T Φ_v a_S a_W = (H_W−g)H_W−λ(L)−θv.

On a standard mark g=H_W=1, θ=1 and λ=v=0. The assertion θ=1 follows from the standard unit-weight lines: the marked column p_T W e is one target port coordinate, and every coefficient of the steady output through that coordinate is 1. At a pair of marks, differentiating the displayed identity gives, after eliminating I by the invertible 1−d_W, precisely

    scalar steady variation δ(H_W−g) = δλ+δv + the scalar evaluation of δΦ_v.

No derivative of an evaluation frame contributes because Φ_v vanishes at either endpoint; no derivative of θ contributes since v vanishes. Thus in the mapping complex replace the new steady root row by δλ+δv using the matrix rows. Cancel δv with this new row. The remaining matrix differential is exactly the old corrected one, with v=−λ to first order. The row and column changes are integral, with the one-sided state inverses unipotent on standard lines and a unit on the scalar. This handles rectangular maps between every pair of marked heights, including 0. The single-counit chart consequently has the previously computed exceptional fixed self, one fixed H² at unequal pairs, and the common isolated circle at each height, with its previous integral root boundary. The actual common Laurent family is still present: g=λ and root equilibrium on the weighted standard line has the usual steady column, so H_W=λ identically. It detects the unique common tangent exactly as before.

## The true one-sided graph and its adjoint on localized slices

Insertion retains g and v, sends W to FW, V to (FV)⊕g, U to U⊕W with the old fixed frame permutations, and sends the six signals by Z_B′=0, Z_C′=(Z_C,Z_B)^t, w′=(w,0) at both vertices and D′_±=i_BD_±π_B. For the single new arrow use I′=(I,g)^t. All substitutions on ordinary generators are linear or constant. The matrix Φ_v′ is the old matrix extended by zero via the two retimed input/output inclusions, since the added v term has the same two fixed port supports as the earlier scalar term. In the equilibrium equation the fresh output port is g, the old state rows are unchanged, and the final state row is the old root row. Thus on all relation symbols the free substitution is just old inclusions (and zero). Give the comparison symbols weight three and the equilibrium symbols weight two. Every word in their differential has that allowed weight, so the substitution induces a strict endofunctor on the three-vertex, four-layer window. Its 12 vertices give an honest finite forward graph before matrix localization.

For the full ordinary image, normalize the structural comparison in source blocks. Its port-port part is 1+eve*, its two off-diagonal blocks are the same arbitrary rectangular matrices as in the earlier predecessor proof, and its state-state part is 1. That proof involves the scalar only through this port-port entry, its preservation under insertion and its prescribed invertibility. Therefore exactly the same two image tests are

    1+v−r,     1−w_B c̄−(1+v−w_C z_C)r̄,

where z_C is the C component of U⁻¹(Z_C,Z_B)^t and (r̄,c̄) is the first column of W⁻¹. The two root identities in that proof force r=r̄=0. Its remaining gate, U and off-diagonal comparisons have no other dependence on the scalar. They give the unique old structural object and its six signals by the split gate decomposition; v is the same on the old E. In the split coordinates W′=FW the equilibrium equations on a column (I,j) are exactly

    j=g,       c+dI=I,        r+bI=j.

They force j=g and recover both old equilibrium equations. Conversely the first image test on an insertion is its earlier unit 1+v, and the second is an identity. The proof works on arbitrary coefficient modules on full/punctured faces and on either side of auxiliary tensor factors.

The same comparison is derived on arbitrary ordinary pairs. In the relative symbol cochains, remove the identical old v slot exactly as the old g slot. The main comparison and all its gate, signal and inverse-port rows now contain no I. The formal independent forward and inverse row coordinates and the complete eight-row pivot proof in [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md), section “Relative derived comparison on arbitrary full endpoints,” apply verbatim, with 1+v in the first root pivot. Its proof uses the scalar derivative only multiplied by an endpoint r or r̄², which vanish; here its independent old v slot was already subtracted. When new gate gauges or variations enter the two equilibrium rows, subtract those rows' coefficients after the old relative contraction. With W′ then fixed, the remaining extra variable is precisely the rectangular variation δj in I′. The fresh output row has derivative δj, and the final state row minus that fresh row is the old root equilibrium row up to sign. All old I/state components are identical. This cancels δj against the new row with unit coefficient. The procedure uses only one-sided gate and root-unit changes and elementary inversions, so the integral separated Whitehead argument for every pair is preserved. In particular neither θ nor a state inverse is required in this arbitrary-slice argument.

The remaining hypotheses of the signed compact construction are unchanged: all comparison data are finite and integral, the three vertex marks at heights 0,1,2 give a unimodular evaluation basis, insertion is the integral Pascal shear and initially fixes E, and the common root deformation is the actual Laurent family. The boundary matrix and rank tests use the marked comparison above, while the two root inversions and the arbitrary-slice calculation supply its ordinary and derived graph tests on faces. Apply the finite-face and Whitehead compact-transfer theorem and the final degree-two single-sphere marking as in [two-clock rank-109 presentation](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md), section “The root boundary, finite localization and the signed algebra.” This gives a single finite ordinary integral ARC counterexample with the indicated witness over every field. The strict finite forward polynomial graph and the perfect finite adjunction selected by that theorem are distinct assertions.
