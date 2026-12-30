# Short presentations on a torsion subcategory suffice for every-field Asai

Date: 2026-11-18T17:21:21+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a finite-dimensional algebra over any field k. Use left modules and write M,N for finite tests with Hom(M,N)=0. A witness is any W≠0 such that Hom(M,W)=Hom(W,N)=0. In mod A fix an auxiliary torsion pair (S,R) for which every object of R has projective dimension at most one. Put B₀=S∩M^⊥, with the perpendicular taken in finite modules.

**Theorem.** Suppose there is a finite A-module H such that every X∈B₀ has an exact sequence

    0 → H₁ → H₀ → X → 0,         H₁,H₀∈add H,                          (1)

which remains exact under Hom_A(H,−). Assume also that every map H→R₀ for finite R₀∈R factors through a projective. In particular the latter condition holds if H belongs to S, or if Ext¹_A(H,A)=0. Then arbitrary witness existence implies finite witness existence over k. Consequently every bicompact pair with these properties is functorially finite. The least witness dimension has a bound in dim A,dim M,dim N,dim H, with the finite-field factor of the [relative second Betti theorem](2026-11-18-171450-asai-in-native-representation-dimension-three-without-separability.md#a-quantitative-obstruction-in-relative-degree-two).

It is enough that B₀ have finite representation type. More generally it is enough that B₀ lie in a full exact wide subcategory of S equivalent, as a k-linear exact category, to the finite modules of an algebra of native representation dimension at most three. There are dual criteria with injective dimension one and the torsion-free subcategory. The auxiliary torsion pair can differ from the pair under investigation.

## Passing from finite objects to the torsion part of a witness

For any module V, let T be the sum of its finite submodules in S. This is their directed union because their finite sums are again in S. Every finite submodule of Q=V/T belongs to R. To prove this, a nonzero map from a finite member of S to Q would have finite image I∈S. Lift a finite set of generators of I to V and take their A-span K, which is finite. Its intersection with T is contained in a finite submodule T₀∈S of T. Then K+T₀ is an extension of I by T₀ inside V, so it lies in S and in T, a contradiction. Thus Q is orthogonal to S and all its finite submodules are in the finite class R.

It follows that pd_A Q≤1 also for an infinite V. Indeed Q is a directed union of its finite submodules, and tensor homology in the variable Q commutes with these colimits. Thus Q has flat dimension at most one. Over a finite-dimensional algebra every flat module is projective: a projective epimorphism lifting the semisimple top has kernel contained in the radical of its projective domain. Flatness makes the map on kernel tops injective, whereas that inclusion induces zero on tops. Nilpotence of the radical now kills the kernel. Applying this to a projective syzygy gives the asserted projective-dimension bound.

If V is a witness then its finite submodules have no maps from M, so T is a directed union of objects of B₀. We extend (1) to T. Take H≠0, put Λ=End_A(H) and F=Hom_A(H,−), with values in right Λ-modules. For finite X∈B₀, (1) gives pd_Λ F(X)≤1, Tor₁^Λ(F(X),H)=0 and F(X)⊗_Λ H≅X by evaluation. The last two assertions follow by tensoring the short projective resolution obtained from (1), since evaluation is an isomorphism on add H.

The functor F commutes with directed colimits because H is finitely presented. Hence all three conclusions hold at T; for the dimension bound use flat dimension and the preceding Artin algebra argument on Λ. Choose a length-one projective resolution of F(T), allowing arbitrary sums. Tensor with H to get

    0 → J₁ → J₀ → T → 0,               Jᵢ∈Add H.

Here Add H allows summands of arbitrary sums. The sequence is exact by the Tor and evaluation statements, and remains exact under F because F identifies each projective tensored with H with the original projective. If H=0, (1) implies B₀=0 and T=0, which gives the same sequence.

## A proper presentation of the entire witness

Take a projective epimorphism P→V. The map P⊕T→V has kernel isomorphic to ker(P→Q), hence projective. Composing with P⊕J₀→P⊕T adds J₁ to the kernel in a split extension. Thus for G=A⊕H the resulting exact sequence has both its presentation terms in Add G.

Every map H→V lifts through P⊕J₀. Its composite with Q has finite image in a member of R and so factors through a projective by hypothesis. Lift this factorization through P→Q and subtract the map to V which it supplies. The difference maps into T and lifts through J₀. Maps from A lift by surjectivity. Therefore pd_End(G) Hom_A(G,V)≤1. The hypothesis concerning Ext¹(H,A) suffices since any finite R₀ has a presentation with finite projective kernel, and Ext¹(H,−) vanishes on that kernel.

For cross-orthogonal tests, an arbitrary witness gives a matrix rank witness by the [normalized rank theorem](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md). Apply the preceding argument to that module, then use [finite realization in projective dimension one over End(G)](2026-11-18-171450-asai-in-native-representation-dimension-three-without-separability.md#proper-presentations-over-the-original-field). The theorem there gives the dimension bound since dim G≤dim A+dim H. A bicompact failure has an arbitrary witness and lacks a finite one, proving the asserted positive case.

For B₀ of finite representation type take H to be the sum of representatives of its indecomposables. Its objects then already belong to add H and H∈S. For the wide-subcategory case choose the image H of a generator-cogenerator of endomorphism global dimension at most three. Over the smaller algebra, Hom from this generator into each finite module has projective dimension at most one by applying Hom to an injective copresentation. A surjective approximation by sums of the generator therefore has kernel in its additive closure, by the generator argument in the finite realization theorem. The full exact embedding carries these sequences and their Hom surjectivity to mod A.

## The smallest auxiliary torsion class in global dimension two

Assume gl.dim A≤2. Take a minimal finite right projective resolution P₂→P₁→P₀ of A/rad A and set

    C=coker[Hom_(Aᵒᵖ)(P₁,A)→Hom_(Aᵒᵖ)(P₂,A)].

For all left modules X there is a vector-space isomorphism Tor₂^A(A/rad A,X)≅Hom_A(C,X), by computing the kernel at P₂⊗_A X. This group vanishes precisely when pd_A X≤1, by the projective-cover argument on the first syzygy. In particular R=C^⊥ in mod A is exactly the class of projective dimension at most one. Its torsion partner S=T(C) is the smallest torsion class whose right orthogonal has this projective-dimension bound: any such right orthogonal is contained in R, reversing the containment on the torsion side.

Thus a failing bicompact pair (T,F) in global dimension at most two must have infinitely many nonisomorphic indecomposables in T(C)∩F. Every nonzero object of this intersection has projective dimension exactly two since it cannot belong to C^⊥. Moreover for every finite H∈T(C) at least one such finite object has no short H-presentation as in (1). Dually, using the analogous controller on Aᵒᵖ and taking k-duals, the torsion half contains infinitely many indecomposables of injective dimension two in the specified torsion-free subcategory. Each nonzero intersection also contains a brick of the corresponding dimension: the image of an endomorphism stays in the intersection by torsion quotient closure and torsion-free submodule closure. Apply this to a nonzero object of minimum dimension there.

For a concrete consequence let e be any idempotent such that eC=0. If A/AeA has representation dimension at most three over k, then A satisfies Asai over k. Take S′ to be the finite modules annihilated by AeA. This is a Serre subcategory since the ideal is idempotent. It contains C and hence T(C), so its torsion-free partner has projective dimension at most one. Now S′ itself is the requisite full wide subcategory. This also applies when the vertices supporting C leave a hereditary or representation-finite quotient on that support, with arbitrary arrows and relations in the rest of A subject to gl.dim A≤2. There is an identical statement for the dual controller.

## Two actual parts of a minimum witness

In global dimension at most two, let T_W be the T(C)-torsion submodule of a finite witness W. Apply the opposite construction to DₖW and dualize to get a canonical quotient D_W of W. Then W/T_W has projective dimension at most one and ker(W→D_W) has injective dimension at most one. The two long exact Ext sequences therefore give natural isomorphisms

    Ext²_A(W,W) → Ext²_A(T_W,W) → Ext²_A(T_W,D_W).

Moreover ΩW and ΩT_W have the same nonprojective summands: take a projective cover of P⊕T_W in the preceding presentation of W with projective kernel, and split its extension by the syzygy. Dually W and D_W have the same noninjective first cosyzygy summands.

Write d=dim A and fix a cutoff b≥1. If all the indecomposables of T_W have dimension at most b, every summand of ΩW has dimension at most h=max(d,db). Indeed dim ΩX≤d dim X for each summand X of T_W. Thus the [bounded first syzygy theorem](2026-11-18-171309-bounded-first-syzygy-summands-give-uniform-witnesses-over-every-characteristic.md#a-positive-fraction-above-every-cutoff) at h supplies its explicit dimension bound. If that bound fails, the total dimension of the summands of T_W of size greater than b is at least (ε/d)dim W, where ε is the syzygy proportion at h. Every large summand of ΩW comes from the syzygy of one of these large summands and the same estimate bounds its contribution. Dualize for D_W and take the weaker of the two constants for simultaneous bounds. These parts are actual submodules and quotients of W, in T(C)∩M^⊥ and the dual subcategory inside {}^⊥N, respectively.

If W has minimum nonzero witness dimension, every nonzero endomorphism of W is invertible because its image is again a witness. Any nonzero map D_W→T_W would therefore make W→D_W→T_W→W invertible. This forces both natural maps to be isomorphisms. In the [reduced specialization test](2026-11-18-113505-faithful-bricks-in-the-finite-field-test-for-asai.md), Ext²_A(W,W)≠0. Hence either W itself belongs to both specified subcategories, or some indecomposable submodule X from T_W and some indecomposable quotient Y from D_W have Ext²_A(X,Y)≠0 and Hom_A(Y,X)=0. The proportional lower bounds concern the whole two families of summands. They do not determine which summands carry the nonzero extension.

## Canonical implications

The full conjecture reduces over each field to global dimension at most two. In this test, presentation complexity is required specifically among torsion-free objects in the torsion class generated by the ordinary second Tor controller, and dually among torsion objects controlled by second injective dimension. A finite-type intersection, or the short presentations in (1), exclude a failure without a representation-dimension bound on the entire algebra. Existence of a failing pair with these two obstructions remains open.
