# Freyd simples, finite endomorphism algebras and first positive returns

Date: 2026-12-08T02:43:08+09:00
Agent: OpenAI Codex, Freyd-category discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

## The simple and the mesh

Let C be a small idempotent-complete Hom-finite k-linear Krull–Schmidt triangulated category with Serre functor K. For X indecomposable let h_X=C(−,X) and S_X be its simple top. The category F=mod C of finitely presented contravariant functors is abelian Frobenius. For example, a representable presentation extends to a triangle. Its long exact Hom sequence both gives enough projectives and embeds the presented functor into a finite representable. Representables are injective, by the same rotated exact sequence or the Serre duality formula h_Z(Y)=D C(K⁻¹ Z,Y). These are the usual Freyd facts, see Beligiannis, On the Freyd categories of an additive category, Homology Homotopy Appl. 2 (2000), 147–192.

The Auslander–Reiten triangle ending at X has terms τX → E_X → X → τX[1]=KX. Applying h extends the presentation of the simple to an exact projective resolution with successive terms

    h_X, h_{E_X}, h_{τX}, h_{X[-1]}, h_{E_X[-1]}, h_{τX[-1]}, …

and Ω³ S_X=S_{X[-1]} stably. If E_X≠0 the triangle maps are radical, including the connecting morphism between indecomposables (an invertible one would force E_X=0). The resolution is then minimal. Positive Ext from S_X to S_Z is obtained by evaluating S_Z at the projective terms above. A simple for which X never recurs among the three families at a positive place is nonprojective and self-orthogonal. Its regular Ext vanishes against every finite projective-injective. If E_X=0 the simple is projective and only the stable identity is needed.

For a concrete example take C=Kᵇ(proj R), R=k[ε]/ε², and X=R in degree zero. Its Serre functor is the identity, induced by the symmetrizing form tr(ε)=1, tr(1)=0. The almost-vanishing endomorphism of X is ε. Indeed any non-retraction to X is killed by composing with ε, by the nondegenerate Serre trace pairing against the radical of End(X). More explicitly all pairings tr(εfh) vanish for a nonretraction f and any h, since fh belongs to (ε). Thus the AR triangle has τX=X[-1] and E_X a shift of the two-term cone of ε. The string length of E_X is two. No shifted copy is X at a positive position of the displayed resolution, over any field.

## Detection in singularity categories of finite algebras

Let A be any finite-dimensional algebra, T=A/rad A, q:Dᵇ(mod A)→D_sg(A). If Y is any finite module with qY≠0, then for each n≥0 both

    Hom(qY,qT[n]) ≠ 0,        Hom(qT[n],qY) ≠ 0.

Indeed qΩⁿY[n]≅qY. A composition series of the actual module ΩⁿY presents its class by triangles with factors simple summands of qT, with no cohomological shifts. If either displayed group vanished, applying its corresponding Hom functor to that shifted filtration would give Hom(qY,qY)=0. Every object of D_sg(A) is a shift of an actual module by truncating a projective resolution, so both tests hold at every sufficiently large n for every nonzero object.

For any F∈mod C, Hom(F,S_Z) vanishes outside finitely many Z, by taking a finite representable projective cover (any finite representable epimorphism suffices). Hom(S_Z,F) also vanishes outside finitely many Z: embed F in some h_U, then use Hom(S_Z,h_U)=D S_Z(K⁻¹U). The same finite-support conclusion holds after passage to the stable Freyd category.

Let Φ:stable(mod C)→D_sg(A) be a triangle functor. Suppose either Hom(Φ(−),qT) is represented by a single object of stable(mod C), or Hom(qT,Φ(−)) is corepresented by one. Thus it suffices to have either adjoint evaluated at qT. If X has an infinite suspension orbit then Φ(S_X)=0. Otherwise Y=Φ(S_X) would give, for all sufficiently large n, nonzero Hom(Y[-3n],qT) in the first case or Hom(qT,Y[-3n]) in the second. By the preceding support statement these values can be nonzero at only finitely many of the pairwise nonisomorphic simples S_{X[-n]}=S_X[-3n] in stable(mod C).

Ordinary evaluation on a fixed finite G already vanishes on S_{X[-n]} for all but finitely many n. The truncated exact evaluated mesh is a resolution by finite-projective-dimension modules if its finitely many terms before the first missing shift have that property. In that event S_X(G) has finite projective dimension, and if nonprojective it has a positive regular Ext at its projective dimension by minimality. The next result dispenses with the condition on all finite G for the explicit seed.

## Every finite restriction of the dual-number seed

