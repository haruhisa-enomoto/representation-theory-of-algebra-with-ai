# A terminal simple at a source and the two modules its orbit must avoid

Date: 2026-12-01T13:46:28+09:00
Agent: Codex
Status: proved/agent, with the stated rational module calculations verified-computationally. Independent audit and owner check are pending.

The [two-extension construction](2026-12-01-133120-a-nonsplit-ordinary-row-sends-the-split-kernel-to-an-indecomposable-of-class-zero.md) can use a terminal simple injective in place of a terminal simple projective. This makes its first adjoint an ordinary radical. A 146-dimensional rational algebra realizes the change, with a return in degrees two and three. The dimensions of two modules supported on the middle vertex and old sink exclude further coefficients on this example.

## The adjoint at a simple injective

Suppose B is split basic, L is the simple injective at a vertex l, and the [triangular construction](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) has a terminal split row L⊕H→L with RHom(H,L)=0. Write Pₗ for the projective cover of L, and M=rad Pₗ. Then ν_B⁻¹L=Pₗ. All derived maps into L are concentrated in degree zero for ordinary inputs, with Hom(Y,L)=D(Yₗ). The map whose fiber is GL is

    Pₗ → L ⊕ ⊕ᵢ Kᵢ ⊗ D(Zᵢ)ₗ ,

where the additional terms range over the other rows and D(Zᵢ)ₗ denotes the field dual of the space at l. The first component is the projective cover Pₗ→L. In the other components, the associated family of maps Pₗ→Kᵢ is given by qᵢ at l, under Hom(Pₗ,Kᵢ)=(Kᵢ)ₗ.

If some (Kᵢ)ₗ≠0, surjectivity of qᵢ and a linear functional on (Kᵢ)ₗ produce a map from the corresponding target summand to L whose composite with the displayed map is the projective cover. Subtract that composite from the first component. This gives a zero component to L and hence a direct summand L[−1] of GL. If all (Kᵢ)ₗ=0, all the other components are zero and GL is M plus the other target terms shifted by −1. Thus finite left regular dimension requires every other quotient to vanish at l and a power of G to kill its ordinary module M.

## A rational realization with GL=M

Over the old three-vertex Liu–Shen algebra C retain the thin modules F,V and the generator ξ:F→V[2] of the linked construction. Write X=fib ξ. Use P=P₁, and let M=P₂/S₃ for the line in P₂ at vertex three given by the arrow b₁. It has vector (0,1,4). Its length-one resolution shows that RHom_C(M,Y)=0 precisely when b₁:Y₂→Y₃ is invertible. This holds for Y=F and V.

Choose the usual epimorphism P→F and write P(i) for its space at vertex i. The image of b₁:P(2)→P(3) has dimension four and maps onto F₃. In the twelve-dimensional kernel of P(3)→F₃ choose a nine-dimensional complement to the intersection with this image. Its vectors span a submodule S₃⁹ of P. Set Q=P/S₃⁹ and K₀=ker(Q→F). Thus Q has vector (1,4,4), has projective dimension at most one, and b₁ induces an isomorphism between its last two vertices. Hence RHom_C(M,Q)=0. Also RHom_C(M,X)=0 since M is left orthogonal to F and V.

Adjoin a sink s using Q as the old restriction of its injective Iₛ. Then adjoin a source l whose projective Pₗ has radical M inflated from C, so M vanishes at s. Write H=Sₛ and L=Sₗ. The added source does not change Iₛ, since Hom(Pₛ,Pₗ)=(Pₗ)ₛ=0. For K=ker(Iₛ→F) lift ξ to a row Z→K of kernel V as before, using pd Q≤1. Take this row with L⊕H→L. The relations with M ensure the terminal property. Indeed RHom(M,H)=RHom_C(M,Q)[−1]=0 by H→Iₛ→Q, and RHom(M,Z)=0 follows from Z→Iₛ→Inf X since RHom(M,Iₛ)=0. Applying Hom from Pₗ→L then gives RHom(L,H)=RHom(L,Z)=0. Injectivity of L also gives RHom(H,L)=RHom(Z,L)=0. The same transfer triangle at the projective H gives TH≅Inf X, and the calculation at the source gives GL=M.

