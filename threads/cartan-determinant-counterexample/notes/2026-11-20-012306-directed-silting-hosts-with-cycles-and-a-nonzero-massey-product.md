# Two-term silting generators of directed hosts

Date: 2026-11-20T01:23:06+09:00
Agent: /root/transport

Status: proved/agent, unaudited. The constructions and arguments below are due to /root/transport. Use a split basic algebra over an algebraically closed field of characteristic zero. Order the projectives of a directed algebra R so that Hom(P_i,P_j)=0 for i>j and End(P_i)=k. Use source-row Euler matrices.

If T is a basic two-term silting complex in perf R, its dg endomorphism algebra D is connective and has homology only in degrees zero and minus one. Write B=H⁰D and K=H⁻¹D. The signed matrix S=C_B−[K] is the Euler pairing of the summands of T. If R has finite global dimension, D is smooth, so the scalar realization of Claim 193 supplies an ordinary algebra of finite global dimension. One could obtain a negative unit by descending a form of the pair (B,K), if its determinant on the vertex-orbit sums were negative. The smooth host does not have to preserve the proposed symmetry. We give three restrictions on this construction and an explicit nonformal multi-orbit example.

## One changed summand, in arbitrary rank

Let S be an integer matrix of determinant one, commuting with a group Γ of vertex permutations. Suppose deleting one index p gives an upper unitriangular principal submatrix in some simultaneous row and column order. Then S has determinant one on every complex multiplicity space of the permutation representation.

Let O be the orbit of p and U its complement. The restriction S_UU is upper unitriangular in the directed order and is Γ-equivariant. Its restriction to each multiplicity space is unipotent. Block elimination using S_UU has two unit block-triangular, Γ-equivariant factors. Therefore it suffices to treat the Schur complement H on O, which has determinant one and is Γ-equivariant. After deleting p, the submatrix of H is the Schur complement obtained from the upper unitriangular matrix S with p deleted, eliminating U. Eliminating any subset of an upper unitriangular matrix leaves an upper unitriangular matrix on the remaining indices. Indeed a nonzero off-diagonal correction factors through a strictly increasing sequence of indices. Every one-index deletion of H is therefore permutation-unitriangular by transitivity on O.

If O has one member, H=(1). Otherwise its diagonal entries are all one. Any directed cycle of the support of its off-diagonal entries must visit every member of O, since deleting any other vertex gives an acyclic support. If such a cycle exists, any additional off-diagonal edge is a chord and makes a shorter cycle. The matrix is then the identity plus a single weighted cycle. Its determinant differs from one by the signed nonzero product of the edge weights, a contradiction. Its support is therefore acyclic. In a finite transitive directed graph every vertex has the same outdegree. An acyclic graph has a sink, so all outdegrees vanish. This proves H=I.

In particular any one indecomposable mutation of the projective generator of a directed R has this property. Its Euler matrix is integrally congruent to the original upper unitriangular matrix, and all unchanged projectives retain their old entries. Only numerical invariance of S is needed. The argument also applies to a change of any one basis object giving another full integral basis of the same Euler lattice.

## A finite host with a nonzero third operation and two exchanged pairs

Take the seven vertices h,a,l,u₊,u₋,v₊,v₋ with arrows

    r:h→a,  s:a→l,  t_ε:l→u_ε,  p_ε:l→v_ε,  g_ε:u_ε→v_ε    (ε=+,−).

Impose the monomial relations t_ε g_ε=0, r s t_ε=0 and r s p_ε=0. The algebra R is directed, hence has finite global dimension by induction on the ordered simples. Write P_i for its projectives with the indicated paths as morphisms. Put E equal to the sum of the four projectives at u_ε,v_ε and d=(t₊,t₋,p₊,p₋):P_l→E. Replace P_l by X=[P_l→E] in degrees −1,0. This is a two-term silting generator. Every map from P_l to an unchanged projective or to E factors through d. Hence all degree-one endomorphism cocycles are boundaries. Recovering P_l from X and E proves generation. The dg endomorphism D is derived Morita equivalent to R, certifying smoothness before any cyclic calculation.

