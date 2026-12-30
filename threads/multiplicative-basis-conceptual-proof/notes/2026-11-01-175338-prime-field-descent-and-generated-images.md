# Prime-field descent and generated images in positive characteristic

Date: 2026-11-01T17:53:38+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No computational or novelty claim.

## 1. Scope

The [orbit-prescription theorem](2026-11-01-173232-orbit-prescriptions-and-generated-image-recognition.md)
recognizes diagrams with generated images in characteristic two. Its
relative extension theorem already works over every finite field. The
remaining characteristic-two ingredients are binary normalization, the
automatic zero-or-one nature of binary evaluations, and the sufficiency
of Plücker support in comparing finite-field restriction images.

This note replaces those ingredients and obtains the generated-image
criterion in every positive characteristic. The replacements are projective
descent to the prime field, finite choices of row units and explicit
zero-or-one equations, and full finite-field Plücker ratios. The test
uses the actual configuration, not only its matroid.

Throughout the application, k is algebraically closed of characteristic
p>0 and F=F_p. The algebra is A(P,M)=[k M;0 I(P,k)] for a finite
poset P and a finite-dimensional right-module diagram M. The
generated-image hypothesis remains. The full characterization stays open.

## 2. Projective descent of an observed configuration

The following lemma holds for every field extension k/F. Let f_e,
e∈D, be nonzero vectors spanning a k-space S. A projective
F-normalization means scalars d_e∈k× such that the vectors d_e f_e
span an F-form Ω of S. Repeated lines are permitted.

Choose a matroid basis B⊆D and write

    f_e=Σ_{b∈B} a_be f_b for e∉B.

Form the bipartite support graph on B and D\B, with edges where
a_be≠0. Scale vectors and basis vectors so that entries on a spanning
forest are one. The transformed entries are

    a'_be=d_e a_be/d_b.                                        (2.1)

### Lemma 2.1

A projective F-normalization exists if and only if every nonzero entry
of this forest-normalized matrix lies in F×. When it exists, fix one
normalization r_e=d_e f_e and decompose Ω=⊕_a Ω_a by matroid
components. Every other normalization has exactly the form

    r'_e=α_a u_e r_e,       e∈a,
    α_a∈k×,       u_e∈F×.                                     (2.2)

Its F-form is ⊕_a α_a Ω_a. This concerns the given realization;
it is not uniqueness of all representations of an abstract matroid.

**Proof.** Forest entries are normalized by successively removing a leaf
and choosing its scalar. If all other entries lie in F, the normalized
basis vectors have F-span Ω containing all normalized f_e.

Conversely, start from an F-normalization and normalize its forest using
only F× factors. Any two matrices obtained by scaling the original
vectors, with the same forest entries one, coincide: the ratios of their
scalings are constant on each connected component of the graph. They
therefore give identical ratios in (2.1) on every edge. The original
forest normalization must have all entries in F.

For two F-normalizations, the ratios d'_e/d_e and d'_b/d_b differ
by an element of F× along each edge. Their cosets in k×/F× thus
agree on each graph component. These are the matroid components: every
edge belongs to the fundamental circuit of its nonbasis column, whereas
different graph components have disjoint basis supports and direct-sum
spans. Isolated basis vertices give coloop components. Choose α_a in
the common coset; the remaining ratios lie in F×, proving (2.2).
Conversely all the choices in (2.2) remain F-normalizations. □

For F=F_p, a coefficient is tested by c^p=c. The nonforest entries
are alternating products around support cycles; they retain projective
position. For F₂ the test is equivalent to the binary matroid criterion
in the rank-one note. For larger prime fields, dependence data alone
does not determine these coefficients.

## 3. Equivariant normalization with finite row-unit choices

Let a finite group H act on S and permute the observed lines. After
Lemma 2.1, use one reference representative on each distinct line and write

    h⋅r_e=t_he r_he.

Actual row occurrences on the same line receive the scalar normalizing
them to that representative. A permutation basis of an ambient module
would make every normalized row a nonzero zero-or-one vector. Two such
vectors on the same k-line are equal. Consequently the correctly
normalized representatives must be permuted exactly by H.

Enumerate the finitely many choices u_e∈F× and impose

    α_a u_e t_he=α_h(a) u_he                                   (3.1)

