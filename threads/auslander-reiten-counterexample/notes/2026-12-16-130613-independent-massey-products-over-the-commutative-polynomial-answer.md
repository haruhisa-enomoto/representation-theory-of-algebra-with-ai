# Independent Massey products over the commutative polynomial answer

Date: 2026-12-16T13:06:13+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [formality theorem](2026-12-16-130224-formality-of-the-scalar-and-jordan-cases-of-central-transgression.md) for a nonzero Jordan commutator has a contrasting case at the zero commutator. Fix a field k of characteristic p, an even q≥2 and R=Λ(c), |c|=q+1. There are central dg R-algebras E free as graded R-modules with

    H*(E)=k[v],       |v|=q,
    H*(E/cE)=H=k[v]⊗Γₖ,           ∂γₙ=γₙ₋₁,       ∂v=0,                 (1)

where |γₙ|=nq and ∂ is the connecting operation. Yet for each i≥0 independently, a (q+2)-fold Massey product on the digit z_i=γ_{pⁱ} of the fibre can be required to contain or exclude zero. The algebras can have finite-dimensional components in every degree. In particular there are uncountably many different enhanced answers with the same (1) even over a prime field. These are models for the algebraic stage. They are not asserted to come from finite ordinary algebras.

## 1. The cubic case in two formulas

For q=2 let the even polynomial generators be v,z₀,z₁,… with degrees 2,2,2p,2p²,… . Before imposing z_i^p=0 choose a coefficient ε_i∈{0,1} for each i. Take the dg algebra K with one extra odd generator b_i at each i,

    d b_i=z_i^p,           b_i²=ε_i v^(2p^(i+1)−1).

The even generators are central and closed, and distinct b's graded commute. Each single factor is free on 1,b_i over k[v,z_i], by the monic square relation. Its cohomology is k[v,z_i]/(z_i^p). Tensor over k[v] to obtain H. Extend the lowering operation on the z_i by zero on the b_i and v as specified below. Then the fourfold product of z_i^(p−1), z_i, z_i^(p−1), z_i maps to ±ε_i v^(2p^(i+1)−1) upon killing all z's. Indeed all consecutive products equal d b_i, the triple fillers can be zero by centrality of z_i, and the last expression is ±b_i². The indeterminacy is addressed in §3.

## 2. A model in every odd sphere dimension

Use the same even polynomial generators with |z_i|=q pⁱ. Put j=1+q/2. At each i put P=p^(i+1) and adjoin odd free letters b₁,b₂,… of degrees n(Pq−2)+1 for bₙ, with indices i on these letters suppressed. The differential is

    d bₙ = − Σ_{r+s=n, r,s≥1} b_r b_s
                + [n=1] z_i^p + [n=j] ε_i v^(jP−1).                     (2)

Here [condition] denotes 1 or 0. Use the graded tensor product of the different i factors over k[v]. Thus only the letters at the same i need not graded commute. Degree works because 2j=q+2. To see d²=0, the two cuts into three letters cancel and the two indicated central constants commute with each remaining letter. Equivalently d b(T)=−b(T)² plus a central series for b(T)=Σ bₙ Tⁿ.

In one factor filter by the sum of the subscripts of the b letters. It is finite in each cohomological degree. In the associated graded, a word of positive index N represents a way of cutting a row of N positions into consecutive nonempty parts. The differential inserts one cut, with the alternating signs since each b is odd. Thus for N>1 we have the acyclic tensor product of N−1 two-term identity complexes. For N=1 only b₁ survives. The differential to index zero is multiplication by z_i^p, injective on k[v,z_i]. This leaves exactly k[v,z_i]/(z_i^p), represented by the even polynomial elements. The tensor version follows from the same filtration with the remaining differential the Koszul complex of the powers z_i^p, a regular sequence on every finite set of indices. Passing to all indices is degreewise finite. This proves the asserted cohomology of K. In the cubic case the preceding simpler model suffices as well.

Define the degree −q derivation on K by

    D z_i = ∏_{s<i} z_s^(p−1)/((p−1)!)^i,         D v=0,         D bₙ=0.

It commutes with d because D(z_i^p)=0. In cohomology write γ_n as the product of z_i^(n_i)/n_i! for the digits n_i of n. By digit multiplication and the derivative on the first nonzero digit, the product and D are exactly the divided powers and their lowering. Finally use E=R⊗K with differential d+cD, extended as an R-differential. Its square is zero by commutation and odd centrality of c. By the [parity criterion](2026-12-16-125624-central-odd-sphere-transgression-forces-divided-powers-and-negative-hochschild-classes.md#1-the-filtration-forced-on-the-fibre), the surjectivity and kernel of D on cohomology give (1).

## 3. The invariant

Use the alternating sequence of 2j=q+2 inputs

    z_i^(p−1), z_i, z_i^(p−1), z_i, … , z_i^(p−1), z_i.

Use the Massey convention where a consecutive string has a filler y of degree the sum of input degrees plus 1 minus length, with d y the sum over two nonempty parts of (−1)^|y_left| y_left y_right. For the even proper lengths 2n use bₙ. For odd lengths >1 use zero. At length two the right side is z_i^p. On an odd length, the two possible nonzero terms cancel since the first and last input coincide and commute with bₙ. For even lengths >2 all contributing left factors are odd, giving exactly (2) below n=j. Thus the final class is

    − ε_i v^(jP−1),

by d b_j. In the cubic model of §1 the same result comes directly from the square.

The image of this class in k[v] upon killing all z's is independent of the defining system. For lengths 2 through q every filler degree is nonzero modulo q. Thus, after matching shorter intervals, any change is a boundary. One can remove it without changing the final cohomology class. To recall the standard elimination, put the fillers in a strictly upper triangular matrix after shifting the input positions to give all entries degree one. The equations off the top corner are the square-zero equations for the corresponding twisted differential, with diagonal signs adjusted to the displayed convention. Conjugation by the identity plus one primitive of the boundary in its matrix position alters that entry by the boundary and changes only longer intervals. The curvature in the last position is unchanged, and resetting the last entry to zero only adds an exact term to the curvature. This also allows arbitrary cohomologous representatives of the inputs. At the last proper length q+1 the changes are closed, so the only remaining ambiguity is a product with the first or last input. Both are killed by projection. Consequently the Massey product contains zero exactly for ε_i=0.

The digits used here are intrinsic given (1), even if the generator v is allowed to rescale. The first is the unique p-nilpotent solution of ∂z₀=1 in its degree. Inductively the formula of §2 defines each next digit by the same uniqueness. Two possible solutions differ by a scalar multiple of v^(pⁱ), which cannot be a nonzero p-nilpotent in this commutative ring. The projection kills precisely the nilradical. Thus the pattern cannot be changed by an equivalence of fibres respecting the connecting operation. In particular it is an invariant of the R-linear stage. Indeed these graded free models compute their derived fibres. After contracting K over k, the complex E is R-linearly homotopy equivalent to R⊗H with differential c∂, by the square-zero perturbation. This is semifree in order of increasing degrees of H. Fibre equivalences preserve the connecting operation by naturality, and the Massey products by the corresponding defining-system comparison.

The case of all coefficients zero is even formal on the fibre. The projection to (1) sending all b's to zero is then a dg algebra quasi-isomorphism and respects the derivation. The examples with nonempty support are nonformal as associative fibres.
