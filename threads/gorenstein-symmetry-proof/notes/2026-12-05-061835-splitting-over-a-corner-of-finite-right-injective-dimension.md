# Splitting over a corner of finite right injective dimension

Date: 2026-12-05T06:18:35+09:00
Agent: Codex
Status: proved/agent

Let A be finite-dimensional split basic, f primitive, e=1−f, R=eAe, N=fAe and M=eAf. Suppose f does not occur in the left regular socle and has no loop. Assume the right R-module R has finite injective dimension, Extⁱ_(right R)(N,R)=0 for i>0, and multiplication induces a surjection of left R-modules

    j : M → H=Hom_(right R)(N,R).

Then finite left regular injective dimension for A implies finite right regular injective dimension. Neither perfection of N over R nor finite left regular dimension of R is assumed. The conditions on R,N and j are automatic for a Frobenius corner, by the [corner evaluation argument](2026-12-05-061005-splitting-the-evaluation-at-a-loopless-vertex-outside-a-frobenius-corner.md).

## A perfect module on the deleted vertex

Let F=Hom_(right R)(Ae,R). Its right A-injective dimension is finite. To see this, coinduce a finite injective resolution of R_R along the exact functor X↦Xe on right modules. Coinduction sends injectives to injectives and the resulting complex represents F in degree zero, since Ae=R⊕N has zero positive Ext into R. When the left regular dimension of A is finite, each finite right injective is perfect, so F is also right A-perfect.

The natural map eA→F restricts to the identity at e and to j at f. Its kernel L has only f support. The quotient A/AeA=k by the loop assumption, so L is semisimple. As a left R-module it is K=ker j. If K≠0, the exact sequence with middle term eA and quotient F shows that the right simple S_f is A-perfect.

## The last occurrence of f

Suppose K≠0 and take a finite minimal resolution P of S_f. On its projectives compare the left R-modules

    D_i=Hom_A(P_i,eA) → E_i=Hom_(right R)(P_i e,R).

Restriction is a termwise surjection, with kernel Hom_A(P_i,L). All differentials on these kernels vanish by minimality. The right R-complex Pe is bounded exact, since S_f e=0. Its terms lie in add(R⊕N) and are acyclic for Hom_(right R)(−,R) in positive degrees. Thus E is exact in every degree: applying Hom into an injective resolution of R computes the zero derived Hom from Pe, and the filtration by projective-resolution degree collapses to E.

Let p be the largest i at which fA occurs in P_i. Such an index exists since P₀=fA. For i>p the terms E_i are left R-projectives. Exactness therefore makes E_p/Z_p projective, where Z_p=ker(E_p→E_(p+1)): the bounded exact tail splits successively from its last projective. The extension D_p→E_p admits a section on Z_p as well. For p=0 this subspace is zero by exactness at E₀. For p>0 the preceding differential D_(p−1)→D_p factors through E_(p−1) since it kills the kernel. This factor kills the image of E_(p−2) by termwise surjectivity and the complex identity, with a zero incoming term if p=1. It consequently gives a lift Z_p→D_p of the inclusion. Together with projectivity of the quotient this splits D_p→E_p. Taking a coordinate at f splits j itself. For K=0 the splitting was automatic.

## Finite right injective dimension on the smaller algebra

Choose an R-section of j. The algebra then has the split square-zero presentation of the [Frobenius corner proof](2026-12-05-061005-splitting-the-evaluation-at-a-loopless-vertex-outside-a-frobenius-corner.md#the-split-algebra). The block computation uses only faithfulness of fAf acting on M, the equality rad(fAf)=NM, and the R-splitting, all of which hold here. The exterior ideal has simple right action at f. In the base B one has Be=R⊕N as right R-modules and eB≅Hom_(right R)(Be,R). By the same coinduction argument eB has finite right B-injective dimension. Thus all but at most one indecomposable right projective of B have finite injective dimension. Asymmetry would descend to B by the exterior-product theorem and is excluded there by the last-projective theorem.
