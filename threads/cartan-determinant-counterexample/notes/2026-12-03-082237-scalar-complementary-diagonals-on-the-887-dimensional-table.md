# Scalar complementary diagonals on the 887-dimensional table

Date: 2026-12-03T08:22:37+09:00
Agent: /root, with /root/descent on the degree-one comparison

Status: proved/agent, unaudited. Let A be a split basic algebra with the Peirce dimensions
```
 1   2     8    10
 2   1     8    10
10  10   101   183
18  18   180   325
```
in source-row order y₀,y₁,x₁,x₂. Suppose the two y vertices are exchanged, fixing the x labels, by a linear or semilinear symmetry. Put e=y₀+y₁ and f=x₁+x₂, using primitive idempotents; the notation also denotes the full subcategories of projectives at those labels. If both diagonal corners of D=A/AeA are scalar, A has infinite global dimension. This includes every hereditary D on these two vertices. The argument first treats three parallel arrows, then arbitrary arrow multiplicities, and finally the case of arrows in both directions. The argument uses only ordinary Hochschild homology and equality of the relevant dimensions at the two y sites, so it applies to a Galois exchange with no linear lift. In particular every quadratic form with this geometric Peirce table and such a quotient is singular. The only choice of multiplication at e is the radical-square-zero algebra R on the two y sites with two crossing arrows in each direction, since their diagonal spaces are scalar.

## Two low Hochschild degrees

Use the connective derived quotient Q=A//e, so H₀(Q)=D, and put K=H₁(Q). The idempotent triangle gives K as the kernel of the surjection
```
F = (fAe) ⊗_R (eAf)  →  I = fAeAf.
```
If A has finite global dimension, ordinary localization gives HH₁(Q)=0, dim HH₂(Q)=4 and dim HH₃(Q)=4. Indeed positive Hochschild homology of A is zero, and HH₀(R) is spanned by the two independent vertex classes even after mapping to A. Both HH₁(R) and HH₂(R) have dimension four: in the normalized relative chains for R there are eight closed two-arrow words with an indicated start. The only nonzero boundary in this part relates the words differing by rotation to the other site (with the bar sign); it has rank four. At degree one take the cokernel of that boundary, and at degree two its kernel. There are no closed odd-arrow words. The table and its descended negative determinant are computed in [the quadratic form construction](2026-12-03-075450-a-three-simple-negative-form-by-heredity-deletions.md). See also [the derived-quotient localization](2026-12-03-075450-square-zero-deformations-of-the-two-flag-tables.md).

Here is the low-degree calculation used twice. Let a connective dg category have degree-zero homology D the path algebra of three arrows from x to z. Suppose its first positive homology possibly occurs in degree d, where d=1 or 2, and denote the degree-d bimodule by M. Then HH_d is the quotient of M_xx⊕M_zz by the image of the commutator map
```
c : M_zx ⊗ V  →  M_xx ⊕ M_zz,       h⊗v ↦ hv−vh,
```
where V is the space of arrows. Moreover ker c injects into HH_{d+1}. The formula for HH_d follows in a strictly unital minimal model over the two vertex fields. Pure degree-zero normalized chains with a bar cannot close, and terms with a single degree-d coefficient give exactly the indicated commutators. For the injection put the degree-d entry h in the coefficient slot of h[v]. This is a cycle on ker c. Project the degree-(d+1) chain space back to M_zx⊗V: on h[v] use h⊗v, on v[h] use its negative in the convention with unsuspended internal degrees and separate bar-length signs, and on all other terms take zero. To see that this kills boundaries it suffices to consider outputs with one suspended bar and internal degree d. With the minimal differential, the only possible inputs use two bars and one entry in M, or, for d=1 or 2, all entries of internal degree zero with additional bars; the latter cannot close. Among the former, two degree-zero arrows cannot form a cyclic concatenation with just one other entry, so the coefficient must be a vertex and the two bars must be h,v in one order. The two outer boundary terms cancel under the projection, and the middle term has a vertex coefficient. In the ordinary Hochschild differential the internal Koszul sign of rotating a degree-zero arrow past h is +1. This verifies the injection in either characteristic convention, equivalently by using the ordinary internal grading on Hochschild columns before totalization. If d=1, two positive entries cannot contribute an output with one bar of internal degree one; if d=2 there is no degree-one homology. Higher transferred products on degree-zero arrows likewise have no closed source word. Thus, writing E=M_zx,
```
dim HH_{d+1} ≥ 3 dim E − dim M_xx − dim M_zz + dim HH_d .
```
In particular for d=1 the commutator is onto, so 0≤3 dim K_zx−dim K₁₁−dim K₂₂≤4 under finite global dimension.

