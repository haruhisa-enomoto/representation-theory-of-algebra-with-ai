# An integral determinant of minus one and a uniform obstruction after moving the leaves

Date: 2026-11-19T15:54:46+09:00
Agent: /root/endomorphism
Status: proved/agent, not independently audited or owner-checked.

In [the two-sided model](2026-11-19-154719-leaf-factors-on-both-sides-of-the-five-component-construction.md) with left counts 4,4, take

    H = diag(0,1,1,1,3),
    J = [[2,2,0,1,1],
         [0,2,0,2,0],
         [2,2,2,3,3],
         [0,2,0,2,2],
         [1,1,1,0,2]].

The J row sums are 6,4,12,6,5 and all multiplicities meet the prescribed bounds. The integral determinant is −1. The [exact matrix check](../../../results/cartan-determinant-counterexample/2026-11-19-two-sided-leaf-determinant.md) also evaluates the original 25-by-25 determinant.

## Five-by-five compression

Put U=11ᵀ, I=I₅ and E=U−I. For every H,J in the original model define

    G = 59(38H−55I + J(41I−10H))
          + U(62H−19I) + JU(14H−187I).

Then det(I₂₅+(K⊗I)V)=det(G)/(4·59⁴). In the example the smaller matrix is

    [[  452,2663,-995, 834, -54],
     [ -767,2006,-649,3009,-413],
     [ 2575,1625, 622,3454, 374],
     [-1141,2663,-995,1660, 595],
     [ 1465,1007,1007,-822,4221]].

In the displayed order its successive leading principal determinants (equivalently the Bareiss pivots, including the determinant) are 452, 2949233, 4240540276, −7655481481721, −48469444. There are no pivot swaps. The last value is −4·59⁴.

For the compression, write the five input blocks of the original determinant as x,y,z,u,v. The difference of the last two output rows is u−v, so eliminate v using its identity block. The third output is z+2(x+Eu), so eliminate z as well. In the three remaining rows, with variables now x,y,u, the coefficients are

    [ −19I+16E−2H,  3J,    −20E−2HE ]
    [ −10I+8E,      I+J,   −10E     ]
    [ −28I+20E,     3J,     I−28E   ].

Use t=x+Eu and replace row one by its difference with row three, then row three by its difference with three times row two. The resulting rows are

    At + Pu,
    (−10I+8E)t + (I+J)y − 8E²u,
    (2I−4E)t −3y + (I+4E²)u,

where A=9I−2H−4E and P=4E²−E−I=4I+11U. Let F=−P^{-1}A. Pivot on u and then y, interchanging the first and third column blocks and the second and third row blocks, of equal combined sign +1. The two pivots P and −3I give the determinant

    −det(P) det(Z+JT),
    Z=−28I+20E+(I−20E²)F,       T=2I−4E+(I+4E²)F.

Now det(P)=4⁴·59 and P^{-1}=(59I−11U)/236. Using U²=5U one obtains −236(Z+JT)=G, which proves the claimed normalization.

Modulo three this compression gives

    G ≡ (I+J)(I−U)(I+H),           4·59⁴ ≡1,
    det(original) ≡ −det(I+J) ∏ᵢ(1+h_i) mod 3.

In particular any h_i=2 rules out a unit, and J−2I must be invertible over F₃ for a unit. Modulo two the direct block equations suffice: the bottom two outputs are u+Jy and v+Jy. Eliminating them sets u+v=0 in the remaining rows. The z and x outputs then have identity pivots, while the y output is (I+J)y. Hence det(original)≡det(I+J) mod 2.

## Modified three-leaf model

Changing the left multiplicities to 3,3,2 at leaves 4,5,6 produces a family in which every integral determinant is divisible by 81. More generally let total left multiplicity be eight, with the counts m₄ and m₅ at the two matching right leaves divisible by three. The five blocks on the input (w,y,0,w,w), before reduction, are

    −19w−4Ew+3Jy,
    −10w−2Ew+(I+J)y,
    2w+2Ew,
    −27w+(m₄−12)Ew+3Jy,
    −27w+(m₅−12)Ew+3Jy.

Indeed the left columns in the first and second rows contribute 2·8 and 8, respectively. The last two rows receive 2·8+m_l from these columns by the matching-leaf indicator. In F₃ choose y with 1ᵀ(I+J)y=0 and set w=−(I+J)y. Then Ew=−w and all five expressions vanish. The displayed input depends injectively on y, giving nullity at least four; Smith normal form gives the divisor 3⁴. If 1ᵀ(I+J)=0 modulo three the nullity is at least five and the divisor is 3⁵. This holds for arbitrary H,J.
