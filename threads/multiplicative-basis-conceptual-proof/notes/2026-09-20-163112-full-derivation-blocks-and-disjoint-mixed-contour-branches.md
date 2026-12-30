Date: 2026-09-20T16:31:12+09:00
Agent: Codex (GPT-6)
Status: proved/agent for Sections 2–5; author-side checks only, without an independent audit; the localization in Section 6 remains open in this route

# Full derivation blocks and disjoint mixed-contour branches

The characteristic-two investigation asks whether every nonzero residual
class must be detected at a nondeep return. The
[ordinary-loop theorem](2026-09-20-154232-nondeep-returns-force-ordinary-quiver-loops.md)
would then give an ordinary loop in the original algebra. This note isolates
the contribution of every such return in the full derivation equations and
excludes overlaps between the two-sided branches of mixed essential contours.
Neither result proves that the remaining derivation obstruction vanishes.

## 1. Setting and the full coefficient group

Let A0=kP be the normalized categorical companion of a representation-finite
algebra over an algebraically closed field. The structural results hold in
any characteristic; the cohomological conclusions assume characteristic two.
Paths compose from left to right. Fix a positive primitive fine character χ.
At a supporting object x, let q_x be its local radical generator of character
χ, with nilpotence index N_x; put q_x=0 elsewhere.

A ray is whole if it generates its endpoint Hom bimodule. A nonidentity ray
r is χ-shiftable if its successor r⁺ of character ℓ(r)+χ exists. Its type is
L, R, or B according as r⁺ is obtained only by q_x r, only by r q_y, or
by both. In type B the two actions agree. Ordinary arrows are the rays with
no nontrivial radical factorization.

Let G_χ be the integral group on successor coefficients [r], imposing the
Leibniz equations on nonzero products. Its
[direct coefficient presentation](2026-09-19-193332-direct-coefficient-extension-by-four-point-crowns.md)
starts with the free scalar weight group W of the centralizer quotient
C/(C∩Ann(q)), where C=Cent(q) and q=Σq_x. The nonidentity rays of that
quotient are exactly the B rays. Adjoin X_a for ordinary L arrows and Y_b
for ordinary R arrows. A whole one-sided ray has coefficient

    [r]=[p]+X_a        or        [s]=Y_b+[p′],

where p is its all-B prefix before the first L arrow a, or p′ its all-B
suffix after the last R arrow b. Whole LR products give rows
X_a+Y_b=[f], with f whole B. By the ordinary-loop theorem, proper whole
LR products give only the local rows X_a+Y_b=2[q_x] at nondeep returns.
These rows, with the scalar relations in W, present G_χ.

For an active zero pair r:u→y, s:y→v, one has

    rs=0,       r q_y s≠0.

The inputs are whole, of types R,L respectively. The full derivation group
is represented by

    H_χ=G_χ / ⟨[r]+[s] : (r,s) an active zero pair of character χ⟩.

Thus normalized weight-χ derivations with coefficients in an abelian group
M are Hom(H_χ,M). These are all zero-product equations; see Section 2 of
the [exact obstruction calculation](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md).
This definition concerns coefficient equations, not a quotient algebra.

## 2. Nondeep returns split from all the equations

Let D be the set of supporting objects x having a nondeep return: whole
one-sided rays e:x→y and l:y→x satisfy el=q_x² and q_x³≠0.
For x∈D, put ε_x=1 when an active zero pair through q_x exists, and put
ε_x=0 otherwise.

**Theorem.** There is a direct-sum decomposition

    H_χ ≅ H_rest ⊕ ⨁_(x∈D) B_x,

    B_x = Z⟨z_x,X_x,Y_x⟩ /
          ⟨X_x+Y_x−2z_x, ε_x(X_x+Y_x)⟩.

Here H_rest is the remaining coefficient presentation after the indicated
variables and their relations have been separated. In particular

    B_x ≅ Z²                     if ε_x=0,
    B_x ≅ Z ⊕ Z/2               if ε_x=1.

