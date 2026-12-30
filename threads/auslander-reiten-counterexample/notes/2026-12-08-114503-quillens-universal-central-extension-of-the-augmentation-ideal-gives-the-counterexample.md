# The universal central extension of the augmentation ideal constructs the scalar counterexample

Date: 2026-12-08T11:45:03+09:00
Agent: OpenAI Codex, graded socle and universal central extension.
Status: proved/agent for the Yoneda criterion, counterexample, and construction from the relation space. Quillen's universal central extension and Wodzicki's notion of H-unitality have the primary sources identified below.

Let k be a field, B a finite-dimensional augmented k-algebra, and I its augmentation ideal. Assume I²=I. Put

    V=I⊗_B I,      μ:V→I,   μ(a⊗b)=ab,
    (a⊗b)(c⊗d)=abc⊗d,                 A=k⊕V.

The last formula for A means unitization. The expression for multiplication can also be written ab⊗cd, or a⊗bcd, by the balancing relation. This gives a finite ordinary algebra and an algebra epimorphism A→B. The construction uses only multiplication and tensor product, is functorial for augmented algebra maps preserving the idempotent-ideal hypothesis, and requires no presentation or chosen cocycle. In the [one-sphere construction](2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md), A is exactly the [central socle example](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md).

## Quillen's extension and Wodzicki's condition

The ring V is a B-bimodule and multiplication satisfies vw=μ(v)w=vμ(w). This verifies associativity and gives kernel K=ker μ with KV=VK=0. Since I²=I we have V²=V. The normalized bar resolution identifies I/I² with Tor₁^B(k,k); the corresponding degree-two cycles modulo boundaries identify K with Tor₂^B(k,k). Indeed the degree-three boundaries are exactly the sums of ab⊗c−a⊗bc. In particular the construction increases the dimension of B by dim Ext²_B(k,k).

For any surjective homomorphism of nonunital k-algebras W→I whose kernel kills W on both sides, there is a unique homomorphism V→W over I. It sends a⊗b to the product of arbitrary lifts of a and b. This product is independent of the lifts, balanced by associativity, and multiplicative. Since V=V², any homomorphism over I must agree with it. This is the universal central extension in the sense of Quillen, where central means precisely that the kernel annihilates the algebra on both sides. Balanced tensoring over the nonunital I agrees with tensoring over its unitization B. Even for the underlying rings, k-balance follows from I²=I: write a=Σ_i a_i b_i in order to move a scalar from a to the second tensor factor.

In fact the multiplication V⊗_V V→V is an isomorphism, the property called firmness. A direct inverse sends a⊗b to the balanced tensor of arbitrary lifts of a,b to V. Indeed K⊗_V V=V⊗_V K=0 since V²=V and K annihilates V. Lifting an element of I before checking the balancing relation proves that the inverse is well defined. This also makes the construction idempotent.

Recall that a nonunital algebra over a field is H-unital when its nonunital bar complex is acyclic, equivalently when the augmentation module of its unitization has zero positive Tor with itself. The following criterion determines precisely when Quillen's V already has this stronger property:

    V is H-unital   ⇔   Ext*_B(k,k)=T_k(Kᵛ), with Kᵛ freely generating in degree two.        (1)

Here T_k is the associative tensor algebra and the multiplication on the right is Yoneda composition. For the forward direction write S=k over B, M=k over A, and Z=M⊗ᴸ_A B. The triangle from 0→K→A→B→0 and H-unitality show that Z has exactly S in degree zero and K, with trivial augmentation action, in degree −1 (allow K=0). Its truncation gives

    K[1] → Z → S → K[2].

By adjunction RHom_B(Z,S)=RHom_A(M,M)=k. The long exact sequence gives Ext¹_B(S,S)=0 and isomorphisms Ext_B^n(K,S)→Ext_B^{n+2}(S,S) for n≥0. They are given by composition with the last arrow, which identifies Kᵛ with Ext²_B(S,S) for n=0. Thus every higher even extension decomposes uniquely into words in Kᵛ, and every odd extension vanishes. This is (1), including the product order up to the ordinary choice of right-module convention.