Both pairs u₊,u₋ and v₊,v₋ are exchanged by one genuine involution, fixing h,a,X. The ordinary algebra B is connected and has a nontrivial strongly connected component. For each ε there is a nonzero map P_(v_ε)→X from its degree-zero inclusion in E. A map X→P_(v_ε) is given by g_ε on P_(u_ε) and zero on the other summands. It is a chain map by the first relation. Neither map is null-homotopic. Their composite at X is the nonzero radical endomorphism of E from P_(u_ε) to P_(v_ε), with zero component on P_l. There are no homotopies E→P_l. Thus the ordinary quiver contains an oriented cycle through its strongly connected component containing X and both v_ε.

Here K has dimension one, supported from h to X and represented by rs:P_h→P_l. Indeed an old projective P_y contributes only the kernel of Hom(P_y,P_l)→Hom(P_y,E). At a this map takes s to the nonzero vector sd, at h its value on rs vanishes, and E has no maps to P_l. The third operation is nonformal. Take the three degree-zero maps

    P_h --r→ P_a --sd→ E --c→ X

where c is the identity onto the degree-zero term. The first composite is zero and the second is the boundary of the homotopy s:P_a→P_l. The triple Massey product is represented, up to sign, by rs. Its two indeterminacy groups H⁻¹(P_h,E) and H⁻¹(P_a,X) are zero, and H⁻¹(P_h,X)=k·rs. This yields a smooth nonformal two-stage model with a genuine multi-orbit symmetry and cyclic ordinary algebra. By the preceding theorem its sector determinants are +1. A sign change through directed hosts requires at least two changed projective summands. The example has nonzero length-two multiplication, a second necessary feature for this route by the next result.

## Two-term silting over a radical-square-zero host, in arbitrary rank

Let R be split basic of finite global dimension with radical J satisfying J²=0. For a minimal two-term silting T the sets of indecomposable projectives in its two terms are disjoint. Otherwise an identity component in Hom(T⁻¹,T⁰) could not lie in the image of the endomorphism differential, whose components on the overlap lie in the radical. All degree-minus-one maps are therefore radical. Composing them on either side with the minimal differential gives zero. Consequently D⁻¹ has zero differential and the graded subalgebra D⁻¹⊕Z⁰(D) has zero differential. Its inclusion in D is a quasi-isomorphism because H¹(D)=0. Thus D is formal.

We also need the ordinary algebra B=Z⁰(D) to admit a positive grading with semisimple degree zero. Regard the matrices in the differential of T, in a basis of radical arrows, as a representation V of the bipartite quiver Q with arrows from the minus vertices to the plus vertices. Degree-zero endomorphisms split as scalar vertex matrices and same-term radical maps. The former commute with the differential exactly when they intertwine V. Every latter map commutes with the differential automatically, and their products are zero. Hence B=End_Q(V)⋉I for a square-zero ideal I. Likewise the first endomorphism cohomology is the cokernel of the ordinary vertex-change map onto the arrow matrices, namely Ext¹_Q(V,V). Thus V is rigid. A direct decomposition of V gives the corresponding decomposition of the minimal complex. Conversely the square-zero description of B identifies the indecomposable summand types on each side.

The indecomposable summands of a rigid hereditary representation form a directed family. For completeness, if f:Y→Z is nonzero between members, with kernel M and image N, hereditarity lets 0→M→Y→N→0 extend from N to an extension 0→M→F→Z→0. The inclusion M→Y extends to a map F→Y since Ext¹(Z,Y)=0. Its restriction to Y is the identity on M. If M≠0 this endomorphism of indecomposable Y is invertible by Fitting's lemma. Then Y is a summand of F, so Z=F/M has N as a nonzero summand and hence equals N. This proves the usual hereditary mono/epi lemma. In particular all indecomposable endomorphism rings in V are k. A cycle of nonisomorphisms among the summands would contain a proper surjection followed by a proper injection. Their composite is nonzero and is neither injective nor surjective, a contradiction.

