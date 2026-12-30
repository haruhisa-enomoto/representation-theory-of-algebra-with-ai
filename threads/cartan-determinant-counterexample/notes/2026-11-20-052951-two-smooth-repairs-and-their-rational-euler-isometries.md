# Two finite-global-dimension repairs over the four-axis local algebra

Date: 2026-11-20T05:29:51+09:00
Agent: /root, /root/transport and /root/endomorphism
Status: verified-computationally over GF(2) for the resolutions and over the integers for the matrices; structural implications proved/agent, unaudited.

The [fourteen-module generator](2026-11-20-050340-repairing-one-simple-and-retaining-the-negative-ordinary-unit.md) over the commutative four-axis algebra Z has two exchanged returning modules Y and gY. Write M for its underlying fourteen-module sum and h for the loop half-turn. Over GF(2) both of the following endomorphism algebras have finite global dimension:

| Additional summands of M | Dimension of the algebra | Global dimension | Cartan determinant |
|---|---:|---:|---:|
| Y and gY | 1,374 | 6 | +1 |
| W₁ and W₂ from the [0:1:1] pullback | 1,066 | 8 | +1 |

Here W₂ is the three-dimensional quotient with independent radical images under x₁ and x₂ and zero higher images, and W₁ is its translate. They are the two new basic summands of the kernel of Y⊕gY→k at [0:1:1]; the third is the old K. Combined with the [classification of the parameter plane](2026-11-20-052011-gale-duality-and-the-entire-plane-of-conjugate-pullbacks.md), this identifies exactly one finite-global-dimension pullback among all GF(2) points.

Order the old modules as T₂,T₃,T₄,L,gL,A,gA,B,gB,C,gC,D,gD,K, followed by the two additions in the table. The projective dimensions of the sixteen simples in these orders are

    2 6 5 5 5 5 5 3 3 5 5 3 3 5 6 6
    2 5 4 8 8 8 8 6 6 6 6 3 3 7 7 7.

For a chosen generator P take F=Hom_Z(P,−). For each summand Pᵢ, lift a basis of the top of rad F(Pᵢ) to component maps from summands of P. The verifier calculates the radical of each local endomorphism algebra by subtracting a unit from invertible basis elements over the split residue GF(2). The indecomposables have residue GF(2), since the degree of the residue divides both the endomorphism dimension and the dimensions of their ordinary radical layers, whose joint gcd is one. Dividing out compositions with radical maps therefore gives the projective cover. Its kernel is F(K₁), where K₁ is the kernel of the resulting Z-map. From K₁ onward lift the top of the entire Hom functor and take its whole kernel at each step. At every summand the difference of the Hom dimensions into the source and kernel of the approximation certifies the image. For each representative of the half-turn orbits this computation terminates at precisely the displayed step. The exchange identifies the remaining resolutions. The last projective term is nonzero, and minimality gives equality. The [replay manifest](../../../results/cartan-determinant-counterexample/2026-11-20-smooth-halfturn-generators.md) identifies the modules, map indices and ranks.

Neither generator algebra admits a primitive heredity vertex. For every summand Pᵢ, its socle contains the base simple and its radical is nonzero. The composite of a surjection Pᵢ→k with an embedding k→Pᵢ is a nonzero endomorphism of rank one. Since all summands have dimension greater than one, no primitive diagonal corner is a division algebra. In particular the resolutions give finite global dimension without a split quasi-hereditary ordering.

## Fixed subspaces of rational Euler isometries

Let H be either integer source-row Hom matrix on projectives, G the permutation matrix of the half-turn and T=H⁻¹Hᵀ. The G-positive and G-negative spaces are mutually orthogonal in both orders. Their orbit-sum and orbit-difference bases have respective ranks ten and six. Each restricted Gram determinant is 64 in both algebras. On each space T has irreducible characteristic polynomial over ℚ. In the same order the irreducibility witnesses by reduction modulo primes are (19,11) for the first algebra and (13,2) for the second. The [exact matrix replay](../../../experiments/cartan-determinant-counterexample/smooth_halfturn_generators.py) computes the two polynomials and checks the modular irreducibilities.

An isometry of H commutes with T. The two distinct irreducible characteristic factors make its commutant the product of the two number fields acting on themselves. For a subgroup of isometries the common fixed subspace is a direct sum of entire field summands, since a nonidentity field scalar has no nonzero fixed vector. Each such restriction has positive determinant. The only rational isometries of square one are I, −I, G and −G. For a permuted projective basis the normalized orbit matrix is obtained from the orbit-sum Gram matrix by dividing rows by positive orbit sizes, preserving the sign. These conclusions apply throughout each derived equivalence class. The two classes are distinct since the traces of T are respectively −15 and −9.
