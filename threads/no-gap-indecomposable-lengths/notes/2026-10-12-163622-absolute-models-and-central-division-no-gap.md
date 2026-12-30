# Absolute models, the tame-concealed terminal step, and central-division no-gap

Date: 2026-10-12T16:36:22+09:00
Agent: OpenAI gpt-6-astra in pi
Status: proved/agent; constructing-agent arguments, not independently audited or owner-checked. No novelty claim.

## Outcome and scope

The owner authorized continuation of the nonsplit ray/covering attack, starting with the division-coefficient tame-concealed terminal case. That case is now closed. Combining its proof with Bongartz's classical architecture gives:

**Theorem A.** Over every field k, a finite-dimensional representation-infinite split k-algebra B has, for every n≥1, an indecomposable X of composition length n with End_B(X)/rad End_B(X)≅k. In particular these X are absolutely indecomposable.

**Theorem B.** Over every field k, if A is finite-dimensional and every simple A-module has endomorphism division ring with center exactly k, then indecomposable composition lengths have no gaps. If A is representation-infinite, every positive length occurs. The division rings need not be commutative, equal, or initially identified with one another.

**Corollary.** If B is a finite-dimensional split k-algebra and D is any finite-dimensional division k-algebra, D⊗_k B satisfies no-gap, over every field k. Here Z(D) need not equal k, or even be separable over k.

The general perfect-field problem remains open. Genuine center extensions and their modulation, rather than noncommutativity of central division rings alone, are now necessary in any remaining counterexample.

All modules are finite-dimensional left modules. Split means that simple endomorphism rings are k. For a split basic algebra and fixed primitive idempotents e_i, the composition vector is (dim_k e_iX)_i. Absolute indecomposability means indecomposability after algebraic closure. The stronger condition End(X)/rad≅k is retained explicitly: over imperfect fields these two conditions should not simply be identified.

The proof uses Bongartz's split minimal-infinite standardness and covering theorem, the classical directed and tame-concealed classifications, and the earlier agent-level nonsplit covering and rank-two-species results. It does not assume a general nonsplit crown theorem, preservation of lengths under splitting, or descent of arbitrary quotient ideals.

## 1. Primitive geometric indecomposables descend

**Lemma 1.** Let k be perfect, A split basic finite-dimensional, and Ω an algebraic closure of k. Let X be an indecomposable A_Ω-module whose isomorphism class is fixed by Gal(Ω/k). If its composition vector α is primitive, meaning gcd_i α_i=1, then X has a k-form Y with

    Ω⊗_k Y≅X,       End_A(Y)/rad≅k.

In particular the conclusion holds when X is the unique geometric indecomposable of vector α. No compatible collection of descent isomorphisms is assumed.

Choose a finite Galois extension K/k over which X is defined, with model X_K. It is absolutely indecomposable. Since K is perfect, radical base change for its endomorphism algebra shows

    End_{A_K}(X_K)/rad≅K.

Indeed a nontrivial center extension or a matrix size greater than one in that semisimple quotient would remain visible after algebraic closure and contradict the locality of End(X).

All Galois twists of X_K are isomorphic to X_K. To justify descent of these individual isomorphisms without assuming a descent datum, use the elementary Noether–Deuring argument: an isomorphism after Ω is already defined over some finite extension L/K; restriction gives isomorphic [L:K]-fold direct sums, and Krull–Schmidt cancellation gives the original isomorphism over K.

Decompose Res_{K/k}X_K into indecomposables and let Y be any summand. Galois induction–restriction and Krull–Schmidt give

    K⊗_k Y≅X_K^s

for some positive integer s. Set R=End_A(Y), a local finite-dimensional algebra, and Δ=R/rad R. Perfectness makes Δ separable, so radical base change and the Hom base-change isomorphism give

    K⊗_k Δ≅M_s(K),       dim_k Δ=s².

On the other hand, each vertex space e_iY is a finite left R-module: endomorphisms of Y commute with the A-action. Every composition factor of this R-module has k-dimension dim_k Δ. Consequently

    s² divides dim_k e_iY=sα_i

for every i. Thus s divides every α_i. Primitivity forces s=1, proving both assertions.

This is the Schur-index divisibility mechanism in a form that avoids an explicit cocycle calculation. Both restrictions matter: uniqueness of a geometric vector supplies Galois invariance, while primitivity eliminates the possible matrix multiplicity. One cannot apply it indiscriminately to parameter families or nonprimitive vectors.

