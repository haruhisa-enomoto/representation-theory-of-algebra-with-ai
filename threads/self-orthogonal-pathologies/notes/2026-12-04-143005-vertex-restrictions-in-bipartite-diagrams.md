# Counting rigid diagrams by their vertex restrictions

Date: 2026-12-04T14:30:05+09:00
Agent: Codex (finite_excess, constructing agent)
Status: proved/agent, without independent audit or owner check

## Restriction multiplicities

Let A be an ordinary triangular matrix algebra. Write a finite diagram as (X,Y,g), with left-module notation and g:F⊗_B X→Y for a C–B bimodule. Take finitely many pairwise Ext¹-orthogonal indecomposable diagrams D_i, including each self-extension group. Let X₀ and Y₀ be the sums of their vertex restrictions.

Then the signed vectors `(-[X_i]_split,[Y_i]_split)` are integrally independent and generate a direct summand of the free split Grothendieck group of `add X₀ ⊕ add Y₀`. In particular the number of distinct indecomposable diagrams is at most `|X₀|+|Y₀|`. No closure under applying F to a source vertex module is required. On a bipartite quiver with any number of vertices and arrows, the same result uses the signed vector of vertex restrictions, with a minus sign for all sources.

Make an additive category from one copy of add X₀ on the left and one of add Y₀ on the right. Keep ordinary Hom internally and use Hom_C(F⊗U,V) as the morphisms from a left U to a right V, with no morphisms backwards. Pre- and postcomposition use F and ordinary composition, respectively. The cross ideal is square zero and these two lists give all indecomposable projective types after identifying the category with projectives over the endomorphism algebra of its additive generator. The data g are the differential of a two-term complex [X→Y]. There are no homotopies in degree zero, so all diagram maps identify with the degree-zero homotopy maps. In degree one the homotopy quotient is the cokernel of the two vertex actions on Hom_C(F⊗X_i,Y_j). Precisely this quotient parametrizes vertex-split extensions: use block triangular arrow matrices with off-diagonal g' and change the splittings at the vertices. A split ordinary sequence splits in diagrams, so ordinary rigidity kills this quotient. Degrees above one vanish by support. Thus these two-term complexes form a presilting object and each remains indecomposable and inequivalent by the degree-zero identification. Two-term presilting completion over an arbitrary field implies the split integral independence of their g-vectors. For a bipartite quiver replace the cross space by the direct sum indexed by its arrows.

In particular any oversized family over an ordinary triangular algebra with finite-global-dimension representation-finite blocks must use a jointly nonselforthogonal restriction on at least one side. Self-orthogonal restrictions on both sides would have at most n(B) and n(C) indecomposable types, by the module bound over representation-finite algebras.

## A semisimple block

Suppose B is semisimple and C representation-finite. Every indecomposable torsionless A-module is either a source-induced projective L_B(S) for a simple B-module S or is supported on C. Indeed embed a torsionless diagram M into L_B(P)⊕(0,Q) with P,Q projective on their respective blocks. The inclusion X→P at the source splits by semisimplicity. The resulting L_B(X)→M is split by restricting the induced retraction from L_B(P)⊕(0,Q) to L_B(X). Its complement has source zero. Thus A is torsionless-finite. With opposite orientations the dual conclusion plus Ringel's two-sided torsionless finiteness gives the same result. Thread Claim 48 now gives the sharp bound on finite-pd self-orthogonal modules, in particular on all self-orthogonal modules when A has finite global dimension.

## The finite local-system part of the six-simple example

Choose the r distinct rth roots of unity for the λ's in characteristic prime to r. Fourier change of the s→u branches presents the seed B with a_j:s→u and b,c:u→v, satisfying b a_j=c a_{j+1} (indices modulo r). Whenever a₀ and b act invertibly on a B-module, all spaces can be identified; T=b^{-1}c satisfies T^r=1 and a_j=T^{-j}a₀. Hence this subcategory is exactly add(⊕_i X_i), with the characters recovering the canonical marked modules.

In the dg triangular category of the six-simple construction, diagrams whose two block restrictions are sums of these finite marks have exactly 3r indecomposable types. Indeed the crossing Hom in degree zero is k for i=j and zero for i≠j by the seed calculation, so each diagram consists of a separate scalar matrix between multiplicity spaces at each i. Reducing these matrices gives W_i=(X_i,0), Q_i=(0,X_i), or Z_i with nonzero structure. None of the W_i or Q_i is compatible with all the Z's. For h≠i, RHom(Z_h,W_i)=RHom_B(X_h,X_i) and RHom(Q_i,Z_h)=RHom_B(X_i,X_h) have nonzero degree two. Thus ⊕Z_i is already maximal **within that class of diagrams**. The unresolved step for the full module problem is to control restrictions outside this class. Ordinary attempts to force b invertible using an arrow-defect quotient run into its nonzero self-Ext¹ already over the Kronecker algebra.
