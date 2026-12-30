# The fibre prescribed by a rigid brick and a finite square-zero construction

Date: 2026-12-14T06:49:29+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

Work over any field k, with finite right modules over finite-dimensional ordinary algebras. For an algebra A and module X, the desired data are a finite-dimensional L and a surjection π:L→A. Keep X itself by inflation, writing N for this L-module. Put

    Fπ = N ⊗ᴸ_L A,                  RHom_A(Fπ,X) ≃ RHom_L(N,N).        (1)

This is the [change of rings description of the fibre](2026-12-10-201538-algebraic-serre-fibrations-equivariant-lefschetz-conservation-and-ordinary-twisted-stages.md). We ask first for the right side to be k in degree zero alone. We call this ordinary contraction. It requires End_A X=k and Ext¹_A(X,X)=0. Indeed inflation preserves Hom and injects on Ext¹, since a splitting between inflated modules is already A-linear. In particular the circle cannot itself be contracted in this sense.

There are three questions. What shape must Fπ have if its layers are sums of X? Can an ordinary L realize it? What happens to maps into L and to the singular self-maps? The answers separate even for spheres.

## The fibre complex, before choosing an algebra

**Theorem 1.** Suppose End_A X=k and Ext¹_A(X,X)=0. There is a bounded-above complex F of finite A-modules up to derived equivalence with

    H⁰F=X,    HⁱF=0 for i>0,    H⁻ⁱF ∈ add X for i>0,
    Hom_D(F,X[j]) = k for j=0, and zero otherwise.                    (2)

Here D is the derived category of A, and add X consists of finite sums of X up to isomorphism. The complex is unique up to a unique isomorphism inducing the identity on X. Thus for a surjection with all Torᵢ^L(N,A) in add X, ordinary contraction is equivalent to Fπ≃F. Without that Tor condition, every ordinary contraction still has a unique map Fπ→F inducing the identity in degree zero. Its cone has no maps to any shift of X.

**Construction.** Start with F₀=X. Given Fᵢ₋₁, i≥1, take a basis of Hom_D(Fᵢ₋₁,X[i+1]) and use its rᵢ elements as the components of the last arrow

    X[i]^{rᵢ} → Fᵢ → Fᵢ₋₁ → X[i+1]^{rᵢ}.                            (3)

Thus Fᵢ is the fibre of the chosen map. All choices are finite because the old complex is bounded with finite cohomology in every degree. The projection to Fᵢ₋₁ is its truncation above degree −i. The only new cohomology is rᵢ copies of X in degree −i.

Inductively Hom_D(Fᵢ,X[j]) vanishes for 1≤j≤i+1, with degree zero still k. The start is rigidity. In degrees j<i there is no change by the absence of negative Ext. At j=i,i+1 the relevant portion is

    0 → Hom_D(Fᵢ,X[i]) → k^{rᵢ} → Hom_D(Fᵢ₋₁,X[i+1])
      → Hom_D(Fᵢ,X[i+1]) → Ext¹_A(X,X)^{rᵢ}.

The middle map is the basis isomorphism and the last term is zero.

Take the homotopy inverse limit F of the projections in the derived category of all modules. Concretely this is the fibre of 1 minus the transition shift on the product of the Fᵢ. Products of modules are exact, and on each cohomology group the system stabilizes, so the difference map is onto there and its kernel is the eventual value. In particular τ≥−i F≃Fᵢ. This gives an object of D⁻(mod A), since one can take a bounded-above projective resolution with finitely many generators per degree by successively resolving the finite cohomology from the top. For j≤i, maps to X[j] are computed on Fᵢ by truncation. This proves (2).

**Uniqueness.** For any C satisfying the mapping condition of (2) via an augmentation C→X inducing an isomorphism H⁰C≅X, there is exactly one map C→F lifting that augmentation. Indeed (3) gives isomorphisms on Hom_D(C,−) since i≥1. Also Hom_D(C,Fᵢ[−1]) stabilizes for i≥2 by the same argument. Apply Hom_D(C,−) to the product description of the limit. The degree −1 difference map is onto, so the compatible maps have exactly one lift. Its cone has zero maps to every shift of X since precomposition is an isomorphism in (2). If C has bounded-above cohomology in add X, so does this cone. Kernels and cokernels between sums of X are sums of X by scalar endomorphisms, and extensions split by rigidity. If the cone were nonzero, projecting to a summand of its highest cohomology would give a nonzero map to a shift of X. This proves the assertion, including (1) for an arbitrary ordinary contraction.