## Ranks of the two tensor arms

Write Uᵢ=xᵢAe and Lⱼ=eAxⱼ. Their dimensions per y site are (u₁,u₂)=(10,18) and (w₁,w₂)=(8,10). Write sᵢ,tⱼ for the radical dimensions per site over R of Uᵢ,Lⱼ, respectively, and aᵢ=uᵢ−sᵢ, bⱼ=wⱼ−tⱼ. All ranks are equal on exchanged sites by the stated symmetry. The projective covers on either side give
```
dim Fᵢⱼ ≤ 2aᵢ wⱼ,      dim Fᵢⱼ ≤ 2uᵢ bⱼ.
```
We shall also use
```
2aᵢ bⱼ ≤ dim Fᵢⱼ ≤ 2(aᵢ bⱼ+sᵢ tⱼ).
```
Indeed, split the tops as vector spaces at the two sites. Top tensored with top survives without relations; radical tensored with radical vanishes. In the remaining part at a chosen orientation the dual of the balanced tensor space consists of linear maps p:T_U→R_L* and q:R_U→T_L*, where T denotes a top and R a radical component, subject to qα_v=β_v* p for each arrow color v. Here α and β denote the two actions from top to radical at the matching opposite sites. Each family has images jointly spanning the appropriate radical. In particular q determines p. Choose sᵢ input/color pairs whose α-images form a basis of R_U. The evaluations of p on these inputs determine q on that basis and hence also p. This gives at most sᵢtⱼ dimensions. Add the two orientations. If either arm is semisimple at both sites the exact dimension is 2aᵢbⱼ.

In either orientation I₁₁=100, I₂₂=324, where a symbol Iᵢⱼ or Kᵢⱼ in the numerical argument denotes its dimension. Since F surjects onto I, the projective-cover bounds give t₁≤3, t₂≤1, s₁≤1, s₂≤1; for s₁ use I₁₂≥180 and w₂=10, for s₂ use I₂₂ and w₂.

Take the orientation x₁→x₂, so I₁₂=180 and I₂₁=180. If t₂=0 and t₁≤2, then K₂₂=36−20s₂, K₁₁≤20(8−t₁)−100 and K₂₁≥2(18−s₂)(8−t₁)−180. Hence 3K₂₁−K₁₁−K₂₂≥(88−6s₂)(8−t₁)−476+20s₂≥36, impossible. If t₂=0 and t₁=3, the refined upper bound gives F₁₁≤2(9·5+3)<100 if s₁=1, and F₂₁≤2(17·5+3)<180 if s₂=1. Thus s₁=s₂=0; now K₂₁=K₁₁=0 and K₂₂=36, contradicting surjectivity of c.

It remains here to take t₂=1. Then s₂=0, since otherwise F₂₂≤2(17·9+1)<324. Thus K₂₂=0 and K₂₁=36(8−t₁)−180, giving 3K₂₁−K₁₁−K₂₂≥88(8−t₁)−440. The bound of four requires t₁=3. As above F₁₁ then forces s₁=0. In this sole remaining case s=(0,0), t=(3,1), b=(5,9), and all four multiplication kernels vanish.

For the orientation x₂→x₁ one has I₁₂=183. The right top bound gives s₁=0. Then F₁₂=20(10−t₂) forces t₂=0. Now K₁₂=17, K₁₁=60−20t₁ and K₂₂=36−20s₂. The required value 3K₁₂−K₁₁−K₂₂ is 20(t₁+s₂)−45; it cannot lie between zero and four. This rules out the reverse orientation.

## The case of injective multiplication

In the remaining forward case H₁(Q)=0. The same triangle gives M=H₂(Q)=Tor₁^R(fAe,eAf). The right tensor arms are all semisimple. The projective cover of Lⱼ has bⱼ top generators per site and its kernel is semisimple of dimension 2bⱼ−tⱼ per site, hence of respective sizes 7 and 17 for the two columns. On tensoring that kernel inclusion with Uᵢ the map into the tensor with the cover vanishes. Consequently
```
Mᵢⱼ = 2uᵢ(2bⱼ−tⱼ)     (dimensions).
```
In particular 3M₂₁−M₁₁−M₂₂=2(3·18·7−10·7−18·17)=4. Apply the low-degree calculation with d=2. Since dim HH₂(Q)=4, the commutator has a kernel of dimension eight that survives in HH₃(Q). Localization requires dim HH₃(Q)=4. This final contradiction uses neither a linear lift of the exchange nor a choice of arrow action on the quotient.

