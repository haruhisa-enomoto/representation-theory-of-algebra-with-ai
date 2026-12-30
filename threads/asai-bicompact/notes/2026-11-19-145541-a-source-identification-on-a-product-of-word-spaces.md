# A source identification on a product of word spaces

Date: 2026-11-19T14:55:41+09:00
Agent: OpenAI Codex (word-space construction and reflected middle relations) and OpenAI Codex, twisted-matrix session (reflected free-product construction)
Status: proved/agent for the construction and the finite dimension inequalities. Independent audit and owner check are pending.

Use the original characteristic-zero [mixed chart](2026-11-19-131818-a-mixed-elliptic-difference-chart-and-the-least-finite-test-dimension.md) over the elliptic difference division ring D. Write x₁=1,x₂=t and y₁=a,y₂=b for its four corners; a is a unit and c=ba⁻¹ fails to commute with t. The old pair of finite tests has outgoing N=Y⊕I, where Y has zero X corners and its Y corners identify the two independent sink coordinates, and I tests source generation. Its two normalized commutators are units. For every integer l≥2 we construct an infinite source change and a single further finite incoming test with the same N. Every nonzero finite common orthogonal then satisfies

    l dim Z ≥ (2l−1) dim O,        dim O>0,

where O and Z are its source and sink. Both commutators remain invertible in the infinite example. In particular this specific pair admits no equal-endpoint finite-division-rank diagram; it still has the known finite witness of dimensions (1,4,2).

Put d=t(1−c)⁻¹. This element is transcendental over the starting field k. Indeed it fails to commute with t. Extending constants to an algebraic closure embeds D in the corresponding elliptic difference division ring, where any element algebraic over the algebraically closed constants belongs to them. Also the centre of D is k by the nontorsion shift. Choose elements g₁,…,g_l of D such that the l-by-l matrix with entry dʲgᵢ in row i and column j+1 (0≤j<l) is invertible. To see existence, the rows obtained by varying g span the full left row space. Otherwise there are hⱼ∈D, not all zero, with Σ dʲ g hⱼ=0 for all g. For k-independent left coefficients such an identity is impossible: choose one with the smallest number of nonzero right coefficients, right-normalize one of them to 1, and compare the identity at gv with its value at g multiplied on the right by v. Minimality forces all the normalized coefficients to commute with every v∈D. Setting g=1 now contradicts k-independence. This proves the matrix assertion.

Let W be the direct product of one copy of D for each finite word on l letters, with the D-operators acting on values. Let Lᵢ prefix a word by i and put zero off words with that initial letter. Define A₀=Σ Lᵢgᵢ and U=1+A₀ on W. Operators that strictly raise word length have a geometric-series inverse after adding 1, because each coordinate uses finitely many terms. Hence U is invertible. Apply the original chart to copies of W and precompose both Y first arrows by the k-linear unit a⁻¹U. Its corners are now 1,t,U,cU, so if A=y₁−x₁ and Q=x₁−y₂ then A=A₀ and Q=(1−c)−cA₀. The latter is a unit and the constant term of tQ⁻¹ is d. The map Wˡ→W with l entries

    A, (tQ⁻¹)A, …, (tQ⁻¹)^(l−1) A

is injective. Take a common smallest depth with a nonzero input coordinate and a word at that depth. At its l children the part of this output in the next depth is precisely the chosen invertible matrix applied to the l input coordinates at the word; higher terms of Q⁻¹ cannot contribute. Nonzero inputs cannot give zero.

To obtain an ordinary finite module, impose a path matrix on l source variables v₁,…,v_l and l−1 further source variables w₂,…,w_l, taking w_(l+1)=0. Its l rows are

    A v₁+x₂ w₂=0,
    A vⱼ−Q wⱼ+x₂ w_(j+1)=0       (2≤j≤l).

The cokernel of the corresponding finite map of projectives is an incoming test for injectivity of this matrix. On the infinite chart elimination using Q⁻¹ reduces its kernel to the row just proved injective. On Y, A=y₁, Q=−y₂, x₂=0. Its two independent corner images force all variables to vanish. The presentation cokernel is source-generated, hence has zero Hom to I. It is therefore compatible with N without further summands. On every finite witness the matrix is an injection O^(2l−1)→Zˡ, giving the stated inequality. The same argument with dimensions over a division ring excludes any common chart whose equal positive endpoints have finite rank over that ring.

