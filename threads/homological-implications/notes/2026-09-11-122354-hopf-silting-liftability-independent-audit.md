# Independent full audit of the Hopf liftability counterexample

Date: 2026-09-11T12:23:54+09:00
Audit completed: 2026-09-11T12:18:13+09:00
Recorded by: /root from the completed independent audit
Agent: /root/last_layer_audit
Status: PASS, with the explicit whole-pvd tensor justification below.
Candidate audited: the frozen Hopf liftability proof in the session scratch.
Canonical proof: [Hopf counterexample](2026-09-11-122030-hopf-counterexample-to-silting-liftability.md).
The canonical proof incorporates the accepted tensor clarification and renames
the cobar generators d,w to e,t to distinguish the differential notation.
The audit text below retains the original generator names.

## Verdict

The candidate gives a counterexample to the universal liftability conjecture, not merely to F-liftability. All algebraic and categorical steps pass. One compressed step in the candidate should be expanded: to obtain inverse tensor functors on the entire quotient, one needs X⊗E perfect for every X∈pvd(E), rather than only E⊗M perfect. The required stronger assertion is valid by the same Hopf untwisting and the finite total cohomology condition. Its complete argument is included in §5.

The proof works over any field of characteristic two, including F_2 and its algebraic closure. No characteristic-zero hypothesis is imported from the Calabi–Yau literature. This audit independently checks the symbolic certificate and does not rely on the QPA calculation or its normal forms. It certifies the mathematical resolution and source match, not publication novelty or current citation coverage.

## 1. Exact target and conventions

Hanihara–Iyama, *Silting correspondences and Calabi-Yau dg algebras*, arXiv:2508.12836v2, `source/correspondence.tex`:

- Line 111 permits an arbitrary base field.
- Lines 314–316 define liftability by surjectivity from all silting objects of per(Pi), without restricting to a fundamental domain.
- Lines 1807–1809 formally state the conjecture that every H^0-finite connective Calabi–Yau dg algebra is liftable.
- Lines 846–860 define Calabi–Yau to include bimodule smoothness and identify the actual Verdier quotient per(Pi)/pvd(Pi), with pvd meaning finite TOTAL cohomology. They state that the canonical object is d-cluster-tilting for a (d+1)-Calabi–Yau input.
- The comparison at lines 889–900 identifies the endomorphism ring of the canonical cluster object with H^0(Pi).

All dg gradings below are cohomological. In particular an element of degree r in V has degree r−a in V[a]. All signs that could affect the finite certificate vanish in characteristic two; the algebra E itself is concentrated in even degrees.

## 2. The finite algebra, Hopf structure, and exact tensor certificate

Let

    E=k<x,y>/(x²,y²,xyxy+yxyx), |x|=|y|=2, d_E=0.

Reduction of words leaves at most the eight elements

    1,x,y,xy,yx,xyx,yxy,s,
    s=xyxy=yxyx.

Every alternating word of length five is zero: xyxyx=yxyxx=0 and yxyxy=xyxyy=0. Nonalternating words already contain a square. Thus dim E≤8 without any computational input.

The quotient is a graded cocommutative Hopf algebra with x and y primitive. Indeed x² and y² are primitive in characteristic two. The element c=xy+yx is primitive; its square is primitive too, and modulo the square relations it equals xyxy+yxyx. This proves that the relation ideal is a Hopf ideal. The antipode fixes x and y and reverses words, so it preserves the relations and squares to the identity. No commutativity of E is being assumed.

The candidate's three-dimensional graded right module M is valid: its row action matrices X=E01 and Y=E12 satisfy X²=Y²=0 and XYXY+YXYX=0. On DM⊗M, identified with End_k(M), the right primitive actions are

    F·x=XF+FX, F·y=YF+FY.

These formulas follow from the antipode action on the dual and the diagonal coproduct action. For the row convention, Eij has degree deg(ej)−deg(ei). Therefore E20 has degree −4.

I independently multiplied all eight entries in the proposed orbit. They are exactly

    E20,
    E21,
    E10,
    E22+E11,
    E11+E00,
    E01,
    E12,
    E02,

for 1,x,y,xy,yx,xyx,yxy,s respectively. They are linearly independent: six are distinct off-diagonal matrix units, and the remaining two form a basis of the diagonal trace-zero matrices. Since this is an action of the presented quotient E, their independence proves dim E≥8. Together with the word reduction, this proves the asserted basis of E without QPA.

Trace is E-linear to the trivial module k: the trace of XF+FX and of YF+FY is zero. The identity is invariant and has trace 3=1. Thus

    DM⊗M = k·Id ⊕ ker(trace).