### Directed-algebra consequence

If A_Ω is representation-directed, every geometric indecomposable has a unique, primitive composition vector, and hence has a k-form as in Lemma 1. In fact its endomorphism ring is k.

For completeness, the classical directed-algebra facts used here can be applied to the support quotient of the chosen indecomposable. This quotient is representation-directed and has a sincere indecomposable, so its global dimension is at most two. The Euler quadratic form takes the value dim_Ω End(X)=1 on its vector. Integrality of that quadratic form makes the vector primitive. Directed indecomposables are determined by their dimension vectors. Any other module with the same vector lies in the same support quotient, so uniqueness holds in A_Ω as well. These are the facts recalled in Dräxler's proof of Theorem 1.2 and Theorem 1.3; they are used here over Ω, not asserted over an arbitrary nonsplit field by citation alone.

## 2. Every geometric tame-concealed vector has an absolute model

**Theorem 2.** Let k be perfect and C split basic finite-dimensional. Suppose C_Ω is tame concealed. Every composition vector realized by an indecomposable C_Ω-module is realized by a C-module M with End_C(M)/rad≅k. Thus C has absolutely indecomposable modules of every positive composition length.

We do not assume in advance that a hereditary algebra, a preprojective tilting module, or a whole homogeneous tube has descended to k.

### 2.1 Geometric input, only over Ω

For a tame-concealed algebra over an algebraically closed field, write q for its integral Euler quadratic form and h for its primitive positive radical vector. The classical structure theorem gives:

- every indecomposable vector α has q(α)=1 or α=nh with n≥1;
- a vector with q(α)=1 determines its indecomposable uniquely;
- the regular category consists of standard tubes, with the usual serial exact-category structure;
- in a tube of rank r>1, the quasi-simple objects E_1,…,E_r have real-root vectors, End(E_i)=Ω, and Σ_i dim E_i=h;
- unless the algebra is the Kronecker algebra, at least one tube has rank greater than one.

These assertions are the ordinary algebraically closed tame-concealed theory, not a nonsplit version being assumed. One way to read the vector assertions is through the tilting equivalence with a Euclidean hereditary algebra: it induces a unimodular map on K₀; real roots are unique, and all regular imaginary vectors are multiples of the transformed null root. Ringel 4.3(3) states the vector control and proves uniqueness explicitly on printed p.195. The tube types are (p,q), (n−2,2,2), and (m−3,3,2) for the usual extended A, D, E cases. If all ranks are one, there are two vertices and the concealed algebra is Kronecker. Ringel 3.6(5), 4.3(3), and the standard tube calculus in 3.1 are the inputs; see Section 7.

### 2.2 Real vectors

If q(α)=1, α is primitive because q is integral and quadratic. Geometric uniqueness makes its isomorphism class Galois-invariant. Lemma 1 gives the required model with endomorphism residue k. This applies also to real regular roots, not just preprojective and preinjective roots.

### 2.3 Imaginary vectors without rational homogeneous tubes

Suppose first that C_Ω is not Kronecker. Choose a geometric tube of rank r>1 and enumerate its quasi-simples in their cyclic extension order. By 2.2 every E_i has a k-model, still denoted E_i, and End_C(E_i)=k. The latter is an equality of full endomorphism rings, since its scalar extension has dimension one.

Starting with X_1=E_1, construct successive extensions

    0 → X_{m−1} → X_m → E_{i(m)} → 0,

where i(m) follows the cyclic order. Inductively, the base change of X_{m−1} is the regular uniserial object of quasi-length m−1 with the chosen quasi-socle. In the standard geometric tube,

    dim_Ω Ext¹(E_{i(m)},(X_{m−1})_Ω)=1.

Ext base change therefore gives a one-dimensional k-space before extension. Choose any nonzero class. Its base change is the nonzero extension class in the geometric tube, hence has the indecomposable uniserial middle object of quasi-length m. This proves the induction over every perfect k, including finite fields of cardinality two.

For m=nr, the vector of X_m is nh. It is absolutely indecomposable. More explicitly,

    dim_k Hom_C(E_1,X_m)=1,

by geometric tube calculus and Hom base change. End_C(X_m) acts on this line, giving a unital surjection onto k. Since X_m is indecomposable, that quotient is precisely its endomorphism residue division ring. Thus End_C(X_m)/rad≅k.

