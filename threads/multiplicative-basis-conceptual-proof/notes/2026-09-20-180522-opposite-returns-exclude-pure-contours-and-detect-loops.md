Date: 2026-09-20T18:05:22+09:00
Agent: Codex (GPT-6)
Status: proved/agent; direct author-side checks, without an independent audit

# Opposite returns exclude pure contours and give loop-free standardness

The remaining localization problem has a short additional exclusion. An
essential whole contour cannot have both branches entirely two-sided for one
positive primitive character. The proof uses the eight-object source already
present in the older paper, but needs neither the completed diamond table nor
its arrow, length, or overlap classification. In the normalized algebra, four
factorization exclusions suffice: two follow from the absence of primitive
returns and two from four-point crowns. An explicit matrix family proves the
source representation-infinite.

Together with the existing full derivation reduction, this proves that every
positive characteristic-two class is detected at an active nondeep return.
Such a return has an ordinary loop in the original quiver. Thus the conceptual
route now recovers loop-free standardness, at proved/agent level.

## 1. Conventions and the exact retained input

Let A0=kP be the normalized categorical companion of a representation-finite
algebra over an algebraically closed field. Products are left to right, and
all rays below denote their fixed normed homogeneous representatives. Fix a
positive primitive fine character χ. At a supporting object v let q_v be its
local radical generator of character χ. A whole ray generates its entire
endpoint Hom bimodule. A ray is B if its nonzero χ-successor is obtained by
both endpoint actions, L if only by the left action, and R if only by the
right action.

We use the existing two-branch and endpoint alternatives, not the older
diamond classification. For an essential whole χ-shiftable common ray, its
two ordinary paths are internally disjoint and have unique whole proper
segments. The common ray is B. If both paths are all B, write

    f=ab=gd,
    a:t→y, b:y→x, g:t→z, d:z→x,                       (1)

where b,d are the distinct ordinary terminal arrows. The four objects are
distinct, and a,g may be composite paths of arbitrary length. After
interchanging the branches, b and the opposite prefix g have whole primitive
reverses λ:x→y and m:z→t:

    bλ=q_y,       λb=q_x,
    gm=q_t,       mg=q_z.                              (2)

The prefix a and terminal d have no primitive reverse. The prefixes a,g are
incomparable by right factorization, and b,d are incomparable by left
factorization.

Here is the provenance of exactly these facts. Sections 2–3 of the
[two-sided path alternatives](2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md)
force a returning terminal and then a return at the opposite prefix when both
terminals are B. Their argument works at every local length. It also excludes
a return at a. The primitive-return chain property excludes a return at d,
since two distinct ordinary returning arrows cannot end at x. The path and
incomparability assertions are the
[two-branch theorem](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md).
All nonempty segments in (1) are B because the χ-action survives on f and
can be transferred along the assumed all-B paths.

We also use faithful homogeneous projective and injective supports. Their
full subposets have representation-finite incidence algebras by the
[direct homogeneous projection lemma](2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md),
Section 1. A full four-point crown is impossible: putting k at its four
vertices, three edge maps equal to one, and the fourth equal to a parameter
in k× gives infinitely many pairwise nonisomorphic bricks.

## 2. Four factorization exclusions

For all rays of the indicated types, (1)–(2) imply

    q_y ≠ h a       (h:y→t),
    q_y b ≠ e d    (e:y→z),
    q_z ≠ d h       (h:x→z),
    q_t g ≠ a e    (e:y→z).                            (3)

The first equality would supply a primitive reverse for a. Indeed
a h a=a q_y≠0, so the local ray a h has character χ and equals q_t.
The third equality supplies a primitive reverse for d in the same way.

For the fourth exclusion, suppose q_t g=a e. In projective support at t
retain the four nonzero rays

    lower: q_t, a;       upper: q_t g, q_t a.

All four lower-to-upper comparisons occur. The lower points are incomparable:
factoring a through q_t contradicts wholeness, and factoring q_t through a
supplies its excluded primitive reverse. Comparisons between the upper points
cancel q_t and compare a,g, which is impossible. Reverse comparisons from an
upper point to q_t have negative degree; those to a would express a whole
ray as a proper endpoint layer. Hence these four points form a full crown.

