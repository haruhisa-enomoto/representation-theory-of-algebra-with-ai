# Claim catalog: no gaps in indecomposable lengths

Length means composition length. The primary catalog locations for the
representation-finite result and its mechanism are
[multiplicative-basis-conceptual-proof:14](../multiplicative-basis-conceptual-proof/CLAIMS.md#14-finite-type-composition-vector-shortening-for-every-artin-algebra)
(finite-type no-gap for every Artin algebra), :13 (Artin graded companion and directed interval), and
:12 (accessibility over perfect fields away from two). Their extended scopes
are proved/agent, not independently audited; the field proof is stored here,
and the Artin extension in the conceptual-proof thread.
The entries below retain other independently useful parts of the thread.

### 1. Split-field no-gap

Status: proved/literature

Statement: Indecomposable composition lengths have no gaps for a
finite-dimensional k-algebra all of whose simple modules have endomorphism
ring k. The corresponding no-gap assertion holds in abelian k-linear length
categories whose simple objects have endomorphism ring k.

Evidence:

- [Literature status](notes/2026-09-02-185208-literature-status-of-the-no-gap-theorem.md), items 1–3.

Dependencies: Bongartz's no-gap theorem and its category corollary.

### 2. Unrestricted artin-algebra no-gap

Status: open

Statement: It is not resolved here whether every artin algebra A satisfies:
if a finite indecomposable A-module has length n>1, some indecomposable
A-module has length n−1. In particular the representation-infinite nonsplit
case is not covered by the new finite-type result.

Evidence:

- [Original target and literature scope](notes/2026-09-02-185208-literature-status-of-the-no-gap-theorem.md), items 5–6.
- [Finite-type result and its boundary](notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md), Sections 5–7.
- [Artin finite-type extension and remaining infinite-type boundary](../multiplicative-basis-conceptual-proof/notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md), Section 4.

Dependencies: none.

### 3. Hom-finite length-category reduction

Status: proved/agent

Statement: For a commutative artinian ring k, universal no-gap for Hom-finite
abelian k-linear length categories is equivalent to universal no-gap for
artin k-algebras. Hom-finite means each Hom has finite length over k.

Evidence:

- [Category reduction](notes/2026-09-02-191340-three-reductions-and-the-descent-length-formula.md), Section 1; inherited constructing-agent proof, not newly audited.

Dependencies: the finite-height universal-extension reduction in the evidence note.

### 4. Finite-field orbit correspondence and length formula

Status: proved/agent

Statement: Let A be finite-dimensional over a finite field k, let K/k be a
finite Galois splitting field with group G, and put B=K⊗A. Indecomposable
A-modules correspond to G-orbits of indecomposable B-modules. If M corresponds
to the orbit of N, then

    length_A(M) = Σ_S |G_S|[N:S] / |G_N|,

where S runs over the simple B-modules and G_S,G_N are stabilizers.

Evidence:

- [Descent correspondence and formula](notes/2026-09-02-191340-three-reductions-and-the-descent-length-formula.md), Section 2; inherited constructing-agent proof, not newly audited.

Dependencies: separable induction–restriction and finite division rings.

### 5. Hereditary and radical-square-zero shortening over finite fields

Status: proved/agent

Statement: Let A be finite-dimensional over a finite field. If A is hereditary
or (rad A)²=0, every nonsimple indecomposable X has an indecomposable Y and
a simple S with [X]=[Y]+[S] in K₀(mod A). Thus composition lengths have no
gaps, including in representation-infinite type. No submodule or quotient
relation between X and Y is asserted.

Evidence:

- [Checked valued-root theorem and separated-species transport](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Sections 4, 6, 8; constructing-agent deduction, not independently audited.

Dependencies: Deng–Xiao, Theorem 3.3(1), with composition-vector conventions
checked; generation of the positive root Lie algebra by its simple roots.

### 6. Local or colocal modules force an initial interval

Status: proved/agent

Statement: If an artin algebra has a local or colocal indecomposable of
length L, it has an indecomposable of every length from one to L.
Consequently a missing length m forces every indecomposable of length
at least m to be neither local nor colocal.

Evidence:

- [Local and colocal bound](notes/2026-09-02-191340-three-reductions-and-the-descent-length-formula.md), Section 4.

Dependencies: a module with simple top has local nonzero quotients;
the dual statement for simple socle.

### 7. Directed-algebra simple-plus-indecomposable theorem

Status: proved/literature

Statement: For a representation-directed finite-dimensional algebra A over
a field k with |k|>2, each nonsimple indecomposable X occurs in an exact
sequence 0→U→X→V→0 with U and V indecomposable and one of them simple.
There is no splitness assumption.

Evidence:

- [Source and exact scope](notes/2026-09-02-214846-proof-status-for-representation-finite-artin-algebras.md), item 1.
- [Renewed primary-source check](notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md), Sections 4 and 7; original printed p. 322 visually checked.

Dependencies: Dräxler, On indecomposable modules over directed algebras,
Proc. AMS 112 (1991), Theorem 1.2.

### 8. Two socle ideals and nonuniserial corners give every length

Status: proved/agent

Statement: Let B be basic finite-dimensional over any field, J=rad B.
If two nonzero two-sided ideals I₁,I₂⊂J have zero intersection, satisfy
JI_a=I_aJ=0, and are supported at the same primitive pair I_a=eI_af,
then B has an indecomposable of every positive composition length.
The ideals need not be isomorphic as bimodules. In particular, over a
perfect field a basic algebra A has indecomposables of every positive
length whenever some eAf is not uniserial as an (eAe,fAf)-bimodule.
Over perfect fields this includes every algebra with nondistributive
two-sided ideal lattice, with lengths transported by basic Morita reduction.

Evidence:

- [Nonsplit socle gluing and the corner reduction](notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md), Sections 1–4; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: the Bongartz chain-and-two-flags construction as adapted in
the note; semisimplicity of separable tensor products for the corner corollary.

### 9. Necessary form of a minimal perfect-field no-gap counterexample

Status: proved/agent

Statement: If no-gap fails for finite-dimensional algebras over a fixed
perfect field, a least-dimensional counterexample A can be chosen basic
and connected and is minimal representation-infinite, with no indecomposable
projective-injective. It has at least two simples, and at least four if its
ordinary quiver has no oriented cycle. With two simples, either both vertices
have loops and nonloop arrows go in only one direction, or exactly one vertex
has a loop, both nonloop directions are present and invertible, and (rad A)³≠0.
In the two-simple radical-cube-zero case it must have loops at both vertices
and a one-way double-valued arrow. There is no triple-valued arrow in any
two-simple case.
With D_i=e_i(A/rad A)e_i, each loop block e_i(rad A/rad² A)e_i has
D_i-rank at most one; every nonzero nonloop arrow block has valuation pair
(1,1), (1,2), (2,1), (1,3), or (3,1). Every corner e_iAe_j is uniserial as
its endpoint bimodule. At least one Z(D_i) is strictly larger than k.
Its separated species is a disjoint union of Dynkin diagrams, and
(rad A)²≠0. It is not loop-finite: some indecomposable X has
rad^∞(X,X)≠0 in the whole module category. A has finitely many two-sided
ideals and finitely many nonfaithful indecomposables. If m is a missing length
below a realized length, every indecomposable over a proper quotient of A has
length <m, so every indecomposable of length at least m is faithful.
This is a reduction of a possible counterexample, not a no-gap theorem
for the remaining class.

Evidence:

- [Minimal-counterexample reduction and finite-ideal bound](notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md), Section 6; constructing-agent proof, not independently audited.
- [Nonlocality and small arrow valuations](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Section 5.
- [Dynkin separated-species boundary](notes/2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md), Section 7; constructing-agent proof, not independently audited.
- [Necessary nontrivial vertex centers](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md), Sections 5–6.
- [Small-rank and projective-injective exclusions](notes/2026-10-12-223347-cubic-layer-covers-and-loopless-two-simple-algebras.md), Sections 2–7, with the preceding triangular and loop-finite theorems linked there; constructing-agent deductions, not independently audited.
- [Loop-arrow and cubic two-simple exclusions](notes/2026-10-31-083238-loop-arrow-products-and-two-simple-no-gap.md), Sections 2–6; constructing-agent deductions, not independently audited.

Dependencies: 8, 13, 23, 25, 27, 29, 30; multiplicative-basis-conceptual-proof:14;
Brauer–Thrall I.

### 10. Semisimple extension matrices admit indecomposability-preserving realizations

Status: proved/agent

Statement: Let A be finite-dimensional over a perfect field. Let T=⊕T_i
and F=⊕F_j be finite sums of distinct indecomposables with Hom_A(T,F)=0.
Put R=End_A(T), Q=End_A(F), E=Ext¹_A(F,T). For every R-Q-subbimodule
E'⊂E, put W=E'/((rad R)E'+E'(rad Q)). Compatible semisimple complements
of R,Q and a bimodule section W→E' yield middle modules M_w for W-matrices
w of endpoint multiplicities a_i,b_j. Their endomorphism rings surject
onto the semisimple-endpoint matrix stabilizers End_W(w) with nilpotent
kernel. Thus M_w is indecomposable exactly when End_W(w) is local;
matrix isomorphism classes are preserved and reflected. The length is
Σ_i a_i l(T_i)+Σ_j b_j l(F_j). No exact-functor or consecutive-length
claim is made for arbitrary endpoint weights.

Evidence:

- [Extension-matrix realization](notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md), Section 7; constructing-agent proof, not independently audited.

Dependencies: Wedderburn–Malcev over perfect fields, separable tensor
semisimplicity, and the Yoneda lifting criterion.

### 11. Fundamental-vector realization and infinite-field bricks

Status: proved/agent

Statement: Let H be a finite acyclic tensor k-species with vertex division
algebras D_i and finite central arrow bimodules M_ij. Put
q(z)=Σ_i(dim_k D_i)z_i²−Σ_arrows(dim_k M_ij)z_i z_j and
B(x,y)=q(x+y)−q(x)−q(y). Let α be nonnegative integral with connected
nonempty support and B(α,e_i)≤0 there. If q(α)<0, or q(α)=0 and α is primitive, then α is
realized by an indecomposable over every field. Over an infinite field,
there is a nonempty k-defined open set of representations of vector α
whose k-points have division endomorphism rings. More generally that
open-set conclusion holds whenever B(β,α−β)<0 for every nontrivial
integral split. Absolute indecomposability is not asserted.

Evidence:

- [Strict-polar and primitive-null brick realization](notes/2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md), Sections 1–2; constructing-agent proof, not independently audited.
- [Original estimate and finite-field input](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Sections 1, 8.

Dependencies: Deng–Xiao, Theorem 3.3(1), for finite fields.

### 12. Two-vertex species have root realization and no gaps over every field

Status: proved/agent

Statement: Let D,E be finite-dimensional division k-algebras and M a nonzero
finite-dimensional central k-bimodule with left D and right E actions. For
H=[[D,M],[0,E]], put a=dim_D M and b=dim M_E. The indecomposable composition
vectors of H are exactly the positive roots of [[2,−a],[−b,2]], over every
field k. Every nonsimple indecomposable X has an indecomposable Y and a
simple S with [X]=[Y]+[S]. If ab≥4, every positive composition length occurs.
No submodule or quotient relation between X and Y is asserted.

Evidence:

- [Rank-two realization and shortening](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Sections 2–4, 8; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 11; Dlab–Ringel reflection functors, Proposition 2.1;
standard symmetrizable-root structure.

### 13. Local algebra dichotomy and chain-ring classification

Status: proved/agent

Statement: Let A be a local Artin algebra, J=rad A,
D=A/J, and r=dim_D(J/J²). For r≥2 every positive indecomposable composition
length occurs; for r≤1 the indecomposables are A/J^s, 1≤s≤L, where L is
the Loewy length. In particular A is representation-finite exactly when
r≤1, and then it is a left and right chain ring. Thus every local Artin
algebra satisfies numerical no-gap, including mixed characteristic.

Evidence:

- [Local folding and quotient criteria](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Section 5; constructing-agent proof, not independently audited; no novelty claim.
- [All-Artin local dichotomy](notes/2026-10-31-083238-loop-arrow-products-and-two-simple-no-gap.md), Section 1; constructing-agent deduction, not independently audited.

Dependencies: 12, 25; local Nakayama classification.

### 14. Indefinite species realizations give cofinite weighted length lattices

Status: proved/agent

Statement: Let H be a connected finite acyclic species over any field whose
Tits form is indefinite. Suppose a realization preserves indecomposability and
sends composition vector α to length Σ_i w_i α_i, for fixed positive integers
w_i. Every sufficiently large multiple of gcd_i w_i is an indecomposable image
length. In particular coprime weights give every sufficiently large integer,
and H itself has every sufficiently large composition length. For rank two
with the conventions of 12, ab>4, weights u,v and g=gcd(u,v), a sufficient
bound is N≥ceil((2u+bv)(au+2v)/(g(ab−4))). Indefiniteness cannot be replaced
by affine type merely from coprimality of the weights.

Evidence:

- [Weighted fundamental-region constructions](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md), Section 7; constructing-agent proof, not independently audited.

Dependencies: 11. Claim 10 supplies one applicable realization mechanism.

### 15. Nonsplit torsion-free covering transport

Status: proved/agent

Statement: Let C be a basic locally bounded k-category over any field, with
finite-dimensional representables and corepresentables. Let a torsion-free
group G act k-linearly and freely on objects, with finitely many object orbits,
and suppose A=C/G is a basic finite-dimensional orbit algebra. Pushdown is
exact and preserves composition length and finite-dimensional indecomposability.
For indecomposable M it preserves End(M)/rad End(M); two indecomposables have
isomorphic pushdowns exactly when they are G-translates. It preserves almost
split sequences and its indecomposable image is a union of AR components.
If A is connected and representation-infinite, indecomposable lengths upstairs
are unbounded. No density assertion or splitting hypothesis is imposed.

Evidence:

- [Covering transport with division coefficients](notes/2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md), Sections 1–3, 9; constructing-agent extension of classical covering arguments, not independently audited; no novelty claim.

Dependencies: Harada–Sai; standard AR duality; the bounded-component theorem
for connected Artin algebras.

### 16. No gaps from a locally finite-type convex cover

Status: proved/agent

Statement: In the setting of 15, assume A is connected and representation-
infinite, every finite object set upstairs is contained in a finite full
convex subcategory, and every finite full convex subcategory is representation-
finite. Then A has an indecomposable of every positive composition length,
over every field. More generally the same conclusion holds if all those
finite convex pieces satisfy no-gap instead of being representation-finite.

Evidence:

- [The finite-convex branch](notes/2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md), Section 4; constructing-agent proof, not independently audited.

Dependencies: 15; multiplicative-basis-conceptual-proof:14 for the finite-type
version.

### 17. Rank-one coefficient corners and geometric distributivity

Status: proved/agent

Statement: Let A be basic finite-dimensional over a perfect field, with a
semisimple complement S=∏D_i. Suppose every e_iAe_j is uniserial as its
endpoint bimodule and every nonzero arrow block e_i(rad A/rad² A)e_j is
invertible as a D_i–D_j-bimodule. Then e_iAe_i is a truncated skew-polynomial
ring D_i[t;σ_i]/(t^(h_i)), and each e_iAe_j is cyclic on at least one endpoint
side. A basic algebra Morita equivalent to A over an algebraic closure is
distributive. If, additionally, each e_iAe_j is multiplicity-free as a
D_i–D_j-bimodule, its coefficient lines form a ray category and give a
multiplicative presentation with division-ring automorphisms and cocycle
coefficients. Normalization of those coefficients to one is not asserted.

Evidence:

- [Corner structure and coefficient ray form](notes/2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md), Sections 5–6; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: Wedderburn–Malcev and semisimplicity of separable coefficient
bimodule categories.

### 18. Central division coefficients admit the classical minimal-infinite cover

Status: proved/agent

Statement: Let A be basic finite-dimensional over any field k, with
A/rad A≅D^n for one central division k-algebra D. Then A≅D⊗_k B for a split
basic B; their ideal lattices correspond, and representation-finiteness is
equivalent for all corresponding quotients. If A is distributive and minimal
representation-infinite, A≅D⊗_k kP, where P is a minimal representation-infinite
scalar ray category with interval-finite universal cover and free fundamental
group. Tensoring that cover with D gives a cover as in 15.

Evidence:

- [Centralizer reduction and standardness](notes/2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md), Section 7; constructing-agent deduction, not independently audited; no novelty claim.

Dependencies: central-simple double centralizers; separable induction–restriction;
Bongartz's split distributive minimal-infinite standardness and covering theorem.

### 19. Torsion-free center holonomy gives rank-one species no-gap

Status: proved/agent

Statement: Let A=T_S(⊕M_a)/I be finite-dimensional over any field, with
S=∏D_i, invertible specified arrow bimodules, connected quiver, and admissible
I. Choose center-homogeneous relation generators: all paths in each relation
induce the same endpoint-center isomorphism. Let π be the walk group identifying
paths occurring together in those relations, and let ρ:π→Aut_k(L) be center
transport around walks, after identifying vertex centers with L along a spanning
tree. If ρ factors through a torsion-free quotient of π, then A satisfies
no-gap and has every positive indecomposable composition length when infinite
type. In particular this holds for every finite-dimensional monomial species
algebra with invertible specified arrows, without an unbounded-walk assumption.

Evidence:

- [Center transport, the coefficient cover, and monomial consequence](notes/2026-10-12-171433-unwinding-center-holonomy-and-monomial-species.md), Sections 2–5; constructing-agent proof, not independently audited; no novelty claim.
- [Independent representation-infinite monomial route over algebraically closed fields](notes/2026-11-12-013338-independent-preprojective-and-monomial-no-gap.md), Sections 3–4; avoids the campaign's excluded deep covering inputs. Constructing-agent proof, not independently audited or owner-checked.

Dependencies: 24 for the full statement; alternatively 7, 15, 16, 37 and
the separation theorem for tree algebras for the representation-infinite
algebraically closed monomial case.

### 20. Primitive invariant geometric indecomposables descend

Status: proved/agent

Statement: Let k be perfect, A split basic finite-dimensional, and Ω an
algebraic closure. An indecomposable A_Ω-module whose isomorphism class is
Gal(Ω/k)-invariant and whose composition vector is primitive has an A-module
form Y with End_A(Y)/rad≅k. In particular this holds for a unique geometric
indecomposable of a primitive vector. If A_Ω is representation-directed,
every geometric indecomposable has such a form, with full endomorphism ring k.

Evidence:

- [Primitive descent and directed models](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md), Section 1; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: finite Galois induction–restriction, Noether–Deuring cancellation,
and the classical directed-algebra vector theorem.

### 21. Absolute realization of geometric tame-concealed vectors

Status: proved/agent

Statement: Let C be split basic finite-dimensional over a perfect field k,
and suppose C over an algebraic closure is tame concealed. Every geometric
indecomposable composition vector has a C-module realization M with
End_C(M)/rad≅k. In particular C has an absolutely indecomposable module of
every positive composition length. No prior descent of a hereditary algebra,
a tilting module, or a homogeneous tube is assumed.

Evidence:

- [Real-vector descent and exceptional-tube extension towers](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md), Section 2; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 20; Ringel's algebraically closed tame-concealed root and tube
structure; classical algebraically closed no-gap.

### 22. Split infinite-type no-gap with scalar endomorphism residues

Status: proved/agent

Statement: Over every field k, a finite-dimensional representation-infinite
split k-algebra B has, for every n≥1, an indecomposable X of composition length
n with End_B(X)/rad≅k. Thus the chosen modules are absolutely indecomposable.
This does not assert that every indecomposable of B has scalar endomorphism
residue or admits submodule-or-quotient shortening.

Evidence:

- [Endomorphism-residue strengthening of Bongartz's architecture](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md), Sections 1–3, 7; constructing-agent assembly, not independently audited; no novelty claim.

Dependencies: 15, 20, 21; Bongartz's socle-chain and minimal-infinite covering
theorems; field independence of ray-category representation type.

### 23. No gaps for central vertex division coefficients over every field

Status: proved/agent

Statement: Let A be finite-dimensional over any field k. If every simple
A-module has endomorphism division ring with center exactly k, then
indecomposable composition lengths have no gaps; if A is representation-
infinite, every positive length occurs. The vertex division rings need not
initially be equal. Also, for any finite-dimensional division k-algebra D
and any finite-dimensional split k-algebra B, D⊗_k B satisfies no-gap and
has every positive indecomposable length when representation-infinite;
Z(D)/k need not be trivial or separable.

Evidence:

- [Division transport and central-vertex reduction](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md), Sections 4–6; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 12, 18, 22; multiplicative-basis-conceptual-proof:14 for finite
type; separability and square dimensions of central division algebras.

### 24. No-gap from a cover with a common central coefficient field

Status: proved/agent

Statement: In the covering setting of 15, suppose A is connected and C has an
L-linear structure extending its k-linear structure for a finite field
extension L/k. Suppose every vertex residue division algebra of C has center
exactly this L. Then A satisfies no-gap; if representation-infinite, every
positive indecomposable composition length occurs. The deck group need not
act L-linearly. No interval-finiteness or finite-convex-exhaustion hypothesis
is required, and finite pieces need not be representation-finite.

Evidence:

- [Finite-support quotients and the centered cover](notes/2026-10-12-171433-unwinding-center-holonomy-and-monomial-species.md), Section 1; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 15, 23; multiplicative-basis-conceptual-proof:14 for finite type.

### 25. Hereditary species and radical-square-zero no-gap

Status: proved/agent

Statement: Every finite acyclic tensor species over any field satisfies
no-gap for indecomposable composition lengths; in infinite representation
type every positive length occurs. Consequently every finite-dimensional
hereditary algebra over a perfect field, and every radical-square-zero
Artin algebra, satisfies numerical no-gap; in infinite type every positive
length occurs. More generally, any Artin algebra A has every positive
indecomposable length whenever A/(rad A)² is representation-infinite,
equivalently its separated species has a non-Dynkin component. No
submodule/quotient shortening or general tilted-algebra consequence is
asserted.

Evidence:

- [Hereditary species proof and folding](notes/2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md), Sections 1–7; constructing-agent proof, not independently audited.
- [Exact small-valued certificate](../../results/no-gap-indecomposable-lengths/small-valued-species-length-certificate.md).
- [All-Artin separated-algebra transfer](notes/2026-10-31-075623-artin-no-gap-and-nilpotent-quotient-replacement.md), Sections 1, 3–4; constructing-agent deduction, not independently audited.

Dependencies: 5, 11, 12; Dlab–Ringel's Dynkin and affine real-root theorem;
standard symmetrizable-root shortening; ARS X.2, Lemma 2.1.

### 26. Nonsplit tame-concealed composition-vector shortening

Status: proved/agent

Statement: Let H be a connected finite acyclic tensor species of affine type
over any field and T a basic preprojective tilting H-module. For
C=End_H(T)^op, every nonsimple indecomposable X has an indecomposable Y and
a simple S with [X]=[Y]+[S] in K₀(mod C). Every positive composition length
occurs. In particular this holds for every finite-dimensional tame-concealed
algebra over a perfect field, without splitness or characteristic restrictions.
No submodule or quotient relation between X and Y is asserted.

Evidence:

- [Affine root bases and length-exact tilting realization](notes/2026-10-12-213414-nonsplit-tame-concealed-shortening-and-loop-finite-no-gap.md), Sections 1–4, 9; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 11; Dlab–Ringel affine-species structure; hereditary tilting and
AR theory; Kac, Propositions 5.1 and 6.3.

### 27. Loop-finite algebras and covers have no gaps

Status: proved/agent

Statement: Let k be perfect. Every finite-dimensional k-algebra A with
rad^∞(X,X)=0 for each indecomposable X satisfies no-gap. The same holds
whenever A has a tame-concealed quotient. The loop-finite condition holds
if every algebraic-closure block is representation-finite or tame concealed.
Also, in the covering setting of 15 over k, no-gap holds if the category of
finite modules upstairs is loop-finite; no convex-exhaustion assumption is
needed. In each representation-infinite case every positive composition
length occurs. Here rad^∞ is the infinite categorical radical, not a condition
on ordinary-quiver loops.

Evidence:

- [Loop-finite quotient theorem, geometric forms, and covering consequence](notes/2026-10-12-213414-nonsplit-tame-concealed-shortening-and-loop-finite-no-gap.md), Sections 5–6, 8–9; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 15, 26; multiplicative-basis-conceptual-proof:14;
Skowroński, Minimal representation-infinite artin algebras, Theorem 4.5;
separable algebraic base change and tame-concealed AR structure.

### 28. Wild concealed species tilts have eventual no-gap

Status: proved/agent

Statement: Let H be a connected finite acyclic tensor species over any field
with indefinite Tits form, T a basic preprojective tilting H-module, and
C=End_H(T)^op. Then there is N such that every integer n≥N is the composition
length of an indecomposable C-module. In particular this holds for wild
concealed finite-dimensional algebras over perfect fields. No no-gap assertion
for the finite initial interval below N is made.

Evidence:

- [Signed tilting length functional and strict fundamental region](notes/2026-10-12-213414-nonsplit-tame-concealed-shortening-and-loop-finite-no-gap.md), Sections 2, 7, 9; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 11; hereditary tilting and preprojective/regular separation;
Perron–Frobenius for connected indefinite Cartan matrices.

### 29. Three-simple triangular algebras have no gaps

Status: proved/agent

Statement: Every finite-dimensional triangular algebra over a perfect field
with at most three isomorphism classes of simple modules satisfies no-gap
for indecomposable composition lengths; in representation-infinite type every
positive length occurs. Here triangular means that the ordinary quiver of a
basic Morita representative has no oriented cycle. In particular this settles
all concealed algebras with at most three simples, including the finite initial
range not controlled by 28. There is no splitness or characteristic restriction,
and no submodule/quotient shortening assertion for individual modules.

Evidence:

- [Three-vertex relations and geometric affine-E₆ realization](notes/2026-10-12-221029-three-simple-triangular-algebras-and-cubic-relations.md), Sections 1–7; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 8, 25, 27; multiplicative-basis-conceptual-proof:14;
separable coefficient bimodules, matrix-block decomposition, and hereditary
tilting theory.

### 30. Two-simple no-gap with loopless and additional loop configurations

Status: proved/agent

Statement: Let A be finite-dimensional over a perfect field with at most
two simple-module isomorphism classes, and put J=rad A. It satisfies numerical
no-gap, with every positive length in infinite representation type, under
any of the following conditions on a basic representative: (i) no vertex
has a loop; (ii) at most one vertex has a loop and the nonloop arrows go
in at most one direction; (iii) J³=0 and at most one vertex has a loop;
(iv) J³=0 and every nonzero nonloop arrow block is invertible over its
endpoint division rings. A looped vertex means e_i(J/J²)e_i≠0, and
invertible means rank one on both sides. Conditions (i)–(ii) have no
Loewy-length bound. No splitness or characteristic restriction or
submodule/quotient shortening assertion is imposed.

Evidence:

- [Return-layer covers and the associativity dichotomy](notes/2026-10-12-223347-cubic-layer-covers-and-loopless-two-simple-algebras.md), Sections 2–6; constructing-agent proof, not independently audited; no novelty claim.
- [Affine loop-arrow quotient, Dynkin flag comparison and cubic walk groups](notes/2026-10-31-083238-loop-arrow-products-and-two-simple-no-gap.md), Sections 2–5; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 8, 13, 15, 17, 19, 25, 29, 31; multiplicative-basis-conceptual-proof:14;
separable coefficient bimodules and the finite-type classification of Nakayama
algebras.

### 31. A three-object cubic-cover witness supplies every length

Status: proved/agent

Statement: Let A be basic finite-dimensional over a perfect field, J=rad A,
and B=A/J³. Choose a coefficient-compatible grading of B in degrees 0,1,2,
with degree zero a semisimple complement and positive degrees its radical
layers. Let C be the integer covering category, where a degree-d morphism
raises the integer coordinate by d. If the finite-support quotient of C
killing all but some set of at most three objects is representation-infinite,
then A has an indecomposable of every positive composition length. Such a
grading always exists for B; no grading on A is assumed. The converse fails
even for split radical-cube-zero algebras.

Evidence:

- [The actual cubic grading, sufficient criterion, and failed converse](notes/2026-10-12-223347-cubic-layer-covers-and-loopless-two-simple-algebras.md), Sections 1 and 7; constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 15, 29; separability of the coefficient algebra over a perfect
field; quotient inflation.

### 32. Nakayama coefficient replacement preserves composition vectors

Status: proved/agent

Statement: Let R be commutative local Artinian with residue field k. Suppose
an Artin R-algebra A decomposes as B⊕H as R-modules, where B=∏B_i is a
unital R-subalgebra with local Nakayama factors, H is a nilpotent two-sided
ideal, and J(B)H=HJ(B)=0. Put D_i=B_i/rad B_i and ℓ_i=Loewy length(B_i).
Replace B_i by D_i[x_i;σ_i]/(x_i^{ℓ_i}), where σ_i is the automorphism
from its first radical bimodule (use D_i when ℓ_i=1), retaining H and its
multiplication. The resulting finite-dimensional k-algebra A⁰ has a
direct-sum-compatible bijection of module isomorphism classes with A,
preserving composition vectors and indecomposability. Diagonal components
of H are allowed. If Z(D_i)=k for every i, A satisfies no-gap, with every
positive indecomposable length in infinite type. No equivalence of the
original module categories is asserted.

Evidence:

- [Replacement theorem and no-gap transfer](notes/2026-10-31-075623-artin-no-gap-and-nilpotent-quotient-replacement.md), Sections 1–2; extension of Chen–Chen–Wen–Xia, arXiv:2610.38813v1, Lemma 3.4. Constructing-agent proof, not independently audited; no novelty claim.

Dependencies: 1 for split residue division rings; 23 for central residue
division rings; the explicit replacement construction in the evidence note.

### 33. Socle-ideal subspace realization with codimension length

Status: proved/agent

Statement: Let A be finite-dimensional split basic over any field, and
I=ku⊂rad A with (rad A)I=I(rad A)=0 and u=euf. Put B=A/I and S=S_e.
For Q∈mod B let F(Q)=Ext¹_A(Q,S)* and H(Q) be the image in F(Q) of
the dual of the natural ideal-action map Ext¹_A(Q,S)→Hom_B(Q,S_f).
The category mod A has a full, essentially surjective additive functor
with square-zero kernel to pairs (Q,U⊂F(Q)) satisfying U+H(Q)=F(Q),
with morphisms b satisfying F(b)U⊂U'. It preserves and reflects
isomorphism classes and indecomposability; the latter is equivalent to
locality of the stabilizer in End_B(Q). Length is l(Q)+dim F(Q)−dim U.
Enlarging U by one dimension gives a quotient with simple kernel S.
For indecomposable Q all allowed pairs are indecomposable and realize
the full interval [l(Q),l(Q)+dim H(Q)]. The functor is presented over B
by the map E_B(S)→E_A(S)/S with simple kernel S and simple cokernel S_f.
When B is representation-finite only finitely many quotient types are needed.

Evidence:

- [Socle-ideal subspaces and the injective-envelope presentation](notes/2026-11-11-230925-socle-ideal-subspace-realization.md), Sections 1–4; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: elementary socle ideals, Yoneda extensions, injective envelopes,
finite-dimensional duality and local endomorphism rings.

### 34. A full-action socle-extension criterion for consecutive large lengths

Status: proved/agent

Statement: In the setting of 33 over an algebraically closed field, fix an
arbitrary finite list of pairwise nonisomorphic indecomposable B-modules Qᵢ
with F(Qᵢ)≠0. Put ℓᵢ=l(Qᵢ), fᵢ=dim F(Qᵢ), hᵢ=dim H(Qᵢ), and let
dᵢⱼ be the dimension of the image of Hom_B(Qⱼ,Qᵢ) on F. Write dᵢ=dᵢᵢ,
cᵢⱼ=dᵢⱼ+dⱼᵢ for i≠j, and oᵢ(r)=Σ_(j≠i)cᵢⱼrⱼ. If positive integers
rᵢ,t satisfy t≤Σhᵢrᵢ, 2t<Σfᵢrᵢ and
fᵢt>max{2dᵢrᵢ+oᵢ(r),2oᵢ(r)} for every i, a nonempty open set of
codimension-t subspaces of F(⊕Qᵢ^rᵢ), transverse to H(⊕Qᵢ^rᵢ), gives
indecomposable A-modules of length Σℓᵢrᵢ+t. For a positive integer vector v,
put L=Σℓᵢvᵢ, a=maxᵢ max{2dᵢvᵢ+oᵢ(v),2oᵢ(v)}/fᵢ and
b=min{Σfᵢvᵢ/2,Σhᵢvᵢ}. If a<b, every integer
N>(L+a)(L+b)/(b−a) occurs. No Hom-vanishing or semisimplicity of the
effective action is assumed. The criterion is sufficient, not necessary.

Evidence:

- [Generic socle extensions and the explicit length threshold](notes/2026-11-11-233654-generic-socle-extension-lengths.md), Sections 1–3; constructing-agent proof, not independently audited or owner-checked; no novelty claim.
- [Coupled quotient types with their full effective action](notes/2026-11-12-015923-coupled-quotient-dimension-criterion.md), Sections 1–3; constructing-agent extension of the one-type argument, not independently audited or owner-checked; no novelty claim.

Dependencies: 33; Grassmannian and algebraic-group dimension formulas,
Krull–Schmidt, and elementary properties of finite-dimensional local algebras.

### 35. Radical translations eliminate transverse subspace coordinates

Status: proved/agent

Statement: Let a finite-dimensional local k-algebra R act faithfully on F,
and let 0≠H⊂F be invariant. Suppose R contains all linear maps F→H
annihilating H. Put R_H=im(R→End_k(H)). The subspace category with
objects U⊂F^r satisfying U+H^r=F^r and morphisms given by compatible
R-matrices reduces to arbitrary subspaces K⊂H^r under R_H-matrices
by a full, essentially surjective functor with nilpotent kernel, after
choosing normalized representatives. It preserves and reflects
isomorphism classes and locality of endomorphism algebras, and preserves
codimension dim(F^r/U)=dim(H^r/K). In the realization of 33 this
preserves actual module length and indecomposability.

Evidence:

- [Radical-translation elimination](notes/2026-11-12-001203-radical-translation-elimination.md), Section 1; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: elementary block-matrix elimination and nilpotent ideals;
33 for the application to module categories.

### 36. Graded extension quivers with actual length weights

Status: proved/agent

Statement: In the setting of 33 over an algebraically closed field, assume
B is representation-finite. Let G=⊕Qᵢ be a sum of selected pairwise
nonisomorphic indecomposables of B, Γ=End_B(G) with projections eᵢ,
J=rad Γ, W=F(G), and T=H(G). Choose a finite exhaustive separated
Γ-stable filtration (Wᵃ) with J Wᵃ⊂Wᵃ⁺¹. Form a bipartite quiver
with sources i, sinks a, and dim eᵢ(Wᵃ/Wᵃ⁺¹) arrows i→a; mark a
basis of the image of eᵢ(T∩Wᵃ) in that layer. Representations with source
spaces Vᵢ and sink spaces Z_a, whose marked arrows jointly span each
sink, give A-modules preserving and reflecting
isomorphism classes and indecomposability, with length
∑ᵢl(Qᵢ)dim Vᵢ+∑ₐdim Z_a. On normalized objects there is a full
functor to these quiver representations with nilpotent kernel.
If G contains all of ind B, W is generated by at most one element at Bf
and one at the endpoint of the almost split sequence starting at S; the second is
absent if S is injective. Representation infinity need not survive
the full-category radical filtration. Even varying the selected list and
compatible filtration need not realize every length for distributive
minimal-infinite A.

Evidence:

- [Quiver construction, two generators, and the alternating-square obstruction](notes/2026-11-12-005655-graded-extension-quivers.md), Sections 1–3 and 5–7; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: 33; radical filtrations, Krull–Schmidt, and ordinary almost
split sequences.

### 37. Independent no-gap from a preprojective component

Status: proved/agent

Statement: Over an algebraically closed field of arbitrary characteristic,
every connected representation-infinite finite-dimensional algebra with a
preprojective AR component has an indecomposable of every positive composition
length. The same holds for any finite-dimensional algebra having a quotient
Morita equivalent to such an algebra. In particular all wild concealed
algebras over algebraically closed fields are covered, including every small
length. This proof is independent of the deep covering inputs excluded by
the current campaign.

Evidence:

- [Preprojective quotients and actual affine simple coordinates](notes/2026-11-12-013338-independent-preprojective-and-monomial-no-gap.md), Sections 1–2 and 6; constructing-agent deduction using the identified classical inputs, not independently audited or owner-checked; no novelty claim.

Dependencies: 26; Ringel's ordinary AR vertex-quotient reduction,
Happel–Vossieck's structural theorem, and elementary Kronecker modules.

### 38. Accessibility lifts through full corners

Status: proved/agent

Statement: For a finite-dimensional basic algebra A over an algebraically closed field and an idempotent e given by a sum of primitive idempotents, intermediate extension from eAe to A preserves accessibility and does not decrease length. An accessible module of length n in eAe implies one of length n in A.

Evidence:

- [Intermediate extension and interpolation](notes/2026-12-16-000019-corners-integer-gradings-and-schurian-accessibility.md), Section 1. Constructing-agent proof without independent audit.

Dependencies: none.

### 39. Extremal reduction for accessible lengths

Status: proved/agent

Statement: Fix n>1 and a class of basic finite-dimensional algebras over an algebraically closed field closed under full corners, quotients and finite full subcategories of integer grading covers. If any member has an indecomposable of length at least n and no accessible one of length n, some such connected member has at most (n−1)+(n−1)³ vertices, every proper corner and proper quotient has all indecomposables shorter than n, and every integer grading with homogeneous primitive identities is given by differences of vertex weights.

Evidence:

- [Extremal choice and graded pushdown](notes/2026-12-16-000019-corners-integer-gradings-and-schurian-accessibility.md), Section 2. Constructing-agent proof without independent audit.

Dependencies: 15, 38.

### 40. Accessibility with restrictions on primitive corners

Status: proved/agent

Statement: For basic finite-dimensional algebras over an algebraically closed field in any characteristic, existence of an indecomposable of length ≥n implies existence of an accessible indecomposable of length n, for every n≥1, under either of the following hypotheses. All off-diagonal primitive corners have dimension ≤1, or all diagonal corners have dimension ≤3 and the off-diagonal corners between two vertices with nonscalar diagonals have dimension ≤1. This holds independently of the general mild-algebra covering theorems.

Evidence:

- [Single-source degree count](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-002747-counting-degree-equations.md) replaces arbitrary vertex reattachment in both notes below. Constructing-agent proof without independent audit.
- [Schurian case](notes/2026-12-16-000019-corners-integer-gradings-and-schurian-accessibility.md), Section 4 after separation and Section 5 for inputs.
- [Bases beyond the Schurian case](notes/2026-12-16-002416-extending-gradings-beyond-schurian-algebras.md), extremal setup and basis constructions only.

Dependencies: 39, Ringel's nondistributive construction, separation theorem, Happel–Vossieck structural theorem, Dräxler's directed and Bongartz's tame concealed extension theorems.
