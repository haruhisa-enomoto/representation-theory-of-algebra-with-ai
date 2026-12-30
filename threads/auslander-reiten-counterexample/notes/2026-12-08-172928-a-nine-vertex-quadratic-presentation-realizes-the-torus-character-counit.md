# Nine quadratic vertices for the tridiagonal torus counit

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent with the range and extraction qualifications stated below. No independent or owner review.

This is a quadratic polynomial form of the cubic presentation in [the single counit argument](2026-12-08-172928-one-counit-for-the-torus-character-and-its-cubic-three-vertex-chart.md). Its raw same-layer forward graph is strict. The three-layer ordinary source and its shifted-simple ordinary dual can both be counted. These are ranks of finite windows, distinct from the final ordinary ARC algebra whose compact kernel has not been enumerated.

Write W=(r,b;c,d), V=(R,B;C,D) and U=(u_CB,u_CC;u_BB,u_BC), with columns of U ordered B_state,C_state and rows C_state,B_last. Letter B in V is a matrix entry C→B and in a vertex subscript denotes the bulk vertex. Source inputs of the total comparison are E,B_port,B_state,C_state. The target output order is E,B_port,C_state,B_last. The product Y=TΞ in these orders is

    [ gr   gb    0        0       ]
    [ 0    0     u_BB     u_BC    ]
    [ Cc   Cd    D u_CB   D u_CC  ]
    [ Rc   Rd    B u_CB   B u_CC  ].

Only the first three columns multiply an independent signal after retaining (Z_C,Z_B) in actual target state coordinates. Introduce one letter for each of the eight quadratic words in these columns:

    gr, gb, Cc, Cd, D u_CB, Rc, Rd, B u_CB.

Impose its one degree-minus-one defining equation with coefficient 1 on the new name. Keep the ordinary TΞ itself as the displayed product. In T L, the first term is simply T i_T(Z_C,Z_B)^t; the D_+ term is the third column of Y times D_+ in the B_port input; the two w terms use its first column, and D_− its second. The extra v term uses its first column in the E input. In these signal terms only, use the new named entries of the columns. Every comparison entry, each of the eight definitions, and the two steady root rows W(1,I)=(g,I) now have degree at most two. Give each degree-minus-one symbol weight two, and each forward letter weight one. After folding, the eight new variables and relations eliminate as free unit pairs.

The substitution remains strictly weight-nonincreasing. To describe its action on the eight names, form the partial three columns of Y, retaining their zero and/or old U entries as displayed. After insertion take the retimed columns of F(T)F(Ξ)⊕g on those source blocks with its old TΞ entries interpreted as these names. More explicitly, if L is the output-delay exchange, then

    T′Ξ′ = L ((TΞ) ⊕ W) ⊕ g

on the old total source, the added P delay and the separate E, with the fixed old-target frame permutation. Every entry is now a single name, old letter, identity or zero. Restricting the source to E,B_port,B_state never picks up the unused old C_state column: old source embedding preserves all four typed blocks, and the additional inputs are the new P delay or the separate E. The structural zero entries and the existing linear U_BB entry in these columns take exactly their previous substitutions. This follows also by expanding the identity: the eight distinct quadratic words and the independent linear U letters are linearly independent formal paths, so a structural zero or a prescribed old gate entry never requires a cancellation involving a new independent name. The eight corresponding defining errors transform by the same old inclusions, since substituting their true products gives precisely the displayed identity on free gates. The signal terms involving these columns transform by old inclusions independently of any defining equation, just as in the cubic chart. The first signal (Z_C,Z_B) and its T image also transform correctly by the delay frames. Therefore the entire comparison and equilibrium symbols have linear images on the old symbols. This constructs an actual forward dg substitution before folding or localization.

In target-row/source-column convention the resulting raw letter and common relation matrices are

    G=(4,3,1; 4,7,2; 2,4,2),       H=(3,3,1; 4,6,2; 2,4,1)=G−I.

Indeed the cubic generators have incidence (3,2,1;3,5,2;1,2,2); the added product names and their defining rows contribute (1,1,0;1,2,0;1,2,0). The 16 structural residuals have incidence (1,2,1)^t(1,2,1), and the two steady equations go from E to E,B. Hence there are 29 letters and 26 common relation entries. The full chart adds the root row g−1.

Repeat the three vertices in layers 0,1,2. The directed quiver has nine vertices, 64 arrows (29 labels and three links in each interval), 29 commuting squares and 26 or 27 homogenized structural rows. They are integrally independent and primitive. First eliminate each commuting square by its distinct misplaced link word. Each product definition has its own primitive linear new name times a link, and none of the 16 comparison entries uses a new name in a linear term, since their occurrences always multiply a signal. Each comparison entry has its own distinct original quadratic monomial in ΞS: in row order they are

    r², bR, rb, bB;    cr, dR, cb, dB;
    u_CB c, u_CC C, u_CB d, u_CC D;    u_BB c, u_BC C, u_BB d, u_BC D.

None occurs in the other comparison products, the eight definitions or the steady rows. The two equilibrium rows use distinct quadratic words bI,dI only present there. The full root row (g−1) times the final root link is the sole row with a constant word, with coefficient −1. This completes the primitive pivots. The total number of two-step paths before these rows is 363, since the sum of entries of G² is 302. The two ordinary window ranks are therefore 9+64+363−55=381 (common) and 380 (full).

The three-layer relation coalgebra and its shifted-simple tilting calculation from the canonical ordinary socle-quotient note apply to this quadratic pair. Its full dual D has nine vertices, 64 reverse arrows, 56 reverse-relation symbols, total rank 129. Its distinguished one-dimensional socle is the dual of the full root row, equivalently minus the two reversed root links composed. The shifted-simple module at mark n has vertex vectors H_full^t m, G^t m and m, where H_full=H+e₁e₁^t and m=(1,n,binom(n,2))^t. The identity link pivots and commuting rows give these formulas over ℤ exactly as in the three-layer proof. Their total rank is 17+26n+16binom(n,2), in particular 43 at n=1. The full and punctured square have ranks 129²=16,641 and 16,640. In the ordinary signed three-block formula from the canonical note the number of leaf vertices squared is 9²=81 and the rank is (2·16,641+7)·16,640=553,928,960 on 2·81²+2·81=13,284 vertices. The earlier two-clock size 109 indeed gives a smaller full algebra rank and fewer vertices; the present version gives an independent nine-vertex ordinary leaf whose origin is the literal torus law and its single counit.
