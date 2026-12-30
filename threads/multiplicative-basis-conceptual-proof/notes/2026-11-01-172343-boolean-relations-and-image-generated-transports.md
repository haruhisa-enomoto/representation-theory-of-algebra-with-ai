# Boolean relations and arbitrary-rank transports with generated images

Date: 2026-11-01T17:23:43+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No computational or novelty claim.

## 1. Scope and the new obstruction

Let k be algebraically closed of characteristic two, P a finite poset,
B=I(P,k), and M a finite-dimensional right B-module. Write its fibers and
transports as V_x and T_xy:V_x→V_y, with T_yz T_xy=T_xz, and put

    A(P,M) = [ k  M ]
             [ 0  B ].

The transports may have arbitrary ranks. This note gives an exact criterion
under two restrictions: projective monodromy of invertible transports is
trivial, and every noninvertible image lies in the span of the incoming lines
defined below. Neither restriction follows from normedness in general.
Failure of a scope restriction is therefore not a nonexistence test.

The rank-one criterion uses binary normalization of the observed functional
lines. For a higher-rank map, this does not suffice: two distinct output
rows must never both take value one on a source basis vector. Boolean
relations express these exclusions. Their ideal must contain no nonzero
linear observed form. The resulting criterion does not choose unknown
bases or an auxiliary tensor product; its finite algebra is constructed
from the observed rows. It is a proper-class result, not a solution of the
full characterization goal.

## 2. Intrinsic incoming lines and scalar monodromy

Form the undirected graph of invertible transports between nonzero fibers.
At each component C choose a base fiber V_C and a spanning tree. Actual
transports along the tree, inverted when needed, give maps τ_x:V_C→V_x.
The first scope hypothesis is

    τ_y⁻¹ T_xy τ_x = a_xy 1_VC,  a_xy∈k×,
                       whenever T_xy is invertible.             (2.1)

It says exactly that projective monodromy is trivial and is independent
of the tree. Scalars need not have finite order. Every tree edge has a_xy=1.
Zero fibers are kept separately; their incident maps have no nonzero rows.

Seed a family I_x of lines with the images of all rank-one noninvertible
transports ending at x and with V_x itself whenever dim V_x=1. Close these
families under forward transport by every T_xy, omitting zero images, and
under inverse transport by every invertible T_xy. If distinct lines in any
I_x are dependent, reject normedness. This closure process is finite as a
test: each new independent line increases the cardinality up to dim V_x;
any further distinct line gives dependence. There are finitely many maps
to apply at each stage.

Every normed basis contains these lines as basis lines. The initial
rank-one images and one-dimensional fibers have that property. A map
taking basis vectors to basis vectors or zero preserves it forward, and
an invertible such map permutes the basis. Dependence therefore obstructs
normedness, irrespective of the scope hypotheses.

After this test passes, (2.1) and the closure identify I_x with a single
family I_C in V_C. Put W_x=Σ_{l∈I_x}l. The second scope hypothesis is

    Im T_xy ⊆ W_y  for every noninvertible T_xy.                 (2.2)

This does not require W_y=V_y. Nor does it assume that Im T_xy is spanned
by a subset of I_y. The criterion will enforce that latter condition
whenever it is needed. Images outside W_y leave the scope of this theorem.

Choose w_Cl∈l\{0} for l∈I_C and put w_xl=τ_x w_Cl. Under (2.2), each
nonzero noninvertible map, from C to D, has a unique expansion

    τ_y⁻¹ T_xy τ_x(v) = Σ_{l∈I_D} f_xy,l(v) w_Dl.                (2.3)

Omit zero rows. Rows remain indexed by their occurrences e=(xy,l), even
when their functional lines agree. At C let S_C⊆V_C* be their k-span.
There is no assumption that S_C=V_C*.

## 3. Binary normalization and an intrinsic Boolean test

Require the indexed row matroid at each C to be binary. Equivalently its
circuit-relation space H_circ(N_C;F₂) has dimension rank N_C. The
[rank-one note](2026-11-01-152421-binary-circuit-homology-and-rank-one-transports.md),
§2, proves the precise classical facts used here: there are scalars d_e≠0
such that r_e=d_e f_e span an F₂-form Ω_C of S_C, and all binary
normalizations differ by one scalar per matroid component. Thus write

    Ω_C = ⊕_a Ω_Ca,      Ω_C,α = ⊕_a α_Ca Ω_Ca,
    U_C = Hom_F₂(Ω_C,F₂).                                      (3.1)

