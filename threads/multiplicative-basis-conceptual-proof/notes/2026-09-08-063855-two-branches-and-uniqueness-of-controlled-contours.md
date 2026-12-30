Date: 2026-09-08T06:38:55+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; compatibility between different contour rows remains open

# Two branches and uniqueness of controlled contours

## 1. Statements and conventions

Let A0=kP be an actual categorical companion of a basic representation-
finite algebra over an algebraically closed field, in any characteristic.
All rays and products below use its fixed normed homogeneous basis.
Composition is left to right. Let q_x be a generating radical ray
at an object x.

Consider the whole nonidentity Hom generators u:x→y satisfying q_x u≠0.
Order them by left divisibility: u≤v means u h=v for a
ray h. Then:

1. This poset has width at most two.
2. If a whole Hom generator f with q_x f≠0 is the
   common ray of an essential contour, it has exactly two ordinary
   path representatives. They are internally vertex-disjoint, and every proper
   segment has a unique ordinary path representative.
3. There is at most one such essential common ray f for
   the fixed source x. Dually, for fixed y there is at
   most one essential whole common ray f with f q_y≠0.

The paths in part 2 can have arbitrary length; length two
is not asserted. Part 3 concerns the specified nonzero endpoint action.
It does not count arbitrary deep contours at that endpoint. Nor
does it assert that contours with different endpoints have disjoint arrows.

