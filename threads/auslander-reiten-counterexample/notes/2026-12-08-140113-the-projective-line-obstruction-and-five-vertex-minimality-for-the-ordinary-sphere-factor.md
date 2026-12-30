# At least five vertices are needed for the ordinary sphere input

Date: 2026-12-08T14:01:13+09:00
Agent: OpenAI Codex, smaller finite sphere input assignment.
Status: proved/agent, without independent or owner check.

Let D be a split basic algebra over any field whose Gabriel quiver is acyclic. Fix a source p and a distinct sink q. Write Π for the simple projective at q. Suppose that ordinary modules X_i, for infinitely many i, satisfy the following conditions.

- The space (X_i)_p has dimension one.
- RHom_D(X_i,Π) is k concentrated in degree two.
- RHom_D(X_i,X_j) is k in degree zero for i=j and k in degree two for i≠j.

Then D has at least five vertices. The existence of the common factoring path u and of a successor are unnecessary for the lower bound. The [five-vertex middle-sum window](2026-12-08-140113-five-vertices-and-a-single-middle-direct-sum-realize-the-rooted-circle-factor.md) attains it with those additional properties. The statement concerns one finite ordinary factor with these specific marked Hom groups. It places no vertex lower bound on arbitrary ARC counterexamples.

## Reduction to square matrix pencils

Let x_i be the dimension vector of X_i. Infinitely many different vectors occur. Over a finite field this follows by counting representation matrices. Over an arbitrary field extend scalars to its algebraic closure. The base changed marks remain pairwise nonisomorphic because mixed Hom in degree zero vanishes. Each is rigid, hence its orbit is open in the variety of representations of its dimension vector. Indeed the ordinary derivation description of first extensions identifies the quotient of the space of first-order representation deformations by infinitesimal base changes with Ext¹. The stabilizer is the open group of units of the vector space End(X_i), so the orbit is smooth of its expected dimension. With Ext¹=0 the tangent space has exactly the orbit dimension, which implies the orbit is open in an irreducible component. A fixed dimension vector has only finitely many such orbits.

Order vertices topologically with p first and q last. Write E for the upper unitriangular Euler matrix in the simple basis, so χ(x,y)=xᵗEy. One has χ(x_i,x_j)=1 for all pairs and χ(x_i,e_q)=1. Every difference w=x_i−x_j therefore has w_p=χ(w,e_q)=0 and χ(w,w)=0. The last two equalities give χ(w,w)=w_IᵗE_Iw_I, where I consists of the internal vertices: the q-column contributes w_qχ(w,e_q)=0 and the p-column contributes zero. The restricted matrix is the Euler matrix of e_IDe_I. Every path with both ends in I stays in I, and the internal block of the inverse Cartan matrix is the inverse internal block. If w_I=0, then χ(w,e_q)=w_q, so w=0. Zero or one internal vertex is therefore impossible.

Suppose there are two internal vertices v,w. They have h≥0 parallel arrows v→w and no admissible relation internal to them. The form is x²−hxy+y². A nonzero integral isotropic pair gives h=2 and x=y: necessarily xy>0, and the rational root condition makes h²−4 a square. For h≥3 that number is strictly between consecutive squares. Thus H=e_IDe_I is the ordinary two-arrow Kronecker algebra. Write

    E = [[1, −b, d, r], [0,1,−2,f], [0,0,1,−g], [0,0,0,1]],
    c = g−f.

Every nonzero difference is a multiple of δ=(0,1,1,c). For x_i=(1,A,B,T), the equality χ(δ,x_i)=0 gives A=B=n. From χ(x_i,e_q)=1 one gets T=1−r+cn. Now χ(x_i,x_i)=1 gives (d−b)n+T=0. As the n vary unboundedly, r=1, c=b−d, and T=cn. In the sphere application T≥1 because the distinguished path acts injectively; the lower bound does not require it. The internal restrictions of the marks are therefore square pencils of unbounded size n.

## Two projections to the Kronecker category

Write j:per(H)→per(D) for induction along the internal projectives, so jZ=Z⊗ᴸ_H e_ID. It is fully faithful. Its right adjoint R is restriction to I, which sends perfects to perfects since H is hereditary. Its left adjoint L also preserves perfects. Indeed, using the Serre functors of these finite-global-dimension algebras, one can take L=S_H⁻¹ R S_D. Put

    Z_i=RX_i,    C_i=LX_i,    B_i=cone(jZ_i→X_i),    E_i=(LB_i)[−1].