No assertion identifies H_rest with the derivation group of a quotient algebra.

**Proof.** Fix x∈D. The ordinary-loop theorem gives N_x=4, makes q_x an
ordinary loop, and excludes every nonlocal B ray incident to x. Every
one-sided Hom controlled at x has dimension two, so all its shiftable rays
are whole. These facts use the earlier return and proper-product theorems,
as specified in that note; there is no new assumption that all supporting
generators are ordinary.

The [external Hom chain theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md),
Section 2, orders the outgoing whole L rays controlled at x. Consequently
at most one ordinary L arrow leaves x: two would be comparable, contradicting
ordinariness. At least one exists, since the first arrow of a whole L ray
cannot be a local loop and cannot be a nonlocal B arrow. Write it a_x.
Every whole L ray controlled at x starts with a_x, so its coefficient is
X_x:=X_(a_x). Dually, exactly one ordinary R arrow b_x enters x, and all
whole R rays controlled there have coefficient Y_x:=Y_(b_x).

The object x is isolated in the centralizer quotient. Its local part has
basis 1_x,q_x,q_x², since the annihilator removes q_x³. Its scalar weight
group is Z z_x, with z_x=[q_x] and [q_x²]=2z_x, and splits from the rest
of W. The return relation is therefore X_x+Y_x=2z_x.

There is no whole-output relation involving X_x or Y_x: such an output
would be a nonlocal B ray incident to x. The
direct coefficient presentation also shows that these variables appear
in no return relation at another base. All nonzero-product equations
involving z_x,X_x,Y_x have now been accounted for. In particular there
are no proper one-sided successor coefficients at x.

An active zero pair controlled at x has coefficients Y_x,X_x. Every such
pair therefore adds the same row X_x+Y_x=0. A zero pair controlled at a
different object cannot involve these variables. Indeed, its whole L or R
coefficient can reach a_x or b_x only through a nonlocal all-B prefix or
suffix incident to x, which does not exist. Its scalar portions also lie
outside the isolated x factor of W.

Thus the displayed variables occur in exactly the displayed relations,
and no relation joins their block to the remaining variables. This works
simultaneously at every x∈D. Eliminating Y_x leaves the generators z_x,X_x
and just the possible relation 2z_x=0, proving both descriptions of B_x. ∎

This strengthens the previous splitting of a local return coordinate in
the two-sided coefficient group: it includes all one-sided and zero-product
equations, with no restriction on two-sided Homs elsewhere in the algebra.

## 3. The characteristic-two contribution

Assume now that A0 is the companion in characteristic two. Write A_F2 for
its fixed normed ray table over F2. The established surjective modulo-four
Bockstein identifies

    HH²(A_F2)_χ ≅ coker(Hom(H_χ,Z/4) → Hom(H_χ,F2)).

For completeness, the Bockstein kernel consists of reductions of weight-χ
derivation classes over Z/4. Inner derivations lift by lifting their defining
elements, so taking actual normalized derivations gives exactly the same
cokernel. This is the
[modulo-four comparison](2026-09-19-175008-modulo-four-coverage-criterion-and-finite-test.md),
not an assumed base-change identity.