For every noninvertible map with source in C, consider the F₂-linear map

    B_xy:U_C→F₂^{I_D},      u↦(r_xy,l(u))_l,                    (3.2)

where zero rows give zero coordinates. Define the finite subset

    E_C={u∈U_C : B_xy(u) is zero or a standard coordinate vector
                      for every noninvertible map from C}.     (3.3)

It contains zero. The new test is

    span_F₂ E_C = U_C.                                         (3.4)

This is a rank test on the points satisfying explicit quadratic equations,
not an existential selection of a basis of V_C. It can equivalently be
stated without naming the points. Define the Boolean algebra

    R_C=Sym_F₂(Ω_C)/(z²−z : z∈Ω_C).

Let J_C be the ideal generated by r_xy,l r_xy,m for all distinct nonzero
rows l,m of the same map. The natural linear inclusion Ω_C→R_C gives
the equivalent test

    J_C∩Ω_C=0.                                                 (3.5)

Here the intersection refers to the embedded linear subspace, not a graded
piece: the Boolean relations are not homogeneous.

To prove equivalence, choose a basis z_1,...,z_r of Ω_C solely to write
coordinates. Evaluation identifies R_C with all F₂-valued functions on
U_C. Square-free monomials span and there are 2^r of them; the polynomials
∏_i(1+z_i+u_i), u∈F₂^r, give the delta functions, proving the
identification. In this product of copies of F₂, J_C consists exactly
of the functions vanishing on the common zero locus E_C. Indeed at any
point outside E_C one generator is one, so its product with the delta
function gives that delta function in J_C. Consequently J_C∩Ω_C is
the annihilator of span E_C. This proves (3.4)⇔(3.5).

An empty row family gives Ω_C=U_C=0 and a vacuous test. For rank-one
noninvertible maps, each row group has size one and J_C=0; this explains
why the condition was absent in the rank-one theorem.

## 4. The scalar system and exact criterion

The unknowns are nonzero scalars q_Cl for incoming lines, α_Ca for row
matroid components, and s_xy for every strict incidence relation. Impose

    q_Cl α_C,a(e) d_e f_e(w_Cl)=1
              whenever e is at C and f_e(w_Cl)≠0;              (4.1)

    s_xy=q_Dl α_C,a(e) d_e
              for each nonzero row e=(xy,l) in (2.3);          (4.2)

    s_xy a_xy=1  for invertible transports;                    (4.3)

    s_xy s_yz=s_xz  for every strict triple x<y<z.              (4.4)

Equation (4.4) is retained even if one or more module maps are zero.
The incidence vectors still multiply nontrivially in B. No equation
(4.2) is imposed on a zero map. At zero fibers there are no q or α
variables, but incidence scalars remain.

This is a finite monomial system with given nonzero constants. It is
solvable exactly when, for every integer relation among its exponent
vectors, the same product of constants is one. Indeed these relations
say that the assignments define a character on the subgroup of the free
exponent lattice generated by the equations. This character extends to
the entire lattice because k× is divisible. This also covers equations
with no variable after cancellation.

### Theorem 4.1

Assume (2.1). If incoming closure gives dependence, A(P,M) has no normed
multiplicative basis. Otherwise assume (2.2). Then A(P,M) has a normed
multiplicative basis if and only if all row matroids are binary, all tests
(3.5) hold, and (4.1)–(4.4) have a solution.

The criterion is independent of the trees, incoming vector representatives,
and reference binary normalizations. It allows arbitrary poset height,
arbitrary ranks, and unobserved directions in both sources and targets.

**Necessity.** Conjugate the primitive idempotents of a normed basis to the
displayed ones. Each incidence corner is one-dimensional, so its basis
element is s_xy b_xy and multiplication gives (4.4). The bases of V_x
are carried to basis elements or zero by s_xy T_xy.

