# Recurrence, flows and filtrations: the dynamics behind both kinds of ARC witness

Date: 2026-12-06T16:59:33+09:00
Agent: Claude (Fable 5.2). Five single-question subagents supplied the literature check, a comparison with the finite-field records, a scan of the self-orthogonal thread, an exact grading test and an exact computation of graded Tate groups.
Status: proved/agent unless a line says otherwise. Not owner-checked, not independently audited.

## 1. Summary

Call a finite-dimensional algebra Λ **graded-smooth** if it has a grading Λ=Λ₀⊕Λ₁⊕⋯ in non-negative degrees with gl.dim Λ₀<∞. Examples: B⋉K for gl.dim B<∞ and any bimodule K; trivial extensions T(B); skew dual numbers B⋉_σB; every quiver algebra with relations homogeneous for positive arrow weights. The radical-graded algebra gr Λ of **any** algebra Λ is graded-smooth, and Λ is a filtered deformation of it.

Over a graded-smooth algebra the singularity category is a discrete dynamical system: one smooth triangulated category Dᵇ(B) and one endofunctor F ([claim 166](../CLAIMS.md)). An ARC witness is an orbit that never returns to itself in positive degrees. So ARC there is a **recurrence** statement. This note collects the laws that force recurrence, and shows that the two known kinds of witness are the two ways around them.

| Law | Content | Source |
|---|---|---|
| 1. Normal form | A rigid module is gradable, and a graded module is an inflated complex. ARC fails for B⋉K iff Dᵇ(B) has a *wandering presilting orbit with return* (Theorem A). | claims 62, 82, 166; exact form new |
| 2. Conservation | The Euler characteristic of Tate cohomology in weight e is a matrix coefficient ⟨φᵉu,v⟩ of an invertible linear map (Theorem B). If Tate cohomology is finite, every weight has Euler characteristic 0. In general the weight series is one rational function, counted by Hom at t=0 and by tensor at t=∞ (Corollary 4.4). If the degree-zero algebra is singular, the law fails only through weight zero, by Tate cohomology over that algebra (Proposition 4.5). | vanishing: claim 179 ([note 164848](2026-12-06-164848-graded-interval-unfolding-internal-weight-laws-and-singularity-euler-obstructions.md), Theorem 4.1, whose proof also has the reciprocity in Hilbert-series form); orbit form and its proof new |
| 3. Flows | A rigid module is fixed by every connected group of automorphisms. Hence ARC holds for B⋉_σB for **every** automorphism σ, and whenever a power of K⊗ᴸ_B− is a twist followed by a shift [s], s≠−N (Theorem F). | new |
| 4. Filtrations | A filtered deformation cannot change the Euler characteristic of a **finite** Tate pattern. So an object with RHom_sg=k over any algebra has infinite Tate cohomology, or unbounded dual, over the radical-graded algebra (Theorem T). | new |

Consequences for the known examples (Section 7):

- **Type I witnesses** live over graded-smooth algebras. By Law 2 their Tate self-cohomology cancels in each weight, so it contains a class of negative odd degree. The smallest pattern is k[u]/(u²) with |u|=−1: an odd sphere of negative dimension. This is the graded-smooth Type I pattern.
- **Type II witnesses** have RHom_sg=k. By Law 2 their algebra is not graded-smooth (claim 179, for the 192 algebra). By Law 4 their graded shadow must be an infinite null pattern. For the 192 family it is Λ(c₃)⊗k[u₂] (claim 101), and the rule d(u)=c telescopes it across weights. So the polynomial fibre of the path fibration is forced, not chosen. Law 2 also fixes the weights: when the tensor side of the shadow is zero, every weight of the shadow has Euler characteristic 0, so c has weight 0 and u carries the weight. The record has weights 0 and 2. More generally a free null pattern with one differential is always the path fibration over a product of odd spheres and even Eilenberg–MacLane spaces, with an odd sphere of weight 0; the 3-sphere is the smallest case (Theorem R). Conversely every such pattern gives a witness as soon as a filtered deformation has the transgression as its first differential on generators, a finite linear condition (Theorem C). So the 192 mechanism is the case Z=S³ of a general one.
- **Both families have the same skeleton** (Section 7): a circle moved by a flow, frozen into the algebra; the join of two circles, a 3-sphere; a periodic point with a polynomial tail; then one of two exits. Type I cancels the tail by 1−qᵐ for a torus element q of infinite order. Type II cancels it by the integers m. This is why one needs an element of infinite order and the other characteristic 0.
- **A toy model from geometry** (Section 9): for a tilting algebra B of a smooth projective variety S, ARC for the trivial extension T(B) is recurrence of −⊗ω_S. It holds when ω_S or its inverse is ample, and for surfaces with a smooth anticanonical curve. On nine-point blow-ups of the plane the Serre functor rotates the anticanonical elliptic curve, and a non-torsion rotation gives modules with Ext¹=k and no higher self-extensions. No rigid object lives on such a rotated elliptic curve, anticanonical or not (Proposition 9.5).
- **Flows never give a witness** (Law 3). A point moved by a torus, such as V(λ) in step 1 of [the guide](2026-12-05-231808-why-arc-counterexamples-exist-a-guide-from-scratch.md), is never rigid: it keeps a first self-extension, and in characteristic 0 this is a Hochschild tangent class.
- **The same orbit breaks Boundedness** (Remark 3.5). The orbit of a type I witness is an infinite presilting sequence over the smooth base (claim 62; boundedness claims 95, 99). Where presilting objects are bounded, as over a hereditary base, the orbit must recur. This gives ARC for graded algebras Λ₀⊕Λ₁⊕Λ₂ with Λ₀ semisimple.

How the pathologies become constructions:

```text
type I    : a smooth category with an endofunctor F, and a wandering orbit with return   ⟶   witness over B⋉K            (Theorem A; Proposition 7.1 for twists)
type II   : a base Z, a graded pair with Yoneda algebra H*(Z×ΩZ), a transgressive deformation   ⟶   witness with RHom_sg=k   (Theorems R and C; Z=(S³)^m realized)
one-sided : forward wandering only   ⟶   self-orthogonal objects and their infinite families                              (Section 8)
joins     : reduced singular endomorphisms multiply, S̄(X₁*X₂)=(S̄₁⊗S̄₂)[−1]   ⟶   units, zeros, spheres of every dimension     (Theorem 8.6)
```

The production chain for type II. Each arrow is a general theorem; the source is given on the right. That the class c of the join is the value of a Hochschild class is Proposition 7.3 (signs not tracked). Corollary 7.5 puts the first three arrows together: two circles with zero tensor side, one moved by a flow, give a witness with no further input.

```text
a flow moves a point            ⟹  a circle: one tangent class, the value of a Hochschild class of degree 1      (Law 3, Theorem F; characteristic 0)
two circles, joined             ⟹  a 3-sphere: one class c of degree 3, the value of a Hochschild class η        (join theorem, note 2026-12-05-212508; Proposition 7.3)
a sphere class from HH³         ⟹  it can be killed: the extension twisted by η has d(u)=c                        (cubic removal, notes 2026-12-05-205146 and 2026-12-06-092647)
d(u)=c, zero tensor side        ⟹  an ARC witness with RHom_sg=k                                                  (Theorem C; claim 101 for S³)
one witness of this kind        ⟹  a witness from every self-orthogonal module with bounded dual, over any algebra (Proposition 8.2)
one witness of this kind        ⟹  by a join, a witness from every module with bounded dual and bounded self-extensions (Corollary 8.7)
```

The laws say that the chain has no shortcut: a circle alone is never a witness (Law 3); a finite pattern cannot be killed, so the polynomial tail is needed (Law 4); among free patterns only path fibrations occur, with the sphere in weight 0 (Theorem R, Law 2); and a join needs two factors of the same parity (Proposition 6.6). The first three arrows are from the records of other sessions; the last three and the laws are from this note.

The rule for joins (Section 8). For a module V let S̄(V) be the reduced singular endomorphism complex, the cone of k→RHom_sg(V,V). Then S̄(V₁*V₂)≃(S̄(V₁)⊗S̄(V₂))[−1], the rule for the reduced cochains of a join of spaces (Theorem 8.6; for external products of modules with RHom=k this is claim 52 of another session). Perfect modules are the unit (the empty space), type II witnesses are the zero (contractible), circles are circles, and a type I witness is a sphere of dimension −1. The join with a point is a cone: it has no ordinary self-extensions, whatever the module (Proposition 8.3). The inputs of the chain are natural: the mapping torus of any connected graded Frobenius algebra carries a circle (Proposition 7.6). These statements were checked by machine on twenty cases, in finite degree ranges.

What is forced in the type II row: the base has an odd sphere of weight 0 (Theorem R); if the base is a join, both factors are spheres of the same parity, so the join of two circles is the smallest case (Proposition 6.6); and the deformation enters only through the transgression scalar (Corollary 6.7).

What stays specific to the examples is the first input in each row: an orbit for type I (one smooth algebra with such an orbit is known, Corollary 9.3), and a graded pair for a given base Z for type II (in this note only products of 3-spheres are realized; the join theorem gives sphere objects of every odd dimension, and claims 149 and 229 of other sessions treat their removal, by Hochschild deformations and by an ordinary algebra; neither was checked here).

## 2. Records and literature used