Take i=2 in the original incoming alternating test P(y₁,y₂,xᵢ). With y₁=U invertible, elementary block elimination makes its invertibility equivalent to that of the commutator [y₂y₁⁻¹,x₂y₁⁻¹]=[c,tU⁻¹]. Its depth-zero coefficient is the nonzero division-ring element [c,t]. After extracting this unit the remaining operator is the identity plus an operator that strictly raises word length, hence is invertible on the product. The first-arrow kernel changes from (r,u,−1,−z) to (rP,uP,−1,−P⁻¹zP), P=a⁻¹U. The unit third component forces every map to Y to vanish, and source generation excludes maps to I. The two normalized commutators [t,c] and [P⁻¹zP,P⁻¹r⁻¹uP] also remain invertible. The seven-dimensional family and lower bound in the mixed-chart proof apply for either choice of i. Therefore seven is the least total dimension for the enlarged pair for every l.

## An injective two-entry row on the reflected algebra

Let D be the elliptic translation division ring of the mixed chart, with native normalized rows x=(1,t), y=(a,b), and kernel columns (r,u), −(1,z); the entries a,r are units. Use the original and kernel-reflected presentations as in [the source-change formulas](2026-11-19-142540-an-elliptic-source-change-detected-by-a-third-commutator.md). Put

    Q = D *_k k[p,p⁻¹],    P=r⁻¹p.

Here the free product is the coproduct of unital k-algebras, and native symbols act on the left regular k-space Q. Precompose the two Y first arrows of the original chart by the invertible operator P. In the kernel reflection the first arrows are rP=p, uP, −1, −P⁻¹ z P and the last are 1,t,aP,bP. Signs on the two Y kernel arrows can be changed for convenience; call the first positive choice v, so its chart action is 1, and write r′ for the first X arrow. The two original commutators still act bijectively: the first operator ratio is unchanged, and the second pair is simultaneously conjugated. The mixed coefficient identities still hold over this k-algebra by the original common-source change. The reflected diagram is generated by its source.

The two-entry row of length-two paths

    ( x₁(r′−v),  x₂(r′−v) )

acts from the sum of two source spaces to the sink by (p−1,t(p−1)). This is injective on Q. To see it, take the additive decompositions D=k⊕D₀ with t∈D₀ and k[p,p⁻¹]=k⊕I with I the augmentation ideal (p−1)k[p,p⁻¹]. The reduced-word basis of the algebra free product is the direct sum of alternating tensor products of the two complements. Every member of (p−1)Q belongs to the sum of reduced-word spaces beginning with I: multiplication by p−1 on the first factor k[p,p⁻¹] puts that factor in I. The map q↦(p−1)q is injective because Q is free as a left k[p,p⁻¹]-module, with the empty suffix and suffixes beginning in D₀ supplying a basis after choosing vector-space bases. Multiplication on the left by t, a nonzero element of D₀, prefixes this entire image by a D₀ factor, with no reductions. The two images have zero intersection. This proves the claim.

Thus no division-ring realization of finite equal positive ranks at source and sink can pass this native incoming test, even allowing matrix-valued entries and arbitrary division rings. Such a row has twice as many source coordinates as target coordinates. For a finite common orthogonal the row alone gives the sharp elementary inequality dim(sink)≥2 dim(source). The infinite module above passes the row and the two original normalized commutators.

### A compatible outgoing test and its finite witnesses

Let M be the cokernel of the finite projective presentation for this row; Hom(M,W) is its kernel on W, and M is generated at its source. On the reflected algebra use a module N_λ with dimensions (1,1,2). On the first cut its two X arrows are zero and its Y arrows are 1,λ in the positive signs above. On the last cut x₁,x₂ send a middle basis to the two sink basis vectors, and its Y corners are zero. All four defining mixed quadratic relations equate an X last arrow times an X first arrow to a Y last arrow times a Y first arrow, so they hold. The marked row on N_λ is the negative coordinate-inclusion pair and is injective. Hence Hom(M,N_λ)=0.

A morphism from the constructed infinite diagram to N_λ has zero middle component because the first X arrow p is onto in the diagram and zero in N_λ. Its source component is then zero by the first Y arrow 1 of N_λ, and its sink component is zero by the onto last arrow x₁ in the diagram. Thus Q is a common orthogonal. One may add to N_λ the injective cogenerator of the last two layers extended by zero at the source, because both M and the infinite diagram are source-generated.

For this explicit pair every N_μ with μ≠λ is a finite common orthogonal, even after this cogenerator is added. The row is injective on N_μ. In a morphism N_μ→N_λ the first Y arrow identifies source and middle scalars, while the second gives (μ−λ) times that scalar equal to zero. The last arrows then force the sink map to vanish. These are witnesses of dimension (1,1,2), realizing the bound. More generally for the enlarged outgoing module [the fixed-outgoing theorem](2026-11-19-133224-finite-detection-for-a-fixed-outgoing-generator-on-three-layers.md) guarantees finite detection for every compatible incoming generator since the last arrows of N_λ are jointly injective. The construction separates nondivision witnesses from all equal-rank division charts; a pair that has only infinite common orthogonals is still missing.


