Date: 2026-09-20T17:04:54+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side checks without an independent audit; the general loop-free standardness target remains open in this route

# Ordinary zero pairs and cycles of mixed contours

The remaining characteristic-two obstruction can be reduced substantially
further. Every active zero-product equation is an equation on two adjacent
ordinary arrows, and these pairs form a matching. After the known nondeep
return blocks are removed, the only additional relations are the weights of
certain oriented cycles assembled from mixed essential contours. This proves
return detection whenever the contour/zero-pair graph has no cycle, and also
whenever there are no pure all-B essential contours.

The unrestricted conclusion still requires a geometric restriction on the
integral weights of those selected cycles. Their disjoint arrow supports do
not alone establish primitivity after the pure-contour relations are imposed.

## 1. Conventions and retained inputs

Work with a normalized categorical companion A0=kP of finite representation
type over an algebraically closed field. Products are left to right. Fix a
positive primitive fine character χ. At a supporting vertex x, q_x is its
local radical generator of character χ, with nilpotence index N_x; elsewhere
put q_x=0. A whole ray generates its endpoint Hom bimodule. A χ-shiftable
nonidentity ray has type L, R or B according as its successor is obtained
only at the source, only at the target, or at both; the B actions agree.

The structural arguments below work in every characteristic. Cohomological
statements concern a characteristic-two companion and its normed F2 model.
Let G_χ impose the nonzero-product coefficient equations and H_χ impose all
derivation equations, as in the
[full derivation splitting](2026-09-20-163112-full-derivation-blocks-and-disjoint-mixed-contour-branches.md).
An active zero pair r:u→x, s:x→v satisfies rs=0 and r q_x s≠0.
Its equation in H_χ is [r]+[s]=0.

We retain the existing product masks, homogeneous ray cancellation, whole
factor extraction, primitive reverses of whole B rays with a nonzero reverse
product, and the first-insertion theorem: active zero-pair inputs are whole
of types R,L. For the global reduction we also retain the essential-contour
alternatives, cubic presentation, and the preceding disjointness of mixed
all-B branches. The specific uses and the additional older weight calculation
are identified below. No singular-path normalization theorem is assumed.

## 2. A coefficient projection test

We use the following elementary test for the two small source categories
below. Let T be an oriented tree path category, possibly with specified
monomial zero paths. Assign its vertices to labelled copies of objects of
A0 and its arrows to homogeneous rays. Suppose its zero paths map to zero
and all its nonzero paths map to nonzero rays. Let E have those labelled
objects and the full A0 Hom spaces. It is Morita equivalent to a full
corner of A0 and hence has finite representation type.

Each Hom of T has dimension at most one. Project each E Hom to the
coefficient of its selected T path, or to zero when that Hom of T is zero.
This projection is a T-bimodule map if the following factorizations are
excluded:

* an image of a nonzero path w factors through the image of an outgoing
  source arrow at the same initial vertex, although w starts with a
  different arrow;
* the dual factorization at the terminal vertex.

Only the branching vertices need checking. Indeed, if w starts with the
specified arrow, nonzero homogeneous cancellation says that the coefficient
at w is exactly the coefficient at its remaining path. The normed ray basis
has at most one ray of a prescribed weight in a fixed Hom. A zero source
path gives zero on both sides. Identity outputs are excluded by positivity.
These observations prove bilinearity for one arrow action, hence for all
T actions. They also apply when underlying objects repeat among the labels.

The retraction splits every T-module M off the restriction of M⊗_T E.
Induction, restriction and Krull–Schmidt therefore transfer finite
representation type from E to T. This is the elementary
[projection argument](2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md),
with its coefficient checks made explicit for the present sources.

## 3. An active zero cannot have a two-sided interior

**Lemma.** Let r:b→c and s:d→a be ordinary arrows of types R,L,
respectively. There is no nonidentity B ray u:c→d satisfying

    r u s=0,       r q_c u s≠0.

