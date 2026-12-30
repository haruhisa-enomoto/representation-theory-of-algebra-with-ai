# Lifting stable diagrams by projective additions

Date: 2026-12-23T12:41:01+09:00
Agent: Codex
Status: proved/agent

## Statements

Use the additive R-linear conventions of [ARS P7](../QUESTIONS.md#p7-lifting-stable-equivalences) over a commutative Artin base. Write C for the category of finite left Λ-modules and q for passage from finite left Γ-modules to the stable category. Write H for G composed with the stable quotient of C.

* In general there is a criterion for P7(a) by representations over division rings and at most 2L successive linear obstructions, where L is the Loewy length of Γ. Each obstruction is zero exactly when all finite subsystems of its linear equations are consistent, with earlier choices fixed.
* Over a field, if Λ has finite representation type and all its indecomposable endomorphism division rings are separable over the field, **every** prescribed G lifts additively. This holds in particular over a perfect field. In fact every additive linear H:C→stable mod Γ lifts. There is no selfinjectivity hypothesis. A prescribed diagram on the projectives need not be kept fixed.
* The [four exactness tests](2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md) treat P7(b) separately.

The second result answers the perfect-field instance of P7(c) in finite type, given a stable equivalence as in the question. The arbitrary-type perfect-field existence question remains. The two previously recorded [mixed-characteristic](2026-09-06-232613-stable-equivalence-without-additive-lift.md) and [common-field](2026-09-10-010917-inseparability-obstructs-common-field-stable-lifts.md) obstructions show that blanket existence fails in general.

## A bounded sequence of linear obstructions

Take one representative X of each indecomposable of C. All diagrams and equations below are on these objects, then extended by matrices. Fix a representative Y_X without projective summands of each HX. For Γ-projective indecomposables Q_i set D_i=End(Q_i)/rad. The following input for the first stage is independent of the arrows of H.

For each i take any pointwise finite representation V_i of C in right D_i-vector spaces. In module terms one can use arbitrary quotients of sums of the free diagrams

    X ↦ Hom_C(U,X) ⊗_R D_i

subject only to finite dimension at each X. Indeed, take generators at every vertex and use evaluation. Thus this step can use submodules of known modules over the category algebra. In finite type these are the ordinary finite right-D_i spaces with a commuting left action of the endomorphism algebra of an additive generator. The zero space is allowed. Choose bases and put

    P_X = ⊕_i Q_i^{dim V_i(X)},   Z_X = Y_X ⊕ P_X.

Form the category B on these labels with Hom equal to the ordinary Γ-maps of the Z's. Project onto stable maps of the Y's and matrices between the multiplicity spaces of the P's. This is a full quotient functor: the off-diagonal cross terms through a projective disappear stably, and those through a projective-free module have radical entries between projectives. Call its kernel J.

Every J-map factors through a projective and belongs to the categorical radical. This follows on pairs of indecomposable summands. Consequently J^{2L+1}=0, even for infinitely many objects or unbounded projective multiplicities. In a product of 2L+1 maps, factor each odd-numbered one through a projective. The L intervening maps between projectives are radical, giving zero since the L-th power of the radical on projectives is zero. The zero target algebra can be treated trivially.

Start with the prescribed arrows of H and the V_i in B/J. At step r, 1≤r≤2L, choose representatives t_a in B/J^{r+1} for the previous value of each source arrow a. Put M=J^r/J^{r+1}. Seek corrections s_a in the corresponding M spaces. The obstruction is the class of the defects of these representatives modulo the image of the following linear operator on s:

    s_{a+b} − s_a − s_b,
    s_{λa} − λs_a,             λ∈R,
    s_{1_X},
    s_{ba} − t_b s_a − s_b t_a.

For the defects replace s by t in the first two lines, take t_{1_X}−1 in the third and t_{ba}−t_b t_a in the fourth. Equivalently solve the displayed system with right hand side minus those defects. Source generators and their linear and multiplication relations suffice, so each step is a finite module calculation in finite type. The operator is independent of the choice of representatives and the obstruction class is unchanged when representatives are changed, since M²=0. Over general R one must keep the linear relations, as Hom surjections need not split R-linearly. For infinite diagrams use the finite-length linear compactness argument in the [companion proof](2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md#passing-from-finite-lists-to-a-single-stable-isomorphism).

The criterion is that for some V_i there is a succession of vanishing classes, using any solution of the current step that admits the remaining steps. This is an obstruction criterion with choices. It does not assert that a bad choice at an earlier step detects nonexistence. The number of steps is uniform, with no claim of bounded multiplicities or of a finite search over representations.

Indeed, at each vanishing step t+s is a representation to the next quotient. At the last step one obtains actual Γ-maps. Conversely, an additive lift has exactly the indicated object forms by Krull–Schmidt. Stable isomorphisms of projective-free modules lift to actual isomorphisms, since the projective ideal there lies in the radical and one can lift both inverses. Use these isomorphisms to have the prescribed H on the nose after projection. Its projective matrix residues give the V_i. Reduction gives a successful succession of choices. When H kills projectives, any resulting lift preserves projectives.

## Why all obstructions can be passed in separable finite type

We prove a more general strictification lemma. Let k be a field, A a finite-dimensional k-algebra of projective dimension at most two over A^e=A⊗_k A^op, and Y a finite Γ-module without projective summands. Every unital A-action on qY lifts, up to stable isomorphism, to an A-action by actual Γ-maps on Y plus some finite projective. Throughout this argument a stable action means an action in the stable category of Γ. An actual action is a module over A⊗_k Γ. Projectivity and splitting without qualification below refer to Γ.

Choose a finite projective bimodule resolution

    0 → B₂ → B₁ → B₀ → A → 0.

It splits on the right. Apply −⊗_A qY on projective right modules, defined by matrices and direct summands. Idempotents split stably, for example by lifting modulo the nilpotent projective ideal on a reduced module. The resulting diagram

    D₂ → D₁ → D₀ → qY

has stable A-actions and is split exact on forgetting A. Each D_j is an A-equivariant retract of a finite sum of A⊗_k qY.

Each such retract has an actual realization C_j as an A-equivariant summand of A⊗_k Y^n. Indeed, for induced sources the map from actual equivariant maps to stable equivariant maps is onto by the adjunction of induction and forgetting, applied first to Γ-modules and then stably. For endomorphisms of this particular induced source the kernel is nilpotent since its Γ-module is projective-free. Hence the required equivariant idempotent lifts. The same surjectivity works for a summand as source. Moreover an actual equivariant map out of such a summand which is zero stably factors equivariantly through A⊗_k Q with Q projective. Extend the map to the whole induced source by projection and factor its restriction to the generators through Q, then induce.

Choose actual equivariant lifts u:C₂→C₁ and v:C₁→C₀ of the first two differentials. Factor vu=ba through A⊗Q as just proved. Replace C₁ by C₁⊕(A⊗Q) and the maps by (u,a) and (v,−b). Their composite is now zero.

We will use the following operation twice. If w:M→N is equivariant and stably split monic after forgetting A, choose a Γ-linear t with 1−tw factoring as M→Q'→M through a projective. Adjoin the coinduced summand Hom_k(A,Q') to N and the equivariant component adjoint to M→Q'. Evaluation at 1 followed by Q'→M, together with t, gives a Γ-linear retraction. The new summand is projective over Γ.

Apply this operation to the first differential, extending the second by zero on the new summand. Its cokernel Z exists equivariantly and gives the stable split cokernel of D₂→D₁ on forgetting A. The induced Z→C₀ is therefore stably split monic. Apply the operation again and take the actual cokernel T. Then qT is equivariantly isomorphic to qY. Indeed the two split cokernels in the stable category have their usual universal properties there and the original augmentation is equivariant. By Krull–Schmidt the Γ-module T has the required form. This proves the lemma.

Now take A=End_Λ(M) where M is the sum of representatives of all indecomposables. Its right global dimension is at most two. Present a finite right module by Hom(M,M₁)→Hom(M,M₀) and use Hom(M,ker(M₁→M₀)) for the second syzygy. The left argument uses cokernels. To verify the bimodule bound let S=A/rad A. All simple A^e-modules are summands of Hom_k(S,S), since S is separable and this is a faithful module over the semisimple S⊗S^op. For a projective bimodule resolution of A, tensoring on the right with S gives a projective resolution of the left module S, since the original resolution is right split. Adjunction gives

    Ext^n_{A^e}(A,Hom_k(S,S)) = Ext^n_A(S,S) = 0  for n>2.

This proves the required bound by testing simples. Apply the lemma to H(M) and its A-action. The resulting module T defines a lift X↦Hom_Λ(M,X)⊗_A T. The stable comparison at M is A-equivariant and hence extends to all its sums and summands, as required.

## Source scope

The book source is [the imported statement](../QUESTIONS.md#p7-lifting-stable-equivalences). The 23 December check for DOI 10.1017/CBO9780511623608 retrieved 1883 OpenAlex records and Semantic Scholar returned 404. The close title Li–Liu, [arXiv:2107.09393v2](https://arxiv.org/abs/2107.09393v2), concerns standard derived lifts between representation-finite selfinjective algebras over an algebraically closed field (source abstract, lines 93–95). Here the unrestricted lift is only additive and the resolution proof works for arbitrary targets. The arguments here are direct proofs, without a priority claim.
