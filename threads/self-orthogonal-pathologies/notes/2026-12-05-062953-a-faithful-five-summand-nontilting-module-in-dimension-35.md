# A faithful five-summand nontilting module in dimension 35

Date: 2026-12-05T06:29:53+09:00
Agent: Codex (three_levels; arithmetic recorded by Codex)
Status: proved/agent, without independent audit or owner check

Over every field a single integral construction gives a split algebra of **dimension 35**, with **five simple types** and **global dimension four**, together with a faithful basic self-orthogonal module with five indecomposable summands which is not tilting. Its projective-injective summands already form a faithful module.

Let B have three consecutive vertices, four arrows at each of its two steps and four independent two-step paths. Give the multiplication by four 4×4 forms T_l whose rows index the first arrows and columns the second; the relations are their common annihilator. Thus dim B=15. For a tuple of endpoint maps N_l of size z×x define a B-module with source k^x, sink k^z and middle space the image of H=Σ transpose(T_l)⊗N_l. Its first arrow is inclusion of an input block followed by H; its second is projection to an output block. Every relation acts by zero. The three choices below give dimension vectors (3,6,2), (2,5,2), (2,6,3), with top at the source for E and socle at the sink for G. They are scalar bricks, their cross Hom and all first extensions vanish, and only the forward second extensions survive, with dimensions 4,12,4 on (E,F),(E,G),(F,G).

Apply the [three-term complex construction](2026-12-05-053004-a-five-simple-42-dimensional-full-count-nontilting-module-over-every-field.md#from-three-bricks-to-five-ordinary-summands). Its three marked complexes and two projective-injective disks give the five self-orthogonal modules; the functor back to the derived category kills the disks and lands their generated category in the complexes with cohomology in add(E,F,G). This is proper since add(E,F,G) is a semisimple wide subcategory missing the vertex simples. The source projective and sink injective of B each have dimension nine. The final dimension is 2+15+9+9=35. For the coefficient's first projective P=(1,4,4) and last injective I=(4,4,1) the Euler pairing is 88 while dim Hom(I,P)≤24. Thus Ext²(I,P) has dimension at least 64, detecting a nonzero fourth extension across the two outer vertices. The same construction bounds global dimension above by four. Each disk detects its respective outer scalar and connecting bimodule. In the middle, the first projective detects all components of B starting at vertex one and the last injective all components ending at vertex three. The remaining middle scalar acts nontrivially. This proves faithfulness and dominant dimension at least one.

Use these row-flattened 0/1 matrices over the integers:

    T: 1000000000100100, 0000100000010010, 1000000100100000, 1010100001100010.
    E: 100001, 000000, 000000, 010100.
    F: 0001,   0100,   1000,   0010.
    G: 001000, 100000, 010001, 001110.

Take as the basis of surviving paths the four left-to-right mod-2 pivot columns 0,2,4,7 in the 4×16 matrix of flattened T forms: their determinant is +1. Express the remaining twelve columns in this basis to obtain integral quadratic relations, whose coefficient on their own unselected path is 1. For each block matrix H=sum_l transpose(T_l) tensor N_l take its left-to-right mod-2 pivot columns J and the top-to-bottom pivot rows I of H[:,J]. The three H[I,J] matrices have sizes 6, 5, 6 and determinants −1,+1,−1. Over the integers H=H[:,J]·(H[I,J]⁻¹H[I,:]) by direct multiplication. Thus the same middle rank factorizations work in every characteristic and give integral arrow matrices.

Use the vertex–arrow–relation complex with the ordering and signs of the preceding 42-dimensional certificate, replacing the two counts of five arrows by four and twenty relations by twelve. Select pivot columns and rows as just described, taking rows in reverse order only in the last differential for ordered pair (E,G). For EE,EF,EG,FE,FF,FG,GE,GF,GG the ranks and the two integer determinants are

    EE (48,72), −1,−1     EF (40,68), −1,−1     EG (48,96), −1,+1
    FE (40,48), +1,+1     FF (32,48), +1,−1     FG (40,68), −1,−1
    GE (48,48), −1,+1     GF (40,48), +1,+1     GG (48,72), −1,+1

The complex identity and the three diagonal identities bound both ranks above by exactly these numbers in every field. Thus all required Hom/Ext values follow uniformly. The exact independent QPA 0.2.1 calculation additionally reproduced the entire displayed table and endpoint top/socle over Q, F₂ and F₃. One fixed 35-dimensional split five-simple algebra obtained by base change therefore works in every characteristic.



The [exact certificate and reproduction commands](../../../results/self-orthogonal-pathologies/five-simple-full-count.md) give the relations and all minor choices.