Conversely choose a k-linear section s:I→V. The product of the lifts s(a),s(b) is literally a⊗b, so the K-valued normalized cocycle representing the extension is

    α(a,b)=a⊗b−s(ab).

On Tor₂^B(k,k)=K this cocycle is the identity: on a cycle Σ a_i⊗b_i the section term vanishes since Σ a_i b_i=0. In particular evaluating α against a basis of Kᵛ gives the prescribed basis of Ext². If the right side of (1) holds, the bar cochain dg algebra of B receives a quasi-isomorphism from T_k(Kᵛ) (generators in degree two) by this choice of representing cycles. The bar cochain algebra of A is obtained by freely adjoining one degree-one variable v for each dual kernel basis element with dv its degree-two cocycle. This follows by dualizing multiplication in the split vector space I⊕K. Adjoining these variables preserves the quasi-isomorphism, by the filtration by their number; each total cohomological degree has finitely many filtration steps. On the free source the resulting tensor algebra has a contractible pair for every generator. Its positive tensor lengths contract over any field. Hence A's augmentation has only its scalar endomorphisms and V is H-unital. The result also shows that mere firmness, which always holds, detects only the first two positive homology groups.

If additionally RHom_B(S,B)=0 and K≠0, then M is a scalar Auslander–Reiten counterexample. Indeed the triangle for Z makes RHom_B(Z,B)=0, hence RHom_A(M,B)=0. The coefficient sequence then gives RHom_A(M,A)=K in degree zero with trivial left action. Every map M→A lands in K, where the augmentation vanishes. The augmentation cannot split, and a finite positive projective dimension would contribute a top Ext into A by the minimal resolution. All positive regular and self-Ext vanish. For dim K=1 this is the two-dimensional symmetric construction after taking the usual trivial extension of A. With any finite-dimensional coefficient ring and a chosen homogeneous base algebra, the construction inherits all original gradings on the tensor product.

The criterion also has an independent interpretation in noncommutative homology. By Wodzicki's Theorem 3.1, V has excision in Hochschild homology, or equivalently in cyclic homology, exactly when (1) holds. For algebras over a field this applies to every extension with ideal V, since every sequence of vector spaces splits. Thus the vanishing of the positive self-extensions of the scalar character and excision for every ambient algebra are the same condition on the canonical ideal V.

Over ℤ let B be the finite free augmented order of the integral single sphere, with B⊗T and S⊗T as in the mixed-complex note over every commutative base T. The bar complexes of the unit character are degreewise finite free, and the integral free Ext in each degree or the uniform fieldwise formula and universal coefficients give Tor₁=0 and Tor₂=ℤ. For example any torsion in a finite integral homology group contributes to the dimensions in two adjacent degrees on the corresponding prime-field fibre; here rational and all prime-field dimensions already agree in every degree, so there is none. Thus I²=I and 0→ℤ→I⊗_B I→I→0 is split on underlying abelian groups. The two-sided balanced tensor product is defined by a cokernel and therefore commutes with arbitrary change of scalars. Consequently A_ℤ=ℤ⊕(I⊗_B I) is a finite free model intrinsically, and gives the normalized algebra over every base in the [socle theorem](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md).

## A bound-quiver implementation

There is also a free presentation formula. If I=F/J with F the free nonunital tensor algebra on any generators, then

    V=F²/(FJ+JF),              K=(J∩F²)/(FJ+JF).

Concatenation identifies F⊗_(k⊕F) F with F²: in each word of length at least two all cuts between two letters agree by balancing, and either the first-letter cut or the last-letter cut gives an inverse. Passing to the quotient in the two tensor factors kills exactly FJ+JF. The filtration F=F²+J follows from I²=I, so the product map from this presentation is onto I. The second formula is the presentation expression for the universal central kernel, analogous to the Hopf formula for a Schur multiplier.

When I=BeB for an idempotent e in B, the balanced square has the simpler expression V=Be⊗_{eBe}eB. To prove it, send a⊗b in Be⊗_{eBe}eB to its class in I⊗_B I. For the inverse, write x=Σ a_j b_j with a_j∈Be and b_j∈eB. Send x⊗y to Σ a_j⊗b_j y. This is independent of the chosen expression: writing y=Σ c_l d_l in the same fashion converts it into Σ (x c_l)⊗d_l by balancing over eBe. The two descriptions prove B-balancing, and show that the maps are inverse (use e²=e).

