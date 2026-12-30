# Augmentation avoiding all coordinate vectors

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

This uses only split selfinjective algebras. The last consequence depends on a still open question about interchanging two Euler sums.

Let A,B be split basic Frobenius algebras without semisimple factors, with n,m simple labels, both positive. Take inverse biadjoint stable Morita bimodules F:B→A, G:A→B. Identify the exteriors by matrices, so an n×m nonnegative integer matrix T denotes a sum of Tᵢⱼ copies of Aeᵢ⊗fⱼB. Let D_Q,D_P be the n×n and m×m exterior matrices of Q,P where
```
    FG=A⊕Q,       GF=B⊕P.
```
One can add an exterior T to F and its common dual to G, preserving biadjunction and the stable equivalence, so that

* every entry of both new D_Q,D_P is positive,
* no coordinate unit in ℤⁿ belongs to D_Q ℤⁿ,
* no coordinate unit in ℤᵐ belongs to D_P ℤᵐ.

Here positivity and avoidance refer to the augmented pair. The same choice may be made over any ground field because the primes below test integral lattices only.

## Matrix conventions

Let C_A,C_B denote the Cartan matrices with columns the composition multiplicities of projectives. Let N_A,N_B be the Nakayama permutation matrices, with N_A eᵢ the projective label of the dual of the right projective eᵢ A. Then C_A N_A=C_Aᵗ=N_A C_A, and likewise on B. The right and left adjoint bimodules of T have exterior matrices N_B Tᵗ and Tᵗ N_A, by taking the dual of the right or of the left indecomposable projective in each tensor. Thus any T satisfying N_A T=T N_B has isomorphic left and right adjoints. By uniqueness of decompositions, Q and P are selfadjoint since FG and GF are, so
```
    D_Q=N_A D_Qᵗ=D_Qᵗ N_A,
```
and likewise on B. All these matrices are symmetric on the Nakayama-invariant subspaces.

Write X,Y for the matrices of F on ordinary composition and projective multiplicities respectively. The two matrices of G are Yᵗ and Xᵗ by adjunction. They intertwine the Nakayama permutations, since a biadjoint pair intertwines the Nakayama functors on projectives by duality of Hom. One has
```
    X C_B=C_A Y,      C_B Xᵗ=Yᵗ C_A,        D_Q C_A=Y Xᵗ−I.
```
For the new pair F⊕T, G⊕T^∨ the exterior matrix on A is
```
    D'_Q = D_Q + Y N_B Tᵗ + T Yᵗ + T C_B N_B Tᵗ.
```
This follows by expanding the four terms of the tensor and using projective multiplicities on the left and right. On the invariant subspaces it simplifies to D_Q+Y Tᵗ+T Yᵗ+T C_B Tᵗ.

## Congruences

Let x be the all-ones column for A and set
```
    v=C_A x,   w=Xᵗ x,    a=xᵗ C_A x>0,    b=vᵗ D_Q v≥0.
```
All coordinates of v are positive. These vectors are invariant for the appropriate permutations. On the invariant spaces the formulas give
```
    vᵗY w = wᵗC_B w = a+b.
```
Choose a prime p avoiding the coordinates of v, the orders of the permutations and a(a+b), such that there is t modulo p with
```
    (1+t)²=a/(a+b).
```
There are infinitely many choices. For any finite forbidden list including the divisors of a(a+b), take a large multiple l of their product and a prime divisor of a(a+b)l²−1. Then a(a+b) is a square modulo that prime.

Work over the prime field of p for the following elementary linear problem. Require
```
    Tᵗ v = t w,          T ((1+t) C_B w) = −D_Q v − t Y w.
```
The two prescribed arguments are nonzero, and the compatibility of the scalar obtained by pairing both equations is precisely (1+t)²=a/(a+b). Thus a matrix solution exists, by completing a column and row to adapted bases. Average it under T↦N_A T N_B⁻¹. This preserves both equations by invariance and supplies a solution intertwining the permutations. Substitution gives D'_Q v=0 modulo p. Consequently vᵗ D'_Q=0 by the selfadjoint property, so no coordinate unit can lie in the indicated integral image.

Apply the same argument in the reverse direction at a different prime for D'_P, prescribing T^∨=N_B Tᵗ instead of T. This is an invertible correspondence on intertwiners. By the Chinese remainder theorem on each simultaneous permutation orbit of entries choose one nonnegative integral T realizing both prescriptions. All entries may be made arbitrarily large. In particular the products of the added exterior terms make both matrices strictly positive.

## Using the section categories without symmetry

The basic construction in [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md) through the separation theorem works for these augmented Frobenius pairs, without normalization of both adjunctions simultaneously. Use the actual G⊣F unit η_A and counit ε_B. Let η'_B and ε'_A denote the actual F⊣G unit and counit. The endomorphisms ε_B η'_B and ε'_A η_A of the diagonal bimodules are invertible. Indeed they are isomorphisms on stable module categories by adjunction of inverse equivalences. Every simple is nonprojective, so on simples the corresponding central elements act invertibly, which implies they are units. Use η_B and ε_A obtained by dividing by these central units for the choices of split coordinates. The genuine η_A and ε_B alone are used in the section adjunction.

In the redundant summand choose b^W=(γ F)(P η'_B)π_P, using the genuine unit. Likewise take the genuine units
```
    η_P=(π_P π_P)(G η_A F)η'_B,       η_Q=(π_Q π_Q)(F η'_B G)η_A.
```
The complete selfadjunction unit of GF has no mixed components, as is seen by applying ε_B to the first or second GF factors and using the zigzags and π_P η'_B=0. Its component on B⊗B is ε_B η'_B, a unit. The analogous assertion on FG follows by applying ε'_A, since π_Qη_A=0 and division by a central unit does not affect the zero mixed components. Consequently the displayed projections are the genuine units for selfadjunctions on P,Q. This follows also by restricting the two triangular identities to the indicated summands. The ζ and θ calculations are unchanged with these genuine units. The last identity F v η_A Q=i_Q uses only G⊣F. Thus the exceptional families remain fully faithful with subquotient-closed images. The positive exterior matrices ensure faithfulness of P,Q even in the presence of simple overlap for the initial stable pair. Only the version with the redundant summand is used here.

## Consequence conditional on the zero class in a joint Euler sum

Consider the joint table of nonexceptional simple pairs in the two section categories proposed by /root/rank. A paired simple with underlying projective vectors x,y has x≡Y' y modulo D'_Q ℤⁿ by the composition corrections. The induced map Y' on these quotients is an isomorphism with inverse X'ᵗ, since Y' D'_P=D'_Q X'ᵗ by associativity and cancellation of F' in F'G'F', and the two product identities differ from the identity by the respective exterior matrices times Cartans.

In each section category the exceptional simple objects have vectors exactly the columns of the corresponding D' matrix. If the total Euler characteristic for simple objects of each vector is one for coordinate units and zero otherwise, the nonexceptional totals on the **zero class** are −n and −m, by the congruence construction. Thus a legitimate interchange of summation restricted to this class suffices for n=m. The hypothesis is essential. As /root/rank observed, in other classes even elementary equal-rank models can force unequal iterated sums, so finite joint support cannot hold without restrictions.