**Proof.** The two cuts of this active zero give whole χ-shiftable rays
ru and us. In particular u is whole and c≠d. Write q_c=σ and q_d=ρ;
then σu=uρ, and rσus=ruρs≠0. Wholeness makes b,c,d distinct and
c,d,a distinct. The outer objects b,a may coincide.

Suppose first that u has a nonzero reverse product. The primitive-return
lemma supplies a whole ray h:d→c with uh=σ and hu=ρ. Use the six labelled
objects and the following tree, whose arrows have the indicated images:

    c1 --u--> d0 --s--> a
               |
               h
               v
     b --r--> c0 --u--> d1.

All its paths have nonzero images: besides its arrows these are us, σ, ρ,
ru and σu. At the outgoing fork at d0 and the incoming fork at c0, the
projection test of Section 2 asks for just these six exclusions:

| Forbidden factorization | Reason |
| --- | --- |
| h v=s | s is ordinary. |
| s v=h | Multiplying by u gives s v u=ρ. |
| s v=ρ | An L ray cannot begin a primitive return. |
| v h=r | r is ordinary. |
| v r=h | Multiplying by u gives u v r=σ. |
| v r=σ | An R ray cannot end a primitive return. |

For the repeated primitive-return reason, if an L ray s begins a return
s v=q_d, then s(vs)=q_d s≠0. Primitivity makes vs the local generator of
character χ at its other endpoint, contradicting type L. The R argument
is dual. Thus the table excludes every improper fork factorization, including
the longer fork paths hu and uh.

Put dimension two at the central labels c0,d0 and one at the four leaves.
The representation variety of this tree is affine 12-space, and its
base-change group has dimension 12. The common scalar subgroup fixes every
representation, so all orbits have dimension at most 11. This contradicts
the finite representation type supplied by the coefficient retraction.
Therefore u has no nonzero reverse product.

Now use the eight labelled objects and the source below:

                         d1 --s--> a1
                         |
                         ρ
                         v
    b0 --r--> c0 --u--> d0 --s--> a0
               |
               σ
               v
    b1 --r--> c1.

Impose the single monomial relation r u s=0 on the central path. Its other
paths of length two are ru, us, rσ and ρs, all nonzero; there are no other
nonzero paths of length at least two. The four forks have the following
complete lists of improper factorizations, with v ranging over the relevant
ambient Hom:

| Fork | Forbidden equalities |
| --- | --- |
| outgoing at c0 | σ=u v; u=σ v; us=σ v |
| incoming at d0 | ρ=v u; u=vρ; ru=vρ |
| outgoing at d1 | ρ=s v; ρs=s v; s=ρv |
| incoming at c1 | σ=v r; rσ=v r; r=vσ |

The first equality in each of the first two rows is a reverse product for
u, already excluded; a primitive reverse on either side implies one on the
other because u is B. The remaining equalities in those rows put the whole
rays u,us,ru in a proper endpoint layer. In the last two rows, the first
equalities contradict the primitive-return argument for L and R rays, and
the last contradict ordinariness. For ρs=s v or rσ=v r, the required local
v has character χ. Primitivity makes it the corresponding local generator;
the equality would give the noncontrolling χ-action of s or r, again
contradicting its type. The table therefore verifies the coefficient
retraction completely.

Put dimensions three at c0,d0, two at c1,d1, and one at the four leaves.
The seven arrow spaces have total dimension 31. The one relation imposes
at most one scalar equation, so the representation variety has dimension
at least 30. The base-change group has dimension 30, with its scalar
subgroup acting trivially. Its orbits have dimension at most 29. Again
there are infinitely many isomorphism classes of this fixed dimension,
a contradiction. ∎

These are the two configurations underlying Proposition `prop:4-3` of the
older critical-path proof,
reconstructed directly in the normalized companion. Homogeneity reduces the
verification to the fork tables. In particular no assertion that u is a
relative ordinary arrow in a four-object corner is required here.

## 4. All zero equations are ordinary pairs, and form a matching

**Theorem.** Every active zero-pair equation equals the equation

    Y_b+X_a=0