The counit gives RB_i=0, so RHom_D(jZ,B_i)=0 for every Z and hence RHom_D(X_i,B_j)=RHom_D(B_i,B_j). Applying L to the counit triangle gives E_i→Z_i→C_i. Applying RHom_D(X_i,−) to the triangle with index j gives

    RHom_H(C_i,Z_j) → RHom_D(X_i,X_j) → RHom_D(B_i,B_j).

The dimensions of the total cohomology of its outer terms are uniformly bounded. For the last term, consider the exact endofunctor B=cone(jR→id), using the standard derived enhancement. It kills the two internal projectives. A minimal projective resolution of X_i has precisely one copy of P_p, in degree zero, since the simple at p is injective and (X_i)_p is a line. It has precisely one copy of P_q, in degree −2, by the given RHom to Π. These counts use the vanishing of the differentials from a minimal resolution into a vertex simple. The other summands are internal. Thus the stupid filtration makes B_i an extension of the two fixed terms BP_p and (BP_q)[2]. All RHom(B_i,B_j) have uniformly bounded total dimension by the long exact sequence in each variable. The middle term in the displayed triangle has total dimension one. Consequently

    dim H* RHom_H(C_i,Z_j) ≤ K for all i,j.                          (1)

Also [E_i] is independent of i and dim H* RHom_H(G,E_i) is uniformly bounded for every fixed perfect G: apply L[−1] to the same two-term filtration. Exactness and these bounds hold over any field.

## Why the projective line rules out unbounded square pencils

