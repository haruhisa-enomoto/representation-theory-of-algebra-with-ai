# Durable claims: Extension- and summand-closed subcategories

### 1. Finite AR meshes determine extension-closed supports

Status: proved/agent

Statement: Let A be a representation-finite Artin algebra and K a subset of
its indecomposable vertices. Then add K is extension-closed if and only if
there are rational weights w_T with w_T=0 for T∈K and w_T≥1 for every
T∉K, satisfying w_X+w_(τX)≥Σ_T[E_X:T]w_T for every nonprojective X, where
0→τX→E_X→X→0 is the ambient almost split sequence. Consequently the
ordinary marked valued AR translation graph determines all extension- and
summand-closed supports, their inclusion poset and the closure of every
support. No standardness or field restriction is required.
The signed circuits of [B_np|-I], where B_np has columns
e_X+e_(τX)−[E_X], give a finite implication presentation using the circuit
orientations with nonnegative mesh coefficients. These rules compute closure
in one pass and recover all minimal forcing premises; integer determinants
suffice to construct them.

Evidence:

- [Proof and source audit](../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md)
- [Exact QPA verification](../../results/enomoto-questions/eno011-extension-check.md)
- [Signed-circuit construction and completeness proof](../enomoto-questions/notes/2026-09-15-211213-finite-ar-signed-circuit-classification.md)
- [Finite circuit implementation verification](../../results/enomoto-questions/finite-ar-circuit-implications.md)
- [Hammock interpretation and approximation-ladder test for generating supports](../enomoto-questions/notes/2026-09-15-212603-tau-ladders-hammocks-and-extension-closure.md)
- [Integer mesh elimination for recognition and closure](../enomoto-questions/notes/2026-09-15-214116-integer-mesh-elimination-for-extension-closure.md)

Dependencies: op-invariance:32, normalized Hom and mesh conventions;
Smalø's Artin Hom-order theorem and the algebraic degeneration lemma,
with complete arguments and source locators in the evidence.

### 2. AR mesh weights detect extension closure in finite embedded extriangulated categories

Status: proved/agent

Statement: Let C be a full extension-closed summand-closed subcategory of a
Hom-finite k-linear Krull–Schmidt triangulated category, over any field k,
with finitely many indecomposables in C. For a support K, add K is
extension-closed iff there are rational weights w_U=0 on K and w_U≥1 off K
satisfying w_A+w_C≥w_B for every AR conflation A→B→C, with weights extended
additively to objects. Hence the extriangulated AR graph determines these
supports and their closure poset. If the underlying C is a τ-category,
its valued τ-quiver together with its extriangulated projective marks
suffices; the τ-quiver alone need not determine extension closure.

Evidence:

- [Proof, source audit and structure distinction](../enomoto-questions/notes/2026-09-14-091124-finite-tau-approximations-and-extriangulated-mesh-closure.md)
- [Finite implication formulation and type-A topology interpretation](../enomoto-questions/notes/2026-09-15-210144-extension-closure-implications-and-type-a-topologies.md)

Dependencies: Iyama–Yoshino's triangulated Wakamatsu lemma; Zhu–Zhuang's AR
existence and relation reduction; exact hypotheses and positive reduction
argument in the evidence.

### 3. Double Hom orthogonals compute finite triangulated extension closure

Status: proved/agent

Statement: Let T be a Hom-finite k-linear Krull–Schmidt triangulated category
with finitely many indecomposable isomorphism classes and AR triangles, over
an algebraically closed field k. For any support S, the smallest full additive
extension- and summand-closed subcategory containing S is ^⊥₀(S^⊥₀), where
S^⊥₀={Y:Hom(S,Y)=0} and ^⊥₀U={X:Hom(X,U)=0}. Thus these subcategories
are exactly the fixed points of this double-orthogonal operation. The AR
translation graph, retaining arrow multiplicities and the actual AR
translation, determines this closure operation and its fixed-point inclusion
poset. No standardness or shift-closure assumption is required.

Evidence:

- [Proof and source audit](../enomoto-questions/notes/2026-09-14-085617-finite-triangulated-approximation-and-extension-closure.md)

Dependencies: Iyama's finite τ-category quotient and ladder theorems;
Iyama–Yoshino's triangulated Wakamatsu lemma; exact source locators in the
evidence.

### 4. Binary implications classify extension-closed module supports

Status: proved/agent

Statement: For any Artin algebra A, a full additive summand-closed subcategory
of finite modules is extension-closed iff it contains every middle term of
a short exact sequence whose two end terms are indecomposable objects of
the subcategory, allowing isomorphic end terms. If A is representation-finite
with n indecomposables, a complete implication basis has at most n(n+1)/2
grouped rules, each with at most two premises. Explicitly, let H be the
normalized incoming Hom matrix and P its projective rows. For each unordered
pair U,V, take the rule {U,V}→⋃ supp(m), where m ranges over all nonnegative
integer vectors with Hm≤h_U+h_V and equality on P. This is a finite set of
vectors and is computable from the marked valued AR graph. The subsets
satisfying these rules are exactly the extension-closed supports; iterative
application computes closure. No standardness or field restriction is
required. The basis need not be irredundant; the size of all minimal forcing
premises and the construction time are not bounded by this statement.

Evidence:

- [Binary detection proof and Hom-hammock construction](notes/2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md)
- [Finite construction and closure verification](../../results/extension-closed-subcategories/binary-hammock-implications.md)

Dependencies: op-invariance:32 for normalized Hom ladders; the Artin
Hom-order and degeneration-openness arguments audited in the evidence of
claim 1. Binary detection itself has the elementary proof in the linked note.

### 5. Mesh composition gives an exact extension-middle-term algorithm

Status: proved/agent

Statement: Fix a finite field k or an algebraically closed field of specified
characteristic. Let A be representation-finite and split over k, with mod A
equivalent, respecting vertices, to the additive hull of the ordinary split
mesh category of its marked AR quiver Γ. Then Γ and k give a finite algorithm
listing precisely the isomorphism classes E in 0→U→E→V→0 for prescribed
indecomposable U,V. The algorithm uses mesh composition and simultaneous
Hom-rank feasibility, without an input presentation of A or separating weights.
No integer-only ladder recursion or nonstandard extension is asserted.

Evidence:

- [Construction and correctness proof](notes/2026-09-15-224705-actual-extension-middle-terms-from-ar-data.md)

Dependencies: finite module Hom-mesh inversion; elementary exactness of Hom
and polynomial rank feasibility, with details in the evidence.

### 6. Exact middle terms can depend on the field with the AR graph fixed