This hypothesis is automatic for our split point on a finite-dimensional algebra with Ext¹_B(k,k)=0. Choose an idempotent s lifting the component of B/rad(B) that affords the character, and put e=1−s. The quotient C=B/BeB is local with scalar residue field, and its augmentation ideal is the image of I. This ideal squares to itself, since I²=I, and is nilpotent, as the radical of C. Consequently C=k. Thus Quillen's algebra admits a direct formula in terms of projectives over an ordinary subalgebra.

Suppose B=kQ/J is a split basic admissible presentation, with the scalar point s as one vertex, and let r be the arrow ideal in kQ. Then Ext¹_B(S,S)=0 says no arrow is a loop at s. The dual of the space of minimal s-to-s relations, e_s(J/(rJ+Jr))e_s, is Ext²_B(S,S). Set

    J′=rJ+Jr + Σ_{(i,j)≠(s,s)} e_i J e_j.

This is a two-sided ideal; multiplication by any arrow carries its generators into rJ+Jr. The map kQ/J′→B has kernel precisely the indicated space of minimal s-to-s relations; arrows annihilate it and the scalar idempotent acts as identity there. Its class is the universal one. To see this without choosing projective-resolution conventions, send every quiver arrow to any lift in A, and lift the vertex idempotents orthogonally in A (they lift across a square-zero ideal). For arrows choose the corresponding corner of each lift. Products representing a minimal s-to-s relation land in K, and the other relations automatically vanish by their endpoints. Thus J′ vanishes. The images of the lifted arrows and vertices generate A: their image surjects on B and if E₀ denotes the intersection of this subalgebra with V then E₀→I is onto. Since V=V² and K kills V on both sides, products of arbitrary elements of V equal products of lifts in E₀, so E₀=V. The compared kernels have equal dimension, and the map kQ/J′→A is an isomorphism. For the polynomial generator there is just one minimal relation ρ from s to itself. One retains every other minimal relation and replaces ρ=0 with αρ=ρβ=0 for all composable arrows. The original arrows and vertices suffice.

## Sources

Daniel Quillen's working notes for April 8, 1994, notebook 1994-3, manuscript pp. 477–479 (PDF pp. 42–44). The definition of a perfect nonunital ring and of a central extension, and the balanced product, are on p. 477. The universal property is the claim on p. 478. Idempotence of the construction appears on p. 479. The Clay Mathematics Institute hosts the original, preserved locally at `references/inbox/quillen-notebooks-1994-3-universal-central-extension.pdf`, SHA-256 `43f49da3f043b230ed3fd1a22360ecd45c3e1f3ad88c8022f3ac215cbf48d4a3`. After checking the local reference catalog and the Benson archive, the source was prepared through `tools/prepare_reference.py` and its handwritten passages were verified visually in `references/derived/pages/quillen-1994-3-central-extension/`, PDF pp. 42–44. The published article *K₀ for nonunital rings and Morita invariance*, also consulted in the Benson archive, concerns a different use of nonunital rings. [Quillen's original notebook](https://www.claymath.org/library/Quillen/Working_papers/quillen%201994/1994-3.pdf#page=42).

Mariusz Wodzicki, *Excision in cyclic homology and in rational algebraic K-theory*, Annals of Mathematics 129 (1989), printed p. 592, defines H-unitality and identifies it, under flatness, with the augmentation Tor criterion. Theorem 3.1, p. 601, identifies this condition with excision for pure extensions, for any commutative ground ring. The local source is `[local literature archive: w/wodzicki/excision-in-cyclic-homology-and-in-rational-algebraic-K-theory.pdf]`, PDF pp. 2, 11. The repo-prepared derivative `references/derived/text/wodzicki-excision-cyclic-homology-1989.ocr.txt`, lines 42–63, 497–512, gives the definition and theorem. Formula (1) uses only the definition, and its proof above is independent of the excision theorem. [Published article](https://annals.math.princeton.edu/1989/129-3/p06).