of an active pair of ordinary arrows b:v→x of type R and a:x→w of type L.
Distinct such ordinary pairs share no arrow. Thus these equations form a
matching on the ordinary one-sided coefficient variables.

**Proof of the reduction.** For an active zero pair r,s, choose ordinary
paths for its whole inputs. Let b be the last R arrow in r and a the
first L arrow in s. Write r=r0 b p′ and s=p a s0, where p′ and p are
the all-B suffix and prefix. The
[one-sided coefficient formula](2026-09-19-193332-direct-coefficient-extension-by-four-point-crowns.md),
Section 2, gives

    [r]=Y_b+[p′],       [s]=[p]+X_a.

Suppose that the concatenated all-B path p′p is nonempty. Moving the
surviving middle χ-action through its B factors shows that its product
u is nonzero, of type B, and that b q u a≠0. The product ua has type L,
while b has type R. A nonzero product b(ua) cannot have this surviving
middle insertion, by the product masks. Hence b u a=0. The first-insertion
theorem at both cuts makes bu and ua whole, so u is whole. Section 3
now gives a contradiction. Thus p′ and p are both empty. The same masks
give ba=0 and b q_x a≠0, and the displayed equation reduces as claimed.
Conversely each ordinary active pair is an original active pair, so this
is equality of the relation subgroups, not merely one containment.

**Proof of the matching.** A shared arrow cannot switch positions because
its type would have to be both R and L. Suppose the ordinary pairs ba and
ba′ are active with a≠a′. At their middle vertex x, use faithful homogeneous
projective support and retain the six rays

    1_x, q_x, a, a′, q_x a, q_x a′.

The full order is precisely the tree

    a ← 1_x → a′,       1_x → q_x → q_x a, q_x a′.

Here a,a′ are incomparable by ordinariness. Neither can lie below q_x:
this would give a primitive return and make it B. Neither lies above q_x,
since it is whole. A comparison from a to q_x a′ or from a′ to q_x a
contradicts ba=ba′=0 after multiplication by b, while both inserted
products survive. A comparison from an arrow to its own successor would
make its right χ-action nonzero. Comparisons between the two successors
cancel q_x and compare a,a′; comparisons from a successor to either
ordinary arrow contradict ordinariness or positivity. These exhaust the
pairs not already ordered by the displayed tree.

Faithful homogeneous projective support and its full subposets have finite
representation type by the elementary projection lemma. But this six-point
tree has the 12-dimensional representation variety and 11-dimensional orbit
bound used in Section 3. This is a contradiction. The opposite category
excludes a common last arrow. ∎

This proof applies at every supporting local length. It imposes no
ordinary-loop hypothesis on q_x.

## 5. Separate the scalar equations from the mixed rows

We describe the group left after all nonzero-product equations without
eliminating its one-sided ordinary variables.

Let E_B be free abelian on the ordinary B arrows, including ordinary local
q_x when N_x≥3. Let R_B be generated by differences of the two ordinary
path sums in each essential whole contour whose two paths are all B.
For a supporting x with N_x≥3, let c_x be the sum along the unique ordinary
path for q_x; when q_x is ordinary, c_x is its arrow symbol. The unique
path and the fact that its arrows are B follow from Section 2 of the
[cubic scalar presentation](2026-09-08-151514-cubic-coefficients-as-scalar-weights-with-cycle-identifications.md):
that argument uses only q_x²≠0, as explicitly recorded in Section 6 of the
[returning-arrow proof](2026-09-08-154537-returning-arrow-rectangles-give-integral-partial-lifts.md).
Define

    S_χ = E_B / ⟨R_B, c_x−c_y for each χ-type B Hom
                          A0(x,y) of dimension at least three⟩.

The endpoints in the displayed differences have local lengths at least
three, so both symbols are defined.

Let E_1 be free on the ordinary one-sided coefficients X_a,Y_b. A mixed
essential whole contour has one all-B branch P_f and one branch starting
with an ordinary L arrow a_f and ending with an ordinary R arrow b_f.
Write w_f for the sum of the B-arrow symbols along P_f. Its row is

    X_(a_f)+Y_(b_f)=w_f.                              (1)

