# Durable claims: Auslander questions

For AUS-036, also use the
[imported CE finiteness and two-approximation results](notes/2026-09-11-221648-imported-ce-finiteness-and-two-approximation-method.md).
Their primary claim records remain `subcat-research/ce-ke-t-structures`
33–34 and 133; the import preserves their proved/agent provenance.

### 1. Representation equivalence is determined by indecomposable cardinality

Status: proved/agent

Statement: For finite-dimensional algebras A and B over an algebraically closed field k, the categories of finite modules have equivalent representations in Auslander's sense—a finite zigzag of full dense additive functors reflecting isomorphisms—if and only if their sets of indecomposable isomorphism classes have the same cardinality. Over C, the Kronecker path algebra and the exterior algebra on three generators therefore have equivalent representations, although their representation dimensions are 3 and 4 respectively.

Evidence:

- [Proof and original-definition check](notes/2026-09-07-103448-representation-equivalence-and-source-audit.md)
- [Literature inputs IY and RO](SOURCES.md)

Dependencies: the Krull–Schmidt theorem, the categorical radical, Auslander's hereditary representation-dimension bound and finite-type characterization, and Rouquier's exterior-algebra theorem, as specified in the evidence note.

### 2. Uniform relative finitistic dimension is infinite for the Kronecker algebra

Status: proved/agent

Statement: Over every field k, the Kronecker path algebra A has finite generator-cogenerators G_n and finite modules X_n, for every n≥1, such that pd_{F_{G_n}} X_n=n, where F_G consists of short exact sequences remaining exact under Hom_A(G,−). Hence the supremum over finite generators G of findim_{F_G} A is infinite, although gl.dim A=1. This refutes the uniform relative finitistic-dimension assertion AUS-032.

Evidence:

- [Explicit proof and older literature coverage](notes/2026-09-07-111356-unbounded-relative-finitistic-dimension.md)
- [Dlab–Ringel source](SOURCES.md#dr-unbounded-relative-dimensions-over-a-fixed-hereditary-algebra)

Dependencies: none.

### 3. Arbitrarily many nonprojective tau-rigid bricks can have identical composition factors

Status: proved/agent

Statement: For every field k and integer r≥2 there is a split basic connected k-algebra A of dimension r²+r+1 with pairwise nonisomorphic bricks M_1,...,M_r of projective dimension one, all having the same square-free composition class [S_1]+...+[S_r] for distinct simple A-modules S_i, and satisfying Hom_A(M_i,τM_j)=0 for every i,j. In particular, nonprojective tau-rigid indecomposables need not be determined by their composition factors, refuting AUS-043. The algebra is allowed to depend on r.

Evidence:

- [All-field proof and general construction](notes/2026-09-07-111356-nonprojective-tau-rigid-composition-counterexample.md)
- [QPA verification of r=2 over Q and F_2](../../results/auslander-questions/tau-rigid-composition-counterexample.md)
- [Literature audit and known projective seed](notes/2026-09-07-114529-tau-rigid-composition-literature-audit.md)

Dependencies: none.

### 4. Ext Loewy bounds detect representation type

Status: proved/agent

Statement: For a nonzero Artin algebra A of Loewy length L, let e(A) be the supremum of the ring Loewy lengths of End_A(N) over finite indecomposable N, and b(A) the supremum of the End_A(C)^op-module Loewy lengths of Ext¹_A(C,S) over finite indecomposable C and simple S, with LL(0)=0. Then b(A)≤e(A)≤L max(1,b(A)). For every such Artin algebra, b(A)<∞ if and only if A is representation-finite. In infinite type there is one simple S for which these Ext Loewy lengths are unbounded as C varies.

Evidence:

- [Proof, source locators and scope audit](notes/2026-09-07-122015-ext-semisimplicity-and-representation-type.md)
- The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) gives the Loewy-length criterion needed for the [Ext deduction](../bounded-endomorphism-rings/notes/2026-12-03-101712-tang-endomorphism-loewy-length.md#individual-endomorphisms-and-ext).

Dependencies: bounded-endomorphism-rings:4 and Auslander–Reiten duality.

### 5. Socle criterion for Ext semisimplicity and its finite-type boundary

Status: proved/agent

Statement: For every Artin algebra A, Ext¹_A(C,S) is semisimple over End_A(C)^op for all finite indecomposable C and simple S if and only if rad End_A(N) annihilates soc N for every finite indecomposable N. Over effectively presented algebraically closed fields this property admits a terminating membership decision procedure. It implies finite representation type for every Artin algebra. The converse fails. More precisely the algebras are exactly those of finite type with no triple S,X,Y on the valued AR graph where S is simple, Y is shorter than X, deletion of X kills all Hom(Y,I) to injectives and strictly reduces the normalized Hom length from S to Y. Deletion means factoring out maps through add X. For a prescribed nonprojective C use X=τC. Over every field, the five-dimensional algebra with loop x at 1, arrow b:1→2 and relation x²=0 has seven indecomposable right modules, and C=(k[x]/(x²),0) has Ext¹_A(C,S_2) of endomorphism-module Loewy length two.

Evidence:

- [Graph classification by single deletions](notes/2026-12-23-122841-ext-semisimplicity-and-partition-lengths-on-the-ar-graph.md)
- [Proof and explicit example](notes/2026-09-07-122015-ext-semisimplicity-and-representation-type.md)
- [Finite F_2 verification](../../results/auslander-questions/ext-semisimplicity-counterexample.md)

Dependencies: 4, [op-invariance Claim 32](../op-invariance/CLAIMS.md#32-finite-valued-ar-graphs-determine-factor-hom-lengths-and-quotient-closures), Auslander–Reiten duality, Butler–Ringel's string/band classification, unnumbered theorem on p. 161 (1987).

### 6. Equality of adjoint images need not give a right adjoint to their inclusion

Status: proved/agent

Statement: Over every field k there are Hom-finite, idempotent-complete additive k-categories C,D of finite type and a k-linear adjunction F:C→D left adjoint to G:D→C such that G is faithful and reflects isomorphisms, G(Im F)=Im G, and the inclusion Im F→D has no right adjoint. Here images are full essential images. Such failure also occurs for exact adjunctions F⊣G⊣F between Hom-finite Frobenius exact categories, with G faithful and reflecting isomorphisms, when idempotent completeness is not required. This refutes AUS-039.

Evidence:

- [Counterexamples and exact source scope](notes/2026-09-07-125057-adjoint-image-converse-counterexamples.md)

Dependencies: none.

### 7. Global tau-rigidity does not determine nonprojective composition factors

Status: proved/agent

Statement: For every field k and integer n≥4, let A_n be the path algebra of the doubled line 1⇄2⇄...⇄n modulo all paths of length two. This is a split basic connected algebra of dimension 3n−2 with exactly n² indecomposable finite modules, every one of which has endomorphism ring k and is τ-rigid. Nevertheless, two nonisomorphic sincere indecomposables, both nonprojective and noninjective, have the same square-free composition class [S_1]+...+[S_n]. Thus the algebra-wide composition-factor assertion AUS-044 is false over every field.

Evidence:

- [All-field proof and source audit](notes/2026-09-07-131025-global-tau-rigidity-does-not-determine-composition-factors.md)
- [QPA verification over Q and F_2](../../results/auslander-questions/global-tau-rigid-composition-counterexample.md)

Dependencies: Butler–Ringel's string/band classification, unnumbered theorem on p. 161 (1987).

### 8. Finite projective dimension does not ensure relative almost split sequences

Status: proved/agent

Statement: For every field k, there is a split basic connected monomial k-algebra A of dimension eleven with left finitistic dimension one and a simple left module S of projective dimension one such that no right almost split morphism ends at S in C=P^∞(A), the category of finite left modules of finite projective dimension. Thus C, already equal to the category of modules of projective dimension at most one, has no almost split sequence ending at S. It is also not contravariantly finite. This refutes AUS-034 over every field.

Evidence:

- [Explicit proof and source audit](notes/2026-09-07-134608-finite-projective-dimension-without-right-almost-split.md)
- [Finite QPA verification over Q and F_2](../../results/auslander-questions/finite-pd-without-right-almost-split.md)

Dependencies: none.

### 9. Bounded tests for the left perpendicular to projective dimension one

Status: proved/agent

Statement: Let A be a nonzero algebra finite over a commutative Artin ring R, let X be a finite left A-module, and put a=length_R A and d=length_R Ext²_A(X,A). Then Ext¹_A(X,Y)=0 for every finite Y with pd_A Y≤1 if and only if Ext¹_A(X,A)=0 and Ext²_A(X,u) is injective for every monomorphism u:A^d→A^(ad). The second condition is vacuous for d=0. Failure has a witness Y with length_R Y≤max{a,a(a−1)d}. For finite-dimensional algebras over algebraically closed fields this yields an explicit finite polynomial-ideal criterion, and hence a membership algorithm with effective exact coefficients; finite fields and finite Artin rings admit a terminating enumeration.

Evidence:

- [Proof, polynomial criterion and source audit](notes/2026-09-07-143119-bounded-tests-for-the-left-perpendicular-to-pd-one.md)

Dependencies: none.

### 10. Intrinsic recognition of ADR algebras

Status: proved/agent

Statement: Let B be a nonzero basic Artin algebra with primitive idempotents e_1,...,e_N and simple left modules S_v=top(B e_v). Put E={v:Hom_B(S_v,B)≠0 or Ext¹_B(S_v,B)≠0}, e=Σ_{v∈E}e_v, A=eBe, J=rad A, M_v=eB e_v and l_i=LL(A e_i) for i∈E. Then B is Morita equivalent to an ADR algebra if and only if every M_v has simple top top(A e_{i(v)}), its composition length equals that of A e_{i(v)}/J^{LL(M_v)}e_{i(v)}, and N=Σ_{i∈E}l_i. In that case A is the uniquely determined Morita class of the original algebra. This gives a finite intrinsic recognition criterion in full Artin scope, and an effective procedure from split basic bound-quiver presentations over effective fields.

Evidence:

- [Proof, recognition conditions and literature assessment](notes/2026-09-07-203918-intrinsic-recognition-of-adr-algebras.md)

Dependencies: Artin duality and idempotent restriction/right-adjoint construction, proved in the note; the canonical recovery agrees with Auslander's Propositions 9.3–9.4 and Theorem 10.3(d).

### 11. Two middle summands with unbounded representation dimension

Status: proved/agent

Statement: For every algebraically closed field k of characteristic zero and c≥3, the exterior algebra E_c=Λ_k(k^c) has α(E_c)=2 and repdim(E_c)=c+1, while rad E_c is indecomposable with top dimension c. Here α counts all indecomposable summands, with multiplicity and including projectives, in ordinary almost split middle terms. Consequently α≤2 imposes no uniform bound on representation dimension or the number of generators of a projective radical, and the proposed extension of Auslander–Reiten's Theorem 4.6 without finite representation type (AUS-069) is false.

Evidence:

- [Proof and exact literature inputs](notes/2026-09-07-222824-exterior-algebras-with-two-middle-summands.md)

Dependencies: none.

### 12. Finite Ext-injective cogenerators in self-orthogonal perpendiculars

Status: proved/literature

Statement: Let A be an Artin algebra, T a self-orthogonal finite left A-module, and X=^⊥T, with perpendiculars using all positive Ext degrees. Then X has a finite Ext-injective cogenerator V if and only if there exists W in X such that every M in X embeds into a finite direct sum of copies of W. When these conditions hold, the Ext-injectives of X are exactly add V, V is self-orthogonal, and X=^⊥V. In particular, contravariant finiteness of X implies finitely many indecomposable Ext-injectives, answering AUS-028 without a finite-injective-dimension hypothesis.

Evidence:

- [Exact source match and construction](notes/2026-09-08-073918-finite-ext-injectives-from-bongartz-completion.md)
- Enomoto, arXiv:2301.13498v2, source lines 467–474, 576–580 and 595–623, under Artin duality.

Dependencies: Artin duality; Enomoto's finite-cover criterion for Bongartz completion.

### 13. Uniserial stable representables have uniserial first syzygies

Status: proved/agent

Statement: Let A be an Artin algebra and C an indecomposable nonprojective finite left A-module. If the functor Hom_A(−,C) modulo maps factoring through projectives has its subfunctors totally ordered, then the kernel ΩC of a projective cover of C is uniserial, including when ΩC is projective. Dually, for indecomposable noninjective C, uniseriality of Hom_A(C,−) modulo maps factoring through injectives implies that the cokernel of an injective envelope of C is uniserial.

Evidence:

- [Proof and source audit](notes/2026-09-08-152242-uniserial-stable-representables-have-uniserial-syzygies.md)

Dependencies: Auslander–Reiten, Uniserial functors, Proposition 1.3(a)(ii)–(iii), its functor-duality argument, and Proposition 1.5(a); Artin duality.

### 14. Strong preprojectivity is detected by incoming irreducible maps

Status: proved/agent

Statement: For every Artin algebra A, let P and P_∞ denote respectively the finite and residual parts of its preprojective partition. Every preprojective module is strongly preprojective if and only if every irreducible map X→Y with X∈P_∞ and Y∈P has image contained in rad Y. If a given indecomposable preprojective M is not strongly preprojective, a violating map can be chosen with X an indecomposable summand of tr_{P_∞}(M) and Y a summand of the almost split middle term starting at X.

Evidence:

- [Trace factorization and proof](notes/2026-09-09-215514-strong-preprojectivity-detected-at-irreducible-boundaries.md)

Dependencies: Auslander–Smalø, Preprojective modules over Artin algebras, Theorem 9.1(i)–(ii); minimal left almost split maps and the categorical radical.

### 15. Successor-closed preprojectives need not be strongly preprojective

Status: proved/agent

Statement: There is a connected basic complex algebra A of dimension 15 and global dimension two whose finite-layer Auslander–Smalø partition-preprojectives are closed under irreducible successors, but which has an indecomposable M∈P_1 of dimension 23 with tr_{P_∞}(M)⊄rad M. Thus AUS-051's no-outgoing-irreducible-map hypothesis does not imply that all preprojectives are strongly preprojective. The statement holds for right A-modules and hence for left A^op-modules.

Evidence:

- [Construction and complete proof](notes/2026-09-09-223957-successor-closed-preprojectives-need-not-be-strong.md)
- [Finite certificate and verification commands](../../results/auslander-questions/preprojective-boundary-counterexample.md)

Dependencies: Auslander–Smalø's finite-image-support and P_1 criteria and projective-to-preprojective paths; the classical tilting and derived equivalence theorems; hereditary preprojective component structure, with exact source locators in the proof.

### 16. The two-middle quotient assertion holds for self-injective algebras

Status: proved/agent

Statement: Let A be a self-injective Artin algebra such that every almost split sequence has at most two indecomposable middle summands, including projectives and counting multiplicity. Every nonprojective simple A-module then has an indecomposable almost split middle term. In particular, if P is indecomposable projective and U is a nonzero indecomposable direct summand of rad P with P/U nonprojective, then α(P/U)=1.

Evidence: [Proof and AUS-047 allocation](notes/2026-09-09-230210-two-middle-quotient-allocation-and-self-injective-case.md).

Dependencies: the standard projective-injective almost split sequence; syzygy equivalence of the stable category of a self-injective Artin algebra.

### 17. Simple injective middle terms exclude noncyclic local attachments

Status: proved/agent

Statement: Over a finite-dimensional split basic algebra, a nonprojective simple injective S with minimal projective presentation P₁→P₀→S has almost split middle νP₁, where ν is the Nakayama functor. Let B be a finite-dimensional split basic k-algebra, N a finite right B-module, and A=B[N]. If an old simple S_j has nonsimple injective envelope over B and r_j=[top N:S_j]≥2, then α(A)≥r_j+1. Thus, for self-injective B without a semisimple direct factor, α(A)≤2 forces top N to be multiplicity-free. In particular, for local nonsemisimple B and r=dim_k top N≥2, α_A(S_new)=r and α(A)≥r+1. Here α includes all indecomposable middle summands with multiplicity.

Evidence:

- [Proof and nonsimple-quotient reduction](notes/2026-09-09-232539-simple-quotient-reduction-and-local-extension-obstruction.md)
- [Vertexwise attachment obstruction](notes/2026-09-10-155617-thin-endpoints-and-attachment-top-obstructions.md)

Dependencies: Auslander–Reiten duality, Nakayama equivalence on projectives and injectives, and the dual of the projective-source formula in Auslander–Reiten, Uniserial functors, Lemma 4.4.

### 18. The graded exterior base controls all old endpoints

Status: proved/agent

Statement: Let k be algebraically closed, p prime with char k not dividing 2p,
E=Λ_k(x₀,x₁,x₂), and B=E⋊C_p for any action by k-algebra automorphisms.
Then α(B)=2, where α counts all indecomposable almost split
middle summands with multiplicity, including projectives. For every finite
right B-module N, every almost split sequence over the one-point extension
B[N] ending in a module supported on the old vertices has at most two
indecomposable middle summands.

Evidence:

- [Prime cyclic extension and source inputs](notes/2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md)
- [Original C₂ argument and source checks](notes/2026-09-10-000913-two-middle-bound-for-the-graded-exterior-base.md)

Dependencies: Bergh–Erdmann's exterior-algebra stable component theorem;
Solberg, Strongly graded rings and almost split sequences, Theorem 6(a);
Simson–Skowroński, Elements III, XV Theorem 1.6.

### 19. Proper framings have unbounded simple syzygy multiplicities

Status: proved/agent

Statement: Let A be the 28-dimensional algebra B[N] defined in the evidence
note, over any field k. The full subcategory of mod A in which u, x_(0,2),
and x_(2,2) are invertible is wide and equivalent to the category of
finite-dimensional right k⟨x,y⟩-modules. For its object F(W,X,Y), normalized
by u=x_(0,2)=x_(2,2)=1, w=X and x_(1,2)=Y, the multiplicity of S_c as a
direct summand of Ω_A F(W,X,Y) equals dim W/(W(1+X)+WXY), using row
operators. For every m≥1 this subcategory contains an absolutely
indecomposable M_m of dimension vector (2m−1,2m−1,2m−1,2m−1) whose first
syzygy has exactly m copies of S_c as direct summands.

Evidence: [Construction and proof](notes/2026-09-10-024810-proper-framings-with-unbounded-simple-syzygy-summands.md).

Dependencies: the explicit presentation of B[N] in the construction note;
minimal projective covers and the Krull–Schmidt theorem.

### 20. Bipartite framings have indecomposable middles

Status: proved/agent

Statement: Over every field, let A be the algebra of Claim 19 and H the
full subcategory in which only u,w,x_(0,c),x_(1,c),x_(2,c) may act
nontrivially. Every nonzero indecomposable M∈H is nonprojective and
has α_A(M)=1 unless M≅S_o, for which α_A(M)=2. In characteristic
five every nonprojective member of its defined τ-orbit has α≤2.

Place o,c in degree zero and a,b in degree one, and let Q_H be the
largest quotient supported at these four graded vertices. Write
V,U,W,Z for M's spaces and s,t,v for its old arrows. For arbitrary
M∈H with no S_a or S_b summand, Q_H(τ_A M) is isomorphic to
(I_a^H)^δ⊕S_o^p⊕S_c^q for some p,q≥0, where I_a^H is the injective
of the hereditary category H with socle S_a and
δ=dim U/(im u+s(v⁻¹(im w))+t(v⁻¹(im w))). Moreover,
Hom_gr A(τ_A M,M′)=0 whenever u_M is surjective, M has no S_b
summand, and M′∈H has no S_o summand.

Evidence:

- [All bipartite framings](notes/2026-09-10-172230-all-bipartite-framings-have-indecomposable-middles.md)
- [Surjective-u cross-Hom vanishing](notes/2026-09-10-165717-surjective-bipartite-framings-have-indecomposable-middles.md)
- [Original graded presentation and source check](notes/2026-09-10-084150-two-operator-framings-have-indecomposable-middle-terms.md)

Dependencies: Claim 19's algebra presentation; graded DTr;
Gordon–Green's forgetful theorems; the complete projective/injective
boundary for the orbit statement.

### 21. Thin endpoints and their translation orbits satisfy the two-middle bound

Status: proved/agent

Statement: Let A be the 28-dimensional algebra B[N] of Claim 19 over a
field of characteristic five. Every thin indecomposable with nonzero
new-vertex space is either the projective P_o, the simple S_o with
α(S_o)=2, or an endpoint with α=1. Every defined nonprojective member
of its τ-orbit has α≤2. Here thin means dimension at most one at each
vertex. If the field is algebraically closed, α≤2 holds for every
thin indecomposable nonprojective A-module, including old endpoints.

Evidence:

- [Thin forms, scalar extension, and orbit propagation](notes/2026-09-10-155617-thin-endpoints-and-attachment-top-obstructions.md)
- [Finite certificate and replay](../../results/auslander-questions/three-graded-two-middle-candidate.md)

Dependencies: Claims 18 and 20; the thin classification and the complete
projective/injective boundary certificate cited in the proof.

### 22. Periodic modules detect a quadratic pencil

Status: proved/agent

Statement: Over every field k, let A=B[N] be the 28-dimensional algebra
of Claim 19, with old vertices a,b,c indexed modulo three. Set
q_t=x_(0,t)x_(1,t+1), r_t(λ)=x_(2,t)−λq_t, and
L_λ=P_a/r_a(λ)P_c. For every λ∈k, L_λ is a four-dimensional brick,
τ_A L_λ≅L_λ and Ω_A³L_λ≅L_(−λ). For every finite right A-module M
with old restriction Y,
D Ext¹_A(M,L_λ)≅ker Y(r_a(λ))/im Y(r_b(−λ)). For i>0,
dim_k Ext^i_A(L_λ,P_o) is one if i≡2 modulo three and zero otherwise.
Writing d_λ(M)=dim_k Ext¹_A(M,L_λ) and
C(M)=im(u_M: M_o→M_a)∩ker Y(x_(2,a)), one has
 d_λ(τM)=dim_k ker Y(r_a(λ))/(im Y(r_b(−λ))+C(M)).
In particular, surjectivity of u_M forces d_λ(τM)=0 for every λ.
On every infinite forward τ-orbit of nonprojectives, d_λ eventually
stabilizes at one common stage for all λ∈k. On a regular component
with no periodic τ-orbits, each limiting function is τ-invariant,
additive on almost split sequences, and either everywhere positive
or identically zero.

Evidence:

- [Periodic resolution and arbitrary-endpoint formula](notes/2026-09-10-162556-periodic-modules-and-a-quadratic-pencil.md)
- [One-step quotient and additive limits](notes/2026-09-10-164023-framed-cycles-and-additive-translation-limits.md)

Dependencies: the candidate's explicit presentation; DTr and
Auslander–Reiten duality.

### 23. A radical condition bounds graded framings

Status: proved/agent

Statement: Let Σ be the separated quiver of the old algebra B, placed
in degrees one and two. Let D consist of graded A-modules with new
space in degree one and old part Y generated in degree zero, supported
in degrees 0,1,2, with no degree-zero socle, such that rad Y has no
nonzero injective direct summand as a Σ-representation. Exclude S_o
summands. For every indecomposable M∈D with both parts nonzero, put
R=I_c/soc I_c, graded with old generator degree zero and new degree
one, and d=dim Hom_gr A(M,R). Over every field there is a graded
epimorphism τ_A M→R^d through which every graded map to an object
of D factors uniquely. If d=0, M has an indecomposable middle.
Over an algebraically closed field of characteristic five, M and
every nonprojective member of its defined τ-orbit have α≤2.

In particular, every indecomposable whose old part belongs to
add(Q_a⊕Q_b⊕Q_c), Q_j=P_j/soc P_j, satisfies that characteristic-five
bound, including its defined nonprojective τ-orbit. For proper nonzero
framings in this class, write F,G,H:V→W_b for the projected Q_b
framing u=q_01⊗F, w=q_02⊗G+q_12⊗H. Then
d=dim W_b/(im G+im(F−H)); in particular no Q_b summand gives d=0.

Evidence:

- [The radical criterion and mixed framings](notes/2026-09-10-181541-graded-framings-and-the-separated-radical.md)
- [The preceding factorization and radical-cube argument](notes/2026-09-10-175230-socle-quotient-framings-and-one-module-factorization.md)

Dependencies: Claim 19's algebra presentation; Claim 18 for old
endpoints; the complete characteristic-five projective/injective
boundary; graded stable syzygy for B; Gordon–Green's forgetful theorems.

### 24. Projective-radical framings form a finite controlled class

Status: proved/agent

Statement: For the algebra A=B[N] of Claim 19 over every field,
the full subcategory of finite A-modules whose old restriction lies
in add(rad P_a⊕rad P_b⊕rad P_c) has only finitely many indecomposable
isomorphism classes. Over an algebraically closed field of
characteristic five, every indecomposable in this class and every
nonprojective member of its defined τ-orbit has α≤2, counting all
projective middle summands and multiplicities. No grading or
multiplicity restriction on the framing is required.

Evidence:

- [Classification and graded map bound](notes/2026-09-10-183216-projective-radical-framings.md)

Dependencies: Claim 18 and the construction note's coinduced-endpoint
bound; the complete characteristic-five projective/injective boundary;
Gordon–Green's forgetful theorems.

### 25. Old injective summands give a framing bound

Status: proved/agent

Statement: For A=B[N] of Claim 19 over every field, let M be an
indecomposable graded module with both parts nonzero. Its new space
is in degree one; its old part Y is generated in degree zero,
supported in degrees 0,1,2, with socle entirely in degree two.
Suppose Y=I⊕Y₀ as graded modules, where I belongs to
add(rad P_a⊕rad P_b⊕rad P_c), with the radicals generated in degree
zero, and Hom_gr B(τ_B Y,Y₀)=0. Then α_A(M)≤2. Unless M is
C(rad P_a), C(rad P_c), or the one-dimensional diagonal socle framing
of rad P_a⊕rad P_c, α_A(M)=1. Taking I=0 includes old translate
vanishing, in particular every old linear presentation at this scope.

Let Y₉⊂P_a² be generated by (x_(0,a),x_(1,a)) and (0,x_(2,a)).
Every indecomposable ordinary A-module with nonzero new space and
old restriction in add(Y₉⊕rad P_a⊕rad P_c), containing at least one
Y₉ summand, has α_A(M)=1 over every field.

Over algebraically closed characteristic five, every nonprojective
member of the defined τ-orbit of any endpoint above also has α≤2.
All bounds count projective middle summands and multiplicities.

Evidence:

- [Injective old summands and nonzero translate maps](notes/2026-09-10-191219-injective-old-summands-and-translate-maps.md)
- [Old translate vanishing and the quadratic module](notes/2026-09-10-185721-old-translate-vanishing-and-quadratic-framings.md)
- [Linear case and auxiliary almost split sequence](notes/2026-09-10-184350-linear-framings-with-pure-socle.md)

Dependencies: the candidate presentation; the graded stable-syzygy
argument in Claim 23's proof; the middle-count inequality in Claim 24's
proof; Gordon–Green's forgetful theorems; the complete characteristic-five
boundary for the orbit assertion.

### 26. Injective framing arrows give indecomposable middles

Status: proved/agent

Statement: For A=B[N] of Claim 19 over every field, let M be an
indecomposable graded module with both parts nonzero. Its new space
is in degree one; its old part Y is generated in degree zero,
supported in degrees 0,1,2, with minimal relation generators in
degrees one or two. Suppose soc Y is supported only at (a,2),(b,2)
and both framing maps u,w are injective. Then α_A(M)=1 unless M
is the one-dimensional diagonal socle framing Z of rad P_c⊕rad P_a,
with the radicals generated in degree zero; α_A(Z)≤2. Over an
algebraically closed field of characteristic five, every nonprojective
member of the defined τ-orbit of such M has α≤2. All counts include
projective middle summands and multiplicities.

Evidence:

- [Kernel-map vanishing and a noninjective old image](notes/2026-09-10-192318-injective-framing-arrows-kill-old-kernel-maps.md)

Dependencies: the coinduced-kernel sequence and auxiliary almost
split sequence in Claim 25's proofs; the middle-count inequality
in Claim 24's proof; Gordon–Green's forgetful theorems; the complete
characteristic-five boundary for the orbit assertion.

### 27. Two-layer rigid modules have bounded numbers of summands

Status: proved/agent

Statement: Let A be a finite-dimensional elementary algebra over any
field k, with radical J and A/J≅k^s. If a finite basic A-module M satisfies
J²M=0 and Ext_A^1(M,M)=0, then M has at most 2s indecomposable summands.
For any additive, summand-closed, extension-closed C⊆mod A, each of its
sets of indecomposable Ext-projectives and Ext-injectives annihilated by
J² has cardinality at most 2s. In particular both sets are finite if
J²=0, without requiring C to be functorially finite.
If A is self-injective with J³=0, every finite basic rigid A-module
has at most 3s indecomposable summands, and each relative family
has cardinality at most 3s, again without functorial finiteness.

Evidence:

- [Two-layer rigidity and the approximation obstruction](notes/2026-09-11-212236-relative-projective-finiteness-and-two-layer-rigidity.md)
- [Self-injective radical-cube-zero consequence](notes/2026-09-11-231611-three-layer-reduction-and-the-self-injective-boundary.md#the-adjacent-smaller-self-injective-class-is-finite)

Dependencies: the hereditary rigid-summand bound via Bongartz completion,
with its all-Artin source scope checked in the evidence note;
the essential simple socles of indecomposable projective-injectives
for the self-injective consequence.

### 28. Beilinson families cannot survive as infinite relative projectives

Status: proved/agent

Statement: Over any field k let T=O⊕O(1)⊕O(2) on P²_k, A=End(T)^op, and
P_m=Hom(T,O(m)) for m≥0, viewed as left A-modules. The functorially
finite extension-closed category add(P_0⊕...⊕P_(r−1)) has exactly r
indecomposable Ext-projectives and r Ext-injectives for every r≥1 over
this fixed 15-dimensional A. Every contravariantly finite rigid additive
subcategory of mod A contains only finitely many P_m. If k is
uncountable and algebraically closed, Gamma is any finite-dimensional
k-algebra, and I:mod A→mod Gamma and H:mod Gamma→mod A are k-linear
functors with I fully faithful and H I≅id naturally, every contravariantly
finite rigid additive subcategory contains only finitely many I(P_m).
In particular every functorially finite extension-closed subcategory of
mod Gamma has only finitely many I(P_m) as relative projectives.
This applies to inflation along an algebra quotient onto A, induction
or coinduction from an A corner, and every k-linear fully faithful
exact functor out of mod A.
Over every field, for S=T(A) and inflation ι:mod A→mod S,
every contravariantly finite rigid subcategory contains only
finitely many ιP_m. Every functorially finite rigid subcategory
contains only finitely many isomorphism classes among
Ω_S^r(ιP_m), r∈Z and m≥0, taking representatives without
projective summands. Thus neither relative family of an AUS-036
subcategory of mod S contains infinitely many of these classes.

Evidence:

- [Rigid approximations and unbounded finite counts](notes/2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md)
- [Field extensions and enlarged obstruction scope](notes/2026-09-11-220120-field-extensions-and-beilinson-obstructions.md)
- [Arbitrary mixtures of syzygies over the symmetric trivial extension](notes/2026-09-12-025142-mixed-beilinson-syzygies-cannot-form-an-infinite-relative-family.md)

Dependencies: the Beilinson tilting and graded Happel equivalences;
the rigid-module open-orbit criterion; enough relative projectives
for covariantly finite extension-closed subcategories; Claim 37
for the mixed-syzygy application to both relative families.

### 29. A fixed Hom space detects relative projective finiteness

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field and
R⊆mod A a full additive summand-closed contravariantly finite
subcategory. If G,Q∈R ordinarily generate and cogenerate every
object of R, respectively, then R has finite representation type
if and only if rad_R is nilpotent, if and only if rad_R^∞(G,Q)=0.
For every functorially finite extension-closed C⊆mod A, its
Ext-projective subcategory P(C) satisfies these hypotheses for some
finite G,Q∈P(C). The opposite-algebra dual applies to Ext-injectives.

Evidence:

- [Relative projectives and a fixed infinite radical](notes/2026-09-11-215620-relative-projectives-and-a-fixed-infinite-radical.md)

Dependencies: ambient right almost split morphisms; enough relative
projectives for covariantly finite extension-closed subcategories,
with sources in Claim 28's evidence note.

### 30. Separable algebraic extension preserves relative finiteness

Status: proved/agent

Statement: Let K/k be an algebraic separable field extension, A a
finite-dimensional k-algebra, and C⊆mod A a full additive summand-closed
functorially finite extension-closed subcategory. Set A_K=K⊗_k A and
C_K=add{K⊗_k X : X∈C}. Then C_K is functorially finite and
extension-closed, P(C_K)=add(K⊗_k P(C)), and
I(C_K)=add(K⊗_k I(C)), where P and I denote relative Ext-projectives
and Ext-injectives. Each relative family has finite representation type
over K if and only if its original family does over k.

Evidence:

- [Separable extension and approximation transport](notes/2026-09-11-220120-field-extensions-and-beilinson-obstructions.md#separable-algebraic-extension-preserves-the-aus-036-hypotheses)

Dependencies: separability splitting, flat Hom and Ext base change,
and enough relative projectives and injectives for C, with the latter
source recalled in Claim 28's evidence note.

### 31. Finite relatively projective presentation functors and their Ext defect

Status: proved/agent

Statement: Let C be a full additive summand-closed covariantly finite
extension-closed subcategory of finite right modules over a
finite-dimensional algebra A over any field. Choose minimal left
C-approximations A→G and coker(A→G)→H, and set P=G⊕H and
Γ=End_A(P). Then P∈P(C), evaluation Hom_A(P,X)⊗_Γ P→X is an
isomorphism for X∈C, and F=Hom_A(P,−) is fully faithful and sends
conflations in C to short exact sequences. Its image is covariantly
finite and contains proj Γ; if C is also contravariantly finite,
the image is functorially finite. For X,Y∈C there is an exact sequence
0→Ext¹_A(X,Y)→Ext¹_Γ(FX,FY)→Hom_A(Tor¹_Γ(FX,P),Y)→Ext²_A(X,Y),
without an assertion of surjectivity at the last term. Vanishing of
the displayed Hom groups for all X,Y makes F(C) extension-closed
and the Ext¹ comparison an isomorphism. The dual construction for
contravariantly finite extension-closed C gives a finite relatively
injective J with Hom_A(−,J) fully faithful and exact. Neither finite
module is asserted to exhaust the corresponding relative objects.
Even under the full AUS-036 hypotheses the image need not be
extension-closed or preserve relative projectivity.

Evidence:

- [Relative projective construction, comparison sequence and limitation](notes/2026-09-11-222819-relative-projective-two-approximation-construction.md)
- [Approximation transport and the explicit extension defect](notes/2026-09-11-224553-hom-images-preserve-approximations-but-not-extensions.md)

Dependencies: the imported two-approximation lemma from
ce-ke-t-structures:6; enough relative projectives
and injectives; tensor–Hom adjunction and the long exact sequences
of Tor and Ext; Claim 32 for contravariant approximation transport.

### 32. Coherent functors preserve each approximation property

Status: proved/agent

Statement: Let F:mod A→mod B be k-linear for finite-dimensional algebras over any field. If its underlying vector space functor is finitely presented by covariant representables, then the full image of a contravariantly finite subcategory and its additive summand closure are contravariantly finite in mod B. The covariant assertion holds separately. This includes Hom_A(P,−) for any finite P with B=End_A(P).

Evidence: [Coherent functors and approximation transport](notes/2026-11-26-043300-uniform-approximations-for-quotients-and-parameter-families.md#adjunction-and-coherent-functors) · [The Hom case](notes/2026-09-11-224553-hom-images-preserve-approximations-but-not-extensions.md#hom-functors-preserve-both-approximation-properties)

Dependencies: abelianness of coherent functors on a finite module category, finite-module duality and the Yoneda lemma.

### 33. Symmetric reduction preserves the relative families

Status: proved/agent

Statement: Let B be finite-dimensional over any field k, let
S=T(B)=B⊕DB be its symmetric trivial extension, and write
ι:mod B→mod S for inflation, using right modules. If
Hom_B(X,B)=0, then Ext¹_B(X,Y)≅Ext¹_S(ιX,ιY) for every Y.
For any full additive summand-closed extension-closed functorially
finite C with Hom_B(C,B)=0, the category C̃=add(ιC∪proj S)
has the same hypotheses, and P(C̃)=add(ιP(C)∪proj S),
I(C̃)=add(ιI(C)∪proj S), with disjoint indecomposable unions.
Each relative count increases by the number of simples of B.
Inflation is fully faithful on stable Hom between inflated modules.
For every nonzero A of dimension d with s simple classes,
B=[[A,DA],[0,k]] and its quotient inflation of mod A satisfy
the vanishing condition and preserve all hypotheses and Ext¹.
Thus the full AUS-036 instance transports to symmetric T(B)
of dimension 4d+2 with each count increased by s+1. Over each
field the full question is equivalent to its restriction to
projective-containing subcategories over symmetric algebras.

Evidence:

- [Symmetric transport and stable realization](notes/2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md)

Dependencies: trivial-extension multiplication, finite tensor–Hom
duality, quotient adjunctions, Krull–Schmidt, and additivity of Ext¹.

### 34. Three-layer algebras retain the full relative-finiteness question

Status: proved/agent

Statement: For any nonzero finite-dimensional k-algebra A of
dimension d, let Γ(A)⊆M₃(A) consist of the upper triangular
matrices with scalar diagonal. Then Γ is connected and elementary,
has three simple modules, dimension 3+3d, radical cube zero and
global dimension at most two. The functor E(M)=M³ from finite
right A-modules to Γ-modules is exact and fully faithful, has
wide essential image and both adjoints on finite modules, and
preserves and reflects both approximation properties and extension
closure. For any C satisfying the AUS-036 hypotheses,
P(E(C))=E(P(C)) and I(E(C))=E(I(C)), up to isomorphism.
Thus AUS-036 over each field is equivalent to its restriction
to this three-simple class. If d>1, Hom_Γ(E(M),Γ)=0 for every M.
For d≥3, put T=P₁⊕P₂⊕I₀⊕I₁, with P_i=e_iΓ and I_i=D(Γe_i).
Then C⁺=add(E(C)∪{T}) has the same hypotheses and each relative
family is its corresponding E-image with add T adjoined. Each
count increases by four. C⁺ contains exactly two of the three
ordinary projectives and two of the three ordinary injectives.
For any n≥2, replacing A by M_n(A) before this construction
makes the minimal approximations of every module of length at
most n, by C⁺ and by both relative families, exactly its minimal
add T-approximations. This restriction retains the full question.
For each n, one such algebra of dimension 3+45n² has rigid
functorially finite categories with both counts r+4 for all r≥1
and identical approximation data through length n. Their rigid
infinite union first lacks a right approximation at a brick of
length n+1.
Independently, inflating E(C) to S=T(Γ) and adjoining proj S gives the equivalent
restriction to connected elementary symmetric algebras with three
simples and Loewy length four, and projective-containing
subcategories. This construction has dimension 6+6d and increases
each relative count by three; the case d≤1 is immediate.
One may additionally require representation dimension exactly
four: an explicit transfer for every input A has dimension
96+6d and still increases each relative count by exactly three.
One fixed 30-dimensional connected elementary symmetric algebra
with three simples and Loewy length four has rigid functorially
finite projective-containing subcategories with both relative
counts r+3 for every r≥1, over every field.

Evidence:

- [Three-layer reduction and the self-injective boundary](notes/2026-09-11-231611-three-layer-reduction-and-the-self-injective-boundary.md)
- [All but one ordinary projective and injective, with fixed simple approximations](notes/2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md)
- [Fixed approximations through any prescribed length and a next-length failure](notes/2026-09-12-084902-bounded-length-approximations-retain-the-full-question.md)
- [Symmetric three-simple reduction and finite-count boundary](notes/2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md)
- [Exact representation dimension four and the endomorphism-algebra reduction](notes/2026-09-12-023211-exact-dimension-four-and-the-pd-two-domdim-two-reduction.md)

Dependencies: the explicit triangular matrix construction and
restriction adjunctions; Claim 33 for symmetric transport;
Claim 28 for the Beilinson family; Claim 40 and the self-injective
Loewy bound for the exact representation-dimension refinement.

### 35. Countable approximation categories survive arbitrary field extension

Status: proved/agent

Statement: Let k be uncountable and algebraically closed, A a
finite-dimensional k-algebra, K/k any field extension, and R⊆mod A
a full additive summand-closed subcategory with at most countably
many indecomposable isomorphism classes. Set R_K=add{K⊗_k X:X∈R}.
Then scalar extension bijects the indecomposable isomorphism
classes, and preserves and reflects contravariant finiteness,
covariant finiteness and extension closure. For such a C satisfying
the AUS-036 hypotheses, P(C_K)=add(K⊗P(C)) and
I(C_K)=add(K⊗I(C)), with each relative count preserved exactly.
Every rigid subcategory is countable, so in particular P(C)_K
and I(C)_K are both functorially finite for
an arbitrary AUS-036 category C over k. This last assertion
does not require C to be countable or assert extension closure
of C_K. Without countability, extension closure of C_K can fail
even for C=mod A and K=k(t).

Evidence:

- [Countable approximation categories and geometric limits](notes/2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md#arbitrary-scalar-extension-of-countable-subcategories)
- [Both approximation properties of the relative families](notes/2026-09-12-002624-relative-families-are-functorially-finite.md)

Dependencies: constructible rank loci, countable avoidance over
uncountable fields, flat Hom and Ext base change, and the
tangent-space criterion for rigidity; Claim 37 for the application
to both relative families.

### 36. Geometric filtered limits of countable approximation categories split

Status: proved/agent

Statement: Let k be uncountable and algebraically closed, A a
finite-dimensional k-algebra, and R⊆mod A a full additive
summand-closed contravariantly finite subcategory having at most
countably many indecomposable isomorphism classes. For any field
extension K/k, if a finite-dimensional A_K-module N restricts
to lim R, then N≅K⊗_k Q for some Q∈R; its restriction is
decomposable when [K:k] is infinite and N≠0. More generally,
let E be a local k-algebra with central k such that E/rad E
is weakly locally finite: every finite subset generates a division
subring finite-dimensional over its center. If a left E, right A
bimodule N has finite E-length and
underlying A-module in lim R, then N∈Add Q for some finite
Q∈R. In particular lim R contains no generic whose residue
endomorphism division ring is locally PI; this includes division
rings finite-dimensional over their centers or finite on the left
over a commutative subfield containing k.
These exclusions apply to Def P(C)=lim P(C) and Def I(C)=lim I(C)
under the AUS-036 hypotheses. Claim 43 gives the two-sided result for all generics.

Evidence:

- [Finite modules over extension fields in a filtered-colimit closure](notes/2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md#finite-modules-over-extension-fields-in-a-filtered-colimit-closure)
- [Removing the generator hypothesis and applying definability](notes/2026-09-12-002624-relative-families-are-functorially-finite.md#a-strengthening-of-the-geometric-limit-obstruction)
- [Finite-length coefficients and centrally finite generic exclusion](notes/2026-09-12-045550-centrally-finite-generics-cannot-be-approximation-limits.md)
- [Finite matrix descent and locally PI residue generic exclusion](notes/2026-09-12-051929-locally-pi-residue-generics-cannot-be-approximation-limits.md)

Dependencies: Claim 35; finitely presented restricted representables,
minimal projective resolutions of functors, tensor adjunction,
and finite filtrations of coherent Ext functors;
Claim 37 for the application to the definable closures of both
relative families; Crawley-Boevey (1991), printed page 243,
for local endomorphism rings of indecomposable endofinite modules;
Deo–Bien–Hai, arXiv:1510.08711v2, source lines 66–83, for the
equivalence of weak local finiteness and local PI.

### 37. Relative projectives and injectives are functorially finite

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field k
and C⊆mod A a full additive summand-closed extension-closed
functorially finite subcategory. Both P(C) and I(C), defined using
ambient Ext¹, are functorially finite in mod A. Their filtered-colimit
closures in Mod A equal their definable closures. Over each field,
AUS-036 is therefore equivalent to the assertion that every full
additive summand-closed functorially finite rigid subcategory of a
finite-dimensional algebra's module category has finite type, where
rigid means Ext¹_A(R,R)=0. This is an equivalent-strength reduction,
not a finiteness theorem.

Evidence:

- [Almost split pairing, finite presentations and definability](notes/2026-09-12-002624-relative-families-are-functorially-finite.md)

Dependencies: Auslander–Smalø (1981), Theorems 2.3–2.4; enough
relative projectives and injectives as checked in Claim 28's
evidence note; finite-dimensional duality and Yoneda.

### 38. Infinite rigid approximation categories force nonsplit countable telescopes

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field,
and R⊆mod A a full additive summand-closed functorially finite
subcategory of infinite type. There is a sequence of radical maps
X_i→X_(i+1) in R whose colimit B is nonzero, countably generated,
not pure-projective, and has no nonzero finite-dimensional direct
summand. It admits a nonzero map to a finite Q∈R. With S=⊕X_i,
the pure telescope 0→S→S→B→0 does not split. If R is rigid,
then Ext¹_A(S,S)=0 and Ext¹_A(B,R)=0, while Ext¹_A(B,S)≠0.
For any functorially finite rigid R, finite type is equivalent to
Ext¹_A(lim R,Add R)=0, to Ext¹_A(lim R,lim R)=0, and to splitting
of every countable telescope in R. The category C=lim R is
extension-closed with inherited exact structure equal to purity,
has projectives Add R and injectives Prod R, and is Frobenius
exactly when R has finite type. Here Prod R consists of summands
of arbitrary products of R and equals the ambient pure-injective
objects in C. Over countable fields, or whenever A has right
pure global dimension at most one, finite type is also equivalent
to Ext¹_A(Prod R,Add R)=0. Under this additional hypothesis,
if R is infinite, some countable sequence X_i∈R gives a nonsplit pure sequence
0→⊕X_i→∏X_i→W→0 with W∈Prod R; its three terms are individually
rigid. In view of Claim 37 these statements apply to either
relative family in AUS-036. Claim 80 realizes the infinite case.

Evidence:

- [Compatible radical sequences and their nonsplit telescopes](notes/2026-09-12-005054-infinite-rigid-families-force-nonsplit-telescopes.md)
- [The exact limit category and the product criterion over countable fields](notes/2026-09-12-070920-products-detect-the-rigid-finiteness-gap-over-countable-fields.md)

Dependencies: Claim 29; left almost split morphisms obtained from
covariant approximations; finite presentation and the categorical
radical; Claim 37 for definability and the relative-family
application; Dimitrić, arXiv:0708.2569v1, Proposition 1 and
Lemma 2, for pure-injectivity of the reduced product at the
specified scope.

### 39. Fixed simple approximations do not control rigid relative families

Status: proved/agent

Statement: Over every field there is a 186-dimensional connected
elementary symmetric algebra Λ with three simples and Loewy
length four, and increasing full additive summand-closed rigid
functorially finite subcategories R_r⊆mod Λ, r≥1, containing
proj Λ, whose two relative indecomposable counts are r+6.
All R_r have the same minimal left and right approximation maps
of every simple. These maps remain minimal approximations by
the rigid extension-closed infinite union R_∞=⋃R_r. However,
a two-dimensional nonsplit extension of two simples has no right
R_∞-approximation, so R_∞ is not contravariantly finite.
For each of the three projective socle maps σ_i,
σ_i∈rad_(R_r)^(r+1) for every r, and σ_i∈rad_(R_∞)^∞.
Thus even fixed minimal simple approximations do not bound
relative counts or radical nilpotency for the finite R_r.

Evidence:

- [Fixed simple approximations and the two-dimensional failure target](notes/2026-09-12-014525-fixed-simple-approximations-do-not-control-rigid-families.md)

Dependencies: Claim 28's every-field Beilinson family;
Claims 33–34 for symmetric transport and the three-layer embedding.

### 40. Representation dimension at most three bounds rigid families

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field,
G a finite generator, Γ=End_A(G), and R⊆mod A a full additive
summand-closed rigid subcategory. If pd_Γ Hom_A(G,X)≤1 for
every X∈R, then R has at most |G| indecomposable isomorphism
classes, where |G| counts the distinct indecomposable summands
of G. If G is a generator-cogenerator with gl.dim Γ≤3, the
projective-dimension hypothesis holds for every finite A-module.
Thus AUS-036 holds for every A with repdim A≤3, and each
relative family has at most |G| indecomposable classes even
without functorial finiteness of C. Any counterexample to AUS-036
must have representation dimension at least four.

Evidence:

- [Generator Hom, tilting completion and the representation-dimension boundary](notes/2026-09-12-021219-representation-dimension-three-bounds-rigid-families.md)

Dependencies: tensor–Hom adjunction and dimension shifting;
Bongartz's universal-extension construction, reproved over every
field; Miyashita (1986), Theorem 1.19 and Corollary 1.

### 41. Global dimension four and twelve simples retain the full rigid question

Status: proved/agent

Statement: Over each field, AUS-036 is equivalent to finite type
of every full additive summand-closed functorially finite rigid
subcategory U⊆mod Λ for connected elementary finite-dimensional
Λ with twelve simples, gl.dim Λ=4 and domdim Λ≥2, when every
indecomposable X∈U has pd_Λ X=domdim_Λ X=2. It suffices to
consider Λ=End_S(⊕_(j=1)^4 S/(rad S)^j) for the symmetric
three-simple algebras of representation dimension four in
Claim 34's refined construction. Claim 80 consequently yields a counterexample in this class over ℂ.

Evidence:

- [The exact homological stratum and finite-deletion lemma](notes/2026-09-12-023211-exact-dimension-four-and-the-pd-two-domdim-two-reduction.md)

Dependencies: Claims 32, 34, 37 and 40; Iyama,
arXiv:math/0311281v1, Theorem 2.2.2 and Example 2.2.3(1);
ambient almost split morphisms and finite radical nilpotence.

### 42. Rigid perpendiculars give complete cotorsion triples

Status: proved/agent

Statement: Let S be a finite-dimensional symmetric algebra over any
field, with finite right modules, and let R be full, additive,
summand-closed, functorially finite and rigid, with proj S⊆R.
Put B=R^⊥¹ and I=add(Ω³R∪proj S). Then B is functorially
finite and extension-closed, P(B)=R, I(B)=I, and (R,B) and
(B,I) are complete cotorsion pairs defined using ambient Ext¹.
The two relative counts for B are equal, including infinite
cardinality. For every nonprojective indecomposable X∈R,
X,Ω³X∈B but ΩX,Ω²X∉B. In particular B is resolving,
coresolving, kernel-closed or cokernel-closed if and only if
R=proj S, in which case B=mod S.
The categories of finitely presented contravariant and covariant
functors on B are abelian of global dimension at most three,
equal to three if R has a nonprojective object. Their simple
functors of projective dimension three correspond exactly to
the nonprojective indecomposable classes of R and noninjective
indecomposable classes of I, respectively; these simples have
grade three. For nonprojective indecomposable X∈R, the third
minimal syzygy of s_X=Hom_S(−,X)|B/rad_B(−,X) in mod B
is Hom_S(−,Ω³_S X)|B. All restricted representables of finite
S-modules have projective dimension at most one. If repdim S≥4,
B has no finite additive generator.

Evidence:

- [Perpendicular construction and exact syzygy exclusions](notes/2026-09-12-032056-rigid-perpendiculars-and-the-two-missing-syzygies.md)
- [Functor dimensions and the degree-three simple functors](notes/2026-09-12-034540-perpendicular-functors-detect-relative-projectives-in-degree-three.md)
- [The minimal third syzygy and the limitation of third-Ext duality](notes/2026-09-12-040442-third-syzygies-and-a-nonsimple-third-ext-dual.md)

Dependencies: symmetric projective duality and stable syzygy;
finite approximation sequences and pullback/pushout constructions;
ambient almost split morphisms and dimension shifting in functor categories.

### 43. Defined Krull–Gabriel dimension forces countable approximation categories to be finite

Status: proved/agent

Statement: Let k be uncountable algebraically closed, A finite-dimensional and R⊆mod A countable, functorially finite and summand-closed. In Def R every module of finite endolength belongs to Add T for some finite T∈R. In particular Def R contains no generic, even for wild A. The category R has finite type exactly when the coherent functor category of Def R has defined Krull–Gabriel dimension. In particular defined dimension for A suffices. If R is infinite, some nonzero Serre quotient of that relative coherent category has no simple objects and no nontrivial subobject interval without an intermediate object. The theorem applies to every functorially finite rigid R.

Evidence: [Endofinite modules and the relative Krull–Gabriel criterion](notes/2026-11-26-044156-countable-approximation-categories-exclude-every-generic.md) · [The ambient theorem, including the independent Kronecker case](notes/2026-09-12-042202-defined-krull-gabriel-dimension-forces-relative-finiteness.md)

Dependencies: Claim 32 for coherent approximation transport; the original Kronecker case uses Claims 35–37, Geigle's tame hereditary theorem, Schlegel, arXiv:2507.22192v1, lemma geaan, and Crawley-Boevey (1991), p. 242. The relative proof uses the coherent functor and Serre quotient descriptions in Schlegel, Sections 1.2–1.5.

### 44. Rigidity and a commutative residue endomorphism field do not ensure a field realization

Status: proved/agent

Statement: Over every characteristic-zero field k there is a
20-dimensional elementary algebra A with three simples and
global dimension two, and an indecomposable infinite-dimensional
left A-module G of endolength six with Ext¹_A(G,G)=0.
Its endomorphism ring is local, has central square-zero radical
and residue field k(x,y), and satisfies [[u,v],w]=0. No extension
field K/k acts A-linearly on G with dim_K G finite. Replacing
A by A^op gives the right-module statement. When k is uncountable
and algebraically closed, G lies outside lim R for every countable
contravariantly finite R, and hence outside Def R for every
functorially finite rigid category of finite modules.

Evidence:

- [The deformation, twenty-dimensional algebra and generic module](notes/2026-09-12-043457-a-rigid-generic-without-a-commutative-field-realization.md)
- [Exclusion from approximation limits](notes/2026-09-12-045550-centrally-finite-generics-cannot-be-approximation-limits.md#generic-exclusion-and-the-preceding-example)

Dependencies: rational differentiation, Ore fractions and the
extension-closed quiver realization, proved in the evidence note;
Claim 36 for the closure exclusion.

### 45. Definable rigidity does not force locally PI generic endomorphisms

Status: proved/agent

Statement: Over every field k, the five-dimensional three-arrow
Kronecker algebra A has a generic right module G of endolength
two whose endomorphism ring is the free division ring on two
generators over k and is not locally PI. Its definable closure
Def G equals Add G, satisfies Ext¹_A(Def G,Def G)=0, and has
no nonzero finite-dimensional objects. No commutative extension
field K/k acts A-linearly on G with dim_K G finite. For every
full additive summand-closed rigid R⊆mod A, G lies outside
both lim R and Def R, without an approximation hypothesis.

Evidence:

- [The free division ring, rigid definable category and closure exclusion](notes/2026-09-12-053417-a-rigid-definable-category-with-a-non-pi-generic.md)

Dependencies: Cohn (2006), Corollary 2.5.2, Theorem 7.5.13
and Corollary 7.5.14, for the universal division-ring localization;
the full-module description in Krause–Šťovíček,
arXiv:0810.1401v2, lines 1100–1118; Claim 27 for finiteness
of rigid families over this algebra.

### 46. Socle deletion preserves relative finiteness

Status: proved/agent

Statement: Let A be a basic finite-dimensional algebra over any
field, P an indecomposable projective-injective right A-module,
and B=A/soc P. If AUS-036 holds for every admissible subcategory
over B, it holds for every such subcategory over A. For any full
additive summand-closed extension-closed functorially finite
C⊆mod A, deleting P gives a functorially finite extension-closed
C'⊆mod B, and every relative projective or injective of C other
than P remains of the same relative kind in C' over B. Each old
count is at most its new counterpart plus one. Deleting P from
a functorially finite rigid family likewise gives such a family
over B. Consequently a smallest-dimensional basic counterexample
to AUS-036 over a fixed field has no indecomposable
projective-injective modules.

Evidence:

- [Socle deletion, approximations and the Ext¹ injection](notes/2026-09-12-060239-socle-deletion-preserves-relative-finiteness.md)

Dependencies: the finite-deletion lemma in the evidence for
Claim 41; essential socles of indecomposable injectives;
full inflation and its injection on Ext¹.

### 47. Wide closure can destroy both approximation properties

Status: proved/agent

Statement: Over every field, there is a connected elementary
thirty-dimensional algebra Λ with six simples, radical cube zero
and global dimension two, and a twelve-dimensional rigid module T
with two nonisomorphic indecomposable summands, such that the
wide closure W of add T is neither covariantly nor contravariantly
finite in mod Λ. It has no left W-approximation of Λ and no right
W-approximation of DΛ. One summand of T loses both relative
projectivity and relative injectivity in W. More generally, if a
full additive C⊆mod A is covariantly or contravariantly finite,
then its objects have uniformly bounded internal Loewy length
inside every wide subcategory containing C, and only finitely
many simple composition factors in that wide subcategory occur.

Evidence:

- [The thirty-dimensional algebra and the internal Loewy-length obstruction](notes/2026-09-12-062925-wide-closure-of-a-rigid-finite-category-can-lose-approximations.md)

Dependencies: the quiver presentation, full exact embedding and
rigidity calculation proved in the evidence note; factorization
through left approximations of A and right approximations of DA.

### 48. Successive regular quotients cannot have full approximation realizations

Status: proved/agent

Statement: Over any field, a full additive covariantly finite
C⊆mod A for finite-dimensional A has an object G making
Hom_C(G,−) faithful; contravariant finiteness gives an object Q
making Hom_C(−,Q) faithful. Under either hypothesis the
categorical centre Z(C) is finite-dimensional, and a central
natural transformation nilpotent on each object is uniformly
nilpotent. For any unital k-algebra B and infinite strictly
descending chain of two-sided ideals T_m with B/T_m finite-dimensional,
R=add{B/T_m:m≥1}, using left regular quotients, has no object Q
making Hom_R(−,Q) faithful and admits no full contravariantly
finite realization over any finite-dimensional algebra. This
excludes the Buan–Iyama–Reiten–Scott infinite rigid cluster-tilting
families of successive preprojective quotients over algebraically
closed fields. More strongly, every full additive summand-closed
subcategory U of any such family with infinitely many
indecomposable isomorphism classes, for an infinite reduced
word containing every vertex infinitely often, has no finite
object detecting morphisms in either direction and
admits neither a full covariantly finite nor a full
contravariantly finite realization over a finite-dimensional
algebra. For the two-arrow Kronecker family this stronger
obstruction holds over every field, and Z(U) contains k[z].

Evidence:

- [Finite morphism detection, quotient endomorphisms and the preprojective application](notes/2026-09-12-063945-cofinal-quotient-families-have-no-finite-algebra-approximation-realization.md)
- [Both approximation directions for every infinite subfamily](notes/2026-09-12-064910-infinite-preprojective-subfamilies-have-no-full-approximation-realizations.md)

Dependencies: elementary approximation factorizations and
endomorphisms of regular quotients and finite-dimensional inverse
systems; Buan–Iyama–Reiten–Scott, arXiv:math/0701557v3,
proposition `2CY` and theorem `teoII2.7`; Etingof–Eu,
arXiv:math/0512287v1, theorem `nondyn`.

### 49. Local Hopf extension categories have only ordinary relative projectives

Status: proved/agent

Statement: Let H be a finite-dimensional Hopf algebra over any
field and C⊆mod H a nonzero full additive summand-closed
extension-closed two-sided tensor ideal of finite right modules.
Then C contains proj H, is closed under syzygies and cosyzygies,
and P(C)=I(C)=proj H, using ambient Ext¹. If C is either
contravariantly finite or covariantly finite, then C=proj H
or C=mod H. For local H every extension-closed C is automatically
a two-sided tensor ideal. Hence every nonzero such C over local
H has exactly one indecomposable relative projective and one
indecomposable relative injective, without any approximation
hypothesis; with either approximation property the only
possibilities, allowing the zero category, are 0, proj H and
mod H. In particular AUS-036 holds for all local Hopf algebras
over every field.

Evidence:

- [Tensor ideals, approximation splitting and the local-Hopf classification](notes/2026-09-12-072949-local-hopf-extension-categories-have-only-ordinary-relative-projectives.md)

Dependencies: finite-Hopf self-injectivity and tensor duality;
the free-module isomorphism, Wakamatsu argument and orthogonal
splitting proved in the evidence note.

### 50. Betti growth excludes the commutative rigid syzygy orbit

Status: proved/agent

Statement: For the thirty-dimensional algebra R and
thirty-one-dimensional module M of Böhmler–Marczinzik,
arXiv:2608.09701v1, Section 3, and every field extension F₂⊆K,
the module M_K is indecomposable and nonprojective and
Extⁿ_{R_K}(M_K,M_K)=0, for n≥1, exactly in degrees one and two.
Its minimal Betti numbers grow exponentially. The minimal
syzygies and cosyzygies ΩᵃM_K, a∈Z, are pairwise nonisomorphic
indecomposable rigid modules, but no two different members are
mutually Ext¹-orthogonal. Thus any relative projective family
or relative injective family in mod R_K contains at most one
of these orbit members, with no approximation hypothesis and
allowing arbitrary additional objects in the subcategory.

Evidence:

- [All-degree nonvanishing, absolute indecomposability and the orbit obstruction](notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md)

Dependencies: Böhmler–Marczinzik, arXiv:2608.09701v1, Section 3 and its identified
graded presentation and End dimension; the Betti and cross-Ext
inequalities and stable shift argument in the evidence note.

### 51. Quantum complete intersections have no nonprojective rigid modules

Status: proved/agent

Statement: Over any field k, let
A=k⟨x₁,…,x_c⟩/(x_i^{a_i}, x_i x_j−q_ij x_j x_i : i≠j),
where a_i≥2, q_ij∈k× and q_ij q_ji=1. Every finite A-module M
with Ext¹_A(M,M)=0 is projective. There is no root-of-unity
restriction on q_ij. For every full additive summand-closed
C⊆mod A, both ambient-Ext¹-relative families equal C∩proj A
and have at most one indecomposable class. For nonzero
extension-closed functorially finite C, both families are
proj A and each count is one. Thus AUS-036 holds for all
quantum complete intersections over every field, on either
module side.

Evidence:

- [The free-module and bimodule filtrations, rigidity and field descent](notes/2026-09-12-081134-quantum-complete-intersections-have-no-nonprojective-rigid-modules.md)

Dependencies: the explicit construction and connected-automorphism
argument in the evidence note; enough relative projectives for
the exact count in nonzero AUS-036 subcategories, as recalled
in the evidence for Claim 37.

### 52. Triangular matrices over DVR quotients have representation dimension at most three

Status: proved/agent

Statement: For every discrete valuation ring D with uniformizer π
and every n≥2, repdim T₂(D/(πⁿ))≤3. The finite generator-cogenerator
H_n defined in the evidence note has endomorphism ring of global
dimension at most three. Consequently, for every prime p and n≥4,
repdim T₂(Z/pⁿZ)=3, resolving AUS-012 at its full stated scope.

Evidence:

- [The graded construction and integral specialization proof](notes/2026-09-12-094436-triangular-matrices-over-prime-power-rings-have-representation-dimension-three.md)
- [Supplementary QPA checks over F₂](../../results/auslander-questions/triangular-dvr-generator.md)

Dependencies: Holm–Hu’s explicit generator over the socle quotient
of k[x,t]/(x²,tⁿ), with exact source locators in the note;
Auslander’s recorded lower bound for T₂(Z/pⁿZ), n≥4.

### 53. Arbitrarily many nonprojective modules starting no short chain can share composition factors

Status: proved/agent

Statement: For every field k and r≥2 there is a connected split basic
k-algebra A of dimension r²+4r and r pairwise nonisomorphic bricks M_i,
all nonprojective and noninjective of projective dimension one, with the
same square-free composition class of length r, such that no M_i starts
a short chain M_i→X→τM_i with X indecomposable and both maps nonzero.
For every i, the function X↦dim_k Hom_A(M_i,X) on indecomposables depends
only on [X]. Thus AUS-041 and AUS-042 remain false when both compared
modules are required to be nonprojective and noninjective.

Evidence:

- [The construction, all-field proof and source audit](notes/2026-09-12-100610-nonprojective-modules-outside-short-chain-starts-can-share-composition-factors.md)
- [QPA checks of the eight- and twelve-dimensional examples](../../results/auslander-questions/nonprojective-short-chain-counterexample.md)

Dependencies: none.

### 54. Indecomposable proper quotients need not admit minimal extensions by the translate

Status: proved/agent

Statement: Over every field k, the nine-dimensional hereditary path
algebra of 1→3←2, 3→4 has an indecomposable nonprojective module C
and an indecomposable proper quotient V such that Ext¹(V,τC) has
dimension two but contains no nonzero class that restricts to zero
on every proper submodule of V. Thus the original minimal-extension
question AUS-071 is false, already for a Dynkin D₄ algebra.

Evidence:

- [The explicit modules, all-field proof and source audit](notes/2026-09-12-104036-a-dynkin-counterexample-to-the-minimal-extension-question.md)
- [Supplementary QPA certificate over Q and F₂](../../results/auslander-questions/minimal-extension-counterexample.md)

Dependencies: none.

### 55. A proper Kronecker quotient can lose all nine local properties

Status: proved/agent

Statement: Over every algebraically closed field, the Kronecker algebra
has a proper quotient M→N of indecomposable nonprojective noninjective
modules with dimensions (2,3) and (2,2) such that M satisfies and N
fails each property: starting no short chain; being the middle of no
short chain; ordinary Hom(U,τU)=0; stable Hom(U,τU)=0; determination
by composition factors among indecomposables; End(U) a division ring;
determination among indecomposables by the minimal-presentation
g-vector; X↦dim Hom(U,X) on indecomposables depending only on [X];
and lying on no cycle of irreducible maps. Thus all nine original
inheritance assertions in AUS-072 are false, even for proper quotients.

Evidence:

- [The simultaneous counterexample and source audit](notes/2026-09-12-124439-kronecker-quotients-refute-composition-factor-inheritance.md)
- [Supplementary QPA checks](../../results/auslander-questions/support-inheritance-counterexample.md)

Dependencies: standard hereditary and Kronecker structure results
from Auslander–Reiten–Smalø, with exact locators in the proof note.

### 56. Real cyclic quotients realize the valued end-loop

Status: proved/agent

Statement: For every n≥1, the complete local real domain
R_n=ℝ[[x,y,z]]/(x²+y²−z^(2n+1)) has exactly n+1 indecomposable
finite reflexive modules, of ranks 1,2,…,2. Their valued AR graph
is a chain with first edge (2,1), all later edges (1,1), and a
single loop of valuation (1,1) at the opposite end. The endomorphism
residue division rings are respectively ℝ,ℂ,…,ℂ. This realizes
every length of the diagram in AUS-073.

Evidence:

- [Construction, complete almost split sequences and source audit](notes/2026-09-12-130621-real-cyclic-quotients-realize-the-valued-end-loop.md)

Dependencies: Auslander's complex quotient-singularity endomorphism
isomorphism; the proof note checks descent to ℝ and all subsequent
module and valuation assertions.

### 57. Traces of radical endomorphisms without a domain hypothesis

Status: proved/agent

Statement: Let (S,m) be a commutative noetherian local S₂-ring and M
be a finite S-module with depth M_p≥min(2,dim S_p) for every prime p,
free over S_p whenever ht p≤1. Put Γ=End_S(M). Its canonical trace
t:Γ→S, characterized by ordinary matrix trace at these primes,
satisfies t(rad Γ)⊆m. In fact h(rad Γ)⊆m for every S-linear
h:Γ→S. No reducedness, domain, characteristic, completeness or
dimension-two assumption is needed. Thus AUS-074 is affirmative.

Evidence:

- [Proof and exact source audit](notes/2026-09-12-132623-traces-of-radical-endomorphisms-without-a-domain-hypothesis.md)

Dependencies: none; the note proves the required trace pairing and
radical-polynomial lemma.

### 58. Auslander–Rim trace uniqueness and the Frobenius condition

Status: proved/agent

Statement: Put C=Ann_{S⊗_R S}(ker μ), where μ(a⊗b)=ab,
and α(f)(∑a_i⊗b_i)=∑f(a_i)b_i for f∈Hom_R(S,R).
For any nonzero commutative R and square-zero extension S=R⊕R^r,
r≥2, the solutions of α(f)=μ|_C are precisely Rε, where ε is
augmentation. Thus AUS-075 is false. For every nonzero finite-dimensional
commutative k-algebra S, the solution is unique if and only if
Hom_k(S,k)≅S as S-modules.

Evidence:

- [Explicit counterexample, general criterion and source audit](notes/2026-09-12-172754-nonunique-auslander-rim-traces-and-the-frobenius-criterion.md)

Dependencies: none; the note proves all assertions.

### 59. Semilocal rings with projective summands outside the radical

Status: proved/agent

Statement: For every field k and m≥1, put D=S⁻¹k[t], where
S={f : f(0)f(1)≠0}, and A=[[D,k^m],[0,k]], with D acting
on k^m by evaluation at zero. Then A is connected and semilocal,
finite over its noetherian center D, and every left ideal outside
rad A has a nonzero projective direct summand. A is not semiperfect
and has left global dimension exactly two. Thus AUS-076 is affirmative.

Evidence:

- [Construction, full proof and source audit](notes/2026-09-12-174725-semilocal-rings-with-projective-summands-outside-the-radical.md)

Dependencies: none beyond elementary PID and projective-module facts.

### 60. Relative-projective exhaustion and detection of simples

Status: proved/agent, with a literature input for the representation-finite case

Statement: Let A be finite-dimensional over an algebraically closed k and
Y be covariantly finite coresolving. Let T_i be its successive minimal
left-approximation terms starting from A. If the Ext-projectives of Y
form add T with T basic finite, put B=End_A(T), N=Hom_A(A,T), and let
S_Q be the simple top of Hom_A(Q,T). Then N is Wakamatsu tilting over
B and [T_i:Q]=dim_k Ext_B^i(N,S_Q) for i≥0. Thus id_B S_Q=d<∞
implies Q occurs by degree d. More generally, if the T_i have finite
basic sum U and U^perp is representation-finite, they exhaust the
Ext-projectives of Y. In particular AUS-035 holds for representation-finite A.

Evidence:

- [Reduction, proofs and source audit](notes/2026-09-12-180931-relative-projective-exhaustion-and-simple-detection.md)

Dependencies: Auslander–Reiten Proposition 4.9 and Enomoto Theorem A,
with exact statements, conventions and locators in the note.

### 61. A periodic projective resolution over the Green ring

Status: proved/agent

Statement: Let k be algebraically closed of characteristic p>0 and G
finite with Sylow p-subgroup of order p. Let R and S be the split and
ordinary Grothendieck rings of kG, P⊂R the ideal of projective classes,
and u=[k]+[Ω²k]−[E] for the almost split sequence ending in k. There
is an explicitly constructed rank-one projective R-module L and maps
j:L→R, v:R→L such that
…→R --v→L --j→R --v→L --j→R --u→R→S→0 is exact.
This resolution is two-periodic in positive degrees and is minimal
with all Betti numbers one after localization at each maximal ideal
containing uR+P. Thus AUS-077 is affirmative at the algebraically
closed field scope.

Evidence:

- [Construction, full proof and source audit](notes/2026-09-12-183107-a-periodic-projective-resolution-over-the-green-ring.md)

Dependencies: Auslander–Carlson Proposition 4.10 and Benson
Theorem 2.16.5 with its Cartan-image assertion, checked in the note.

### 62. A determinantal criterion for minimal extension classes

Status: proved/agent

Statement: For indecomposable finite left modules A,V over an Artin algebra Λ
with A noninjective, put B=Tr DA and H=Hom_Λ(B,V). If N is the span over
the Artin base of the nonsurjective maps in H, the classes in Ext¹(V,A)
vanishing on every proper submodule of V form D(H/N).
Over an algebraically closed field k choose a basis f₁,…,f_h of H.
Let I⊂k[x₁,…,x_h] be the ideal of maximal row-size minors of
Σx_i f_i, with I=0 if dim B<dim V. Under Auslander–Reiten
duality, the subspace of Ext¹(V,A) killed by restriction to every
proper submodule of V is (√I)₁⊂H*. Thus this linear part gives
an exact criterion for existence and dimension, effective over
fields with effective polynomial ideal operations. If V has
simple top, it is nonzero exactly when V is a quotient of B.
For injective A the space is zero.

Evidence:

- [Artin duality and finite rings](notes/2026-12-30-200629-field-scope-and-approximation-criteria-in-the-auslander-catalog.md#the-scope-of-the-test-for-aus-078)
- [Proof, top criteria and source audit](notes/2026-09-12-185521-a-determinantal-criterion-for-minimal-extension-classes.md)
- [Twelve exact boundary checks](../../results/auslander-questions/minimal-extension-determinants.md)

Dependencies: Auslander–Reiten duality and the Nullstellensatz;
exact duality source and conventions are checked in the proof note.

### 63. Oppermann lower bounds ascend from idempotent corners

Status: proved/agent

Statement: Let A be finite-dimensional over any field k and B=eAe a
nonsemisimple idempotent corner. Then Odim(B)≤Odim(A) and
repdim(A)≥Odim(B)+2, where Odim is polynomial-lattice Oppermann
dimension. The first inequality holds for every nonzero corner.
More generally, if a bounded
complex of relative injective B⊗R-lattices satisfies Oppermann's
Theorem 1(b) in degree d≥1, for a finitely generated commutative
k-domain R, then repdim(A)≥d+2. In particular the corner inequality
holds for B whenever this complex criterion gives its exact representation
dimension, or whenever repdim(B)=Odim(B)+2.

Evidence:

- [Proofs, sharp families and literature scope](notes/2026-10-05-234129-corners-preserve-oppermann-lower-bounds.md)
- [Polynomial extension and monotonicity of Odim](notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md#rational-families-and-corners)

Dependencies: Oppermann's Theorem 1(b) and Corollary 4.9, with exact
parameter-ring and witness hypotheses checked in the evidence note.

### 64. Torsionless-finiteness descends to idempotent corners

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field, e an
idempotent and B=eAe. If A has only finitely many isomorphism classes of
indecomposable torsionless modules, then so does B and
repdim(B)≤repdim(A). Here torsionless means embeddable in a finite
projective module. The zero corner may be omitted.

Evidence:

- [Descent proof and representation-finite boundary](notes/2026-10-05-234129-corners-preserve-oppermann-lower-bounds.md#3-torsionless-finiteness-descends)

Dependencies: Ringel's torsionless-finite representation-dimension bound
and Auslander's finite-type characterization, with locators in the note.

### 65. Finite Ext detectors force rigid finiteness

Status: proved/agent

Statement: Over any field, a covariantly finite rigid R⊆mod A has finite
type iff some finite list of coherent vanishing tests defines a class
B of finite modules with R⊆B⊆R^⊥¹. For B=W^⊥¹ one gets
R=add(J_A⊕J_W) from left R-approximations of A and W. For a constructible
finite-module class C, covariant finiteness bounds its indecomposable
Ext-projectives and contravariant finiteness bounds its indecomposable
Ext-injectives. When R contains the injectives, finite coherent
axiomatizability of its limit closure also gives a single Ext detector
on all modules.

Evidence:

- [Finite-module tests, approximation kernels and the dual statement](notes/2026-11-26-013113-finite-module-tests-and-approximation-kernels.md)
- [Finite-filtration proof, coherent axioms and remaining gap](notes/2026-10-12-180439-finite-ext-detectors-force-rigid-finiteness.md)

Dependencies: Claim 37's covariant-finiteness/definability mechanism.

### 66. Frobenius algebras with corners of larger representation dimension

Status: proved/literature

Statement: For every field k and L≥3, set
Σ=k[x₀,…,x_(2L−3)]/(x_i²) and
B_L=k⊕tΣ⊕⋯⊕t^(L−1)Σ⊂Σ[t]/(t^L). Let A_L have two diagonal
copies of B_L and two off-diagonal copies of DB_L, with their natural
bimodule actions and zero off-diagonal products. Then A_L is Frobenius,
B_L is its commutative local idempotent corner,
repdim A_L=L+1 and repdim B_L=2L−1. Their dimensions at L=3 are
132 and 33. Thus the projective and injective inequalities in AUS-010
are false over every field.

Evidence:

- Qiyue Tang, hexagon:2611.00137v2, pinned source and all four bounds in
  [the proof audit](notes/2026-11-08-095246-tang-corner-audit-and-consequences.md).

Dependencies: Tang's parameter lemma and explicit generator-cogenerator
resolutions, checked in the audit; not owner-checked or formally verified.

### 67. Unbounded gaps in the ordinary Oppermann lower bound

Status: proved/agent

Statement: For the algebras in Claim 66 over every field,
Odim(A_L)=Odim(B_L)=L−1, where Odim is polynomial-lattice Oppermann
dimension. Consequently repdim(B_L)−Odim(B_L)−2=L−2 is unbounded,
even among commutative local finite-dimensional algebras.

Evidence:

- [Polynomial families, finite-field descent and the upper bound](notes/2026-11-08-095246-tang-corner-audit-and-consequences.md#ordinary-oppermann-dimension-is-strictly-smaller).

Dependencies: Claims 63 and 66, and Tang's ordinary-Ext family in
source lines 374–522. Only the lattice assertion of Claim 63 is used.

### 68. Removing the last radical layer can lower representation dimension by two

Status: proved/agent

Statement: Over every field, B=B₃ of Claim 66 is commutative local,
dim B=33, and its radical J satisfies J³=0≠J². One has repdim B=5
and repdim(B/J²)=3. Thus the substantive AUS-005 inequality
repdim B≤max(3,1+repdim(B/J²)) is false.

Evidence:

- [Last-layer quotient and representation-infinite modules over every field](notes/2026-11-08-095246-tang-corner-audit-and-consequences.md#aus-005-a-genuine-last-radical-layer-counterexample).

Dependencies: Claim 66; the radical-square-zero bound in Ringel,
arXiv:1107.1861v1, Sections 4.2 and 5.5, and Auslander's finite-type criterion.

### 69. Representation dimension can exceed global dimension plus two

Status: proved/agent

Statement: For every field k and L≥3, let B_L be the commutative local
algebra of Claim 66, J=rad B_L, and
C_L=End_(B_L)(⊕_(i=1)^L B_L/J^i)^op. Then gldim C_L≤L and
repdim C_L≥2L−1. Thus AUS-006 is false for L≥4, and
repdim C_L−gldim C_L−2 is unbounded among finite-dimensional algebras
of finite global dimension.

Evidence:

- [Detector transfer, radical-quotient bound and explicit example over every field](notes/2026-11-08-111116-tang-adr-counterexamples-to-the-global-dimension-bound.md).
- Tang proves the same bounds over algebraically closed fields of characteristic two. [Part I audit](../fd-atlas-problem-resolution/notes/2026-12-04-235711-tang-eight-counterexamples.md#i-auslanders-inequality)

Dependencies: Tang's parameter lemma and corner family checked in Claim 66's
audit; Auslander's radical-quotient bound, also proved directly in the note.
Not independently audited or owner-checked.

### 70. Approximations exclude higher preprojective and preinjective families

Status: proved/agent

Statement: For an n-representation-tame algebra over an uncountable algebraically closed field, a countable contravariantly finite subcategory contains only finitely many higher preprojective indecomposables. Covariant finiteness gives the dual assertion for higher preinjectives. For the stronger result on both full families over all fields and all n≥2 see [fd-atlas-problem-resolution:112](../fd-atlas-problem-resolution/notes/2027-01-01-025245-higher-representation-tame-algebras-exclude-the-two-perpendicular-equalities.md).

Evidence: [Sparse-family obstruction and perfect-field Euler pairing](notes/2026-11-26-014330-approximation-obstructions-for-higher-preprojectives.md)

Dependencies: Herschend–Iyama–Oppermann's regular decomposition and approximation obstruction, and Minamoto's graded derived equivalence, as located in the note.

### 71. Rigid approximation categories over the plane Beilinson algebra have finite type

Status: proved/agent

Statement: Let B be the Beilinson algebra of the projective plane over any field. A full additive summand-closed rigid subcategory of finite right B-modules has finite type if a rational point module and its first two cosyzygies admit right approximations and that point module and its first two syzygies admit left approximations. AUS-036 holds also for any algebra becoming Morita equivalent to B over an algebraic closure.

Evidence: [Every-field proof by slope filtrations](notes/2026-11-26-023047-beilinson-finiteness-over-every-field.md) · [Point approximations and attaching classes](notes/2026-11-26-014829-rigid-approximation-categories-over-the-beilinson-algebra.md)

Dependencies: the Beilinson equivalence, Serre duality and the Harder–Narasimhan and Jordan–Hölder filtrations. Claims 37 and 73 give the relative-family and scalar-extension consequences.

### 72. Two approximations control rigid summands of extensions

Status: proved/agent

Statement: Over any field, let R be full, additive, summand-closed and rigid in mod A. Given a left R-approximation U→P and a right R-approximation Q→V, every member of R that is a summand of an extension of an object in add V by one in add U belongs to add(P⊕Q). Without approximations, the indecomposables of R that themselves are middle terms of such extensions number at most |U|+|V|, counting distinct indecomposable summands of each endpoint generator. For functorially finite R and each bounded complex T, only finitely many indecomposables of R belong to Rouquier's ⟨T⟩₂. Thus extension or derived dimension at most one suffices for AUS-036.

Evidence: [Approximation factorization, bounded shifts and the degree-two obstruction](notes/2026-11-26-021337-rigid-summands-of-two-step-extensions.md) · [Multiplicity bound for rigid middle terms](notes/2026-11-26-031955-finiteness-for-radical-square-pencils-over-every-field.md#rigid-middle-terms-of-extensions)

Dependencies: Claim 37 for the relative-family consequence. The factorization and the bounded-shift argument are direct.

### 73. Countable fields suffice to detect rigid counterexamples

Status: proved/agent

Statement: Fix a characteristic with prime field P. Any AUS-036 counterexample gives one over the algebraic closure of P(t₁,…,t_d) for some finite d, bounded by the transcendence degree of a field of definition of the original algebra. All algebraically closed fields of infinite transcendence degree over P give the same answer, including countable ones. For any algebraic field extension, scalar extension of an additive subcategory preserves and reflects each approximation property and preserves and reflects finite type; rigidity is preserved by flat base change.

Evidence: [Algebraic ascent, descent of rigid objects and transport of approximation maps](notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md)

Dependencies: Claim 37 for passage to the rigid formulation, the open-orbit calculation for rigid modules, and induction–restriction adjunction.

### 74. Two simple modules suffice for the rigid-subcategory question

Status: proved/agent

Statement: Over each field, existence of an infinite functorially finite rigid subcategory is equivalent to its existence over a connected elementary two-simple algebra with radical cube zero. It is also equivalent to existence over a connected elementary self-injective two-simple algebra of Loewy length four with transposition Nakayama permutation. In the latter case the subcategory can contain both projectives and one simple S₀, with every other indecomposable having radical layers S₀ᵐ, S₁ᵐ, S₀ᵐ from top to bottom for some m.

Evidence: [Two-vertex construction, first extensions and projective factorizations](notes/2026-11-26-024934-two-simple-algebras-retain-rigid-approximation-categories.md)

Dependencies: Claim 33 for reduction to symmetric inputs and Claim 37 for the equivalence to AUS-036.

### 75. Split local algebras with radical cube zero retain the full question

Status: proved/agent

Statement: For any nonzero d-dimensional algebra Λ over any field k there is a split local k-algebra B with radical layers of dimensions 1, 2d, d, a central element q in its radical square and an exact functor E:mod Λ→mod B. Its image consists of all X with (d+2)rank(q on X)=dim X. It preserves first extension groups, bijects indecomposable classes onto those in its image, and preserves and reflects each approximation property. Thus AUS-036 over k is equivalent to its restriction to these local algebras, with both relative counts preserved exactly.

Evidence: [Multiplication table, rank bound, equality case and extension comparison](notes/2026-11-26-030044-local-radical-cube-zero-reduction-for-rigid-finiteness.md)

Dependencies: Direct construction. Claim 37 identifies the rigid and relative formulations.

### 76. Three dimensions in the radical square retain the full question

Status: proved/agent

Statement: Over each field, AUS-036 is equivalent to its restriction to commutative split local algebras with J³=0, dim J²=3 and J a sum of two square-zero ideals, with both relative counts preserved. One fixed such algebra has an infinite rigid family and attains every positive finite count in rigid functorially finite subcategories. For split local A with J³=0, every pairwise rigid family has finite type if multiplication (J/J²)⊗(J/J²)→J² has image or kernel of dimension at most two. This includes dim J/J²≤2. For elementary A with J³=0 form Q with dim eᵢJ²eⱼ arrows i⁺→j⁻. If kQ has finite type then mod A has extension dimension at most one and every pairwise rigid family has finite type. Over fields of infinite transcendence degree, Dynkin and Euclidean components of Q suffice for AUS-036.

Evidence: [Commutative realization](notes/2026-11-26-033857-commutative-local-algebras-retain-rigid-approximation-categories.md) · [Maximum-rank realization](notes/2026-11-26-031335-three-dimensional-radical-square-retains-the-full-rigid-question.md) · [Socle quotients](notes/2026-11-26-031222-reading-the-socle-quotient-from-the-radical-square.md) · [Quadratic products](notes/2026-11-26-031955-finiteness-for-radical-square-pencils-over-every-field.md) · [Quadratic relations and syzygies](notes/2026-11-26-035143-quadratic-relations-bound-rigid-families.md)

Dependencies: Claims 28, 37, 43, 72 and 73 for the infinite rigid family, relative formulation, countable image categories, two-step extensions and field transport. Geigle's tame hereditary theorem is cited in the second note.

### 77. Quadratic relations determine rigid modules from their separated arrow maps

Status: proved/agent

Statement: For a finite-dimensional bound quiver algebra presented by relations of lengths one and two with no constant terms, rigid modules are determined by their separated arrow representations over every field. A pairwise rigid family has finite type if the separated quiver is componentwise Dynkin. Over fields of infinite transcendence degree, Dynkin and Euclidean components suffice for every functorially finite rigid family. Over every field the unrestricted question is equivalent to its restriction to chains of oriented squares with relations only among complete source-to-sink paths, global dimension at most two and separated quiver of finite type.

Evidence: [Linear gluing equations and the complete-path construction](notes/2026-11-26-042219-quadratic-relations-and-separated-arrow-representations.md)

Dependencies: Claims 37, 43 and 73 for relative families, finite type of the countable separated image and field transport.

### 78. Quotient modules and rational families admit uniform approximations

Status: proved/agent

Statement: For two-sided ideals I,J of A with IJ=0, a functorially finite rigid R has finite type exactly when both add{X/XI : X∈R} and add{ann_X J : X∈R} have finite type. Over ℂ this proves AUS-036 for every split local algebra with radical D satisfying D⁴=0 and dim D/D²≤2. In the commutative reduction of Claim 76 a counterexample over ℂ requires at least three radical generators modulo each square-zero ideal and hence dim D/D²≥6. Over an uncountable algebraically closed field every countable functorially finite subcategory has uniform approximations on both sides for every finite-dimensional specialization of any fixed rational one-parameter family, including all finite jets. For a tame algebra this gives uniform approximations at each bounded vector space dimension.

Evidence: [Adjunction, quotient modules and one-parameter families](notes/2026-11-26-043300-uniform-approximations-for-quotients-and-parameter-families.md)

Dependencies: Claims 32, 43, 72, 73 and 76 for coherent functors, countable images over the Kronecker algebra, rigid middle terms, field transport and the local reduction.

### 79. Tubular slopes give infinite rigid families with approximations at all external products

Status: proved/agent

Statement: Over ℂ a tubular canonical algebra has a countably infinite functorially finite subcategory whose indecomposables are all exceptional. The three-arrow Kronecker algebra also has a countably infinite functorially finite subcategory. For the tensor product of two tubular canonical algebras there is an infinite pairwise rigid family admitting left and right approximations at every shifted external product of bounded complexes, including all ordinary external modules. Its definable closure contains no generic module. Here the two irrational limiting slopes can be prescribed independently in the module range.

Evidence: [Exceptional bundles at an irrational slope and their external products](notes/2026-11-26-045856-tubular-approximations-at-an-irrational-slope.md)

Dependencies: tubular mutations, semistability and the domestic perpendicular to an exceptional simple, with sources in the note; Claims 32 and 43 for coherent images and exclusion of endofinites.

### 80. A functorially finite rigid subcategory can have infinite type

Status: proved/agent

Statement: Over ℂ and the algebraic numbers let A be the canonical algebra of type (2,2,2,2) with parameters 1,−1. The 256-dimensional algebra A⊗A admits a full additive summand-closed functorially finite subcategory R with infinitely many indecomposable types and Ext¹(R,R)=0. Every object is both relatively projective and relatively injective. Over every field such an R also exists over a commutative split local algebra with radical J satisfying J³=0 and dim J²=3, refuting both assertions of AUS-036.

Evidence: [Field scope and the commutative consequence](notes/2026-12-30-200629-field-scope-and-approximation-criteria-in-the-auslander-catalog.md#self-orthogonality-and-relative-counts) · [The algebra, exceptional products and simultaneous approximations for all finite modules](notes/2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md)

Dependencies: Claim 73 for the original tubular construction used in self-orthogonal-pathologies:115. The commutative consequence uses Claim 76 and the subsequent [extension to every field](../self-orthogonal-pathologies/notes/2026-12-05-013741-one-and-two-sided-rigid-approximations-over-arbitrary-fields.md). No independent audit or owner check.

### 81. Exact-subcategory universality, the degree-two Ext wall, and matrix thresholds for word-reversal commutative local algebras

Status: proved/agent

Statement: Over any field k, for the word-reversal commutative split local algebra C of Claim 76 (J³=0, dim_k J²=3, J=I_x+I_y with I_x²=I_y²=0; τ-tilting finite with brick(C)={k}, tors=wide=ice=ce=ke={0,mod C}, Findim(C)=0, and ARC(C) holding unconditionally) associated to Δ=M_l(Λ) (l≥3), multiplication by q∈J² gives an exact retraction Q:E(Mod Δ)→Mod Δ with cube-zero kernel ideal I of finite-module dimension (2r+1)(dim M)(dim N). The image W=E(mod Δ) is functorially finite and constructible in mod C with Def(W)=E(Mod Δ), E induces a Ziegler homeomorphism Zg(Δ)→Zg(Def W) preserving and reflecting endofiniteness (with e_C(E(M))≥2 for M≠0), and U↦add E(U) is a lattice isomorphism ext(mod Δ)→[0,W]⊆ext(mod C) preserving and reflecting one- and two-sided approximations, conflations, Ext-projectives/injectives and progenerators/cogenerators, intrinsic simples, Grothendieck monoids and groups, and (JHP). Consequently over each field k, AUS-037 (ENO-047), ENO-004, and the infinite-type counting converse (|simp|=|P|⇒JHP) reduce equivalently to such commutative split local algebras; over fields with an infinite-order unit (including ℚ, ℂ, and F₂(q,H₁,H₂)) such C can fail subcategory Proj=Inj (ENO-002) despite satisfying ARC(C) and FDC(C), and over every field such C admits finite-type functorially finite exact subcategories with non-cancellative Grothendieck monoid and infinitely many generic modules. Conversely, when b≥5 (automatic for l≥3), every nonzero M,N∈mod Δ and every degree k≥2 satisfy dim_k Ext^k_C(E(M),E(N))≥(b−4)(2m−3)^(k−2)(m−r)(dim M)(dim N)>0, so no nonzero object of W is 2-rigid or self-orthogonal. Finally, no algebra with a one- or two-dimensional geometric module admits a word-reversal discriminator, M₃(k) achieves the sharp threshold via the quadratic identity ts−s²−t²=0 with 3-cycle reverse st−s²−t², and M₄(R_fp) embeds Mod(R_fp) as a Ziegler-clopen constructible extension-closed subcategory of Mod C for any finitely presented two-generated k-algebra R_fp (yielding a nonempty constructible subcategory disjoint from mod C when R_fp=A₁(k) in characteristic zero).

Evidence: [Retraction, constructibility, cross-thread reductions, degree-two Ext growth, and M₂/M₃/Weyl theorems](notes/2026-11-26-091814-word-reversal-commutative-local-universality-and-degree-two-wall.md)

Dependencies: Claim 76 for the word-reversal algebra and first-extension isomorphism; Huneke–Şega–Vraciu Theorem 4.1(1) for ARC(C); [Negative-degree calculation and symmetric transfer over the original field](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md) and grothendieck-monoid-cancellation:23 for the cross-thread corollaries.

### 82. Both ends of almost split sequences in subcategories

Status: proved/literature

Statement: For an extension- and summand-closed functorially finite full subcategory C of mod A over an Artin algebra and an almost split sequence in C from X to Z, X is the unique indecomposable summand Y of the minimal right C-approximation of DTr Z with Ext¹_A(Z,Y)≠0. Dually Z is the unique summand Y of the minimal left approximation of TrD X with Ext¹_A(Y,X)≠0. Each direction only needs the corresponding one-sided finiteness.

Evidence: [Kleiner (1997), Theorem 2.3 and Corollaries 2.4, 2.8, 2.9](notes/2026-12-23-122416-kleiners-construction-of-relative-ar-translation.md)

Dependencies: none

### 83. Comparing partition lengths by two longest-path minima

Status: proved/agent

Statement: For a representation-finite Artin algebra choose a simple quotient p_X and a simple subobject i_X for each indecomposable X. On distinct vertices draw Y→X in the first graph if some Y→X survives composition with p_X, and in the second if some X→Y survives precomposition with i_X. Minimize the longest path length in vertices over acyclic choices in each graph. These two minima are the preprojective and preinjective layer counts respectively. Each is attained simultaneously at all endpoints, and computed by at most |ind A|² subset tests on the marked valued AR graph. Thus equality is characterized on that graph.

Evidence: [Height formulas and factor-Hom tests](notes/2026-12-23-122841-ext-semisimplicity-and-partition-lengths-on-the-ar-graph.md)

Dependencies: [op-invariance Claim 32](../op-invariance/CLAIMS.md#32-finite-valued-ar-graphs-determine-factor-hom-lengths-and-quotient-closures)

### 84. One fixed matrix size for finite triangular type

Status: proved/agent

Statement: For a representation-finite Artin algebra A, take E the endomorphism ring of a finite additive generator. For the explicit m,h of the proof, T₂(A) has finite type exactly when for every m by m matrix R over rad E every element of the radical of the solution algebra of bR = Ra has h-th power zero. This also tests finite type of E.

Evidence: [Matrix criterion](notes/2026-12-23-143231-finite-triangular-type-from-radical-matrices.md).

Dependencies: [BTII Claim 19](../brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md), and the morphism category equivalence proved in the note.

### 85. Two-sided Hom functors extend representation dimension

Status: proved/agent

Statement: On idempotent completions of skeletally small Hom-finite additive categories over a commutative Artin ring, minimize the uniform projective dimension bound for Hom(M,−) and Hom(−,M) over objects M for which both are fully faithful into modules over End M on the respective sides. Adding two and normalizing the radical-zero finite type case to one gives an extension of Auslander's representation dimension invariant under equivalences and opposites, at most two exactly in finite type. Allowing full summand-closed additive subcategories with finite support for each such pair of restricted representables, with the analogous normalization, agrees on module categories of Artin algebras, detects local boundedness and commutes with small direct sums. In the abelian case existence of an admissible subcategory is equivalent to being the finite-support module category of a locally bounded category.

Evidence: [Single object and reflexive realizations](notes/2026-12-23-143843-representation-dimension-without-an-exact-structure.md) and [many objects and the ring convention](notes/2026-12-23-143843-representation-dimension-with-many-objects.md).

Dependencies: none

### 86. The lengths of defects modulo finite support

Status: proved/agent

Statement: Let A be an order over complete regular local R, regular off the closed point. Suppose almost split relations span all lattice exact relations rationally. On indecomposable lattices, modulo functions of finite support, lengths of contravariant finitely presented functors vanishing on projectives are linear forms on the rational Grothendieck group modulo projectives. One such form bounds R-rank from below up to a positive factor. Thus the lattice type is finite if −1 is absent from the matrix of syzygy multiplicities on the nonprojective indecomposable first syzygies. All finite-length-valued finitely presented functors of either variance have length functions in one finite-dimensional space modulo finite support.

Evidence: [Double complex, length functions and applications](notes/2026-12-23-150101-almost-split-relations-and-the-lengths-of-coherent-functors.md).

Dependencies: Enomoto's syzygy theorem and Auslander–Reiten on orders, with locators there.

### 87. Separating infinitely many parameters by finite linear tests

Status: proved/agent

Statement: For a finite algebra B and finite central bimodule over a commutative Artin local ring, consider arrays with morphisms satisfying d(f)+fx−yf=0 for a fixed linear derivation d. If infinitely many size-one orbits meet an invariant open condition on residue coordinates, there are infinitely many sequences of triangular arrays with permitted diagonals, each detected by a finite column test on infinitely many of its indecomposable summands and on no summands of the others. Each test uses finite kernel, image and quotient operations. The conclusion persists under additive realizations of the arrays and tests as specified in the proof.

Evidence: [Geometric reduction after a finite-length reduction](notes/2026-12-23-150101-independent-dimension-functions-from-an-open-family-of-arrows.md).

Dependencies: none

### 88. Discreteness of lattices even after completed strict henselization

Status: proved/agent

Statement: Under the rational relation hypothesis and order hypotheses of Claim 86, only finitely many isomorphism classes of lattices have base rank below any prescribed bound. This holds both over R and over the completion of its strict henselization, in arbitrary characteristic and over arbitrary residue fields. The relation hypothesis is needed only over R.

Evidence: [Uniform congruence and the dimension-function obstruction](notes/2026-12-23-150101-almost-split-relations-force-discreteness-of-lattices.md), [simultaneous specialization](notes/2026-12-23-153057-specializing-a-pencil-on-every-truncation-at-once.md) and [descent of the obstruction](notes/2026-12-23-153057-finitely-many-lattices-in-each-rank-after-completed-strict-henselization.md).

Dependencies: 86–87

### 89. Classification of complete local rings of finite CM type in the ICM question

Status: proved/literature

Statement: For a singular complete commutative CM local k-algebra presented by power series over an algebraically closed residue field k, finite CM type is equivalent to a principal maximal ideal in dimension zero, reducedness and DR1–DR2 in dimension one, and normality and absence of an indecomposable MCM of rank seven in dimension two. In dimensions d≥3 the Gorenstein condition for finite type is an isolated hypersurface double point with ranks at most c=3·2^(d−1) in the radius-c ordinary AR ball about the free rank-one module. The non-Gorenstein list in these dimensions consists of the completed cubic scroll and the even subring of k[[x,y,z]], both three-dimensional. Regular rings always have finite type.

Evidence: [Source match, tests and checks](notes/2026-12-23-152221-the-icm-classification-of-finite-cohen-macaulay-type.md).

Dependencies: [Finite Cohen-Macaulay type in arbitrary characteristic, hexagon:2612.01446v1](https://hexagonmath.org/2612.01446v1), theorems labelled main and all-dims, no human author claimed. Standard inputs and locators in the note.

### 90. Non-Gorenstein isolated singularities with finitely many MCM modules at each rank

Status: proved/agent

Statement: A complete commutative non-Gorenstein CM local ring of dimension at least three, regular on the punctured spectrum and with algebraically closed residue field, has finite CM type if it has only finitely many indecomposable MCM modules at each rank. This includes mixed characteristic.

Evidence: [Bounded simultaneous tests and regular sections](notes/2026-12-23-152221-finiteness-by-rank-in-the-non-gorenstein-classification.md).

Dependencies: Necessity and sufficiency arguments of [hexagon:2612.01446v1](https://hexagonmath.org/2612.01446v1), as detailed in the note.

### 91. Finite lattice type in dimensions at most two

Status: proved/agent

Statement: In the setting of Claim 86 the rational span hypothesis implies finite lattice type in base dimension at most two, with no splitness, commutativity or field condition. In every positive dimension there is a function additive on exact sequences, of finite support on indecomposables, equal to R-rank on projectives and with zero alternating sum on every finite complex of lattices split exact off the closed point.

Evidence: [Length calculation, translation, projective meshes and increasing paths](notes/2026-12-23-152221-almost-split-relations-over-orders-of-dimension-one-and-two.md).

Dependencies: 86, 88

### 92. The lattice converse for commutative orders with perfect residue field

Status: proved/agent

Statement: Let R be complete regular local with perfect residue field and A a commutative R-order regular off the closed point. If rationally the lattice exact relations are spanned by almost split relations, A has finite lattice type. This includes mixed characteristic.

Evidence: [Descent and application](notes/2026-12-23-153057-finitely-many-lattices-in-each-rank-after-completed-strict-henselization.md#4-consequence-for-commutative-orders).

Dependencies: 88, 90–91

### 93. Strong preprojectivity from paths on module tops

Status: proved/agent

Statement: For an Artin algebra, the intersection of all finite
preprojective layer traces in an indecomposable M equals the stable
sum of the images of length-d paths into M from chosen components
of minimal right almost split maps, as d increases. All partition
preprojectives are strong iff at each vertex reachable from a
projective by irreducibles all sufficiently long incoming paths
act by zero on tops. At fixed algebra dimension over an algebraically
closed field this is a countable intersection of countable unions
of explicit constructible tests, invariant under algebraically
closed field extension.

Evidence: [Radical powers, directed paths and bounded field tests](notes/2026-12-31-220811-classifying-strong-preprojectivity-by-paths-acting-on-tops.md)

Dependencies: Auslander–Smalø, Theorem 10.8, as cited there.

### 94. A canonical ideal detects minimal Wedderburn projectives

Status: proved/agent

Statement: For any ring Γ let J be the intersection of the
annihilators of simple left modules S with Hom(S,Γ) = Ext¹(S,Γ) = 0.
Let U be generated by the entries of all finite idempotent matrices
over J. A minimal Wedderburn projective exists iff U is finitely
generated as a two-sided ideal and right multiplication identifies
Γ with Hom_Γ(U,Γ). The solution then has trace ideal U. In semiperfect
rings U is generated by the primitive idempotents for the remaining
simples. In commutative Noetherian rings the test is depth at most
one at all maximal ideals.

Evidence: [Construction, proof and specialization](notes/2026-12-31-220811-a-canonical-ideal-test-for-minimal-wedderburn-projectives.md)

Dependencies: none

### 95. Closed and generic fibers of a minimal Wedderburn projective

Status: proved/agent

Statement: A nonzero finite algebra Γ over a complete commutative
Noetherian local ring has no minimal Wedderburn projective if its
base depth is at least two. In base dimension and depth one, take
a regular parameter x and the sum e of primitive lifts for the
simple types in the left socle of Γ/xΓ. A minimal Wedderburn
projective exists iff e acts nontrivially on each simple left
C = Γ[1/x] module S with Hom_C(S,C) or Ext¹_C(S,C) nonzero. This
holds for every order over a complete discrete valuation ring
with semisimple generic fiber.

Evidence: [Regular elements and the two-fiber test](notes/2026-12-31-220811-minimal-wedderburn-projectives-in-orders-over-a-complete-local-base.md)

Dependencies: Claim 94.

### 96. Tor rigidity over regular local rings

Status: proved/literature

Statement: All finite modules over a commutative regular local
ring are Tor-rigid, including in ramified mixed characteristic.

Evidence: [Lichtenbaum, Corollary 1 and scope](notes/2026-12-31-222002-lichtenbaum-on-regular-local-tor-rigidity.md)

Dependencies: none.

### 97. Tor rigidity via first extensions

Status: proved/agent

Statement: Over a commutative Noetherian local ring R a finite module
M is Tor-rigid iff every finite indecomposable V with Ext¹(V,R⊕M)=0
has every map V→M factoring through a finite free module. For square-zero
maximal ideal the list consists of free modules and modules with a
residue field summand.

Evidence: [Perpendicular criterion and square-zero classification](notes/2026-12-31-222002-tor-rigidity-via-first-extensions-and-stable-hom.md)

Dependencies: none.

### 98. Diagonal detection and change of field for Oppermann lattices

Status: proved/agent

Statement: For a polynomial lattice in d parameters, the locus where
finite-length modules detect degree d is closed. The lattice condition
is a finite diagonal module test, equivalent to detection everywhere
over every field extension with uniformly bounded rectangular
thickenings. The simple-only test in Ringel §6.1 fails for a fixed
lattice even in characteristic zero. In positive characteristic
restriction to sufficiently high Frobenius powers gives simple
detection everywhere. Allowing general parameter domains of dimension d
in degree d gives the same invariant. Odim is unchanged under separable
field extension and can increase arbitrarily under finite purely
inseparable extensions even for split basic directed algebras.

Evidence: [The diagonal class, thickening test and examples](notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md)
(Codex /root, no independent audit or owner check).

Dependencies: 63 and corner-global-dimension:39 for the inseparable examples.