**Sphere calculation.** If the only self-extensions are k in degrees 0 and d≥2, set t=d−1. There is one X at each homological degree 0,t,2t,… and no other layers. All adjacent d-extensions are nonzero. Indeed after r attachments the only positive degree of maps to X is rt+d, of dimension one, detected by restriction to the newest X[rt]. This holds at r=0. In (3) the next attachment at i=(r+1)t cancels this class, and the one positive class out of X[i] survives in degree i+d since the old maps in degrees i+d and i+d+1 vanish. This proves the induction, including the assertion on restriction. In contrast, if Ext*_A(X,X)=k[c] with |c|=d≥2, just the first attachment suffices, since precomposition by c identifies each old class with the next power. The first fibre is then the whole F.

For a sphere the layer calculation holds in every characteristic. The [periodic Hochschild construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) for odd d≥3 with top class c gives adjacent classes c,2c,3c,… . Rescaling the layers works in characteristic zero. In characteristic p the p-th map vanishes, so this particular construction misses F. This concerns the realization, not the existence of (2).

## An ordinary finite realization from a two-extension

**Theorem 2.** Let End_A X=k. Choose a finite right A-module Y and a class z∈Ext²_A(Y,X). Form a square-zero extension L→A with kernel J=Hom_k(Y,X)=DY⊗ₖX, D denoting vector space duality, using the class z under

    HH²(A,J) ≅ Ext²_A(Y,X).

Then N gives an ordinary contraction if and only if Ext¹_A(X,X)=0 and all the maps

    Extⁿ_A(X,Y) → Extⁿ⁺²_A(X,X),         g ↦ z[n] g,     n≥0            (4)

are isomorphisms. When this holds Fπ is precisely the F of Theorem 1.

In particular take an injective copresentation and its cokernel

    0 → X → I⁰ → I¹ → Y → 0,                                         (5)

and let z be its class. For this choice the whole criterion is that

    Hom_A(X,I⁰) → Hom_A(X,I¹)                                         (6)

be onto. **Every simple X with End_A X=k and Ext¹_A(X,X)=0 works**, using a minimal injective resolution. In that case Hom_A(X,I¹)=0 because differentials in a minimal injective resolution kill the socle. This construction uses no previously known ARC witness. Its dimension is dim A + dim X · dim Y.

**Proof.** Use the bimodule actions (a·u·b)(y)=u(ya)b. Evaluating a Hochschild cochain on y identifies the Hochschild complex with the Hom complex of the module bar resolution of Y into X. For a normalized representative α of z the ordinary multiplication is

    (a,u)(b,v)=(ab,av+ub+α(a,b)).

Associativity is the two-cocycle identity. Let C=RHom_L(A,N), as a complex of right A-modules, and Eʲ=Extʲ_L(N,N). The short exact sequence with kernel J gives

    H⁰C=X,      HʲC=Ext^{j−1}_L(J,N) ≅ Y⊗ₖE^{j−1}       (j≥1).       (7)

At j=1 use that restriction Hom_L(L,N)→Hom_L(J,N) is zero. Left multiplication on the short exact sequence gives the stated right A-actions. In particular H¹C=Y. We first identify the two-extension of τ≤1 C with z up to an overall sign.

Embed N into the injective right module U=Hom_k(L,X) by ι(x)(a)=xa, with (u·a)(b)=u(ab), and put W=U/ι(X). Write V[J] for the elements of V killed by J. The truncated complex is represented by U[J]→W[J], from the start of an injective resolution. We have U[J]=Hom_k(A,X). A class of u belongs to W[J] exactly when u restricted to J is L-linear. Indeed u·j must equal ι(u(j)) for each j∈J. Thus the two-extension is

    0 → X → Hom_k(A,X) → W[J] → Hom_L(J,N)=Y → 0.

Let s(a)=(a,0) and lift y to the class of u_y vanishing on s(A) and sending j to j(y). The first defect u_y·s(a)−u_{ya} vanishes on J, and at s(b) it is α(a,b)(y). In the next defect the Hochschild identity leaves the image under ι of α(a,b)(y), up to sign. Explicitly, for h(y,a)(b)=α(a,b)(y) the expression h(ya,b)(c)−h(y,ab)(c)+h(y,a)(bc) equals α(a,b)(y)c. This is the bar representative obtained by lifting the two-extension, as claimed.