for group generators and all observed lines e in component a. This is
a monomial system in α. A solution gives representatives
r'_e=α_a u_e r_e permuted exactly by H. Necessity follows from
(2.2); sufficiency for this normalization assertion follows from (3.1).

For each successful finite unit branch choose one solution and absorb
it into the reference representatives. Their F-span Ω is H-stable.
For that branch, every remaining equivariant normalization is

    Ω_θ=⊕_A θ_A Ω_A,                                          (3.2)

where A ranges over H-orbits of matroid components: ratios of two
solutions of (3.1) are constant along those orbits. Each Ω_A is an
FH-submodule. Different unit branches need not be disjoint.

## 4. Admissible patterns and polynomial relations

Rows are grouped by the original noninvertible maps. For a successful
equivariant reference normalization put U=Hom_F(Ω,F) and define E⊆U by

    u(r_e)∈{0,1} for every observed line e;
    u(h⋅r_xy,l)u(h⋅r_xy,m)=0
       for all h∈H and distinct rows l,m of the same map.        (4.1)

This is H-invariant and contains zero. The first condition is essential
for p>2. Choosing a matroid basis among the r_e shows that
|E|≤2^(dim_F Ω): its zero-or-one values on that basis determine u.

For an incoming vector β_l w_l, the required normalized values are
one exactly where f_e(w_l)≠0. Prescribe these values on the generators
r_e and check that they extend to an element of E. Under identification
(3.2) this prescription is independent of θ and β. Its actual
realization is imposed by the evaluation equations below.

For trivial H define

    R_F(Ω)=Sym_F(Ω)/(z^p−z:z∈Ω),
    J=(r_e²−r_e for all observed e;
                   r_xy,l r_xy,m for distinct rows of a map).   (4.2)

Then

    span_F E=U  ⇔  J∩Ω=0.                                    (4.3)

Indeed evaluation identifies R_F(Ω) with all F-valued functions on U.
In coordinates z_1,...,z_r, reduction gives dimension at most p^r,
and the p^r delta polynomials

    ∏_i [1−(z_i−a_i)^(p−1)],       a∈F^r,

give every point indicator. The ideal J consists exactly of functions
vanishing on its common zero locus E: outside E, a generator is nonzero,
so multiplying it by its inverse value and the point indicator puts
that indicator in J. The intersection J∩Ω is therefore the annihilator
of span E. For p=2, the generators r_e²−r_e already vanish in R_F(Ω),
recovering the Boolean criterion.

## 5. Ext kernels require full Plücker ratios

Use the relative orbit-prescription theorem with H finite, V a kH-module,
D an independent permuted set, W=kD, a split sequence
0→W→V→Q→0 and an actual permutation quotient Q. The observed form
Ω⊂V* spans S and evaluates in F on D. Put

    R_K=ker[Hom_kH(S,k[H/K])→Ext¹_kH(V*/S,k[H/K])].

Enumerate finite H-sets X=D⊔X' with kX'≅Q and H-maps a:X→E
extending incoming evaluations. Define

    j_a:Ω→(FX)*,       j_a(r)(x)=a(x)(r),
    R_K(a)=im[Hom_FH((FX)*,F[H/K])→Hom_FH(Ω,F[H/K])].

The relative theorem, proved for every finite field, says that these
prescriptions are realized by a permutation basis fixing D precisely when

    R_K=k⊗R_K(a) for every K≤H,                                (5.1)

with the observed form identified correctly. This retains the canonical
connecting maps and their kernels, not merely dimensions.

Choose an F-basis of Hom_FH(Ω,F[H/K]) respecting the Ω_A summands
in (3.2). Let P_K,J be the Plücker coordinates of R_K and Q_K,J
those of R_K(a). Let w_A(J) count the coordinates from summand A
used in J. For Ω_θ, equality (5.1) holds exactly when dimensions
and nonzero-coordinate supports agree and, at a common nonzero pivot J_0,

    ∏_A θ_A^{w_A(J)−w_A(J0)}
       = Q_K,J P_K,J0 / (Q_K,J0 P_K,J)                         (5.2)

for every nonzero coordinate. Precomposing restriction with component
scaling multiplies P_K,J by ∏θ_A^{w_A(J)}. Equality of projective
exterior vectors is equality of subspaces, proving the assertion.

The Q_K,J belong to F but need not be zero or one. Different finite
prescriptions can therefore give different constants in (5.2). There
is one monomial system per finite candidate, rather than a
candidate-independent support test. Rank-zero spaces use their unique
exterior coordinate one.