Each one-sided variable belongs to at most one such row. This follows from
controlling-source/target uniqueness and the two path alternatives; it holds
without a bound on other local lengths. The controlling endpoints of a
mixed contour both have N=2.

Finally let D be the set of nondeep-return bases. The
[ordinary-loop theorem](2026-09-20-154232-nondeep-returns-force-ordinary-quiver-loops.md)
makes each q_x, x∈D, ordinary, with N_x=4 and no incident nonlocal B ray.
Write X_x,Y_x for its unique ordinary L exit and R entry coefficients.

**Presentation.** The group S_χ is free abelian, and G_χ is presented by
S_χ⊕E_1 with the mixed rows (1) and the rows

    X_x+Y_x=2c_x,       x∈D.                          (2)

**Justification.** Apply the existing cubic presentation to A0/(q_x³),
allowing its fine characters to split. Before the private L variables of
the mixed rows are eliminated, its presentation is exactly S_χ⊕E_1 modulo
(1): primitive-generator rows express each local coefficient as c_x, and
the remaining proper-product rows are the displayed differences c_x−c_y.
This is Section 4 of the cubic scalar note, using Section 7 of the
[independent return-coefficient note](2026-09-08-144106-nondeep-returns-split-off-from-cubic-coverage.md).

The relevant ordinary arrows, whole rays, first successors, path sets and
interlacings are the same before and after cubic truncation. A surviving
path cannot have a killed segment. Thus neither new whole essential
contours nor new types have been introduced here. A retained successor
has one of the new primitive fine characters, and all terms of its
equation lie in the same new-character summand. Summing these presentations
therefore gives the displayed presentation with the original χ labels.
An original B Hom of length at least three retains exactly its first three
layers, explaining the index set of the scalar differences.

Every group in that direct sum is free by the established partial-lifting
theorem. Eliminating the private L variable of each mixed row gives a
direct sum of S_χ with a free group. Hence S_χ is free. The cubic
presentation adds exactly the nondeep-return rows (2) to recover G_χ.
This use of truncation concerns G_χ only. The original zero-product rows
are then added by Section 4; no descent of their insertion stems to the
cubic quotient is assumed.

The isolated ordinary loop at each x∈D gives an independent coordinate
c_x of S_χ. It appears in no pure-contour row or nonlocal long-Hom
difference. Write

    S_χ = S_χ° ⊕ ⨁_(x∈D) Z c_x.

Both factors are free. The entire block at x, including a possible
zero-pair row, splits as proved in the preceding full-derivation note.

## 6. The remaining equations are disjoint alternating cycles

Remove the two ordinary one-sided variables at every x∈D. On the remaining
variables form a graph Γ_χ with two kinds of edge:

* a mixed-contour edge joins X_(a_f) to Y_(b_f), with row (1);
* an ordinary active zero pair joins Y_b to X_a, with row Y_b+X_a=0.

Each kind of edge is a matching. Hence every component is an isolated
vertex, a path, or an even cycle alternating between the two kinds.
Let c(Γ_χ) count all connected components, including isolated vertices.
The mixed weights belong to S_χ° because their paths cannot meet the
isolated B object of a nondeep base.

On a path component, solve its edge equations successively, leaving one
free coefficient and imposing no scalar relation. On a cycle, order its
mixed rows and zero rows as

    X_i+Y_i=w_i,       Y_i+X_(i+1)=0.

They reduce to X_i−X_(i+1)=w_i and hence to the single scalar relation

    Σ_i w_i=0.                                        (3)

There is again one free coefficient. This is integral elimination with
unit coefficients, valid over every abelian coefficient group.

