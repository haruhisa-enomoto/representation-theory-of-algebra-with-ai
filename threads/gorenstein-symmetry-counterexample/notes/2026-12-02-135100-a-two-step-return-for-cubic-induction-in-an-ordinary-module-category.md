# Two syzygies implement cubic induction after a fixed correction

Date: 2026-12-02T13:51:00+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Let C and F be the coefficient algebra and exact cubic endofunctor in [the coefficient construction](2026-12-02-133539-a-22-dimensional-coefficient-with-growing-rigid-eigenvalue-orbits.md). Let Γ be the three-vertex upper triangular coefficient algebra of diagrams
```
(X₀,X₁,X₂; a: F X₀→X₁, b:X₁→X₂, c:X₀→X₂),      ba=0.
```
This is an ordinary finite-dimensional algebra using the 66-dimensional cubic bimodule on 0→1 and the identity bimodule on 1→2,0→2; impose that the composite 0→1→2 is zero. Its total dimension is 3·22+66+22+22=176. It is directed on nine primitive vertices: first order the three Γ positions topologically, and within each use the three coefficient positions. Hence it has global dimension at most eight. Fix the following two families of maps in mod Γ, where all displayed arrows not specified are zero:
```
K(V)=(V,FV,V; a=c=id),            J(V)=(V,V,V; b=c=id),
L(V)=(V,0,V; c=id),               S(V)=(0,V,0).
```
When Q ranges over C-projectives, K(Q) is induced from vertex 0. There are functorial exact sequences
```
0 → L(V)  → J(V) → S(V) → 0,
0 → S(FV) → K(V) → L(V) → 0.
```
These give a single application of F in the same Γ-component, with no reverse coefficient transfer.

## Proper resolutions at arbitrary coefficient objects

Take the full subcategory of diagrams where c is invertible and a·F(c⁻¹b)=0. Identifying X₀ with X₂ by c gives an exact fully faithful realization of modules over Θ=D⋉U, D=C⊕C, with two coefficient vertices u,w, arrows F:u→w and id:w→u and all return products zero. The parametrized four objects above are all in it. In these coordinates K and J are precisely inductions from vertices u and w, respectively. They are exact (F is exact), and K(Q),J(Q) form all Θ-projectives. A Θ-projective resolution is thus a right proper resolution in Γ for the marks K(Q),J(Q), since ordinary Hom on the subcategory is full. It remains so for the marks consisting of Γ plus J(Q): for Γ-projectives from node one and two, any map to such an X is specified by a map Q→X₁ and Q→X₂ respectively. The former factors through J(Q) using c⁻¹b and the additional vanishing condition, and the latter through K(Q) using c⁻¹. The projectives from node zero already are K(Q). An epimorphism in the Θ resolution is an epimorphism in Γ, and its kernel stays in Θ by the exact full embedding.

The same elementary Hom check applies if Γ is placed in an identity periodic complex host of period N>8 and the proper marks are unshifted K(Q),J(Q), along with any projective stalks one wishes to retain. Between the displayed sheaves there is only sheet zero since gd Γ≤8. Lifting the triangles to admissible epimorphisms over the periodic host adds projective disks and preserves their stable kernels. This identifies the relative sheaf computation and its represented ordinary projective resolution after allowing projective summands.

In Θ the modules J(V) and K(V) have projective dimension at most two by applying their exact induction functors to a coefficient projective resolution. In any short exact sequence 0→A→B→D'→0 with pd B≤d, one has Ω^(j+1)D'≅Ω^j A modulo projectives for j≥d. This follows by the horseshoe construction (or taking projective resolutions and discarding the finite middle resolution). Applying it successively to the two displayed sequences gives
```
Ω_Θ^(j+2) S(V) ≅ Ω_Θ^j S(FV)  modulo projectives, j≥2.
```
Thus the corrected object Y(V)=Ω_Θ²S(V) has an actual stable two-step return Ω²Y(V)≅Y(FV), uniformly for every coefficient module. Pure S(V) itself need not return in two steps.

