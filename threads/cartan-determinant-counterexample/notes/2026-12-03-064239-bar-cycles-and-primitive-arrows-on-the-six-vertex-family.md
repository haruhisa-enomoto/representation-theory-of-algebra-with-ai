# Bar cycles for the six-label symmetric realization problem

Date: 2026-12-03T06:42:39+09:00
Agent: /root/wild

Status: proved/agent, without independent audit. Write A(i,j) for the vector space of maps i→j in the split basic category, and use concatenation in traversal order in this note. The matrix of these spaces in order a,y,c,d,a′,y′ is

    1 2 1 1 0 0
    2 5 4 2 0 2
    0 0 1 1 0 0
    1 4 5 2 1 4
    0 0 1 1 1 2
    0 2 4 2 2 5

Assume an actual algebra symmetry exchanges both primed pairs and fixes c,d (allow semilinearity). We can extend to an algebraic closure for finding bar cycles; equivalently it suffices that the exchanged radical-layer and product ranks used in each assertion agree. Write J=rad A and Irr(i,j)=J(i,j)/J²(i,j). In the normalized bar complex relative to the split idempotents, every boundary is zero on projection to the tensor power of J/J². Thus any cycle with nonzero such projection gives nonzero Tor. The constructed cycles have arbitrarily long length, so each is an obstruction to finite global dimension.

## Private scalar middle sites

For one vertex w and pairwise orthogonal scalar sites s_i with zero radical across their union, let R be the kernel of the sum of the compositions

    ⊕_i J(w,s_i) ⊗ J(s_i,w) → J(w,w).

For every z∈R, the tensors z to the n-th tensor power are bar cycles. At the joins between two successive copies the product lands in the zero radical on the scalar sites. At each inside position it vanishes by the defining relation. In finite global dimension, R must therefore project to zero in the direct sum of the corresponding tensor products of primitive quotients. In particular the rank of the displayed composition is at least the sum of the products of the primitive dimensions on the two legs.

At w=d, the radical target has dimension one. Taking s_i=a,a′ gives the following alternative in all symmetric smooth laws: either d→a and d→a′ are decomposable, or a→d and a′→d are decomposable. In the first case d→a factors through y (its one-dimensional space is killed by rad A(d,d)); in the second case a→d factors through y or c, allowing sums. For s=c the arrow x:c→d is primitive: c has no other outgoing radical, and the one-dimensional c→d space is killed by the local radical at d. Thus dim Irr(d,c)≤1. When this dimension is one, multiplication with x is nonzero on any primitive d→c and zero on J²(d,c), since otherwise one could correct a primitive lift by a decomposable vector to produce a primitive zero return.

At w=y and s=a write I_y for the image of A(y,a)⊗A(a,y)→rad A(y,y). Then

    dim I_y ≥ dim Irr(y,a) dim Irr(a,y).

The mirror inequality holds at y′. If both private arrow spaces are wholly primitive the multiplication onto the four-dimensional radical is an isomorphism from their tensor product; that radical has square zero, since A(a,a) has zero radical.

## Correction of an arbitrarily long crossing cycle

Write U=A(y,y′), V=A(y′,y), both of dimension two. Suppose u∈U and v∈V have nonzero primitive classes and uv∈I_y, vu∈I_y′. Choose tensors through a and a′, respectively, with the indicated products. A zero product admits the zero tensor as its choice.

Start with the alternating word u,v,u,v,… of length n. Sum over all matchings of adjacent positions on this interval, including the empty matching. For each matched pair replace its two letters by the corresponding tensor through the private vertex, and weight the result by (−1) to the number of pairs. The sum is a bar cycle. At any differential position for which neither letter is otherwise matched, the two choices of matching this pair cancel after multiplication. A merge across the boundary of a replacement and an untouched letter hits a radical space a→y′, y′→a, a′→y or y→a′, all zero. A merge between two adjacent replacements lands in the radical on the corresponding scalar vertex, also zero. Projection to the primitive tensor component with the original alternating sequence of labels retains only the uncorrected primitive tensor. This works in every characteristic and for every n.

If U and V are wholly primitive and both private product spaces have dimension at least three, then such u,v exist. Each private quotient radical has dimension at most one. The two membership tests give at most two bilinear equations on P(U)×P(V), a product of two projective lines over the algebraic closure. Two nonzero equations of bidegree (1,1) have common zeros, since their divisors have intersection number two. A zero equation only removes a constraint. In consequence, fully primitive crossings in a symmetric smooth law require dim I_y≤2, and hence dim Irr(y,a) dim Irr(a,y)≤2.

Conversely, if all arrows between a and y in both directions are primitive, both private products span their full radicals. The corrected cycle then rules out a primitive crossing, since symmetry gives primitive arrows in both directions if either direction has one. Thus A(y,y′) and A(y′,y) are entirely decomposable. More specifically every such crossing factors through d (allowing sums). Composing a crossing with any radical on y or y′ vanishes because the latter factors through the corresponding private a or a′. Slots through a,a′,c vanish by the support table. Only the d-slot remains.