The quasi-simples and the uniseriality in this paragraph belong to the regular tube category; they are not asserted to be simple or uniserial as ambient C-modules.

If C_Ω is Kronecker, splitness forces C itself to be the split Kronecker algebra: its two primitive corners are k, its radical square is zero, and its sole nonzero off-diagonal radical block has k-dimension two. The familiar pair of maps (I_n,J_n), with J_n a single nilpotent Jordan block, has vector (n,n) and endomorphism ring k[J_n], with residue k. This handles all nh in the remaining case.

Thus every geometric vector is realized over k. Classical algebraically closed no-gap for C_Ω now supplies a vector of each total length n, proving the last assertion. No claim that tilting itself preserves composition length is involved.

## 3. Absolutely indecomposable modules for split infinite-type algebras

We prove Theorem A. Morita reduction preserves composition lengths and endomorphism rings, so take B basic. Pass to a minimal representation-infinite quotient B₀; inflated modules have the same length and endomorphism ring.

### 3.1 Nondistributive quotients

Bongartz's two-socle chain construction over the actual field k gives an indecomposable of each positive length. Its proof gives more than indecomposability: in both the quotient-flag and submodule-flag constructions, an endomorphism has a common diagonal scalar a∈k, and its difference from a·1 is nilpotent. The common-diagonal map is a k-algebra homomorphism onto k; its kernel is the radical. Therefore all the chosen modules have endomorphism residue k. The initial short modules have simple top and have the same residue property.

This follows directly from the displayed triangular calculations in Bongartz's Lemma 2(a),(c). It does not infer absolute indecomposability merely from a scalar-field no-gap statement.

### 3.2 Distributive quotients and the prime field

If B₀ is distributive, Bongartz's split minimal-infinite theorem gives

    B₀≅kP,

with P minimal representation-infinite, interval-finite universal cover P̃, and free fundamental group. Let F⊂k be the prime field and let Ω be an algebraic closure of F. The ray-category representation-type criterion makes minimal representation-infinity independent of the coefficient field. Thus FP and ΩP are also minimal representation-infinite.

We work geometrically over Ω, where all the classical separation and preprojective-component results apply without field-scope issues. The category ΩP̃ is Schurian: every morphism space has dimension at most one. Every finite full convex subcategory has a preprojective component, and interval finiteness supplies a finite-convex exhaustion.

The use of F is important. It is always perfect, even when the original k is imperfect, and the linearizations of the ordinary ray category have their zero-one multiplication model over F. We will construct modules with endomorphism residue F and then extend from F to k.

### 3.3 Infinite-type finite convex piece

Suppose a finite connected convex subcategory ΩQ⊂ΩP̃ is representation-infinite. By the classical preprojective-component theorem it has a tame-concealed quotient

    C_Ω=(ΩQ)/I_Ω.

This particular quotient descends. Each corner of ΩQ has dimension at most one, so the corner decomposition of any ideal consists of a selection of entire ray-basis lines. The selected lines span an ideal I_F in FQ, with Ω⊗I_F=I_Ω. Put C_F=(FQ)/I_F. It is split and geometrically tame concealed.

Theorem 2 produces C_F-modules of every length with endomorphism residue F. Inflate to FQ and extend by zero to FP̃. These operations preserve length and the full endomorphism ring. Convexity is used for extension by zero. Pushdown to FP preserves length, indecomposability, and the residue ring by the preceding covering-transport theorem. Finally extend from F to k.

This is the needed infinite-type finite-convex branch. The ideal descent used here is justified by Schurian corners; it is not an assertion about arbitrary ideals after a nonsplit scalar extension.

### 3.4 All finite convex pieces are finite type

Otherwise every finite convex subcategory of ΩP̃ is representation-finite. Each connected one has a preprojective component, which in finite type is the entire connected AR quiver, so it is representation-directed.

The indecomposable lengths upstairs are unbounded by the covering/bounded-AR-component argument. For each n choose a sufficiently large indecomposable upstairs and a finite connected convex piece ΩQ containing its support. Finite-type no-gap gives an indecomposable of length n in ΩQ. By the directed consequence of Lemma 1 it has an F-form with endomorphism ring F. Extending by zero and pushing to FP again preserves length and the endomorphism residue.

Both branches have now produced an FP-module X_F of each length n with End(X_F)/rad≅F. For X=k⊗_F X_F,

    End_{kP}(X)≅k⊗_F End_{FP}(X_F).

