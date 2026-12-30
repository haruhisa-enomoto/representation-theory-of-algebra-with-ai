# Claims: stable equivalence and the number of nonprojective simples

### 1. One-step simple-minded-system alignment descent

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a basic
selfinjective finite-dimensional `k`-algebra without projective simple
modules. Let `Sigma_A` be its canonical simple-minded system, let `T` be a
Nakayama-stable simple-minded system in `stmod A`, and let `E` be a triangle
autoequivalence. Put `X=E(T) intersect Sigma_A` and assume `X` is nonempty. If
the simple-minded-system cardinality conjecture holds for the complementary
selfinjective corner `eAe`, then `|T|=|Sigma_A|`.

Evidence:
[`notes/2026-08-02-090627-sms-alignment-reduction.md`](notes/2026-08-02-090627-sms-alignment-reduction.md)

Dependencies: Coelho Simoes--Pauksztello simple-minded-system reduction;
the corner identification for a Nakayama-stable subset of canonical simples.

### 2. Constraints on the rank-one base case

Status: proved/agent

Statement: Let `k` be algebraically closed, let `A` and `B` be basic
nonsemisimple selfinjective finite-dimensional `k`-algebras without semisimple
direct summands, and suppose that `A` is local and `stmod A` is triangle
equivalent to `stmod B`. Put `d=dim_k A` and let `n` be the number of simple
`B`-modules. Then `B` has one block; the image of the unique simple
`A`-module is a Nakayama-stable singleton simple-minded system;
`coker(C_B) ~= Z/d` with Smith form `diag(1^(n-1),d)`; and, if `A` is
symmetric, `B` is weakly symmetric. Under a stable equivalence of Morita type
with `A` symmetric, `B` is symmetric and `n=1` is equivalent to
`dim_k Z(B)=dim_k Z(A)`.

Evidence:
[`notes/2026-08-02-092712-rank-one-base-constraints.md`](notes/2026-08-02-092712-rank-one-base-constraints.md)

Dependencies: invariance of simple-minded systems and stable `G_0` under
triangle equivalence; Liu--Zhou--Zimmermann's center criterion in the
Morita-type symmetric case.

### 3. Positive filtration matrices in rank one

Status: proved/agent

Statement: In the setup of Claim `2`, let `T` represent the image of the
unique simple of the local algebra `A`, let `t` be its composition vector over
`B`, and let `m_i` be the lengths of the inverse images of the simple
`B`-modules. There are `P in M_n(N_0)` and `q>=0` such that
`I+C_B P=t m^tr` and `m^tr t=1+(dim_k A)q`. If `n>1`, all entries of `t`
and `m` are at least two and `|det P|=q>0`. For a normalized symmetric
stable equivalence of Morita type, also `C_B m=(dim_k A)t` and
`C_B^(-1)=m m^tr/(dim_k A)-P`.

Evidence:
[`notes/2026-08-02-094641-rank-one-filtration-matrices.md`](notes/2026-08-02-094641-rank-one-filtration-matrices.md)

Dependencies: Claim `2`; realization of stable filtrations after
adding projectives; the Riedtmann-configuration property of a
simple-minded system; normalized biadjoint tensor functors in the symmetric
Morita-type case.

### 4. The sincere syzygy and Auslander--Reiten orbit

Status: proved/agent

Statement: In the symmetric-source rank-one setup, every syzygy
`T_r=Omega^r(T)` of the singleton image is a Nakayama-stable sincere stable
brick: every target simple occurs in both its top and its socle. If the target
has more than one simple, each composition multiplicity is at least two. Its
top and socle vectors `a_r,b_r` are strictly positive and satisfy
`u_(r+1)=C_B a_r-u_r` and `u_(r-1)=C_B b_r-u_r`; moreover
`Hom_st(T_r,T_(r+1))` is one-dimensional, every nonzero element is almost
vanishing, and the middle term of the Auslander--Reiten sequence ending at
`T_r` has sincere top and socle.

Evidence:
[`notes/2026-08-02-100132-sincere-syzygy-orbit.md`](notes/2026-08-02-100132-sincere-syzygy-orbit.md)

Dependencies: Claims `2`--`3`; Serre duality and Auslander--Reiten triangles;
the Riedtmann-configuration property of singleton simple-minded systems.

### 5. Morita-type defect rank in the local base case

Status: proved/agent

Statement: In the symmetric Morita-type rank-one setup, write the two
projective error bimodules as
`N tensor_B M ~= A direct-sum (A tensor_k A)^q` and
`M tensor_A N ~= B direct-sum Q`, and let `P=(p_ij)` record the
`B e_i tensor_k e_j B` multiplicities in `Q`. Then `P` is the positive
filtration matrix of Claim `3`, `dim End_B(T)=1+q`, and
`dim Hom_A(X_i,X_j)=delta_ij+p_ij`. If the target has `n>1` simples, then
`q>=sum_i [top(T):L_i][soc(T):L_i]>=n`, every entry of `P` is positive,
`P t=q m`, and `P+P C_B P=q m m^tr`. The same endomorphism bound holds for
every syzygy `T_r`: `dim End_B(T_r)>=n+1`.

Evidence:
[`notes/2026-08-02-102046-morita-defect-rank.md`](notes/2026-08-02-102046-morita-defect-rank.md)

Dependencies: Claims `3`--`4`; normalized biadjoint tensor functors for
symmetric stable equivalences of Morita type; projective bimodule
decomposition over split basic algebras.

### 6. The endomorphism-socle obstruction

Status: proved/agent

Statement: In the rank-one setup, let `T` be the sincere stable-brick image
and put `E=End_B(T)`. Then `rad(E)` is exactly the ideal of maps factoring
through projectives, and the two-sided socle
`{x in E:rad(E)x=0=x rad(E)}` has dimension at least the number `n` of target
simples. The same holds for every `E_r=End_B(Omega^r T)` in the
symmetric-source setup. Hence the target is local if any `E_r` is Frobenius.
In the Morita-type case, if the defect rank `q_r` of Claim `5` equals `n>1`,
then `rad(E_r)` is its two-sided socle and has square zero.

Evidence:
[`notes/2026-08-02-103345-endomorphism-socle-obstruction.md`](notes/2026-08-02-103345-endomorphism-socle-obstruction.md)

Dependencies: Claims `3`--`5`; sincerity of the singleton simple-minded
system; elementary structure of endomorphism algebras of indecomposable
modules.

### 7. Adjacent-syzygy endomorphism balance

Status: proved/agent

Statement: In the weakly symmetric rank-one setup, let `u_r`, `a_r`, and
`b_r` be the composition, top, and socle vectors of
`T_r=Omega_B^r(T)`, put `q_r=dim_k rad End_B(T_r)`, and put
`h_r=dim_k Hom_B(T_r,T_(r+1))`. Then `b_(r+1)=a_r`, the projective-cover
sequence of `T_r` is the injective-envelope sequence of `T_(r+1)`, and
`q_r=a_r^tr u_r-h_r`, `q_(r+1)=a_r^tr u_(r+1)-h_r`. Consequently
`q_r+q_(r+1)=a_r^tr C_B a_r-2h_r` and
`h_r>=a_r^tr a_r`. Any multi-simple rank-one counterexample therefore
satisfies `a_r^tr(C_B-2I)a_r>=2n` at every point of its syzygy orbit and
has Perron--Frobenius Cartan radius at least `4`. At radius exactly `4`,
every orbit module has Loewy length two, every endomorphism radical is the
square-zero top-to-soc space, `rad(B)^4=0`, and, more precisely,
`u_r=a_r+a_(r-1)` and
`(C_B-2I)a_r=a_(r-1)+a_(r+1)` for every `r`.

Evidence:
[`notes/2026-08-02-111359-adjacent-syzygy-balance.md`](notes/2026-08-02-111359-adjacent-syzygy-balance.md)

Dependencies: Claims `4` and `6`; weak symmetry of the target; elementary
Hom--Ext sequences for a projective-cover/injective-envelope sequence.

### 8. Strict Cartan spectral gap in rank one

Status: proved/agent

Statement: In the symmetric-source triangle rank-one setup of Claims `2`--`7`,
if the target has more than one simple module, then its Cartan spectral radius
is strictly greater than `4`. Hence the rank-one theorem holds whenever the
target Cartan matrix has spectral radius at most `4`.

Evidence:
[`notes/2026-08-02-112404-cartan-radius-gap.md`](notes/2026-08-02-112404-cartan-radius-gap.md)

Dependencies: Claims `3` and `7`; Perron--Frobenius theory for an irreducible
nonnegative integral matrix.

### 9. Cartan identities along a rank-one equivalence

Status: proved/agent

Statement: Over an algebraically closed field let A be basic local symmetric of dimension d, and B basic selfinjective, both node-free and without semisimple factors. For every additive stable equivalence F and every syzygy shift of F, let u be the composition vector of the image of the source simple, m the lengths of the inverse images Xᵢ of target simples, and C the target Cartan matrix. Then Cm=du, and the filtration matrix is Q=mmᵗ/d−C⁻¹, with Qᵢⱼ=dim Hom(Xᵢ,Xⱼ)−δᵢⱼ. The single-source projective error (mᵗu−1)/d equals the ordinary endomorphism radical dimension of the image simple.

Evidence: [Projective summands and the rank-one identities](notes/2026-12-05-144520-composition-vectors-and-ranks-of-maps-through-projectives.md), [adjacent length recurrences](notes/2026-08-02-113745-orbit-wide-filtration-defect.md)

Dependencies: Claims 2–3 and 31.

### 10. Projective-map balance for the inverse simple-minded system

Status: proved/agent

Statement: In the multi-simple symmetric-source triangle rank-one setup, put
`X_r=direct-sum_i X_(r,i)` for the inverse images of the target simples under
the shifted equivalence and `E_r=End_A(X_r)`. The radical of `E_r` is exactly
the ideal of maps through projectives and `E_r/rad(E_r)~=k^n`. If `Q_r`
records the dimensions of its radical Hom-blocks, then every entry of `Q_r`
is positive and
`Q_r-Q_(r-1)=m_r a_(r-1)^tr+a_(r-1)m_r^tr`
`-d a_(r-1)a_(r-1)^tr`. Hence the antisymmetric part of `Q_r` is constant
along the syzygy orbit. Exact neighboring Hom formulas and componentwise
top--soc bounds are given in the evidence note.

Evidence:
[`notes/2026-08-02-115131-inverse-system-projective-map-balance.md`](notes/2026-08-02-115131-inverse-system-projective-map-balance.md)

Dependencies: Claims `7` and `9`; stable orthogonality of a simple-minded
system; Hom--Ext sequences for minimal projective covers over a local
symmetric algebra.

### 11. Frobenius-finite positive boundary and selfinjective reduction

Status: proved/literature

Statement: Let `k` be algebraically closed and let `A` and `B` be
finite-dimensional `k`-algebras with equivalent stable module categories. If
one of `A,B` is Frobenius-finite, meaning that its selfinjective Frobenius part
is representation-finite, then `s_np(A)=s_np(B)`. In particular this holds if
one algebra is representation-finite. More precisely, node elimination
replaces a stably equivalent pair by a node-free pair without changing
`s_np` and while preserving Frobenius-finiteness; the Frobenius parts of the
node-free pair are stably equivalent, and equality of their nonprojective-simple
counts implies equality for the original pair.

Evidence:

- [Representation-finite and Frobenius-finite audit](notes/2026-08-05-221636-representation-finite-and-frobenius-finite-audit.md)
- Roberto Martínez-Villa, *The stable equivalence for algebras of finite
  representation type*, *Comm. Algebra* **13** (1985), Theorem 3.4, printed
  page 1013 / PDF page 23
- Changchang Xi and Jinbi Zhang, *New invariants of stable equivalences and
  Auslander--Reiten conjecture*, *Math. Ann.* **394** (2026), article 99;
  arXiv:2207.10848v5, TeX lines 148--195, 487--531, and 851--887

Dependencies: none

### 12. Finite mesh density and the infinite radical

Status: proved/agent

Statement: For a representation-finite selfinjective finite-dimensional algebra over any field, each stable irreducible component with N vertices and radical nilpotency index L contains N/L nonprojective simple vertices. Hence arbitrary additive stable equivalences preserve the count whenever one algebra is Frobenius-finite over any field. In every infinite stable Auslander–Reiten component of a finite-dimensional selfinjective algebra over an algebraically closed field, its almost-vanishing Serre maps belong to every radical power.

Evidence: [Valued mesh and descent to arbitrary fields](notes/2026-12-05-144151-valued-mesh-counts-over-arbitrary-fields.md), [Mesh proof and obstruction](notes/2026-11-19-074802-finite-mesh-density-and-the-infinite-radical.md)

Dependencies: Xi–Zhang's node and Frobenius-part reductions, the valued radical-layer theorem, and the Dynkin Hom-configuration and exceptional-sequence theorems of Coelho Simões.

### 13. Simple counts from a graded hereditary model

Status: proved/agent

Statement: Over an algebraically closed field let A be basic nonnegatively graded Frobenius, with degree-zero primitive idempotents and homogeneous Frobenius functional of degree c>0. Suppose its graded stable category D is triangle equivalent to Dᵇ(kQ) for a finite acyclic quiver, or to Dᵇ(H) for a noetherian hereditary Hom-finite abelian category H with Serre functor τ[1] and τ exact on H. Every ordinary simple-minded system has rank K₀(D)/c members. Arbitrary additive stable equivalences therefore preserve the number of nonprojective simples in these cases, including radical-cube-zero selfinjective algebras and trivial extensions of canonical algebras.