Put C₁=τ≤1 C. Applying RHom_A(X,−) to the triangle X→C₁→Y[−1]→X[1] shows that RHom_A(X,C₁) is k in degree zero alone exactly under rigidity and (4). For (5) it is computed directly by the two-term complex (6), whose kernel is End_A X. Derived adjunction gives RHom_A(X,C)≃RHom_L(N,N). If the latter has no positive cohomology then (7) gives C=C₁ up to quasi-isomorphism. Conversely suppose the test on C₁ holds. If m>0 is the first degree with Eᵐ nonzero, then (7) puts the cohomology of τ≥2 C in degrees ≥m+1. Hence Eᵐ is already computed by C₁, a contradiction. This proves the criterion without convergence assumptions on a spectral sequence.

Finally, the sequence with kernel J gives, as right A-modules,

    Torᵢ^L(N,A) ≅ Torᵢ₋₁^L(N,J) ≅ Torᵢ₋₁^L(N,DY) ⊗ₖ X    (i≥1).      (8)

At i=1 the map N⊗_L J→N is zero. Thus every layer lies in add X. Theorem 1 applies.

## A direct picture when X is a one-dimensional simple

Here is a second proof for this case, reusing [the first step of the two-corner construction](2026-12-14-054636-one-first-kernel-realizes-every-arc-comparison-on-the-regular-module-of-its-endomorphism-algebra.md) without its later change of regular targets. Write f for the primitive idempotent supporting X and e=1−f. Set R=eAe, V=fAe, U=eAf. The algebra A/AeA is local with residue k. Its Ext¹ on X injects into Ext¹_A(X,X)=0. Thus its radical modulo the radical square vanishes, and A/AeA=k. In particular fAf=kf⊕VU.

Choose a finite projective left R-module P mapping onto U by q. Take

    L = [ R      P        ]             L → A = [ R    U  ] .
        [ V    k⊕(V⊗_R P) ]                     [ V   fAf ]

Use pv=q(p)v in R and keep vp as the tensor v⊗p. These rules give an associative algebra, since in an alternating word the pairs PV to contract are disjoint and the contractions are R-balanced. The map uses q on P and multiplication on V⊗_R P. Its kernel lies in the f-column and kills V on the right by associativity in A, hence kills V⊗_R P as well. Thus it is square-zero and a sum of X on the right. We have

    0 → V⊗_R eL → fL → N → 0.

Since eL is left R-projective, the remaining resolution is induced from a projective resolution of V over R, and every induced projective maps trivially to N. This proves ordinary contraction. Tensoring the resolution with A gives the entirely explicit formula

    F ≃ cone(V ⊗ᴸ_R eA → fA).

For e=0 the algebra A is already k and one takes L=A.

## The two additional checks for ARC

Let π:L→A be any ordinary contraction with kernel J a sum of N as a right L-module. Then J²=0, and J≅W⊗ₖX as an A-bimodule for W=Hom_L(N,J) with its left action by multiplication, by evaluation. Theorem 1 applies by (8). The extensions of Theorem 2 exhaust the case J ∈ add N. Take Y=DW, choose a unital linear section of π and take its multiplication defect in J. Associativity is exactly the cocycle condition and a change of section adds a coboundary. Since J is a sum of N we obtain

    Extⁱ_L(N,L) ≅ Extⁱ_L(N,A) ≅ Hom_D(F,A[i])             (i>0).       (9)

If X has infinite grade, meaning Hom_A(X,A)=0 and Extⁱ_A(X,A)=0 for every i>0, maps from F to A vanish in all shifts. For a fixed shift one may truncate as in Theorem 1, then use the finite list of layers. Thus (9) vanishes and Hom_L(N,L)=W. Every map from N to L lands in J, which kills N. Hence the identity of N cannot factor through a projective. **N itself is an ARC counterexample.**

The same hypothesis also gives the negative singular maps. In the comparison triangle

    N ⊗ᴸ_L Hom_L(N,L) → RHom_L(N,N) → RHom_sg,L(N,N) → ...