For the second exclusion use the dual argument in injective support at x:

    lower: q_x, d;       upper: b q_x, d q_x.

An assumed b q_x=e d supplies the missing lower-to-upper comparison.
The absence of a reverse for d and incomparability of b,d give the same
checks. This proves all of (3).

Four additional comparisons needed below are excluded immediately:

    a ≠ gθ,        d ≠ mθ,        a ≠ θλ,        d ≠ θb. (4)

The first and last are the prefix and terminal incomparabilities. The middle
two would give f=q_t θ or f=θq_x after using (1)–(2), contrary to wholeness
of f. In particular neither a nor g needs to be an ordinary arrow, and no
relative-arrow assertion about m or λ is needed.

## 3. The eight-object source embeds with a bimodule retraction

Let S be the k-linear path category of the following quiver modulo its one
displayed commutativity relation:

    y1 --b1--> x1 --λ1--> y0 --b2--> x0
                          ↑a1          ↑d1
                          t0 --g1--> z0 --m1--> t1 --g2--> z1

    a1 b2 = g1 d1.                                    (5)

Its eight arrows are

    b1:y1→x1, λ1:x1→y0, b2:y0→x0, a1:t0→y0,
    g1:t0→z0, d1:z0→x0, m1:z0→t1, g2:t1→z1.

Let E have these eight occurrence labels and full Hom spaces
E(i,j)=A0(underlying(i),underlying(j)), forgetting subscripts. It is Morita
equivalent to the full corner of A0 on t,y,z,x and is representation-finite.
Map the arrows of S to their unindexed rays, with both b_i mapped to b and
both g_i to g. This defines a functor F:S→E.

Besides the arrow images, its positive path images are

    q_y=bλ, q_x=λb, f=ab=gd, q_t=gm, q_z=mg,
    q_y b=bλb, q_t g=gmg.

They are all nonzero. The source has at most one path class in each Hom,
and only f has two raw path representatives. Thus F is injective on Homs.

Project each E Hom onto the coefficient of its S path class, or to zero
when the corresponding S Hom is zero. We check that this is an S-bimodule
retraction. It suffices to check multiplication by each source arrow on
both sides. If an output path has a representative beginning, respectively
ending, with that arrow, nonzero ray cancellation identifies the remaining
factor with the corresponding source path. At f either of its two
representatives is allowed. An identity cannot be an output of a radical
factor.

Only the four forks can therefore give a failed check. This table lists
every incompatible output and its exclusion. The unknown factor is θ.

| Fork and multiplication | Incompatible output | Reason |
| --- | --- | --- |
| Out of t0, after a1 | g, gm, gmg | Extend by mg or g when necessary to obtain gmg=a e, forbidden by (3). |
| Out of t0, after g1 | a | The first exclusion in (4). |
| Out of z0, after d1 | m, mg | Extend by g when necessary to obtain mg=d h, forbidden by (3). |
| Out of z0, after m1 | d | The second exclusion in (4). |
| Into y0, before a1 | λ, bλ | Precompose by b when necessary to obtain q_y=h a, forbidden by (3). |
| Into y0, before λ1 | a | The third exclusion in (4). |
| Into x0, before d1 | b, λb, bλb | Precompose by q_y or b when necessary to obtain q_y b=e d, forbidden by (3). |
| Into x0, before b2 | d | The fourth exclusion in (4). |

Every extension in this table is nonzero because its resulting selected path
is nonzero. At vertices with one outgoing or incoming arrow every positive
output starts or ends with that arrow. At the central square f is compatible
with both branches. These observations prove exhaustiveness of the table.
Linearity and repeated arrow composition give the bimodule identity for
arbitrary source morphisms.

For a right S-module M, the maps S→E→S consequently split

    M → Res_S(M⊗_S E) → M.