Evidence: [Graded theorem and radical-cube-zero application](notes/2026-11-19-074802-graded-hereditary-count-and-radical-cube-zero.md), [Finite-length tilted heart](notes/2026-12-05-152944-counting-simple-systems-in-a-hereditary-sheaf-model.md), [Symmetric double cover and cyclic descent](notes/2026-11-19-074802-separated-quiver-and-cyclic-cover-counts.md)

Dependencies: Koenig–Liu, Amiot–Oppermann, Jin, Keller, Coelho Simões–Pauksztello–Ploog, Chen, and Happel–Reiten–Smalø tilting.

### 14. Independence for modules of Loewy length at most two

Status: proved/agent

Statement: Let A be basic weakly symmetric over an algebraically closed field, with every indecomposable projective of Loewy length at least three. For any pairwise stably Hom-orthogonal collection of nonzero indecomposable modules killed by rad² A that detects all nonzero stable objects by maps into the collection, its top and radical vector pairs are independent and span an isotropic subspace for the standard alternating form. Its size is at most the number of simples.

Evidence: [Layer-vector proof](notes/2026-11-19-074802-independence-of-short-module-layer-vectors.md)

Dependencies: None.

### 15. Bilateral descent by finite semibricks

Status: proved/agent

Statement: For an additive stable equivalence between basic selfinjective algebras without semisimple factors over an algebraically closed field, suppose corresponding nonempty sets of r objects on both sides can be moved by stable autoequivalences to Nakayama-stable subsets of Nakayama-stable left- or right-finite semibricks. Then an additive stable equivalence between selfinjective corners of derived-equivalent models reduces both nonprojective-simple counts by r.

Evidence: [Descent proof](notes/2026-11-19-074802-bilateral-semibrick-descent.md)

Dependencies: Asai, Al-Nofayee, Chan–Koenig–Liu, and Zhang.

### 16. Local Hopf algebras and braided tensor sources

Status: proved/agent

Statement: Over an algebraically closed field every stable simple-minded system is a singleton for a finite-dimensional nonsemisimple local Hopf algebra and for a nontrivial finite-dimensional diagonal multigraded pre-Nichols algebra, including finite-dimensional Nichols algebras of diagonal type and ordinary exterior algebras. Arbitrary additive stable partners have one nonprojective simple. In the local pivotal Hopf case in characteristic p>0 dividing the dimension, the unique member is tensor-invertible in the stable category.

Evidence: [Tensor orbit criterion and diagonal braided algebras](notes/2026-11-19-083857-local-hopf-algebras-and-diagonal-nichols-algebras.md), [Pivotal and exterior tensor-invertibility arguments](notes/2026-11-19-074802-local-pivotal-and-exterior-algebra-counts.md)

Dependencies: Koenig–Liu stable systems, rigid tensor adjunction, multigraded lifting and the Nichols shuffle construction.

### 17. Cyclic orbit algebras of hereditary quiver type

Status: proved/agent

Statement: Let B be basic and connected over an algebraically closed field, derived equivalent to kQ for a finite acyclic quiver. For an admissible infinite cyclic action generated by g on its repetitive algebra with finite-dimensional orbit algebra, write gᴺ on vertices as translation by d>0 layers, inverting g if needed. Every simple-minded system downstairs lifts to a generating orthogonal system with |Q₀| orbits under the Nakayama functor upstairs. The size downstairs and the nonprojective-simple count both equal d|Q₀|/N.

Evidence: [Repetitive cover and count](notes/2026-11-19-074802-hereditary-type-repetitive-orbit-counts.md), [Generation under orbit projections](notes/2026-11-19-074802-transport-of-generation-between-orbits.md)

Dependencies: Happel, Keller, covering density, Jin, Coelho Simões–Pauksztello–Ploog, and Koenig–Liu.

### 18. Multigraded twists and quantum complete intersections

Status: proved/agent

Statement: Over an algebraically closed field a bicharacter twist of a split basic ℤʳ-graded selfinjective algebra with homogeneous socle and degree-zero vertices preserves the set of cardinalities of generating stable simple systems if the twist is selfinjective with the same vertices and degree-zero simples. This transfers the singleton result for truncated polynomial rings to quantum complete intersections with arbitrary nonzero parameters.

Evidence: [Tensor argument for the commutative case](notes/2026-11-19-075149-truncated-polynomial-simple-count.md), [multigraded twisting](notes/2026-11-19-075149-multigraded-twisting-and-quantum-complete-intersections.md)

Dependencies: Koenig–Liu stable systems, open-orbit gradability, and tensor duality in the finite graded cover.

### 19. Artinian plane complete intersections and low complexity

Status: proved/agent

Statement: Over an algebraically closed field, every stable simple-minded system of a commutative Artinian local selfinjective algebra of embedding dimension two is a singleton, and every additive stable partner has one nonprojective simple. Over an Artinian local complete intersection of codimension at least two, two modules with stable Hom zero in both directions have zero Tate Ext in every degree in both directions if one module has complexity at most two. For codimension at least three every member of every simple-minded system has complexity at least three.

Evidence: [Proof and Tor rigidity hypotheses](notes/2026-11-19-083857-plane-complete-intersections-and-low-complexity.md)

Dependencies: Huneke–Jorgensen–Wiegand, Bergh–Jorgensen, symmetric stable Serre duality and Koenig–Liu.

### 20. One truncated-polynomial factor in the local socle quotient

Status: proved/agent

Statement: Let A be nonsemisimple basic local selfinjective over an algebraically closed field, with radical J. If A/soc A is a fiber product over k of a local algebra and k[z]/(zⁿ), n≥2, then its stable simple-minded systems are exactly {Ωʳk}, r∈ℤ. This conclusion also holds if ann(J²) is not contained in J² or if dim J²/J³≤1. Each such source has one nonprojective simple in every additive stable partner.

Evidence: [One factor with arbitrary complementary multiplication](notes/2026-11-19-091312-detecting-the-simple-from-one-truncated-polynomial-factor.md), [Top–socle equation for separate chains](notes/2026-11-19-083857-simple-minded-systems-for-local-algebras-with-separate-radical-chains.md), [Radical layers of stretched sources](notes/2026-11-19-083857-small-local-sources-and-mixed-extensions.md)

Dependencies: Claim 21.

### 21. Restrictions from top-to-socle deformations

Status: proved/agent

Statement: Let A be basic local selfinjective over an algebraically closed field with J=rad A and J²≠0. For every nonsimple projective-free member X of a stable simple-minded system and z∈J∖J², either soc X⊆zX or ker(z on X)⊆JX. If A/soc A is commutative, every syzygy of every member of a system of size greater than one has top and socle dimensions at least two. If A is commutative standard graded of Loewy length c+1, every nonsimple projective-free stable brick has Loewy length c.

Evidence: [Deformations, radical filtrations and Loewy bounds](notes/2026-11-19-083857-top-to-socle-deformations-and-loewy-length.md)

Dependencies: Open orbits of members of a generating orthogonal system.

### 22. Simple systems over a fixed socle quotient

Status: proved/agent

Statement: Over an algebraically closed field, a fixed identification of socle quotients of basic selfinjective algebras without semisimple factors matching their Nakayama permutations identifies their simple-minded systems as sets of modules. The syzygy of any open-orbit module over the quotient is independent of the lift. For every simple-system member all integral syzygy shifts and their stable Hom dimensions against arbitrary quotient modules in either direction are independent of the lift.