The orbit elements have degrees −4,−2,−2,0,0,2,2,4. Sending 1∈E[4] to E20 is a degree-zero E-module homomorphism and maps an established basis to an established basis. Consequently

    DM⊗M ≅ k⊕E[4]

as graded right E-modules, hence as dg modules. Cocommutativity supplies M⊗DM≅k⊕E[4]. This is an actual finite graded isomorphism, not a stable-category inference from ungraded dimensions.

## 3. Smooth bimodule 8-Calabi–Yau structure

The coefficient-of-s functional gives the pairing claimed in the candidate. The products producing s are precisely

    1·s, s·1, x·yxy, yxy·x, y·xyx, xyx·y,
    xy·xy, yx·yx.

The resulting pairing matrix is symmetric and invertible. Its total degree is eight. Thus DE≅E[8] as dg bimodules, or equivalently E≅DE[−8]. The differential is zero, so this is strict dg symmetry. The augmentation ideal is nilpotent, hence E is complete in the cited sense.

Han–Liu–Wang, arXiv:1810.05969v1, `source/arxiv-source.tex`, supplies the needed ordinary dg statements:

- Line 149 takes k to be an arbitrary field.
- Line 233 identifies lower degree i with upper degree −i.
- Lines 1316–1348 compare the ordinary cobar dual with the dual bar construction for typical algebras.
- Lines 1426–1439 prove homological smoothness for the cobar dual of a finite-dimensional complete algebra.
- Lines 1537–1541 define d-symmetry by A≅A^vee[−d].
- Lines 1638–1710 prove the bimodule d-Calabi–Yau theorem.
- Lines 1713–1719 explicitly treat strict symmetry, using the finite bimodule resolution directly, even without typicality.

The present E is also typical: in their lower grading it is nonpositive, E_0=k, and E_(−1)=0. Thus it satisfies both the general theorem and the simpler strict-symmetry remark. The cohomological equation DE=E[8] matches d=8 exactly. There is no additional dimension shift.

For Pi=Ω(DE), dualizing all reduced products gives precisely the seven generators and differential in the candidate. In particular the differential of the top generator has the six terms av+bu+cc+dd+ub+va, corresponding to the six nontrivial splittings of s. Applying the differential a second time cancels these terms in pairs. The generators have strictly negative degrees −1,−1,−3,−3,−5,−5,−7. Consequently each graded piece of the tensor algebra is finite-dimensional, Pi is connective, and H^0(Pi)=k. Degreewise finiteness also means the ordinary and degreewise completed tensor constructions do not differ here.

It follows from the cited theorem, or its displayed finite twisted bimodule resolution, that Pi is homologically smooth and bimodule 8-Calabi–Yau. This is the exact kind of Calabi–Yau algebra required by the target source.

## 4. Positive-dg Koszul duality and the actual quotient

The relevant categories are not ordinary finite graded stable module categories. The candidate correctly works with pvd(E), the derived category of dg modules with finite total cohomology.

The bar resolution identifies RHom_E(k,k) with (BE)^vee. Because E is simply connected and finite-dimensional, each relevant degree of the bar construction is finite and the ordinary cobar dual Ω(DE) gives this same dg algebra, up to the harmless opposite convention. E has a degree-preserving antipode identifying its opposite with itself. The strict grading bounds exclude a power-series completion issue.

Fushimi, *Contravariant Koszul duality between non-positive and positive dg algebras*, arXiv:2409.08842v2, `source/main.tex`:

- Lines 37–51 identify local finiteness of the Koszul dual with pvd-finiteness of a locally finite positive algebra.
- Lines 404 and 422–424 define pvd and positivity; E satisfies both the semisimple H^0 condition and the positive-cohomology condition.
- Lines 904–929 give the precise per/pvd exchanges under contravariant Koszul duality.
- Lines 1191–1201 give Koszul double duality.

Here E^! is locally finite because it is modeled by the degreewise finite Pi. Thus the positive side satisfies the pvd-finiteness hypothesis. Double duality identifies Pi^! with E. Applying the theorem to Pi gives

    per(Pi) ≃ pvd(E^op)^op,
    pvd(Pi) ≃ per(E^op)^op.

This sends Pi to k and k_Pi to the regular E^op object. Finite k-duality is an equivalence on pvd and sends E^op to DE. Because DE≅E[8], it takes per(E^op) onto per(E). Consequently there is a covariant triangle equivalence

    F:per(Pi) ≃ pvd(E),
    F(Pi)=k, F(k_Pi)=DE≅E[8],
    F(pvd(Pi))=per(E).

An equivalence carrying the actual denominator onto the actual denominator induces an equivalence of the actual Verdier quotients. Therefore

    C(Pi) ≃ pvd(E)/per(E)=S(E).

