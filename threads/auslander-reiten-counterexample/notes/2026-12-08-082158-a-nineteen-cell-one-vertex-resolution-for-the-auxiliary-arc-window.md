# A nineteen-cell one-vertex presentation of the auxiliary polynomial chart

Date: 2026-12-08T08:21:58+09:00
Agent: OpenAI Codex
Status: proved/agent over every field, including characteristic two. This specifies the homogeneous resolution needed for the auxiliary factor in claim 89. The window dimension below is for that factor.

Give k[z,w] internal degrees |z|=|w|=2 and take the graded matrix algebra T=M₂(k[z,w]), with |e₁₂|=1 and |e₂₁|=−1. It is the endomorphism algebra of two adjacent shifts of the free polynomial module, with the corresponding side convention. Use a separate homological resolution grading, and use ordinary multiplication in the internal grading. The differential has homological degree −1 and preserves internal degree.

In resolution degree zero take a,b,z,w of internal degrees 1,−1,2,2. In resolution degree one take letters A through H with differentials, in order,

    aa, bb, ba+ab−1, za−az, zb−bz, wa−aw, wb−bw, wz−zw.

Add one more letter I in resolution degree one and internal degree −1 with zero differential. The augmentation sends a,b to e₁₂,e₂₁ and the scalar variables to themselves. The displayed relations present T: move z,w to the right, and reduce matrix words using aa=bb=0, ba=1−ab. The four normal words 1,a,b,ab are linearly independent over k[z,w] as matrices and span all matrix units.

Here are the six degree-two differentials. For a word u in the left-hand sides of the following table let [u] denote the indicated cycle; [I]=I. These formulas use the homological sign, so a degree-zero coefficient passes through the differential without a sign.

    [aaa] = Aa−aA
    [baa] = Ca−aC+Ab−bA
    [bba] = Ba−bC+Cb−aB
    [bbb] = Bb−bB
    [waa] = Fa+aF+Aw−wA
    [wba] = Ga+bF+Cw−wC+Fb+aG
    [wbb] = Gb+bG+Bw−wB
    [wza] = Ha+zF+Dw−wD−Fz−aH
    [wzb] = Hb+zG+Ew−wE−Gz−bH
    [zaa] = Da+aD+Az−zA
    [zba] = Ea+bD+Cz−zC+Db+aE
    [zbb] = Eb+bE+Bz−zB

For example [baa] records reducing the left ba of baa before its aa versus reducing that aa first. In general, first reduce each of the two overlapping forbidden subwords, then continue leftmost reduction to normal form. A move on lxr contributes l times the relation letter for x times r, with its current coefficient. Subtraction of the two reductions gives the displayed cycle, because their final normal forms agree. Equivalently substitute the eight differentials in the table; all terms cancel as free words.

The six new letters have the following internal degrees and differentials. Each table entry is one summand; concatenate its three displayed factors. The four columns correspond in order to (i,m)=(1,1),(1,2),(2,1),(2,2).

| Internal degree | 11 | 12 | 21 | 22 |
|---:|---|---|---|---|
| −2 | ab[bba]b | ab[bbb]a | b[bba]ab | b[I]ba |
| 0 | ab[baa]b | ab[I]a | b[baa]ab | b[wbb]a |
| 0 | ab[zbb]ab | a[I]ba | b[wba]b | ba[I]a |
| 2 | ab[aaa]b | ab[zba]ba | b[aaa]ab | b[wba]a |
| 3 | ab[waa]b | ab[zba]a | b[waa]ab | b[wzb]a |
| 4 | ab[wza]b | ab[zaa]ba | b[wza]ab | b[zaa]a |

## Exactness of the augmentation

