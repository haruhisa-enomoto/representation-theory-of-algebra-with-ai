# Two finite diagonal strata and both reverse products

Date: 2026-11-19T21:59:58+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

All algebras are finite dimensional and split basic. Products follow paths from left to right. Let a partition of the primitive vertices give the four Peirce blocks

    A = [[C,M],[N,D]].

Assume C and D have finite global dimension. Allow arbitrary bimodule structures and associative pairings M⊗_D N→rad C and N⊗_C M→rad D. The latter inclusions follow from basicity and disjoint vertex sets. No radical of a diagonal algebra is required to be an ideal of A.

## The first Hochschild group, over any field

There is a natural isomorphism

    HH₁(A) ≅ Tr_C(M⊗_D N),       Tr_C(P)=P/[C,P].

To see this take normalized Hochschild chains relative to the common split vertex algebra E and quotient by the subcomplex of the diagonal algebra C×D. The quotient has chain space zero in degree zero. In degree one its chains have one factor in M and one in N, in either order, with cyclically matching endpoints. The mixed degree-two chains have exactly two crossing factors. Terms which multiply two crossing factors become purely diagonal and hence vanish in the quotient. An idempotent and two crossing factors give the relation m⊗n+n⊗m=0. On the surviving orientation the other boundaries give exactly md⊗n=m⊗dn and cm⊗n=m⊗nc. Thus its first homology is the displayed trace. By the Keller mixed-complex input of Claim 42, HH₁(C×D)=0 and HH₀(C×D)=E. This HH₀ maps injectively into HH₀(A), by the projection of A onto its split top. The Hochschild long exact sequence proves the isomorphism. In particular this obstruction is independent of both pairing maps.

## A full criterion for one external bimodule in each direction

Suppose M=X⊗_k Z and N=W⊗_k Y, where X,W are left modules and Z,Y are right modules on the indicated sides. Put

    U=Y⊗_C^L X,          V=Z⊗_D^L W.

In characteristic zero,

    gldim A<∞   ⇔   U is acyclic or V is acyclic.

In the finite case det C(A)=det C(C) det C(D). In particular if both Morita pairings are nonzero, both ordinary tensors H₀(U),H₀(V) are nonzero. Their tensor product is HH₁(A) by the preceding formula, so in this case the obstruction works in all characteristics.

For necessity, quotient the reduced cyclic chain complex of A (relative to E) by the reduced cyclic chains of C×D. The latter complex is acyclic by the same Keller result. In characteristic zero use signed cyclic words. Filter by the number 2r of crossing letters. The old faces and the left and right module actions preserve that number, whereas a product MN or NM removes two letters. If a starting M is distinguished, the fixed-count complex on its ordinary faces is the tensor product of r copies of Bar_C(Y,X)⊗Bar_D(Z,W), shifted by 2r−1. Forgetting the distinguished M takes signed rotation coinvariants for the finite cyclic group of order r, which is exact in characteristic zero. For r=1 there is no stabilizer, so its homology is H(U)⊗H(V) shifted by one.

If the smallest ordinary degree of H(U)⊗H(V) is h, the r=1 class in cyclic degree h+1 cannot die. There is no outgoing smaller positive crossing count, and every higher-count sector first contributes in degree at least r(h+2)−1≥2h+3, strictly greater than the potential incoming degree h+2. The filtration is finite in each degree. This gives actual nonzero reduced HC_{h+1}(A). Conversely filter the normalized open simple bar by crossing count. Three alternating crossing letters already contain both kinds of internal segment, on C and on D, and their derived tensors separate because M and N are external. If either U or V is acyclic, all counts ≥3 vanish on the first page. Writing e=max(gldim C,gldim D), at most three old segments and two crossings remain, giving gldim A≤3e+2. Finally the ordinary block determinant gives

    det C(A) / (det C(C) det C(D)) = 1−χ(U)χ(V).

