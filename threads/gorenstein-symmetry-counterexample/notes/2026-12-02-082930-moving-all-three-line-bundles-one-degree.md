# The entire bundle triple in phase +1 has finite global dimension

Date: 2026-12-02T08:29:30+09:00
Agent: finite_side
Status: proved/agent.

Let B be the Beilinson algebra of the triple O,O(1),O(2) on P², and F=B⋉I with I=(DB)_φ for the moving-point automorphism. Fix the rational point p whose first translate is distinct. Take E=E₁⊕⋯⊕E_h with E_i the dual of the local algebra O_p/m^i, represented by ordinary B-modules and inflated to F. Then the ordinary algebra
```
End_F(F⊕Σ_F B⊕E)
```
has finite global dimension for every h≥1, including h=2. Here Σ_F B is the cokernel of an embedding of B into its injective envelope. The statement concerns finite global dimension; no exact value is asserted.

The following argument also gives a general criterion. It is enough that B and H=End_B(E) have finite global dimension, I=(DB)_φ, and
```
Hom_B(E,B)=0,     Ext¹_F(E,B)=0,     RHom_B(E,E_(φ⁻¹))=0.
```
A right twist by φ on the ideal in the displayed convention is essential to the last hypothesis.

## Two ordinary syzygy exchanges

First replace the entire set of proper marks by its syzygy. If M denotes their sum, in the sequence 0→Ω_F M→P→M→0 both maps are add(F)-approximations on the corresponding sides because F is projective and injective. The Hu–Xi theorem gives a derived equivalence End_F(F⊕M) ≃ End_F(F⊕Ω_F M). Removing repeated summands gives the usual Morita equivalence. It suffices to analyze End_F(F⊕B⊕Ω_F E).

Put G=F⊕B, D=End_F(G), and h₀=Hom_F(G,−). The functor h₀ is fully faithful on all F-modules since G contains F. Write e for the idempotent of D at B. Blockwise,
```
D = [ F  I ]
    [ B  B ].
```
The bottom left comprises the maps F→B, and the top right the maps B→F with image in I. The annihilator of I on the right of F is I since DB is faithful under left B multiplication. In the top-left corner the compositions through B generate precisely I. The bottom-right return product through I is zero. Hence D/DeD=B, with quotient taken at the F corner. Inflate E along this quotient to get the right D-module Y, whose sole nonzero block is the ordinary B-module E at F.

Take an F-projective cover P_F→E. The image of its h₀-map has value E at F and zero at B: maps B→P_F land in P_F I, and P_F I maps to zero in E. Thus the image is exactly Y and
```
0→h₀(Ω_F E)→h₀(P_F)→Y→0
```
is exact. For Z∈add(F⊕B), full faithfulness and this sequence give
```
Ext¹_D(Y,h₀ Z)
  = coker[Hom_F(P_F,Z)→Hom_F(Ω_F E,Z)]
  = Ext¹_F(E,Z) = 0.
```
Therefore the kernel inclusion is a left add(D)-approximation and the quotient map is a right add(D)-approximation. Hu–Xi gives a derived equivalence between End_D(D⊕h₀(Ω_F E)) and A'=End_D(D⊕Y). The former algebra is End_F(F⊕B⊕Ω_F E) by full faithfulness. It remains to establish finite global dimension of A'.

The exchange theorem is Wei Hu and Changchang Xi, “D-split sequences and derived equivalences,” Adv. Math. 227 (2011), Theorem 1.1. [Author preprint](https://arxiv.org/abs/0810.4757)

## Removing a projective block

Keep e for the idempotent of A' inherited from the B block of D. The block at Y is H. There are zero maps between the B block and Y: on the one side this is Ye=0, and on the other it is Hom_B(E,B)=0 since the F-component of eD is B. From the F block to Y the space is E. In the reverse direction the space consists of maps E→F whose image is annihilated by the F-to-B block action, and is exactly X=Hom_B(E,I). To verify this directly, the image must be killed by multiplication by I in the F,F block and by the off-diagonal I; both conditions are equivalent to lying in I. Conversely such a B-map satisfies the full D-module conditions. These identifications yield
```
A' = [ F  I  X ]
     [ B  B  0 ]
     [ E  0  H ].
```
The product of a return through Y at F has image in I, and the return through F at Y is zero because Y is a module over the B quotient.

Multiplication A'e⊗_B eA'→A'eA' is an isomorphism: in the F,F block it is I⊗_B B→I and the other nonzero blocks are tautological. Further, eA'≅B⊕B is projective as a left B-module. Hence A'eA' is left A'-projective and A'/A'eA' has left projective dimension at most one. The quotient is
```
Z=(B×H)⋉J,      J = [0 X; E 0],      J²=0
```
with zero Morita-context products.

If Z has finite global dimension, so does A'. For any finite left A'-module L, the source of the derived evaluation A'e⊗ᴸ_B eL→L is perfect since B has finite global dimension. Its bounded cone has cohomology annihilated by e, as applying e gives the identity. Each such cohomology module is a Z-module and is A'-perfect by pd_(A') Z≤1 and finite gl.dim Z. This proves L perfect.

## The disjoint translate gives finite global dimension

As a left B-module, X=Hom_B(E,(DB)_φ)=D(E_(φ⁻¹)), with the natural compatible H-action: undo the right twist before applying ordinary dual evaluation. Consequently
```
D(E⊗ᴸ_B X) = RHom_B(E,E_(φ⁻¹)).
```
This vanishes by hypothesis. Put S=B×H. In J⊗ᴸ_S J⊗ᴸ_S J each of the two potentially nonzero alternating words contains the zero factor E⊗ᴸ_B X. Thus the third derived tensor power vanishes.

Here is a direct argument for finite global dimension of the quotient, including possible nonflatness on either side of its ideal. For a right perfect S-complex N, tensor N over S in the derived sense with the triangle J→Z→S of (S,Z)-bimodules. This gives
```
(N⊗ᴸ_S J) inflated → N⊗ᴸ_S Z → N inflated → (N⊗ᴸ_S J)[1] inflated .
```
All the S-complexes N⊗ᴸ_S J^⊗j are bounded and perfect since S has finite global dimension. The middle induced term is always perfect over Z. Starting at the vanishing third power and descending three times shows that every S-inflated simple is perfect over Z. They are all the simples, since J²=0. Thus Z and then A' have finite global dimension, as claimed.

For the actual point modules, Hom_B(E,B)=0 and Ext¹_F(E,B)=0 follow from the sheaf Hom and first Ext of a finite-length sheaf into a line bundle. No other deck summand enters the stable degree-one computation since the deck shift is three and the surface has dimension two. The twist φ⁻¹ takes all summands supported at p to sheaves supported at its disjoint first translate (up to the harmless choice of direction). All their mutual derived Hom across these two supports vanishes. The algebra H is the opposite of End_R(⊕R/m^i), of finite global dimension by the elementary truncation proof in [the full-triple note](2026-12-02-082323-three-line-bundles-complete-the-point-resolutions.md). This verifies every hypothesis for h=2 and all h. The cohomological vanishing across the first translate is where the moving-point assumption enters.