## 6. Recognition in every positive characteristic

For each component C of the positive-dimensional invertible transports,
choose a base fiber and actual tree maps τ_x. Write

    A_xy=τ_y⁻¹T_xyτ_x,
    λ_xy^{d_C}=det A_xy,       h_xy=λ_xy⁻¹A_xy,

with λ_xy=1 on tree edges. Let H_C be generated by the h_xy and
the scalar matrices μ_dC(k). The all-characteristic argument in the
[kernel-saturation note](2026-11-01-174314-forced-kernel-saturation-and-injective-quotients.md),
Lemma 5.1, gives the necessary finite bound and character candidates

    |H_C|≤d_C d_C!,
    χ_C:H_C→μ_2dC(k),       χ_C(ζI)=ζ⁻¹.                       (6.1)

Seed incoming lines with rank-one noninvertible images and one-dimensional
fibers; close under all forward and inverse invertible transports.
Dependent lines obstruct normedness. After this test passes, let W_x
be their span and impose the scope hypothesis

    Im T_xy⊆W_y for every noninvertible map.                    (6.2)

Failure of (6.2) is outside scope, not a nonexistence certificate.

For each character choice require incoming stabilizers to act trivially
under χ_C(h)h, the sequence 0→W_C→V_C→Q_C→0 to split, and
Q_C to be an actual permutation module. Choose equivariant incoming
vectors w_Cl. Expand each noninvertible map from C to D as

    τ_y⁻¹T_xyτ_x(v)=Σ_l f_xy,l(v)w_Dl.                          (6.3)

Close nonzero row lines under the twisted contragredient action and
test projective F-descent by Lemma 2.1. For each successful finite
row-unit branch of §3, fix equivariant representatives r_e=d_e f_e
with remaining scalings θ_CA as in (3.2). Actual row occurrences
on the same line use the same representative.

Form E_C and incoming prescriptions by §4. Enumerate the finite orbit
prescriptions of §5 with the required dimensions and Plücker supports.
For each collection of candidates, impose (5.2) and

    θ_C,A(e) β_C,o(l) d_e f_e(w_Cl)=1
                              for all nonzero evaluations;    (6.4)
    s_xy=β_D,o(l) θ_C,A(e) d_e
                              for actual row e=(xy,l);        (6.5)
    s_xy λ_xy=χ_C(h_xy)        for invertible maps;              (6.6)
    s_xy s_yz=s_xz            for all strict triples.           (6.7)

Zero maps have no row equation but still occur in (6.7). Each branch
is one monomial system in nonzero θ,β,s. It is solvable exactly
when the constants multiply to one on every integer relation among its
exponent vectors, by divisibility of k×. Equations (3.1) have the same
kind of test before the branch is normalized.

### Theorem 6.1

Let k be algebraically closed of characteristic p>0. Under (6.2),
after the necessary incoming-line tests, A(P,M) has a normed
multiplicative basis if and only if some finite group-character,
row-unit and orbit-prescription choices pass all the tests and equations
above. Ranks, projective monodromy, kernel dimensions and poset height
are unrestricted within this scope. Zero fibers and scalar twists are
allowed. No spanning or projectivity hypothesis is imposed.

**Necessity.** A normed basis gives pointed scaled transports, hence
the groups and characters (6.1). Incoming lines are basis lines and
span a split permutation submodule with permutation quotient. Each
normalized row and its H_C-translates have zero-or-one entries.
Their F-span has dimension equal to their k-span, since F-matrix
ranks are unchanged by extension of scalars. Thus the configuration
has a projective F-normalization. Lemma 2.1 and §3 put it in an
enumerated finite row-unit branch with the remaining component scales.

The actual basis evaluations lie in E_C and give a finite prescription.
The relative theorem gives (5.1), hence (5.2). Incoming evaluations,
map coefficients and incidence multiplication give (6.4)–(6.7).
Some branch therefore passes.

**Sufficiency.** Solve a successful branch. The vectors
D_C={β_C,o(l)w_Cl} are independent and H_C-permuted. Equations
(6.4) give their prescribed Ω_C,θ-evaluations. Equations (5.2)
give the exact equalities (5.1), so the relative extension theorem
supplies a permutation basis containing D_C with evaluations in E_C.
Transport it along the trees. Equation (6.6) makes scaled invertible
maps permutations. For a noninvertible map, (6.2) puts its image in
the prescribed target span; (6.5) identifies its coefficients with
the normalized evaluations; and (4.1) makes them zero or one, with
at most one nonzero output per source basis vector.