In the square-zero character setting of
[the simple-path equation note](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
these results reduce G_chi to one primitive two-path relation for each
essential chi-shiftable common ray. There are at most 2|Y| such
rows, where Y={x:c_x=chi}. Independence or saturation of their combined
row lattice remains open.

## 2. The four-leaf star bounds the width

Let D be the maximum categorical degree of a nonzero ray. Use
the finite thin grading cover modulo m>2D and the faithful quotient
of its full projective at s=(x,0), as in the
[primitive-return proof](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Section 2. This quotient is the incidence algebra of a finite
representation-finite poset. Using the full projective retains s itself.

Suppose u_i:x→y_i, i=1,2,3, were three incomparable whole generators
with q_x u_i≠0. Write d=g(q_x), E_i=g(u_i). In this
projective support choose the five points

```text
s=(x,0),       X=(x,d),       Y_i=(y_i,d+E_i).       (1)
```

Their heights lie in [0,D] because q_x u_i is nonzero.
The comparisons s<X<Y_i are present, with labels q_x and u_i.
A comparison Y_i→Y_j would give

```text
(q_x u_i)h=q_x u_j≠0.
```

Nonzero ray cancellation implies u_i h=u_j, contrary to incomparability.
Degree excludes any reverse comparison from Y_i to X or s.
Thus the full subposet on (1) is exactly the four-leaf star

```text
s → X → Y_1, Y_2, Y_3.                             (2)
```

Its path algebra has an elementary infinite family of bricks. Put
k^2 at X and k at each leaf. The incoming column is
(1,0)^T; the three outgoing rows are (1,0), (1,1), and
(1,lambda). The column and first row force a central endomorphism
to be diagonal, and the second row makes it scalar. The
same scalar acts at all leaves. An isomorphism between two members
then forces their parameters equal by the last row. This works
in every characteristic.

A full subposet is an idempotent corner; induction from that corner
is fully faithful. Hence its infinite family contradicts finite representation
type of the projective quotient. This proves part 1.

Distinct whole generators with the same target are the same chosen
ray, so repeated target objects give no extra poset elements. The
identity at x, if adjoined, is a least element and does
not affect the width. Arbitrary unit-modified vectors are not the elements
of this poset. In particular an ordinary loop q_x is not a
whole generator of A0(x,x) and is not included among these nonidentity
generators.

## 3. Interlacing is connectivity of proper left divisors

Let f:x→z be a nonidentity nonordinary whole Hom generator with
q_x f≠0. Let F_f be its poset of proper nonidentity left
divisor rays:

```text
u in F_f  iff  f=u v with u,v nonidentity.          (3)
```

Every such factorization has ordinary path representatives with nonzero total
product f. Section 4 of the simple-path equation note shows that
these paths are vertex-simple and every proper segment is whole. Thus
each u in F_f is whole and satisfies q_x u≠0, so
F_f has width at most two by Section 2.

Interlacing means replacement of equipollent subpaths inside at least one
nonidentity common outside context. This is the exact definition in the
parent manuscript, body.tex lines 2450–2464; no structural theorem about
contours is imported here. The interlacing classes of ordinary paths for
f are precisely the connected components of the comparability graph of
F_f.

To see this, first note that paths sharing a proper prefix
ray u are interlaced. Their suffix rays coincide by cancellation against
u. Replace the prefix path while keeping a nonidentity suffix fixed,
then replace the suffix while keeping the nonidentity prefix fixed.
If u h=v in F_f, choose an ordinary path representing the
factorization f=u h w=v w. It connects a path with prefix
u to a path with prefix v by the preceding observation.
Thus comparability chains give interlacing.

Conversely an elementary interlacing preserves a proper-prefix component. A
nonidentity common prefix supplies the common divisor directly. If only
the common suffix is nonidentity, the prefixes before that suffix have
the same ray and give the common divisor. Tautological identity replacements
cause no change. Every ordinary path of length at least two has
a proper prefix, and its prefixes form a chain, proving the
claimed correspondence. The nonordinary hypothesis excludes the empty-divisor
case of a single ordinary arrow.

## 4. An essential common ray has exactly two paths

If f supports an essential contour, F_f is disconnected. A poset
of width at most two has at most two nonempty comparability
components. Moreover, in this disconnected case each component is a chain:
two incomparable elements of one component, together with any element of
the other, would be an antichain of size three.

Each component therefore gives exactly one ordinary path representing f.
Indeed such a path must visit every divisor in its component.
If a divisor were omitted between consecutive path prefixes, its factorization
would split the corresponding ordinary arrow into two nonidentity factors;
nonzero cancellation against the preceding prefix proves this literally. The
same argument includes the first and last positions, using the identity
and f as the boundary prefixes. Conversely every component contains a
divisor, which occurs on an ordinary path for f. Its ordered
divisors determine that path and its arrows uniquely.

The two paths have no common internal object. At any common
internal object their prefixes would be whole generators of the same
Hom and hence the same ray, putting them in one component.
Finally, replacing a proper segment by another ordinary path for its
ray would give another path in the same interlacing class. Each
class is a singleton, so no such replacement is possible. This
proves part 2.

## 5. Uniqueness at a nonzero endpoint action

There are at most two ordinary nonloop arrows a starting at x
with q_x a≠0: they are whole generators, and distinct ordinary arrows
are incomparable. An essential f as above has two distinct first
arrows, each in this set. Both paths have length at least two,
since f is nonordinary.

Suppose distinct essential whole rays f,g had q_x f≠0 and q_x g≠0.
Their two ordinary paths must therefore start with the same two
arrows a_1,a_2. If, for example, f<g, the proper divisors
a_1,a_2 lie below f inside F_g. They are incomparable but belong
to one comparability component, contradicting its chain structure. The opposite
comparison is excluded symmetrically.

If f and g are incomparable, use the faithful thin projective
quotient at (x,0). Its full subposet on the lifts of
a_1,a_2,f,g has precisely the four comparisons from a_1,a_2 to
f,g. All four points are distinct: equality at a target would
identify whole generators, and f,g are not ordinary arrows. This is
the four-point crown excluded in Section 2 of the primitive-return
proof. Explicitly, one-dimensional spaces at its four vertices, with three
arrow coefficients one and the fourth lambda in k*, give pairwise
nonisomorphic bricks. This again contradicts finite type.

Thus f is unique. The opposite category proves the target assertion.
Ordinary loops are irrelevant to the count of the first arrows:
the simple-path theorem excludes a loop from a path for this whole
longer-Hom generator.

## 6. Essential rows suffice for the low-nilpotence equation group

Assume now c_x=chi implies q_x^2=0, with chi primitive, and
use the group G_chi and path sums L_chi of the simple-path
equation note. Every chi-shiftable ray is whole in a length-two Hom.

Consider one elementary interlacing

```text
p=u v w,       p'=u v' w,                           (4)
```

where v,v' represent the same nonzero ray h and at least
one outside context is nonidentity. Successor substitutions in the outside
paths give identical products and cancel from L_chi(p)-L_chi(p').
If h is unshiftable, every inside substitution vanishes. If h is
shiftable, all nonzero inside substitutions equal h^+ before applying their
contexts. Their difference is therefore zero when u h^+ w=0,
and otherwise is exactly L_chi(v)-L_chi(v').

Since the nonidentity context gives g(h)<g(f), induction on categorical
degree reduces all interlaced contour relations to smaller ones. Noninterlaced
pairs are essential. Sections 3–4 consequently give a presentation of
G_chi with exactly one candidate relation

```text
L_chi(p_f)-L_chi(p'_f)=0                             (5)
```

for each essential chi-shiftable common ray f, in addition to the
free chi-shiftable ordinary-arrow generators. No assertion of linear independence
among these rows is made.

Every row in (5) is primitive individually. If the source controls
the chi-successor, the first arrow of p_f has a surviving successor
substitution, with coefficient one. That arrow cannot occur on p'_f,
by internal disjointness and simplicity. Its coefficient in (5) is
therefore one. If only the target controls, use the last arrow.
The entries of each row are zero or plus or minus one.

Each f uses a nonzero chi-action at its source or target.
Section 5 permits at most one such row at each source slot
and at most one at each target slot. Hence there are at
most 2|Y| rows, where Y={x:c_x=chi}. This is a structural
bound, not a computation or a truncation of the problem.

## 7. Audit and remaining obstruction

The bounded independent audit checked the full-projective support in Section
2, all possible comparisons among the five star vertices, and its
explicit brick family. It also checked the divisor/interlacing correspondence,
including the exclusion of an ordinary f, the two-chain argument,
unique proper segments, and the crown argument for endpoint uniqueness.
The exact-text audit also checked the essential-row reduction over Z,
individual-row primitivity, and the bound 2|Y|. Its distinction between
partial and actual derivation lifting is incorporated below.

The proof uses the existing finite grading cover and projective incidence
quotient, one four-leaf star, and the earlier four-point crown. It
imports no old contour classification, overlap catalogue, or generated certificate.
The star is handled by the displayed module family and a full
idempotent corner; no orientation-change theorem is used.

The partial nonzero-product lifting problem is now expressed by the
distinct rows (5). For the weaker zero-product coverage target, it suffices
that their 2-primary torsion image lie in K. Individual-row primitivity
and uniqueness at a controlling endpoint do not establish saturation of
the combined rows. Actual derivation lifting and low-nilpotence Hochschild
vanishing from Section 3 of the simple-path equation note are stronger
questions and remain open. Overlap through different endpoints and the
full characteristic-two basis theorem also remain open.
