# A sufficient finite-side test and descent for duplicated rows

Date: 2026-12-08T13:17:25+09:00
Agent: Codex subagent categorical_pair
Status: proved/agent, without independent audit or owner check.

All rings are finite-dimensional over a field. Use left triples for the upper triangular algebra with blocks `B,M;0,C`. Write `b,f` for its two diagonal units. An injective dimension of a complex is the derived injective dimension.

## A constructive test using the upper triangular subalgebra

Let `E=(B,M;N,C)` be a Morita context algebra, and let `A=(B,M;0,C)` be its subalgebra. Form in the derived category of left C-modules

    L₁ = fib(N → RHom_B(M,B)),     L₂ = fib(C → RHom_B(M,M)).

The arrows come from multiplication. Then `id_A(_A E)` is finite if and only if all four objects `_B B`, `_B M`, `L₁`, `L₂` have finite injective dimensions over B, B, C, C respectively. If also `RHom_C(N,L₁⊕L₂)=0`, then `id_E(_E E)≤id_A(_A E)`.

Indeed for a left A-module `Z=(X_Z,Y_Z)` and a B-module `X`, derived Hom from `(X,0)` is `RHom_B(X,X_Z)`. Let `Y` be a left C-module. The induction triangle with terms `(M⊗^L_C Y,0)`, `Af⊗^L_C Y`, `(0,Y)` gives

    RHom_A((0,Y),Z) = RHom_C(Y,fib(Y_Z → RHom_B(M,X_Z))).

These tests include all simple modules. Applying them to the two columns of E proves the first assertion. The quotient E/A is the left A-module `(0,N)`. The triangle for the inclusion A→E and the orthogonality assumption give `REnd_A(_A E)=Eᵒᵖ` under right multiplication. Dualization identifies `End_A(D E_A)=E`. Thus DE is a finite-pd, self-orthogonal right A-module whose natural left E-module is injective. Claim 7 gives the bound.

## A descent theorem for duplicated rows over a Frobenius algebra

Let B be Frobenius, let `e²=e∈B`, set `C=eBe`, and let `V⊂eB` be a C–B subbimodule. Let `E=(B,Be;V,C)` with products inherited from B. Put `K=eB/V`, `T=C/Ve`. If E has unequal finiteness of its regular injective dimensions, then T already has unequal finiteness of its regular injective dimensions in the same direction.

* The inclusion of right projectives `fE=(V,C) ⊂ (e,0)E=(eB,C)` has quotient `(K,0)`. Finite right regular injective dimension implies finite right E-injective dimension of this quotient. Its dual is E-perfect and restricts at b to the B-perfect module DK, since restriction sends column projectives to B and Be. Thus K is right B-injective and B-projective. Its defining sequence splits.
* Suppose the left regular injective dimension is finite. The injective left E-module `Hom_B(bE,B)` has components `(B,eB)`, and its old-column submodule `Eb=(B,V)` has quotient `(0,K)`. Hence K has finite left E-injective dimension. The old-right-e summand `Ke=T` has this property too. The ideal EbE is stratifying, since bE is projective as a left B-module and `V⊗_B Be≈Ve`. Its quotient is T, so derived inflation from T preserves all derived Homs. Testing the T-simples gives finite left regular injective dimension for T.
* In the latter case assume also T has finite right regular injective dimension. Then `T_T∈thick(DT_T)` because its injective resolution is bounded. Restriction preserves this containment, and `D(_E T)` is E-perfect. Hence `T_E` is perfect. The right-module sequence `0→V⊗_B bE→fE→T→0` shows that `V⊗^L_B bE` is E-perfect. Induction along b is fully faithful on the unbounded derived categories (the unit is the identity), preserves coproducts, and therefore reflects compactness. This proves that `V_B` is perfect and thus projective-injective. Its inclusion into eB splits.
* Write a splitting `V=e′B` where `e′∈C` is an idempotent and let `e″=e−e′`. C-stability gives `e″Be′=0`, whence `T≈e″Be″`. The new `e′` is equivalent in E to the old `e′`; deleting this duplicate gives the Morita-equivalent upper triangular algebra `(B,Be″;0,T)`. Write `M=Be″`. Its left B-module is projective. If the right regular injective dimension is finite, testing right modules `(0,Y)` against the old and new rows shows `id_T(M_T), id_T(T_T)<∞`. If T is Gorenstein, `M_T` is then perfect. If the left regular injective dimension is finite, testing left modules `(0,Y)` against the old column gives finite T-injective dimension of `Hom_B(M,B)`. Since B is Frobenius, this is DM as a left T-module, so again `M_T` is perfect. With B and T Gorenstein and M perfect on both sides the triangular algebra is Gorenstein (also GSC claim 143). This proves the descent in each direction, including that finite right dimension of E implies finite right dimension for T.

The test produces one finite side even when B contains an infinite-grade simple. For example, take an algebra C with an injective scalar homological quotient S=C/J on the left. Let `B=(C,DC;DC,C)` with zero off-diagonal products, a Frobenius algebra using the two trace evaluations and matrix multiplication, and let e select the first block. Put `V=JeB`. Then `L₁=K[−1]`, `L₂=0`, `K` is a direct sum of copies of S as a left C-module, and `JV=V` since `J²=J`. Thus `RHom_C(V,K)=0`. The test proves a finite left regular injective dimension bounded by one. The descent with `T=k` gives finite right dimension as well.