The Kronecker derived equivalence identifies the pencil Z_i=(A_i,A_i′) with the two-term complex O(−1)^n→O^n on the projective line, having matrix sA_i+tA_i′. It is equivalently the functor obtained from the exceptional pair O(−1),O and the two independent linear forms. On the two simple pencils it has values O(−1)[1] and O, whose graded Hom are exactly those between the source and target simples; their generated categories are both the full bounded categories. The class of Z_i has rank zero and degree n. See Beilinson, *Coherent sheaves on P^n and problems of linear algebra*, the unnumbered theorem in §4, in the prepared text `references/derived/text/beilinson-coherent-sheaves-projective-space-1978.txt`, lines 95–106 and 126–135. [Beilinson](https://doi.org/10.1007/BF01681436)

Every bounded complex on the projective line splits into its shifted cohomology sheaves by heredity. A coherent sheaf is the direct sum of its torsion and a vector bundle, since H¹ of a finite-support sheaf vanishes. Every vector bundle splits as a sum of line bundles over the given field. In particular Z_i is the sum of an ordinary torsion sheaf, line bundles O(b) with b≥0 in degree zero (the vector bundle quotient of a globally generated sheaf), and line bundles O(a)[1] with a≤−1 (the vector bundle kernel embedded in O(−1)^n). The numbers of the two kinds of line summands are equal. For the splitting theorem over every field see Vakil, *The Rising Sea*, the splitting theorem for the projective line, printed page 515 of the July 27, 2024 version. [Vakil](https://math.stanford.edu/~vakil/216blog/FOAGjul2724public.pdf#page=515)

If some C_i has a line summand O(a)[d], inequality (1) bounds the total k-length of the torsion of every Z_j. It also bounds the degrees of all their line summands, since dim Hom*(O(a),O(b))=|b−a+1| for all b. Exactly one degree b=a−1 has zero contribution. Thus either every nonnegative-degree line contributes at least one or every negative-degree line does. Since their numbers are equal in each square pencil, both numbers are bounded. The displayed decomposition then bounds deg Z_j=n_j. This rules out the first case.

It remains to consider C_i all pure torsion, allowing shifts and zero. If some Z_j contains a line, (1) bounds the sum of the lengths of all the cohomology sheaves of each C_i. Indeed for a torsion sheaf T, dim Ext¹(T,O(b))=length_k T, by Serre duality or the cyclic resolution in the local discrete valuation ring. The fixed value of [E_i] and [Z_i]=[E_i]+[C_i] then bound n_i again. We are left with both C_i and Z_i pure torsion. All E_i too have torsion cohomology by restriction to the generic point. Their total lengths are bounded by a constant M≥1, by applying the bound from the preceding section to G=O; a torsion complex has total global-cohomology dimension equal to the sum of its cohomology lengths.

At fixed i let F_i be the finite set of closed points supporting E_i. At points outside F_i the torsion objects C_i and Z_i coincide, by the triangle. Their summands there already contribute at least their total length to RHom(C_i,Z_i), since any finite module over a discrete valuation ring splits into cyclics and each cyclic has endomorphism dimension equal to its k-length. For the part of Z_i supported on F_i let r_i be its number of indecomposable cyclic summands. Between two cyclics of lengths a,b at a closed point of residue degree d, ordinary Hom and Ext¹ both have dimension d·min(a,b). Consequently

    dim End(Z_i) ≥ r_i²/M,
    dim H* RHom(E_i,Z_i) ≤ 2M r_i.

For the first inequality sum the squares of the counts at the at most M points in F_i. For the second, each cyclic summand of Z_i receives at most twice the total length of E_i, after summation over all its cohomological degrees; outside F_i there are no maps. Applying RHom(−,Z_i) to E_i→Z_i→C_i and using (1) yields r_i²/M ≤ K+2Mr_i. The counts r_i are bounded independently of i. Finally the same exact triangle gives n_i=length_k Z_i≤dim End(Z_i)≤K+2Mr_i, so n_i is bounded in the last case as well. This contradiction proves the theorem.

This obstruction uses a property specific to square pencils: every growing positive-degree bundle contribution comes with the same number of negative-degree bundle summands, with the torsion measured separately. In the five-vertex construction the internal category has three vertices, and the two adjoint projections have genuinely more room.

## The obstruction for a Dynkin or Euclidean internal category

Let D be a split acyclic finite-dimensional algebra and p,q its distinguished source and sink. Write H=eDe for the full corner on all vertices other than p,q. If the infinite ordinary marked family in the [five-vertex lower bound](#reduction-to-square-matrix-pencils) exists, then after extending the ground field to its algebraic closure, H cannot be derived equivalent to a product of path algebras of Dynkin and Euclidean quivers. This applies also to any number of internal vertices and needs no chosen boundary path or successor. In the hypothesis on the family one can in fact replace its exact mixed Hom pattern by a uniform bound for all total RHom dimensions, provided the dimension vectors are known to be unbounded and the multiplicities of the p- and q-projectives in the minimal resolutions stay uniformly bounded. Here bounded multiplicities means the sum over all degrees is bounded. The original marked-family hypotheses supply these conditions by rigidity and the two endpoint tests.

## A finiteness principle for the two internal projections

Use the internal induction j and its left and right adjoints L,R as in the four-vertex proof. The finite-global-dimension conditions hold for every corner on a convex interval of an acyclic bound quiver, since its simple projective resolutions strictly advance in the vertex order. Put Z_i=RX_i, C_i=LX_i, B_i=cone(jZ_i→X_i), E_i=LB_i[−1]. Write h(U,V) for the dimension of the total cohomology of RHom(U,V). Then

    E_i → Z_i → C_i                       is a distinguished triangle,
    h(C_i,Z_j) ≤ K                        for all i,j,
    h(E_i,Y)+h(Y,E_i) ≤ K_Y               for each fixed Y and all i,
    the set of classes [E_i] is bounded.

The proof uses the filtration of B_i by boundedly many shifted copies of the two fixed complexes BP_p,BP_q. Shifts do not affect h or absolute sizes of class coefficients. All four statements pass to derived equivalences and to direct factors. We will prove that [Z_i] stays bounded whenever these four conditions hold in a derived category of Dynkin or Euclidean type. For an ordinary Z_i over the given H, boundedness of its Grothendieck class is boundedness of its dimension vector. The q-dimension of X_i then stays bounded as well. For general bounded endpoint multiplicities this follows by applying the Euler column at q: χ([X_i],e_q) is bounded, x_p is bounded by the source endpoint condition, and its coefficient on x_q is one.

We may extend scalars to an algebraic closure in the marked-family application. Every upper bound and every dimension vector survives scalar extension by finite projective resolutions. In the abstract finiteness principle below we now work over an algebraically closed field. For every fixed indecomposable Y the total multiplicity of all shifts of Y among the summands of Z_i is bounded in i. Indeed, unbounded multiplicity would force h(C_j,Y)=0 for every j by the mixed bound. The triangle then gives h(Z_i,Y)≤h(E_i,Y), uniformly bounded, contrary to the many identity maps. The same argument with the arguments exchanged bounds the total multiplicity of all shifts of Y in C_i: otherwise h(Y,Z_j)=0 for all j and h(Y,C_i)≤h(Y,E_i). This proves the finiteness principle in Dynkin type, where there are only finitely many indecomposables up to shift.

## Euclidean quivers

Let δ be the positive null root of a connected Euclidean quiver. Every indecomposable of its derived category is a shift of a transjective module (preprojective or preinjective) or of a regular module. The former have nonzero Euler pairing with δ in either order. Their dimension vectors lie in finitely many sets of the form a+ℕ cδ with c>0, with only finitely many transjectives of each dimension. A regular indecomposable is uniserial within its tube. The regular simples of each tube have dimension vectors summing to δ. There are finitely many tubes of rank greater than one, and a rank-one tube has all indecomposable vectors mδ. These facts are the Euclidean classification. For the trichotomy see Ringel, *Tame algebras and integral quadratic forms*, §3.6(5), prepared text `references/derived/text/ringel-tame-hereditary-3-6.ocr.txt`, lines 909–939. The Coxeter power is translation by defect times the null root, as also recorded in Dlab–Ringel, *Indecomposable representations of graphs and algebras*, §3, prepared text `references/derived/text/dlab-ringel-affine-reduction.txt`, lines 16–39. Crawley-Boevey proves the regular uniserial classification in §8, Lemma 2 and the following theorem, and counts the tubular simple vectors in §9: see pp. 29–35. [Crawley-Boevey, *Lectures on Representations of Quivers*](https://www.math.uni-bielefeld.de/~wcrawley/quivlecs.pdf#page=30)

Suppose a C_i contains a transjective summand T. Then h(T,Z_j)≤K. For a transjective indecomposable summand U of Z_j, |χ(T,U)|≤K bounds its dimension vector by the finite arithmetic progressions and nonzero defect. There are only finitely many possible such U up to shift, and their multiplicities have already been bounded. On the finitely many exceptional tubes an indecomposable's class likewise has the form a+mδ with a in a finite set (remove whole turns of its regular composition series). The same calculation bounds its quasi-length, giving finitely many possible types and the same bounded-multiplicity conclusion. Every summand from a homogeneous tube has class mδ and contributes at least m|χ(T,δ)| to total Hom from T. Hence the sum of these m is bounded too. Thus [Z_j] stays bounded. If some Z_j instead has a transjective summand, apply the same argument in the opposite direction to bound the classes of all C_i, and use [Z_i]=[E_i]+[C_i]. Thus a remaining counterexample must have both families regular up to shifts.

The regular category is exact abelian and closed under extensions, by Dlab–Ringel, Proposition 3.2 in the cited source, lines 42–51. Its bounded derived category splits as the direct sum over the tubes and is closed under cones inside the ambient hereditary category. Therefore all E_i are regular up to shifts. Their total quasi-lengths are bounded by a constant M≥1. Indeed the h-bound from the fixed sum of all projectives bounds the sum of vector-space dimensions of all the cohomology modules; quasi-length never exceeds that sum. Write b for the maximum rank of a tube. At fixed i let r count all indecomposable regular summands of Z_i in the tubes occurring in E_i, counting multiplicities and all shifts. There are at most M such tubes and at most bM possible regular tops in them. If two uniserials in a common tube have the same regular top, the longer one has the shorter one as a quotient. Counting at least one map for every unordered pair of summands with the same top gives

    r²/(2bM) ≤ h(Z_i,Z_i).

For any uniserial with quasi-length ℓ the Hom into a fixed indecomposable target has dimension at most ℓ. This follows by filtering the source by regular simples, each mapping to a target's one-dimensional regular socle. The Ext¹ bound by ℓ follows by Auslander–Reiten duality and filtering τ of the source by its simples in the target variable, each receiving dimension at most one from a fixed indecomposable. Different tubes are completely orthogonal. It follows that

    h(Z_i,Z_i) ≤ h(C_i,Z_i)+h(E_i,Z_i) ≤ K+2Mr.

Thus r and h(Z_i,Z_i) are bounded. Finally each regular indecomposable of quasi-length ℓ has at least ceil(ℓ/b) independent endomorphisms: its simple regular top recurs every full turn, and projecting onto the corresponding quotient and including the isomorphic radical submodule gives maps with distinct images. Since the maps have different image lengths in a uniserial module, they are linearly independent (quotient by the next shorter image). Thus the sum of all quasi-lengths in Z_i, including those in tubes absent from E_i, is bounded by b·h(Z_i,Z_i). Only finitely many dimension vectors of regular simples occur, since the homogeneous ones all have vector δ. This bounds [Z_i] and completes the proof.

The theorem singles out the representation theory of the *internal* corner. A complicated relation at an external scalar vertex or increasing the number of arrows into the distinguished projective cannot compensate for an internal derived category of Dynkin or Euclidean type.