If M is indecomposable, Krull–Schmidt makes it a summand of the restriction
of an indecomposable E-module. There are only finitely many such modules and
only finitely many summands in each restriction. Hence S would be
representation-finite.

This argument takes place directly in A0. It uses no quotient by f q_x,
no mildness or extendable-crown theorem, and no classification of the full
four-object corner.

## 4. An explicit infinite family for the source

Here is a self-contained contradiction to that conclusion. Put W=k² and,
for a parameter c∈k, assign

    t0=x0=x1=t1=W,       y0=z0=W⊕k,       y1=z1=k.

On the central square let a1,g1 be the standard inclusions W→W⊕k and
b2,d1 the standard projections W⊕k→W. Both composites in (5) are the
identity. On the four tail arrows put

    b1(s)=s(1,0),
    λ1(v1,v2)=((v1,v2),v1),
    m1((v1,v2),s)=(v1+s,v2+s),
    g2(v1,v2)=−c v1+v2.                                (6)

To check endomorphisms, the split central arrows force a common linear map
T on t0,x0 and block diagonal maps T⊕u and T⊕v on y0,z0. The identity
components of λ1,m1 force the maps on x1,t1 also to be T. The remaining
tail equations make T preserve the three lines

    k(1,0),       k(0,1),       k(1,1).

The first two make T diagonal and the third makes it scalar. All the
one-dimensional components then have that same scalar. Thus every member
of (6) is a brick.

An isomorphism between the members with parameters c and c′ is constrained
by the same first three lines to have T=s I with s≠0. The last arrow
equation compares the rows (−c,1) and (−c′,1); their second coordinates
force the leaf scalar to be s, and then their first coordinates give c=c′.
The field is infinite, so (6) gives infinitely many isomorphism classes.
This works also in characteristic two. The contradiction proves:

**Theorem.** An essential whole χ-shiftable contour in A0 cannot have both
ordinary branches all B. Every such contour has one all-B branch and one
branch beginning L and ending R.

## 5. The full derivation obstruction is local

Let G_χ be the integral coefficient group imposing the nonzero-product
Leibniz equations, and let H_χ also impose the zero-product equations. Thus
normalized weight-χ derivations with coefficients in an abelian group M are
Hom(H_χ,M). Call a base v active nondeep if there are whole one-sided rays
e:v→w, l:w→v with el=q_v², q_v³≠0, and also a zero pair r,s through v
with r q_v s≠0. Let a_χ count these bases.

The [full block splitting](2026-09-20-163112-full-derivation-blocks-and-disjoint-mixed-contour-branches.md),
Sections 2–3, already gives one block

    Z⟨z,X,Y⟩ / ⟨X+Y−2z, ε(X+Y)⟩

at each nondeep base, with ε=1 exactly when it is active. The block is
Z² for ε=0 and Z⊕Z/2 for ε=1.

The [ordinary-zero and cycle reduction](2026-09-20-170454-ordinary-zero-pairs-and-cycles-of-mixed-contours.md),
Sections 4–7, describes the complementary group. Its ordinary zero pairs
form a matching. The mixed-contour equations form another matching. Their
alternating cycles each impose the sum of the arrows of one returning
ordinary-arrow cycle, traversed exactly once. These selected cycles are
distinct, all their vertices have local length two, and their arrow sums
are denoted c_S.

With the theorem above, there are no pure-contour path relations. Before
imposing the selected c_S, the scalar group is consequently

    S_χ=E_B / ⟨c_v−c_w : dim A0(v,w)≥3 and of type B⟩, (7)

where E_B is free on the ordinary B arrows and, for a supporting vertex
of local length at least three, c_v is the arrow sum of the unique path
for q_v. Such a path is an ordinary local loop or an entire returning-arrow
cycle. These vectors are part of an integral basis, allowing repetitions.
The relations in (7) merely identify basis coordinates.

The selected cycles have local length two throughout, so their returning
components are disjoint from all the high cycles in (7). Their own sums
c_S can be included as separate basis coordinates: in each disjoint cycle,
replace one arrow coordinate by its total sum. Removing the nondeep local
coordinates and imposing these c_S=0 therefore still leaves a free group.
The one-sided variables left after solving the matching equations are free
as well. Hence the complementary group H_rest is free, and

    H_χ ≅ Z^r ⊕ (Z/2)^{a_χ}                           (8)