The all-B branches in such a cycle concatenate in their original direction.
Indeed a zero edge identifies the target object of the preceding R arrow
with the source object of the next L arrow. Every ordinary arrow of a
mixed all-B branch has a primitive reverse, and the graph R of returning
ordinary B arrows has at most one arrow entering or leaving a vertex.
Distinct mixed branches have no arrow in common by Sections 4–5 of the
[disjointness theorem](2026-09-20-163112-full-derivation-blocks-and-disjoint-mixed-contour-branches.md).
Consequently the concatenation traverses exactly one oriented R-cycle once.
Distinct components of Γ_χ select distinct R-cycles. Denote the set of
selected cycles by T_χ and the full arrow sum of S∈T_χ by c_S.
Equation (3) is exactly c_S=0.

All vertices of a selected cycle have N=2. The endpoints of each mixed
branch do by the contour theorem. At an internal vertex y, both the
prefix and suffix have primitive reverses. If q_y²≠0, the high primitive
return-corner theorem places both branch endpoints in its cyclic corner,
giving the whole mixed common ray a nonzero reverse product. This
contradicts the no-return theorem for essential whole B rays.

**Theorem.** For the remaining coefficient group H_rest of the full
nondeep-return splitting,

    H_rest ≅ (S_χ° / ⟨c_S : S∈T_χ⟩) ⊕ Z^{c(Γ_χ)}.    (4)

If a is the number of active nondeep bases, this gives equivalently

    H_χ ≅ (S_χ° / ⟨c_S : S∈T_χ⟩)
           ⊕ Z^{c(Γ_χ)+2|D|−a} ⊕ (Z/2)^a.             (5)

No condition identifies the quotient in (4) with a scalar weight group of
another algebra. Its primitivity problem remains part of the theorem's
boundary, not an automatic consequence of scalar freeness.

## 7. New detection and vanishing criteria

Assume characteristic two. The modulo-four Bockstein identifies HH²(A_F2)_χ
with the cokernel of Hom(H_χ,Z/4)→Hom(H_χ,F2).

**Corollary.** Every positive class of character χ is detected at an active
nondeep return under either of the following hypotheses:

1. Γ_χ has no alternating cycle.
2. There are no essential whole χ-contours whose two branches are all B.

Under either hypothesis, HH²(A_F2)_χ is nonzero exactly when an active
nondeep base exists; that base is unique and has the existing three-object
detector and an ordinary loop in the full quiver.

**Proof.** In case 1, T_χ is empty and S_χ° is free, so (5) proves the
assertion. In case 2, R_B=0. Every high primitive path for q_x is either
an ordinary local loop or one entire returning-arrow cycle. Their vectors
are part of a basis of E_B, allowing repetitions for roots in one cyclic
corner. The high differences c_x−c_y therefore identify basis coordinates.

The selected cycles are disjoint R-components, and all their vertices have
N=2. They are consequently disjoint from every R-cycle of a high primitive
generator. Their arrow sums, together with the high-cycle vectors and
ordinary local loops, are part of an integral basis of E_B. Quotienting by
the high differences and then by these selected sums remains free. The
same is true after removing the independent nondeep c_x coordinates.
Thus (5) again has exactly the displayed return contributions. The positive
cohomology dimension bound permits at most one of them. ∎

Case 1 includes the absence of mixed contours and, more generally, a
forest of mixed-contour and zero-pair edges. A single mixed contour cannot
form a cycle: a parallel zero edge would force its whole common ray to
be local. In particular at most one mixed essential contour also suffices.

The earlier local-B and ordinary-support-generator criteria are included:
there is no mixed contour in either situation. In the latter, the mixed
prefix and terminal primitive reverses would factor a supporting generator
through another supporting vertex, contradicting ordinariness in that full
support corner. Those earlier proofs remain shorter for those hypotheses.

If the quiver is loop-free, D is empty. Either new hypothesis therefore
implies HH²(A_F2)_χ=0. If the hypothesis holds at each residual character,
the conceptual reconstruction gives standardness of the original algebra.
The indicator family preserves the ordinary quiver, as previously proved.

## 8. An optional exact reduction to integer divisibilities

The earlier returning-rectangle calculation describes the quotient in (4)
more explicitly. This paragraph uses that older calculation, which the
short direct proof of partial lifting no longer needs.