Rescale the entire basis at each fiber to make s_xy=1 on the chosen
invertible trees; update every incidence scalar by the corresponding
vertex ratio, preserving (4.4). In base coordinates all those bases now
agree on each component. A remaining invertible transport is a_xy times
the identity. If s_xy a_xy times the identity permutes a finite vector
basis, its scalar must equal one: the unique basis vector on each basis
line is fixed. This proves (4.3).

The incoming closure consists of actual basis lines, so the basis vector
on l is q_Cl w_Cl for some q_Cl. Relative to those vectors, row e of
s_xy T_xy is (s_xy/q_Dl)f_e. It takes only values zero and one on
the source basis. All these normalized forms together have a binary
matroid and form an F₂-form of S_C. By binary normalization uniqueness,
they equal α_C,a(e) d_e f_e for suitable α. This proves (4.1) and
(4.2). Moreover every source basis vector has at most one nonzero row
value in any one map. Its evaluation vector belongs to E_C under the
identification in (3.1). Since the source basis spans and the evaluation
map onto k⊗U_C is surjective, E_C spans k⊗U_C. Its entries are in
F₂, so its rank is unchanged by scalar extension and (3.4) holds.

**Sufficiency.** Solve (4.1)–(4.4). For each C use the isomorphism
Ω_C→Ω_C,α that multiplies component a by α_Ca to define the
surjective evaluation map

    π_C:V_C→k⊗_F₂ U_C,
    π_C(v)(r)=α_Ca r(v) for r∈Ω_Ca.                            (4.5)

Its kernel is the annihilator of S_C. Let

    D_C={q_Cl w_Cl:l∈I_C},       X_C=π_C⁻¹(E_C).

The set D_C is independent. Equation (4.1) says that its evaluations
on all normalized rows are binary, so π_C(D_C)⊆U_C. Incoming
closure says T_xy(w_Cl) is zero or lies on one incoming target line.
Thus in (2.3) at most one row is nonzero on each element of D_C,
and π_C(D_C)⊆E_C. Hence D_C⊆X_C.

By (3.4), X_C spans V_C: lift a spanning set of E_C through π_C
and add a basis of ker π_C, which lies in X_C because 0∈E_C.
Every independent subset of a spanning set extends to a basis chosen
from that set. Extend D_C to such a k-basis of V_C and transport
it through τ_x to all fibers in C. This argument also works when
S_C=0 or W_C=0; it needs no chosen complement compatible with any map.

Equation (4.3) makes every scaled invertible transport the identity in
these coordinates. For a noninvertible transport, its image lies in W_y,
whose prescribed basis vectors are retained in the chosen target basis.
For e=(xy,l), its coefficient relative to q_Dl w_Dl is

    (s_xy/q_Dl)f_e = α_C,a(e) d_e f_e.

Because source basis vectors lie in X_C, all these coefficients are
zero or one and at most one per map is one. Thus every scaled transport
takes a basis vector to a basis vector or zero. Along with (4.4), this
gives a multiplicative basis of A.

Finally it is normed. Each radical-power corner of the incidence algebra
is either its whole one-dimensional corner or zero. At a corner from the
new vertex, a radical power is a sum of images of composite transports
along sufficiently long strict chains. Each such image is spanned by a
subset of the chosen basis. Their sum is therefore coordinate as well.
All powers of the radical are adapted to the constructed basis. □

Both implications apply for every temporary choice in the construction,
which proves choice independence. The proof gives a finite recognition
procedure, not a polynomial-time complexity bound.

## 5. An intermediate-rank obstruction invisible to the earlier tests

Let P have three minimal vertices c,u_1,u_2 and three maximal vertices
y_1,y_2,y_3, with every minimal vertex below every maximal vertex. There
are no strict triples. Set V_c=k³ with coordinate forms x,y,z,
V_u1=V_u2=k, and V_yi=k². Map u_1 to the first coordinate vector of
every V_yi and u_2 to the second. For the three maps out of c take

    T_1=(x,y),       T_2=(x,x+y),       T_3=(y,z).                (5.1)

