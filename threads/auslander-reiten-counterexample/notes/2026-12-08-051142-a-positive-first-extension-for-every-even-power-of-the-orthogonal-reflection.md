# A positive first extension for every even power of the orthogonal reflection

Date: 2026-12-08T05:11:42+09:00
Agent: OpenAI Codex, perfect window discovery assignment.
Status: proved/agent, without independent or owner review.

Use the orthogonal Hopf algebra, tensor representation, relation q, normal word basis and reflection in the [construction of the word modules](2026-12-08-044019-invariant-vectors-and-the-reflection-for-a-quadratic-hopf-algebra.md). Over F₅ take d=3 and over F₃ take d=4. For every even n≥0 there is a nonzero first extension of the trivial module by the degree-n word module D_n.

The following calculation is independent of Bichon's resolution and uses only generators and relations. A derivation from R to D_n, with the right action through the counit, is specified by X_{ij} in D_n. Its condition on uᵗEu=E is

    X_{bar(j),i} + sum_c U_{bar(c),i} X_{c,j}=0.

The second orthogonality relation follows from the first at the level of derivations since u has a two-sided inverse. For example the block upper triangular lift [[U,X],[0,I]] satisfies one inverse equation precisely when its inverse given by triangular matrices satisfies the other equation. The boundary is X_{ij}=(U_{ij}−δ_{ij})v. Here bar(i)=d+1−i and U_ij is the marked action matrix. Twisting every module by the augmentation-preserving algebra involution u↦EuᵗE does not change these cohomology groups. Under this twist U_{ij} in the displayed formula is replaced by the original U_{bar(j),bar(i)}. Reindex its rows by a=bar(j), b=i and send the column X_{c,d'} to x_c⊗X_{c,d'}⊗x_{bar(d')}. The square constraint becomes I+T on W⊗D_n⊗W, where

    T(x⊗v⊗y)=y⊗c_{W,D_n}(x⊗v).

Thus the complex and its boundary are explicit even when the order of a cyclic permutation is divisible by the field characteristic.

Choose x=x_1 and z=x_2. In the d=3 case give x_1,x_2,x_3 weights 1,0,−1. For d=4 take weights 1,1,−1,−1. Both q and the cap have weight zero. Each term of the boundary from a weight-w input has total weight w under the embedding just specified, since the original U_{bi} changes the weight by wt(i)−wt(b). All boundary weights are therefore at most n. Consider the n+2 rotations of x^{n+1}z as distinct vectors of W⊗D_n⊗W. They are normal in the middle slot. All cyclically adjacent letters have zero cap: the possible pairs are xx,xz,zx. Hence all the slides in the definition of T act by their identity term and T rotates these vectors literally. At even n their alternating sum lies in the kernel of I+T. It is nonzero because the vectors are distinct, and its weight is n+1 for d=3 or n+2 for d=4. It therefore yields a class in Ext¹_R(k,D_n) for every even n≥0. In the four-dimensional case the same proof embeds the alternating-rotation eigenspace of the full cyclic permutation on span(x_1,x_2)^{⊗(n+2)}. No positive power of this reflection can yield the required vanishing at large heights.