- [Claim 62](../CLAIMS.md) and its [note](2026-12-05-023650-auslander-reiten-for-square-zero-extensions-with-a-hereditary-derived-base.md): a witness over B⋉J is rigid, hence graded; weight truncation gives presilting iterates of J⊗ᴸ− with the return condition (2), far-apart vanishing (1) and zero Euler self-pairing. ARC for B piecewise hereditary or J left projective.
- [Claim 82](../CLAIMS.md): a one-sided presilting orbit with invertible counits gives an ARC counterexample over the same field, in another algebra.
- [Claim 166](../CLAIMS.md): D_sg(B⋉K) as an orbit category, with the colimit formula for Hom.
- [Note 161135](2026-12-06-161135-the-euler-characteristic-of-a-stabilized-orthogonal-orbit.md): Euler characteristic zero for orthogonal orbits of a module.
- Claims 178 and 179, [note 164848](2026-12-06-164848-graded-interval-unfolding-internal-weight-laws-and-singularity-euler-obstructions.md): graded singularity Euler duality (Theorem 4.1), a negative odd class for every gradable witness and non-gradability of the 180, 192, 205, 207 algebras (Corollary 4.3), weight law for transgressions (Theorem 3.1), cyclic covers. Written in parallel with this note by another agent; the overlap with Section 4 was found afterwards and is credited there.
- [Claim 101](../CLAIMS.md): filtered deformations of the radical-graded 192 pair, with Yoneda algebra k[u₂]⊗Λ(c₃) on the graded side.
- [Claim 102](../CLAIMS.md): for the mark N of the 192 algebra, RHom(N,N)=k and RHom(N,Λ)⊗ᴸN=0 are the hypotheses of the symmetric transfer. The [deformation weights](../../../results/auslander-reiten-counterexample/arc-192-deformation-weights.md) record the internal degrees −2 and 0 of the classes u and c of the quadratic mark. Both are used in the application in Section 4.
- The type I family: [claim 58's note](2026-11-28-155726-graded-dual-numbers-from-regular-kronecker-modules.md) (triangular cone, two twists, degrees 3−d and d+1), the [fourth-root twist construction](2026-10-07-205211-quartic-twist-arc-construction.md), Sections 1–2 (seed, tensor square, polynomial self-extensions, scaling twists), and the [finite-interval note](../../boundedness-counterexample/notes/2026-12-02-212456-finite-interval-counterexample.md) (the 5376 algebra is graded with degree-zero part ℚ⁸).
- [Boundedness claims 1, 95, 99](../../boundedness-counterexample/CLAIMS.md): finite-pd Boundedness is equivalent to the absence of oversized presilting objects; the translates of the type I witness are an infinite presilting family in a graded singularity category; a counterexample to Boundedness of finite global dimension.
- arXiv:2609.08679v1 (ARC for split algebras with radical cube zero), filed locally; read only in its abstract and Section 3, used as a pointer in Remark 3.5.
- Literature (checked by a subagent in the sources): rigid modules over graded algebras are gradable, Amiot–Oppermann arXiv:1010.1129v1, Corollary 4.5 (k algebraically closed, any characteristic). Quasi-Veronese and Beilinson algebras, Minamoto–Yamaura arXiv:1710.01469v1, §2.4. Keller, *On triangulated orbit categories*, §7.1 computes Hom in the orbit of a bimodule functor. The subagent found no statement of the weight Euler law in the literature; for symmetric algebras Tate duality gives only χ_e+χ_{1−e}=0.
- A scratch computation by a subagent, exact over ℚ and not a durable record: bigraded Ext and Tate groups of the quadratic 192 mark in weights −14 to 12. It is quoted only in the application in Section 4.

New in this note: the exact criterion Theorem A(2) with its T(B) form; Theorem B, Corollary 4.4 (its Hom–tensor form is already in the proof of claim 179, see the credit there) and Proposition 4.5; Theorem F; Theorem T; Theorem R, part (2) (part (1) is classical); Theorem C, which extends the sufficiency half of claim 101 from the 3-sphere to all free patterns; Theorem G, Example 9.2, Corollary 9.3 and Proposition 9.5; the reading in Section 7. Remarks 3.5 and 6.2 restate recorded or standard material in the language of the note.

## 3. Law 1: the dynamical system

k is a field, algebras are finite-dimensional, modules are finite-dimensional left modules, D_sg(Λ)=Dᵇ(mod Λ)/perf Λ with morphisms Hom_sg. Let B have finite global dimension, K be a B-bimodule, Λ=B⋉K, and

```text
Φ = K ⊗ᴸ_B − ,      F = Φ[1]      on Dᵇ(mod B).
```

A complex X of B-modules is *inflated* to Λ by letting K act by zero. For a bounded complex P of projective B-modules, the exact sequence 0 → K⊗_B P → Λ⊗_B P → P → 0 gives a triangle in D(Λ), natural in X∈Dᵇ(mod B):

```text
ΦX → Λ⊗ᴸ_B X → X → FX,       θ_X : X → FX.                              (3.1)
```

The middle term is perfect, so θ_X is an isomorphism in D_sg(Λ). Write θ^{(i)}: X → FⁱX for the i-fold composite.

**Proposition 3.1 (ordinary extensions).** For X,Y in Dᵇ(mod B),

```text
Hom_{D(Λ)}(X,Y[n]) = ⊕_{i≥0} Hom_B(FⁱX, Y[n]),        (fᵢ) ↦ Σ fᵢ∘θ^{(i)}_X ,
```

a finite sum for each n. Composition is (g,f) ↦ g∘Fʲ(f) for g of index j.

*Proof.* Apply Hom_Λ(−,Y[n]) to (3.1). Since Hom_Λ(Λ⊗ᴸ_B X,Y[n])=Hom_B(X,Y[n]), the map from Hom_Λ(X,Y[n]) is restriction to B, and it is split by inflation. So Hom_Λ(X,Y[n])=Hom_B(X,Y[n])⊕Hom_Λ(FX,Y[n])∘θ_X. Iterate. The remainder Hom_Λ(F^N X,Y[n]) vanishes for large N: Φ is right t-exact, so F^N X lies in degrees ≤ b−N, and Y[n] is bounded below. The composition rule is naturality of θ. ∎

**Proposition 3.2 (singular extensions; claim 166).** For X,Y in Dᵇ(mod B),

```text
Hom_sg(X,Y[n]) = ⊕_{e∈ℤ} H^n_e(X,Y),      H^n_e(X,Y) = colim_r Hom_B(F^{r+e}X, F^rY[n]),
```

the colimit along F. H^n_e is the part of weight e: with B in degree 0 and K in degree 1 it equals Hom_{D_sg^ℤ(Λ)}(X(e),Y[n]), where M(1)ᵢ=Mᵢ₊₁.

*Proof.* In a Verdier quotient, Hom(X,Y) is the filtered colimit of Hom(X,Y′) over maps Y→Y′ with perfect cone. The sequence Y → FY → F²Y → ⋯ of maps θ is cofinal: for Q perfect, Hom_{D(Λ)}(Q,F^rY)=0 for large r, because F^rY lies in degrees ≤ b−r. So Hom_sg(X,Y[n])=colim_r Hom_Λ(X,F^rY[n])=colim_r ⊕_{i≥0}Hom_B(FⁱX,F^rY[n]) by Proposition 3.1, and the transition map sends the summand (i,r) to (i+1,r+1) by F. Sort by e=i−r. In the graded category (3.1) reads ΦX(−1) → Λ⊗ᴸX → X, so X(1)≅FX. ∎

**Proposition 3.3 (the dual and the return).** Consider

```text
(D1)   F : Hom_B(FⁱX, Z[n]) → Hom_B(F^{i+1}X, FZ[n]) is bijective for all i≥0, n∈ℤ, Z∈Dᵇ(mod B).
```

1. It suffices to test Z=B.
2. F has a left adjoint F^L, and (D1) says that the counit F^L F^{i+1}X → FⁱX is an isomorphism for all i≥0: the left adjoint returns the forward orbit.
3. RHom_Λ(X,Λ) is bounded if and only if (D1) holds for F^N X for some N.
4. If (D1) holds for X, then H^n_e(X,Y)=Hom_B(FᵉX,Y[n]) for e≥0 and H^n_e(X,Y)=Hom_B(X,F^{−e}Y[n]) for e<0, and Extⁿ_Λ(X,Y) → Hom_sg(X,Y[n]) is the inclusion of the summands e≥0.

*Proof.* (1) Both sides are exact in Z and B generates. (2) K is perfect as a right B-module, so F^L=K^∨⊗ᴸ_B−[−1] exists; under Hom(FU,FZ)=Hom(F^LFU,Z) the map F is composition with the counit. (4) The colimit is constant from the first term on. (3) Λ is the extension 0→K→Λ→B→0 of inflated modules with class θ_B: B→FB=K[1]. The connecting map Extⁿ_Λ(X,B) → Extⁿ_Λ(X,FB) is composition with θ_B, which in the description of Proposition 3.1 sends the summand i to the summand i+1 by F. So Ext*_Λ(X,Λ) is built from Hom_B(X,K[*]) and the kernels and cokernels of F: Hom_B(FⁱX,B[n]) → Hom_B(F^{i+1}X,FB[n]). Both groups vanish unless n≥i−b, so the i-th kernel and cokernel live in degrees ≥ i−b−1. Hence the dual is bounded iff they vanish for large i. ∎

This is the form in which claims 62, 82 and note 161135 use the return condition.

**Theorem A (normal form).** Let B have finite global dimension, K be a B-bimodule, Λ=B⋉K.

1. (Claim 62.) Every Λ-module M with Ext¹(M,M)=0 is gradable, and every graded Λ-module is isomorphic in D_sg^ℤ(Λ) to a twist of an inflated complex X∈Dᵇ(mod B).
2. ARC fails for Λ if and only if there is X≠0 in Dᵇ(mod B) with (D1) and

```text
(W1)  Hom_B(FⁱX, X[n]) = 0   for i≥0, n>0,
(W2)  Hom_B(X, FʲX[n]) = 0   for j>0, n>0.
```

3. For Λ=T(B), F=ν[1] with ν the Serre functor, the criterion reads: there is X≠0 such that **RHom_B(FⁱX,X) lives in degrees −1 and 0 for every i≥0**.
4. Let Λ′ be any graded-smooth algebra with degrees in [0,m], and ℓ≥max(m,1). Let ∇ be the algebra of upper triangular ℓ×ℓ matrices with (r,s) entry Λ′_{s−r} and Δ the bimodule of matrices with (r,s) entry Λ′_{ℓ+s−r}. Then gl.dim ∇<∞, mod^ℤ Λ′ ≃ mod^ℤ(∇⋉Δ) by M ↦ M^{[ℓ]}, (M^{[ℓ]})_d=⊕_{0≤r<ℓ}M_{ℓd+r}, and if M is a graded ARC witness over Λ′ then M^{[ℓ]} is an ARC witness over ∇⋉Δ. So ARC for square-zero extensions of smooth algebras implies ARC for graded-smooth algebras.

*Proof.* (1) Gradability: Amiot–Oppermann over an algebraically closed field, and the descent lemma cited in claim 62 over any field. For the second statement, let M be a bounded complex of graded modules with cohomology in internal degrees [a,b]; after truncation M itself lives in [a,b]. Let P→M_a be a bounded projective resolution of its degree-a part over B. Then Λ⊗_B P(−a) is perfect, maps to M, and the cone has cohomology in internal degrees [a+1,max(b,a+1)]. Repeat until one internal degree is left; K acts by zero on such a complex.
(2) Let M be a witness and X₀ as in (1). Bounded dual is invariant under isomorphism in D_sg, so X=F^N X₀ satisfies (D1) for some N, and X≅M up to shift in D_sg. By claim 103, Hom_sg(M,M[n])=Extⁿ(M,M)=0 for n>0, and by Proposition 3.3(4) this is (W1) and (W2); X≠0 because M is not perfect. Conversely, given X, the dual RHom_Λ(X,Λ) is bounded by (D1), and End_B(X) embeds in End_sg(X), so X≠0 in D_sg. A high syzygy M of X is then a module with Ext^{>0}(M,Λ)=0, not projective, and Extⁿ(M,M)=Hom_sg(X,X[n])=0 for n>0 by claim 103.
(3) F is an equivalence, so (D1) holds. Serre duality gives Hom(X,FʲX[n])=D Hom(F^{j−1}X,X[−n−1]), so (W2) says Hom_B(FⁱX,X[m])=0 for i≥0, m≤−2.
(4) Graded Λ′-modules are modules over the ℤ-indexed matrix algebra (Λ′_{j−i}). Group the index set into blocks of length ℓ; the block algebra has degree-0 part ∇, degree-1 part Δ and nothing else, because an entry two blocks away has degree at least ℓ+1>m (Minamoto–Yamaura §2.4). ∇ is triangular with diagonal blocks Λ′₀. The free module ∇⋉Δ corresponds to ⊕_{0≤r<ℓ}Λ′(−r), so Ext*(M^{[ℓ]},∇⋉Δ)=Ext*_{Λ′}(M,Λ′), and Ext*(M^{[ℓ]},M^{[ℓ]}) is the part of Ext*_{Λ′}(M,M) of weights divisible by ℓ. ∎

**Corollary 3.4 (graded-smooth Type I orbits).** A graded-smooth algebra with a graded witness induces a wandering presilting orbit. So it is graded-smooth. Theorem A(4) gives a ℚ-algebra B of finite global dimension and a bimodule K such that ARC fails for B⋉K, and Theorem A(2) gives a wandering presilting orbit with return in Dᵇ(B). Note 164848 records Tate self-cohomology k[u]/(u²), |u|=−1, in weight 0 for this witness (the case j=−1 of claim 58). So the orbit object has self-Hom k⊕k[1] in Dᵇ(B).

**Remark 3.5 (one orbit, two conjectures).** Let X satisfy (D1). Then (W1) and (W2) together say that

```text
Hom_B(FⁱX, FʲX[n]) = 0     for all i,j≥0 and n>0,
```

because (D1) identifies this group with Hom_B(F^{i−j}X,X[n]) for i≥j and with Hom_B(X,F^{j−i}X[n]) for i<j. So each finite part T_N=⊕_{i≤N}FⁱX of the orbit of a witness is a presilting object of Kᵇ(proj B)=Dᵇ(mod B). For X≠0 the objects FⁱX are nonzero by Proposition 3.3(2). If X has amplitude a, then RHom_B(FⁱX,FʲX)=0 for i−j>a (Proposition 8.1 and (D1)). So X, F^{a+1}X, F^{2(a+1)}X, … have no common direct summand, and T_N has more than N/(a+1) indecomposable summands. By Corollary 4.2 the classes [FⁱX] span an isotropic subspace of K₀(B).

Claim 62 records these properties. They are the bridge to the Boundedness Conjecture. Its finite projective dimension form is equivalent to: for every algebra A, a presilting object of Kᵇ(proj A) has at most |A| indecomposable summands ([boundedness claim 1](../../boundedness-counterexample/CLAIMS.md), over an algebraically closed field). Boundedness claims 95 and 99 build counterexamples from the type I algebra. In the language of this note:

- **A type I witness is an infinite presilting sequence over the smooth base.** So when ARC fails over a graded-smooth algebra, Boundedness fails over an algebra of finite global dimension. One wandering orbit gives both.
- **A base with bounded silting theory forces recurrence.** If the presilting objects of Dᵇ(mod B) have a bounded number of indecomposable summands, then ARC holds for B⋉K for every bimodule K. Over a hereditary algebra the summands of a presilting object are shifted exceptional modules and can be ordered into an exceptional sequence, so there are at most |B| of them. Claim 62 proves ARC for all piecewise hereditary B.
- **Graded Loewy length three.** Let Λ=Λ₀⊕Λ₁⊕Λ₂ be a graded algebra with Λ₀ semisimple. In Theorem A(4) with ℓ=2 the base ∇ consists of the 2×2 matrices with diagonal entries in Λ₀, upper right entry in Λ₁ and lower left entry 0. It is the separated algebra of Λ₀⋉Λ₁, and it is hereditary. So ARC holds for Λ. The preprint arXiv:2609.08679v1 states ARC for every split algebra with J³=0, graded or not, and its proof also passes through a hereditary separated algebra (abstract and Section 3 read in the TeX source; the proofs were not checked here). So over a semisimple Λ₀ a wandering orbit needs degrees up to 3 at least, and a base ∇ that is not piecewise hereditary.

## 4. Law 2: conservation as recurrence

Let V=K₀(Dᵇ(mod B))⊗ℚ with Euler form ⟨x,y⟩=Σ(−1)ⁿ dim Hom_B(X,Y[n]) and let φ be the map induced by F. For X with (D1) and any Y put χ_e(X,Y)=Σ_n(−1)ⁿ dim H^n_e(X,Y). By Proposition 3.3(4) the sum is finite, χ_e=⟨φᵉx,y⟩ for e≥0 and χ_e=⟨x,φ^{−e}y⟩ for e<0.

**Theorem B (weight Euler law, recurrence form).** Let X satisfy (D1). There are a φ-stable subspace U⊂V on which φ is invertible, u∈U and v∈V with

```text
χ_e(X,Y) = ⟨ φᵉu , v ⟩      for all e∈ℤ.
```

So e ↦ χ_e(X,Y) satisfies a two-sided linear recurrence q₀χ_e+⋯+q_dχ_{e+d}=0 with q₀≠0≠q_d and d≤rank K₀(B). If χ_e=0 for all large e, or for all small e, then χ_e=0 for all e.

*Proof.* (D1) gives ⟨φ^{i+1}x,φz⟩=⟨φⁱx,z⟩ for i≥0 and all z. Let m be the multiplicity of 0 in the characteristic polynomial of φ. Then φ is invertible on im φᵐ, hence on U=span{φⁱx : i≥m}, and ⟨φu′,φz⟩=⟨u′,z⟩ for all u′∈U. Put u=φᵐx, v=φᵐy. For e≥0, ⟨φᵉu,v⟩=⟨φ^{e+m}x,φᵐy⟩=⟨φᵉx,y⟩. For e=−j<0, ⟨x,φʲy⟩=⟨φᵐx,φ^{m+j}y⟩=⟨φʲ(φ^{−j}u),φʲv⟩=⟨φ^{−j}u,v⟩. The recurrence comes from the minimal polynomial of φ on U. ∎

**Corollary 4.1 (finite Tate cohomology is null in every weight).** Let X have bounded dual and Hom_sg(X,Y[n])=0 for large n. Then χ_e(X,Y)=0 for every e. By Theorem A(4) the same holds for graded objects over every graded-smooth algebra.

*Proof.* Replace X by F^N X, which shifts weights, to get (D1). Hom_B(FⁱX,Y[n])=Hom_B(ΦⁱX,Y[n−i]) vanishes for n<i−c by t-exactness, and it is a summand of Hom_sg(X,Y[n]), which vanishes for n>n₀. So χ_i=0 for i>n₀+c. Apply Theorem B. ∎

This is the Euler vanishing of claim 179 (note 164848, Theorem 4.1(2)), proved there by Hilbert series over any field. The present proof explains it as recurrence: the Euler form is invariant under F on the orbit, the Grothendieck group has finite rank, so what the orbit does at weight 0 it does again at arbitrarily large weights. It extends the self-pairing statements of claims 62, 103, 115 and note 161135 to all pairs of complexes and all weights, and it gives information without any vanishing: for X=Y=k over k[ε]/(ε²), χ_e=(−1)ᵉ.

**Corollary 4.2.** If X∈Dᵇ(mod B) satisfies (D1) and (W1), then χ_B(FᵃX,FᵇX)=0 for all a,b≥0. For T(B) and X as in Theorem A(3): dim Hom_B(FⁱX,X)=dim Hom_B(FⁱX,X[−1]) for every i≥0. If every nonzero X with Hom_B(X,X[n])=0 for n>0 has χ_B(X,X)≠0, then ARC holds for B⋉K for every K.

**Remark 4.3 (in the language of spaces).** Read Tate self-cohomology as the cohomology of a space, as in the guide. Over a graded-smooth algebra a space with finite total cohomology has Euler characteristic 0 in each weight. Circles, tori and odd spheres pass, of positive or negative dimension. Even spheres and a contractible space do not. Products and joins respect this: χ(X∗Y)=χ(X)+χ(Y)−χ(X)χ(Y). A type I witness is an odd sphere of negative dimension. A contractible total space needs an operation that leaves the graded-smooth world.

**Corollary 4.4 (the weight series; reciprocity).** Let X have bounded dual, and let u, v be as in Theorem B for F^N X and F^N Y with N large (the groups H^n_e do not change). Put

```text
P₊(t) = Σ_{e≥0} χ_e(X,Y) tᵉ ,      P₋(t) = Σ_{e<0} χ_e(X,Y) tᵉ ,      Z(t) = ⟨ (1−tφ)⁻¹u , v ⟩ .
```

Then Z is a rational function with Z(∞)=0, whose poles are inverses of nonzero eigenvalues of φ. P₊ is its expansion at t=0, and −P₋ is its expansion at t=∞. So the two-sided weight series of Tate cohomology is zero as a rational function, and the negative weights are determined by the positive ones. Corollary 4.1 is the case of a Laurent polynomial: then Z=0.

*Proof.* φ is invertible on U. Σ_{e≥0}⟨φᵉu,v⟩tᵉ=⟨(1−tφ)⁻¹u,v⟩, and Σ_{j≥1}⟨φ^{−j}u,v⟩t^{−j}=⟨(tφ−1)⁻¹u,v⟩=−Z(t), expanded in t⁻¹. ∎

Examples. For X=Y=k over k[ε]/(ε²): Z=1/(1+t). For T(B), φ=−[ν] is the Coxeter transformation of B (in one of the usual conventions), so the poles are inverse eigenvalues of the Coxeter transformation. By Proposition 3.1 the weight series of Ext*_Λ(X,Y) is ⟨(1−tφ)⁻¹x,y⟩, and it differs from Z by a polynomial when the dual is bounded, because Ext and Tate cohomology agree in weights ≥N. For a graded Yoneda algebra k[u]⊗Λ(c), with u of even degree and weight a>0 and c of odd degree and weight b, it is (1−tᵇ)/(1−tᵃ)=1+Σ_{m≥1}(t^{ma}−t^{(m−1)a+b}), whose poles are roots of unity. This is the form used in Section 6: the pairs uᵐ, uᵐ⁻¹c cancel and 1 remains.

For a rational function R write δ(R) for its expansion at 0 minus its expansion at ∞, a two-sided formal series; δ of a Laurent polynomial is 0, and the corollary says that the two-sided weight series is δ(Z). The same holds over every graded-smooth algebra in its own weights: for graded X with bounded dual and graded Y, the series Σ_e χ_e(X,Y)tᵉ is δ(R) for one rational function R. To see this take ℓ larger than twice the widths of X and Y. For each residue r mod ℓ there are twists of X and of Y that each fit in one block of ℓ consecutive degrees and whose weights differ by r mod ℓ. Apply Theorem A(4) and the corollary to these ℓ pairs; a twist multiplies the function by a power of t, and the quasi-Veronese replaces t by t^ℓ. Ext and Tate cohomology agree in all large weights, as in the examples above.

**Hom–tensor form.** Let X have bounded dual X*=RHom_Λ(X,Λ), with cohomology in degrees ≤d. The cone of the evaluation map X*⊗ᴸ_ΛY → RHom_Λ(X,Y) computes RHom in D_sg(Λ). (The cone vanishes for perfect Y, so Y may be replaced by ΩᵐY[m]; X*⊗ᴸ_ΛΩᵐY[m] has cohomology in degrees ≤d−m; and Hom_sg(X,Y[n])=colim_m Hom_{D(Λ)}(X,ΩᵐY[m+n]).) The map is homogeneous. Let R_Ext be the rational function whose expansion at 0 is the weight series of RHom_Λ(X,Y); for Λ=B⋉K it is ⟨(1−tφ)⁻¹x,y⟩. Then

```text
Σ_e χ_e( RHom_Λ(X,Λ) ⊗ᴸ_Λ Y ) tᵉ   =   the expansion of R_Ext at t=∞ .
```

Indeed R_Ext=Z+L with L a Laurent polynomial, and the series of the tensor side is the series of RHom minus the series of Tate cohomology, that is (exp₀Z+L)−δ(Z)=L+exp_∞Z. So Hom is counted at t=0 and tensor at t=∞, by one rational function. Check: for X=Y=k over k[ε]/(ε²), X* is k in weight −1 and Tor_j(k,k) has weight −j, so the left side is Σ_{j≥0}(−1)ʲt^{−1−j}, the expansion of 1/(1+t) at ∞. A second check: for X=Y=k over k[x]/(x³) with x of weight 1, the Hom side is Σ_j(t^{3j}−t^{3j+1})=1/(1+t+t²), X* is k in weight −2, and the tensor side is t⁻²Σ_j(t^{−3j}−t^{−3j−1}), the expansion of 1/(1+t+t²) at ∞.

Credit. The Hom–tensor form is proved directly in Steps 2 and 3 of the proof of Theorem 4.1 of note 164848 (claim 179), by Hilbert series, over any field and any graded-smooth algebra: both sides are expansions of H_X(t⁻¹)ᵀC(t⁻¹)⁻ᵀH_Y(t), where t there is t⁻¹ here. That note uses it for the vanishing statement. So the reciprocity of Corollary 4.4 is the general case of that argument, and the two proofs agree. What the orbit proof adds is the formula Z=⟨(1−tφ)⁻¹u,v⟩, the poles and the recurrence.

**Application (the weight of the degree-three class in a type II shadow).** First a general consequence of the Hom–tensor form. If the tensor side RHom_Λ(X,Λ)⊗ᴸ_ΛY is zero, then R_Ext=0, so χ_e(RHom_Λ(X,Y))=0 in every weight e, also when Ext*_Λ(X,Y) is infinite-dimensional. If the tensor side is finite-dimensional, both sides have the same weight series, a Laurent polynomial. For X=Y≠0 with zero tensor side, weight 0 contains the identity, so X has a self-extension of odd degree and weight 0. The weight-0 part of Ext*_Λ(X,X) is the self-extension algebra of X in the category of graded modules. So a graded object with bounded dual and zero tensor side over a graded-smooth algebra is never exceptional in Dᵇ(mod^ℤΛ): its graded self-extensions have Euler characteristic 0. The simplest possibility is k⊕k[−d] with d odd, a spherelike object of odd dimension. The quadratic mark of the 192 family is of this kind with d=3 (by the recorded weights).

Let (B,Y) be a graded pair as in claim 101: B₀ split semisimple, Ext*_B(Y,Y)=k[u]⊗Λ(c) with |u|=2 and |c|=3, and Extⁱ_B(Y,B)=0 for i>2. Let a and b be the weights of u and c, the negatives of the internal degrees α and β in claim 101's note. For the mark treated there α≤−2 and α<β. Also β≤0, because the third minimal projective is generated in degrees ≥3 and the mark vanishes above degree 3. So assume 0≤b<a. The weight series of Ext is (1−tᵇ)/(1−tᵃ). So the tensor side RHom_B(Y,B)⊗ᴸ_BY has the weight series

```text
Σ_{m≥1} ( t^{b−ma} − t^{−ma} ) ,
```

and the two-sided weight series of Tate cohomology is Σ_{m∈ℤ}(t^{ma}−t^{ma+b}), the same as for k[u,u⁻¹]⊗Λ(c).

- If b=0 all these series vanish. Then uᵐ and uᵐc have the same weight ma, and each of these weights of the Yoneda algebra is a 3-sphere k⊕k[−3].
- If b≠0 the tensor side is not zero. It has at least an even class in each weight b−ma and an odd class in each weight −ma, m≥1.

So if the tensor side of the shadow is zero, then b=0: the polynomial class carries the weight, the degree-three class has weight zero, and the differential d(u)=c lowers the weight by a. The law forces this.

The record agrees. For the quadratic limit of the 192 algebra and its mark, the recorded internal degrees are α=−2 and β=0 ([deformation weights](../../../results/auslander-reiten-counterexample/arc-192-deformation-weights.md)), so (a,b)=(2,0). A scratch computation of this session (exact over ℚ, not a durable record) found in addition that the minimal graded resolution of the mark is linear up to homological degree 18, and that the Tate groups have the dimensions of Ext in every weight from −14 to 12 and in every degree. So there is no Tate class of negative weight or negative degree in this range. An ungraded check with another engine agrees for Tate degrees ≥−6. By the long exact sequence of the cone, the tensor side is then zero in these weights. For the 192 algebra itself RHom(N,N)=k and the tensor side is zero (the hypotheses used in claim 102). So in the recorded type II family the tensor side is zero after the deformation, and before it at least in the computed weights. Only the Hom side telescopes, from a 3-sphere in each weight 2m to k.

**The negative circle inside a type II shadow.** Assume that the tensor side of the shadow is zero, so that the bigraded Tate algebra of Y is k[u]⊗Λ(c). Let C be the cone of u: Y(a)[−2] → Y in the graded singularity category. Multiplication by u on k[u]⊗Λ(c) is injective with cokernel Λ(c), and u acts by zero on the cokernel. So the two long exact sequences give finite Tate cohomology for C, with one class in each of the bidegrees

```text
(degree, weight) = (0,0),  (3,b),  (−1,−a),  (2,b−a) :      the pattern Λ(c)⊗Λ(v),  |v|=−1,  weight of v = −a .
```

This is a 3-sphere times the pattern k[v]/(v²), |v|=−1, of a type I witness. So the polynomial tail of type II and the negative circle of type I are exchanged by the cone of the tail class, as k[u] and Λ(v) are exchanged by Koszul duality. Corollary 4.1 applies to C, and the four weights 0, b, −a, b−a cancel only if b=0. This is a second proof of the weight statement.

The case b≠0 is not known to occur. There a deformation to an object with RHom_sg=k would have to cancel the tensor side as well. The tensor side has its own spectral sequence, convergent because τ_{≤2}Hom_A(P,A)⊗_AP is finite-dimensional in each degree. The transposed rule pairs the weights −ma and b−(m+1)a and leaves the class of weight b−a, so a second pairing would be needed.

**Proposition 4.5 (a singular degree-zero algebra: the defect sits in weight zero).** In this statement Λ₀ is any finite-dimensional algebra, K is a Λ₀-bimodule of finite projective dimension on both sides, Λ=Λ₀⋉K with K in degree 1, and F=K⊗ᴸ_{Λ₀}−[1] on Dᵇ(mod Λ₀). For X∈Dᵇ(mod Λ₀) put Ind X=Λ⊗ᴸ_{Λ₀}X, generated in degree 0. Then D_sg^ℤ(Λ) has a triangle

```text
Ind X → X → FX(−1) → Ind X[1],
```

and for every W in D_sg^ℤ(Λ) with degree-zero part W₀,

```text
Hom_{D_sg^ℤ(Λ)}(Ind X, W) = Hom_{D_sg(Λ₀)}(X, W₀).
```

Hence, for inflated X and Y and with H^n_e(X,Y)=Hom_{D_sg^ℤ(Λ)}(X(e),Y[n]):

1. H^n_e(X,Y) ≅ H^n_{e−1}(FX,Y) for all n and all e≠0;
2. in weight 0 there is a long exact sequence ⋯ → H^n_{−1}(FX,Y) → H^n_0(X,Y) → Tateⁿ_{Λ₀}(X,Y) → H^{n+1}_{−1}(FX,Y) → ⋯;
3. if these groups are finite-dimensional in total, then χ₀(X,Y)−χ_{−1}(FX,Y)=Σ_n(−1)ⁿ dim Tateⁿ_{Λ₀}(X,Y).

*Proof.* Let P→X be a projective resolution over Λ₀. The exact sequence 0 → K⊗P(−1) → Λ⊗P → P → 0 of complexes of graded Λ-modules gives the triangle in Dᵇ(mod^ℤ Λ); its terms have bounded cohomology because K has finite flat dimension as a right module. Induction is left adjoint to W↦W₀ on bounded derived categories. Induction preserves perfect complexes, and so does W↦W₀, because (Λ(i))₀ is Λ₀, K or 0 and K is perfect as a left module. Adjoint functors that preserve the subcategories stay adjoint on the Verdier quotients. Apply Hom(−,Y(−e)[n]) to the triangle; (Y(−e))₀ is Y for e=0 and 0 otherwise. ∎

When gl.dim Λ₀<∞, Ind X is perfect and this is X(1)≅FX of Proposition 3.2, the source of Law 2. In general the grading shift and F differ only through weight zero, and the difference is Tate cohomology over the degree-zero algebra. In the picture of Open 5: the degree-zero algebra is the fixed locus of the grading torus, and in this setting it is the only source of a difference between X(1) and FX. Check: let Λ₀=k[x]/(x²), K=Λ₀, X=Y=k, so Λ=k[x,ε]/(x²,ε²). Tate cohomology of k over Λ₀ is k[s,s⁻¹] with |s|=1. Over Λ the Tate classes of weight 0 are the sᵃ with a≥0, and the classes of weight −1 are one in each degree ≤−1. The exact sequence in (2) splits k[s,s⁻¹] into these two halves.

**Checks.** (a) V(λ) over B⋉_σB: weight 0 is k⊕kτ, all other weights vanish. (b) The finite-field orbits of claims 87, 92, 93 have self-Hom in degrees {0,−1}, {0,3−2l}, {0,−5}, {0,−1,−3,−6}: all alternating sums are 0. A subagent checked every recorded pattern; it also found that none of these orbits has the return (D1) over a finite-dimensional algebra, which is exactly what the records name as missing for ARC over finite fields. (c) A subagent computed, exactly over ℚ, all arrow-weight gradings of the recorded presentations of the 192, 180, 205 and 207 algebras: every non-negative one has a loop of weight 0, so its degree-zero part has infinite global dimension. This agrees with claim 179. The scripts are scratch files, not a recorded result.

## 5. Law 3: flows

In this section k is algebraically closed. Over a perfect field extend scalars first.

**Proposition 5.1.** Let a connected linear algebraic group G act on Λ by algebra automorphisms. If Ext¹_Λ(M,M)=0 then M^g≅M for every g∈G.

*Proof.* G acts on the variety of d-dimensional modules and commutes with GL_d. By Voigt's lemma the orbit of M is open, so its closure is an irreducible component C. G is connected, so it preserves C and maps the open orbit of M to an open orbit in C. Two open orbits in an irreducible variety meet. ∎

For G=𝔾_m acting through a grading this is the first half of gradability. In characteristic zero there is an infinitesimal form (a Voigt-type tangent argument, sketched only): the differential of g ↦ M^g sends a derivation δ∈Lie(G) to the class δ_M∈Ext¹(M,M) of the guide, §3.6, and if M^g≇M for some g then δ_{M′}≠0 for some δ and some M′ in the G-orbit of M. So a point moved by a flow has a tangent class, and the class is the image of a class in HH¹(Λ). Hypothesis 2 of the guide's summary theorem (τ=δ_V) is therefore automatic for a point with one-dimensional Ext¹ that is moved by a flow.

**Theorem F (isotopically periodic dynamics).** Let Λ=B⋉K with gl.dim B<∞. Suppose there are a graded algebra automorphism g of Λ, N≥1 and s≠−N with Φ^N ≅ (twist by g|_B)∘[s] on Dᵇ(mod B). Then every Λ-module M with Ext¹(M,M)=0 satisfies M≅M[p] in D_sg(Λ) for some p≠0. Hence a non-projective M with Ext¹(M,M)=0 and Ext^{>0}(M,Λ)=0 has Extⁿ(M,M)≠0 for infinitely many n. In particular ARC holds for Λ.

Cases: B⋉_σB for every automorphism σ of B (N=1, s=0); T(B) for B fractionally Calabi–Yau, also twisted, of dimension s/N≠−1.

*Proof.* The group of graded automorphisms of Λ is algebraic, so some power g^t lies in its identity component. Twisting by a graded automorphism commutes with Φ (the automorphism acts on K compatibly) and with inflation, so Φ^{Nt}≅(twist by g^t)∘[st]. By Theorem A(1), M≅X in D_sg(Λ) for an inflated X. By (3.1), X≅F^{Nt}X=X^{g^t}[(N+s)t]. By Proposition 5.1, M^{g^t}≅M. So M≅M[(N+s)t]. If Ext^{>0}(M,Λ)=0 and M is not projective, then Extⁿ(M,M)=Hom_sg(M,M[n])≅End_sg(M)≠0 for all positive multiples n of |(N+s)t| (claim 103). ∎

So the functor "twist by an automorphism" never produces a witness, whatever the order of the automorphism: up to a finite power it is isotopic to the identity, and rigid objects do not see isotopies. (The type I family uses twists differently: two of them are compared inside a triangular algebra, Section 7.) A related use of gradings of rigid modules is the [Tachikawa result for quantum complete intersections](../../homological-implications/notes/2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md). A wandering rigid orbit needs a functor that is not of this kind: a Serre functor of a category that is not fractionally Calabi–Yau, a non-invertible bimodule such as a finite map of degree >1 (claims 165, 166), or a Frobenius twist.

## 6. Law 4: filtrations

Let Λ be any finite-dimensional algebra with a decreasing filtration Λ=F₀⊇F₁⊇⋯⊇F_{P+1}=0, F_pF_q⊂F_{p+q}, and let G=gr Λ, a graded algebra with G₀=Λ/F₁. A filtered module is a module M with a finite filtration such that F_pΛ·F_qM⊂F_{p+q}M; gr M is a graded G-module. The radical filtration F_p=rad^pΛ, F_pM=rad^pM is always available, and then G₀ is semisimple. Write Tateⁿ for Hom_sg(−,−[n]).

**Theorem T (filtered Euler law).** Assume gl.dim G₀<∞. Let M,N be filtered Λ-modules such that RHom_G(gr M,G) is bounded and ⊕_n Tateⁿ_G(gr M,gr N) is finite-dimensional. Then ⊕_n Tateⁿ_Λ(M,N) is finite-dimensional and

```text
Σ_n (−1)ⁿ dim Tateⁿ_Λ(M,N) = 0.
```

*Proof.* Step 1 (filtered resolutions). F₁ is nilpotent, so idempotents of G₀ lift, and every graded projective G-module is gr of a filtered projective Λe(c). Lifting generators shows: every filtered module has a strict filtered projective resolution P→M with gr P→gr M a graded projective resolution, and the syzygies Z_r with induced filtrations satisfy gr Z_r=syzygy of gr M in gr P. For filtered projective Q, Hom_Λ(Q,N) is filtered with gr Hom_Λ(Q,N)=Hom_G(gr Q,gr N).
Step 2 (spectral sequence). Hom_Λ(P,N) is a filtered complex with finite filtration in each degree. Its spectral sequence has E₁^{n}=Extⁿ_G(gr M,gr N), differentials of cohomological degree +1, and converges to Extⁿ_Λ(M,N) with dim Extⁿ_Λ(M,N)=dim E_∞^n.
Step 3 (Tate range). Let Ext^{>d}_G(gr M,G)=0. By step 2 for N=Λe, also Ext^{>d}_Λ(M,Λ)=0. Let Z_r be the syzygies of a strict resolution of N. Then Tateⁿ_Λ(M,N)=Ext^{n+r}_Λ(M,Z_r) and Tateⁿ_G(gr M,gr N)=Ext^{n+r}_G(gr M,gr Z_r) whenever n+r>d, because the connecting maps of 0→Z_{r+1}→P_r→Z_r→0 are bijective in degrees >d.
Step 4. Let the graded Tate cohomology live in degrees [n₁,n₂] and take r>d−n₁+2. In the spectral sequence of (M,Z_r), the columns m>d are the graded Tate groups in degree m−r. The columns m=d+1 and m=d+2 vanish. So the part m≥d+2 is a finite-dimensional spectral sequence of its own, and it converges to the Tate groups of (M,N) over Λ in degrees ≥d+2−r. Enlarging r shows that these vanish outside [n₁,n₂]. Euler characteristics are preserved from E₁ to E_∞. So the Euler characteristic over Λ equals the one over G, summed over all weights.
Step 5. Over G each weight has Euler characteristic 0 by Corollary 4.1 (or claim 179), since gr M has bounded dual and finite Tate cohomology against gr N. ∎

**Corollary 6.1 (the telescope must be infinite).** Let W be a module over any finite-dimensional algebra Λ with Σ(−1)ⁿ dim Tateⁿ_Λ(W,W)≠0, for example RHom_sg(W,W)=k. Then for every filtration of Λ with gl.dim G₀<∞, in particular the radical filtration, and every compatible filtration of W: either RHom_G(gr W,G) is unbounded, or the Tate self-cohomology of gr W over G is infinite-dimensional.

So an exceptional object of a singularity category is never a finite perturbation of a graded one. Its graded shadow must carry infinitely many classes, which the deformation cancels in pairs of different weights. The weight series makes the counting visible: a cancellation between weights e and e−w changes P(t)=Σχ_e tᵉ by ±tᵉ⁻ʷ(1−tʷ), finitely many of them keep P(1), and 1=(1−tʷ)(1+tʷ+t²ʷ+⋯) needs infinitely many.

**Remark 6.2 (the Rees family; the telescope is torsion).** Put F_p=Λ for p≤0 and let R=⊕_{p∈ℤ}F_p t^{−p}⊂Λ[t,t⁻¹] be the Rees algebra. It is graded, free over k[t], with R/tR=G and R/(t−1)R=Λ. So G and Λ are the special and the general fibre of one family over the line, and the grading torus acts on the family. A filtered module M gives the graded R-module ⊕_p F_pM t^{−p}, with fibres gr M and M. For a strict resolution P→M as in step 1, the Rees complex C=⊕_p F_pHom_Λ(P,N)t^{−p} is a complex of torsion-free k[t]-modules with C/tC=Hom_G(gr P,gr N) and C/(t−1)C=Hom_Λ(P,N), and the spectral sequence of step 2 is its Bockstein spectral sequence for t. Hence:

- the classes of Ext_Λ(M,N) are the free part of H(C);
- two classes of Ext_G(gr M,gr N) of weights e and e+w that cancel each other are one torsion summand k[t]/(tʷ) of H(C);
- Theorem T is the statement that the Euler characteristic of the fibres of a complex of free k[t]-modules is constant, whenever it is defined.

For the marked pairs (A,X) of claim 101 with Ext²_A(X,X)=0 (the 192 family), the graded side has Yoneda algebra k[u₂]⊗Λ(c₃) and the deformed side has only the identity. So H(C) has rank one and infinitely many torsion summands, one for each pair uᵐ, uᵐ⁻¹c with m≥1. This is standard filtered-graded transfer; it is recorded because it puts both kinds of witness in one picture: type I lives on a graded algebra, type II on the general fibre of a family whose special fibre is graded, and the deformation parameter is the only source of its cancellations.

**Theorem R (free telescopes are path fibrations).** Let k have characteristic 0. Let E=⊕E^n_e be a bigraded k-algebra, with degree n≥0 and weight e∈ℤ, graded-commutative for the degree, with E⁰=k and E¹=0, and free as a graded-commutative algebra on a bigraded space V of generators. Let d be a derivation of E of bidegree (1,−r) with r>0, d²=0 and H(E,d)=k.

1. E has free homogeneous generators uᵢ, cᵢ with duᵢ=cᵢ. So (E,d) is the tensor product of the algebras Λ(uᵢ,cᵢ), polynomial on the even generator and exterior on the odd one, with |cᵢ|=|uᵢ|+1 and weight(cᵢ)=weight(uᵢ)−r.
2. Suppose also that every weight of E is finite-dimensional with Euler characteristic 0, and that the weights of E are bounded below. Then some cᵢ is odd of weight 0, and its partner uᵢ is a polynomial generator of weight r and degree ≥2.

*Proof.* (1) Let d₁:V→V be the linear part of d. Filter E by word length. In each degree the filtration is finite, because V starts in degree 2. The first page of the spectral sequence is H(ΛV,d₁)=Λ(W) with W=H(V,d₁); this uses characteristic 0. Suppose W≠0 and let w be a nonzero class of W of lowest degree n₀≥2. A later differential sends w to a class of degree n₀+1 and word length ≥2 in a subquotient of Λ(W). Such classes have degree ≥2n₀>n₀+1. The only classes of word length 0 are the scalars, so nothing hits w. So w survives, against H(E,d)=k. Hence (V,d₁) is acyclic: V=U⊕d₁U with d₁ injective on U, for a bigraded subspace U. Let U′ be a copy of U with bidegree moved by (1,−r). Define θ:Λ(U⊕U′)→E by θ(u)=u and θ(u′)=du. It commutes with the differentials when the source has u↦u′, u′↦0. Its linear part u↦u, u′↦d₁u is bijective, so θ is an isomorphism, by induction on word length.

(2) An even generator of weight 0 would give infinitely many classes of weight 0, and one of negative weight would give classes of arbitrarily negative weight. So all even generators have positive weight. Only finitely many generators have weight ≤0, all odd. The series Σ_e χ(E_e)tᵉ is the product of (1−tʷ)⁻¹ over the even generators and of (1−tʷ) over the odd generators, w the weight. The factors of positive weight have constant term 1, and the finitely many factors of negative weight have a nonzero product. So the series is 0 only if some odd generator has weight 0. If it were some uᵢ, then cᵢ would be an even generator of weight −r<0. So it is some cᵢ. Its partner uᵢ is even of weight r, and of degree ≥2 since E¹=0. ∎

Reading. For c odd, Λ(u,c) with du=c is the model of the path fibration ΩS→PS→S of the odd sphere S of dimension |c|: the base is the sphere and the fibre has polynomial cohomology. For c even it is the model of the fibration with contractible total space over an Eilenberg–MacLane space of degree |c|: the base has polynomial cohomology and the fibre is an odd sphere rationally. So a free telescope with one differential is the path fibration over a product Z of odd spheres and Eilenberg–MacLane spaces of even degree: E=H*(Z)⊗H*(ΩZ), and d is the transgression. Conversely every such (E,d) has H=k in characteristic 0. Part (1) is the classical fact of rational homotopy theory that a contractible free model is a tensor product of algebras Λ(u,du); the direct proof is included to keep the note self-contained.

Part (2) applies when E is the Yoneda algebra of a graded object with bounded dual and zero tensor side over a graded-smooth algebra (the application in Section 4), and d is the first non-zero differential of the multiplicative spectral sequence of a filtered deformation, which lowers the weight. The weights of E are then bounded below, and each weight is finite-dimensional, because the n-th term of a minimal graded resolution starts in degree at least ⌊n/(g+1)⌋ plus a constant, g=gl.dim of the degree-zero algebra (note 164848, proof of Theorem 4.1). It says that Z contains an odd sphere of weight 0, and that the polynomial class of its loop space has weight equal to the shift r of the differential. The smallest case is Z=S³ and E=Λ(c₃)⊗k[u₂]. This is the shadow of the 192 family, with r=2. So among free patterns the path fibration, the 3-sphere and the weights 0 and r are forced.

**Remark 6.3 (several differentials).** Let E=E₁, E₂, … be a spectral sequence of bigraded algebras with E_{s+1}=H(E_s,d_s), where d_s is a derivation of bidegree (1,−s). Suppose every page is free with E_s⁰=k and E_s¹=0, and E_s=k in each bidegree for large s. Then the conclusion of Theorem R holds with a shift that depends on the pair: E has free generators uᵢ, cᵢ with |cᵢ|=|uᵢ|+1 and weight(cᵢ)=weight(uᵢ)−rᵢ, rᵢ≥1, and under the hypotheses of part (2) some cᵢ is odd of weight 0. So Z is again a product of odd spheres and even Eilenberg–MacLane spaces, and its factors may be killed on different pages. Reason: a free model with no generators in degree 1 is the tensor product of a contractible one Λ(U⊕dU) and one with decomposable differential (classical; not re-proved here). The second factor has zero differential when its cohomology is free. Otherwise take a generator v of lowest degree with dv≠0. Then dv is a non-zero polynomial in generators of lower degree. These are cocycles, and their classes are part of a free system of generators of the cohomology, so the class of dv is not zero; but dv is a boundary. So each page splits off the pairs of its own shift and passes the other generators to the next page. The argument for the odd class of weight 0 is the same.

**Theorem C (a witness from every free telescope with non-degenerate transgression).** Let k have characteristic 0. Let Λ be a filtered algebra and X a filtered module as in Theorem T, with G=gr Λ, gl.dim G₀<∞ and Y=gr X. Assume Extⁱ_G(Y,G)=0 for i>d₀, and that E=Ext*_G(Y,Y) is a free graded-commutative algebra with E⁰=k and E¹=0. Let d_r be the first non-zero differential of the spectral sequence Ext_G(Y,Y)⇒Ext_Λ(X,X), and assume that its linear part on the generators of E is acyclic. Then:

1. End_Λ(X)=k and Extⁿ_Λ(X,X)=0 for n>0.
2. If H^m(RHom_G(Y,G)⊗ᴸ_GY)=0 for m≥2 and X has infinite projective dimension, then Ω^{d₀}X is a non-projective ARC witness over Λ.
3. If RHom_G(Y,G)⊗ᴸ_GY=0, then RHom_Λ(X,Λ)⊗ᴸ_ΛX=0 and RHom_sg(X,X)=k; the hypothesis on the projective dimension in (2) is then automatic.

*Proof.* The spectral sequence of step 2 of Theorem T is multiplicative for M=N=X: it is also the spectral sequence of the filtered differential algebra End_Λ(P), whose associated graded is End_G(gr P), and the map End_Λ(P)→Hom_Λ(P,X) is an isomorphism from the first page on. So d_r is a derivation of E. By the proof of Theorem R(1), acyclicity of the linear part gives (E,d_r)≅Λ(U⊕U′) with u↦u′, which has cohomology k in characteristic 0. So E_∞=k, which is (1). For the tensor side let V=Hom_Λ(P,Λ), a filtered complex of right modules, finite-dimensional in each degree, with gr V=Hom_G(gr P,G) exact in degrees >d₀. Then V is exact in degrees >d₀, and the kernel Z of V^{d₀}→V^{d₀+1} with the induced filtration has gr Z=ker(gr V^{d₀}→gr V^{d₀+1}); both follow from the spectral sequence of the complex V^{≥d₀}. So τ_{≤d₀}V⊗_ΛP is a filtered complex, finite-dimensional in each degree, computing RHom_Λ(X,Λ)⊗ᴸ_ΛX, and its associated graded computes RHom_G(Y,G)⊗ᴸ_GY. Hence the cohomology of the tensor side vanishes over Λ in every degree where it vanishes over G. Now use the triangle of the Hom–tensor form in Section 4. In case (3) the tensor side is zero, so Tate cohomology of X equals Ext, which is k. In case (2), for n≥1 the group Tateⁿ_Λ(X,X) lies between Extⁿ_Λ(X,X)=0 and H^{n+1} of the tensor side, which is 0. Put M=Ω^{d₀}X. Then Ext^{≥1}_Λ(M,Λ)=0, and Extⁿ_Λ(M,M)=Tateⁿ_Λ(X,X)=0 for n≥1 by claim 103. M is not projective because X is not perfect; in case (3) this holds since Tate⁰_Λ(X,X)=k. ∎

Theorem C is the sufficiency half of claim 101 with the 3-sphere replaced by any free pattern; for Z=S³, d₀=2 and E=k[u₂]⊗Λ(c₃) the hypotheses of (2) are those of claim 101, and the linear part is acyclic exactly when d_r(u) is a non-zero multiple of c. Together with Theorem R it reads:

```text
free null pattern + one differential      ⟹   path fibration over Z = odd spheres × even Eilenberg–MacLane spaces   (Theorem R)
zero tensor side over a graded-smooth G   ⟹   Z has an odd sphere of weight 0                                         (Law 2)
path fibration + non-degenerate transgression   ⟹   ARC witness with RHom_sg = k over the deformed algebra            (Theorem C)
```

So within free patterns a type II witness comes from two inputs: a graded pair with bounded dual and zero tensor side whose Yoneda algebra is the cohomology of Z×ΩZ, and a deformation whose first differential is the transgression on generators. The second is a finite linear condition on the generators. The 192 family is the case Z=S³.

The proof of Theorem C uses the hypotheses on E only to get that some page of the spectral sequence is k. So (1)–(3) hold for every pattern that telescopes to k, over any field: if E_s=k for some s, then End_Λ(X)=k and Ext^{>0}_Λ(X,X)=0, and the statements on the tensor side follow as before. The patterns of Proposition 6.6 below, with d_r the transgression, are examples in every characteristic. In characteristic p the pattern over S³ is Λ(c)⊗Γ[u] with divided powers γₙ(u) and d(γₙ)=c·γₙ₋₁. It is not a finitely generated algebra. This agrees with claims 149 and 150, which exclude finitely generated Yoneda algebras in characteristic p in their setting and use divided powers.

**Remark 6.4 (products).** Let (Λᵢ,Xᵢ), i=1,2, be modules over finite-dimensional algebras with bounded dual, RHom(Xᵢ,Xᵢ)=k and zero tensor side. Then (Λ₁⊗Λ₂, X₁⊗X₂) has the same three properties, by the Künneth formulas for RHom and ⊗ᴸ over a tensor product of finite-dimensional algebras over a field. So a syzygy of X₁⊗X₂ is again an ARC witness with RHom_sg=k. Over a perfect field the radical filtration of Λ₁⊗Λ₂ is the tensor product of the radical filtrations, the Yoneda algebras of the shadows multiply, and the spectral sequence is the tensor product of the two. So the base of the product is Z₁×Z₂. With the 192 algebra and its mark (claim 102 for the three properties) this realizes Z=(S³)^m for every m, by the algebra Λ₁₉₂^{⊗m}. More generally, if X₁ only has bounded dual, while X₂ has zero tensor side and RHom(X₂,X₂)=k, then Tate cohomology of X₁⊗X₂ over Λ₁⊗Λ₂ is Ext*_{Λ₁}(X₁,X₁): the second factor absorbs the tensor side of the first. This is elementary, and it is related to the universal realization property in claims 57 and 102. In general, write Tᵢ for the tensor side, Rᵢ for RHom and Sᵢ for RHom_sg of (Xᵢ,Xᵢ), with bounded duals. Then RHom_sg of the product is cone(T₁⊗T₂→R₁⊗R₂), and the octahedral axiom gives a triangle S₁⊗T₂→S₁₂→R₁⊗S₂. So the singular Hom of a product is not the product of the singular Homs. Tensor products of ARC witnesses are ARC witnesses, since Ext into the algebra and self-Ext both satisfy Künneth. Other bases, such as odd spheres of other dimensions or factors with polynomial cohomology, are not realized here. Claim 149 treats deformations along compatible odd Hochschild classes of any degrees dᵢ≥3, which is the pattern of a product of odd spheres; its relation to Theorem C is not worked out here.

**Example 6.5 (the 4-sphere: a pattern that is not free).** The path fibration over S⁴ has E=k[x₄]/(x²)⊗Λ(a₃)⊗k[b₆] with d(a)=x and d(b)=xa, and H(E,d)=k. Let w be the weight of a.

- If both rules have the same shift r, then x has weight w−r and b has weight 2w, and the weight series is (1+t^{w−r})(1−tʷ)/(1−t^{2w}). It is never 0 with finite-dimensional weights, because w=0 puts all powers of b in weight 0. So by Law 2 this pattern with one differential is not the Yoneda algebra of a graded object with bounded dual and zero tensor side over a graded-smooth algebra.
- If the rules lie on two pages r₁<r₂, first d(a)=x and then d(b)=xa, then b has weight 2w−r₁+r₂ and the series is (1+t^{w−r₁})(1−tʷ)/(1−t^{2w−r₁+r₂}). It is 0 for w=0. So Law 2 allows this, with the odd class of weight 0 in the fibre and the class of the base in negative weight. The opposite order r₁>r₂ also telescopes to k, but then w=0 gives the polynomial class b a negative weight, which is excluded.

So Law 2 also restricts patterns that are not free, and it sees the order of the pages. Whether the 4-sphere occurs is open. In general, let E=H⊗F as bigraded spaces with H⁰=F⁰=k, with finite-dimensional weights bounded below. The weight series multiply, and Laurent series form a domain. So every weight of E has Euler characteristic 0 if and only if this holds for H or for F: the odd class of weight 0 lies in the base (S³, Proposition 6.6) or in the fibre (the 4-sphere with two pages).

**Proposition 6.6 (suspensions and joins as bases).** Let V be a bigraded space in degrees ≥2, and H=k⊕V with V·V=0. Let F=T(s⁻¹V) be the space of words in the letters s⁻¹v, of degree |v|−1, with the shuffle product. On E=H⊗F put d[x₁|…|xₙ]=x₁⊗[x₂|…|xₙ] and d(v⊗f)=0, with the usual signs. This is the pattern of the path fibration over a suspension Z: H is the cohomology of Z and F that of ΩZ. A join X*Y is a suspension, with V equal to H̃*(X)⊗H̃*(Y) raised by one degree; this is also the form of the join of two modules in [the join theorem](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md).

1. d is a derivation, d²=0 and H(E,d)=k, in every characteristic.
2. Let d have bidegree (1,−r), so that the letter s⁻¹v has weight w(v)+r. Let V be finite-dimensional with all w(v)+r>0. Then Σ_e χ(E_e)tᵉ=(1+χ_V(t))/(1+tʳχ_V(t)), where χ_V(t)=Σ(−1)^{|v|}t^{w(v)} over a homogeneous basis of V. So every weight of E has Euler characteristic 0 if and only if χ_V(t)=−1: the Euler characteristic of V is −1 in weight 0 and 0 in every other weight. In particular the base has an odd class of weight 0.
3. Let V come from a join, with weights adding up to a constant m₀, and let χ₁, χ₂ be the series of the reduced cohomologies of the two factors, both finite-dimensional. Then χ_V=−t^{m₀}χ₁χ₂, and the condition of (2) is χ₁χ₂=t^{−m₀}. This holds only if χᵢ=±t^{mᵢ} with the same sign and m₁+m₂+m₀=0. So each factor is a sphere up to Euler characteristic in each weight, and the two have the same parity.

*Proof.* (1) The first letter of a shuffle of two words is the first letter of one of them, and V·V=0; this gives the Leibniz rule. The map d sends the span of the words of length n≥1 isomorphically onto V⊗(words of length n−1), and it is zero on V⊗F. So the cohomology is spanned by the empty word. (2) The letters have series −tʳχ_V(t), so F has series 1/(1+tʳχ_V(t)), and H has series 1+χ_V(t). The second factor is a unit in ℤ[[t]]. (3) The shift by one degree changes the sign. The units of ℤ[t,t⁻¹] are ±tᵐ. ∎

Reading. With one differential, a join can be the base of a type II shadow with zero tensor side only if both factors look like spheres of the same parity in each weight. Two circles are the smallest case: S¹*S¹=S³, with the class of degree three in weight 0. This is the gluing of two tangent directions in the 192 family. Two even spheres give S⁵ or a higher odd sphere. For a join of r factors (the join theorem shifts the reduced tensor product by r−1) the same argument gives: each factor is a sphere up to Euler characteristic, and the number of factors of even type is even. So r circles are allowed and give S^{2r−1}: every odd sphere of dimension at least 3 is a join of circles. A sphere of odd dimension and one of even dimension give an even sphere, which is excluded; Example 6.5 is the case S¹*S²=S⁴. For V=k·c with c odd of weight 0 the fibre is the divided power algebra on u=s⁻¹c. In characteristic 0 this is the pattern Λ(c)⊗k[u] of Theorem R. In characteristic p it is Λ(c)⊗Γ[u], and (1) still holds (compare claims 149 and 150). A wedge of two odd spheres is excluded, since χ_V=−1−tʷ is not −1, while their product is allowed by Theorem R and realized for 3-spheres (Remark 6.4). A base with products that is not free (a product of two even spheres, say) is not covered: there the weights of the fibre are not determined by one shift.

**Corollary 6.7 (all or nothing).** Let Λ, X, G=gr Λ and Y=gr X be as in Theorem C, over any field and without the hypothesis on the differential, and let E=Ext*_G(Y,Y)=k[u]⊗Λ(c) as a bigraded algebra, |u|=2, |c|=3, where u has weight a>0 and c has weight 0 (the weights forced by a zero tensor side, Section 4). Then the only differential of the spectral sequence that can be non-zero is d_a, and d_a(u)=λc for one scalar λ. If λ=0, the spectral sequence degenerates and Extⁿ_Λ(X,X) has the dimension of Eⁿ for every n. If λ≠0 and k has characteristic 0, then Ext*_Λ(X,X)=k. If λ≠0 and k has characteristic p>0, then Ext*_Λ(X,X) has the dimensions of k[uᵖ]⊗Λ(uᵖ⁻¹c). For a pattern E=k[u₁,…,u_m]⊗Λ(c₁,…,c_m) with all uᵢ of weight a and all cⱼ of weight 0 (the shadow of a product of m such pairs, Remark 6.4), d_a(uᵢ)=Σλᵢⱼcⱼ for a matrix λ, and in characteristic 0 the deformed Ext has the dimensions of the pattern of (S³)^{m−rank λ}.

*Proof.* The spectral sequence is multiplicative (proof of Theorem C), and d_r has bidegree (1,−r). The class d_r(u) has degree 3 and weight a−r, and E³=k·c has weight 0, so d_r(u)=0 unless r=a. The class d_r(c) has degree 4 and weight −r<0, and E⁴=k·u² has weight 2a, so d_r(c)=0. If λ≠0 in characteristic p, the next page is k[uᵖ]⊗Λ(uᵖ⁻¹c); a later differential of uᵖ would need shift a again, and there is no class in degree 2p+2. For the product, the cohomology of d_a is the polynomial algebra on ker λ tensor the exterior algebra on coker λ, and later differentials vanish on these generators by the same count of weights. ∎

So the deformation has one relevant number for each pair (sphere, loop class), the transgression, and the outcome does not depend on anything else in the deformation. This is why one scalar condition appears in the records (the Hochschild class acts non-trivially on the cubic class).

Credit. For one pair in characteristic 0 the dichotomy is part of claim 101 (the deformed Yoneda algebra is k or all of k[u₂]⊗Λ(c₃)), and the outcome in characteristic p agrees with claim 149 (degrees p(d−1) and p(d−1)+1 for a d-sphere). New here: the derivation from the weights alone, and the rank statement.

**Remark 6.8 (other weights).** Let c have weight b instead of 0. The same count gives three cases.

- b<a: only d_{a−b}(u)=λc can be non-zero, and the dichotomy of Corollary 6.7 holds.
- a≤b≤2a: no differential is non-zero on the generators. So no filtered deformation changes the dimensions of Ext*(X,X).
- b>2a: only d_{b−2a}(c)=μu² can be non-zero. If μ≠0, then Ext*_Λ(X,X)=k[u]/(u²) over any field, a 2-sphere. This is the pattern of the fibration S³→S²→ℂP^∞ that continues the Hopf fibration.

So the weights decide which fibration a deformation can realize. By Section 4 a zero tensor side forces b=0, and then only the path fibration is available. Whether graded pairs with bounded dual and b≠0 occur is not known (Open item 3).

**Remark 6.9 (a classical home for type II; pointer, source not checked here).** When G is a Koszul algebra and Y is a simple module, or a module with a linear resolution, the spectral sequence of Theorem C is the one behind non-homogeneous Koszul duality: a filtered deformation Λ of G whose relations get linear terms corresponds to a differential d on the Koszul dual algebra, and Ext_Λ is the cohomology of that differential. The standard example is the enveloping algebra of a Lie algebra 𝔤 as a deformation of the symmetric algebra: E is the exterior algebra on 𝔤*, the cohomology of a torus, d is the Chevalley–Eilenberg differential, and for 𝔤=𝔰𝔩₂ the result is k⊕k[−3], the cohomology of the 3-sphere SU(2). So the patterns of this section are finite-dimensional relatives of a classical picture, and the quadratic mark of the 192 family, which has a linear resolution in the computed range, fits it. This suggests where to look for more natural type II examples: Koszul quiver algebras G whose Koszul dual carries a differential that is acyclic at one vertex, with the weights of Law 2. No such example is constructed here.

Not covered: a classification of patterns with a page that is not free (a base Z with relations in its cohomology). In characteristic p the classes uᵖ are cocycles, so Λ(u,c) is not a telescope there; claims 149 and 150 treat divided powers.

## 7. Reading the two families

Notation of the guide: R=B⋉_σB over the Kronecker algebra, V=V(λ); T the join algebra with X=(V₁,V₂,V₁⊗V₂); L=L_η the one-vertex extension and L₀ the case η=0.

**Step 1.** B⋉_σB is graded-smooth and σ lies in a torus. V moves under this torus, so by Law 3 it is not rigid and carries τ=δ_V. By Theorem F no module over this algebra is a witness, for any q.

**Step 2.** T is graded with T₀ the join built from B, B and B⊗B, of finite global dimension. So (T,X) is graded-smooth. The torus no longer acts on T, because the points V₁,V₂ are part of the algebra; this is why X can be rigid. The classes 1 and c both have weight 0 (the gluing sequence of the guide, §4.2, is homogeneous and τ has weight 0). Weight 0 has Euler characteristic 1−1, as Law 2 demands. No choice of points and no other gluing inside graded-smooth algebras can give RHom_sg=k.

**Step 3.** Let T have degrees in [0,m] and take N>2m. Grade L₀ by: T in its own degrees, eLq=T shifted by N, qLe=DT shifted by N, J=End_k(T)/T shifted by 2N, q in degree 0. All products are homogeneous and the degree-zero part is T₀×k. So L₀ is graded-smooth. The sequence (**) of the guide becomes 0 → T(−2N) → Lq⊗DT → Le → T → 0, so u has degree 2 and weight 2N (up to the sign convention for weights), and

```text
Ext*_{L₀}(X,X) = (k ⊕ kc) ⊗ k[u]:     weight 2Nr contains uʳ (degree 2r) and c·uʳ (degree 2r+3).
```

Each weight is null and the pattern is infinite. For η≠0 the product of T′ is t·t′=tt′+f(t,t′) with f(t,t′)∈J lying at least 2N−3m>0 steps higher. So L is a filtered algebra with associated graded L₀. Read through this filtration, the rule d(uʳ)=r·c·uʳ⁻¹ connects weight 2Nr with weight 2N(r−1):

```text
graded side:    (1 − c) + (u − cu) + (u² − cu²) + ⋯        each bracket in one weight, sum 0
after d(u)=c:    1 + (−c + u) + (−cu + u²) + ⋯            only 1 survives (characteristic 0)
```

In characteristic p the bracket (−c·u^{p−1}+uᵖ) is not cancelled. By Corollary 6.1 an infinite pattern was necessary; by claims 178 and 179 no grading of the 180 and 192 algebras can be graded-smooth, and the same follows for L from Corollary 4.1 since its witness has RHom_sg=k. For the compressed 192 pair the same picture with the radical filtration is claim 101.

**The other family.** Graded-smooth Type I examples behave similarly (Corollary 3.4). Its witness has Tate self-cohomology k[u]/(u²), |u|=−1, in weight 0: Euler characteristic 1−1. It needs no deformation. By Theorem F its functor is not isotopic to a periodic one.

**What the two families share.** This is a reading of the records with the four laws; the constructions are those of the guide (type II) and of claim 58's note and the fourth-root twist note (type I).

1. *A circle.* A regular Kronecker module over a twisted extension is moved by a torus element of infinite order. Its only positive class is the tangent class, in degree 1. By Law 3 the class stays as long as the point moves.
2. *Freezing.* The point is made part of the algebra (the join algebra T; the algebra End(R⊕V₁⊕V₃) of claim 58's note). The module becomes rigid. The odd class survives in the singularity category; over a graded-smooth algebra Law 2 demands such a class.
3. *A 3-sphere.* The tensor product of two seeds has singular pattern k⊕kc with |c|=3, the join of two circles.
4. *A polynomial tail.* Over the next extension the seed is a periodic point of the dynamics: Φs≅s[2] in the fourth-root twist note, and the sequence (**) of the guide. A periodic point has a polynomial tail of self-extensions: the algebra on τ₁,τ₂ of degree 3, of dimension m+1 in degree 3m, in type I, and (k⊕kc)⊗k[u] in type II. There is one layer in each multiple of a nonzero weight.
5. *Two exits.* Type I compares two torus twists H₁,H₂ in a triangular algebra. On the m-th layer of the tail the comparison is 1−(H₁/H₂)ᵐ, invertible because H₁/H₂ has infinite order. What is left is 1 and one class of degree −1, and the algebra stays graded-smooth. Type II deforms by a Hochschild class with d(u)=c. On uᵐ this is multiplication by m, invertible in characteristic 0. What is left is 1, and by Laws 2 and 4 the algebra cannot stay graded-smooth.

The first exit can be stated for any algebra with an automorphism.

**Proposition 7.1 (mapping torus of an automorphism).** Let Λ₀ be a finite-dimensional algebra with an automorphism h, let W=Λ₀⊕Λ₀ʰ, where the right action on the second summand is twisted by h, and let M_h be the triangular algebra with diagonal blocks Λ₀, Λ₀ and off-diagonal block W. Its modules are tuples (U,V,α:U→V,β:Uʰ→V) with Uʰ=Λ₀ʰ⊗U, the twist of U. Let X be a Λ₀-module with an isomorphism φ:Xʰ→X, and Z_φ=(X,X,1,φ). Let h_* be the automorphism f↦φfʰφ⁻¹ of E=Ext*_{Λ₀}(X,X). Then for every n there is an exact sequence

```text
0 → coker(h_*−1 on Eⁿ⁻¹) → Extⁿ_{M_h}(Z_φ,Z_φ) → ker(h_*−1 on Eⁿ) → 0.
```

So Ext*_{M_h}(Z_φ,Z_φ) is the cohomology of the group ℤ acting on E through h_*. If E=k[t] and h_*t=qt with q not a root of unity, it is k⊕k[−1].

*Proof.* W is free on both sides, so a module Z=(U,V,α,β) has the exact sequence 0→j(W⊗U)→i(U)⊕j(V)→Z→0, where i(U)=(U,W⊗U,id) and j(V)=(0,V) are the left adjoints of the two restrictions. This gives a long exact sequence with terms Extⁿ(U,U′)⊕Extⁿ(V,V′) → Extⁿ(U,V′)⊕Extⁿ(Uʰ,V′) → Extⁿ⁺¹_{M_h}(Z,Z′). For Z=Z′=Z_φ, and after composing the last coordinate with φ⁻¹, the map is (f,g)↦(f−g,h_*f−g). Its kernel is the fixed part of h_* and its cokernel is the coinvariants. ∎

For Λ₀=k[a]/(a²), h(a)=qa and X=k, the algebra M_h is the algebra K=B⋉_σB of step 1 (guide, §3.2: K=B[a]/(a²) with a·b=σ(b)·a over the Kronecker algebra B), Z_φ is V(λ), and E=k[t] with |t|=1. So step 1 is the mapping torus of the scaling flow on the dual numbers. The simple module of the dual numbers is the simplest periodic point; the mapping torus removes its tail and leaves a circle.

Why a 3-sphere: the reflection of claim 58 sends a class of degree d−1 to degree 3−d, which is negative only for d≥4; killing c by u needs |u|=|c|−1≥2. A circle allows neither, and the join of two circles is the smallest sphere that does.

Why these fields: each layer of the tail must be cancelled by a nonzero scalar, 1−qᵐ or m. Over an algebraic extension of a finite field every element of 𝔾_m has finite order and p=0, so both exits close. The two scalars belong to one family: (1−qᵐ)/(1−q) is the q-number of m and tends to m as q→1. Type I is the difference form of the Poincaré lemma on the tail (f(u) ↦ f(u)−f(qu) is invertible on u·k[u] when q has infinite order; this is the ℤ-cohomology of Proposition 7.1). Type II is its derivative form (d(uᵐ)=m·uᵐ⁻¹du, the de Rham complex of the affine line, exact in characteristic 0 only). Claims 149 and 150 treat the divided-power form in characteristic p. This matches the status of the records: fields with an element of infinite multiplicative order are settled, finite fields are open. A general statement of the same kind:

**Proposition 7.2 (bounded orbits recur over small fields).** Let k be an algebraic extension of a finite field, Λ a finite-dimensional k-algebra and M a module whose minimal syzygies have bounded dimension. Then ΩᵃM≅ΩᵇM for some a<b. If M is not projective and Ext^{>0}(M,Λ)=0, then Extⁿ(M,M)≠0 for all positive multiples n of b−a. So over such a field an ARC witness has unbounded Betti numbers.

*Proof.* Λ and M are defined over a finite subfield k₀. Finite fields are perfect, so radicals, projective covers and minimal syzygies commute with the extension k/k₀. Over k₀ there are finitely many modules of bounded dimension. The isomorphism gives M≅M[b−a] in D_sg(Λ); apply claim 103. ∎

Over other fields a bounded orbit can wander, but only along an element of infinite order: q in 𝔾_m (step 1), a translation λ↦λ+1 in characteristic 0 (the self-orthogonal thread, Section 8), or a non-torsion translation of an elliptic curve (Example 9.2).

The join step and the inputs of the type II row can also be stated in general.

**Proposition 7.3 (the join class is a characteristic class).** Let Vᵢ be modules over algebras Rᵢ, i=1,2, and let T and X be the join algebra and the join module of [the join theorem](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md). So T is triangular with diagonal blocks C=R₁×R₂ and D=R₁⊗R₂ and corner N=(R₁⊗V₂)⊕(V₁⊗R₂), and X=(V₁,V₂,V₁⊗V₂). Let a=χ_{V₁}(Δ) be the value on V₁ of a Hochschild class Δ∈HHᵖ(R₁,R₁), and let b∈Ext^q_{R₂}(V₂,V₂). Then the join class of a and b in Ext^{p+q+1}_T(X,X) is, up to sign, the value on X of the Hochschild class δ(Δ⊗b)∈HH^{p+q+1}(T,T), where δ is the connecting map below. In particular, if the tangent class of one of two circles comes from a derivation (Law 3), the class c of degree 3 on their join is the value of a class η∈HH³(T,T).

*Proof (signs not tracked).* Let e_C, e_D be the two block idempotents. There is an exact sequence of T-bimodules 0→Te_D⊗_DN⊗_Ce_CT→Te_C⊗_Ce_CT⊕Te_D⊗_De_DT→T→0 (the terms have dimensions dim N, dim C+dim D+2 dim N and dim T). Applying RHom_{T^e}(−,T) gives the first sequence below. Applying −⊗_TX gives the sequence 0→i_D(N⊗_CX_C)→L(X_C)⊕i_D(X_D)→X→0 of Proposition 7.4, and then RHom_T(−,X) gives the second. The characteristic map RHom_{T^e}(P,T)→RHom_T(P⊗_TX,X) is natural in the bimodule P, so it maps the first sequence to the second. There are long exact sequences

```text
⋯ → HHⁿ(T) → HHⁿ(C)⊕HHⁿ(D) → Extⁿ_{D-C}(N,N) →δ HHⁿ⁺¹(T) → ⋯
⋯ → Extⁿ_T(X,X) → Extⁿ(V₁,V₁)⊕Extⁿ(V₂,V₂)⊕Extⁿ_D(V₁⊗V₂,V₁⊗V₂) → Extⁿ_D(V₁⊗V₂,V₁⊗V₂)^{⊕2} →δ′ Extⁿ⁺¹_T(X,X) → ⋯
```

and the characteristic maps, with −⊗_C(V₁,V₂) on the third terms, form a map from the first to the second. The second sequence uses N⊗ᴸ_C(V₁,V₂)=(V₁⊗V₂)^{⊕2}. Its middle map is (a₁,a₂,e)↦(e−a₁⊗1, e−1⊗a₂), and the join class of a and b is δ′(a⊗b,0). By the Künneth formula Ext*_{D-C}(N,N) contains HH*(R₁)⊗Ext*(V₂,V₂) as the part of the summand R₁⊗V₂, and Δ⊗b maps to (χ_{V₁}(Δ)⊗b,0)=(a⊗b,0). So χ_X(δ(Δ⊗b))=±δ′(a⊗b,0). ∎

So the second arrow of the production chain is general as soon as one tangent class is a Hochschild value, which Law 3 gives in characteristic 0 for a point moved by a flow.

**Proposition 7.4 (the join keeps a bounded dual and a zero tensor side).** In the setting of Proposition 7.3 write Vᵢ*=RHom_{Rᵢ}(Vᵢ,Rᵢ), Eᵢ=RHom_{Rᵢ}(Vᵢ,Vᵢ), Ēᵢ=Eᵢ/k and 𝒯ᵢ=Vᵢ*⊗ᴸ_{Rᵢ}Vᵢ. Then, as complexes of vector spaces,

```text
RHom_T(X,T)  ≃  ( V₁*⊗V₂*  ⊕  V₁*⊗Ē₂  ⊕  Ē₁⊗V₂* )[−1],
```

and RHom_T(X,T)⊗ᴸ_T X is built by cones from copies of 𝒯₁⊗𝒯₂, 𝒯₁⊗E₂⊕E₁⊗𝒯₂ and 𝒯₁⊕𝒯₂ (up to shift). Check: for R₁=R₂=k and V₁=V₂=k the algebra T is the path algebra of a→d←b, X is the module with dimension vector (1,1,1), and the formula gives RHom_T(X,T)=k[−1], as a direct computation confirms. So if V₁ and V₂ have bounded duals and bounded self-extensions, X has bounded dual; and if both tensor sides 𝒯ᵢ are zero, the tensor side of X is zero.

*Proof.* T-modules are triples (M_C,M_D,N⊗_CM_C→M_D). N is projective as a right C-module, so L(M)=(M,N⊗_CM,id) is exact; L and i_D(M)=(0,M,0) preserve projectives, and RHom_T(L M,Z)=RHom_C(M,Z_C), RHom_T(i_D M,Z)=RHom_D(M,Z_D). The sequence 0→i_D(N⊗_CX_C)→L(X_C)⊕i_D(X_D)→X→0 is exact. With Z=T, Z_C=C and Z_D=N⊕D, and with N⊗_CX_C=(V₁⊗V₂)^{⊕2}, the Künneth formulas give the terms V₁*⊕V₂*, V₁*⊗V₂*⊕V₁*⊗E₂⊕E₁⊗V₂* and two copies of the latter; the map is the diagonal on the middle term and aᵢ↦a₁⊗1, 1⊗a₂ on the first, which gives the formula. For a right T-module W the same sequence gives W⊗ᴸ_TX as the cone of W_D⊗ᴸ_D(V₁⊗V₂)^{⊕2}→W_C⊗ᴸ_C X_C⊕W_D⊗ᴸ_D(V₁⊗V₂). For W=RHom_T(X,T) one has W_D=(V₁*⊗V₂*)[−1], and W_C is the fibre of V₁*⊕V₂*→V₁*⊗E₂⊕E₁⊗V₂*. Tensoring gives the three listed complexes. ∎

Theorem 8.6 gives a shorter proof of the formula for RHom_T(X,T) and the exact singular endomorphisms of X.

**Corollary 7.5 (from two circles to a witness).** Let k have characteristic 0. Let Vᵢ over Rᵢ, i=1,2, be circles: End(Vᵢ)=k, Ext*(Vᵢ,Vᵢ)=k⊕kτᵢ with |τᵢ|=1, bounded dual and zero tensor side. Let τ₁ be the value of a class in HH¹(R₁,R₁), as for a point moved by a flow. Then the join (T,X) satisfies the three hypotheses of [the cubic removal criterion](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md): its self-extensions are k in degrees 0 and 3 and agree with the singular ones in all degrees (join theorem, Proposition 7.4), a class η∈HH³(T,T) acts non-trivially on X (Proposition 7.3), and RHom_T(X,T) is bounded (Proposition 7.4). So that criterion applies to (T,X), with no further input, and gives an ARC counterexample.

**Proposition 7.6 (a natural family of circles).** Let k have characteristic 0 and q∈k* infinite order, for example q=2. Let Λ₀≠k be a finite-dimensional self-injective algebra with a grading Λ₀=k⊕(Λ₀)₁⊕⋯ generated in positive degrees, and h the automorphism a↦q^{deg a}a. Let M_h be the algebra of Proposition 7.1 and Z=(k,k,1,1). Then Z is a circle over M_h in the sense of Corollary 7.5: End(Z)=k, Ext*(Z,Z)=k⊕k[−1], the dual of Z is bounded, the tensor side of Z is zero, and the tangent class is the value of a class in HH¹(M_h,M_h). So by Corollary 7.5 any two such algebras Λ₀, Λ₀′ give an ARC counterexample, through the join and the cubic removal criterion. For Λ₀=Λ₀′=k[a]/(a²) the circle is V(λ) of step 1. Other inputs: k[a]/(aⁿ), exterior algebras, and the cohomology ring H*(M;k) of any closed connected orientable manifold M of positive dimension (Poincaré duality makes it Frobenius; the proof uses only that the algebra is k in degree 0 and positive elsewhere). The recorded 180 and 192 algebras are much smaller special realizations; the general criterion gives dimension 113² already for k[a]/(a²).

*Proof.* On Extⁿ_{Λ₀}(k,k) the map h_* acts through the internal degree d by a power of q with exponent ±d, and for n≥1 the internal degrees are non-zero because the n-th term of the minimal graded resolution starts in degree ≥n. So h_*−1 is invertible there, and Proposition 7.1 gives End(Z)=k and Ext*(Z,Z)=k⊕k[−1]. The functors i and j of the proof of Proposition 7.1 and their right adjoints, the two restrictions, are exact and preserve projectives (W is free on both sides). So the same long exact sequence holds for Hom_sg, with Tate cohomology Ê of k over Λ₀ in place of E. The negative part of Ê is computed by the minimal injective resolution, whose terms have tops in negative internal degrees, since the socle of Λ₀ lies in a positive degree; and Ê⁰=k. So h_*−1 is invertible on Êⁿ for n≠0, the singular self-extensions of Z are again k⊕k[−1], and the comparison map is an isomorphism. The dual of Z is bounded because Ext^{>0}_{Λ₀}(k,Λ₀)=0 and the same sequence computes Ext*(Z,M_h). So the tensor side is zero (Section 4). The torus that rescales the summand Λ₀ʰ of W acts on M_h and moves Z_φ to Z_{sφ}, which is not isomorphic to Z_φ for s≠1 because End(k)=k; by Law 3 its tangent class is the value of the derivation generating the torus, and it spans Ext¹(Z,Z). ∎

Check by hand for Λ₀=k[a]/(aⁿ), n≥2, with a in degree 1: the Tate cohomology of k is one-dimensional in each cohomological degree 2i+j (i∈ℤ, j∈{0,1}), with internal degree ni+j up to sign. This is 0 only for i=j=0, so h_*−1 is invertible away from degree 0, as the proof says.

Status of the conclusion: it rests on Propositions 7.1, 7.3 (signs not tracked), 7.4 and on the join theorem and the cubic removal criterion of other sessions, all `proved/agent`. Machine checks (Section 8, computation record): the circle for k[a]/(aⁿ), n=2,3,4, and for the exterior algebra on two generators; the joins for the pairs (2,2), (2,3), (3,3), (2, exterior). The removal step was not computed for any new pair. The resulting algebras have dimension (dim T+1)² with dim T=16nn′+12(n+n′) for n=dim Λ₀, n′=dim Λ₀′.

**Corollary 7.7 (iterated joins: odd spheres of every dimension).** Let k have characteristic 0 and r≥2. Let V₁,…,V_r be circles over R₁,…,R_r as in Corollary 7.5, with bounded dual and zero tensor side, and let the tangent class of V₁ be a Hochschild value. Let (T,X) be the iterated join ((V₁*V₂)*V₃)*⋯*V_r. Then Ext*_T(X,X)=k⊕k[−(2r−1)], the ordinary and singular self-extensions of X agree in all degrees, RHom_T(X,T) is bounded, and the class of degree 2r−1 is the value of a class in HH^{2r−1}(T,T). Only one of the r circles has to be moved by a flow.

*Proof.* Induction on r. The join theorem gives the self-extensions of a join as k⊕(Ē⊗Ē′)[−1], so the join of an object with k⊕k[−(2r−3)] and a circle has k⊕k[−(2r−1)]. Proposition 7.4 keeps the bounded dual and the zero tensor side, since all self-extensions are bounded. Proposition 7.3, with a the top class of the first r−1 factors (a Hochschild value by induction) and b the tangent class of V_r (arbitrary), shows that the new top class is a Hochschild value. ∎

So the theory gives a sphere object of every odd dimension 2r−1≥3 whose fundamental class is a Hochschild value, with pattern Λ(c_{2r−1})⊗k[u_{2r−2}] after one new generator (Theorem C). For r=2 the removal of the class is the cubic removal criterion (Corollary 7.5). For r≥3 the removal by a Hochschild deformation is the subject of claim 149 of another session; its hypotheses were not checked against this object here. Claim 229 of another session states the whole chain for joins of any number of circles, with removal by an ordinary finite-dimensional algebra; it was not checked here either. Propositions 7.3 and 7.4 need no circles: they hold for the join of any two modules, so every class a*b with a a Hochschild value is a Hochschild value on the join.

In the normal form of Law 1 all these inputs look alike. Grade M_h by the grading of Λ₀. Its degree-0 part is the Kronecker algebra B (two vertices, and the two degree-0 lines of W as arrows), and Z is the regular simple B-module at the point 1 of P¹, moved by the rotation of P¹ that the torus induces. Only the bimodule K=(M_h)_{>0} depends on Λ₀. The joins are graded-smooth too, so Corollary 4.1 applies to them: finite Tate cohomology k⊕k[−d] has Euler characteristic 1+(−1)^d, which must be 0 in each weight. So only odd sphere objects can occur there, and the top class has weight 0, as in the 192 family.

Where characteristic 0 enters. Propositions 7.3 and 7.4 hold over any field. In Proposition 7.6 the tangent class can be seen directly: the family (1,sφ) has tangent cocycle (0,φ), which generates coker(h_*−1 on E⁰) and is the value of the derivation that is the identity on Λ₀ʰ⊂W; this needs only an element q of infinite order in k. So the circles, the join and its Hochschild class exist over every field that is not algebraic over a finite field. Only the removal step needs characteristic 0: in characteristic p claim 149 says that the class is not removed but replaced by classes in degrees p(d−1) and p(d−1)+1.

So in characteristic 0 the type II construction needs only two circles with zero tensor side, one of them moved by a flow. The point V(λ) of step 1 is recorded to be such a circle (its ordinary and singular self-maps agree, note 2026-12-06-092647; its tangent class is a Hochschild class by Law 3).

**A dictionary.** These are analogies, not statements.

| Dynamics | Algebra |
|---|---|
| stabilization of a category along an endofunctor (as for spectra) | D_sg(B⋉K), Proposition 3.2 |
| the stable range | the return (D1) |
| Lefschetz numbers of iterates satisfy a linear recurrence | Theorem B |
| a wandering set has measure zero (Poincaré) | χ_B(FᵃX,FᵇX)=0, Corollary 4.2 |
| a map isotopic to a periodic map has no wandering rigid point | Theorem F |
| irrational rotation | V(λ); Example 9.2 |
| 0=(1−1)+(1−1)+⋯ regrouped as 1+(−1+1)+⋯ | type II, Corollary 6.1 |

**General versus example-specific.**

| Feature | Status |
|---|---|
| A witness is rigid, hence graded for every grading, hence an orbit of one functor on a smooth category when the algebra is graded-smooth | general (Law 1) |
| A finite Tate pattern over a graded-smooth algebra is null in each weight; a witness there has a negative odd class | general (Law 2) |
| The orbit of a type I witness is an infinite presilting sequence, so ARC and Boundedness fail together; a base with bounded presilting size forces recurrence | general (Remark 3.5; claim 62) |
| A point moved by a flow is not rigid (in characteristic 0 its tangent class is Hochschild); twist dynamics never gives a witness | general (Law 3) |
| A witness with RHom_sg=k needs a non-graded-smooth algebra and an infinite null pattern on the graded side | general (Laws 2 and 4) |
| Hom is counted at t=0 and tensor at t=∞ by one rational function. For a type I witness M the tensor side RHom(M,Λ)⊗ᴸM is not zero: it has the weight series of End(M). For the type II witness it is zero | general (Corollary 4.4, Hom–tensor form; claim 179's proof; claim 102 for the 192 algebra) |
| In a type II shadow with zero tensor side each weight has Euler characteristic 0: the degree-three class has weight 0, and the cone of the polynomial class has the pattern Λ(c₃)⊗Λ(v₋₁), a 3-sphere times the type I pattern | general, under the stated hypothesis (Section 4, application) |
| A free null pattern with one differential is the path fibration over a product of odd spheres and even Eilenberg–MacLane spaces; one odd sphere has weight 0 and its loop class has the weight of the differential; S³ is the smallest | general, characteristic 0 (Theorem R) |
| Such a pattern gives an ARC witness with RHom_sg=k whenever the first differential of a filtered deformation is the transgression on generators | general, characteristic 0 (Theorem C; claim 101 is the case S³) |
| Base a suspension or a join, one differential: weight-wise Euler characteristic 0 of the base; both factors of a join are spheres of the same parity up to Euler characteristic | general (Proposition 6.6) |
| The deformation enters only through the transgression scalar: all or nothing for S³, rank for (S³)^m | general, given the weights (Corollary 6.7) |
| Finite-dimensional graded pairs realizing the pattern for a given Z | Z=S³ is recorded (192 family); products (S³)^m follow by tensor products (Remark 6.4); other Z are open |
| The weights 2 and 0 of u and c in the 192 family; zero tensor side of its shadow in weights −14 to 12 | example-specific (durable record for the weights; scratch computation for the tensor side) |
| Two circles with zero tensor side, one moved by a flow, give a witness through the join and the cubic removal criterion | general in characteristic 0 (Propositions 7.3, 7.4, Corollary 7.5; signs in 7.3 not tracked) |
| Which circles: the mapping torus of any connected graded Frobenius algebra | general family (Proposition 7.6; computed only for k[a]/(a²)) |
| Reduced singular endomorphisms multiply under the join; perfect modules are units, type II witnesses are zeros, witnesses are closed under joins | general (Theorem 8.6, Corollary 8.7; machine-checked on twenty cases) |
| The join with a point has no ordinary self-extensions and keeps the singular ones | general (Proposition 8.3, Corollary 8.7(1)) |
| Circle, freezing, join, periodic point with a tail, exit | common to both families (reading) |
| Exit by 1−qᵐ (type I, pattern k[u]/(u²), \|u\|=−1) or by m (type II, pattern Λ(c₃)⊗k[u₂] with d(u)=c) | the two known exits |
| Kronecker algebra, the value of q, one new vertex; the 188-dimensional core and its connecting bimodule | example-specific realizations |

## 8. Self-orthogonal modules: one-sided wandering

The same formulas describe the self-orthogonal side. By Proposition 3.1, an inflated complex X is self-orthogonal over Λ=B⋉K (Extⁿ_Λ(X,X)=0 for n>0) exactly when (W1) holds. No return and no backward condition are involved. So:

```text
self-orthogonal over Λ   =   forward wandering (W1)
ARC witness              =   forward wandering (W1) + return (D1) + backward wandering (W2)
```

This is the difference between self-orthogonality and ARC in this setting, and it is why self-orthogonal pathologies are common and ARC witnesses are rare.

**Proposition 8.1.** Let X∈Dᵇ(mod B) be self-orthogonal over Λ. Then RHom_B(FⁱX,X)=0 for i larger than the amplitude of X. If φ is invertible on K₀(B)⊗ℚ (for example K=DB or K=_σB), then χ_B(FⁱX,X)=0 for all i≥0. In particular no nonzero B-module is then self-orthogonal over Λ.

*Proof.* The first statement is t-exactness, as in Corollary 4.1. The second is the Cayley–Hamilton argument of Theorem B, which needs no return when φ is invertible on all of K₀. For a module, χ_B(X,X)=dim End_B(X)>0. ∎

The module case for trivial extensions is the recorded [inflated-module Euler criterion](2026-11-28-165148-euler-pairings-and-extensions-over-a-trivial-extension.md). When φ is singular there is no constraint, and inflated self-orthogonal modules exist.

A subagent compared this with the self-orthogonal thread (about 15 of its notes; its reading, not audited). It found no contradiction, and the following dictionary:

- infinite families of self-orthogonal modules are orbits of one object under the degree shift (self-orthogonal-pathologies claims 10, 147; boundedness-counterexample:106);
- unbounded numbers of summands are long orbit segments in a finite interval (boundedness-counterexample:84);
- finite versus infinite global dimension of B⋉K is nilpotent versus non-nilpotent F (self-orthogonal-pathologies claim 113);
- F^p≅[m] forces a self-extension in a computable degree (claims 74, 120, 146 there), the same recurrence as Theorem F;
- in the recorded square-zero examples with inflated self-orthogonal modules (claim 14 there), φ is singular, as Proposition 8.1 requires.

Families labelled by representations or moduli rather than by an orbit, the summand-bound theorems and the non-split semibrick examples are not explained by this picture.

**The conditions in one table.** For X with (D1), Proposition 3.3(4) puts the Ext groups in weights e≥0 and the tensor side in weights e<0. So in the normal form:

```text
self-orthogonal over Λ          RHom_B(FⁱX,X) has no positive degrees, i≥0                         (W1)
ARC witness                     (W1), and RHom_B(X,FʲX) has no positive degrees, j>0                (W2)
zero tensor side                RHom_B(X,FʲX) = 0 for all j>0
type II shadow (Section 6)      zero tensor side, and ⊕ᵢ RHom_B(FⁱX,X) is a pattern that a deformation can kill
```

A type II shadow sends no maps to its future and receives the whole pattern from it. This is the strongest form of backward wandering.

**Proposition 8.2 (a telescope turns self-orthogonal objects into witnesses).** Let X₂ be a module over an algebra Λ₂ with bounded dual, RHom_{Λ₂}(X₂,X₂)=k and zero tensor side; the 192 pair is an example (claim 102). Let Λ₁ be any finite-dimensional algebra and X₁, Y₁ modules over Λ₁, with X₁ of bounded dual. Then

```text
RHom_sg(X₁⊗X₂, Y₁⊗X₂) = RHom_{Λ₁}(X₁,Y₁)      over Λ₁⊗Λ₂.
```

So X₁ ↦ X₁⊗X₂ is fully faithful from the modules with bounded dual over Λ₁, with their Ext groups in all degrees, into D_sg(Λ₁⊗Λ₂). If X₁≠0 is self-orthogonal with bounded dual, then a high syzygy of X₁⊗X₂ is a non-projective ARC witness over Λ₁⊗Λ₂ with stable endomorphism algebra End_{Λ₁}(X₁) and no Tate cohomology in non-zero degrees.

*Proof.* By the Künneth formulas the dual of X₁⊗X₂ is bounded, RHom(X₁⊗X₂,Y₁⊗X₂)=RHom(X₁,Y₁)⊗k, and the tensor side is the tensor product of the two tensor sides, which is zero. The cone of the tensor side into RHom computes RHom_sg (Section 4). For the last statement take M=Ω^d(X₁⊗X₂) with d beyond the dual; then Ext^{>0}(M,Λ₁⊗Λ₂)=0, and Extⁿ(M,M)=Hom_sg(M,M[n])=Extⁿ_{Λ₁}(X₁,X₁)=0 for n>0 by claim 103. ∎

So every self-orthogonal pathology among modules with bounded dual over any algebra Λ₁ (all modules, if Λ₁ is Gorenstein or of finite global dimension) is also a pathology of ARC witnesses over Λ₁⊗Λ₂: infinite discrete families, and many pairwise orthogonal summands. (Continuous families do not occur on either side: a module with Ext¹(M,M)=0 has an open orbit.) In particular a self-orthogonal module of finite projective dimension with more than |Λ₁| indecomposable summands, as in the boundedness counterexamples, gives one ARC witness whose stable endomorphism algebra has more than |Λ₁| simple modules. One telescope is enough to carry the whole self-orthogonal side into the ARC side. The statement is elementary and close to the universal realization results of claims 57, 102 and 231; the reading as a bridge between the two sides is the point here.

**Proposition 8.3 (the cone is contractible: self-orthogonal modules from any module).** Let V be a module over any finite-dimensional algebra R, and let (T,X) be the join of (R,V) with the point (k,k), in the sense of Proposition 7.3. So T is triangular with diagonal blocks k×R and R and corner V⊕R, and X=(k,V,V). Then

```text
RHom_T(X,X) = k,        Extⁿ⁺¹_T(X,T) ≅ Extⁿ_R(V,R) ⊕ Ēxtⁿ_R(V,V)   for all n,
```

where Ēxt is Ext with the identity removed in degree 0. So X is a self-orthogonal module with End=k for every V, and its extensions into the algebra are the dual of V plus the whole reduced self-extension algebra of V.

*Proof.* In the long exact sequence of Proposition 7.3 with E₁=k the middle map is (a₁,a₂,e)↦(e−a₁,e−a₂) from k⊕E⊕E to E⊕E, E=Ext*_R(V,V). It is onto, with kernel k in degree 0. The second formula is Proposition 7.4 with V₁*=k and Ē₁=0. ∎

Reading: the join with a point is a cone, which is contractible, so X has no self-extensions; what remains visible is the base, in Ext*(X,T). So self-orthogonal modules with End=k and with Extⁱ(X,T)≠0 for infinitely many i, or with any prescribed reduced Yoneda algebra there, need no engineering: take any V with unbounded self-extensions. The smallest case is R=k[a]/(a²), V=k: T has dimension 8, X has dimension 3, and Extⁱ_T(X,T)≠0 for every i≥1. This is the one-sided picture of this section: (W1) holds for free, and the failure of the dual to be bounded is the base. Hand check of this case: T has vertices p, c, d, loops a at c and a′ at d, arrows x:p→d and y:c→d, and relations a²=0, a′²=0, a′y=ya, a′x=0; X has dimension vector (1,1,1) with x=y=1. The syzygy K=ΩX has dimension 3, ΩK≅K, Ext¹_T(X,X)=0 and Ext¹_T(K,X)=0, so Extⁿ_T(X,X)=0 for all n≥1 and X has infinite projective dimension. The machine check agrees (computation record below). Catalog: claim 259.

The same holds with any self-orthogonal module V₁ with End(V₁)=k in place of the point: by the join theorem and Proposition 7.4 the join X of V₁ with any V₂ has RHom_T(X,X)=k and RHom_T(X,T)≃(V₁*⊗V₂*⊕V₁*⊗Ē₂)[−1]. So joining with a self-orthogonal module always gives a self-orthogonal module.

**Remark 8.4 (the singular endomorphisms of a cone are those of the base).** In Proposition 8.3 the sequence 0→P→X→(0,V,0)→0 is exact, where P=(k,0,V) is the projective at the vertex of the point. So in D_sg(T) the cone X is V, placed on the factor R of the first block k×R. By Corollary 8.7(1) below, RHom_sg,T(X,X)≃RHom_sg,R(V,V) whenever V has bounded dual and bounded self-extensions: the cone has no ordinary self-extensions, but its singular ones are those of V.

### The join formula for singular endomorphisms

The join theorem and Propositions 7.4 and 8.3 are about ordinary Ext groups. For ARC the singular ones matter. They follow one rule for all inputs, and its proof gives the three ordinary statements again. The rule itself is not new: see the credit after Theorem 8.6.

Notation. Let V be a module over R with bounded dual V*=RHom_R(V,R). Put E=RHom_R(V,V), 𝒯=V*⊗ᴸ_RV and S=RHom_sg,R(V,V). By the Hom–tensor form of Section 4, S is the cone of the evaluation 𝒯→E. Write Ē and S̄ for the cones of the units k→E and k→S. By the octahedral axiom S̄ is the cone of the composite 𝒯→E→Ē.

**Lemma 8.5 (the new simple of a one-point extension).** Let V have bounded dual and bounded self-extensions. Let A=R[V] be the one-point extension: it has one new vertex ω, and the projective P_ω has radical V. Let S_ω be the simple module at ω. Then:

1. RHom_A(S_ω,S_ω)=k.
2. RHom_A(S_ω,A)≃(V*⊕Ē)[−1]; here V*[−1] is the part at the vertices of R and Ē[−1] is the part at ω.
3. The tensor side of S_ω is S̄[−1]. Write ∂: S̄[−1]→k for its evaluation. The cone of ∂ is S.
4. R-modules have the same Ext groups and the same singular morphisms over A as over R, and S_ω≅V[1] in D_sg(A).

*Proof.* Use 0→V→P_ω→S_ω→0. The vertex ω is a source: e_ωAe_v=0 for the vertices v of R. So the projectives P_v are R-modules, R-modules have the same projective resolutions over A and over R, and Hom_A(P_v,S_ω)=0. Also Hom_A(P_ω,N)=e_ωN=0 for an R-module N, so a map between R-modules that factors through P_ω is zero, and stable morphisms between syzygies are the same over A and R. This gives (1) and (4). For (2), RHom_A(P_ω,A)=e_ωA=k and RHom_A(V,A)=RHom_R(V,R⊕V)=V*⊕E, because e_RA=R⊕V with V=e_RAe_ω; the map k→V*⊕E sends 1 to (0,1). For (3), RHom_A(S_ω,A)⊗ᴸ_AS_ω is the cone of RHom_A(S_ω,A)⊗ᴸ_AV→RHom_A(S_ω,A)e_ω, that is of V*[−1]⊗ᴸ_RV→Ē[−1], and this map is the composite 𝒯→E→Ē. So the tensor side is S̄[−1]. By the Hom–tensor form the cone of its evaluation is RHom_sg,A(S_ω,S_ω), which is S by (4). ∎

**Theorem 8.6 (join formula).** Let Vᵢ over Rᵢ, i=1,2, have bounded duals and bounded self-extensions, and let (T,X) be their join. Put Aᵢ=Rᵢ[Vᵢ], A=A₁⊗A₂, and let Y=S_ω⊗S_ω be the simple A-module at the vertex (ω,ω). Then T=eAe for e=1−e_{(ω,ω)}, X is the radical of P_{(ω,ω)}, and:

1. RHom_A(Y,Y)=k, RHom_A(Y,A)≃(V₁*⊕Ē₁)[−1]⊗(V₂*⊕Ē₂)[−1], and the tensor side of Y is S̄₁[−1]⊗S̄₂[−1] with evaluation ∂₁⊗∂₂.
2. RHom_sg,T(X,X) is the cone of ∂₁⊗∂₂: S̄₁[−1]⊗S̄₂[−1]→k. Hence

```text
S̄(X)  ≃  ( S̄(V₁) ⊗ S̄(V₂) )[−1].
```

3. RHom_T(X,X) is the cone of a map (Ē₁⊗Ē₂)[−2]→k, so its cohomology is k⊕(Ē₁⊗Ē₂)[−1]; and RHom_T(X,T)≃(V₁*⊗V₂*⊕V₁*⊗Ē₂⊕Ē₁⊗V₂*)[−1].

*Proof.* (1) is Lemma 8.5 with the Künneth formulas for RHom and ⊗ᴸ over a tensor product of finite-dimensional algebras over a field. The vertex (ω,ω) is a source of A. So, as in Lemma 8.5(4), T-modules have the same Ext groups and the same singular morphisms over T and over A. In D_sg(A) one has X≅Y[−1], and Y has bounded dual by (1). So (2) is the Hom–tensor form for Y. For (3) let Z be a T-module. Then Hom_A(P_{(ω,ω)},Z)=0, so RHom_T(X,Z)=RHom_A(Y,Z)[1]. For Z=Ae_v with v≠(ω,ω) this gives RHom_T(X,T): it is RHom_A(Y,A)[1] without its part Ē₁[−1]⊗Ē₂[−1] at (ω,ω). For Z=X, RHom_A(Y,X) is the fibre of RHom_A(Y,P_{(ω,ω)})→RHom_A(Y,Y), that is of (Ē₁⊗Ē₂)[−2]→k. The source lies in degrees ≥2, so this map is zero on cohomology. ∎

Part (3) is the cohomology statement of the join theorem (claim 100) and the formula of Proposition 7.4, by a shorter proof. With zero tensor sides S̄ᵢ=Ēᵢ, and (2) agrees with (3).

Credit for part (2). The rule is in the records of another session for external products: by claim 52, for two modules Yᵢ with RHom(Yᵢ,Yᵢ)=k the reduced singular self-Hom of Y₁⊗Y₂ is the tensor product of the two reduced ones, moved up by one degree. The join theorem note (2026-12-05-212508, section "Passage to the singularity category") uses this for the two source simples when both inputs have zero tensor side. So part (2) is claim 52 applied to the new simples of Lemma 8.5, and then moved from A to T. Claim 52 has no hypothesis on duals; with it, part (2) holds for all modules V₁ and V₂. The proof above does not use claim 52 and needs the bounds. What is added here: the statement for arbitrary inputs, Lemma 8.5(3), the corollaries below, and the machine checks.

**Corollary 8.7 (units, zeros, spheres, closure).** In the setting of Theorem 8.6:

1. *Unit.* If V₁ is perfect, for example a point or a projective module, then S̄₁=k[1], ∂₁ is an isomorphism, and RHom_sg,T(X,X)≃RHom_sg,R₂(V₂,V₂).
2. *Zero.* If RHom_sg,R₁(V₁,V₁)=k, then RHom_sg,T(X,X)=k for every V₂, and Ω^dX is an ARC witness over T for d beyond the dual of X. If also RHom_{R₁}(V₁,V₁)=k, then RHom_T(X,X)=k.
3. *Spheres.* If S̄(Vᵢ)≃k[−dᵢ], then S̄(X)≃k[−(d₁+d₂+1)], for all integers dᵢ.
4. *Closure.* Let V₁ and V₂ be not perfect, with Hom_sg(Vᵢ,Vᵢ[n])=0 for n>0. Then Hom_sg(X,X[n])=0 for all n>0 if and only if V₁ or V₂ has endomorphism ring k in D_sg. In that case Ω^dX is an ARC witness over T, with reduced Tate cohomology (S̄₁⊗S̄₂)[−1]. In particular the join of two ARC witnesses, one of them with stable endomorphism ring k, gives an ARC witness.

*Proof.* (1) S₁=0, so S̄₁=k[1] and the cone of ∂₁ is 0; the cone of ∂₁⊗∂₂ is then the cone of ∂₂. (2) S̄₁=0, so the cone in Theorem 8.6(2) is k. The dual of X is bounded by Theorem 8.6(3). So M=Ω^dX has Ext^{>0}(M,T)=0 and Extⁿ(M,M)=Hom_sg(X,X[n])=0 for n>0 (claim 103), and M is not projective because RHom_sg(X,X)≠0. If Ē₁=0, then RHom_T(X,X)=k by Theorem 8.6(3). (3) is Theorem 8.6(2). (4) The triangle S̄ᵢ[−1]→k→Sᵢ, with second map the unit, shows two things. First, ∂ᵢ is zero on cohomology, because the unit is injective on H⁰ when Sᵢ≠0. Second, S̄ᵢ lies in degrees ≤0, with H⁰(S̄ᵢ) the endomorphism ring of Vᵢ in D_sg modulo k. So ∂₁⊗∂₂ is zero on cohomology, and the cohomology of RHom_sg(X,X) is k plus that of (S̄₁⊗S̄₂)[−1]. The latter lies in degrees ≤1, and in degree 1 it is H⁰(S̄₁)⊗H⁰(S̄₂). The witness statement follows as in (2). ∎

Reading. S̄ behaves under the join like the reduced cochains of a space: the reduced cohomology of a join of spaces is the shifted tensor product of the reduced cohomologies. In this dictionary:

| Object | S̄ | Space |
|---|---|---|
| perfect module (a point of Proposition 8.3) | k[1], ∂ an isomorphism | the empty space, the sphere of dimension −1: the unit of the join |
| type I witness with Tate cohomology k⊕k[1] | k[1], ∂=0 | a sphere of dimension −1 whose unit survives |
| type II witness | 0 | a contractible space: the zero of the join |
| a circle (Proposition 7.6) | k[−1] | S¹ |
| the join of r circles (Corollary 7.7) | k[−(2r−1)] | S^{2r−1} |

Consequences.

- *Witnesses from any module.* By (2), one type II pair, for example the 192 pair (claim 102), gives an ARC witness with RHom_sg=k from every module with bounded dual and bounded self-extensions over every algebra: join them. Proposition 8.2 needs a self-orthogonal module; the join needs none. No instance with the 192 pair was computed.
- *Why the chain of Section 7 does not reach type I.* Joins add dimensions, with one more. If both inputs are not perfect and have no singular self-maps of negative degree, then S̄(X) lies in degrees ≥1, so the join has none either. From circles one gets spheres of positive odd dimension only, and the removal step makes S̄=0. A type I witness has S̄=k[1] with ∂=0. So joins make new witnesses of type I only from old ones: by (3) and (4) the join of two sphere objects of dimension −1 is one, and so is the join of a circle with a sphere object of dimension −3.
- *Ordinary and singular sides separate.* For the ordinary groups a point is contractible (Ē=0, Proposition 8.3); for the singular groups it is empty (S̄=k[1]). The difference is the tensor side, S̄=cone(𝒯→Ē).
- *Freezing and the 3-sphere in general.* Items 2 and 3 of the list "What the two families share" in Section 7 are Lemma 8.5 and Theorem 8.6(1). Over the one-point extension R[V] the new simple is rigid, with RHom=k, and its singular endomorphisms are those of V. The tensor product of two such simples has RHom=k and tensor side S̄₁[−1]⊗S̄₂[−1]; for two circles this is k[−4], so the singular endomorphisms are k⊕k[−3]. Both families start from this object: type II removes the class of degree 3 by a deformation, type I reflects it to degree −1.

**Remark 8.8 (symmetric algebras: why type I is a sphere of dimension −1).** Let Λ be a symmetric algebra and M, N modules. The Auslander–Reiten formula with τ=Ω² gives Hom_sg(M,N[n])≅D Hom_sg(N,M[−1−n]) for all n (standard). So for a module M that is not projective:

1. M is an ARC witness if and only if Hom_sg(M,M[n])=0 for n≠0,−1. Then Hom_sg(M,M[−1]) is the dual of the stable endomorphism ring.
2. If S̄(M)≃k[−d] for some d, then d=−1, because the set {0,d} must be stable under n↦−1−n. So over a symmetric algebra the sphere objects are the ARC witnesses with stable endomorphism ring k, and they all have dimension −1.

In the dictionary: over a symmetric algebra the singular self-maps of every module satisfy Poincaré duality of dimension −1, and the unit is dual to the class of degree −1. The only sphere with this duality is the sphere of dimension −1. The same argument works whenever D_sg(Λ) is Hom-finite with Serre functor [n]: then Hom_sg(M,M[n]) is dual to End_sg(M), so a witness needs n≤0, and a sphere object has dimension n.

Witnesses over a symmetric algebra exist over ℚ (proof of Corollary 9.3, step (a)); whether one of them has stable endomorphism ring k was not checked. So the type I pattern k⊕k[1] is the only sphere that a symmetric algebra allows. By Corollary 8.7(3),(4) joins of such witnesses are witnesses of the same kind, over algebras that are no longer symmetric; and the join of such a witness with a circle is again a circle.

In the usual language of triangulated categories: a type II witness is an exceptional object of D_sg(Λ), and it generates a copy of Dᵇ(k) there. A type I witness with pattern k⊕k[1] is a spherical object of dimension −1. Its graded endomorphism algebra k[u]/(u²), |u|=−1, has no room for higher products (the n-th product of u's would have degree 2−2n≤−4), so it is formal, and the thick subcategory generated by the witness is, up to direct summands, the perfect derived category of this graded algebra (standard, for the dg quotient D_sg). So each kind of witness generates a small, explicit subcategory of D_sg(Λ): Dᵇ(k), or the category of one sphere of dimension −1.

**Example 8.9 (a check outside the sphere cases).** Let R=k⟨x,y⟩/(x²,y²,xy+qyx) with q of infinite order. It is self-injective of dimension 4. For λ≠0 let M_λ=R/R(x+λy), of dimension 2. A direct computation gives ΩM_λ≅M_{qλ}, and the stable Hom from M_μ to M_λ is k for μ=λ and for μ=qλ, and 0 otherwise. So Hom_sg(M_μ,M_λ[n])≠0 exactly when qⁿμ is λ or qλ. Each M_λ is a circle object: its singular endomorphisms are k⊕k[−1]. Its tensor side is not zero, because End(M_λ) has dimension 2.

Take V=M₁⊕M_{q³}. Its singular endomorphisms have dimensions 1,1,2,2,1,1 in degrees −3,−2,0,1,3,4, so S̄(V) has dimensions 1,1,1,2,1,1 there. Also V* has dimension 4 in degree 0, and Ē(V) has dimensions 5,2,0,1,1 in degrees 0 to 4. Let Z be the circle of Proposition 7.6 for k[a]/(a²). Proposition 8.3, Theorem 8.6 and Corollary 8.7(1) predict:

```text
cone on V :  Ext(X,X) = k ;   Ext(X,T) of dimensions 9,2,0,1,1 in degrees 1..5 ;   singular endomorphisms as for V
V * Z     :  Ext(X,X) of dimensions 1,0,5,2,0,1,1 in degrees 0..6 ;   Ext(X,T) of dimensions 22,4,0,2,2 in degrees 2..6 ;
             singular endomorphisms of dimensions 1,2,1,2,1,1 in degrees −1,0,2,3,5,6     ( S̄(V*Z) = S̄(V)[−2] )
V * V     :  Ext(X,X) of dimensions 1,25,20,4,10,14,4,1,2,1 in degrees 0..9 ;   Ext(X,T) of dimensions 56,16,0,8,8 in degrees 1..5 ;
             singular endomorphisms of dimensions 1,2,1,2,6,5,3,8,6,2,6,4,1,2,1 in degrees −5..9     ( k plus (S̄(V)⊗S̄(V))[−1], of dimension 49 )
```

The machine confirms every number (over ℚ; the program uses right modules with parameter 2, which is q=1/2 here). The singular class of degree −1 on V*Z comes from the class of degree −3 on V. The case V*V is the only one in which both factors of S̄₁⊗S̄₂ have dimension greater than one.

Machine checks ([computation record](../../../results/auslander-reiten-counterexample/singular-join-formula.md); exact over ℚ with q=2, in the stated degree ranges), twenty cases: circles for k[a]/(aⁿ), n=2,3,4, and for the exterior algebra on two generators; cones on (k[a]/(aⁿ),k), n=2,3, on a circle and on the syzygy of a circle; joins of two circles for the pairs (2,2), (2,3), (3,3) and (2, exterior); the join of three circles; two joins with non-zero tensor side, ΩZ*Z and ΩZ*ΩZ; and the four cases of Example 8.9. For ΩZ*Z and ΩZ*ΩZ the ordinary groups Ext¹(X,X) and Ext²(X,X) have dimensions (0,2) and (4,4), and the singular endomorphisms are k in degrees 0 and 3 only, as Theorem 8.6(2) says. For three circles Ext⁵(X,X)=k and Ext⁵(X,T) has dimension 26, as Corollary 7.7 and Theorem 8.6(3) say. Another session checked five of the cases independently ([its record](../../../results/auslander-reiten-counterexample/mapping-torus-join-and-cones.md)), with the same numbers.

## 9. A toy model: recurrence of the Serre functor

Let S be a smooth projective variety of dimension d over k with a tilting object 𝒯, and B=End_S(𝒯). Then gl.dim B<∞, Dᵇ(mod B)≃Dᵇ(coh S), and DB⊗ᴸ_B− corresponds to the Serre functor −⊗ω_S[d]. So the dynamics of T(B)=B⋉DB is F=−⊗ω_S[d+1], and Theorem A(3) reads:

```text
ARC fails for T(B)  ⟺  there is X≠0 in Dᵇ(coh S) with
                        Extʲ_S(X⊗ω_Sⁿ, X) = 0  for all n≥0 and all j ∉ {−(d+1)n−1, −(d+1)n}.     (9.1)
```

T(B) is symmetric, so ARC for T(B) says that a module without positive self-extensions is projective.

**Theorem G (Serre recurrence).** ARC holds for T(B) in each of the following cases.

1. ω_S or ω_S⁻¹ is ample.
2. S is a surface and the anticanonical linear system contains a smooth curve.

*Proof.* (1) Let X be as in (9.1) and ℰ=RℋHom(X,X), a nonzero perfect complex. For n larger than the amplitude of X all allowed degrees lie below the range of Ext, so RΓ(S,ℰ⊗ω⁻ⁿ)=RHom_S(X⊗ωⁿ,X)=0. If ω⁻¹ is ample, Serre vanishing gives Hʲ(S,ℰ⊗ω⁻ⁿ)=H⁰(S,ℋʲ(ℰ)⊗ω⁻ⁿ)≠0 for large n and a suitable j. If ω is ample, RΓ(S,ℰ⊗ω⁻ⁿ) is dual to RΓ(S,ℰ^∨⊗ωⁿ⁺¹) up to shift, nonzero for large n.
(2) Let E be the curve, i its inclusion, and s the section of ω⁻¹=O(E). By (9.1) with n=1 and j=0, Hom_S(X⊗ω,X)=0. So s: X⊗ω → X is zero, and its cone i_*Li^*X is X⊕X⊗ω[1]. On the smooth curve E the complex Li^*X is a sum of shifted sheaves. By the Krull–Schmidt property X≅i_*G with G=⊕G_p[−p] a nonzero sum of shifted sheaves on E. For a sheaf G_p on E, Li^*i_*G_p≅G_p⊕G_p⊗N⁻¹[1] with N=O_E(E), because the extension class lies in Ext²_E=0. So Ext¹_S(X,X)=Hom_E(Li^*i_*G,G[1]) contains Ext¹_E(G_p,G_p), which is dual to End(G_p)≠0 because ω_E is trivial by adjunction. This contradicts (9.1) with n=0 and j=1. ∎

**Explicit algebras.** Let S_n be the blow-up of ℙ² at n distinct points, with hyperplane class H and exceptional curves Eᵢ. The line bundles O, O(E₁),…,O(E_n), O(H), O(2H) form a full strong exceptional collection: it is obtained from the standard semi-orthogonal decomposition of a blow-up by the mutations 0→O→O(Eᵢ)→O_{Eᵢ}(−1)→0, and the Ext groups are computed by Riemann–Roch and the vanishing of H⁰ and H² in each case. So B_n=End(O⊕⊕O(Eᵢ)⊕O(H)⊕O(2H)) is an algebra with n+3 simple modules and finite global dimension. By Theorem G, ARC holds for T(B_n) for n≤8 points in general position, and for every n when the points lie on a smooth cubic.

**Example 9.2 (an irrational rotation).** Take nine points on a smooth cubic, E its strict transform in S₉ and N=O_E(E), of degree 0. Then ω|_E=N⁻¹. For line bundles A,A′ on E,

```text
RHom_S(i_*A, i_*A′) = RΓ(E, A⁻¹A′) ⊕ RΓ(E, A⁻¹A′N)[−1].
```

Let L have degree 0 and X=i_*L. Then FⁿX=i_*(L⊗N⁻ⁿ)[3n]: the dynamics translates Pic⁰(E) by N. Suppose N is not torsion, which is possible exactly when k is not algebraic over a finite field. Then RHom_S(FⁿX,X)=0 for n≠0,−1, and RHom_S(X,X)=k⊕k[−1]. By Propositions 3.1 and 3.3, a high syzygy M of X over T(B₉) is a non-projective module with

```text
Ext¹(M,M) = k,     Extⁿ(M,M) = 0  for n≥2,
```

Tate self-cohomology k in degrees −2,−1 (weight −1) and 0,1 (weight 0), and Ω³ translates L by N⁻¹. This is the circle of step 1 again, with the torus replaced by an elliptic curve. The parameter space is Pic⁰(E), an elliptic curve and not a torus. A connected linear algebraic group has no nonconstant map to an elliptic curve, so one does not expect this family to be an orbit of a flow of the algebra. If N is torsion of order m, then F^mX≅X[3m] and self-extensions return periodically.

**Corollary 9.3 (a Serre functor with a wandering orbit).** There is a finite-dimensional ℚ-algebra ∇ of finite global dimension such that ARC fails for T(∇)=∇⋉D∇. So Dᵇ(∇) contains X≠0 with RHom_∇(νⁱX[i],X) in degrees −1 and 0 for all i≥0, where ν is the Serre functor.

*Proof.* Let Λ be the 5376 algebra, graded in degrees [0,m] with Λ₀=ℚ⁸, and Z its graded witness (Corollary 3.4). Z is Gorenstein-projective (claim 24) and its Tate self-cohomology lives in degrees −1 and 0 (claim 58's note, last section, for the triangular cone with j=−1; note 164848 for this pair).
(a) Transfer. Put A=Λ⋉DΛ and M̃=A⊗_ΛZ. Since Tor_n^Λ(DΛ,Z)=D Extⁿ_Λ(Z,Λ)=0 for n>0, RHom_A(M̃,M̃)=RHom_Λ(Z,Z)⊕D(Z^*⊗ᴸ_ΛZ) with Z^*=Hom_Λ(Z,Λ). The triangle Z^*⊗ᴸ_ΛZ → RHom_Λ(Z,Z) → Tate(Z,Z) of claim 58's note gives Tor_n^Λ(Z^*,Z)≅Tate^{−n−1}(Z,Z)=0 for n≥1. So Extⁿ_A(M̃,M̃)=0 for n≥1. M̃ is not projective because Λ⊗_AM̃=Z. (This is the symmetric transfer of the October records in the present case.)
(b) Grading. Put D(Λ_j) in degree s−j for some s>m. Then A is graded in degrees [0,s] with A₀=Λ₀, M̃ is graded, and the symmetrizing form gives A_d≅D(A_{s−d}), compatibly with the bimodule structure.
(c) Apply Theorem A(4) to A with ℓ=s. Then ∇ has entries A_{c−r} for 0≤r≤c<s, finite global dimension, and Δ has entries A_{s+c−r}≅D(A_{r−c}), the entries of D∇. So A^{[s]}=∇⋉D∇, and M̃^{[s]} is a witness. The last statement is Theorem A(3). ∎

So a wandering orbit of a Serre functor exists, but the only known one comes from the 5376 example. Theorem G says that it cannot come from a variety with ample or anti-ample canonical bundle, or from a surface with a smooth anticanonical curve.

**Open 9.4.** For n≥10 points in general position −K is not effective and Theorem G does not apply. By Corollary 4.2 the class of a witness X has rank 0 and c₁(X)²=0 (the pairing χ(x⊗ωᵃ,x) is a polynomial in a with leading coefficient r²K²/2). The proof of Theorem G(1) only uses ampleness on the support of X, so a witness is not supported on a closed subset on which ω or ω⁻¹ is ample, in particular not on finitely many points. By Proposition 9.5 below it is not supported on a cubic through nine of the points either, where ω has degree 0 (for very general points). Is there a witness? This is the smallest geometric test for a type I orbit. Remark 9.6 below says what such a witness must look like.

**Proposition 9.5 (no rigid object on a rotated elliptic curve).** Let k be algebraically closed, S a smooth projective surface with a tilting object, and C⊂S a smooth curve of genus one whose normal bundle N has degree 0 and infinite order. Let X≠0 in Dᵇ(coh S) have support in C. Then Ext¹_S(X,X)≠0 or Ext²_S(X,X)≠0. So no X as in (9.1) is supported on C.

*Proof.* (a) Line bundles of degree 0 extend to the formal neighbourhood. Let mC be the m-th thickening of C. The kernel of O*_{mC}→O*_{(m−1)C} is N^{−(m−1)}, which has no cohomology for m≥2. So Pic(mC)=Pic(C). The same holds over the base T=Pic⁰(C), because N^{−j}⊠O_T has no cohomology on C×T: the Poincaré bundle extends uniquely to mC×T. Write M̂ for the extension of M. Tensoring with M̂ acts on complexes supported on C and preserves their Ext groups over S, which are computed on the formal neighbourhood of C.
(b) Rigid objects are constant in connected families. X is the push-forward of a complex on some mC, so X_t=X⊗M̂_t is a family over T. Under the tilting equivalence it is given, locally on T, by a bounded complex of projective B-modules with fixed terms and varying differential. Two such complexes that are isomorphic in Dᵇ(mod B) are isomorphic as complexes, so isomorphism classes are orbits of the automorphism group of the terms on the variety of differentials. Tangent vectors at a differential are degree-one cocycles of the endomorphism complex, and the tangent space of the orbit is the space of coboundaries. So an object with Ext¹=0 has an open orbit (Voigt's argument, as in Proposition 5.1 and in claim 62's note). All X_t have the same Ext groups as X. Hence if Ext¹_S(X,X)=0, the isomorphism class of X_t is locally constant on the connected variety T, and X⊗M̂≅X for every M of degree 0.
(c) Then every cohomology sheaf 𝒢 of X satisfies 𝒢⊗M̂≅𝒢. Let I be the ideal of C. The sheaves 𝒢_j=Iʲ𝒢/Iʲ⁺¹𝒢 on C satisfy 𝒢_j⊗M≅𝒢_j for every M of degree 0. Taking determinants gives Mʳ≅O for r the rank of 𝒢_j and all M, so r=0. So every 𝒢_j is a torsion sheaf and X is supported at finitely many points.
(d) ω is trivial near a finite set, so X⊗ω≅X and Ext²_S(X,X) is dual to Hom_S(X,X)≠0. ∎

This is Law 3 again, for a connected group that acts only near the support: here an elliptic curve of line bundles. It extends the mechanism of Theorem G(2) to curves that are not anticanonical. Example: for n≥10 points, let C be the strict transform of a smooth cubic through nine of them and through no other. Then C²=0 and ω|_C=N⁻¹ has degree 0. It has infinite order when the nine points are very general.

**Remark 9.6 (the shape of a natural type I example).** This is guidance for a search, not a construction. Let X be as in (9.1).

1. By Corollary 4.2 with i=0, dim Ext⁻¹_S(X,X)=dim End_S(X), and (9.1) gives Extʲ_S(X,X)=0 for j≠−1,0. So X is not a shifted sheaf. In the simplest case RHom_S(X,X)=k⊕k[1]: a sphere of dimension −1 in weight 0, as for the 5376 example.
2. One source of such objects: if Ext*(A,A)=k[θ] with |θ|=2 in a triangulated category, then the cone C of θ:A[−2]→A has RHom(C,C)=k⊕k[1]. Proof: RHom(A,C) is the cone of θ on k[θ], which is k in degree 0; RHom(C,C) is the fibre of θ:RHom(A,C)→RHom(A,C)[2], and this map is zero for degree reasons. So a sphere of dimension −1 is the Koszul dual of a polynomial tail in degree 2. This is the relation between the two types in Section 4 (the negative circle), and it suggests looking for a type I witness as the cone of a tail class.
   A variant with two objects: let C and A be exceptional with RHom(A,C)=0 and RHom(C,A)=k⊕k[−2], and let X be the cone of the class of degree 2, C[−2]→A. Then RHom(A,X)=k and RHom(C,X)=k, both in degree 0, and RHom(X,X) is the fibre of a map k→k[2], which is zero. So RHom(X,X)=k⊕k[1]. The smallest category with such a pair is the perfect derived category of the Kronecker quiver with one arrow in degree 0 and one in degree 2; it is not the derived category of an algebra, and there X is fixed by the Serre functor up to shift. Inside Dᵇ(mod B) for an algebra B the orbit of X must also wander: RHom(FⁱX,X) in degrees −1 and 0 for i≥1. An exceptional pair with RHom(C,A)=k⊕k[−2] in Dᵇ(mod B) is therefore the first thing to look for.
3. The support of X is not a closed subset on which ω or ω⁻¹ is ample (proof of Theorem G(1)), and X is not supported on a smooth curve of genus one as in Proposition 9.5. So if the support is a curve D, the numbers K·Dᵢ on its components are not all positive and not all negative. The first surfaces to test are those with a connected curve on which K has both signs, for example a fibre of a ruling that contains a (−3)-curve (K·C=1) together with (−1)-curves (K·C=−1). The existence of a tilting object on such a surface is not checked here.
4. By Remark 3.5 and claim 62 a piecewise hereditary base carries no wandering orbit, for any bimodule K. In the toy model this covers curves. So a natural type I example needs a base that is not piecewise hereditary: a variety of dimension at least 2, or an algebra of global dimension at least 2 outside the piecewise hereditary class.

## 10. Open

1. Classify the null patterns that a filtered deformation can telescope to k. Corollary 6.1 says they are infinite. Theorem R settles the free patterns with one differential in characteristic 0: they are the path fibrations over products of odd spheres and even Eilenberg–MacLane spaces, with an odd sphere of weight 0. Remark 6.3 allows several differentials when all pages are free. Proposition 6.6 treats bases that are suspensions or joins, with one differential. Open: other patterns with a page that is not free (Example 6.5 treats the 4-sphere with two pages), realization of bases other than products of 3-spheres, and characteristic p for free patterns.
2. Find a type I orbit directly. By Theorem A(3) the question for T(B) is: which smooth B have X≠0 with RHom_B(νⁱX[i],X) in degrees −1,0 for all i≥0? Corollary 9.3 gives one such B from the 5376 example, not explicitly. By Theorem F, B must not be fractionally Calabi–Yau; Open 9.4 is the first geometric case.
3. Corollary 4.4 attaches to a pair with bounded dual a rational function, counted by Hom at t=0 and by tensor at t=∞. It is zero when the tensor side is zero: for a type I witness, and for the recorded type II shadow (weights 2 and 0). So it does not separate the two types. Is the tensor side zero for every graded pair as in claim 101, in all weights? Does the case b≠0, with a second telescope on the tensor side, occur? Which rational functions occur for pairs with non-zero tensor side is not worked out. (Later: claim 261 of another session states answers to the two questions: the tensor side is zero whenever the singular endomorphisms are k, and the case b≠0 occurs with a second telescope. It was not checked here.)
4. Finite fields: the recorded orbits with a finite functor (claims 92, 93) are totally orthogonal, but the return (D1) fails at every height. Law 3 excludes twist dynamics there as well, and by Proposition 7.2 a witness needs unbounded Betti numbers.
5. Law 2 looks like a localization statement: the grading is an action of 𝔾_m, its fixed algebra is Λ₀, and the singular Euler characteristic vanishes because Λ₀ is smooth. Proposition 4.5 is a first answer for Λ₀⋉K with K perfect on both sides: the defect sits in weight zero and is Tate cohomology over Λ₀. Claim 219 (another agent, written after claim 204) extends the triangle to every graded algebra whose positive part is perfect over Λ₀ on both sides, and restates the reciprocity by Cartan matrices. A formula for the function Z, and the case of a general graded algebra with singular Λ₀, are open. For the type II algebras every non-negative grading has loops in degree 0.

Next checks for Sections 7 and 8:

- Done by machine in the stated ranges (Section 8, computation record): circles, cones, joins of two and three circles, two joins with non-zero tensor side, and an input with singular classes of negative degree (Example 8.9).
- Not done: the removal step (cubic removal criterion) on a new pair of circles, and a join with the 192 pair (Corollary 8.7(2)).
- Track the signs in Proposition 7.3.
- For r≥3 circles (Corollary 7.7): the removal of the class of degree 2r−1 is not treated in this note. Claim 149 of another session gives a Hochschild deformation, and claim 229 states a removal by an ordinary finite-dimensional algebra; neither was checked here.
- Type I: this note proves no analogue of the chain. A type I witness with stable endomorphism ring k is a sphere object of dimension −1 (Corollary 8.7, Remark 8.8). Joins of circles give positive odd dimensions only, and the removal step gives S̄=0. So what is needed is an operation that lowers the degree. Over a symmetric algebra the duality of Remark 8.8 is one. Claim 262 of another session states a chain of this kind for two Gorenstein inputs (reflection, then a twisted difference cone); it was not checked here. Also known: the 5376 example; the shape in Remark 9.6; closure under joins.

## Canonical implications

- New claims: the exact dynamical criterion for ARC over B⋉K and its T(B) form (Theorem A(2),(3)); the recurrence form of the weight Euler law (Theorem B); ARC for B⋉_σB and for isotopically periodic dynamics (Theorem F); the filtered Euler law and the infinite-telescope corollary (Theorem T, Corollary 6.1); ARC for trivial extensions of geometric tilting algebras with ample or anti-ample canonical bundle or a smooth anticanonical curve, and the rotation example (Theorem G, Example 9.2, Proposition 9.5); a ℚ-algebra of finite global dimension whose trivial extension fails ARC (Corollary 9.3); ARC for graded algebras in degrees 0, 1, 2 with semisimple degree-zero part, and the orbit of a type I witness as an infinite presilting sequence (Remark 3.5, a restatement of claim 62 in the orbit language); the reciprocity for the weight series, its Hom–tensor form (already in the proof of claim 179) with the consequence that a type II shadow with zero tensor side has its degree-three class in weight 0, and the weight-zero defect over a singular degree-zero algebra (Corollary 4.4 with its application, Proposition 4.5); the classification of free one-differential telescopes as path fibrations with an odd sphere of weight 0 (Theorem R); an ARC witness from every free pattern with non-degenerate transgression (Theorem C).
- New claim: for a base that is a suspension or a join, with one differential, the weight Euler law forces weight-wise Euler characteristic 0 of the base, and both factors of a join are spheres of the same parity up to Euler characteristic (Proposition 6.6). Remark 6.4 records products.
- New claims on joins: the join class is a Hochschild value when one input class is (Proposition 7.3); the join keeps a bounded dual and a zero tensor side, so two circles give a witness through the recorded removal criterion (Proposition 7.4, Corollary 7.5); mapping tori of connected graded Frobenius algebras carry circles (Proposition 7.6); iterated joins give odd sphere objects (Corollary 7.7); the cone on any module is self-orthogonal (Proposition 8.3); the join formula for singular endomorphisms, with units, zeros and closure of witnesses (Theorem 8.6, Corollary 8.7). Computation record: `results/auslander-reiten-counterexample/singular-join-formula.md`.
- The theory map gains one organizing statement: witnesses over graded-smooth algebras are null orbits (type I), witnesses with RHom_sg=k are infinite telescopes over a filtered deformation (type II), and flows give neither. Joins act on reduced singular endomorphisms as on reduced cochains of spaces.