All three have rank two, strictly between zero and dim V_c. Their common
kernel is zero. All noninvertible target images lie in the span of the
two independent forced incoming lines. There are no invertible edges.
The row matroid at c is represented by x,y,x,x+y,y,z over F₂; the
other nonempty row matroids have rank one. All reference scalars and all
unknowns in (4.1)–(4.4) may be set to one. Thus incoming independence,
binary dependence and the entire scalar system pass.

The Boolean ideal at c, however, contains xy and x(x+y). Since x²=x,

    xy+x(x+y)=x.

It therefore contains a nonzero linear form. Equivalently the allowed
patterns are 000,010,001, whose span is the plane x=0; no set of
admissible vectors can span the source. Theorem 4.1 proves nonnormedness.

The incidence algebra has dimension 6+9=15 and M has dimension
3+1+1+2+2+2=11. Thus A has dimension 27. This is a symbolic
counterexample to omitting (3.5) from Theorem 4.1, not a computational
claim and not a proposed new minimal example.

For comparison, use only two maximal vertices and replace the source maps
by (x+y,z) and (x,y+z), keeping the same two incoming coordinate lines
at each target. The three standard source vectors are admissible and
span. Standard bases everywhere give a normed example of dimension
1+(5+6)+(3+1+1+2+2)=21 with genuine rank-two noninjective maps.

## 6. Classical ingredients and remaining scope

The circuit-homology and binary projective-uniqueness ingredients are
compared with precise primary sources in the rank-one note, §8. They are
used unchanged here. The Boolean-function algebra is also classical.
After a local catalog search for Boolean functions returned no match,
the author-hosted chapter by Claude Carlet, *Boolean Functions for
Cryptography and Error Correcting Codes*, §2.1, pp. 9–11, was consulted:
<https://www.math.univ-paris13.fr/~carlet/chap-fcts-Bool-corr.pdf>.
It establishes the unique square-free polynomial representation of
Boolean functions. Its web-readable original text was inspected; no
local source derivative or independent page-image check was produced.
The direct delta-function proof in §3 makes the algebraic step
self-contained. The chapter is a precedent for that representation,
not for the normed-basis criterion. No exact prior theorem for the entire
criterion has been identified and no novelty claim is made.

The new ingredient relative to the rank-one work is the common-zero-locus
test for grouped rows. It uses a fixed finite algebra of functions on
the observed binary dual; it does not introduce a coefficient algebra
of prescribed dimension whose primitive idempotents are the sought basis.
The basis is constructed only after the finite rank test has passed.

Without (2.2), incoming lines need not determine the individual rows of a
higher-rank map. With nontrivial projective monodromy, an admissible
spanning set need not extend to a permutation basis. The following local
example makes this second obstruction precise, even for odd-order monodromy
and full observation.

Let G=C₃ act by cyclic coordinate permutation on U=F₂³. Write x,y,z
for its coordinate forms and L=x+y+z. Impose the row exclusions

    L(x+y)=L(y+z)=L(z+x)=0.

Their common zero locus is

    E=ker L ∪ F₂(1,1,1)
     ={000,110,101,011,111}.

It spans U, so the Boolean ideal has zero linear intersection. However
its nonzero G-orbits are {111} and {110,101,011}, the latter being
linearly dependent. No union of these orbits is a basis. Thus U is
itself a permutation module and E is an invariant spanning set, yet
E contains no permutation basis. After extension to k the same statement
holds: the permitted vectors still have these binary evaluation patterns.
This is a counterexample to the proposed local extension lemma with only
a spanning test; it is not asserted here as a separately realized poset
diagram. Adding binary translates of the rows preserves this E.

Outside characteristic two, binary normalization does not recognize the
permissible 0–1 configurations. General algebras also have
higher-dimensional incidence corners absent from this presentation.
None of these remaining cases is decided by this note.

## Canonical implications

- Add the exact image-generated arbitrary-rank criterion as Claim 109.
- Retain Claim 108: it allows arbitrary projective monodromy and has
  independently useful Ext-kernel recognition, outside this theorem.
- Retain Claim 106 for its circuit-homology mechanism, simpler two-level
  specialization and the other-characteristic boundary; its pure rank-one
  characteristic-two existence statement is also covered here.
- The full intrinsic characterization remains open. The new obstruction
  shows why binary row dependence and scalar equations alone do not
  extend from rank one to intermediate rank.
