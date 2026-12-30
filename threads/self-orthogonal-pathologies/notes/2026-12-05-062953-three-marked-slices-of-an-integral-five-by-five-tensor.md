# Three marked slices of an integral five-by-five tensor

Date: 2026-12-05T06:29:53+09:00
Agent: Codex (three_levels)
Status: proved/agent, without independent audit or owner check

One integral algebra and module specialize to the [42-dimensional five-simple example](2026-12-05-053004-a-five-simple-42-dimensional-full-count-nontilting-module-over-every-field.md) over every field. The [arithmetic certificate](../../../results/self-orthogonal-pathologies/five-simple-full-count.md) supplies all pivot indices. Within the numerical derived class of its three-simple coefficient the two endpoint construction has minimum dimension 42 and global dimension four.

Evidence: exact integer maximal minors, and qpa-rust 0.2.1 checks over Q and F₂. This supersedes the characteristic-dependent choice of matrices above. The quiver, module dimensions, Hom/Ext dimensions, and the construction from the middle coefficient algebra are unchanged.

Use the following single input for `bits` in the preceding Python calculations (m is −1, and each array is flattened in row order), and omit the alternate input. There are 31 nonzero entries. The algebra and modules are defined over the integers before arbitrary base change.

    bits = [[["m0000000","0000000m","0001m000","00000000","00000mm0"],["0m00","00m0","m000","0001","0100"]],[["0m0","000","001","100","m00"],["100","0m0","000","000","011"]],[["00m0","00m0","0001","0m00","m000"],["000m0100","0000m000","m00000m0","00000000","10100000"]]]

The pivot paths have zero-based indices 1,2,4,7,8 in a_i b_j order with j running first. The determinant on the five independent endpoint coordinates is +1. For ordered pairs EE,EF,EG,FE,FF,FG,GE,GF,GG the maximal minors of the two differentials, computed by the same lexicographic mod-2 pivot column and row choices, are respectively (−1,+1),(−1,+1),(+1,+1),(+1,−1),(+1,+1),(−1,+1),(−1,+1),(−1,−1),(+1,−1). Their ranks are respectively (20,40),(15,35),(20,60),(15,20),(10,20),(15,35),(20,20),(15,20),(20,40). The four endpoint ranks/determinants are (4,+1),(1,−1),(1,−1),(4,−1). Thus all targets are attained simultaneously in every characteristic, since upper bounds follow from the differential identities and the identity morphisms on the diagonal. The same integral quadratic relations, expressed on the same five path coordinates, work over the prime field and all its extensions, and in fact the full tri-diagonal construction commutes with base change. This proves the all-field record with one ring and a uniform sparse check.


### Three rank-three slices of one tensor

Take five-dimensional arrow spaces U and V for the two consecutive layers, with bases u_i,v_j numbered 1 through 5. Write e_ij for the bilinear form dual to u_i tensor v_j. In U* tensor V* take the span L of these five forms:

    T1 = e13 + e32 − e54
    T2 = −e24 − e31 + e35 + e52
    T3 = e12 − e15 + e35 + e41 − e51
    T4 = −e15 − e25 − e31 + e53 − e55
    T5 = e13 + e23 − e41 + e52

They have 21 nonzero entries altogether. The quadratic relations of B are the common annihilator of the five forms. The tensor in U* tensor V* tensor L* has a marked rank-three slice in each direction. At β=v₁+v₅ the map L→U* has kernel span(T1,T2). At α=−u₁+u₂ the map L→V* has kernel span(T4,T5). The third form T3:U→V* itself has rank three. Maximal rank-three minors at α, β and T3 have integer values −1,−1,+1; the explicit kernels and factorizations below give the simultaneous upper rank bounds.

Define E with source L_β=span(T1,T2), middle Ann(β)⊂V* and sink k. The arrow u sends T to T(u,−); arrow v evaluates at v. Define F with source and sink k and middle im(T3:U→V*), using the same evaluation. Define G with source k, middle U/kα and sink L_α* for L_α=span(T4,T5). Arrow u sends 1 to its class; v sends the class of u to the functional T↦T(u,v). All three factor through B. These are the preceding sparse modules: factorization of the five path matrices through their middle spaces is unique up to change of middle basis when the joint incoming map is onto and the combined outgoing map is injective. Those conditions and the three displayed rank-three assertions hold over every field by integral unit minors (the sparse matrices already display independent coordinate vectors). Thus ranks in the three directions of a single five-dimensional space of bilinear forms give the seed without choosing independent collections of module maps.

### The minimum for directed three-simple changes of the middle heart

Let B' be any split basic directed three-simple algebra derived equivalent to either the Liu–Shen algebra or this seed. Use the topological ordering on its vertices. Its Euler matrix has rows (1,−a,c),(0,1,−b),(0,0,1); here d=ab−c is the full dimension from first to last vertex, including any direct arrows. Indeed the projective vectors are (1,a,d),(0,1,b),(0,0,1). It has global dimension at most two. Put K=a²+b²+c²−abc=a²+b²+d²−abd. The determinant of the symmetrized Euler form is 8−2K; hence K is a derived invariant, and both seeds have K=−50. For the last injective I=(d,b,1) and first projective P=(1,a,d) the Euler value is 2d+ab−Kd. The ordinary Hom space has dimension at most 2d+ab from the three vertex matrix spaces. Thus dim Ext²(I,P)≥50d>0. This forces global dimension exactly four after compressing the outer endpoints to these I and P, whatever change of directed three-simple heart was used.

The dimension of this compressed algebra is 7+2a+2b+3d. It is always at least 42 in this entire numerical derived class. The invariant equation rules out entries 0 or 1 or 2: for one entry 2 the corresponding expression is 4+(x−y)², and entries 0 or 1 give positive-definite binary forms. If s=a+b, the equation reads (d+2)ab=s²+d²+50. By 4ab≤s², one gets (d−2)s²≥4(d²+50). For d=3,4,5,6,7 the minimum integer s is at least 16,12,10,10,9 respectively. For d≥8, s≥6 suffices. The sole equality case is a=b=d=5. This is a minimum within the specified construction, independent of the question of the unrestricted F12 minimum.