Let C be the algebra before the six last attachments. Put L=T⊗_C Ω¹_C⊗_C T, the complex of free Tᵉ-modules on the cell differentials. The [minimum-degree argument for the diagonal](2026-12-08-080643-finite-cubical-models-arrow-base-change-and-the-auxiliary-window-for-arc.md#the-auxiliary-algebra-in-claim-89) identifies H₁C with H₁L by the universal derivation. The first syzygy of Ω¹_T is projective since the Koszul diagonal resolution after graded Morita equivalence has length two. Thus H₁L is a finite graded projective direct summand of L₁. Its class in graded K₀ is

    [H₁L]=[L₁]−[L₀]+[T⊗T]−[T]
          =(q^(−2)+2+q²+q³+q⁴)[Tᵉ].

Indeed L₀ has shifts q+q⁻¹+2q², L₁ has shifts q²+q⁻²+1+2q³+2q+q⁴+q⁻¹, and [T]=q(1−q)²[Tᵉ] by the two-variable Koszul resolution under graded Morita equivalence. Here q records the degrees of generators.

For clarity one can verify the free basis itself by a small integral matrix calculation. Work in the primitive corner of Tᵉ selecting e₁₁ on both sides and set the four positive variables z_left,w_left,z_right,w_right equal to zero. The corner ring before this specialization is the polynomial ring in those four variables. The free Tᵉ module becomes a free module over it with generator degrees −1,0,0,1. Since H₁L is a summand, its specialization injects into that of L₁. By the class computation its dimensions from degree −3 to 5 are respectively

    1, 2, 3, 4, 3, 3, 4, 3, 1.

The following minors verify independence in every characteristic. Write X_ij for the words ab,a,b,ba representing e₁₁,e₁₂,e₂₁,e₂₂ in that order. The notation u:jm in the table denotes the universal derivative of X₁ⱼ [u] Xₘ₁ in the specialized primitive corner. To obtain a column, for each summand l A_r v of [u], replace the outer words by their matrix values in e₁ⱼ l and v eₘ₁. A z or w gives zero. A surviving pair has the form e₁s and e_t₁ and contributes its signed coefficient in row 4r+2(s−1)+(t−1), with r=0,…,8 for letters A,…,I. All other derivatives vanish on augmentation. For instance Bb−bB in the (1,1) corner has one surviving term B b, in row 5 with coefficient 1. This rule specifies every entry without reduction in a quotient.

| Degree | Columns in order | Rows in order | Determinant |
|---:|---|---|---:|
| −3 | bbb:11 | 5 | 1 |
| −2 | bba:12, I:12 | 4,33 | 1 |
| −1 | bba:11, I:11, I:22 | 6,32,35 | −1 |
| 0 | baa:12, wbb:11, zbb:11, I:21 | 8,17,25,34 | −1 |
| 1 | baa:11, wba:12, zba:12 | 1,16,24 | −1 |
| 2 | aaa:12, wba:11, zba:11 | 0,13,21 | −1 |
| 3 | aaa:11, waa:12, wzb:11, zaa:12 | 2,12,20,29 | −1 |
| 4 | waa:11, wza:12, zaa:11 | 14,22,28 | 1 |
| 5 | wza:11 | 30 | −1 |

To see why these are the derivatives of the six *free* generators, in each of the six differential rows apply e₁ᵢ on the left and eₘ₁ on the right for the four pairs (i,m). Only the summand in its specified column survives. If that summand is Xᵢⱼ [u] Xₙₘ the result is exactly u:jn. Reading the six rows accounts for all 24 columns in the minors table once. The map from the indicated six shifted Tᵉ's to H₁L is therefore an isomorphism modulo the four variables in the primitive corner. It is an isomorphism already over the polynomial ring: graded Nakayama gives surjectivity since the finite graded modules are bounded below; the target is projective so the kernel is a finite graded summand with zero specialization, hence zero by graded Nakayama. Graded Morita equivalence reflects the isomorphism.

Attaching the six algebra cells thus makes the entire linearized complex resolve Ω¹_T. The diagonal triangle gives T⊗ᴸ_Cnew T≃T. Any least positive homology group of Cnew would give nonzero homology one degree higher in this derived tensor by the augmentation-fiber argument. Hence Cnew resolves T.

## An explicit directed auxiliary algebra

Totalize internal degree h and homological degree n to h−n with the sign twist in the [window proof](2026-12-08-080643-finite-cubical-models-arrow-base-change-and-the-auxiliary-window-for-arc.md#the-auxiliary-algebra-in-claim-89). For the layer construction give a,b,z,w,I weight one and A through H weight two. Each three-letter overlap cycle has weight at most three. Give all six final cells weight seven, allowing padding by the central homogenizing link. All differential words have weight at most that of their generator. Use layers 0 through 7. The original degree-two polynomial variables are distinct from the degree-zero homogenizing link. A shift of the layer objects by twice their layer coordinate with the sign lowering forward Hom degrees makes the window connective, since each generator has cohomological degree at most twice its weight.

This gives eight vertices and total underlying vector-space dimension **535,926**. Indeed the homogenized weight-space series is

    1 / ((1−t)(1−5t−8t²−6t⁷)).

Its coefficients up to weight seven are 1,6,39,244,1533,9618,60355,378726. A weight-j space occurs at 8−j layer pairs. This dimension concerns the directed auxiliary dg algebra; its localized chart is Morita equivalent to k[z,w] with |z|=|w|=2. Both the integral class-zero property of each localized layer vertex and the residue module with negative self-extensions follow from the two adjacent shifts and the Koszul resolution. The final ordinary ARC algebra also requires the signed window and its finite adjunction lift.