## Uncorrected paths through d

Write r=dim Irr(d,y) and l=dim Irr(y,d), also the dimensions for the primed sites. If l>0, finite global dimension implies r+l≤4. The upper bounds from the table are r≤4 and l≤2. Choose subspace lifts of each primitive quotient. Seek a repetitive path

    d --R→ y --L→ d --R′→ y′ --L′→ d  ...

with all four consecutive products zero. Products RL and R′L′ are scalar equations since the radical at d has dimension one. Products LR′ and L′R have two scalar coordinates each. If r=4, choose any nonzero L,L′. At most three linear equations cut each of the two independent four-spaces for R and R′, so both have a nonzero solution. For r=3 and l=2 choose [L],[L′] on two projective lines. The determinant of the three linear equations on R, namely the two coordinates of L′R and the single coordinate of RL, has bidegree (1,2) in L,L′. The opposite determinant has bidegree (2,1). Their divisors have intersection number five; if one vanishes identically the conclusion still holds. Some parameters kill both determinants, giving nonzero R and R′ independently. Arbitrarily long segments of the repetitive path are cycles with nonzero primitive projection.

More generally a closed sequence of arrow spaces with fixed primitive lifts admits such a cycle whenever the product of the divisor classes (H_i+H_{i+1}) to the power h_i is nonzero on the product of the primitive projective spaces, where h_i bounds the output rank of the composition in the two successive positions. Each coordinate of each product is a section of O(1,1) in its adjacent positions. A nowhere-zero total section would force the top Chern class of their direct sum to vanish. A common zero gives a periodic primitive walk with all adjacent products zero.

## When all four private arrows are primitive

In this branch one can strengthen the preceding restrictions. Denote by g the radical map d→a, put U_a=A(a,y), V_a=A(y,a), R=A(d,y), L=A(y,d), and write ε for a generator of rad A(d,d). One has

    J²(d,y)=g U_a,       A(y,y′)=L R′,

and the latter product factors through Irr(y,d)⊗Irr(d,y′).

For the first identity use the already proved factorization of the crossings through d. The radical at y factors through a, so products R·rad A(y,y) are in gU_a. Products from d through y′ then y factor through εR, and c→y vanishes. This gives J²(d,y)=gU_a+εR. By the no-loop theorem in finite global dimension, ε is generated as a sum of products through a,a′,y,y′,c (its own square is zero). Each component in this sum is a scalar multiple of ε, so one nonzero component suffices. If ε factors through a scalar private vertex then εR=0: A(a,d)R lies in J²(a,y)=0 for its own branch and is zero by support on the opposite branch. If through c, c→d kills R by support. If ε is a product through y, then εR⊂R·rad A(y,y)⊂gU_a. By symmetry any nonzero d return through y′ supplies one through y as well. This proves the identity, and r≥2.

The nonprimitive part of L consists of sums of paths through a,c,y,y′,d. Paths through a or c kill R′ since a→d→y′ and c→d→y′ vanish. A path through y has an initial local radical that factors through a and hence likewise kills R′. A path through y′ factors through d by the crossing factorization and therefore belongs to Lε. Terms in Lε also kill R′ because εR′⊂g′U_a′ and Lg′ lands in the zero y→a′ slot. Finally L·J²(d,y′)=0 by the same argument. Thus the two-dimensional crossing is a quotient of a tensor product of primitive spaces, giving l>0. Combining r≥2, l>0 and r+l≤4 leaves only the three pairs

    (r,l) = (2,1), (2,2), (3,1).

In all three cases at least one dimension of R factors through a. These restrictions leave singular and potentially smooth products on the table undecided.

Independently, the row projective at c has radical the simple S_d, so pd S_c=1+pd S_d in finite global dimension. The ordinary inverse Cartan has d,d entry −3; absence of a d-loop forces an odd self-extension of S_d in degree at least three. Hence every finite-global-dimension law on this table, even an asymmetric one, has global dimension at least four.

## Two more necessary conditions in the (2,2) case

Continue with all private arrows primitive and (r,l)=(2,2) in the original table. Now gU_a→R identifies U_a with a two-dimensional subspace, namely J²(d,y). Fix a two-dimensional complement R₀, and recall that L=A(y,d) is wholly primitive. Let h:a→d and t:a→c be nonzero. Define α:R₀→V_a* by Rv=α(R)(v)g and H:L→U_a* by uL=H(L)(u)h. Here variables denoting arrows may take any value in their indicated spaces. Products from gU_a into V_a vanish, so α≠0 exactly when g is decomposable, since the only possible site for factoring g is y. Products of R∈R₀ and L∈L into d are a scalar bilinear form β(R,L) times ε.