Section 2 therefore gives

    HH²(A_F2)_χ ≅
      coker(Hom(H_rest,Z/4) → Hom(H_rest,F2))
      ⊕ F2^{#{x∈D : ε_x=1}}.

Free summands lift. Every map Z/2→Z/4 has image in {0,2}, so its reduction
to F2 is zero, whereas Hom(Z/2,F2) is one-dimensional. This explains each
displayed contribution directly.

The existing positive-weight cohomology calculation bounds the dimension
of HH²(A_F2)_χ by one. Hence at most one nondeep base of this character is
active. If one is active, the remaining cokernel vanishes and its return
accounts for the entire class. The existing three-object theorem detects
that class. The unresolved alternative is a nonzero cokernel from H_rest
when there is no active nondeep return.

## 4. Overlapping primitive-return products give a forbidden tree

The next argument is independent of the splitting above. It is a restriction
on the remaining whole-output geometry.

**Lemma.** Suppose whole nonlocal B rays form a sequence

    x --p--> y --u--> z --v--> w,

and each has a primitive reverse, denoted p*,u*,v*: for example
p p*=q_x and p* p=q_y. Suppose f=p u and g=u v are whole nonlocal rays.
Then f and g cannot both admit factorizations into L and R rays.
The objects x,w may coincide.

**Proof.** Suppose f=e l and g=a b, with e:x→s and a:y→t of type L,
and l:s→z and b:t→w of type R. The factors are whole because the outputs
are whole.

First, a whole B ray with an LR factorization has no nonzero reverse
product. Otherwise the primitive-return lemma supplies f h=q_x, say.
Then e(lh)=q_x and q_x e≠0. The local product (lh)e has character χ and
is nonzero, so primitivity makes it q_s. This makes e B, a contradiction.
The same argument applies to g and to any other such product below.

The reverse p* has equal endpoint actions, since
q_y p*=(p* p)p*=p*(p p*)=p* q_x. If these survived, p* and u would be
outgoing active primitive-return rays at y. The
[primitive-return chain argument](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Section 4, would compare them. Neither comparison is possible:

* p* h=u gives f=p p* h=q_x h, contrary to wholeness of f;
* u h=p* gives f h=q_x, the excluded reverse product of f.

Thus p* is unshiftable. Dually v* is unshiftable. Primitive reverses are
whole, even when their actions vanish; the cited primitive-return proof
establishes this without requiring local length at least three.

The three outgoing rays p*,u,a at y are pairwise incomparable by right
factorization. The preceding comparisons handle p*,u. The other four are
excluded as follows:

* u h=a gives u h b=u v, so cancellation gives h b=v. The product type
  makes h L. This is an LR factorization of v, contradicting its reverse.
* a h=u gives a h u*=q_y, which makes a B by the primitive local argument.
* p* h=a contradicts q_y p*=0 and q_y a≠0.
* a h=p* gives a h p=q_y, again making a B.

All cancellations are nonzero homogeneous ray cancellations. In the first
case h is whole because h b=v is whole. Applying the same reasoning to the
opposite category shows that the three incoming rays u,v*,l at z are
pairwise incomparable by left factorization.

These five rays give a bimodule retraction onto the following six-vertex
path algebra, with a separate label for each displayed vertex:

    x ← y → z ← w
        ↓   ↑
        t   s

The arrows are p*,u,v*,a,l. The labels are kept separate if some underlying
objects coincide. To check the retraction directly, let E be the category
with these labelled objects and full A0 Hom spaces. It has finite
representation type: it is Morita equivalent to a full corner of A0.
Let T be the displayed path algebra inside E. It has no paths of length
two. Project E to the identity coefficients and these five ray coefficients.

This projection is T-bilinear. A product involving an arrow of T can have
the coefficient of a different arrow of T only through a factorization
between two rays of the same outgoing or incoming fork. Those factorizations
were just excluded. Multiplication by a radical endomorphism cannot preserve
the coefficient of the same ray, by the positive grading. A product involving
an arrow cannot contribute to an identity. These checks prove bilinearity
on every basis element, including maps between repeated underlying objects.

For a T-module M, the retraction splits M off the restriction of M⊗_T E.
Induction, restriction and Krull–Schmidt therefore transfer finite
representation type from E to T, just as in the
[elementary projection lemma](2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md),
Section 1.

But T has infinite representation type. Put dimension two at y,z and
dimension one at its four leaves. The representation variety is affine
space of dimension 12, and the base-change group has dimension 12. Its
common scalar subgroup fixes every representation, so every orbit has
dimension at most 11. There are infinitely many orbits of this fixed
dimension vector, contradicting finite representation type. ∎

The proof needs neither a covering classification nor a list of local
diagrams. It uses one explicit tree and checks its projection in full.

## 5. Mixed essential contours have disjoint all-B branches

An essential whole χ-shiftable contour is mixed when one of its two
ordinary paths is all B and the other starts with L and ends with R.

**Corollary.** The all-B branches of distinct mixed essential whole
χ-shiftable common rays have no ordinary arrow in common.

**Proof.** The existing conditional mixed-contour theorem gives a primitive
reverse for the full proper prefix of the all-B branch. Its dual gives
one for the full proper suffix. Every nonempty proper segment consequently
has a primitive reverse. Indeed, if h=d t e has h k=q at its source
and qh≠0, the complement e k d gives a primitive reverse of t: its
local products have character χ, and their required survival follows
by multiplying with the outside context. This is the segment version of
the argument in Section 3 of the
[returning-arrow proof](2026-09-08-154537-returning-arrow-rectangles-give-integral-partial-lifts.md).

In particular every ordinary arrow on an all-B mixed branch is returning.
The graph of returning ordinary B arrows has at most one arrow entering
and one leaving each vertex, by that same primitive-return chain argument.
Its components are oriented paths or cycles.

Suppose two distinct mixed branches share an arrow. Neither is a proper
segment of the other: every proper segment of an essential whole branch
has a unique ordinary path, whereas a mixed common ray has two. If the
branches were equal, their common rays and their two-path contours would
be equal. In a nonbranching oriented path or cycle, two remaining
overlapping vertex-simple paths therefore have, after interchanging them
if necessary, the form

    f=p u,       g=u v,

with p,u,v nonempty proper segments and u a common terminal-initial segment.
This also covers a cycle with two overlap components: take the component
starting at one path's source and ending at the other's target. Failure
of containment makes both outside segments nonempty.

The segments p,u,v are whole B rays with primitive reverses. Each other
contour branch supplies an LR factorization of f or g by cutting after
its first L arrow. Section 4 excludes exactly this configuration. ∎

This corollary retains the conditional mixed-contour theorem and the
two-path/unique-proper-segment theorem. Their proofs are recorded in
[terminal types and primitive returns](2026-09-08-114006-terminal-types-and-returns-in-essential-two-sided-contours.md)
and [two branches and controlled contours](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md).
The simplified proof of G_χ freeness deliberately avoids that full contour
package. Using the present corollary in a completion would therefore add
those dependencies unless they are separately shortened. Section 4 itself
needs only the explicitly stated return, type and projection facts.

## 6. The remaining localization problem

The first target is still unproved by this route. Sections 2–3 separate
every known return obstruction in the full presentation. To finish
localization, it remains to show

    Hom(H_rest,Z/4) → Hom(H_rest,F2) is surjective.

For the weaker loop-free target, only loop-free companions need this assertion.
Their set D is empty by the ordinary-loop theorem. This is an exact
remaining condition, not a proof of its surjectivity.

The new contour corollary excludes shared arrows between all-B branches
of mixed contours. It does not exclude shared vertices, remove the
relations coming from pure all-B contours, or make the corresponding
path sums independent in W. Those scalar relations, together with the
active zero-pair rows, can still couple the remaining equations. Freeness
of G_χ does not establish the required lifting for its quotient H_rest.

In particular no claim is made that all square-zero supporting generators
give vanishing, that every active zero pair is detected by a return, or
that the full derivation presentation descends unchanged under cubic
truncation. These would require additional arguments.

## Canonical implications

Nondeep returns now contribute explicit direct summands to the full
derivation coefficient group. An active base contributes exactly one Z/2
summand and hence one characteristic-two obstruction. Separately, distinct
mixed essential contours have arrow-disjoint all-B branches. Both results
are proved/agent, with author-side checks and no independent audit.

The general localization theorem and the loop-free standardness target
remain open within the conceptual route. No live manuscript, algebra
computation, or data/ artifact was produced in this investigation.