for some r≥0. This statement holds in every characteristic. In particular
the earlier possible even divisibilities of selected cycle sums do not occur;
their source would have required precisely the pure contours excluded above.

In characteristic two the established modulo-four Bockstein gives

    HH²(A_F2)_χ
      ≅ coker(Hom(H_χ,Z/4)→Hom(H_χ,F2))
      ≅ F2^{a_χ}.                                     (9)

A free summand lifts, while every homomorphism Z/2→Z/4 reduces to zero.
The existing positive cohomology calculation gives a_χ≤1. If the space
in (9) is nonzero, its unique active nondeep base supplies the existing
three-object return-chain detector. No condition on other local lengths or
on the number of mixed contours remains.

This assembly retains the earlier essential-contour alternatives, cubic
coefficient presentation, ordinary-zero matching, and disjointness of mixed
all-B branches. It does not import the older diamond classification or the
weighted-period calculation for hypothetical pure contours. Equation (8)
does not identify H_rest with the derivation group of a quotient algebra.

## 6. Standardness when the ordinary quiver has no loop

Every nondeep base has an ordinary loop in the full quiver of A0, by the
[six-point support proof](2026-09-20-154232-nondeep-returns-force-ordinary-quiver-loops.md),
Sections 1–3. The indicator family preserves the ordinary radical associated
graded algebra and hence the labelled ordinary quiver, by Section 4 of that
note. Its reconstruction includes the original basic algebra A.

If A has no ordinary loop, neither does A0, so a_χ=0 for every positive
primitive character. Equation (9) makes every residual correction space zero.
The established conceptual normal-form and reconstruction theorem therefore
gives A≅A0≅k ray(A), and A is standard. Equivalently every nonstandard
characteristic-two form has an ordinary loop, and every nonzero residual
character has a detecting nondeep return. The basic statement transports
through the split Morita reduction when the quiver is defined using a basic
algebra.

This proves the owner's first target. It does not reconstruct the entire
completed penny-farthing support or its external isolation, and it does not
replace the earlier three-object detector by a universal two-object detector.
Those stronger geometric assertions are separate from loop-free standardness.

## 7. Provenance, proof checks, and simplification boundary

The source in (5) is the older paper's A27. Its
[repaired cancellation proof](../../multiplicative-basis-away-from-two/notes/2026-09-06-061629-a27-generator-cancellation-repair.md)
suggested the four-fork reduction. The present proof removes its six
relative-arrow hypotheses, its four extendable-crown exclusions, and its
proper-quotient construction in this normalized setting. The elementary
family (6) specializes the block-matrix idea in the
[audited affine-source embeddings](../../multiplicative-basis-away-from-two/notes/2026-08-31-222601-d4-representation-embedding-audit.md).
Both the matrices and their morphism equations have been checked directly here.

The author-side checks covered the arbitrary lengths of a,g, every source
path and fork, nonzero extensions in the retraction table, both crown orders,
all isomorphism equations of (6), and the distinction between partial and
full coefficient lifting. No independent agent audit, algebra computation,
or finite exhaustion was performed. There are no new data/ artifacts, and
the live manuscripts are unchanged.

The new proof is a short addition to the retained contour and coefficient
theory. It is not a claim that the whole localization argument has become
self-contained in a few pages or that all earlier finite configurations can
be discarded. Its concrete gain is to avoid the full old diamond catalogue
and the unresolved arithmetic of pure-contour periods at this last step.

## Canonical implications

Pure all-B essential whole contours are excluded at every positive primitive
character. The full integral derivation group has only the explicit order-two
torsion at active nondeep bases. Every residual characteristic-two class is
detected at such a base, and loop-free representation-finite algebras are
standard by the conceptual route. The conditional detection results are now
unconditional; their former pure-contour and cycle-weight boundary is closed.