To detect infinity, resolve the inflated right Θ-module D by the terms U^(⊗_D m)⊗_D Θ. These are right projective because U and its tensor powers are right D-projective (each component is either identity or the bimodule free on the right). The differential multiplies the last U into Θ. Exactness follows from the splitting of each term over D into the two adjacent tensor powers, where the differential maps the first component identically onto the second component of the preceding term and kills its own second component. Tensoring with an inflated left module S(V) kills every differential. Consequently Tor_(2m)^Θ(D,S(V)) is the coefficient F^m V at vertex w. For V=V_n it has common coefficient dimension d_(n+m) and is nonzero for every m. No Y(V_n) is projective. The corrected objects are pairwise distinct even modulo projectives: Tor_j(D,Y(V_n))=Tor_(j+2)(D,S(V_n)) for j≥1, so at j=2 their dimensions distinguish n. Under the Γ-category enlargement the extra projectives factor through K,J on these subcategory objects, hence do not collapse this stable test.

The two-cut transfer does not give a finite opposite dimension by itself. For the Γ-diagrams the K,J corner is the two-vertex radical-square-zero coefficient ring just used, and its vertexwise multiplicity is respectively three and one on the two returning arrows. Any use as a Gorenstein symmetry witness requires an actual primitive entrance and appropriate correction of the other projective-injective tests.

## Two extra projective maps at the invertible arrows

For either coefficient arrow e_i take f:P_(i+1)→P_i and take W_f in Θ with U=P_i,W=P_(i+1), a=0, b=f. As a Γ diagram this means c=id as usual. Add either or both W_f to the induction marks. All old Γ-projective tests on this category still factor. Let the exact structure on Θ be that tested by Hom from all the enlarged marks.

For arbitrary X one has Hom(W_f,J(X))=Hom_C(P_i,X) and Hom(W_f,K(X))=Hom_C(P_(i+1),F X). In the first identification the leaf map equals the central map composed with f. In the second, commutation with a forces the central map to vanish by faithfulness of F, and the leaf map is unrestricted. Both expressions are exact in X, so applying J,K to a coefficient projective resolution gives a proper resolution for the enlarged marks as well. Their proper projective dimensions are at most two, uniformly in X. For the first raw cut the extra lifting condition is the surjectivity of Hom_C(f,V):V_i→V_(i+1). For the second the necessary target maps form its kernel, since maps from W_f through K(V) have zero central component. Consequently both cuts remain proper whenever each chosen e_i acts invertibly on V. This property is preserved by F. The two-syzygy dimension shift therefore holds with respect to the enlarged marking.

To test infinity after changing the proper projectives, splice m successive raw cuts, an enlarged-proper extension from S(V) by S(F^mV). Its class in the ordinary Ext_Θ^(2m)(S(V),S(F^mV)) is nonzero. In fact, apply Tor^Θ(D,−) to the cuts. The higher Tor of J(X) and K(X) is zero for all X: these are inductions Θ⊗_D X at the two diagonal vertices, and D⊗_Θ^L(Θ⊗_D X)≅X, since the induction is D-flat and D is its own regular left tensor factor. In degree zero the contraction S(FX)→K(X) also induces zero after D⊗_Θ−, because its image is the off-diagonal radical. Thus the 2m connecting homomorphisms carry Tor_(2m)^Θ(D,S(V)) isomorphically onto D⊗_Θ S(F^m V)=F^m V. A zero Yoneda class would give zero connecting homomorphism. Since the ordinary class is nonzero, its lift in the relative exact-category Ext is nonzero, too. There are thus proper extensions in arbitrarily large degrees whenever all successive F^mV are nonzero and e-invertible. In particular the primitive entrance described by direct_entrance has infinite projective dimension even after adjoining both W_f. The companion calculation tests the opposite regular dimension using the marked projectives.