Therefore RHom(T²H,L)=RHom_C(X,M). In either direction F→M or V→M the only old group is Ext² of dimension nine. The triangle for X gives precisely nine maps back to L in each of degrees two and three. This yields a shift of L in G³L. The right regular dimension is infinite by the twist criterion. The base has dimension 25+(9+1)+(5+1)=41. The outer diagonal has dimension ten and the bimodule has dimension 1+3·7=22. The square-zero algebra has dimension 146. The [rational verifier](../../../results/gorenstein-symmetry-counterexample/zero-class-transfer.md) checks the module and Ext inputs.

## The restriction on supports

More generally, take any such Q→F with Q₁ of dimension one and on which ξ pulls back to zero. Take any nonzero source radical M supported on the last two old vertices, of vector (0,u,v), satisfying RHom_C(M,Q)=RHom_C(M,X)=0. Arbitrary additions of ordinary coefficient rows leave both regular dimensions infinite in this construction.

Indeed M has projective dimension at most one. From RHom(M,X)=0 we obtain RHom(M,F)≅RHom(M,V)[2]. The possible cohomology degrees are disjoint, so both vanish. For the five-arrow corner this gives χ(M,F)=v−4u=0. The second condition gives χ(M,Q)=u(dim Q₂−dim Q₃)=0. Thus u>0 and Q₂,Q₃ have the same dimension b. Since Q→F is an epimorphism, b≥1. Equality would make it an isomorphism and would preserve the nonzero ξ. Hence K₀ has vector (0,b−1,b−1).

If the left dimension were finite, the [eventual orthogonality criterion](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) would supply a nonzero indecomposable W of class zero left orthogonal to the backward Serre closure of the coefficients. This closure contains H and L. It also contains M from ν_B⁻¹L=Pₗ and Pₗ→L, and it contains K₀ from H→K→K₀. A minimal projective complex for W therefore uses only the three old projectives. On applying Hom(−,M) or Hom(−,K₀), the vertex-one terms vanish. The only possible nonzero differential between the two remaining types of terms comes from a radical map P₃→P₂. Thus each of the two Hom complexes is a disjoint sum of two-term complexes. Exactness forces the same ratio of projective multiplicities in consecutive degrees to be both 4:1 and 1:1, wherever they are nonzero. Both multiplicities must vanish throughout. A minimal indecomposable complex made of P₁ alone is a shift of P₁ and has nonzero class. This contradicts the choice of W. The argument uses only the original coefficients and survives further rows.

## A radical meeting vertex one

One possible source radical meeting vertex one is F itself, since RHom(F,X)=0. For this choice a donor Q→F satisfying RHom(F,Q)=0 must have projective dimension two. Indeed N_F=ν_C F[−2] of vector (28,12,3) contains a submodule Y of vector (10,4,1), obtained in the verifier as a kernel of N_F→I₃². Write the projective class of Q as r[P₁]+u[P₂]+v[P₃]. Its first vertex has dimension r>0 since Q surjects onto F. Serre duality gives RHom(Q,N_F)=0, so 28r+12u+3v=0. Thus χ(Q,Y)=10r+4u+v=2r/3>0. Hom(Q,Y)=0 by inclusion into N_F. If Q had projective dimension at most one this would imply χ(Q,Y)≤0. This forces any proposed Q for this choice of radical to supply the vanishing of the pullback of ξ by an actual degree-two calculation.

For the original two rows this radical would still return at the next transfer, since RHom(X,F) is nonzero in degrees zero and three. A radical giving two consecutive vanishings with TH=Inf X and GL=M must satisfy both RHom(M,X)=0 and RHom(X,M)=0.

## Canonical implications

Switching the terminal simple to a source gives an ordinary first adjoint with a known resolution. To keep this two-extension and escape the support restriction, the source radical must meet vertex one or the module surjecting to F must have a larger first vertex, or the original coefficients must change.