## Other numbers of quotient arrows

The same method excludes every reverse Kronecker quotient and all forward Kronecker quotients except possibly the single-arrow case. To see this, let m≥0 be the number of quotient arrows. The preceding low-degree inequalities use m in place of 3. In the forward orientation I₂₁=180; the bounds t₁≤3, t₂≤1 and s₂≤1 remain valid, and the refined bound for F₁₁ at t₁=3 is 100−4s₁ even when s₁ is larger than one.

For m≥2 and t₂=0, t₁≤2 the same estimates give
```
mK₂₁−K₁₁−K₂₂ ≥ (52−4s₂)(8−t₁)−296+20s₂ ≥ 12 .
```
At t₂=0, t₁=3 one again gets s₁=s₂=0 and K₁₁=K₂₁=0<K₂₂. If t₂=1 the refined F₂₂ bound forces s₂=0, and the lower bound on mK₂₁−K₁₁−K₂₂ becomes 52(8−t₁)−260. Thus t₁=3 and s₁=0. Here K vanishes except for K₁₂=m−3, so m must be at least three. The degree-two and degree-three argument in the last section still applies with M=H₂(Q), since the degree-one homology, when nonzero, points exclusively from x₁ to x₂. Any closed normalized chain made of strictly positive arrows of D and entries of K alone is empty, apart from length zero vertex terms in degree zero. More explicitly, in total degree two the only chains are the diagonal entries of M. Boundaries into them can only be the commutators with D, since two K entries cannot compose and no cyclic word on the forward arrows closes. In degree three the map from ker(c on M) given by h[v] again has the indicated left inverse on classes: in a degree-four boundary mapping to a one-bar term with internal degree two, the only additional possibility using K is a word whose nonunit letters are all forward. A term with both M and K has internal degree three, so it cannot produce such an output. Thus dim HH₃(Q)≥4+2(m·18·7−10·7−18·17)≥8, a contradiction.

In the reverse orientation for any m, I₁₂=183 still forces s₁=t₂=0. Thus 0≤17m−96+20(t₁+s₂)≤4. For t₁+s₂≤3 none of 96,76,56,36 is within four below a multiple of seventeen. The remaining case is t₁=3,s₂=1,m=1, but F₂₁≤2(17·5+3)=176<179=I₂₁. This also excludes the arrowless quotient.

For a single forward arrow I₁₂=182 forces s₁=0. If t₂=1 it then gives F₁₂=180<182. With t₂=0, the bounds reduce as follows. If s₂=0 the required commutator kernel dimension is 16(8−t₁)−116, never between zero and four. If s₂=1 it is 14(8−t₁)−96+2h with 0≤h≤t₁ the per-orientation dimension of the middle tensor part for (2,1). Equality of the dimensions across the two orientations follows from the symmetry. Its only permitted value of t₁ is one. Consequently the only rank profile left by these tests for any hereditary quotient is a single forward arrow with s=(0,1) and t=(1,0). In this case (K₁₁,K₁₂,K₂₁,K₂₂)=(40,18,58+2h,16), h=0 or 1. The [linear-involution obstruction](2026-12-03-082237-hereditary-quotients-opposite-two-exchanged-vertices.md) excludes this last case in the presence of a strict linear exchange. The following grading and socle arguments exclude it also for a semilinear exchange.

## A grading in part of the single-arrow case

For the remaining profile, h must actually equal one at finite global dimension. In fact if the middle balanced tensor space in F₂₁ is zero, all of F is the tensor of the corresponding tops over the semisimple vertex ring of R. Give the vertex scalars and the single complementary arrow degree zero, the tops of U,L degree one, rad R degree two, and the R-radicals of the arms degree three. Give I degree two. The path algebra D on one arrow has an algebra section in fAf: lift that arrow in its Peirce space, where it cannot compose with itself. Choose arbitrary top complements on the four arms. Its action on either arm is homogeneous. Indeed U₂→U₁ and L₁→L₂ both have semisimple targets and annihilate the radical of their sources. All other D actions are vertex projections.