The incidence equations give a multiplicative basis. Images of
composites are coordinate, and their sums give all radical-power
corners from the new vertex. Incidence corners are already adapted,
so the basis is normed. Both directions prove choice independence. □

### Corollary 6.2: trivial projective monodromy

In the same generated-image class, suppose projective invertible
monodromy is trivial. Replace the group and orbit-prescription step
by J∩Ω_C=0 from (4.2) for some finite row-unit choice, together
with the incoming and transport scalar equations. These conditions
are necessary and sufficient in every positive characteristic.

**Proof.** Normalize invertible maps to identities, retaining their
equations s_xy a_xy=1. For a row-unit branch and a scalar solution,
evaluation gives a surjection π_C:V_C→k⊗U_C whose inverse image
of E_C contains the prescribed independent incoming vectors. By
(4.3), this inverse image spans V_C: lift a spanning set of E_C
and add ker π_C, since zero belongs to E_C. Extend the prescribed
independent subset to a basis inside that spanning set. The scalar
equations make all map coefficients the zero-or-one evaluations.
The proof of the Boolean criterion applies unchanged; necessity follows
by evaluating a normed basis. □

This includes all rank-at-most-one diagrams, with finite row-unit
branching. Only in characteristic two is the polynomial test automatic
for one-row maps.

## 7. A projective-position boundary

Consider the rank-one outward star with source k³ and rows

    x, y, x+y, z, x+t y+z,       t≠0,1.

Choose the matroid basis x,y,z. The other supports are {x,y} and
{x,y,z}; the unique support cycle has alternating product t.
Lemma 2.1 gives projective F_p-descent exactly when t∈F_p.

This is insufficient alone. Over an algebraic closure of F_7, both
t=2 and t=3 pass descent. The exact harmonic criterion proved in the
[rank-one note](2026-11-01-152421-binary-circuit-homology-and-rank-one-transports.md),
§6, is (t+1)(t−2)(2t−1)=0. Thus t=2 is normed and t=3 is not.
The finite row-unit and zero-or-one tests retain this distinction.
No new computation or independent audit of that recorded proof was performed.

## 8. Precedents and remaining scope

Support-forest normalization is classical. After a local catalog check,
the existing versioned source of Rhiannon Hall, Dillon Mayhew and
Stefan H. M. van Zwam, *The excluded minors for near-regular matroids*,
[arXiv:0902.2071v3](https://arxiv.org/abs/0902.2071v3), was consulted.
The local source
references/items/arxiv/0902.2071v3/source/NearRegularV11.tex,
lines 489–535, Lemma bipproperties, identifies the support graph and
allows arbitrary nonzero forest-edge values by row and column scaling;
the next paragraph defines forest normalization. These precise facts
give the classical mechanism. Lemma 2.1 supplies the field-descent
and residual-scaling argument used here, without asserting projective
uniqueness for general abstract matroids.

The finite-function algebra in §4 is proved directly. The relative
Hom→Ext¹ criterion is the preceding finite-field theorem, using the
classical permutation-generator category of Yoshida with source comparison
there. Odd characteristic requires the full Plücker ratios (5.2);
support alone loses their nontrivial prime-field values. No exact
published counterpart of the complete criterion was established and
no novelty claim is made.

Characteristic zero remains outside Theorem 6.1. Lemma 2.1 applies
with F=Q, and zero-or-one evaluations still form a finite set once
normalized rows are fixed, but the residual choices Q× are infinite.
They have not been eliminated here. Images beyond the forced-line
span and general composition corners outside incidence extensions
also remain unresolved. The full goal stays active.

## Canonical implications

- Strengthen Claim 108 to every positive characteristic, replacing
  binary normalization by prime-field descent and finite row units,
  and retaining full Plücker ratios per candidate.
- Strengthen Claim 109 to the finite-field polynomial ideal criterion
  in every positive characteristic; retain its simpler Boolean form.
- Retain Claim 106 for its circuit-homology shortcut, simple two-level
  criterion and harmonic dependence-data boundary. That boundary
  does not exclude recognition using actual projective data.
- No full-scope or characteristic-zero generated-image characterization
  is completed by this note.