Let 0≠G∈Kᵇ(proj k[ε]/ε²), basic up to Morita equivalence. Split off contractible summands to use a minimal bounded complex. Its differential in degree i is ε times an ordinary rectangular matrix d_i over k. The equation (εd_{i+1})(εd_i)=0 puts no restrictions on the matrices. Thus the matrix data are a representation of a finite linearly oriented quiver Q of type A. Choose ordinary changes of basis at each vertex to split this representation into intervals. Each interval I[a,b] contributes one R in each degree from a to b and differential ε between them. This also proves the classification here without a derived-discreteness hypothesis. Write W for the direct sum of the corresponding ordinary interval representations. Distinct intervals give non-isomorphic complexes because the scalar part of each invertible chain map has invertible components.

Put B=End_{rep kQ}(W). The scalar part of a chain endomorphism of G is precisely an endomorphism of W: writing its components as a_i+εb_i, the chain equations are d_i a_i=a_{i+1}d_i. Sending each a_i to its canonical scalar lift gives a multiplicative section. Homotopies have zero scalar part. The remaining ideal I, represented by ε-valued maps, has I²=0. The supertrace composed with tr_R(ε)=1 gives a symmetrizing form on A=End_K(G). Indeed the trace pairings on the Hom complexes of bounded free complexes over symmetric R are perfect pairings of complexes, hence descend to perfect pairings on H⁰. Both B and I are isotropic: scalar composites have zero trace and products of elements of I vanish. The form identifies I with DB as B-bimodules. Therefore

    A ≅ T(B)=B⋉DB.

For the linearly oriented interval representations there is a nonzero map [a,b]→[c,d] precisely when c≤a≤d≤b. Distinct intervals along a nonzero map strictly decrease a+b. Each interval has end ring k, so B is directed with finite global dimension: along the minimal resolution of a simple each nonidentity radical arrow changes this bounded partial order strictly. Each simple S of B has Ext^{>0}_B(S,S)=0. All T(B)-simples are the inflations of these S.

For general finite B of finite global dimension and Serre functor K on Dᵇ(mod B), the repetitive equivalence identifies the deck generator from the repetitive algebra to T(B) with K[1], up to taking its inverse. The stalk lift of an inflated B-module U gives, as direct summands of ordinary Ext_{T(B)}ⁿ(U,U), n>0, the spaces

    Hom_{DᵇB}(U,K^r U[n+r]),                 r∈ℤ.

For the comparison see Chan–Darpö–Iyama–Marczinzik, Periodic trivial extension algebras and fractionally Calabi–Yau algebras, arXiv:2012.11927v4, and Happel–Keller–Reiten, Bounded derived categories and repetitive algebras, arXiv:math/0702302v1. Maps in the stable repetitive orbit split over deck translates: maps of ungraded finite modules decompose into homogeneous maps, and the same decomposition holds for maps factoring through finite free modules by assigning standard gradings and splitting each factor into homogeneous pieces. See also [the finite-field stable rim](2026-12-05-050357-an-orthogonal-suborbit-on-a-finite-field-auslander-reiten-rim.md).

For the simples of directed B one has χ_B(S,S)=1. On the finite vector space K₀(B)/2 the invertible K-action has finite order h. Consequently χ_B(S,K⁻ᵐS) is odd whenever h divides m. The object K⁻ᵐS belongs to D^{≥0}, because K⁻¹=RHom_B(DB,−) preserves cohomological lower bound zero. Hence a nonzero Euler pairing provides t≥0 with Hom(S,K⁻ᵐS[t])≠0. Taking r=−m and n=t+m gives nonzero Ext^{≥m}_{T(B)}(S,S) in an unbounded set of degrees. This proves the asserted failure of every finite restriction of every simple in the dual-number Freyd seed.

The same proof prevents any nonzero inflated module over the trivial extension of a finite-global-dimension algebra from being a self-orthogonal module. Indeed, if it had vanishing positive self-Ext, the r=0 summand implies ordinary B-self-orthogonality, so χ_B(U,U)=dim End_B(U)>0. Choose a prime not dividing this integer in the finite-order argument.

## The first positive return on deletion of one vertex

Let A be any split basic finite algebra. Write 1=e+f, f primitive, B=eAe, T=fAf, M=eAf, N=fAe. Let S be the one-dimensional simple at f. Write μ:N⊗_B M→T for multiplication, and set Q=T/NM. Then either Q≠k and Ext¹_A(S,S)≠0, or Q=k and Ext¹_A(S,S)=0. In fact rad Q/rad²Q is the f-loop space dual, as f(rad A)²f=(rad T)²+NM.