Status: proved/agent

Statement: The marked valued AR translation graph alone, without a fixed
field, does not determine all actual extension middle terms, even for split
Dynkin D₄ module categories and indecomposable end terms and middle term.
There are matching vertices U,V,E over F₂ and F₄ for which 0→U→E→V→0
exists exactly over F₄. This also disproves equality of the Hom-hammock
candidate table with the actual middle-term table in full Artin scope, while
leaving the closure implication theorem unchanged. No counterexample over a
fixed algebraically closed field is asserted.

Evidence:

- [Explicit D₄ proof and Bongartz source locator](notes/2026-09-15-224705-actual-extension-middle-terms-from-ar-data.md)

Dependencies: split Dynkin classification; elementary subspace argument in
the evidence. The example specializes Bongartz's finite-field warning.

### 7. Approximation defects give exact AR-only extension reconstruction

Status: proved/agent

Statement: Let A be a representation-finite Artin algebra and U,V
indecomposable. For E≇U⊕V put δ=h_U+h_V−h_E using normalized incoming
Hom lengths. Suppose δ≥0, δ(P)=0 at projectives, and δ vanishes on every
summand of E. Set C=add(ind A\supp δ). Then 0→U→E→V→0 exists iff the
minimal right C-approximation of V has source E and kernel U. Both objects
are determined by the marked valued AR graph. The dual criterion uses the
outgoing defect and a minimal left approximation. Enumerating such additive
supports generates precisely the nonsplit extensions satisfying at least one
of these defect-vanishing conditions. No standardness or field restriction
is imposed. This family can miss actual middle terms even in Dynkin D₄
over ℂ, for both the right and left constructions simultaneously.

Evidence:

- [Proof and quotient-hammock interpretation](notes/2026-09-16-080548-ar-realization-by-approximations-and-rigid-endpoints.md)
- [Standard/nonstandard D₂ finite verification](../../results/extension-closed-subcategories/ar-extension-realization.md)
- [Elementary D₄ obstruction to both approximation constructions](notes/2026-09-16-081502-extensions-missed-by-all-approximation-supports.md)

Dependencies: finite Artin approximation reconstruction in the Enomoto
thread, with exact source links in the evidence; elementary Hom exactness
and minimality.

### 8. Rigid end terms admit a complete Hom-hammock realization criterion

Status: proved/agent

Statement: Let A be any representation-finite finite-dimensional algebra
over an algebraically closed field, and let U,V be rigid indecomposables.
For E with [E]=[U]+[V] in ordinary K₀, an exact sequence 0→U→E→V→0
exists iff h_E≤h_U+h_V and h_E(U)=h_U(U)+h_V(U), where h_X(T)=dim Hom(T,X).
Consequently the marked AR graph gives a finite exact middle-term enumeration
for these prescribed end terms, without standardness or rigidity assumptions
on other indecomposables. Rigidity and all Hom values are AR-computable.

Evidence:

- [Proof, source audit and broader sufficient criterion](notes/2026-09-16-080548-ar-realization-by-approximations-and-rigid-endpoints.md)

Dependencies: Zwara's finite-type Hom-order theorem; Bongartz's Lemma 4.4;
rigidity implies open orbit; quotient τ-ladders and AR duality. Exact scopes
and locators are given in the evidence.

### 9. AR quotient flats determine defect supports and their class counts

Status: proved/agent

Statement: Let A be a representation-finite finite-dimensional k-algebra
with End(T)/rad End(T)=k for every indecomposable T, and fix finite modules
U,V. Put C=τ⁻U, extended additively and zero on injective summands,
Q_Z=(mod A)/[add(Z∪proj A)], d_Z=dim Q_Z(C,V), and
cl(Z)={T:d_(Z∪{T})=d_Z}. These AR-computable numbers define the flat
lattice of the factorization subspace arrangement in underline Hom(C,V).
Over infinite k, its flats are exactly the zero sets of the defects
δ_ξ(T)=dim Hom(T,U)+dim Hom(T,V)−dim Hom(T,E_ξ).
Over F_q, the number of extension classes with zero set Z is p_Z(q),
where p_Z(t)=t^(d_Z)−Σ_(Y flat,Y⊋Z)p_Y(t); thus positivity detects
exactly the realized flats. No standardness assumption is required.
For any realized flat, if a complete necessary candidate set has a single
middle term with that zero set, it is realized. In particular, if
min{dim Q_Z(T,V),dim Q_Z(C,T)}≤1 for all T∉Z, that middle is uniquely
given by [U]+[V]−H⁻¹1_(I\Z), where brackets denote indecomposable
multiplicity vectors. These criteria yield complete AR-only
enumeration whenever every realized flat is decided; no general uniqueness
of middle terms within a flat is asserted.

Evidence:

- [Support, counting and reconstruction proofs](notes/2026-09-16-083757-defect-support-flats-from-ar-quotients.md)
- [Complete D₂ verification and E₇ ambiguity witness](../../results/extension-closed-subcategories/ar-defect-flats.md)
- [Explicit additive-endpoint formulation](notes/2026-09-16-093138-completion-flats-detect-saturated-defect-ranks.md)

Dependencies: AR duality and quotient τ-ladders, with exact source locators
in the evidence; elementary subspace-arrangement closure and Möbius inversion.

### 10. Completion flats detect saturated extension-defect ranks

Status: proved/agent

Statement: Under claim 9's hypotheses, let δ=h_U+h_V−h_E for a
prospective exact sequence 0→U→E→V→0. Write I(U),ΣU for an injective
envelope and its cokernel, and P(V),ΩV for a projective cover and its
kernel. If the sequence exists, so do 0→E→V⊕I(U)→ΣU→0 and
0→ΩV→U⊕P(V)→E→0. Their defects are respectively
dim Ext¹(−,U)−δ and dim underline Hom(−,V)−δ. Each must have a flat
zero set for its new endpoints; all these tests are AR-computable without
standardness or self-injectivity. Discarding failures from a complete
necessary candidate set preserves every genuine middle. A unique survivor
over a realized original flat is therefore certified. General sufficiency
of the completion tests is not asserted.

Evidence:

- [Completion proof and explicit obstruction](notes/2026-09-16-093138-completion-flats-detect-saturated-defect-ranks.md)
- [D₃ computation and verification](../../results/extension-closed-subcategories/ar-completion-flats.md)

Dependencies: claim 9; finite Artin approximation reconstruction for
projective covers and injective envelopes, cited in claim 7's evidence.

### 11. AR pullback lowers the defect and has numerical lifting criteria