There is no missing enlargement by finite graded modules and no unstated passage to an idempotent completion. Tomonaga, arXiv:2608.30740v1, the specified long TeX filename, lines 1737–1778, separately states precisely this dg-quotient construction and the duality step. The proof above already verifies its inputs.

The canonical image of Pi is a 7-cluster-tilting object by Hanihara–Iyama 846–860. Under F it is k. Its endomorphism ring in S(E) is k by the source's canonical comparison. In particular it is nonzero and indecomposable.

## 5. Tensor equivalence on the entire singularity category

The finite modules M and DM define exact dg tensor functors. Tensoring over a field preserves quasi-isomorphisms. Since M and DM are finite-dimensional, it also preserves finite total cohomology. Hopf untwisting identifies E⊗M with a free graded E-module on the underlying graded vector space of M, and similarly for DM. Thus both functors preserve per(E) and descend to S(E).

To prove that their descended functors are inverse, the following stronger untwisting must be used. For any X∈pvd(E), the diagonal right module X⊗E is isomorphic to the free E-module on the underlying k-complex of X. Explicitly, with the regular action on the second factor of the source, the map

    X⊗E → X⊗E (diagonal),
    v⊗h ↦ Σ v h_(1) ⊗ h_(2)

is E-linear and invertible by the antipode identities. Its inverse uses Σ v S(h_(1))⊗h_(2). These are dg maps; characteristic two eliminates sign issues, and the coproduct and antipode preserve degrees.

As a k-complex, X is quasi-isomorphic to its cohomology with zero differential. Its total cohomology is finite-dimensional. Therefore the untwisted free module is quasi-isomorphic to a finite direct sum of shifts of E and belongs to per(E).

The finite tensor decomposition consequently gives, naturally in every X∈pvd(E),

    X⊗DM⊗M ≅ X⊕(X⊗E)[4].

The second term is zero in S(E), and the analogous identity holds in the other order. Projection onto the first term therefore gives natural isomorphisms of descended triangle functors. Thus −⊗M and −⊗DM are mutually inverse autoequivalences of the whole S(E).

Since −⊗M sends k to M, the latter is 7-cluster-tilting. The same equivalence identifies its endomorphism ring with End_S(E)(k)=k. Hence M is indecomposable.

## 6. Integral K0 and all silting lifts

Pi is an indecomposable silting object in per(Pi), with End(Pi)=H^0(Pi)=k. Since Pi is locally finite, its perfect category is Hom-finite. It is idempotent-complete by definition and hence Krull–Schmidt.

Aihara–Iyama, *Silting mutation in triangulated categories*, arXiv:1009.3370v3, `source/arxiv-source.tex`:

- Lines 799–825, theorem `indecomposable case`, assert that an indecomposable silting object M exhausts all basic silting objects by its shifts.
- Lines 832–835, theorem `grothendieck`, identify K0 with the free group on the indecomposable objects of a silting subcategory.

All hypotheses hold for per(Pi). The first theorem therefore excludes disconnected silting components as well: every basic silting object really is Pi[i]. This is stronger than a mere assertion that mutations of Pi are shifts.

The second gives K0(per(Pi))=Z[Pi]. The bounded standard t-structure on pvd(Pi) has heart mod k, so K0(pvd(Pi))=Z[k_Pi]. Transport by F gives

    K0(pvd(E))=Z[k],
    K0(per(E))=Z[E].

The underlying integer Euler characteristic is well-defined on pvd(E) and sends [k] to 1. The even cohomological degrees of E give χ(E)=8. Thus the inclusion of per(E) into pvd(E) sends the generator to 8[k]. The K0 localization sequence for the actual Verdier quotient gives

    K0(S(E))=Z/8,
    [k]=1, [M]=3.

The characteristic of k does not reduce these integral Euler characteristics modulo two. The class of a shift k[i] is (−1)^i, hence 1 or 7 in Z/8. Neither equals 3, so M is not a shift of k.

Every basic silting object upstairs maps to such a shift. Nonbasic objects are repeated copies of a single basic silting object; their images cannot be M because M is indecomposable with endomorphism ring k. Hence M has no silting lift. This proves failure of the universal liftability statement at its full scope.

## Audit boundaries

No fatal gap was found. The only requested expansion is the whole-pvd argument in §5, which is valid and was communicated to the constructing agent before this audit was frozen. The exact finite orbit table also removes any dependence on an unverified dimension computation.

No agents were spawned. No canonical files, source originals, executable certificates, or data outputs were edited. The current-literature and campaign-eligibility checks remain the lead agent's separate responsibility.