Evidence: [Fixed socle data and the generation test](notes/2026-12-29-120703-simple-systems-under-socle-deformations-and-counting-at-loewy-length-four.md#fixed-socle-data), [Semilinear action on projective presentations](notes/2026-11-19-091312-syzygies-of-open-orbit-modules-across-socle-equivalent-algebras.md), [Cover formulas and opposite algebras](notes/2026-11-19-083857-stable-morphism-dimensions-in-families-of-socle-extensions.md)

Dependencies: Claim 94 and the open-orbit argument of Claim 13.

### 23. Zhang twists by connected groups of graded automorphisms

Status: proved/agent

Statement: For a nonsemisimple basic local Frobenius algebra over an algebraically closed field with an integer grading and homogeneous socle, a Zhang twist by an element of a connected abelian algebraic group acting rationally by graded automorphisms preserves the set of cardinalities of ordinary stable simple-minded systems. The same holds in arbitrary split basic Frobenius rank if the group preserves a homogeneous Frobenius functional and the algebra has no semisimple factors.

Evidence: [Graded twist proof and unipotent twists of exterior algebras](notes/2026-11-19-083857-zhang-twists-by-connected-graded-automorphisms.md), [Many-vertex twists and the Nakayama representative](notes/2026-12-05-190453-symmetric-counterexample-reductions-from-nakayama-classes-and-graded-twists.md)

Dependencies: Open-orbit gradability, graded generation and Koenig–Liu.

### 24. Local right coinvariants of pivotal smash products

Status: proved/agent

Statement: Let G be finite of order invertible in an algebraically closed field and A a finite-dimensional nonsemisimple basic local algebra. Suppose H=A#kG is a pivotal Hopf algebra with G group-like, the augmentation projection to kG a Hopf map, and A its right coinvariants. If the action of each g on A belongs to the identity component of Aut(A), every stable simple-minded system over A is a singleton and every additive stable partner has one nonprojective simple.

Evidence: [Separable induction and rigid duality](notes/2026-11-19-083857-local-coinvariants-of-pivotal-hopf-algebras.md)

Dependencies: Koenig–Liu, open orbits and Maschke averaging.

### 25. Tensor extension and flat descent of mixed vanishing

Status: proved/agent

Statement: For local Frobenius sources over an algebraically closed field, the property that mutual stable Hom vanishing implies vanishing of mixed Ext¹ descends along finite faithfully flat local extensions of commutative source algebras. It passes from B to B⊗H for finite-dimensional local Hopf H. If B has the property, every stable simple-minded system over B⊗H is also a singleton for a nontrivial finite-dimensional connected positively lattice-graded braided Hopf factor of bicharacter type with bijective antipode and homogeneous Frobenius pairing. This includes arbitrary truncated-polynomial factors tensored with a commutative plane complete intersection.

Evidence: [Scalar extension, internal Hom and graded lifts](notes/2026-11-19-091312-tensor-extension-and-flat-descent-of-mixed-vanishing.md)

Dependencies: Claims 16 and 19 for the applications, Frobenius tensor adjunction and Koenig–Liu.

### 26. Mixed two-generator Frobenius algebras

Status: proved/agent

Statement: Let k be algebraically closed of characteristic different from two, l,m≥2, h≠0 and qˡ=1. Every additive stable partner of k⟨x,y⟩/(yx−qxy,x²y,yˡ−hxᵐ) has one nonprojective simple, and every Nakayama-stable simple-minded system is a singleton. The singleton result holds for every simple-minded system when ord(q) divides l/gcd(l,m). For the sign-skew plane, every pair of homogeneous relatively prime positive-degree forms in its central elements x²,y² also gives a quotient whose stable simple-minded systems are singletons.

Evidence: [Twisted hypersurface periodicity, Nakayama orbits and central forms](notes/2026-11-19-091312-mixed-relations-and-normal-hypersurface-sections.md)

Dependencies: Koenig–Liu, Araya–Iima–Takahashi, Xi–Zhang, Dugas and the change-of-rings exact sequence.

### 27. Hypersurface sections of the ordinary four-line curve

Status: proved/agent

Statement: Over an algebraically closed field let T be the completion at the vertex of the homogeneous coordinate ring of four distinct projective plane points with no three collinear. For every nonzerodivisor h in the square of its maximal ideal, every stable simple-minded system over T/(h) is a singleton. This includes k[[x,y,z]]/(f,g,h) where the quadratic initial forms of f,g meet transversely at four points and h has the indicated property on their curve. Arbitrary additive stable partners have one nonprojective simple.

Evidence: [Restriction to the curve, the four-subspace quiver and filtered equations](notes/2026-11-19-091312-four-line-sections-and-ternary-quadratic-complete-intersections.md)

Dependencies: Claim 19, Bergh–Jorgensen, Gélinas, Keller, Keller–Murfet–Van den Bergh and Koenig–Liu.

### 28. Small local selfinjective sources

Status: proved/agent

Statement: Over an algebraically closed field every additive stable partner of a nonsemisimple basic local selfinjective algebra of dimension at most seven has one nonprojective simple in characteristic other than seven. In characteristic seven this holds through dimension six and for commutative sources through dimension seven. The sole remaining socle quotient in dimension seven has yx−xy=y²=x³, x⁴=0 and all mixed cubic words zero.

Evidence: [Six- and seven-dimensional reductions and Jordan relations](notes/2026-11-19-091312-local-frobenius-sources-of-dimensions-six-and-seven.md), [Characteristic two, trilinear reduction and the even-subring obstruction](notes/2026-11-19-091312-the-eight-dimensional-commutative-case-and-the-even-subring.md), [Jordanian twisting and modular scalar extension](notes/2026-12-05-202902-simple-counts-for-the-exceptional-seven-dimensional-frobenius-algebra.md)

Dependencies: Claims 19–22, 25–27 and 38, and the modular crossed-product argument in the evidence.

### 29. Descent by composition factors in both directions

Status: proved/agent

Statement: Let F be an additive stable equivalence between basic node-free selfinjective algebras without semisimple factors over an algebraically closed field. Suppose nonempty proper Nakayama-stable subsets I,J of the simples contain all composition factors of one another’s images under F⁻¹,F respectively, using projective-free representatives. Put e,f equal to the complementary idempotents. Both the supported quotients A/AeA,B/BfB and the complementary corners eAe,fBf are stably equivalent pairs. Their nonprojective-simple count differences sum to the original difference. A counterexample minimal in total nonprojective simple count can be chosen in this selfinjective class, and its directed composition-factor graph on Nakayama orbits must be strongly connected for every such F. F matches the simple modules indexed by those i∈I whose projective covers have a composition factor outside I with the corresponding boundary simples of J. The selfinjective corners on the remaining interior vertices carry the entire supported discrepancy.

Evidence: [Supported subcategories, projective simples in the quotient, and strong connectivity](notes/2026-11-19-092159-descent-by-composition-factors.md), [boundary simples and interiors](notes/2026-12-05-162934-matching-boundary-simples-and-interior-corners.md), [Morita-type restrictions and syzygies](notes/2026-12-05-162934-morita-type-restrictions-and-syzygy-cuts.md)

Dependencies: Claim 11, Martínez-Villa on minimal exact sequences and the canonical bi-perpendicular corner theorem.

### 30. Relations beyond meshes and suspensions

Status: proved/agent

Statement: For a representation-infinite selfinjective algebra over an algebraically closed field k, the triangle relations modulo the almost split triangle relations in the stable split Grothendieck group contain an element of infinite order. For k[x,y]/(x²,y²) in characteristic two this quotient contains a free abelian subgroup of rank |k|. After also dividing by all relations [X]+[ΩX], it still contains a direct sum of |k| copies of ℤ/2.

Evidence: [Finite support of mesh pairings and one-periodic test modules](notes/2026-11-19-092303-relations-beyond-meshes-and-suspensions.md)

Dependencies: Almost split triangles and complete projective resolutions.

### 31. Composition vectors under additive stable equivalences

Status: proved/agent

Statement: Let F with inverse G be an additive k-linear stable equivalence between basic node-free selfinjective finite-dimensional algebras A,B without semisimple factors over any field. Let U have as columns the composition vectors of the projective-free F(Sᵢ), let P′ⱼ cover the target simple Lⱼ, and write p for the k-dimension of maps through projectives. For every module X, U c_A(X)=c_B(FX)+C_B q, where qⱼ=p_A(G soc P′ⱼ,X)/dim End(Lⱼ). For split algebras with nonsingular Cartans the rational pairing dim Hom(X,Y)−c(X)ᵗC⁻ᵗc(Y) on projective-free representatives is invariant.

Evidence: [Connecting maps and the composition-vector formula](notes/2026-12-05-144520-composition-vectors-and-ranks-of-maps-through-projectives.md)

Dependencies: Cone-object transport as in Claim 29.

### 32. Galois characters of simple sets

Status: proved/agent

Statement: Let k be perfect and let A and B be stably equivalent finite-dimensional k-algebras. The rational permutation characters of Gal(k̄/k) on the nonprojective simples after extension to k̄ agree if A is selfinjective with radical cube zero, or if both geometric basic algebras are connected Brauer graph algebras. In particular the counts agree over every intermediate algebraic extension of k.

Evidence: [Radical-cube-zero forms](notes/2026-12-05-145956-simple-permutation-characters-for-radical-cube-zero-forms.md), [Brauer graph forms and fixed Cartan entries](notes/2026-12-05-145956-simple-permutation-characters-for-brauer-graph-forms.md)

Dependencies: Claims 12, 13 and 31, and the Antipov–Zvonareva split count.

### 33. Graded projective maps, signature, and weights of extensions

Status: proved/agent

Statement: Let A,B be basic node-free selfinjective algebras without semisimple factors over an algebraically closed field, additively stably equivalent. Suppose A is graded symmetric of symmetrizing degree c with degree-zero primitive idempotents. For graded lifts of the inverse target simples, the graded projective-factor Hom matrix on these lifts and the original projectives is Laurent-unimodular. For odd c the ordinary Cartan signatures agree.

Evidence: [Radical filtrations, projective maps and Cartan forms](notes/2026-12-05-150452-graded-projective-maps-cartan-signatures-and-simple-counts.md)

Dependencies: Graded lifts from Claim 13 and stable cone transport.

### 34. The positive Cartan monoid of a transported simple system

Status: proved/agent

Statement: Let Xᵢ be the inverse simple images under an additive stable equivalence between node-free basic selfinjective algebras A,B without semisimple factors over an algebraically closed field. The nonnegative integral vectors a for which ⊕ Xᵢ^{aᵢ} is the cone of an endomorphism in stmod A form exactly C_B ℕⁿ. For local symmetric A the target has one simple exactly when a free module degenerates to a positive power under direct sum of one Xᵢ.

Evidence: [Cones, free degenerations and the positive Cartan monoid](notes/2026-12-05-154556-the-positive-cartan-monoid-from-cones.md)

Dependencies: Claims 29 and 31.

### 35. Finite-field reduction for stable equivalences of Morita type

Status: proved/agent

Statement: For a stable equivalence of Morita type over any field k, the discrepancy in nonprojective-simple counts after extension K/k is the difference of sums, over the original nonprojective simples on the two sides, of the numbers of points in Spec(Zᵢ⊗ₖK), with Zᵢ the simple endomorphism centers. Purely inseparable extension preserves the discrepancy. A counterexample of Morita type over any field yields one over a finite field, of the same characteristic in positive characteristic and in arbitrarily large positive characteristics for a characteristic-zero counterexample.

Evidence: [Simple centers, inseparability and arithmetic specialization](notes/2026-12-05-155322-finite-field-reduction-for-stable-equivalences-of-morita-type.md)

Dependencies: Liu’s exact-functor correspondence for projective simples, resolving-pic:30 and its finite-Galois cycle-count and Chebotarev inputs.

### 36. Independent positive gradings for a stable equivalence of Morita type

Status: proved/agent

Statement: A ground stable equivalence of Morita type between selfinjective algebras preserves the nonprojective-simple count over any field if, after geometric basic reduction and deletion of semisimple factors, A has a nonnegative homogeneous Frobenius grading of positive Frobenius degree with finite-global-dimension A₀, and B admits an independent nonnegative grading with semisimple zero part. Over an algebraically closed field any group of possibly semilinear automorphisms of A preserving the simple-image system has equal rational permutation characters on that system and the ordinary simple labels.

Evidence: [Two gradings and the lowest Cartan coefficient](notes/2026-12-05-161712-independent-positive-gradings-and-the-simple-count.md), [Permutation characters and geometric descent](notes/2026-12-05-183351-permutation-characters-under-independent-positive-gradings.md)

Dependencies: Rouquier's grading transfer and the commuting-torus argument for finite-global-dimension Cartans.

### 37. Specialization of finite models of stable equivalences

Status: proved/agent

Statement: For split basic selfinjective algebras over any field, an equivalence of the canonical dg singularity categories specializes to stable equivalences over finite fields preserving the simple counts. The same holds under the linked finite comparison of Tate operations up to arity 3W−1, where W bounds the indicated extension filtrations.

Evidence: [Finite dg models](notes/2026-12-05-161712-specialization-of-stable-equivalences-with-dg-models.md), [finite comparisons and an obstruction to Frobenius descent](notes/2026-12-05-161712-finite-tate-operations-and-frobenius-descent.md)

Dependencies: Claims 11, 29 and 31.

### 38. Realization of simple-minded systems by stable equivalences of Morita type

Status: proved/agent

Statement: Let A be basic selfinjective with no semisimple factors. Suppose A/rad A and the endomorphism division rings of a finite system of pairwise orthogonal stable bricks Xᵢ are separable over the ground field. If the system generates stmod A by unshifted extensions, sums and summands, a finite-dimensional basic selfinjective algebra C admits a stable equivalence of Morita type to A whose ordinary tensor functor takes its simples to exactly the projective-free Xᵢ. For an image system of B-simples the projective radical-layer multiplicities of C coincide with those of B under the corresponding labels.

Evidence: [Positive Tate operations, finite Loewy length and ordinary realization](notes/2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md)

Dependencies: Keller’s twisted-object construction and Claim 29 for the comparison with a prescribed additive partner.

### 39. Prime-field tests for arbitrary additive stable equivalences

Status: proved/agent

Statement: For each prime p, the simple-count conjecture for arbitrary additive stable equivalences over all perfect fields of characteristic p is equivalent to its Morita-type case for selfinjective algebras over Fₚ. A counterexample over one algebraically closed field gives one over every field of its characteristic. In characteristic zero it also gives examples over every field of every sufficiently large positive characteristic. Failure over each fixed finite field is recursively enumerable.

Evidence: [Replacement, specialization and restriction to prime fields](notes/2026-12-05-163727-prime-field-tests-for-arbitrary-stable-equivalences.md), [field propagation and bounded certificates](notes/2026-12-05-170511-field-propagation-of-split-counterexamples.md)

Dependencies: Claims 11, 35 and 38.

### 40. A Koszul target for a positively graded Frobenius algebra

Status: proved/agent

Statement: Over a perfect field, an arbitrary additive stable equivalence between basic node-free selfinjective algebras without semisimple factors preserves the count if the geometric source admits a nonnegative Frobenius grading of positive homogeneous Frobenius degree with finite-global-dimension zero part, and the vertex module of the ordinary geometric target Yoneda algebra has a finite resolution by finitely generated graded projectives. A Koszul grading of the geometric target suffices. For any group of semilinear automorphisms of the geometric source preserving the transported system, the two rational permutation characters agree.

Evidence: [Serre orbit multiplication and the two graded Euler series](notes/2026-12-05-163727-the-serre-orbit-algebra-and-a-koszul-simple-count.md), [least internal weights and a local target](notes/2026-12-05-163727-local-graded-algebras-with-escaping-resolution-degrees.md), [Frobenius sources and equivariant descent](notes/2026-12-05-192129-the-serre-orbit-test-for-frobenius-sources-over-perfect-fields.md), [gradings forced by radical layers](notes/2026-12-05-192129-gradings-forced-by-the-radical-layers-of-a-stable-partner.md)

Dependencies: Claims 33, 36 and 38.

### 41. Finite universal-extension test for a singleton

Status: proved/agent

Statement: Let B be split basic, connected, nonsemisimple and selfinjective. A Nakayama-fixed stable brick X with scalar stable endomorphisms generates stmod B by unshifted extensions and summands exactly when its tower of universal extensions by X reaches a projective. Generation requires cyclic finite stable Grothendieck group and forces the tower to terminate with exactly |det C_B| factors X. Over any field, a split symmetric multivertex B with fourth radical power zero admits no generating singleton with scalar stable endomorphisms.

Evidence: [Universal extensions, short projectives and a Frobenius grading](notes/2026-12-05-170511-universal-extensions-and-singleton-generation.md), [the characteristic-two reduction](notes/2026-12-05-192129-mixed-characteristic-transfer-for-short-symmetric-algebras.md)

Dependencies: Claims 38, 40 and 44.

### 42. Galois descent of simple systems and cyclic group actions

Status: proved/agent

Statement: Over a perfect field every Galois-stable geometric system of orthogonal scalar stable bricks generating the selfinjective stable category by unshifted extensions and summands descends to such a system of division objects, one per Galois orbit. Over an algebraically closed field, if a cyclic algebra action of order invertible in the field preserves a generating stable system and the permutation characters on it and the ordinary simples differ, a crossed product by a subgroup has a Morita-type partner with a different nonprojective-simple count. Semisimple blocks are removed in both assertions.

Evidence: [Descent, crossed products, equivariant signatures and modular Cartans](notes/2026-12-05-170511-galois-descent-and-cyclic-actions-on-generating-stable-bricks.md)

Dependencies: Claims 33 and 38.

### 43. A transitive simple system over a graded Frobenius algebra

Status: proved/agent

Statement: Suppose A is a split basic nonnegatively graded Frobenius algebra over an algebraically closed field without semisimple blocks, with a homogeneous Frobenius functional of positive degree and finite-global-dimension A₀. If a group of algebra automorphisms, possibly semilinear, acts transitively on a generating system of orthogonal scalar stable bricks, the rational permutation characters on that system and on the ordinary simples agree. Over a perfect field with such a geometric grading, a generating singleton with division stable endomorphisms forces a single nonprojective ground simple.

Evidence: [Normalization of lifts, radical layers, and Cartan widths on fixed spaces](notes/2026-12-05-173110-graded-frobenius-algebras-with-a-transitive-simple-system.md), [Simultaneous labels for arbitrary automorphisms](notes/2026-12-05-183132-transitive-simple-systems-for-unmarked-frobenius-gradings.md)

Dependencies: Claims 38 and 42.

### 44. Formal lifting and decomposition maps for Morita-type equivalences

Status: proved/agent

Statement: Over any field every one-parameter formal associative deformation of either endpoint of a stable equivalence of Morita type has a simultaneous lift of the two algebras and given bimodules, with their tensor decompositions over the power-series ring. For split residues without semisimple factors the specified pair also lifts along every finite free lift of either endpoint to a complete discrete valuation ring, including mixed characteristic. Over a complete discrete valuation ring with split special fibers any such pair induces chain-homotopy equivalences of the integral two-term decomposition maps. The total simple-count difference is equal on the special and generic fibers, including geometric generic fibers over algebraically closed residue fields.

Evidence: [Lifting the bimodules and splitting the tensor products](notes/2026-12-05-175931-lifting-both-bimodules-along-an-associative-deformation.md), [Chain homotopies for the two decomposition maps](notes/2026-12-05-175931-chain-homotopy-of-decomposition-maps.md), [Mixed-characteristic lifting](notes/2026-12-05-190453-mixed-characteristic-lifts-and-positive-semidefinite-cartans.md)

Dependencies: Pan, arXiv:2611.32253v2, on the triangular algebra and biadjoint normalization.

### 45. Smoothable Gorenstein algebras and decomposition kernels generated by roots

Status: proved/agent

Statement: Over an algebraically closed field every stable simple-minded system of a connected nonsemisimple symmetric special fiber of a symmetric order with split semisimple generic fiber has the ordinary simple count if the integral decomposition map is surjective and its kernel is generated by differences of generic simples. In particular every additive stable partner of a smoothable commutative local nonsemisimple Gorenstein algebra has exactly one nonprojective simple. This covers every Artinian local complete intersection in every characteristic and embedding dimension. Over a perfect field the count holds for commutative selfinjective sources with smoothable nonsemisimple geometric local factors.

Evidence: [Virtual projective characters, central idempotents and the root count](notes/2026-12-05-175931-simple-counts-for-smoothable-artinian-gorenstein-algebras.md)

Dependencies: Claims 11, 38 and 44. Kessar–Linckelmann for comparison with the integral kernel isometry. Casnati–Jelisiejew–Notari for the small-length application.

### 46. Weakly symmetric rational and finite-field counterexample reductions

Status: proved/agent

Statement: Failure of the simple-count conjecture over an algebraically closed field of characteristic zero would give a Morita-type counterexample between weakly symmetric Frobenius algebras over ℚ and over all sufficiently large prime fields. A split basic Frobenius Morita-type counterexample over a finite field of characteristic p yields one over a finite field with both Nakayama automorphisms of p-power order, and a symmetric one if both original Nakayama automorphisms have prime-to-p orders. For a split characteristic-zero source the rational and large-prime reductions are symmetric if its Nakayama class has finite outer order or it admits an integer grading with homogeneous Frobenius functional of nonzero degree.

Evidence: [Cyclic covers and the scalar-twist counts](notes/2026-12-05-183132-scalar-twists-of-cyclic-nakayama-covers.md), [Characteristic-zero reduction](notes/2026-12-05-183132-weakly-symmetric-rational-algebras-from-a-characteristic-zero-discrepancy.md), [Symmetric reductions](notes/2026-12-05-190453-symmetric-counterexample-reductions-from-nakayama-classes-and-graded-twists.md)

Dependencies: Claims 35, 38, 39 and 44.

### 47. Graded stable endomorphisms in socle degree three

Status: proved/agent

Statement: Over a standard graded local symmetric algebra of socle degree three over an algebraically closed field, let e=dim A₁. For a projective-free module generated in degree zero with Hilbert triple (t,u,s), the dimension of its stable endomorphisms of internal degree one is at least u(t+s)−(e+1)ts. On a quadratic commutative local Gorenstein algebra of Hilbert function (1,e,e,1) with e≥6, every member of a generating stable simple system with at most three generators is generated in one degree.

Evidence: [Projective maps, the inverse Cartan block, and the stable brick bound](notes/2026-12-05-183132-single-degree-generators-over-symmetric-algebras-of-socle-degree-three.md), [generator degrees and Betti numbers](notes/2026-12-05-200753-generator-degrees-and-complete-betti-numbers-on-a-general-cubic.md)

Dependencies: Claims 33 and 38.

### 48. Finite-global-dimension generator endomorphism algebras

Status: proved/agent

Statement: A failure over an algebraically closed field gives Morita-type equivalent algebras of finite global dimension and dominant dimension at least two, all their simples nonprojective and their counts different, with one algebra an Auslander–Dlab–Ringel endomorphism algebra. For a reduced Morita-type equivalence between weakly symmetric sources and corresponding generators of finite-global-dimension endomorphism algebras, the induced maps on their projective class groups identify the images of the Serre operator minus the identity and the restricted Euler pairings integrally. Only multiplicities of length-one Jordan blocks at eigenvalue one can differ. For arbitrary selfinjective sources the corresponding nonprojective summand labels have identical complementary inverse Hom blocks and equivalent derived subcategories generated by their enlarged simples.

Evidence: [Serre operators, the projective-injective summands and the generator reduction](notes/2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md)

Dependencies: Claims 11 and 38. The generator transfer of Liu–Xi and Chen–Pan–Xi.

### 49. Truncated polynomial factors and repeated decomposition columns

Status: proved/agent

Statement: Let A be split basic connected symmetric over an algebraically closed field with a symmetric order lift having semisimple geometric generic fiber. If A admits an integer grading with symmetrizing functional of odd degree, every additive stable partner has its nonprojective-simple count. For every even m≥2 the count holds for A⊗k[z]/zᵐ, and for all sufficiently large m if the split integral decomposition map of the lift is surjective. Given a surjective decomposition map the count also holds without a tensor factor if each distinct column has multiplicity hᵢ≥2 and the relations among distinct columns have integral generators b with 2|bᵢ|<hᵢ throughout. In particular these stabilization results apply to every block of a finite group.

Evidence: [Mixed-characteristic lifting and Cartan signatures](notes/2026-12-05-190453-mixed-characteristic-lifts-and-positive-semidefinite-cartans.md), [The signed lattice isometry and the group-block applications](notes/2026-12-05-190453-repeated-decomposition-columns-and-truncated-polynomial-extensions.md)

Dependencies: Claims 11, 33, 38, 44 and 45. Kessar–Linckelmann on the isometry of decomposition kernels and the rank-one dimension criterion.

### 50. Acyclicity of freely varying extension classes

Status: proved/agent

Statement: For a generating system of scalar orthogonal stable bricks over an algebraically closed field, suppose linearly independent classes on each ordered pair of labels extend simultaneously to families over all arrow-ideal truncations of their path algebra, with the prescribed first-order classes. Then the associated path algebra is a quotient of the realized basic Morita-type partner and its quiver is acyclic. This applies to freely varying corrections to the generator matrices from module tops into socles contained in the radicals.

Evidence: [Families over truncated path algebras, shear dimensions and the flag length bound](notes/2026-12-05-190453-acyclicity-of-freely-varying-extensions-of-a-simple-system.md)

Dependencies: Claim 38.

### 51. Stable bricks over a local Frobenius algebra with a dual-number factor

Status: proved/agent

Statement: For a split local Frobenius algebra U over any field, every projective-free scalar stable brick over U⊗k[z]/z² that is gradable with deg U=0 and deg z=1 is a syzygy or cosyzygy of the simple module. Over an algebraically closed field every generating stable simple system on this tensor product is therefore a singleton and every additive stable partner has one nonprojective simple. The coefficient algebra may be noncommutative and need not admit a semisimple order lift.

Evidence: [Restriction to the coefficient algebra and complexes of projectives](notes/2026-12-05-190818-graded-stable-bricks-over-a-local-frobenius-algebra-with-a-dual-number-factor.md)

Dependencies: Claim 13 and the node-free Frobenius-part reduction.

### 52. A complete intersection or truncated polynomial tensor factor

Status: proved/agent

Statement: Let U be any finite-dimensional selfinjective algebra over a perfect field k, and N≥2. Every k-linear additive stable partner of U⊗k[z]/zᴺ has as many nonprojective simple modules as U has ordinary simples. The equality persists over every algebraic extension, and for a given stable equivalence of Morita type over any field it persists under every extension of scalars. Geometrically, N−1 consecutive normalized grading translates of the transported system give a full simple-minded collection in the bounded derived category of triangular (N−1)-by-(N−1) matrices over U. If k is algebraically closed and U is symmetric, the count also holds for U⊗T for any nontrivial commutative Artinian local complete intersection T. For a connected symmetric finite free k[[s]]-order H over algebraically closed k, with connected geometric generic fiber and identity decomposition matrix, the same count holds for each H/s^mH with m≥2 and split basic connected special fiber.

Evidence: [The derived category of N-complexes and descent](notes/2026-12-05-192129-simple-minded-collections-from-truncated-polynomial-extensions.md), [the cyclic monodromy count](notes/2026-12-05-192129-cyclic-monodromy-and-matrix-block-idempotents.md), [a smoothing with full symmetric monodromy for every local complete intersection](notes/2026-12-05-192129-symmetric-monodromy-for-smoothings-of-local-complete-intersections.md), [truncations of symmetric families](notes/2026-12-05-200753-fixed-generic-simples-and-truncations-of-symmetric-families.md)

Dependencies: Claims 11, 35, 38 and 44. Rouquier on grading transfer, Iyama–Kato–Miyachi on N-complexes, and König–Yang on simple-minded collections.

### 53. Cardinalities in cyclic covers of graded Frobenius algebras

Status: proved/agent

Statement: Let A be split basic graded Frobenius without semisimple factors over an algebraically closed field, with degree-zero vertex idempotents, homogeneous Frobenius degree c, and Nakayama automorphism in the identity component of its group of grading-preserving automorphisms. For h≥1 and g=gcd(h,c), the cardinalities of generating stable simple systems for the h-sheet grading cover are exactly h/g times those for the g-sheet cover. If gcd(h,c)=1 and every system on A has the canonical size, every additive stable partner of the h-sheet cover has its canonical count. This gives the one-sided count for ordinary Clifford algebras of odd radical dimension over perfect fields of characteristic different from two.

Evidence: [Cyclic descent, free sheet translation and Clifford descent](notes/2026-12-05-192129-simple-systems-under-a-cyclic-cover-and-clifford-forms.md), [Clifford blocks and their stable Grothendieck groups](notes/2026-12-05-192129-stable-simple-counts-between-clifford-algebras.md)

Dependencies: Claims 13, 16, 38 and 43.

### 54. Upper semicontinuity of the minimum simple count and one-sided arithmetic bounds

Status: proved/agent

Statement: In any finite-type family over a field or ℤ of split basic Frobenius algebras without semisimple summands, with split labelled vertex section, nilpotent radical and fixed semisimple quotient kⁿ on every fiber, the minimum number of nonprojective simples of a geometric Morita-type partner is upper semicontinuous. One uniform finite bound on the dimensions of a partner and both bimodules suffices to attain the minimum in every fiber. For each d there is a characteristic-zero geometric discrepancy with the larger-count split basic Frobenius endpoint of dimension at most d if and only if there are such discrepancies in infinitely many prime characteristics, equivalently in all sufficiently large ones. Testing the lower bound at the finitely many geometric generic algebras in each fixed dimension suffices for the unrestricted conjecture over an algebraically closed field.

Evidence: [Constructibility with bounded witnesses, lifting under generization and the arithmetic consequence](notes/2026-12-05-193505-upper-semicontinuity-of-the-least-stable-simple-count.md)

Dependencies: Claims 11, 38 and 44.

### 55. Fixed generic simple modules and descent in the dimension of a counterexample

Status: proved/agent

Statement: Over an algebraically closed field a Frobenius order lifting a split basic algebra without semisimple summands gives a lower bound on the number of nonprojective simples of every additive stable partner if a Galois element fixes no geometric generic simple. The bound is the original simple count. If a connected split basic symmetric algebra A has a partner with fewer simples and has minimum dimension among such symmetric sources, then, provided its vertex projectives have Loewy length at least three, every diagonal corner of ann((rad A)²)/(ann((rad A)²)∩(rad A)²) has dimension at most one. A nonzero such corner forces the discrepancy to be one.

Evidence: [Equivariant trace formula](notes/2026-12-05-200753-fixed-generic-simples-and-truncations-of-symmetric-families.md), [splitting off short radical directions](notes/2026-12-05-200753-separating-short-radical-directions-in-a-symmetric-algebra.md)

Dependencies: Claims 11, 38 and 44.

### 56. Modular crossed products and symmetric counterexamples over rational function fields

Status: proved/agent

Statement: For a split Frobenius Morita-type pair with a compatible finite cyclic action on a reduced biadjoint realization, scalar-twisted cyclic products are additively stably equivalent whenever their crossed semisimple-quotient rings are semisimple on both sides, including in modular characteristic. The twist uˡ=t over k(t) always has this property. A counterexample over an algebraically closed field of characteristic zero would yield, for every sufficiently large p, additively stably equivalent symmetric Fₚ(t)-algebras with different nonprojective simple counts.

Evidence: [Projective covers, imperfect residue fields and the full Nakayama crossing](notes/2026-12-05-202902-modular-cyclic-crossed-products-with-semisimple-vertex-quotient.md)

Dependencies: Claims 11, 38 and 42 and the specialization of split equivalences.

### 57. Recognition by unshifted extensions and one sign of suspension

Status: proved/agent

Statement: In an idempotent-complete Hom-finite k-linear dg-enhanced triangulated category let X be a finite family of mutually Hom-orthogonal bricks whose endomorphism division algebras are separable over k. If all desuspensions of its members belong to its closure under unshifted extensions, sums and summands, that closure equals thick(X) and is triangle equivalent to the full stable category of a finite-dimensional selfinjective algebra with X as its simple modules. Suspensions alone also suffice. Two such orthogonal families of unequal sizes that build each other, with this shift condition on just the first, give a counterexample.

Evidence: [Reconstruction of a projective-injective generator and a finite diagram criterion](notes/2026-12-05-210908-recognizing-stable-module-categories-from-one-sign-of-suspension.md)

Dependencies: The positive A∞ construction of Claim 38, relative to separable division rings.

### 58. Depth-two Frobenius extensions and the group of induced modules

Status: proved/agent

Statement: A reduced biadjoint Morita-type stable equivalence between split basic selfinjective algebras without semisimple summands has a realization by induction and restriction along a split separable Frobenius extension A⊂E of depth two on both sides. The associated bialgebroid has coinvariants A, and restriction of framed representations is a smooth morphism in each dimension. Its unit and multiplication have enveloping-projective complementary summands. Every E-module is a summand of an induced module. The full exact category of induced modules has Grothendieck group im(G₀(A)→G₀(E)). The Cartan map identifies the kernel on projective classes of induction with its ordinary Grothendieck kernel, and the corresponding cokernels are also isomorphic.

Evidence: [Depth two after adjoining external projectives](notes/2026-12-05-210908-depth-two-frobenius-extensions-realizing-stable-equivalences.md), [induced extensions and ordinary Grothendieck groups](notes/2026-12-05-210908-the-exact-category-of-induced-modules-and-its-grothendieck-group.md), [coinvariants and relative lifting](notes/2026-12-05-213735-formal-smoothness-and-galois-realization-of-the-frobenius-inclusion.md)

Dependencies: Reduced biadjoint realization, exact tensor–adjunction, and the two bimodule decompositions of a stable equivalence of Morita type.

### 59. A radical-cube-zero degeneration of every split basic Frobenius algebra

Status: proved/agent

Statement: Every split basic Frobenius algebra without semisimple factors admits a three-step multiplicative filtration whose associated graded is Frobenius of homogeneous degree two, with radical cube zero, the same vertex algebra and the same Cartan matrix. A symmetric source admits a symmetric degeneration of this form. In characteristic zero there are two derived-equivalent symmetric algebras for which specializing the specified endpoint this way admits no simultaneous stable Morita equivalence of split Frobenius orders with that generic opposite algebra, even allowing any generic functor and any opposite special algebra.

Evidence: [Frobenius filtration, graded Cartan and unmarked specialization obstruction](notes/2026-12-05-213735-three-step-frobenius-filtrations-and-an-obstruction-to-specializing-a-pair.md)

Dependencies: Claim 13, the Cartan discriminant isometry, rigid dimension vectors of an acyclic quiver, and two-term tilting mutation.

### 60. Tame group actions and equivariant simple systems

Status: proved/agent

Statement: Let a finite group H of invertible order act on a Hom-finite idempotent-complete algebraic triangulated category over an algebraically closed field, with an enhanced equivariant category and exact orbit induction as in the evidence. An H-stable finite system of unshifted generating scalar bricks induces such a system in the equivariant category, with one member for each irreducible projective representation of every orbit stabilizer with its intertwiner multiplier. The same holds for the mutual finite constructions in Claim 57. For the Klein four group, if two systems have matching fixed-point counts at each element, a difference in the signed number of jointly fixed bricks gives a counterexample, with count difference three halves of the signed difference.

Evidence: [Orbit induction and the commutator trace formula](notes/2026-12-05-215907-tame-equivariantization-and-joint-stabilizer-multipliers.md)

Further evidence: [Tame realization and equality under independent positive gradings](notes/2026-12-05-222712-tame-equivariant-realization-and-compatible-positive-gradings.md)

Dependencies: Claim 57, exactness of invariants and the center of a semisimple twisted group algebra.

### 61. The exact rank of the ordinary Hom difference on stable indecomposables

Status: proved/agent

Statement: Identify the nonprojective indecomposables of two basic node-free selfinjective algebras over an algebraically closed field by a linear additive stable equivalence. The rank of the difference of their ordinary Hom-dimension matrices on projective-free representatives is the size of the symmetric difference of their ordinary simple sets, over the rationals and after reduction modulo every prime. The same rank statement holds for a triangle equivalence without the node hypothesis. The matrix has an integral factorization through precisely the changed simple coordinates. For either model the matrix of dimensions of maps through projectives has as its kernel on finite-support combinations exactly the span of its ordinary simples. A common integral Auslander–Reiten mesh operator splits in each presentation into an isomorphism and that presentation's Cartan map.

Evidence: [Almost split sequences, the finite-rank formula, and the weighted extension to nonsplit fields](notes/2026-12-05-222712-ordinary-hom-differences-and-the-stable-auslander-reiten-mesh.md)

Dependencies: Ordinary and stable almost split sequences, syzygy and Nakayama transport, and individual-cone transport from Claim 31 in the additive case.

### 62. Two completed path algebras with mutually factored relation ideals

Status: proved/agent

Statement: Every reduced biadjoint Morita-type stable equivalence of split basic selfinjective algebras A and B without semisimple summands lifts to an associative Morita context of completed finite-quiver path algebras R and S. Its bimodules P and Q are finite projective on both sides. The pairings identify P⊗_S Q and Q⊗_R P with cofinite ideals I ⊂ rad R and J ⊂ rad S with quotients A and B. One can prescribe P/IP to be the original kernel and Q/QI the second syzygy of its inverse. Conversely such a context induces a stable equivalence of these quotients and singular equivalences of R/Iʰ with S/Jʰ for every h ≥ 1.

Evidence: [Lifting the action and the submodule through successive relation layers](notes/2026-12-12-201609-lifting-stable-equivalences-to-completed-path-algebras.md)

Dependencies: The reduced biadjoint bimodule decompositions, projective presentations over completed path algebras, and injectivity of external projectives over split Frobenius algebras. Claims 11 and 38 give the unrestricted reduction over an algebraically closed field.

### 63. Adding matched simple labels by formal projective factorizations

Status: proved/agent

Statement: A Nakayama-stable family of pairwise orthogonal scalar stable bricks on a split basic selfinjective algebra without semisimple factors determines a split basic selfinjective enlargement with the given old corner and one new simple per brick. The new labels are Nakayama-stable and their mutual first and second extensions vanish. Conversely all such cuts are obtained this way. Symmetry passes to the enlargement. A biadjoint stable equivalence of Morita type lifts to the enlargements along corresponding families, matching the new simples and with external projective errors supported on the old labels.

Evidence: [Construction, recognition and lifting](notes/2026-12-12-205018-adding-simple-modules-by-formal-projective-factorizations.md)

Dependencies: Frobenius duality for the old corner and the two adjunctions and kernel decompositions for the transfer.

### 64. Hall inversion and the norm of a simple system

Status: proved/agent

Statement: For split basic weakly symmetric algebras without semisimple blocks over the field of q elements, use the normalized stable Hall basis v_X with squared norms q^{−dim End X}|Aut X| on projective-free representatives. The image of the sum of all ordinary submodule-count basis vectors has a two-sided coefficientwise absolutely convergent inverse supported on sums of simples. Its squared norm is F^{−n} for n labels and F=∏_{j≥1}(1−q^{−j}). With nonsingular Cartan matrix the sums over fixed ordinary composition vectors have a common pointwise limit on each stable class after the quadratic Cartan scaling and multiplication by Fⁿ, as the projective multiplicities tend to infinity.

Evidence: [Hall inversion, limiting identities and the two orders of summation](notes/2026-12-12-212714-mobius-inversion-and-large-projectives-in-the-stable-hall-algebra.md)

Dependencies: The stable Hall specialization for weakly symmetric algebras and the nonsingular Hom formula of Claim 31.

### 65. Open images of a stable Morita functor

Status: proved/agent

Statement: Let F be a reduced biadjoint stable equivalence of Morita type between split basic selfinjective algebras without semisimple summands, carrying simples to projective-free modules. Let U be its matrix on composition vectors. For any positive dimension vector d the projective-free modules in the image at d form a nonempty open subset of the representation variety of the target socle quotient at U d. Over ℂ the semisimple source image orbit includes by a homotopy equivalence. The open set has fundamental group coker U and second homotopy group ker U over the integers.

Evidence: [Projective rank conditions, affine fibers and the homotopy calculation](notes/2026-12-12-230917-open-images-on-representation-varieties-and-the-two-ranks.md)

Dependencies: The two biadjunctions and the external projective decompositions.

### 66. Transport of complexes up to projective stalks

Status: proved/agent

Statement: For a biadjoint stable equivalence of Morita type between basic selfinjective algebras A and B with no semisimple summands, removing shifted projective stalks after termwise transport bijects the remaining indecomposables of the bounded module homotopy categories. The change in each Hom dimension is the sum of the changes in projective-factor dimensions on corresponding cohomologies. In particular s(A) ≤ s(B) if for a basic generator U there is a three-term presilting complex over add U with as many distinct indecomposable summands as U, no shifted projective stalk summands, and no nonzero maps through B-projectives from earlier to later transported projective-free cohomologies.

Evidence: [Hom comparison, a trace restriction, a finite test and its limitation](notes/2026-12-13-003508-transport-of-presilting-complexes.md)

Dependencies: [self-orthogonal-pathologies:60](../self-orthogonal-pathologies/CLAIMS.md#60-three-term-presilting-complexes-and-primitive-summand-classes) for the three-term bound.

### 67. Matrix ranks and restriction of two-layer simple systems

Status: proved/agent

Statement: Let A be a basic selfinjective algebra without semisimple factors over an algebraically closed field. A family of mutually Hom-orthogonal scalar bricks in stmod A generating by unshifted extensions and summands has exactly s(A) members if rad² A kills all their projective-free representatives. It restricts to a generating system on a selfinjective subalgebra of radical cube zero with the same vertex section. Over a perfect field any Galois-stable such geometric system has the ordinary simple permutation character. For a generating system Xᵢ of arbitrary Loewy lengths, realize it by an exact stable Morita functor with left adjoint G. For every nonzero radical map h between projectives, dim G(im h) minus the sum of rank Hom_A(h,Xᵢ) weighted by the dimensions of the corresponding projective covers in the realized partner is at least one. Equality holds exactly for images isomorphic to system members.

Evidence: [Strict inequality, indecomposability and restriction](notes/2026-12-13-011501-matrix-ranks-and-restriction-of-two-layer-simple-systems.md)

Dependencies: Claims 13, 31, 32 and 38.

### 68. Top maps and rigid bases in the stable functor category

Status: proved/agent

Statement: For a split basic selfinjective algebra without semisimple factors, let T be its stable category and C the quotient keeping the images of morphisms on ordinary tops of projective-free representatives. The coherent functors on C have global dimension at most twice the maximum projective-free Loewy length. Inflation induces an integral Grothendieck group isomorphism. The cokernels of T(−,Y) → T(−,top Y) for nonsimple indecomposable Y give a rigid basis of the subgroup vanishing on the cosyzygies of simples. They give a tilting family of projective dimension at most one after deleting those cosyzygies in C, with additive category equivalent to C with the simples deleted.

Evidence: [Nilpotent ideals, tilting and the intrinsic Euler map](notes/2026-12-13-022640-top-maps-and-rigid-bases-of-the-stable-functor-category.md)

Dependencies: Basic stable and functor category theory. Claim 31 for the comparison of Euler maps under additive equivalences with individual-cone transport.

### 69. Two generator endomorphism algebras as quotients of one selfinjective algebra

Status: proved/agent

Statement: Let F:A-mod → B-mod give a biadjoint stable equivalence of Morita type between split basic selfinjectives without semisimple factors. For any Nakayama-stable additive generator of a subcategory add W containing A, the opposite endomorphism algebras of W and B ⊕ FW are, up to Morita equivalence, quotients of one selfinjective C by two mutually annihilating idempotent ideals. The corresponding corners are B and A, multiplication through each corner is injective on tensors, and C is symmetric for symmetric endpoints. Replacing F by the identity of A gives a stable Morita partner of C matching all labels of the W quotient. The ADR choice gives two finite-global-dimension quotients. The two annihilator and multiplication conditions with smooth quotients alone permit unequal corner counts.

Evidence: [Construction, equivalence, and unequal corners without the equivalence hypothesis](notes/2026-12-13-025930-two-generator-endomorphism-algebras-as-quotients-of-a-common-selfinjective-algebra.md)

Dependencies: Claims 48 and 63. Compare the mirror-reflective algebra of Chen–Fang–Xi.

### 70. Cartan exponents and summands of diagonal syzygies

Status: proved/agent

Statement: For any split finite-dimensional R over any field, tensoring with any bimodule summand of any syzygy of R over Rᵉ has equal integer traces on projective and ordinary classes. For a split basic finite-dimensional D of finite global dimension with an integer grading, homogeneous radical and degree-zero vertices, det C_D(t)=det C_D(1) even with mixed degrees. The upper-end rational nullities of C and Cᵗ for the Cartan matrix C of a sufficiently long interval corner of the grading cover are equal.

Evidence: [Summands and vanishing of the exponent](notes/2026-12-29-112101-nonprojective-simple-counts-from-a-grading-on-one-algebra.md#summands-of-the-diagonal-syzygies), [interval kernels and traces](notes/2026-12-13-040403-graded-cartan-exponents-and-summands-of-diagonal-syzygies.md#finite-interval-formulas)

Dependencies: The shifted-unit argument in the proof of resolving-pic:150.

### 71. Recovering the partner from minimum ranks

Status: proved/agent

Statement: Let a stable equivalence of Morita type between split basic selfinjective algebras B and A without semisimple summands take the B-simples to actual projective-free A-modules Xᵢ. Perturb the matrices hᵢ from their projective covers to their injective hulls by a quiver of linear complements to hⱼ Hom(Pᵢ,Pⱼ) + Hom(Iᵢ,Iⱼ) hᵢ in Hom(Pᵢ,Iⱼ). The nilpotent representations attaining the diagonal rank in every A-vertex space are precisely B-mod, with the functor given by taking images. The corresponding Schur complement relations present B. All factorizations give a common abelian length category. For a biadjoint pair reduced in both directions each quotient by one of the two module categories is hereditary, with one vertex per surviving simple.

Evidence: [Rank equations, extension comparison and hereditary quotients](notes/2026-12-13-053700-recovering-the-partner-from-minimum-ranks.md)

Dependencies: Claim 38 for realization from a generating system and the comparison of minimal models.

### 72. Extending an equivalence by replacing a corner

Status: proved/agent

Statement: Let A and B be split basic selfinjective algebras without semisimple factors with a biadjoint stable equivalence of Morita type. For any split basic finite-dimensional C with eCe = A there is a split finite-dimensional H containing C with eHe Morita equivalent to B and H/HeH = C/CeC. Induction and restriction preserve quotient modules, induce the original corner equivalence and give inverse equivalences on singularity categories. If Nakayama permutes the summands of Ce, they give a biadjoint stable equivalence of Morita type with projective errors supported on e. Selfinjectivity and symmetry then each pass from C to H. The difference in nonprojective simple counts is always s(B)−s(A).

Evidence: [Amalgamated product and its relative differentials](notes/2026-12-13-063828-extending-a-stable-equivalence-by-replacing-a-corner.md)

Dependencies: Claim 58 for the Frobenius inclusion.

### 73. Subdividing a simple system into even syzygies

Status: proved/agent

Statement: Let split basic selfinjective algebras B and A without semisimple summands have m and n simples and a reduced biadjoint stable equivalence of Morita type. For every N≥2 there is a selfinjective H with n+(N−1)m nonprojective simple labels and m ordinary simples D such that the N families Ω^(2i) D for 0≤i<N together are the images of a full simple system of size Nm. All except possibly the last family are ordinary simples. Extʳ(D,D)=0 for 1≤r≤2N−2. The lengths can also be chosen independently per Nakayama orbit. In a second construction the 2m images on a selfinjective with n+m simples are ΩD and ΣD for the same m ordinary simples D.

Evidence: [Even shifts, extension gap and tilting](notes/2026-12-20-063210-subdivision-and-the-first-nonzero-extension.md) and [the two opposite shifts](notes/2026-12-20-063210-syzygies-and-cosyzygies-of-one-family-of-simples.md)

Dependencies: Claims 63 and 72.

### 74. A two-term tilting complex and the discrepancy on shorter modules

Status: proved/agent

Statement: For a reduced biadjoint stable equivalence of Morita type F:B→A, G:A→B between split basic selfinjectives without semisimple factors, let U=G(A/rad A), W=F(B/trace_B U) and Λ=A/ann W. Take K basic on the Λ-cover kernels of W and Q basic on the cokernel of a minimal left add W approximation of Λ. The presentations of W⊕Q give a tilting complex over add(Λ⊕K) with endomorphism algebra End(W⊕Q), and s(A)+#K=s(B)+#Q. If U and the F-images of B-simples are faithful modulo the respective socles, #Q is the number of indecomposable types in the cosyzygy of U over B/soc B. Both correcting families then have Loewy length at most the respective algebra length minus two.

Evidence: [Rigidity](notes/2026-12-20-063210-rigidity-and-trace-ideals-of-the-simple-images.md), [tilting and inverse matrices](notes/2026-12-20-063210-inverse-presentation-matrices-and-a-two-term-tilting-complex.md) and [relative adjunction](notes/2026-12-20-063210-an-exact-adjunction-after-taking-radical-and-socle-quotient.md)

Dependencies: Claim 65 for the setting. Claim 63 for the formal factorization interpretation of the other centralizer.

### 75. Deleting the top and socle simultaneously

Status: proved/agent

Statement: For a reduced biadjoint stable equivalence of Morita type between split basic selfinjectives without semisimple factors let X,U be the two sums of simple images, both without simple summands. Let W(X) be the image in stable Hom(X,rad X) of the maps through top X to soc X, and similarly for U. Then W(X)=0 iff W(U)=0. Over ℂ with socle contained in radical squared on each side, this common vanishing makes the two-term complexes [rad Xⱼ→Xⱼ/soc Xⱼ] for distinct summands pairwise nonisomorphic indecomposables in the bounded homotopy category of modules. The same holds for U. In the opposite-shift construction of Claim 73 the vanishing holds if none of the original syzygies used to mark the added vertices is simple and the two new systems have no simple overlap.

Evidence: [Arrow changes and transport of the vanishing condition](notes/2026-12-20-063210-removing-the-top-and-socle-of-two-simple-systems.md)

Dependencies: Claims 63, 73 and 74 for the construction and trace ideals.

### 76. Triangular tilting over completed paths and arbitrary truncations

Status: proved/agent

Statement: In the forward construction of Claim 62 write PQ=I, QP=J, A=R/I, B=S/J. Let X and Y be the quotients of the right and left duals of Q by P. Tensoring with X embeds finite B-modules exactly and fully faithfully into finitely presented R-modules. The triangular algebras [R X; 0 B] and [A Y; 0 S] have a two-term tilting equivalence. It descends for every cofinite ideal K₀ of R by reducing R and X on the left modulo K₀I and S and Y on the right modulo QK₀P.

Evidence: [Embeddings, two-term tilting and truncations](notes/2026-12-20-071020-triangular-tilting-over-completed-path-algebras-and-their-truncations.md)

Dependencies: Claim 62. Claim 71 for the link to the common length category.

### 77. Transport of a trace with different ordinary image algebras

Status: proved/agent

Statement: Take a reduced biadjoint stable equivalence of Morita type between split basic symmetric A,B without semisimple summands and with no simple image in either direction simple. Use corresponding generators W_A,W_B with opposite endomorphism algebras R,S. Two triangular algebras with diagonal pairs (R,B) and (A,S) are derived equivalent by a tilting module of projective dimension at most one. A trace with bimodule image B transports to one with image A. This transport extends simultaneously to finitely many scalar twists by the degree-one trace in the graded trivial extensions. Distinct twists of the active projectives are completely orthogonal, yet their K₀ classes agree across twists on the image of GF−1 on B-projectives.

Evidence: [Tilting and traces](notes/2026-12-20-071020-transport-of-a-trace-between-two-triangular-algebras.md) and [simultaneous twists and the K₀ obstruction](notes/2026-12-20-071020-simultaneous-twists-by-an-odd-central-trace.md)

Dependencies: Claim 72 and the [surjectivity calculation](notes/2026-12-20-071020-injective-resolutions-after-replacing-an-unstable-corner.md).

### 78. Injective dimension and graded Serre iterates after corner replacement

Status: proved/agent

Statement: Replacing any corner as in Claim 72 in a selfinjective algebra gives injective dimension at most one on both sides. In the two-layer specialization under the symmetric disjointness hypotheses of Claim 77, the graded Serre iterates on projectives generated in degree zero have minimal complexes generated in internal degree q−r in cohomological degree −q at the r-th iterate. On projective K₀ the Serre operator is an involution of trace s(A)−s(B).

Evidence: [Projective presentations of injectives and iteration](notes/2026-12-20-071020-injective-resolutions-after-replacing-an-unstable-corner.md)

Dependencies: Claim 72.

### 79. Unequal label counts for the lowest-degree bimodule identities

Status: proved/agent

Statement: Over an algebraically closed field of characteristic zero there are a local U and a three-simple W with Cartan matrix 90J, and bimodules P over U–W and R over W–U projective on both sides. Here J has all entries one. Their two products are enveloping-projective of respective multiplicities 11 and 4J−I. These realize only the lowest-degree identities of a graded pair with one and three simples.

Evidence: [Construction and product identities](notes/2026-12-20-071020-bimodules-for-one-and-three-labels-in-the-lowest-degree.md)

Dependencies: none.

### 80. Projectivity and a rank test for short graded lifts

Status: proved/agent

Statement: Let D=B×C be nonnegatively graded with split basic degree-zero part T and invertible top positive degree part. Let F be off diagonal and projective on both sides, generated in degrees 0 and 1 on both sides with bottom and top terms projective on both sides over T, as specified in the note. Assume F⊗_D F=D⟨1⟩⊕D⊗_T Z⊗_T D where T in D⟨1⟩ has degree 1 and Z is enveloping-projective in degree zero and a generator on both sides. Then each graded component of D is projective on both sides over T. This prevents the proposed degree-two lift in Claim 79. The two vertex counts agree whenever the action of F₀ on projectives commutes with the permutation induced by the top degree of D or zero is semisimple for its square.

Evidence: [Filtrations and projective multiplicities](notes/2026-12-20-071020-projectivity-and-the-count-in-short-graded-lifts.md)

Dependencies: Claim 79 for the application.

### 81. Relative Cartan width and local Euler lengths

Status: proved/agent

Statement: Let two finite-dimensional nonnegatively graded algebras with split basic degree-zero parts have the same highest degree c>0 and a graded stable equivalence of Morita type. Suppose each algebra has finite right projective dimension over its degree-zero part T, and the right T-modules given by the vertex rows of its highest degree have Euler classes spanning K₀(proj T) rationally. Then the numbers of simple labels agree. This holds in particular for homogeneous Frobenius algebras with Iwanaga–Gorenstein degree-zero parts and the stated finite projective dimensions. It applies to Claim 80 without either of the two extra matrix conditions there.

Evidence: [Relative Grothendieck groups and width](notes/2026-12-20-073316-counting-by-the-width-of-a-relative-cartan-matrix.md), [direct degree-two proof](notes/2026-12-20-073316-the-count-for-all-short-graded-lifts-of-degree-two.md) and [two local Euler lengths of tensor matrices](notes/2026-12-20-073316-two-local-euler-defects-of-graded-tensor-matrices.md)

Dependencies: Claim 80 for the application.

### 82. Trace cancellation and the images of nilpotent endomorphisms

Status: proved/agent

Statement: Over a finite field of characteristic p, take a reduced biadjoint stable equivalence of Morita type between split basic symmetric A and B without semisimple summands. Indecomposable nilpotent endomorphisms x of projectives X correspond after deleting the ordinary projective Jordan blocks. Use compatible primitive-zero symmetrizing forms. Weight each pair by the additive character of its projective trace times the ratio of the sizes of its endomorphism ring and its automorphism group. For fixed multiplicities of X and of the partner projective, fix also the isomorphism class of (im x, x|im x). The sum over pairs without those deleted blocks vanishes when dim X<p unless im x is in the additive closure of A, the A-simples and the transported B-simples. The one-sided sum has an explicit product formula up to a series in p-th powers.

Evidence: [Orbit computation and stable Serre pairing](notes/2026-12-20-073316-trace-cancellation-and-socle-restrictions-for-nilpotent-projective-endomorphisms.md)

Dependencies: Claim 72 for the normalized trace setting.

### 83. The two top Jordan types of a nilpotent projective pair

Status: proved/agent

Statement: In Claim 82 suppose both transported simple families are projective-free and disjoint from the ordinary simples. Write Sᵢ for the A-simples, Tⱼ for the images of B-simples, Vᵢⱼ for the sum of their two ordinary Hom dimensions, and zᵢᵣ,wⱼᵣ for top Jordan blocks of size r on the two sides after removing external summands. When both projective modules have dimension below p, the character sum on absolutely indecomposable nonexternal pairs is the coefficient of the given joint type in the sum over i,r,a≥1 of (zᵢᵣ^(a+1)−zᵢᵣ^a) ∏ⱼ wⱼᵣ^(aVᵢⱼ) and the sum with the two sides interchanged and V transposed.

Evidence: [The joint formula and the one-sided Weyl algebra calculation](notes/2026-12-20-080243-the-joint-jordan-types-of-nilpotent-projective-pairs.md)

Dependencies: Claim 82.

### 84. An equivariant derived equivalence on a cuspidal cubic

Status: proved/agent

Statement: For a Frobenius extension A⊂D with Frobenius homomorphism E sending 1 to 1 and invertible product of the relative Casimir, put H=End_A(D_A) and take E′ on D⊂H to be normalized multiplication under H=D⊗_A D. On the cuspidal cubic use the orders A+t ker E+t²D[t] and D+t ker E′+t²H[t] with constant coefficients D and H on the other affine chart. Their perfect categories are equivalent, also equivariantly for scaling t, exchanging the regular generator and the regular skyscraper at the opposite smooth point up to shifts and Morita equivalence.

Evidence: [Generators, composition and purity](notes/2026-12-20-080243-an-equivariant-derived-equivalence-of-cuspidal-orders.md)

Dependencies: Claim 72 for the application.

### 85. Relative approximations from a transported system

Status: proved/agent

Statement: For a reduced biadjoint stable Morita pair F:B→A and G:A→B as in Claim 74, let U be the image by G of the sum of A-simples, I its trace ideal in B, R=B/I and Λ=A/soc A. In Λ-mod use the relative exact structure of pullbacks of extensions ending in F(R-mod). Its projectives and injectives are respectively the suspensions and desuspensions of projective-free images of Sub U under F. There are enough of both. Its Grothendieck group is the direct sum of the split group of Sub U and K₀(R-mod), modulo identifying the class of Q/Q[I] with that of Q[I] for each B-projective Q, where Q[I] denotes its elements killed by I.

Evidence: [Approximation sequences and an explicit inverse on classes](notes/2026-12-20-080243-relative-approximations-and-their-exact-grothendieck-group.md)

Dependencies: Claims 65 and 74.

### 86. A common Frobenius category and simultaneous exact sequences

Status: proved/agent

Statement: In the forward completed context of Claim 62 let e,f be the two idempotents of the context ring C. Its finitely generated Gorenstein projectives form a Frobenius category ℱ with additive quotients by add Cf and add Ce equivalent respectively to A-mod and B-mod by exact functors. The exact Grothendieck group is K₀(proj eCe)⊕G₀(B). For disjoint ordinary and transported simple systems it is also the split group of the stable category modulo triangles representable by exact sequences with projective-free terms on both sides.

Evidence: [The two quotients and the Grothendieck group](notes/2026-12-20-103152-a-common-frobenius-category-in-the-completed-context.md), [Simultaneous relations and coordinates](notes/2026-12-20-103152-the-group-of-simultaneous-exact-sequences.md)

Dependencies: Claims 62 and 76.

### 87. Double centralizer and approximation

Status: proved/agent

Statement: In Claim 85 let P=B/ann U, C=End_{End_B U} U and V the cokernel of a minimal left add U approximation of P. As a left B-module C/P is the intersection of the kernels of the maps V→U. The description holds separately for each column of P.

Evidence: [Evaluation on the generators of U](notes/2026-12-20-103152-double-centralizer-and-approximation.md)

Dependencies: Claim 85 for notation.

### 88. A section adjunction with two fully faithful embeddings

Status: proved/agent

Statement: Let F:B→A and G:A→B be inverse biadjoint stable Morita bimodules between nonzero split basic selfinjectives with no semisimple summands. After adding mutually adjoint external projectives, write FG=1⊕Q and GF=1⊕P. There are hereditary module categories of sections on projectives, with exact lifts Ĝ⊣F̂ and exact fully faithful embeddings Q̂ and P̂ of the respective ordinary module categories, closed under subquotients. The unit has cokernel Q̂ X and zero kernel on a section over X. The counit has kernel P̂ Y and zero cokernel on a section over Y. The exterior multiplicity matrices of Q and P can be made strictly positive with no coordinate vector in either integral image.

Evidence: [Lift, composition and subobjects](notes/2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md), [Augmentation and the nonsymmetric case](notes/2026-12-20-103152-augmenting-exterior-multiplicities-by-congruences.md), [The two projective resolutions](notes/2026-12-20-103152-adjacent-projective-resolutions-in-the-triangular-algebra.md), [Section categories and a relative derived model](notes/2026-12-20-103152-relative-modules-over-a-three-term-acyclic-algebra.md)

Dependencies: Claim 78 for the triangular application.

### 89. A Morita context over ordinary path algebras

Status: proved/agent

Statement: In Claim 88 the section rings R,S are Morita equivalent to ordinary path algebras of finite quivers on n,m vertices, where n,m are the respective simple counts. They admit a context with bimodules N over S–R and T over R–S, finite projective on each side, such that T⊗_S N and N⊗_R T identify with cofinite ideals I,J. The quotients are End_A(Q_A) and End_B(P_B). One may realize S as the idealizer of J in D=End_R(N_R), with D/S projective over S⊗(S/J)ᵒᵖ.

Evidence: [Ordinary quivers](notes/2026-12-20-103152-ordinary-quivers-for-section-algebras.md), [The surjections and their completions](notes/2026-12-20-103152-exceptional-completions-of-section-algebras.md), [The context before completion](notes/2026-12-20-103152-a-morita-context-over-ordinary-path-algebras.md), [Idealizer](notes/2026-12-20-103152-an-idealizer-in-the-ordinary-path-context.md)

Dependencies: Claim 88.

### 90. Incidence of nonexceptional simple sections

Status: proved/agent

Statement: Over an algebraically closed field, use the symmetric canonical construction of Claim 88 for disjoint simple systems, allowing extra zero slots in the external projective cover. Simple sections outside the two embedded families correspond by taking the simple top under Ĝ and the simple socle under F̂. Their projectives X,Y occur in adjoint extensions 0→FY′→X→X₀→0 and 0→Y′→Y→GX₀→0. For enough extra slots every such diagram with nonzero projective middle terms admits a dense open set of simple pairs in its affine space of compatible sections.

Evidence: [Incidence and the estimates for proper subobjects](notes/2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md)

Dependencies: Claim 88.

### 91. A convergent joint Hall product

Status: proved/agent

Statement: Over a finite field of q elements use Claim 88 with strictly positive exterior multiplicities and mixed ordinary Hom dimensions on simple labels. After adding enough zero components to the section augmentation and lift, form the product over nonexceptional simple pairs with projective vectors x,y and endomorphism fields of size q^d of ∏_{j≥0}(1−z^x w^y q^{dj})^{−1}. It converges as a power series on the closed q-adic unit polydisc. A character weighting in the added variables gives an explicit formula depending only on the exceptional vectors and mixed dimensions. The product vanishes at all variables one.

Evidence: [Reduced formula, convergence and character calculation](notes/2026-12-20-104056-a-convergent-joint-hall-mass-and-a-fourier-identity.md), [Restrictions to proper supports](notes/2026-12-20-104056-proper-supports-of-the-joint-hall-series.md)

Dependencies: Claims 88–90.

### 92. Spectral coordinates on simple sections

Status: proved/agent

Statement: For the canonical sections over split symmetric algebras with the normalization of Claim 83 and sufficient external augmentation, there are two operators on the images QX and GX of an A-section over X, and dually on PY and FY for a B-section over Y. Their top matrices are independent free arrow coordinates. Invertibility of the operator on QX of a nonexceptional simple forces its entire image under Ĝ to be simple. Over ℂ, pairing the simples gives a forest on the scalar translation orbits of the first operators, with at most one exceptional simple in each component.

Evidence: [The operators](notes/2026-12-20-104056-two-endomorphisms-of-a-section.md), [Independent matrices and full partners](notes/2026-12-20-104056-simultaneous-free-top-matrices-and-full-partners.md), [The forest and Euler counts with prescribed spectra](notes/2026-12-20-104056-spectral-translations-and-euler-characteristics-of-sections.md)

Dependencies: Claims 83 and 88–90.

### 93. Coefficients on a projective correction

Status: proved/agent

Statement: In the normalized symmetric setting of Claim 92, let T be a unital algebra and equip A-modules I with a T-action on QI, taking ordinary maps whose Q-images commute with T. Call actions induced from I ordinary. There is an exact lifted adjunction to the corresponding category over B with P in place of Q. It pairs the finite nonordinary simples. For T=k×k these simples correspond to nonexceptional simple sections, and replacing the idempotent by its complement commutes with the simple pairing of Claim 90.

Evidence: [The coefficient adjunction and complementary sections](notes/2026-12-20-104056-arbitrary-coefficients-and-complementary-sections.md), [The complementary rank and a parametrization](notes/2026-12-20-104056-factorizations-for-the-complementary-section.md), [The linear incidence sequence and additive spectral characters](notes/2026-12-20-104056-linear-incidence-and-spectral-characters-for-unrestricted-coefficients.md)

Dependencies: Claims 88, 90 and 92.

### 94. Generation tests for orthogonal systems

Status: proved/literature

Statement: Let A be an indecomposable nonsemisimple selfinjective finite-dimensional k-algebra. Let 𝒮 be a nonempty family with division rings D_S=End_st(S) and zero stable Hom between distinct members. Write F for its unshifted extension closure and h_S(X)=dim_{D_S} Hom_st(X,S) for projective-free X. The following are equivalent.

- F is the whole stable category.
- 𝒮 is finite, is permuted by the Nakayama functor and satisfies Ω𝒮⊆F (equivalently Ω⁻¹𝒮⊆F).
- Some c>0 works for every nonzero X, with h_S(X)≥c dim_k X for some S in 𝒮.
- The dimensions of all X with every h_S(X)≤1 are bounded.

If 𝒮 is weakly simple-minded, meaning that each nonzero X has some h_S(X)>0, the Nakayama functor permutes it. If such a system is finite but fails to generate, F contains indecomposables of unbounded dimension with the same h-values as one fixed member of 𝒮.

Evidence: [Chen–Xing–Zhang, arXiv:2612.34085v1, Lemma 2.5, Theorems 3.2 and 3.4 and Proposition 3.3](notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#generation-tests)

Dependencies: None.

### 95. Simple counts for split selfinjective biserial algebras

Status: proved/literature

Statement: Let A be a split selfinjective biserial finite-dimensional algebra over any field k. If a fixed projective-free T satisfies Hom_st(X,T)≠0 for every nonzero projective-free X, then dim_k X≤C dim_k Hom_st(X,T) for all such X and some C independent of X. An orthogonal system of stable bricks is simple-minded exactly when finite and weakly simple-minded. It then has s_np(A) members, each with stable endomorphism ring k. Every Artin algebra additively stably equivalent to A has s_np(A) nonprojective simple classes. Over an algebraically closed field, for basic nonsemisimple selfinjective blocks the biserial hypothesis is equivalent to stable biseriality and to A/soc A being a string algebra.

Evidence: Chen–Xing–Zhang, arXiv:2612.34085v1, [Proposition 4.4 and Theorem 5.5](notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#from-detection-to-a-uniform-bound), [Theorem 6.5 and Corollary 6.6](notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#counting-endpoints)

Dependencies: Claim 94.

### 96. Simple counts from a split biserial Frobenius part

Status: proved/agent

Statement: Let A and B be finite-dimensional algebras over any field k with k-linearly equivalent stable module categories. Then s_np(A)=s_np(B) if the Frobenius part of A or of its node-free model is split biserial. In particular this holds for every split biserial A, including nonselfinjective A.

Evidence: [Idempotent corners and the Xi–Zhang reduction](notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#frobenius-parts)

Dependencies: Claim 95.

### 97. Nonprojective simple counts from a grading on one algebra

Status: proved/agent

Statement: Over an algebraically closed field, a k-linear additive stable equivalence preserves the nonprojective-simple count if one basic algebra admits a nonnegative grading with semisimple degree-zero part. It also suffices that one algebra be selfinjective and each nonsemisimple basic block admit an integer grading with a homogeneous Frobenius functional of nonzero degree, or that this block condition hold on one node-free Frobenius part. In the selfinjective case every finite family of orthogonal stable bricks generating by unshifted extensions and summands has this size. Mixed degrees, infinite global dimension in degree zero and singular Cartan matrices are allowed.

Evidence: [The Serre determinants and the source conditions](notes/2026-12-29-112101-nonprojective-simple-counts-from-a-grading-on-one-algebra.md#the-serre-determinant-on-a-generator)

Dependencies: Claims 11, 38, 48 and 70. Rouquier on grading transfer and Koenig–Liu on stable invariance.

### 98. Positive gradings on socle quotients and Loewy length four

Status: proved/agent

Statement: Over an algebraically closed field, k-linear additive stable equivalences preserve the count if one algebra has radical fourth power zero, or more generally if its basic algebra modulo an ideal in the left or right socle admits a nonnegative grading with semisimple degree-zero part. Such a grading on the socle quotient of the nonsemisimple basic part of one node-free Frobenius part suffices. Every basic Frobenius algebra without semisimple factors with such a graded socle quotient admits a positively graded Frobenius replacement with the same socle quotient and Nakayama permutation. All its simple-minded systems have as many members as vertices.

Evidence: [Graded replacements and the corner deduction](notes/2026-12-29-120703-simple-systems-under-socle-deformations-and-counting-at-loewy-length-four.md#an-elementary-replacement-for-radical-fourth-power-zero)

Dependencies: Claims 11, 22 and 97.

### 99. Simultaneous lifts of two ordinary endomorphism algebras

Status: proved/agent

Statement: Over an algebraically closed field let A and B be basic weakly symmetric algebras without semisimple summands with a biadjoint stable equivalence of Morita type and disjoint simple systems. Any finite set of indecomposable stable labels can be enlarged to W containing Rᵢ=rad Pᵢ, Lᵢ=Pᵢ/soc Pᵢ on both sides with both D_X=End_X(W)^op of finite global dimension. For any such W there is a complete algebra H with vertex ring k^W and cofinite ideals I_A,I_B in the radical, projective on both sides. For (X,Y)=(A,B),(B,A) one has H/I_X=D_Y and gr_(I_X) H is the tensor algebra over D_Y on ⊕_(i in X) D_Y e_(Rᵢ) ⊗_k e_(Lᵢ) D_Y. The generators lift the respective projective-factor maps Rᵢ→Lᵢ and H/(I_A+I_B) is the opposite stable endomorphism algebra.

Evidence: [Deformation, dg comparison, path rings and product quotient](notes/2026-12-29-133642-simultaneous-lifts-of-two-ordinary-endomorphism-algebras.md)

Dependencies: Claim 48 and the radical-image construction of Iyama and Ringel.

### 100. Squares of complementary ideals in a symmetric corner

Status: proved/agent

Statement: In Claim 99 assume symmetric endpoints, a reduced equivalence and both simple lists in W. There is a symmetric algebra C on W with mutual annihilators I,J in its radical, I≅D(D_A), J≅D(D_B), C/J=D_A and C/I=D_B. The square I² is dual to the smooth quotient of D_A by maps through the ordinary A-simples and similarly for J². The dimensions of Z(C)∩I² and Z(C)∩J² in characteristic zero are |W|−s(A) and |W|−s(B).

Evidence: [Annihilators, projective resolutions and the mixed complex](notes/2026-12-29-133642-complementary-ideals-and-their-squares-in-a-symmetric-corner.md)

Dependencies: Claim 69 and the choice of W in Claim 99.

### 101. The normalized flag complex

Status: proved/agent

Statement: For a split basic selfinjective algebra without semisimple factors the normalized simplicial split Grothendieck groups of flags modulo split projective flags form a complex invariant up to based isomorphism under stable equivalence of Morita type. It is integrally chain homotopy equivalent to the Cartan map in degrees two and one. Over a finite field, on indecomposable strict paths from zero to zero in the stable category a finite basic detector gives a matching by socle multiplicities of the arrow kernels on that detector. If it contains all simple testers, the signed sum at each marking is finite and leaves exactly one coordinate monomial per indecomposable tester.

Evidence: [Comparison with stable diagrams, elimination and common markings](notes/2026-12-29-133642-the-normalized-flag-complex-and-projective-total-matchings.md)

Dependencies: Krull–Schmidt, Serre duality and projective-injective splitting.

### 102. Subdivision on both sides

Status: proved/agent

Statement: A reduced biadjoint stable equivalence of Morita type between split basic weakly symmetric algebras with n,m simples and no semisimple factors gives another such stable equivalence of Morita type with 2n+m,n+2m simples. After shifting the equivalence once, each image of an ordinary simple, in either direction, is a projective radical or a projective modulo socle. The two trace ideals contain the radical squares and the residues are hereditary. Before shifting there is a common additive quotient of the two module categories modulo socles, erasing projectives on one side and injectives on the other.

Evidence: [Simultaneous subdivision, the trace ideals and the additive quotient](notes/2026-12-29-144815-subdivision-of-both-simple-systems-and-a-common-additive-quotient.md)

Dependencies: Claims 63 and 73.

### 103. Closed flags for matrix coefficients

Status: proved/agent

Statement: In the split symmetric finite-field setting of Claim 93 with coefficients M_s(k), s≥2, the joint Euler product over nonordinary simples divided by the mixed bipartite kernel has a formula by closed flags of reduced diagrams. For any odd p dividing |k|−1, augmenting the pair by sufficiently many copies of the regular exterior bimodules gives congruence of that quotient to 1 to arbitrarily high p-adic order uniformly over all degrees.

Evidence: [Formula (1), normalized shifted kernels and valuation bound](notes/2026-12-29-144815-closed-flags-for-matrix-coefficients-and-a-mixed-kernel.md)

Dependencies: Claims 91 and 93.

### 104. Smooth lists of monomorphisms

Status: proved/agent

Statement: For a biadjoint stable equivalence of Morita type between basic weakly symmetric algebras without simple projectives over an algebraically closed field, finite lists of indecomposable monomorphisms can be enlarged to matched lists including projective disks and stalks with smooth endomorphism algebras over the dual-number extensions. Deletion of all projective stalks preserves smoothness. On pushing the inverse graded Hom matrix to the common projective-free cokernel labels, deletion subtracts (R−tS)(L−tS)ᵗ, where R,S,L denote the coordinate columns of radicals, simples and quotients by the socle of indecomposable projectives.

Evidence: [Smooth enlargement, simple resolutions and inverse matrices](notes/2026-12-29-144815-smooth-lists-of-monomorphisms-omitting-projective-stalks.md)

Dependencies: Claims 48 and 97.

### 105. The radical lift of orthogonal bricks

Status: proved/agent

Statement: For a split basic symmetric A without simple projectives, the two-term lift Y↦(Y,rad Y) into the trivial extension of A/soc A, with off-diagonal action by multiplication, preserves systems of pairwise orthogonal stable bricks. Both translates together have the same property in the two-sheet cover. This lift can fail generation even for the syzygy of the simple over k[x,y]/(x²,y²).

Evidence: [Hom formulas, image test and a missed module](notes/2026-12-29-144815-lifting-orthogonal-bricks-to-a-trivial-extension-and-failure-of-generation.md)

Dependencies: Stable Hom and the two ordinary short exact sequences in the image test.

### 106. The relative tensor algebra of two inverse functors

Status: proved/agent

Statement: For split basic symmetric algebras without simple projectives and normalized biadjoint stable Morita functors F,G with faithful projective complements, the two Serre embeddings a,b in simultaneous splittings satisfy Ext¹(a(X),b(Y))≅Hom_A(X,L Y), with L the middle homology of F→F ker(GF→1)→F. After adding two free exterior pairs with zero loop composites, the deformed tensor algebra has the stated associated graded and a length-two relative bimodule resolution. For parameters λ_A λ_B(λ_A−λ_B)≠0 it is smooth. At (1,1), the right derived adjoint of a is [X→F ker u→X] in degrees 0 to 2, with left adjoint its shift by 2.

Evidence: [Mixed extensions, tensor words, reflections and derived Hom](notes/2026-12-29-155418-simultaneous-splittings-and-derived-hom-over-the-deformed-tensor-algebra.md)

Dependencies: Claim 83 for the symmetric normalization. The resolution and mixed extension formula are proved in the note.

### 107. Weakly symmetric normalization and middle homology

Status: proved/agent

Statement: For split basic weakly symmetric algebras without simple projectives a biadjoint stable equivalence of Morita type can be normalized at both ends after adding projective bimodules. Over a field with more than three elements further augmentation gives L stably isomorphic to ΩF⊕Ω⁻¹F when the outer two maps of the middle complex are monic and epic. For symmetric pairs with normalized dualities from compatible primitive-zero symmetrizing forms, this decomposition already holds under the same monicity and epicity hypotheses.

Evidence: [Normalization and the stable map between the end terms](notes/2026-12-29-155418-normalizing-weakly-symmetric-pairs-and-splitting-the-middle-bimodule.md)

Dependencies: Claims 72 and 106.

### 108. Socle parameters detecting mixed extensions

Status: proved/agent

Statement: For a normalized symmetric pair as in Claim 106 with trace-compatible primitive-zero symmetrizing forms, deforming the two parameters to 1+α,1+β by central socle elements still permits the two families on projective-free labels. For an absolutely indecomposable projective-free Y, every stable map X→ΣFY from a projective-free X occurs as the A-extension of a mixed lift except for split epimorphisms when β·top(GΣF₀Y) ≠ α·soc(FY). Here F₀ omits projective summands and Σ is minimal cosyzygy.

Evidence: [Linear equations and projective trace pairing](notes/2026-12-29-155418-central-socle-parameters-for-mixed-extensions.md)

Dependencies: Claims 83 and 106.

### 109. Simple simultaneous splittings

Status: proved/agent

Statement: For reduced normalized symmetric pairs over an algebraically closed field of characteristic zero as in the note, simples off the A family correspond to nonzero projective U over B and square-zero d on FU with partial trace 1_U and no invariant FU′ for a proper nonzero B-submodule U′. For any split basic weakly symmetric normalized pair without simple projectives, a fixed enlargement by external projectives realizes every nonzero matched pair of projective-free modules as the two components of a simple, including decomposable pairs.

Evidence: [Elimination, actions and fixed enlargement](notes/2026-12-29-155418-simple-simultaneous-splittings-by-partial-traces-and-their-stable-labels.md)

Dependencies: Claims 83, 106 and 107.

### 110. Projective summands and Fourier series for simultaneous splittings

Status: proved/agent

Statement: For normalized split symmetric pairs with the trace compatibility in the note, projective-component triples lift at central socle parameters precisely under ordinary admissibility and the linear parameter equation on every geometric indecomposable summand. Reduced split diagrams with projective complements T,V have opposite traces on T,V. Their admissible finite-field series has two Fourier expressions under the positivity hypotheses in the note.

Evidence: [Hyperplanes, reflections and series](notes/2026-12-29-170005-socle-hyperplanes-and-fourier-series-for-simultaneous-splittings.md)

Dependencies: Claims 83, 106 and 108.

### 111. Determinant identities for mixed maps between two simple systems

Status: proved/agent

Statement: In a common triangulated stable category of split basic selfinjectives, choose arbitrary subspaces of maps from one simple system to the other. The two polynomial matrices from successive kernel and quotient operations on radicals and socle quotients have equal determinant and a common rectangular transfer matrix as specified in the note. For symmetric algebras the operators for either direction give matching spectra for reversed words away from the Boolean evaluations of the polynomial.

Evidence: [Euler vectors, determinant and projection relations](notes/2026-12-29-170005-determinants-and-spectra-from-mixed-maps-of-simple-systems.md)

Dependencies: Claims 68 and 86.

### 112. Finite matrix of the two removal rules

Status: proved/agent

Statement: For a reduced biadjoint stable equivalence of Morita type of split basic weakly symmetric algebras over an algebraically closed field with no semisimple blocks and disjoint simple systems of sizes n,m, the weights of the simultaneous top and socle rules are the kernel of an explicit (n+m) by 2n matrix Z_A. This kernel pairs perfectly with the left kernel of the corresponding Z_B. Every weight works also on arbitrary subspaces of the available mixed maps. The difference of right nullities equals n−m.

Evidence: [Reduction, defect pairing and representatives](notes/2026-12-29-170005-a-finite-matrix-for-the-defect-of-the-two-removal-rules.md)

Dependencies: Claim 111.

### 113. One-sided relation spaces and subdivision weights

Status: proved/agent

Statement: Under Claim 112 the integral span of the top-step relations on A is Ω times that of the socle-step relations on B. Their operator kernels differ by the opposite shift. Both weights give virtually representable composition functionals on the common fixed subcategory on A. For the single and simultaneous subdivisions the weight spaces are respectively ker((E−D)ᵗ) and ker((E+D)ᵗ), with D,E the two arrow multiplicity matrices in the note. In the simultaneous case the opposite left kernel has explicit representatives on two-layer modules.

Evidence: [Spans, kernels and representability](notes/2026-12-29-173946-one-sided-relations-and-their-common-kernel-conditions.md), [subdivision calculations](notes/2026-12-29-173946-the-defect-matrix-on-subdivided-algebras.md)

Dependencies: Claims 73, 102 and 112.

### 114. Projective middle terms and the two projections

Status: proved/agent

Statement: For reduced biadjoint Morita-type equivalent split basic symmetric algebras without simple projectives, the rows 0→X→P→FY→0 with P projective form a Frobenius category whose two endpoint quotients recover the two module categories. With the normalization and monic c in the note these rows identify with the triples in the monic-arrow, epic-adjoint category on which all composites between two specified families vanish. On a finite list with smooth end algebras and all endpoints, the two projection cones are perfect idempotent bimodule complexes, and their ordered product is the ambient extension bimodule shifted by −2.

Evidence: [Rows, the finite corner, recognition criterion and cones](notes/2026-12-29-173946-projective-middle-terms-and-two-perfect-cones.md)

Dependencies: Claims 48, 77, 99 and 106.

### 115. Hochschild comparisons for the simultaneous lifts

Status: proved/agent

Statement: For the product-quotient complex of Claim 99 with the simple labels included, the term HH₂(V,H¹ RHom_U(K,K)) in the cyclic tensor comparison has dimension n and the term with sides exchanged has dimension m. All higher Hochschild homology in that row vanishes. In the symmetric disjoint case the note also computes the outer cohomology of the restricted endomorphism complexes of the common dg truncation at the opposite radical and socle-quotient pairs.

Evidence: [Spectral sequences and relative diagonal](notes/2026-12-29-173946-two-hochschild-spectral-sequences-for-the-simultaneous-lifts.md)

Dependencies: Claims 99 and 100.

### 116. Euler products on path algebras

Status: proved/agent

Statement: For the path algebra of any finite quiver over ℂ and a finitely presented module W, take the product over simple isomorphism classes X of (1−t^dim X) with exponent dim Hom(W,X), integrating exponents in each dimension by compactly supported Euler characteristic. The resulting formal series is a polynomial given by Möbius inversion on closed subspaces of a finite linear presentation. For the separated path algebras of Claim 89 the corresponding products with exponents given by each coordinate of the opposite nonexceptional simple are rational.

Evidence: [Finite formula, proof by framed quotients and application](notes/2026-12-29-182701-finite-euler-products-for-finitely-presented-modules-over-path-algebras.md)

Dependencies: Claims 88–90 for the application.

### 117. Finite flags for partial section conditions

Status: proved/agent

Statement: In the symmetric complex section construction of Claim 88, the Euler products of Claim 116 for modules representing partial section conditions are alternating sums on the admissible flag varieties of the input module under the projectivity condition in the note. In the separated construction with the indicated monic crossing, let P̂ T_X be the largest exceptional subobject of Ĝ X. If no G S_i is simple then, for each B-simple T_j, the Euler integral of [soc T_X : T_j] over all simple sections X of dimension x equals one at x=soc(F T_j) and zero elsewhere.

Evidence: [Partial presentations, inversion and maps from exceptional modules](notes/2026-12-29-182701-euler-products-by-submodules-with-partial-sections.md)

Dependencies: Claims 88–90, 106 and 116.

### 118. Joint Euler moments on partial sections

Status: proved/agent

Statement: Under the hypotheses of Claim 117 on all subsums of a finite list, the order r−1 limits at q=1 of the r-fold mixed differences of logarithms of the partial flag polynomials at Hodge variables (q,1) give all mixed Euler moments of the corresponding Hom dimensions. In each dimension vector they determine the joint Euler distribution.

Evidence: [Framed quotients, direct sums and the Euler limit](notes/2026-12-29-184818-joint-euler-moments-from-flags-of-partial-sections.md)

Dependencies: Claims 116–117.

### 119. Reciprocity for unframed Hall series

Status: proved/agent

Statement: For a normalized symmetric complex pair as in Claim 117 with sufficiently large generic exterior augmentations in both orientations, the leading framing degrees give a Hall series on B with weights from Hom out of G₀ Sᵢ. Its logarithm times q−1 has a coefficientwise limit expressed by dilogarithms of stabilized simple-pair Euler characteristics. After adding the zero-module terms, the two opposite series agree by an invertible integral monomial change, also with singular Cartan matrices.

Evidence: [Framing interpolation, simultaneous orientations and change of variables](notes/2026-12-29-184818-the-hall-series-of-the-two-opposite-section-constructions.md)

Dependencies: Claims 88–90, 117–118.

### 120. A table of projective multiplicities for each stable module

Status: proved/agent

Statement: In Claim 119 the unframed logarithm can be refined to individual isomorphism classes. For each projective-free B-module T the resulting Euler coefficients indexed by projective multiplicities in T_X and V_Y are interchanged with those for D Σ F₀ T on the opposite side. Each row and column has finite support. For T=0 the two iterated totals are the two simple counts. For T nonzero they are the indicators of simplicity of T and D Σ F₀ T respectively.

Evidence: [Split classes and projective multiplicities](notes/2026-12-29-184818-pairing-the-two-projective-multiplicities-at-a-fixed-stable-module.md)

Dependencies: Claims 118–119.