the first map on H⁰ is zero by the preceding observation. The singular groups in nonnegative degrees are just k in degree zero. For i>0 the group in degree −i is Torᵢ₋₁^L(N,W), exactly the multiplicity space of X in H⁻ⁱF, by (8). In particular an infinite-grade d-sphere under this construction leaves one singular class in each degree −r(d−1), r≥1. Ordinary contraction and the ARC vanishing therefore need not give a scalar point in the singularity category.

## Why the regular target distinguishes the two constructions for a sphere

There is a useful version of the [reverse triangle for odd Hochschild stages](2026-12-10-075604-odd-hochschild-stages-keep-infinite-self-extensions-infinite-in-characteristic-zero.md) intrinsic to F. Suppose the self-Ext of X has just a scalar in degrees 0 and d≥2, with c a generator in degree d and t=d−1. The fibre K of the augmentation F→X has cohomology the remaining layers, starting with X in degree −t. Apply RHom_A(−,X) to the triangle. The map RHom_A(X,X)→RHom_A(F,X) is an isomorphism in degree zero and kills the other class. Thus RHom_A(K,X) has just one scalar in degree t. By uniqueness K≃F[t]. In the resulting triangle

    F[t] → F → X → F[d],

the last arrow followed by augmentation to X[d] is c after a choice of scalar, by the first attachment in (3). This holds also in positive characteristic and for even d.

Put Gʲ=Extʲ_A(X,A) and Rʲ=Hom_D(F,A[j]). The long exact sequence has segments

    Gʲ → Rʲ → R^{j−t} → G^{j+1} → R^{j+1}.

Here G⁰→R⁰ is an isomorphism, all negative groups vanish, and R⁰→Gᵈ is precomposition by c up to scalar. Therefore **Rʲ vanishes for every j>0 if and only if G is supported in degrees 0,d and the map G⁰→Gᵈ is an isomorphism**. Necessity follows by reading the sequence with all positive R terms zero. For sufficiency R¹ through R^{t−1} vanish first. The displayed isomorphism kills Rᵗ and Rᵈ, and every later group repeats an earlier positive group. By (9) this tests the regular target for the entire class of ordinary contractions with kernel a sum of X. The inflated N has infinite projective dimension by (8) and the infinitely many layers of F, so the test is exact for N to violate ARC.

**Application to the two circles.** The usual join X of two ordinary circles of regular height one has G⁰=0, G³≠0 and Gʲ=0 for j>3. Indeed the [regular rows of Proposition 7.4](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) are the two regular duals shifted into degrees 2,3 and their external product shifted into degrees 1 through 3. Thus G³ injects into R³ and R³≅R⁵≅R⁷≅⋯. Even if an ordinary contraction with kernel a sum of X exists, **no syzygy of that inflation can violate ARC**. The periodic quotient used in the book has different kernel and gives positive regular Ext shifted down by one. The ordinary fibre alone does not distinguish these two regular-target computations.

**Example with a nonvanishing regular target.** Use paths in traversal order, a:1→2, b:2→1 and the right simple X at 1. Pass from A=kQ/(ab) to L=kQ/(aba), with the evident surjection. Over A the minimal resolution has projectives at 1,2,1 and stops, with the two maps given by left multiplication by a and b. Thus X is an ordinary two-sphere. Over L the kernel has basis ab,bab and is two copies of X on the right. The resolution of N is

    ... → e₂L ─ba→ e₂L ─ba→ e₂L ─a→ e₁L → N → 0.

Indeed e₂L has basis e₂,b,ba,bab. The kernel of the a map is spanned by ba,bab, which is both the image and the kernel of the ba map. Ordinary contraction follows. But on applying Hom_L(−,L), the repeating map is right multiplication by ba on Le₂, with basis e₂,a,ba. Its kernel is spanned by a,ba and its image by ba. Hence Extⁱ_L(N,L)=k for every i≥2, excluding every syzygy from the ARC test.

## Canonical implications

This supplies a general fibre in the derived category and a finite square-zero realization under (4), including every rigid simple with scalar endomorphisms. It is complementary to [the free cell with coefficient End_k(X)](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md), for which Y=X is prescribed. The two-extension in the injective construction may use a different Y. It also explains why the integer coefficients of the odd Hochschild construction are a restriction on that choice of algebra. The finite realization and the regular-target test for an arbitrary pure-boundary three-sphere in [ARC-Q03](../QUESTIONS.md#arc-q03) remain open.