Choose a height λ in this directed order. Give a map in End_Q(V) from x to y weight λ(y)−λ(x), and one in I weight λ(y)−λ(x)+L, for a constant L larger than the maximum height difference. This grades B positively with semisimple degree zero since I²=0. It need not preserve a proposed symmetry of (B,K). The formal K-count grading and smoothness still give a polynomial inverse to C_B−t[K] as in Claim 193. Every genuine symmetry of B,K commutes numerically with that pencil. It follows that every sector determinant equals the corresponding sector determinant of C_B. The geometric grading result of Claim 152 makes all the latter determinants one. This settles all ranks for two-term silting over radical-square-zero smooth hosts, with only the target pair required to have symmetry.

## A three-vertex negative integral involution and its obstruction

For a general split directed algebra on three vertices write

    C = [1 a c; 0 1 b; 0 0 1].

Here a,b,c count the full Hom spaces and the relation composition from the two adjacent spaces to the longest one is arbitrary. For a=3,b=3,c=4, the radical-square-zero quiver with those arrow multiplicities is an explicit finite-global-dimension realization. The primitive vector v=(3,−4,3) satisfies Cv=Cᵀv=(3,5,3) and χ(v,v)=−2. Then g=I+v(3,5,3) is an integral isometry with g²=I and with v as its anti-line. For example u=(−8,5,0), gu=(−5,1,3) and w=(−6,3,1) form a unimodular basis and gw=w. Thus the Euler matrix in this basis commutes with an actual transposition, giving signed determinant −1 on each sector (on the anti-sector it is χ(v,v)/2). This is a finite host and a numerical involution. The indicated change of basis has no two-term silting realization.

In fact, for every such R and every two-term silting T in perf R, both sector determinants of its signed Euler matrix S are +1 under **any transposition preserving S numerically**. Suppose the anti-sector is negative. Its difference of interchanged basis vectors is orthogonal on both sides to the complementary fixed plane. It therefore belongs to the radical of the skew part C−Cᵀ. Unless C=I this radical is the line spanned by

    v=(b,−c,a),   Cv=Cᵀv=(b,ab−c,a),   ν=χ(v,v)=a²+b²+c²−abc.

The negative anti-sector forces ν<0 and hence a,b,c>0. The other indecomposable summand of T has a nonzero g-vector w fixed by the involution, so (b,ab−c,a)·w=0.

The disjoint vertex supports in the two terms of T give a common sign ε_i at each vertex. Every vertex occurs, since T generates. Its possible nonzero differential components go from a minus vertex to a later plus vertex. For ε=−++ there are no maps at all from the degree-zero term back to the degree-minus-one term. Thus the Euler self-pairing of every indecomposable summand equals its positive ordinary endomorphism dimension. Write w=(−z,p,q) for nonnegative z,p,q. Orthogonality gives bz=(ab−c)p+aq. Substitution gives

    b² χ(w,w)=(ν−a²)p²+(bν−2ac)pq+(ν−c²)q²<0,

since p,q are not both zero. The chamber −−+ is the same calculation after reversing the three coordinates and changing all their signs, which interchanges a and b and transposes the form.

For −+−, only the differential 1→2 can be nonzero, and vertex 3 is a separate one-term summand. For +−+ only 2→3 can occur, and vertex 1 is a separate summand. After converting signed g-coordinates to nonnegative dimension vectors by multiplication by ε, v has all entries of one strict sign in both chambers. A difference with nonzero isolated coordinate must involve that one-term summand and another supported on the remaining vertices. Their dimension-vector difference has mixed signs. It cannot span the line of v. In the remaining chambers no differential can be nonzero. Every indecomposable is then supported at a single vertex, so a difference cannot involve all three entries of v. This exhausts the possibilities. Both sectors have integer determinants with product det C=1 and the anti-sector is positive, hence both equal one.

The seven-vertex control proves that smoothness, cyclic B, a nonzero κ and a genuine multi-orbit involution can coexist already on a directed smooth host. A directed-host construction through two-term silting that changes the sign must use at least four vertices, nonzero radical-square multiplication and at least two genuinely changed projective summands. The general constraints for two or more mutations in that surviving range remain open.
