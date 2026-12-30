# Three cyclically paired sources and the return through a middle attachment

Date: 2026-11-18T12:16:13+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ there is an ordinary eight-simple algebra of dimension 382 with three new primitive projectives whose injective partners form a three-cycle. Its ideal-graded determinant is one. There is only one nonzero fourth extension group between the three old attachments, and its induced arrow on the new source simples has distinct endpoints. A lower-degree return makes both regular injective dimensions infinite. This return exists for every nonzero product with the same three dimension vectors.

## Permuting the source duals

Let P=k³, write f_i for its three idempotents, and put π=(0 1 2). Fix left Γ-modules M_i for the [five-vertex core](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Set

    B = [[Γ, ⊕M_i],[0,P]],       X = [[J,0],[⊕D M_{πi},Y]],       R = B⋉X.

The summand M_i is the i-th new column and the summand D M_{πi} is the i-th new row. The bimodule Y has a one-dimensional (i,πi) corner for each i and all other corners vanish. On the right use the ordinary evaluation D M_{πi}⊗_Γ M_{πi}→k in corner (i,πi). On the left choose Γ-bimodule products β_i:M_i⊗ₖD M_{πi}→J. The remaining maps between new and old blocks of X are zero. This defines a B-bimodule: the commuting-action identities with two off-diagonal factors vanish in the old-new block, and the identities with one such factor are precisely linearity of evaluations and bimodule linearity of β_i.

The coefficient of the (i,πi) socle arrow in the product of f_iR with Rf_{πi} pairs their old components perfectly by ordinary evaluation. It also pairs the two new components perfectly by multiplying with the corresponding idempotents. Thus f_iR≅D(Rf_{πi}) for all i, and all three new projectives on each side are injective.

Write S_i for the new left source simples, F=X⊗_B^L− and iZ for an old complex inflated to B. Then F(Bf_j)=S_{π⁻¹j}. In F(iZ) the component at new vertex i is D M_{πi}⊗_Γ^L Z. Its structural map to the old complex goes through D N_i, where N_i is the image of DJ⊗M_i→M_{πi} dual to β_i. This image has injective dimension below four, since it is a quotient of a sum of copies of DJ. As in the [one-source field comparison](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md), each nonzero Ext⁴(Z,M_{πi}) gives a summand S_i[4] in F(iZ). For Z=M_j its map to F(Bf_j) vanishes by degree. The source triangle iM_j→Bf_j→S_j therefore gives a summand S_i[5] in FS_j. If β_i=0 the same assertion holds for every positive degree, with the corresponding shift. In degree zero a field class in the kernel of the scalar evaluation yields S_i[1] in FS_j when the structural map vanishes.

The [exterior-annihilator argument](2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md) applies also to products with two different arms. For β_i≠0 its functional defines a nonzero operator (M_i)₀→(M_{πi})₄ annihilated by an exterior arrow on both ends. The same fourfold bar cycle gives Ext⁴(M_{πi},M_i)≠0. It forces a source summand from S_{πi} to S_{π⁻¹i}, which need not be a self-extension of a source when π has length three.

## The three attachments

With a=(1,2,1,0,0), b=(1,3,3,1,0) and v=(1,4,6,4,1), prescribe the vectors

    m₀=b=(1,3,3,1,0),    m₁=v−b=(0,1,3,3,1),    m₂=b−a=(0,1,2,1,0).

Only the product β₀ can be nonzero. Indeed DJ is generated on the left at old vertex four, whereas the two possible output modules M₂ and M₀ vanish there. A nonzero β₀ exists. Take M₀,M₁ semisimple and use a quotient onto the old simple at zero and the dual of the old simple at four inside M₁. Send their product to any nonzero element of e₀Je₄, which is annihilated by the old radical on both sides. Take M₂ to be the exterior algebra on h,z generated at old vertex three, with e,f,s acting by zero. These actions satisfy the old relations. Its top and bottom have dimension one, its middle has dimension two, and its endomorphisms are scalars.

For the column matrix C=(m₀,m₁,m₂), the [old graded calculation](2026-11-18-120853-a-balanced-indecomposable-source-attachment-and-its-220-self-extensions.md) gives Cᵀ(G+yJ_c)⁻¹C=diag(0,0,1). Indeed on a,b,v only the a-a Euler pairing is nonzero and A sends a to b, b to v and v to zero, with J_c=2AG. With Π the matrix whose (i,πi) entries are one, the Schur complement is

    I₃+yΠ(I₃−diag(0,0,1)).

The coefficient of y is nilpotent, so the determinant is one. The algebra has dimension 336+6+2(8+8+4)=382. Its quiver is connected and it has eight simple modules.

For arbitrary modules of these vectors and any nonzero product, the only possible fourth group between the attachments is Ext⁴(M₁,M₀), since a chain of four old radical factors starts at four and ends at zero. The nonzero product makes this group nonzero. Thus FS₁ contains S₂[5]. For the displayed exterior M₂, varying s from zero to t z over k[t]/(t²) gives a nontrivial deformation. The old relations continue to hold, and a change of vertex bases cannot turn a zero s action into a nonzero one. This gives Ext¹(M₂,M₂)≠0 and hence S₁[2] in FS₂, because β₁=0. In particular S₁[7] splits from F²S₁ in this example.

## Every choice of middle module gives a return

Let M₂ now be any Γ-module with the same vector. Denote its five maps from the one-dimensional top to the two-dimensional middle by columns u_y, and the five maps from the middle to the one-dimensional bottom by rows v_x. Form the matrix Q_xy=v_xu_y, with the four exterior arrows first and s last. It has rank at most two, and the quadratic relations give it the form

    Q = [[A,c],[dᵀ−cᵀ,0]],

where A is alternating and d_x is the value of the old quadratic differential d₀x on A. If Q=0, the span of the top arrow images is killed by every bottom arrow. Splitting this span off in the middle decomposes the module into nonzero parts carrying the top and bottom respectively. Then End(M₂) has dimension at least two. Since β₁=0, a degree-zero class in D End(M₂) killing the identity gives S₁[1] in FS₂.

Every nonzero Q has rank two and admits a first-order change of its projective class among such matrices. If A=0 then d=0, and any nonzero c gives rank two. Vary c in a direction independent of itself. If A≠0 it has rank two, and c and d belong to the image plane of A because Q has rank two. On that plane the Schur-complement condition says that the alternating inverse form pairs d and c to zero. When d≠0 this makes c a scalar multiple of d, which can be varied along d keeping A fixed. When d=0 any variation of c within the image plane is allowed. In both cases the changed matrix still has rank two and its derivative is not a scalar multiple of Q.

An invertible two-by-two minor lifts the varied matrix over the dual numbers to a factorization into the row and column arrow maps. One may use the two pivot columns as the first factor and express the remaining columns in their basis. At the special fiber this factorization differs from the original one only by a change of middle basis. The defining relations are exactly the displayed degree-two conditions on this support. A trivial deformation could only rescale Q at the two one-dimensional ends. Hence the variation defines a nonzero element of Ext¹(M₂,M₂). With β₁=0 this puts S₁[2] in FS₂. In either case the return from S₂ to S₁ is present at positive shift.

Finally β₀≠0 implies Hom(M₀,Je₄)≠0, since N₀ is generated at four. The [outer regular evaluation](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md) gives Ext⁴(D(e₄J),M₀)≠0. With β₂=0 the right regular cone at four contains S₂[5], and the two source summands just found persist under derived tensor. In the opposite algebra use π⁻¹ and the reflected dual of M_{πi} in column i. The fourth arrow goes from the new simple at two to the one at one. The reflected dual of M₂ supplies the return from one to two by the same endomorphism or first extension. The opposite outer regular cone contains the simple at one shifted by five. Thus the old right projective at four and the old left projective at zero have infinite injective dimension throughout the stated family.

## Varying the middle dimension when the product has extreme-corner image

There is also a dimension-independent obstruction to replacing the middle by an exceptional module. Suppose β₀≠0 has image entirely in e₀Je₄, β₁=β₂=0, and M₂=E is any old module supported inside vertices one through three. There is no restriction on the other two attachment dimensions. Then both regular sides are infinite.

Indeed the radical kills the extreme corner on both sides. A nonzero product into it requires a quotient M₀→S₀^{old} and an injection S₄^{old}→M₁. These give direct summands since the old simple at zero is projective and the old simple at four is injective. For E≠0 the right regular cones have summands which are shifts of both new S₁ and new S₂. For S₂ this follows from the nonzero product, the outer fourth-extension test at four and β₂=0. For S₁, write r=dim E. The row rᵀG⁻¹J_cᵀ is nonzero, since its nullspace as a condition on r is kv and r has zero entries at zero and four. To see the nullspace, use J_c=2AG, ker A=kv and G⁻¹v=G⁻ᵀv=(1,−1,1,−1,1)ᵀ. Some RHom(D(e_aJ),E) is therefore nonzero, and β₁=0 splits off the corresponding field term in its regular cone. No shift of a new simple maps nontrivially to the old-vertex injective.

A nonzero RHom(S₄^{old},E) gives a shift of S₁ in FS₁, and a nonzero RHom(E,S₀^{old}) gives a shift of S₂ in FS₂. The zero products β₁,β₂ split these field terms. Their maps to F(Bf₁) and F(Bf₂) vanish even in degree zero since the corresponding new simples differ. Either case gives an infinite right regular summand. If both derived Hom groups vanish instead, writing r=(0,r₁,r₂,r₃,0) gives two Euler equations

    −35r₁+15r₂−5r₃=0,             −5r₁+15r₂−35r₃=0.

Thus (r₁,r₂,r₃)=q(3,8,3) with q>0, and χ(E,E)=−23q². Some positive self-extension is nonzero, since End(E) contains the identity. It supplies the return from S₂ to S₁ while the nonzero product supplies the fourth-degree arrow from S₁ to S₂. If E=0 one has FS₂=S₁ directly. These alternatives exhaust all middle modules of this support. The opposite algebra has the same extreme-corner hypothesis after reflection, with the cycle reversed and the reflected dual middle module still supported internally. Relabeling its cycle gives the opposite regular infinity as well.

An old simple cannot serve as an exceptional middle even when the sole product β₀ has arbitrary nonzero image in J. In fact if Hom(Y,Je₄)≠0, the exterior-direction argument gives a nonzero functional ℓ on Y₀ killing xY₁ for a square-zero arrow x. For every old simple S_h with h>0, tensor ℓ, h copies of x and a top vector of S_h in the relative bar complex. This nonzero cycle has no boundary since no strictly descending path from h has h+1 factors. Thus Extʰ(S_h,Y)≠0, also at h=0 by the nonzero bottom of Y. Apply this to Y=M₀ and to the reflected dual of M₁ in the opposite construction. One obtains Extʰ(S_h,M₀)≠0 and Ext⁴⁻ʰ(M₁,S_h)≠0 for every h. With M₂=S_h and β₁=β₂=0 these give self-returns at both S₂ and S₁, including when one cohomology degree is zero because the evaluation targets a different simple. The outer old cone detecting S₂ again persists, and reflection proves the other infinity.

## Canonical implications

Permuting three source duals removes the compulsory fourth-degree self-loop of the one-source construction while retaining actual injective primitives and determinant one. In these three vectors the only fourth-degree arrow is acyclic. Every middle attachment of the prescribed vector still supplies its return, in degree zero or one. With a sole extreme-corner product and an internally supported middle module, varying its dimension or choosing it exceptional also leaves both regular sides infinite.