These arguments allow nonzero radical actions and both kinds of crossing multiplication. The square-zero-extension and common-ideal criteria do not require the above factorization but also do not directly apply to a general Morita context with nonzero pairings in both diagonal algebras.

## A 22-dimensional negative example with no primitive reciprocal crossing pair

Let C have vertices u,v, arrows a₁:u→v, b₁:v→u, a₂:u→v, b₂:v→u in that order, and allow precisely the paths with increasing arrow labels. It has finite global dimension since syzygies of an arrow ideal go to ideals of smaller labels. In source-row convention C(C)=[[5,3],[3,2]], of determinant one, and its inverse entry at u is 2. Write x=a₁b₁a₂b₂ for the two-sided socle path at u.

Take D on s→t→s with arrows c:s→t, d:t→s and relation dc=0. Its Cartan in order s,t is [[2,1],[1,1]], gldim D=2 and ζ=cd is the socle path at s. Put

    X=U_u,   Y=T_u,   Z=e_tD,   W=D e_s/kζ,

where U_u,T_u are the left and right simples at u. Both Z,W have length two. The ordinary tensor Z⊗_D W=e_tW is the line spanned by the image of d, and its positive Tor vanishes by projectivity of Z. Fix its scalar functional f with f(d)=1. Define

    (x_u⊗z)(w⊗y_u) = f(z⊗w) (x_u y_u) x,
    (w⊗y_u)(x_u⊗z) = (y_u x_u) w̃ c z.

Here the scalar simple fibres are identified with k, and w̃ lifts w to D e_s. The second map is well defined since ζc=0. Its image is the ideal spanned by c and ζ. This ideal annihilates W on the left: its only possible nonzero c action would send d to ζ, zero in W. It annihilates Z on the right since dc=0 and dζ=0. The old x annihilates both u-simple exterior factors. Thus all triple crossing associativity conditions hold; the module balancing conditions follow from the displayed maps.

Write m for the primitive u→t crossing and n for the primitive s→u crossing. Products md and dn are nonzero in the crossing modules, so rad(C×D) is not an ideal. The crossing arrows are not reciprocal at the primitive level. Nevertheless nm=c, (md)n=x and n(md)=ζ. The vertex order u,v,s,t gives Cartan matrix

    [[5,3,1,1],[3,2,0,0],[1,0,2,1],[1,0,1,1]].

Its entries sum to 22 and its determinant is 1−2·1=−1. The first Hochschild group is one-dimensional by the trace formula. A cycle representing its generator is

    (md)⊗n − a₁⊗(b₁a₂b₂) + c⊗d.

The reverse product (b₁a₂b₂)a₁ is zero. The crossing component is nonzero in the balanced tensor because d⊗1̄_s=e_t⊗d̄. This proves singularity in every characteristic.

## A smooth example with both corners cyclic Nakayama

Put vertices 0,1,2,3 on a directed cycle, with arrows a:0→1, b:1→2, c:2→3, d:3→0. Impose the single relation abc=0. This defines a finite-dimensional monomial algebra A. The projective resolutions are short: for an arrow other than a its right ideal is the projective at its endpoint (no minimal zero path begins with that arrow); the cover P₁→aA has kernel bcA≅P₃. Thus gldim A=2.

Take C on old vertices 0,2 and D on old vertices 1,3. In C the arrows are ab and cd, with (ab)(cd)=0 and (cd)(ab) nonzero. In D the arrows are bc and da, with (da)(bc)=0 and (bc)(da) nonzero. Both diagonal algebras are the two-vertex finite cyclic Nakayama up to relabelling. Both MN and NM produce the ordinary arrows of the corresponding diagonal algebra. The Cartan of A in cyclic order is

    [[1,1,1,0],[1,2,2,1],[1,1,2,1],[1,1,1,1]].

In the C,D grouping the crossing dimension matrices are [[1,0],[1,1]] and [[1,2],[1,1]]. In particular the crossings are not single external rectangles. The determinant is one, and the example shows that genuine two-way radical products are compatible with smoothness once the bimodules no longer split into the two required exterior factors.