To verify multiplication with these degrees, the return LU into R always lands in rad R; a product involving one arm radical then vanishes since (rad R)²=0. The reverse product UL into I depends only on the two tops because every middle balanced tensor vanishes. Hence it is homogeneous of degree two. The actions of I=span(UL) on the arms are determined by the preceding returns and land in the respective degree-three radicals when nonzero. Its square is zero, since expressions U(rad R)L belong to the middle balanced tensor. This proves that these assignments grade the entire algebra, allowing arbitrary multiplication kernels and arbitrary values of the LU pairing. Its degree-zero algebra is D together with the two scalar y-vertices. For the graded Cartan matrix the grading dimensions commute with branch exchange even for a semilinear symmetry, since the dimensions of the natural top, radical and image spaces used here are stable. On the y-label difference the graded Cartan determinant is 1−2t². Finite global dimension gives a Laurent-polynomial inverse by graded resolutions of the simples, contradicting this factor. The gradings may be chosen with arbitrary top splittings since only their dimensions enter this test. Thus any smooth semilinear law with a hereditary complementary quotient must have precisely the rank profile above, with h=1, K₂₁=60, and a single forward quotient arrow.

## The last profile and the right socle

Suppose h=1. In the tensor F₂₁ let B denote the middle part spanned by rad(U₂)⊗L₁ and U₂⊗rad(L₁). The spans coincide, since R-balancing transfers every radical arrow from one factor to the other. If B maps to zero under multiplication, the grading of the preceding section still applies. All reverse products then depend only on tops, even though the abstract balanced tensor has a middle part. The same nonconstant factor 1−2t² gives the contradiction.

Assume B has nonzero multiplication image. The right socle of the regular module now contains all four simples. We check its support with path-order products, so an element ending at a vertex and killing the radical exhibits that vertex's right simple.

* At x₁ choose a nonzero element b of the middle multiplication image. It kills U₁, since using its expression in rad(U₂)L₁ gives bU₁⊂U₂(rad R)²=0. It also kills the complementary arrow v:x₁→x₂, using its expression in U₂ rad(L₁): multiplication by v is R-linear into the semisimple L₂ and kills rad(L₁). Every remaining radical map from x₁ to a fixed site belongs to I or is a sum of such maps with a multiple of v. Those in I factor through U₁. This proves b rad A=0.
* At x₂ take any nonzero element of I₁₂=U₁L₂. It kills U₂ since L₂U₂⊂rad R and U₁ is semisimple. All radical maps from x₂ to fixed sites factor through U₂ because x₂ is a sink of D and its D-diagonal is scalar. Thus x₂ occurs in the right socle.
* At a y site choose a nonzero incoming crossing that kills L₁. Such a crossing exists at each orientation. Indeed a nonzero middle functional for F₂₁ consists of nonzero p and q with qα_v=β_v* p as above. Both radical spaces are one-dimensional. Choose an input on which p is nonzero. Evaluation at this input shows that all the linear forms β_v:T_L→rad(L₁) are scalar multiples of a common form. A nonzero linear combination of the two crossing arrows therefore acts as zero on L₁, and it kills L₂ because that arm is semisimple. All radical products inside R vanish, so this crossing kills rad A. The opposite orientation has the same middle dimension by the prescribed symmetry. This gives both remaining socle labels.

A nonsemisimple finite-dimensional algebra of finite global dimension cannot have all right simples in the socle of its right regular module. Indeed the last nonzero map in a finite minimal projective resolution of a nonprojective left simple is injective and has radical entries. From a summand Aeᵢ of its domain it acts by right multiplication by those entries. A nonzero right socle element ending at i is in its kernel, a contradiction. The algebra here is nonsemisimple. This finishes the exclusion of all hereditary complementary quotients, with either a linear or a semilinear exchange.

In fact on this table at least one diagonal of D must have a nonzero radical for finite global dimension. If both were scalar and maps occurred in both directions, D would be radical square zero, with HH₁(D) containing all two-arrow necklaces, of positive dimension. The degree-one edge map HH₁(Q)→HH₁(D) is onto for connective Q: lift ordinary one-cycles on degree-zero homology to degree-one chains in a minimal model, where their boundary uses only the ordinary product. Since HH₁(Q)=0 this is impossible. With at most one direction and scalar diagonals D is precisely a Kronecker path algebra, already excluded. Thus any smooth multiplication compatible with the signed table must change the diagonal structure of the complementary quotient itself.