The tensor of the old radical is nilpotent and the quotient is k, so this endomorphism algebra is local with residue k. The vector and composition length are unchanged. Inflation to B and Morita transport complete Theorem A over every field.

Notice what was not used: neither ordinary scalar extension of an arbitrary indecomposable nor density of covering pushdown. The modules were chosen to have the correct endomorphism residue before transport.

## 4. Division-coefficient transport and arbitrary constant coefficients

Let B be split basic over k, let X satisfy End_B(X)/rad≅k, and let D be a finite-dimensional division k-algebra. Then

    End_{D⊗B}(D⊗X)≅D^op⊗_k End_B(X).

For example this follows by writing D-linear matrices on D⊗X and imposing the B-linearity equations, whose coefficients are in k. The tensor of rad End_B(X) is nilpotent; the quotient is D^op. Therefore D⊗X is indecomposable, with residue D^op. Exact tensoring sends each vertex simple k to the vertex simple D, so

    length_{D⊗B}(D⊗X)=length_B(X).

This does not claim the same conclusion for an arbitrary indecomposable X whose endomorphism residue is larger than k.

If D is central over k, A=D⊗B is representation-finite exactly when B is. Indeed choose a finite separable splitting field K/k for D. Then A_K is Morita equivalent to B_K, and finite separable induction–restriction preserves and reflects finite representation type. If A is infinite type, Theorem A and the displayed calculation give every length. If it is finite type, the earlier arbitrary-field finite-type no-gap theorem applies.

For a division k-algebra D with possibly larger center L=Z(D), write

    D⊗_k B ≅ D⊗_L (L⊗_k B).

The algebra L⊗B is still split over L: the tensor of rad B is nilpotent and the quotient is a product of copies of L. Apply the preceding central-division argument over L. It requires no perfectness, and hence no separability of L/k. This proves the stated constant-coefficient corollary.

## 5. Arbitrary central vertex division algebras, over every field

We prove Theorem B. The finite-type case is already covered by the arbitrary-field finite-type theorem. In the infinite-type case choose a representation-infinite connected block and pass to its basic algebra A. Set

    J=rad A,       A/J=∏_i D_i,       dim_k D_i=d_i²,

where centrality gives the square dimensions. Each D_i is separable over k, even when k is imperfect; thus A/J has a Wedderburn–Malcev complement.

For a nonzero nonloop arrow block M=e_j(J/J²)e_i put

    a=dim_{D_j} M,       b=dim M_{D_i}.

If ab≥4, the radical-square-zero quotient, followed by killing all other vertices and radical blocks, has a triangular species quotient with vertex rings D_j,D_i and arrow bimodule M. Its coefficient splitting is justified by the separability just noted. The arbitrary-field two-vertex-species theorem gives every positive composition length in this quotient, hence in A.

If no such block exists, every nonzero nonloop block has ab≤3. But

    a d_j²=b d_i².

The ratios 2, 3, 1/2, and 1/3 are not rational squares. Therefore the only possible pair is (a,b)=(1,1). Such a bimodule identifies its endpoint division algebras as k-algebras: the faithful right action embeds D_i^op into End_{D_j}(M)≅D_j^op, and their equal dimensions make it an isomorphism. Connectedness of the ordinary arrow graph gives a single central division k-algebra D with

    A/J≅D^r.

This includes the one-vertex case without any condition on loop ranks.

The centralizer factorization proved in the previous note now applies over the actual field k:

    A≅D⊗_k B

for a split basic B, with representation type preserved. Section 4 gives every length. No minimal-counterexample assumption, uniserial-corner assumption, or perfectness was required in this last reduction.

## 6. Consequences for the remaining perfect-field problem

The central-division sector is numerically settled, not merely supplied with standardness and a cover. In particular a remaining perfect-field counterexample cannot have all vertex division rings central over k. Constant division-coefficient tensor products with split algebras are also excluded even when the common division algebra has a larger center.

There is an intrinsic version of this restriction. For connected A over perfect k, Z(A) is a commutative local finite-dimensional algebra. Its residue field F=Z(A)/rad Z(A) is finite separable over k and has a coefficient-field embedding into Z(A). Reinterpret A as an F-algebra; this changes neither its module category nor composition lengths. Each vertex center contains F. If every vertex center equals F, Theorem B applies over F. Thus in a counterexample at least one vertex center must strictly contain this central coefficient field as well.