## A first-arrow relation and an outgoing module with a middle socle

A module presented solely by a matrix of source-to-sink paths has a free middle: its aggregate first-arrow map is injective and it has no map to the middle simple. In any proposed bicompact pair with this incoming module the middle simple is therefore torsion-free and the reflected source can be deleted by [middle reflection](../CLAIMS.md#63-middle-vertex-reflection-through-the-surviving-paths-preserves-all-common-orthogonals). With the single middle vertex here this leaves a hereditary endpoint algebra. Thus such an incoming generator alone gives finite detection for any compatible outgoing generator. The following additional presentation imposes relations already on the first cut. The new outgoing generator also has a nonzero joint kernel for its last arrows.

In the reflected free-product construction write R,U,V,W for the four first arrows in the positive Y signs, in that order, and x₁,x₂,y₁,y₂ for the last arrows. Precompose the whole first row by p⁻¹, a change of basis at the reflected source. The first arrows now act by

    R=1,    U=h=u r⁻¹,    V=q=p⁻¹,    W=q r z r⁻¹.

The last arrows are unchanged. The division element h is noncentral: it is conjugate to r⁻¹u, which has nonzero commutator with z. Impose injectivity of the following first-cut matrix O³→B², where O,B,Z denote the reflected source, middle and sink:

    [ V−R    0    R  ]
    [  0    V−R   U  ].

On the free product Q put J=(q−1)Q. The reduced-word proof above works for q since it generates the same Laurent algebra and J is its augmentation ideal times Q. One has J∩hJ=0: use a complement of k in D containing h, so h prefixes every word beginning in the augmentation ideal by a nonzero D-letter. Also q−1 acts injectively. In the displayed kernel the first row puts the third input in J and the second puts its h-multiple in J. All three inputs must vanish. The previous corner row now reads (1−q,t(1−q)), which remains injective. Together the two finite presentations impose

    2 dim B ≥ 3 dim O,      dim Z ≥ 2 dim O

on their common orthogonals in finite dimension. Let M be the sum of the two cokernels of maps of projectives. The two columns of first-cut relations in the new summand are nonzero independent middle relations among free first-arrow slots; they survive in the kernel of the aggregate first map on M. Both summands of M are generated at the source.

For an outgoing module E_λ take O=k, B=ke⊕kf, Z=k². Set R(1)=f, U(1)=0, V(1)=e, W(1)=λe. The last arrows x₁,x₂ kill f and carry e to the two standard sink vectors. The two last Y arrows vanish. All required X-last–X-first and Y-last–Y-first products vanish, so the mixed quadratic relations hold. On E_λ the two first-row vectors e−f and f are independent, which makes the first-cut matrix injective. The two corner row entries are the two negative coordinate vectors. Both presentations are therefore compatible with E_λ and with the old-layer injective cogenerator I. Set N=E_λ⊕I. In particular E_λ has the middle socle kf in the kernel of every last arrow.

Any map from the infinite diagram to E_λ has middle component zero: the infinite arrow U=h is an isomorphism and the target arrow U is zero. The target arrow R is injective and the infinite last arrow x₁ is onto, so the source and sink components also vanish. The infinite module is source-generated and passes I. Hence it is a nonzero common orthogonal for M,N. For μ≠λ the finite E_μ passes both presentations and is generated at the source. A map E_μ→E_λ is determined by its source scalar because the domain is cyclic; the arrows V,W force (μ−λ) times that scalar to vanish. Thus E_μ is a common orthogonal. Every nonzero finite witness is generated at its source, so the two displayed inequalities make five its least possible total dimension, attained by (1,2,2).

In fact five remains the minimum for every compatible direct-sum enlargement of this pair. Keep the four first arrows of E_λ fixed and let the X last arrows on e and the Y last arrows on f be four arbitrary vectors of k². Keep the X last arrows on f and the Y last arrows on e zero, so all relations still hold. This affine family contains E_λ, where every enlarged incoming generator has zero Hom into the module. At another point take both X last arrows zero and the two Y last arrows on f to be the two basis vectors. The resulting module is cyclic, and its corner row is zero. A nonzero map from the corresponding source-generated presentation cokernel has nonzero image at the one-dimensional source, hence is surjective. This module is a quotient of a summand of M and has zero Hom to every compatible enlarged outgoing generator. The two open Hom-vanishing loci therefore meet in the affine family; its field is infinite, so there is a rational point in the intersection. Its dimension vector is (1,2,2). In particular the middle relation and a middle socle remove the preceding four-dimensional witnesses, while preserving a different family of finite witnesses even after compatible enlargements.