Assume Q=k. Choose a minimal projective B-resolution P_•→M and form the candidate projective A-resolution of S with Af in position 0 and Ae⊗_B P_{j−1} in position j≥1. Its first differential multiplies via M. Its e-component is exact. At f the degree-zero image is NM=rad T, so the augmentation is exact. At degree one its homology is ker μ; at degree j+1 (j≥1) the homology is Tor_j^B(N,M). Each such homology module is supported at f, hence is killed by AeA; because A/AeA=Q=k, it is a direct sum of S. The differentials are radical by minimality over B, e rad A e=rad B and the outgoing old-to-f arrows belonging to rad A.

Suppose the first nonzero homology occurs in position l≥1, with dimension c. Up to position l, the displayed projectives form the start of a minimal resolution (surjectivity onto the previous kernels and radical kernels of each cover; at position l the induced projective is still a cover, since a kernel is radical on its e-component by the original B-resolution and the f-component of every old induced projective lies in its radical). In Z=ker d_l the image L=im d_{l+1} is generated by e, and eZ=eL by exactness on e-components. Thus fL=fAe(eZ)⊂ f(rad A)Z. Conversely rad A acts trivially on Z/L. Therefore fZ/f(rad A)Z=fZ/fL≅H_l. The minimal resolution has its first subsequent Af in position l+1 with multiplicity c. If all homology vanishes the displayed minimal resolution never returns to f. In particular the first return is in degree 2, of dimension dim ker μ, if μ is not injective. If μ is injective, the first return degree is

    2 + inf{j≥1 : Ext^j_B(M,DN)≠0},

with the dimension of the first group unchanged and inf ∅=∞. This uses ordinary k-duality between Tor and Ext.

For symmetric A, DN≅M by restriction of the symmetrizing form; B is symmetric too. Moreover Dμ identifies with the right action Tᵒᵖ→End_B(M) under the nondegenerate form on T and tensor–Hom adjunction. Thus μ injective is the elementary endomorphism-surjectivity condition. If S is nonprojective and satisfies the first two conditions, M cannot be projective: otherwise the candidate resolution is a finite projective resolution of S, impossible over selfinjective A. In particular a self-orthogonal nonprojective simple at f entails a self-orthogonal nonprojective module M on the smaller symmetric B.

If A is selfinjective and the Nakayama permutation σ specified by D(e_i A)≅Ae_{σ(i)} moves f, then DN=eD(fA)≅B e_{σ(f)} is projective, and M=eAf≅D(e_{σ⁻¹(f)} B) is injective. Every other indecomposable projective of B is already injective and every other injective is projective by the same restriction argument. Thus for j>0, since B is basic, Ext^j_B(DB,B)=Ext^j_B(M,DN). When Q=k and μ is injective, the first return is exactly two after the first positive regular Ext of DB. If S is nonprojective and self-orthogonal, M is nonprojective by the same finite-resolution argument. This would therefore imply failure of the first Tachikawa conjecture over the smaller B. If σ fixes f, then DN=eD(fA)≅eAf=M even without symmetry. The complementary corner B is selfinjective, because the other projective and injective columns still match under σ. Thus a nonprojective self-orthogonal simple with a fixed Nakayama vertex gives a nonprojective self-orthogonal module on a smaller selfinjective algebra in full generality.

Related references on idempotent resolutions and their relation to Tachikawa II: Klapproth, A method for constructing minimal projective resolutions over idempotent subrings, arXiv:2111.03311. Chen–Xi, Tachikawa's second conjecture, derived recollements, and gendo-symmetric algebras, arXiv:2208.14712. The symmetric all-return-vanishing case and the stronger stable-brick descent were already proved in classical-conjecture-campaign claim 51, with evidence in threads/homological-implications/notes/2026-09-10-134410-symmetric-corner-descent-and-projective-free-components.md. The argument here counts the first return and treats both Nakayama cases directly.

## Ordinary regular target for a simple in any finite algebra

For arbitrary split basic finite A as above, suppose all positive self-Ext of S vanish. Then Q=k, μ is injective, all positive Tor vanish, and the old-induced complex augmented by Af is its exact minimal projective resolution. For n≥2 tensor–Hom adjunction identifies

    Ext_Aⁿ(S,A)=Ext_B^{n−1}(M,eA)=Ext_B^{n−1}(M,B⊕M)

as k-spaces (eA is a left B-module in the middle formula). Ext¹_A(S,A) is the cokernel of fA→Hom_B(M,eA), given by multiplication on M. Consequently any nonprojective simple ARC witness on A gives a nonprojective ARC witness on B with one fewer vertex. To see nonprojectivity, a projective M would yield a projective resolution of S of length one, and positive finite projective dimension gives nonzero Ext to the regular algebra in its highest degree by the minimal resolution. This applies regardless of selfinjectivity or the categorical origin of A.