Status: proved/agent

Statement: Let A be representation-finite over an algebraically closed
field, U a finite module, V a nonprojective indecomposable, and
0→τV --i→ B --b→ V→0 its AR sequence. A nonsplit middle E for (U,V)
pulls back to middle E⊕τV for (U,B), with defect δ′=δ−e_V. Conversely
E is a nonsplit middle iff a class with middle E⊕τV lies in
im b*=ker i*. The kernel of b*:Ext¹(V,U)→Ext¹(B,U) has dimension
[U:τV]. Thus, if either dim Ext¹(B,U)=dim Ext¹(V,U)−[U:τV] or
δ′(τV)=0, existence of the descended middle is sufficient. These
conditions are AR-computable without standardness. Every actual sequence
admits a finite descent by AR pullbacks and split-identity cancellations;
the converse for an arbitrary formal descent path is not asserted.

Evidence:

- [Descent proof, lifting criteria and precise remaining obstruction](notes/2026-09-16-095741-ar-descent-and-the-extension-lifting-obstruction.md)
- [Reduction of the lifting obstruction to irreducible components](notes/2026-09-16-151522-irreducible-components-of-the-ar-lifting-obstruction.md)

Dependencies: AR axioms and Hom/Ext exactness; AR Hom and Ext calculation
as sourced in claim 7's evidence. Claim 9 supplies optional flat tests
for the descended triples.

### 12. AR data determine CE supports and their downward cover enumeration

Status: proved/agent

Statement: For a finite module M over a finite-dimensional algebra,
its additive summand-closed cokernel closure is
c(M)=Fac_(tors M) M, with tors M={}⊥₀(M^⊥₀). Now assume A is
representation-finite over any field. For a support C put
p(C)={X∈C:Ext¹_A(X,C)=0}. Then C is CE iff C=c(p(C)), and
c and p give inverse bijections between supports R=p(c(R)) and
CE supports. All these operators are computable from valued AR
data without standardness or the general extension-closure test.
For any torsion class E and V∈E, X∈Fac_E V iff its minimal right
add V-approximation is epic and its kernel belongs to E. This also
turns ce-ke-t-structures:49 into exhaustive downward AR-only Hasse
enumeration. Independently, C is cokernel-closed iff Hom_A(C,K_X)=0
for every minimal right C-approximation kernel K_X. Thus the CE
lattice and closure operator are AR-determined. No efficiency or
implementation claim is made.

Evidence:

- [Recognition proof and explicit cover algorithm](notes/2026-09-16-152203-ce-recognition-and-cover-enumeration-from-ar-data.md)
- [Cokernel closure formula and Ext-projective fixed-point classification](notes/2026-09-16-153852-cokernel-closure-and-ext-projective-fixed-points.md)
- [Generator-only mutation test and exhaustive traversal from projectives](notes/2026-09-16-171244-ce-mutation-on-full-generators-from-ar-data.md)

Dependencies: op-invariance:32–33; ce-ke-t-structures:7,49,72.

### 13. Arrow and overlap closure recognize finite string extension closure

Status: proved/agent

Statement: Let A=kQ/I be a representation-finite string algebra over any
field, including any representation-finite gentle algebra.
For a set S of strings modulo inversion, add{M(s):s∈S} is extension-closed
if and only if S contains the middle string of every arrow extension and
both middle strings of every admissible overlap extension between its
members, considering both directions, all occurrences and repeated
endpoints, and testing all middle words against the original relations.
Iteration computes categorical extension-and-summand closure. The same
equivalence holds for a support of string modules in an arbitrary gentle
algebra if dim Ext¹(U,V)≤1 for every ordered pair of selected indecomposables.
Arrow concatenation alone is insufficient even in linearly oriented A₃.
The strings-only criterion fails for representation-finite non-string
special biserial algebras, where additional projective-injective middle
terms can be required.

Evidence:

- [Full-scope covering-free proof by graph-map lifting tests](notes/2026-10-15-183519-covering-free-local-closure-by-lifting-tests.md)
- [Earlier finite-cover proof and special biserial counterexample](notes/2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md)
- [One-dimensional-Ext case, arrow-only counterexample, and source checks](notes/2026-10-02-214228-string-closure-local-moves-and-two-summand-test.md)

Dependencies: claim 1's finite Hom/mesh and algebraic Hom-order ingredients;
direct string classification and AR formulas. Claim 4 and the gentle
arrow/overlap Ext basis support the additional statements in the earlier
evidence; the new finite-type proof does not use a covering.

### 14. Two-summand graph-map comparisons recognize finite string extension closure

Status: proved/agent

Statement: Let A be a representation-finite string algebra over an
algebraically closed field, with n indecomposables. For each unordered
pair U,V, allowing repetition, consider E=X or X⊕Y with X,Y indecomposable
and possibly isomorphic. Retain E when dim E=dim U+dim V as dimension
vectors and dim Hom(T,E)≤dim Hom(T,U)+dim Hom(T,V) for every indecomposable
T. The rules {U,V}→ind(E) present exactly extension-and-summand closure.
All Hom dimensions are counts of admissible string graph maps. Given the
indecomposable list and Hom/dimension tables, the rules can be constructed
using O(n⁵) integer coordinate comparisons. This is not a bit-complexity
bound, a bound in quiver size, or an enumeration of actual prescribed middles.

Evidence:

- [Proof, complexity scope, and literature inputs](notes/2026-10-02-214228-string-closure-local-moves-and-two-summand-test.md)

Dependencies: claim 4; Suárez-Álvarez's finite-type string summand bound;
Crawley-Boevey's graph-map basis, as sourced in the evidence.

### 15. Binary extensions generate extension order and Grothendieck monoid relations

Status: proved/agent

Statement: Let C be a full additive, summand- and extension-closed
subcategory of finite modules over an Artin algebra. Every short exact
sequence 0→U→E→V→0 in C admits a finite chain from U⊕V to E, each
step replacing two indecomposable summands by a middle term of an
extension between them, with a common direct-sum context and all terms
in C. Consequently the Grothendieck monoid of the inherited exact
structure is presented by the relations with indecomposable endpoints.

Evidence:

- [Multiplicity-preserving induction](notes/2026-10-02-224214-elementary-grothendieck-relations.md#2-binary-generation-of-extension-order-and-monoid-relations)

Dependencies: none.

### 16. Elementary presentations for string Grothendieck groups and forest monoids

Status: proved/agent

Statement: For every representation-finite string algebra over any
field and every full additive, summand- and extension-closed C, each
relative almost-split sequence is an elementary arrow or overlap sequence
up to isomorphism. Every exact relation is a nonnegative integral combination
of these relations in the split group; they present K₀(C) integrally.
If the underlying undirected quiver is a forest, the same
relations present the Grothendieck monoid, and every extension relation
admits a forward chain of elementary replacements.

Evidence:

- [Covering-free relative almost-split proof and composition-series tests](notes/2026-10-15-213805-relative-almost-split-sequences-and-elementary-k0.md)
- [Forest theorem and earlier coprime-cover group proof](notes/2026-10-02-224214-elementary-grothendieck-relations.md)

Dependencies: Enomoto's finite exact-category relation theorem and the direct
coefficient-path lifting lemmas in claim 13's evidence. The forest monoid
assertion additionally uses claim 15 and the direct forest lemma.

### 17. Endpoint graphs classify type-A simples, Jordan–Hölder, and unique length

Status: proved/agent

Statement: Let Q have type A_n with any orientation, over any field,
and let C⊆mod kQ be full additive, summand- and extension-closed.
Its intrinsic simples are the selected intervals I[i,j] with no cut
into two selected adjacent intervals. Put an edge {i,j+1} on vertices
1,…,n+1 for each such interval. C has Jordan–Hölder exactly when this
graph is a forest. C has unique composition length exactly when the
graph admits an integer rank function r with r(j+1)−r(i)=1 on each
increasingly oriented edge. Equivalently, every undirected cycle has
equally many edges traversed in either orientation. The graph is the
undirected Hasse diagram of i≺j iff I[i,j−1]∈C.

Evidence:

- [Proof, rank formula, and explicit balanced and unbalanced cycle examples](notes/2026-10-02-231523-type-a-simples-and-jordan-holder.md)

Dependencies: claim 16; grothendieck-monoid-cancellation:4; Enomoto's
simple-class independence criterion, sourced in the note.

### 18. Arrow ranks give cut criteria for intrinsic simples

Status: proved/agent

Statement: Let A be a finite-dimensional string algebra over any field
and C⊆mod A full additive, summand- and extension-closed. If every object
of C is a direct sum of strings, a selected string using each oriented
letter at most once is intrinsically simple exactly when it has no arrow
cut into two selected strings; an arrow and its inverse may both occur. Without
the string-only hypothesis on C, this remains true for every selected thin
string (one visiting each vertex at most once).

Evidence:

- [Coordinate-submodule proof and JHP consequence](notes/2026-10-02-231523-type-a-simples-and-jordan-holder.md#6-a-direct-simplicity-theorem-for-thin-strings)
- [Arrow-rank identity and endpoint-preserving cut proof](notes/2026-10-02-232556-arrow-ranks-and-intrinsic-simples.md)
- [Direct graph-map elimination for opposite occurrences](notes/2026-10-14-203527-covering-free-cuts-with-two-arrow-occurrences.md)

Dependencies: none.

### 19. Image and kernel or cokernel closure give string simples and Jordan–Hölder

Status: proved/agent

Statement: Let A be a finite-dimensional string algebra over any field
and C⊆mod A full additive, summand- and extension-closed, consisting of
sums of strings. If C is closed under images and kernels of its own
morphisms, its intrinsic simples are exactly the selected strings with
no proper nonzero selected factor occurrence. If C is instead closed
under images and cokernels, replace factor occurrence by submodule
occurrence. In both cases the simples are exactly the strings with no
arrow cut into two selected strings, with no restriction on repeated
arrows. In representation-finite type this applies to every torsion
or torsion-free class, and for these classes JHP holds exactly when the
number of uncut strings equals the number of quiver vertices visited.
Unique composition length is equivalent to an integer vertex weight
taking value one on the dimension vector of every uncut string.

Evidence:

- [Counting criterion and dimension-weight length test](notes/2026-10-02-234712-counting-string-simples-for-torsion-jhp.md)
- [Graph-map proof and JHP consequence](notes/2026-10-02-233947-simples-under-image-and-kernel-closure.md)

Dependencies: Crawley-Boevey's graph-map basis for simplicity and Enomoto's
JHP criterion for the count, sourced in the notes.

### 20. Arrow cuts classify all finite-type string simples and Jordan–Hölder

Status: proved/agent

Statement: Let A be a representation-finite string algebra over any field
and C⊆mod A full additive, summand- and extension-closed. Its intrinsic
simples are precisely the selected strings admitting no arrow cut into
two selected nonzero strings, with trivial words allowed as pieces and
all occurrences considered, including repeated arrows. Write B for these
simples. C has JHP exactly when no admissible overlap has both endpoints
in B and no occurrence graph G_B(w) has a directed diamond: two distinct
internally disjoint paths with equal endpoints. No label comparison is
needed. In the absence of simple overlaps, the two paths have opposed cut
orientations. Every opposed-cut diamond in a finite-type string word is
unbalanced, even for arbitrary piece families. Either JHP obstruction
supplies conflicting filtrations.
Equivalently, |B| is the number of indecomposable relative projectives
(or relative injectives); K₀(C) is free of that rank.
The earlier test also holds: choose recursive cuts with factor vectors f;
JHP is equivalent to f(U)+f(V)=Σ_i f(E_i) on every elementary arrow or
overlap sequence in C. Applying the same test to the sum of f's coordinates
characterizes unique composition length. No-overlap is not required for
unique length.

Evidence:

- [Cut propagation, finite-cover proof, and complete tests](notes/2026-10-03-000616-cut-propagation-and-string-simples.md)
- [Full-scope covering-free simplicity proof by cut-minimized mesh weights](notes/2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md)
- [Covering-free integral relations and complete JHP/length tests](notes/2026-10-15-213805-relative-almost-split-sequences-and-elementary-k0.md)
- [Simple overlaps, opposed partition diamonds and the projective count](notes/2026-10-15-220928-simple-overlaps-and-opposed-cut-diamonds.md)
- [Unique directed runs exclude balanced diamonds and give the unlabelled criterion](notes/2026-11-08-204456-unique-directed-runs-and-unlabelled-jhp.md)

Dependencies: claim 1 for covering-free simplicity and claim 16 for the
covering-free Jordan–Hölder and unique-length tests. No monoid presentation
is required.

### 21. Input overlaps and extreme rays recognize finite-string simple families

Status: proved/agent

Statement: Let A be a representation-finite string algebra over any field.
For a proposed family B, form G_B(w) on the boundary positions of a
word w, with edges for consecutive occurrences of members of B or their
inverses. Then B is exactly an intrinsic-simple family if and only if
the full-word edge in each G_B(b), b∈B, has no alternative path, and
G_B(w) has a first-to-last path for each middle w of every admissible
overlap between members of B. Only input words and middles of input
pairs are tested. Directly, give each ambient string its own coefficient-
position block and let K(B) be the cone of all interval indicators labelled
by B-words. The same test says each full-word B-vector is extreme and
the full-word vectors of input-overlap middles belong to K(B).
For extension-closed C, occurrence membership in K(ind C) detects its string
label's membership in C, and these cones embed the full extension lattice
by inclusion. Their extreme rays are exactly occurrences of intrinsic
simples; equality of string labels identifies ray classes with simples.
Each class has the full-word ray in its own block as distinguished representative.
The earlier dimension-cone formulation on a fixed finite regular cover of
girth greater than 2L+2 remains valid: there the ray classes are deck orbits.

Evidence:

- [Input-pair propagation, occurrence test and finite-cover cone theorem](notes/2026-10-06-234318-intrinsic-recognition-from-overlaps-of-proposed-simples.md)
- [Covering-free occurrence cones, order embedding and simple-ray correspondence](notes/2026-10-15-214223-direct-occurrence-cones-for-string-subcategories.md)

Dependencies: covering-free proofs of claims 13 and 20 and the direct local
overlap-propagation lemma. Only the historical lifted-cone formulation uses
the finite-cover construction in claim 13's earlier evidence.

### 22. Cover additions and the obstructions to simple exchange and convexity

Status: proved/agent

Statement: In the extension-closed lattice of an Artin algebra, a cover
C⋖D satisfies D=e(C∪{X}) for every indecomposable X∈D\C, and
simp(D)\C is nonempty. In finite type its upper covers are exactly
the minimal members of {e(C∪{X}):X∉C}. New objects of minimum ambient
length are intrinsic simples of D. A finite-type gentle cover
can have two missing upper intrinsic simples. Over an algebraically closed
field, an inward D₄ cover has exactly two added upper simples of the same
minimum length, exchanged by an algebra automorphism preserving the cover;
there is no automorphism-equivariant choice of one added upper simple
for every cover. In equioriented A_n one
cover can remove n−1 lower intrinsic simples and insert one upper
simple. For every m≥1, a hereditary linear A_(m+2) cover can insert
m new upper simples and remove m old simples simultaneously, with a
unique shortest added interval of length two. A cover need not add any brick. A cover C⋖D can also add no
rigid object, no Ext-injective object of D, and no X with Hom(X,C)=0.
Anti-exchange and join semidistributivity fail in equioriented
A₃, whose extension lattice is also not graded; meet semidistributivity
fails in A₂. If every nonsplit indecomposable-endpoint extension has
indecomposable middle, extension closure is anti-exchange, and in finite
type gives a convex geometry. The converse fails for a five-dimensional
real hereditary algebra, whose closure is anti-exchange despite a nonsplit
indecomposable-endpoint sequence with middle X⊕X. Anti-exchange also need
not survive scalar extension from ℝ to ℂ.
For C⋖D and indecomposable X∈D\C, ordinary Hom perpendiculars satisfy
{}⊥₀C∩{}⊥₀X={}⊥₀D. Consequently two added indecomposables left
orthogonal to C have nonzero Hom in both directions; in a linear
Nakayama algebra there is at most one such indecomposable at a cover.
If C contains an injective cogenerator then {}⊥₀C=0, so every cover
in the interval above add I has no left Hom-orthogonal label, where I
is the basic injective cogenerator.

Evidence:

- [Cover theorem, explicit families and convexity boundary](notes/2026-10-06-230434-simple-families-covers-and-lattice-obstructions.md#3-covers-and-what-a-mutation-must-change)
- [Hom and Ext distinctions and limits of cover selectors](notes/2026-10-09-220055-relative-invariants-of-cover-labels.md)
- [Perpendicular identity and uniqueness boundary](notes/2026-10-09-223413-orthogonal-cover-labels-and-hom-cycles.md)
- [Counterexample to the converse and scalar-extension boundary](notes/2026-10-09-223739-anti-exchange-with-a-decomposable-middle.md)
- [Cogenerator obstruction to a general orthogonal labelling](notes/2026-10-09-224809-orthogonal-labels-do-not-cover-general-mutation.md)
- [Hereditary D₄ symmetry obstruction and shortest labels](notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md)
- [Unbounded numbers of both entering and departing simples](notes/2026-10-09-232347-covers-insert-and-remove-arbitrarily-many-simples.md)

Dependencies: claims 4, 13 and 20; the interval extension formula and
Enomoto's four-object example, with source locators in the evidence.

### 23. A local string algebra has a Boolean interval with no nonzero functorially finite members

Status: proved/agent

Statement: Over any field k, let A=k⟨x,y⟩/(x²,xy,yx,y²) and let E
be the subcategory of modules free on restriction to k[x]/(x²).
The interval [0,E] in the extension-closed lattice is isomorphic as a
complete lattice to the power set of the monic irreducibles in k[t].
Every nonzero member is neither contravariantly nor covariantly finite
in mod A and has no nonzero Ext-projectives or Ext-injectives. Each
atom E_p=Filt{X_p}=e(X_p) has one intrinsic simple and is compact in
the full extension lattice; its indecomposables are indexed by the
positive powers of p. Thus this τ-tilting finite string algebra has an
infinite extension lattice, and compactness or finite simple data does
not imply functorial finiteness.

Evidence:

- [Matrix classification, Boolean interval and approximation obstruction](notes/2026-10-06-230434-finiteness-and-a-boolean-band-interval.md#2-a-τ-tilting-finite-string-algebra-with-a-large-extension-lattice)

Dependencies: none; explicit all-field linear algebra and primary
decomposition in the evidence.

### 24. Gentle extension-lattice finiteness is exactly representation-finiteness

Status: proved/agent

Statement: For a finite-dimensional gentle algebra over any field, the
following are equivalent: representation-finiteness; finiteness of the
lattice of additive summand- and extension-closed subcategories;
functorial finiteness of every such subcategory; and τ-tilting finiteness.
This is a direct corollary of the cited literature, not a novelty claim.

Evidence:

- [Finiteness implications and checked primary statements](notes/2026-10-06-230434-finiteness-and-a-boolean-band-interval.md#1-finiteness-implications-and-the-gentle-answer)

Dependencies: Plamondon's gentle finiteness theorem and
Demonet–Iyama–Jasso's torsion-class characterization, with exact
versioned source locators in the evidence.

### 25. Dimension cones give intrinsic recognition for linear Nakayama algebras

Status: proved/agent

Statement: Let A=kQ/I over any field, with Q an orientation of A_n.
For every extension-closed C, the cone K generated by its indecomposable
dimension vectors determines ind C as the valid intervals with vectors
in K; its extreme rays correspond bijectively to simp(C). Hence C↦K
is an order embedding. If Q is linearly oriented, a family B of valid
intervals is exactly simp(C) for some C if and only if every dim b,
b∈B, spans an extreme ray of K_B=cone{dim b:b∈B}, and every pair
[i,j),[k,l)∈B with i<k<j<l and valid union [i,l) satisfies
[i,l)∈B and dim[k,j)∈K_B. Here [i,j) is supported on i,...,j−1.
The conditions use only the input family and its dimension cone;
no filtration or extension closure is a prerequisite to the test.

Evidence:

- [Flow argument, crossing propagation, recognition proof and scope boundary](notes/2026-10-06-233708-intrinsic-cone-recognition-for-linear-nakayama.md)

Dependencies: claim 4; the arbitrary-field interval extension formula
for linear Nakayama quotients is proved directly in the evidence.

### 26. Indecomposable endpoints detect intrinsic nonsimplicity

Status: proved/agent

Statement: Let A be an Artin algebra and C⊆mod A full additive,
isomorphism-, summand- and extension-closed with its inherited exact
structure. An indecomposable X∈C is not intrinsically simple if and
only if there is a short exact sequence 0→U→X→V→0 with U,V nonzero
indecomposable objects of C. In representation-finite type, the ambient
table of these ordered triples decides intrinsic simplicity in every
closed support; it has at most n³ possible entries for n=|ind A|.
No AR-only construction or efficient enumeration of the table is asserted.
For closed C⊂D, put K=ind D\ind C. The upper simples are obtained from
simp(C)∪K by removing exactly the middles of such actual binary cuts with
endpoints in D and at least one endpoint in K. If m is the minimum length
in K, every old intrinsic simple of length at most m survives.

Evidence:

- [Fixed-middle proof and finite-table consequence](notes/2026-10-09-220055-binary-detection-of-intrinsic-nonsimplicity.md)
- [Incident-cut simple-family update](notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md)

Dependencies: none; claim 15 supplies an alternative deduction.

### 27. Sufficient conditions for numerical simplicity recognition

Status: proved/agent

Statement: Let A be a representation-finite Artin algebra and C full additive,
isomorphism-, summand- and extension-closed. If its Grothendieck monoid is
cancellative, C has unique length, or A is a finite-type string algebra
over a field, an indecomposable X∈C is nonsimple iff some nonzero
indecomposables U,V∈C satisfy [X]=[U]+[V] in ordinary K₀ and
h_X≤h_U+h_V for the ambient normalized incoming Hom columns.
Over an algebraically closed field the unrestricted test on C is equivalent
to simplicity persisting under minimal indecomposable degenerations.
If a simple X degenerates to Y∈C and 0<dim U<dim Y with U∈C, the gain in
dim Hom(U,−) is at least the dimension of every linear space of maps U→Y
with all nonzero members admissible monomorphisms. The dual bound also holds.

Evidence:

- [Cancellation proof](notes/2026-10-09-222906-numerical-simplicity-and-cancellation.md)
- [Unique length](notes/2026-10-10-064526-unique-length-protects-numerical-simplicity.md)
- [Two-generator reduction and D₂ computation](notes/2026-10-10-071618-two-generator-numerical-simplicity-test.md)
- [Indecomposable degenerations](notes/2026-10-10-074756-numerical-simplicity-and-indecomposable-degenerations.md)
- [Admissible maps and finite-type strings](notes/2026-12-31-191238-lifting-admissible-subobjects-through-a-degeneration.md)

Dependencies: Claims 1, 20 and 26, Zwara's minimal-degeneration theorem.

### 28. Completed implication graphs enumerate every upper cover

Status: proved/agent

Statement: For a representation-finite Artin algebra, let C be a closed
support and fix a complete binary implication basis for extension-and-summand
closure. On vertices outside C put x→y for a rule P→y with P\C={x}.
Repeatedly compute strongly connected components and, whenever the nonempty
P\C lies in one component K, add an edge from a representative of K to y
if y∉C. At stabilization the sink components are exactly the differences
D\C of upper covers C⋖D. The procedure terminates after at most m(m−1)
edge insertions, where m is the number of vertices outside C. It applies
to the AR Hom-hammock basis as well as actual-extension rules, so no
prescribed-middle realization or standardness hypothesis is needed.
The minimum-ambient-length vertices in each resulting block form a
nonempty canonical set of added upper intrinsic simples. Lengths are sums
of normalized projective Hom rows, so these set-valued labels are also
AR-computable. Distinct upper covers at C have disjoint label sets.

Evidence:

- [Soundness, completeness, and complexity scope](notes/2026-10-09-225348-completed-implication-graphs-give-cover-mutation.md)
- [Finite implementation verification](../../results/extension-closed-subcategories/cover-mutation-scc.md)
- [Intrinsic-simple labels and the full-exchange boundary](notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md)

Dependencies: claims 4 and 22.

### 29. Interval simple generators support mutation without full support reconstruction

Status: proved/agent

Statement: For any quotient of a linearly oriented A_n path algebra over
any field, the intrinsic simples of the extension-and-summand closure of
an interval family are obtained by iterating crossing union/intersection
repairs and transitive reduction on its endpoint graph. Each repair round
adds a reachable valid interval, so at most n(n+1)/2 rounds occur. Applied
to simp(C) and a new interval, this returns the upper simple family without
first constructing ind C. Querying reachability of ambient intervals and
repeating generator mutation gives an exact cover test. No claim of a
bounded local cover test or an extension beyond linear Nakayama is made.

Evidence:

- [Generator repair and cover queries](notes/2026-10-09-232027-mutation-on-interval-simple-generators.md)
- [Exhaustive finite implementation checks](../../results/extension-closed-subcategories/interval-generator-mutation.md)

Dependencies: claims 4, 22 and 25.

### 30. Anti-exchange classifies radical-square-zero Nakayama algebras in the main case

Status: proved/agent

Statement: For a representation-finite finite-dimensional algebra over an
algebraically closed field, extension-and-summand closure on indecomposables
is anti-exchange if and only if the algebra is Morita equivalent to a product
of radical-square-zero Nakayama algebras, including semisimple factors. These
conditions are also equivalent to every nonsplit indecomposable-endpoint
short exact sequence having indecomposable middle. No classification of
anti-exchange for proper inherited exact subcategories is asserted.

Evidence:

- [Fork obstructions, uniserial Ext-perpendiculars and the classification](notes/2026-10-09-232951-anti-exchange-classifies-radical-square-zero-nakayama.md)

Dependencies: claims 4 and 22.

### 31. Relative anti-exchange permits decomposable binary middles

Status: proved/agent

Statement: Over any field, in representations of 1→2→3 the proper
extension-closed subcategory E=add{I[1,2],I[2,3],I[1,3],S₂}, with
inclusive interval endpoints, has anti-exchange extension-and-summand
closure and singleton differences at all covers of [0,E]. Nevertheless
it contains a nonsplit sequence with indecomposable endpoints and middle
I[1,3]⊕S₂. Thus the binary-middle converse in claim 30 fails for proper
inherited exact subcategories even over algebraically closed fields.

Evidence:

- [Exact sequence, complete Ext table and closure proof](notes/2026-10-10-064630-relative-anti-exchange-with-decomposable-middles.md)

Dependencies: claim 4.

### 32. Linear Nakayama covers have a unique least added interval

Status: proved/agent

Statement: For A=k(1→⋯→n)/I over any field, with I admissible, every
cover C⋖D in the extension-and-summand-closed lattice has a least
added interval under containment. It is the unique shortest added
indecomposable and is intrinsically simple in D. If I=0, all added
intervals share a left endpoint or all share a right endpoint. The
common-endpoint assertion fails for a bound linear Nakayama algebra;
a cover can have a two-by-two block of endpoint choices. If x=[a,b) is
the least added interval and L,R are the added left/right endpoint sets,
then [l,b),[a,r) are added for every l∈L,r∈R, and every valid [l,r)
belongs to D. The added block is an order ideal in L×R under interval
containment. It equals the full product exactly when [min L,max R) is
valid and not in C; general rectangularity is not asserted.

Evidence:

- [Minimal-interval proof, hereditary refinement and bound example](notes/2026-10-10-065145-shortest-interval-cover-labels.md)
- [Endpoint-product order ideal and the remaining outer-corner obstruction](notes/2026-10-10-072516-cover-blocks-and-the-outer-interval-obstruction.md)

Dependencies: claims 4, 22 and the interval extension formula in claim 25's evidence.

### 33. Three-interval return configurations characterize relative linear Nakayama anti-exchange

Status: proved/agent

Statement: Let A=k(1→⋯→n)/I with I admissible, over any field, and let
E⊆mod A be additive, summand- and extension-closed. Its relative closure
is anti-exchange exactly when neither of the following occurs with valid
outer interval [a,e): objects [a,d),[b,c),[b,e) in E with a<b≤d<c<e;
or objects [a,c),[b,c),[d,e) in E with a<b<d≤c<e. Intervals use half-open
endpoints. Every anti-exchange failure in this class therefore has a
two-step binary extension witness over a two-object-generated background.

Evidence:

- [Return-configuration proof and the general categorical frontier](notes/2026-10-10-071924-relative-anti-exchange-return-configurations.md)

Dependencies: claims 4, 25 and 32.

### 34. Binary input extensions do not suffice for simple-family recognition

Status: proved/agent

Statement: Over every algebraically closed field there is a representation-finite
algebra and a two-member family B of rigid, mutually Hom-orthogonal
indecomposables, neither filtered by the other, such that every nonsplit
extension between members of B has indecomposable middle, but Filt B is
not summand-closed. A three-factor B-filtration already has a summand outside
Filt B. Consequently checking all indecomposable summands of input-pair
extensions, even together with filtration irredundancy, does not recognize
general intrinsic-simple families.

Evidence:

- [Explicit three-factor obstruction](notes/2026-10-10-075903-binary-input-checks-miss-a-three-factor-obstruction.md)
- [Integer-matrix certificate and QPA checks](../../results/extension-closed-subcategories/binary-input-obstruction.md)

Dependencies: none; the explicit all-field proof and the sourced
representation-finiteness statement are in the note.

### 40. Peaks and valleys in common matches recognize relative projectives

Status: proved/agent

Statement: For string words w,x over any finite-dimensional string algebra
over any field, add one outward arrow at each extendable end of w to form
w⁺. Designate its new endpoints and the original internal valleys. For a
maximal common occurrence match H of w⁺ and x, let b(H),p(H) count designated
valleys and peaks. Call H compatible when every outgoing directed run in x
at a matched designated valley can follow at least one full incoming leg
of w⁺ without a forbidden relation. Then dim Ext¹(M(w),M(x)) equals the
number of compatible H with b(H)>p(H). Only matches with b(H)=1,p(H)=0
need a compatibility check. Consequently, for a full additive, summand- and
extension-closed C over a representation-finite string algebra, M(w)∈ind C
is relatively projective iff p(H)≥b(H) for all compatible maximal matches
against intrinsic simples of C. Occurrences, endpoint and maximality
conventions are specified in the evidence.

Evidence:

- [Word-only criterion and counting proof](notes/2026-10-16-095509-projectives-by-peaks-and-valleys-in-common-matches.md).
- [Underlying marked-path construction](notes/2026-10-16-094550-projective-recognition-by-marked-matching-paths.md).

Literature (2026-11-08, discovery-level check, not a novelty claim): for
gentle algebras over an algebraically closed field, Çanakçı–Pauksztello–Schroll,
arXiv:1707.06934v3, Theorem A (local TeX
`references/items/arxiv/1707.06934v3/source/arxiv-source.tex`, around lines
286–289) gives a basis of Ext¹ between string modules by Schröer's arrow and
overlap extensions (J. Algebra 216, 1999); Brüstle–Douville–Mousavand–Thomas–
Yıldırım, arXiv:1707.07665, give a basis via Hom(X,τY). In the gentle case the
count above is expected to agree with these; that comparison is not yet done.
No Ext¹ formula for general string algebras was found in two web searches and
the local catalog.

Dependencies: claim 20 for recognition and finite filtrations by intrinsic
simples; the occurrence-count proof and all relation checks are in the evidence.

### 41. Jordan–Hölder is equivalent to the projective/simple count in every finite-type exact category

Status: proved/agent

Statement: Let E be a Hom-finite Krull–Schmidt exact k-category over any
field, with finitely many indecomposable isomorphism classes. Then E is a
length exact category, K₀(E) is free abelian of rank |ind proj E|, and
|ind proj E|=|ind inj E|. Moreover, E has JHP if and only if
|simp E|=|ind proj E|, equivalently |simp E|=|ind inj E|. All counts refer
to the given exact structure. In particular this applies to every finite-type
extension- and summand-closed subcategory of mod A, without requiring A
itself to be representation-finite or any cotilting realization.

Evidence:

- [All-field proof and checked literature inputs](notes/2026-11-09-223148-finite-exact-jhp-projective-count.md).

Dependencies: Enomoto's finite-type AR existence and Ex=AR theorems;
exact source locators and the general JHP comparison are in the evidence.

### 42. An infinite-type Frobenius category has JHP with two simples and one projective

Status: proved/agent

Statement: Let k have characteristic zero, A=k[x,y]/(x²,y²), and
B=k[x]/(x²). Define M_n^± on Bⁿ by the y-action xJ_n(±1), where
J_n(λ) is a single Jordan block. Then E=add{A,M_n⁺,M_n⁻:n≥1} is
extension- and summand-closed in mod A and has infinite representation
type. Its inherited exact structure is Frobenius with
proj E=inj E=add A. Its intrinsic simples are M_1⁺ and M_1⁻, it has
JHP, and K₀(E)≅ℤ². Thus even a progenerator and an injective cogenerator
do not make JHP imply equality of the simple and projective counts in
infinite type.

Evidence:

- [Explicit modules, extension closure and trace proof of JHP](notes/2026-11-09-224345-infinite-type-jhp-with-one-projective-and-two-simples.md).

Dependencies: none; the evidence gives a direct module-theoretic proof.

### 43. Nonsingular Cartan matrix makes equality of counts imply Jordan–Hölder in arbitrary type

Status: proved/agent

Statement: Let E be a Hom-finite Krull–Schmidt exact k-category with basic
progenerator P and exactly |ind proj E| intrinsic simple isomorphism classes.
If the Cartan matrix of End_E(P)^op is nonsingular over Q, then E has JHP.
No representation-type or homological-dimension hypothesis is required.
In particular the implication holds when there is one indecomposable
projective and one intrinsic simple. The unrestricted converse with a
progenerator remains unresolved in this investigation.

Evidence:

- [Matrix proof, cross-thread constraints and remaining gap](notes/2026-11-10-001746-infinite-type-counting-converse-and-cartan-obstruction.md).

Dependencies: none for the matrix proof; the separate necessary simple-top
condition in the evidence uses resolving-pic claim 31 and exact Morita realization.

### 44. First syzygies detect Jordan–Hölder under equality of counts

Status: proved/agent

Statement: Let E be a Hom-finite Krull–Schmidt exact k-category with a
basic finite projective generator P and as many intrinsic simple classes
as indecomposable projectives. Realize E as a resolving subcategory over
Γ = End(P)^op, and write J for its Jacobson radical. E has Jordan–Hölder
if and only if every minimal first syzygy of an E-object has Jordan–Hölder
for its intrinsic filtrations. For each intrinsic simple Δᵢ take its
projective cover Pᵢ → Δᵢ with kernel Ωᵢ. If Ωᵢ ∩ J³Pᵢ = 0 for all i,
then E has Jordan–Hölder. In particular J³ = 0 suffices over every field.
Another sufficient condition is rational independence of the ordinary
composition vectors of the Δᵢ annihilated by the left annihilator of J².
In arbitrary Loewy length, any object admitting a two-factor intrinsic
composition series has Jordan–Hölder.

Evidence: [Syzygies, projective covers and two-factor series](notes/2026-12-02-213839-simple-counts-first-syzygies-and-the-radical-cube.md). [Radical layers, multiplicity formula and a Loewy-four example](notes/2026-12-02-214718-which-simple-factors-can-disappear-from-a-syzygy-top.md).

Dependencies: resolving-pic:31 (minimum projective quotients).

### 45. Lifting against input presentations recognizes intrinsic simple families

Status: proved/agent (no independent audit or owner check)

Statement: Let B be a set of nonzero indecomposable types over an Artin algebra.
Call X separated if some additive contravariant functor on finite modules
to abelian groups is nonzero at X and sends every monomorphism with cokernel
in B to an injection. Then B is the intrinsic simple family of an extension-
and summand-closed category iff every proper monomorphism between inputs has
separated cokernel and every indecomposable outsider with this property
for all proper monomorphisms from inputs is itself separated. In finite
type, separation of X is equivalent to a map to X without right inverse
having the right lifting property against the kernel inclusions of
projective covers of the inputs.

Evidence: [Proof, ambient morphism tests in arbitrary type and finite list in finite type](notes/2026-12-31-190538-recognizing-intrinsic-simple-families-by-lifting.md).

Dependencies: none beyond elementary module theory.

### 46. Lost lifting tests determine covers and mutate the simple generators

Status: proved/agent (no independent audit or owner check)

Statement: Over a representation-finite Artin algebra take the minimal
right approximations of each indecomposable by every additive support.
Keep those without right inverse passing the lifting tests of Claim 45
for the old intrinsic simples. Write Δ(X) for the retained maps failing X.
The minimal nonempty Δ(Y) for indecomposable Y parametrize the upper
covers. For such a set D, consider old simples and all indecomposables X
with Δ(X)=D in increasing length. Keep X unless a proper monomorphism
from an earlier survivor has cokernel W with Δ(W)⊆D. The survivors are
the upper simples. The two approximations of one added simple by the old
generators alone do not determine the losses.

Evidence: [Cover test, exchange rule and identical approximation diagrams](notes/2026-12-31-190802-mutating-simple-generators-by-the-lifting-tests-they-remove.md).

Dependencies: Claim 45.

### 47. Simple ordinary tops of nonsplit two-factor extensions suffice for Jordan–Hölder

Status: proved/agent (no independent audit or owner check)

Statement: Under Claim 44's count hypothesis write Tᵢ for the ordinary
simple top of Δᵢ. If End(Δᵢ)→End(Tᵢ) is onto for every i, in particular
when Γ is split, Jordan–Hölder follows if each nonsplit extension of an
intrinsic simple by another has simple ordinary top. Equivalently this
sufficient test requires injectivity of Ext¹(Δⱼ,Δᵢ)→Ext¹(Δⱼ,Tᵢ) for
all i,j. A shortest first syzygy violating Jordan–Hölder has discrepant
series ending in the same Δᵢ, and the difference of their suitably
normalized epimorphisms into Δᵢ cannot extend to the ambient projective.

Evidence: [The radical difference and descent to two factors](notes/2026-12-31-191725-ordinary-tops-of-two-factor-extensions-and-the-counting-converse.md).

Dependencies: Claim 44.