Put W0=E_B/R_B. Each pure all-B essential contour is a rectangle with one
nonreturning ordinary arrow on each branch and a returning path on each
other side. Eliminate the nonreturning-arrow variables along their graph
components. A path component contributes a free coordinate; a cycle
component additionally imposes a relation

    m_e c_S−n_e c_U=0,       m_e,n_e≥1,

between full returning-cycle sums. The remaining returning-arrow coordinates
are free. Positivity gives a positive rational kernel on each connected
component of this weighted relation graph; freeness of W0 makes its
quotient infinite cyclic. Thus, for a positive basis element h_C,

    c_S=a_S h_C,       a_S a positive integer.          (6)

These are Sections 4–6 of
[returning-arrow rectangles](2026-09-08-154537-returning-arrow-rectangles-give-integral-partial-lifts.md).
No winding-one assertion is part of that calculation.

For a high primitive cycle, its image in the original fine weight lattice
is χ, so primitivity makes a_S=1. An ordinary local high loop already
provides a separate basis coordinate. Thus the additional high differences
defining S_χ merely identify these basis coordinates. After those
identifications and removal of the nondeep coordinates, each selected c_S
still has the form a_S h_V for one basis coordinate h_V of S_χ°.

For each V hit by a selected cycle, set

    d_V=gcd{a_S : S∈T_χ and c_S=a_S h_V}.

Then (4) is a direct sum of free groups and Z/d_V for these V. This is
an exact presentation consequence. No assertion that a particular nonunit
d_V occurs in an actual companion is made.

For example, the abstract relation c_U=2c_S leaves a free scalar group,
but imposing c_U=0 would leave Z/2 on c_S. This illustrates the precise
problem with a selected cycle acquiring a multiple weight; it is not a
claimed configuration of a representation-finite companion.

Modulo-four lifting fails on Z/d_V precisely when d_V is divisible by
two but not by four. A free summand lifts; an odd-order summand has no
nonzero map to F2; a cyclic summand with 4|d_V admits an odd image in
Z/4. Consequently the dimension of HH²(A_F2)_χ equals the number of
active nondeep bases plus the number of these d_V with exactly one factor
of two.

In fact a d_V divisible by four cannot occur here. Integral derivation
lifting over Z_2 gives a cokernel of dimension one for every even d_V,
whereas the surjective modulo-four Bockstein gives the count just stated.
Both are identified with the same HH²(A_F2)_χ by the retained integral
comparison in the
[integral Bockstein theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md).
Equality of their dimensions excludes those higher powers.
This does not exclude d_V twice an odd integer, which is the outstanding
possibility. The total number of nonzero contributions is at most one.

## 9. What remains, and the cost of the reduction

An additional nonreturn obstruction now requires all of the following:
an alternating cycle of mixed contours and active ordinary zero pairs;
the associated returning-arrow cycle; and pure-contour weight relations
which make the selected cycle constraints fail modulo-four lifting.
Section 8 expresses the last condition by the integers d_V. The mixed
and pure contour families must both occur. Excluding the remaining even
divisibility is not proved here.

The general first target therefore remains open within this route. The
new vanishing criteria are genuine theorems, while (4) and the integer
criterion are exact reductions of the remaining obstruction. They are
not a proof that every residual character has a nondeep return.

The local zero-pair argument adds two explicitly checked small source
categories and a six-point projective-support argument. The global
presentation uses the older essential-contour and cubic packages, and
Section 8 additionally uses the returning-rectangle calculation. This is
more structure than the current short proof of indicator coverage retains.
Its value is the sharper characteristic-two localization problem; no claim
is made that copying all these arguments would shorten the whole paper.

## Canonical implications

All active zero-product equations have an ordinary-arrow matching
presentation. After the nondeep blocks split off, the full derivation
obstruction is a quotient of a free scalar group by selected returning-cycle
sums, as in (4). Detection is complete if their alternating graph is a
forest, or if there are no pure all-B essential contours. The classical
loop-free implication remains unproved here without such a hypothesis.

These additions are proved/agent with author-side checks, not independently
audited. No live manuscript, algebra computation, or data/ artifact was
produced in this investigation.