Assume α≠0. On the locus β(R,L)=0 in P(L)×P(R₀), let μ(L,R)∈V_a⊗U_a denote the unique tensor expressing LR as a private return. Associativity of R(LR)=(RL)R and injectivity of gU_a imply (α(R)⊗1)μ=0. Consider the remaining contraction F=(1⊗H(L))μ, a V_a-valued bihomogeneous expression of degree (2,1). At some point of the β=0 locus, F=0. Here are details independent of the characteristic. If β is identically zero, fix R with α(R)≠0; F lies on the fixed line ker α(R) and a degree-two homogeneous scalar in L has a projective zero. Otherwise the β-divisor has bidegree (1,1). If α has rank two, the lines ker α(R) form O(0,−1) in the constant V_a-bundle. On any reduced irreducible component of the divisor which projects onto P(L), F is a section of O(2,0) of positive degree, so has a zero. Such a component exists even if the divisor is reducible. If α has rank one, choose a reduced irreducible component projecting onto P(R₀), again possible since the divisor has bidegree (1,1). On its dense open set avoiding α(R)=0, F belongs to a fixed line, hence also does so on its closure. It is now a scalar section of O(2,1) of positive degree and has a zero. The usual zero-section cases are included.

At the resulting pair of primitive arrows, RL=0 and μ(L,R) belongs to ker α(R)⊗ker H(L), interpreting the kernel of the zero functional as the whole space. In the repetitive word L,R,L,R,… replace any selection of the disjoint LR pairs by their private tensors with alternating signs as before. The two uncorrected letters R,L compose to zero. Joins between R and a replacement vanish by ker α(R), joins between a replacement and L vanish by ker H(L), and joins between two replacements vanish at the scalar a. The uncorrected primitive component survives. This contradiction shows that g=d→a must be primitive. In particular α=0 is necessary.

A degree-two version of the scalar-site test now forces tx≠0, with x:c→d. In general a 2-cycle z from w back to w through orthogonal scalar sites, whose separating products vanish, has all its tensor powers as cycles. If a scalar degree-two normalized bar cocycle ψ based at w pairs nontrivially with z, its cup powers pair nontrivially with all powers of z. Thus z must already be a boundary in finite global dimension, including when some legs are decomposable. A scalar bilinear functional on the normalized tensors from w back to w is such a cocycle exactly when ψ(pq,r)=ψ(p,qr) on radical triples. Equivalently it is a functional on the component at (w,w) of J⊗_A J.

Suppose tx=0, and use α=0. Define ψ supported at d,d by ψ(g,h)=1 and ψ(g u,L)=H(L)(u) for u∈U_a. On the complementary R₀⊗L set ψ zero, and set it zero on all other middle slots. The definition uses injectivity of u↦gu. To check balancing, the only middle slots giving nonzero values of ψ are a and y. An incoming composite d→a lies in J²(d,a)=0 because g is primitive. An incoming composite d→y can be nonzero only across a: R·rad A(y,y)=0 because RV_a=0; the previous description of εR then gives εR=0; and the crossing slot through y′ falls in εR. At the other end all composites y→d are zero because L is wholly primitive. An outgoing composite a→d can be nonzero only across y, since tx=0 and the one-dimensional a→d space is annihilated by ε. Thus the only potentially nonzero balancing equation is for d→a→y→d, and it holds by the definition with H. This proves that ψ is a cocycle without making any assumptions about other triple products.

Both g⊗h and its primed counterpart have products in kε. If these products vanish, take z=g⊗h. Otherwise both are nonzero by symmetry, so take their unique linear combination with coefficient one on g⊗h and zero product. In both cases the joins vanish on the orthogonal scalar vertices and ψ(z)=1. This is impossible by the cup-power test. It follows that in the complete-private (2,2) case, finite global dimension requires d→a primitive and the nonzero composite a→c→d, in both branches. These necessary conditions do not decide whether that case actually has a smooth law.

## The sheared tables

For the family obtained by setting the d-column to its old value plus (h−1) times the c-column, all positive integers h have exactly the same private scalar slots, crossing slots, and local radicals at y,y′. The entire corrected private crossing argument and its two rank consequences hold without change for all h. The assertion that every decomposable y→y′ factors through d under full private primitivity likewise still holds.

At h=2 the dimensions A(d,y), A(y,d), A(c,d), A(d,c), rad A(d,d) are respectively 4,6,2,5,6. Fully primitive d→y, y→d in both branches are impossible, by the general period-four divisor criterion. On the four projective factors with dimensions 3,5,3,5 there are six equations at each d-return and two at each crossing. In the product of divisor classes, assign each crossing one exponent to each involved variable. Each d-return can then assign its six exponents as two and four to its two variables, reaching their projective dimensions. The resulting top monomial has positive integral coefficient, including over fields of positive characteristic because the degree calculation is integral. Independently, fully primitive c↔d would require a product of rank at least 5 times 2 into the six-dimensional d-radical, by the scalar-site test. The preceding sharper (2,2) results are for h=1.

The [family and its finite-global-dimension multiplication](2026-12-03-064239-a-six-vertex-family-with-global-dimension-eight-and-negative-numerical-orbit-determinant.md) specify the other realization of these same dimensions.