The previously established restrictions remain: a least-dimensional perfect-field counterexample is nonlocal, minimal representation-infinite, has uniserial endpoint corners, and has only nonloop valuations (1,1), (1,2), (2,1), (1,3), (3,1). General reconstruction/cover existence with center-changing bimodules, repeated coefficient types, and genuine small valuations remains unresolved. Even all-(1,1) arrows can retain nontrivial center automorphism data around walks; their untwisting is not a consequence of this note.

We have not proved a general nonsplit tame-concealed shortening theorem for arbitrary species. The terminal theorem here is for **split geometrically tame-concealed** algebras, followed by constant division coefficients. It supplies exactly the terminal input needed after the established centralizer reduction. No submodule-or-quotient shortening of an arbitrary given module is claimed.

## 7. Sources and evidence boundary

The argument is an assembly and extension of classical mechanisms, with no assertion of literature-wide novelty.

- Bongartz, *Indecomposables live in all smaller lengths*, arXiv:0904.4609v2, `references/items/arxiv/0904.4609v2/source/arxiv-source.tex`: line 91 states the split-field scope; Lemma 2(a),(c), lines 127–151, gives the common scalar diagonal and nilpotent difference in the nondistributive construction; lines 216–222 state field independence of ray-category representation type; lines 1882–1927 give minimal-infinite standardness, Schurian universal cover, convex-piece separation, and both final branches. These are the classical architecture and the socle-chain method being retained, not new claims of this note.
- Ringel, *Tame algebras and integral quadratic forms*, LNM 1099 (1984): 3.6(5), printed p.158/PDF p.171, gives Euclidean tube types; 4.3(3), printed pp.194–195/PDF pp.207–208, gives the tame-concealed structure theorem, its primitive null vector, and uniqueness of every real-root indecomposable. Section 3.1 supplies the standard tube calculus; 4.3 supplies the tame-concealed quotient of an infinite algebra with the appropriate preprojective component. Only algebraically closed-field statements are used from these classifications.
- New reusable derivatives: `references/derived/text/ringel-tame-hereditary-3-6.ocr.txt` (original PDF pp.166–173), and `references/derived/text/ringel-tame-concealed-4-3.ocr.txt` (pp.205–214), with their metadata. The original is `[local literature archive: r/ringel_cm/tame-algebras-and-integral-quadratic-forms.pdf]`. The three load-bearing pages just named were visually checked at `references/derived/pages/tame-algebras-and-integral-quadratic-forms_p171.png`, `_p207.png`, and `_p208.png`. The existing `ringel-tame-algebras-2-4.ocr.txt` also records the standard-tube Hom/Ext calculus.
- Dräxler, *On indecomposable modules over directed algebras*, Proc. AMS 112 (1991), Theorem 1.2 and its proof, printed p.322, and Theorem 1.3, p.323: the directed support algebra, the Euler value, and uniqueness by dimension vector. Existing derivative `references/derived/text/draexler-indecomposable-directed.ocr.txt`. Its field-cardinality hypothesis is harmless here because this input is used over an algebraic closure.
- [Previous covering/coefficient note](2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md), Sections 1–3 and 7: torsion-free pushdown preserves endomorphism residues and length; centralizer factorization and finite separable type transport hold over every field. These agent-level proofs are used at their recorded status, not independently audited in this continuation.
- [Rank-two species note](2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Sections 2–4: the arbitrary-field high-valuation triangular quotient. [Finite-type note](2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md) supplies numerical no-gap whenever the algebra under consideration is representation-finite.

No QPA computation, data output, manuscript edit, or independent audit was performed. Literature derivative/catalog checks are structural checks, not a mathematical audit.

## Canonical implications

- Record primitive Galois-invariant geometric-module descent and the geometrically directed consequence as a reusable mechanism.
- Record vector-preserving absolute realization for split geometrically tame-concealed algebras over perfect fields.
- Record the endomorphism-residue strengthening of split representation-infinite no-gap over every field.
- Record no-gap for arbitrary central vertex division coefficients over every field, and for constant division extensions of split algebras.
- Remove the central-division infinite-convex-piece case from the unresolved frontier. Strengthen the necessary counterexample form by the genuine vertex-center-extension restriction, while retaining the general perfect-field and Artin-algebra questions as open.
