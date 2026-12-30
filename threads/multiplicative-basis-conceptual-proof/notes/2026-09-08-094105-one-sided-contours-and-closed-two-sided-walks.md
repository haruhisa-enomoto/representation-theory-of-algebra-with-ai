Date: 2026-09-08T09:41:05+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; integral compatibility of contour periods remains open

# One-sided contours and closed two-sided walks

## 1. Setting and conclusions

Let A0=kP be an actual categorical companion of a basic representation-
finite algebra over an algebraically closed field, in any characteristic.
Fix a positive primitive ray-weight character chi and put
q=sum_(c_x=chi) q_x. A chi-shiftable ray has type L, R, or B
according as only qr, only rq, or both are nonzero. In type B
the two products are the same ray r^+. Composition is left to right.

An essential whole common ray f has the two ordinary paths and
unique proper segments supplied by the
[two-branch theorem](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md).
We prove:

1. If f has type L, exactly one first arrow of its two paths
   has type L, and the other has type B. Dually, a type-R
   f has exactly one R terminal arrow and one B terminal arrow.
2. The effective substitution row for a type-L f is

   ```text
   [a] - [b_1] - ... - [b_m] - [ell] = 0,   m>=1,   (1)
   ```

   where a is its L first arrow, b_1...b_m is the initial
   all-B part of the other path, and ell is that path's
   first L arrow. The type-R assertion is dual.
3. A type-B essential whole common ray f:x→z satisfies
   f A0(z,x)=0.
4. In the square-zero character setting, the subsystem of all type-L
   essential rows is a directed graph with outdegree at most one.
   Eliminating its one-sided variables leaves at most one period per
   component. Every such period is the sum of the B-arrow occurrences
   of an actual closed directed ordinary walk. The R subsystem has
   the dual description.

Part 4 concerns these two subsystems separately. It neither discards
the type-B essential rows nor proves saturation after including them.
Closed walks in that statement are words in the ordinary quiver;
their total products need not have been shown nonzero.

## 2. The endpoint and product facts used below

The [product-mask proof](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md),
Section 2, gives the following facts for nonzero products with
chi-shiftable output. If the output is L and the first factor
is L, only substitution in that first factor survives. If the
first factor is B, the second factor is L and both substitutions
survive. For a B output, the factors are either both B or
of types L,R. The dual statements hold for R output.

We will also use the following precise interpretation of a successor.
If nonzero rays u,v have the same endpoints and their full ray
weights differ by chi, with v deeper than u, then the endpoint
chain and primitivity identify v=u^+. Indeed the difference is a
positive integer multiple of the controlling local-generator character, so
that multiple is one. Equality of categorical degrees alone is not
being used for this identification.

Use the finite thin grading cover modulo an integer greater than
twice the maximum categorical degree. The faithful quotient of its
projective at (x,0) is an incidence algebra of a representation-finite
poset. We use the lift of a ray r:x→y at height g(r)
as a point in its support. A comparison r→s means an actual
ray equality r h=s. These are the constructions checked in Sections
2–4 of the
[primitive-return proof](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md).

## 3. Exactly one first arrow is two-sided

Let f:x→z have type L, and write its two ordinary paths as
a_1 v_1 and a_2 v_2. Each v_i is nonidentity. The first
arrows are distinct and have distinct targets, by simplicity and internal
disjointness. Since q_x f≠0, each a_i has type L or B.

Suppose both have type B. In the projective support take the
four points a_1,a_2,f,q_x f. Each a_i is below f. It is
also below q_x f, because its B action transfers the shift to
v_i. The first two points are incomparable, since the a_i are
distinct ordinary arrows. The last two are incomparable: a reverse
comparison would express a whole ray as a proper endpoint layer,
and f h=q_x f would give a target action of full weight
chi and make f B. Thus the full subposet is the four-point
crown. Its four one-dimensional vertex spaces, with three arrow coefficients
one and the fourth lambda in k*, give infinitely many pairwise
nonisomorphic bricks. This contradicts finite type.

Suppose instead both a_i have type L. Consider the six points

```text
1_x, q_x, a_1, a_2, q_x a_1, q_x a_2.              (2)
```

Their full subposet is exactly the tree

```text
1_x → q_x → q_x a_1, q_x a_2,
1_x → a_1, a_2.                                    (3)
```

Here are all the extra-comparison exclusions. A comparison q_x→a_i
would put an ordinary arrow in a proper endpoint layer. If
a_i h=q_x, then a_i(h a_i)=q_x a_i≠0. The local ray
h a_i has full weight chi; primitivity and the endpoint chain
identify it with the first target generator. That would make a_i
B. A comparison a_i→q_x a_i is excluded by the same target-action
argument. Comparisons a_i→a_j or q_x a_i→q_x a_j for i≠j
factor an ordinary arrow, using nonzero cancellation in the second case.
Any q_x a_i→a_j would put a whole arrow in a proper source
layer. The reverse comparisons toward 1_x or from q_x a_i toward
q_x have negative degree.

It remains to exclude a_i h=q_x a_j for i≠j. Multiply by
v_j and compare with a_i v_i=f. Additivity of full ray weights
gives

```text
weight(h v_j)=weight(v_i)+chi.
```

Consequently h v_j=v_i^+. But a_i is L and a_i v_i=f
is L, so the product-mask rule gives a_i v_i^+=0. This contradicts
a_i h v_j=q_x f≠0. Thus (3) is the full subposet.

The path algebra of (3), an orientation of affine D5, has an
explicit infinite family. Put k^2 at 1_x and q_x, use the
identity between them, and put k at the four leaves. Use the
four outgoing rows (1,0), (0,1), (1,1), and (1,lambda). The first
two and the identity make the common central endomorphism diagonal;
the third makes it scalar. The fourth then fixes lambda under
isomorphism. Every member is a brick, in every characteristic. This
again contradicts finite type.

Both uniform possibilities are excluded. Exactly one first arrow is
B and one is L. Applying this proof to the opposite category
gives the assertion at a type-R target. No square-zero or ordinary-
support-loop assumption entered this argument.

## 4. The exact masked rows

On the path beginning with the L arrow a, the L-output product
rule kills every substitution after a. Its effective sum is [a].
On the other path, transfer the source action along its initial
B arrows. A first non-B arrow must occur, since an all-B path
would make f B. That first non-B arrow is L, by the
same product rule; call it ell. Substitution in each initial B
arrow and in ell survives and equals q_x f. Every later
substitution vanishes. This proves (1). The arrows displayed there are
distinct, by path simplicity and internal disjointness.

For a type-R f, let a be its R terminal arrow and
let ell be the last R arrow of the other path. Write
b_1...b_m for the nonempty B suffix after ell. The corresponding
row is again [a]-[ell]-sum_j[b_j]=0. This is a literal formula
for substitution coefficients, before the sign change sometimes used for
R variables in the general product graph.

## 5. No return from an essential two-sided whole ray

Let f:x→z have type B and suppose f A0(z,x)≠0. The whole
B return theorem, Section 3 of the primitive-return proof, gives a
whole reverse ray g with f g=q_x. Write the two ordinary
paths of f as a_i v_i and put h_i=v_i g. Then

```text
a_i h_i=q_x,       a_i(h_i a_i)=q_x a_i≠0.          (4)
```

The local ray h_i a_i has full weight chi. As in Section
3 it is the primitive target generator, and a_i is B.
Moreover h_i is whole: otherwise sliding its positive endpoint power
through a_i would express q_x as a positive power times a
nonidentity return. Positive degrees and the local ray chain exclude
that expression.

Thus both pairs (a_i,h_i) satisfy the hypotheses of Section 4
of the primitive-return proof. Their outgoing rays a_i must form
a chain. Distinct ordinary arrows cannot be comparable, a contradiction.
That primitive-return chain argument does not assume q_x^2≠0. This
proves part 3, including at square-zero supporting generators. Local
nonwhole powers, such as the common power in a penny-farthing, are
outside this assertion.

## 6. One-sided periods are closed two-sided walks

Assume now q_x^2=0 whenever c_x=chi. The
[simple-path presentation](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
Section 5, and the two-branch theorem, Section 6, present G_chi
using shiftable ordinary-arrow variables and one row for each essential
shiftable whole ray.

Take only the type-L essential rows. Make a graph whose vertices
are all L ordinary arrows. For (1), put an edge a→ell
with label [b_1]+...+[b_m]; its equation is [a]-[ell] equal to
that label. There is at most one outgoing edge at any vertex:
such an edge comes from an essential whole ray with the source
of a as controlling source, and the two-branch theorem makes that
ray unique. Loops do not occur, since a and ell have different
source objects on internally disjoint simple paths.

In the underlying undirected multigraph, retaining opposite edges as distinct,
every connected component is a tree or has one cycle. In the
latter case its cycle is directed:
outdegree at most one forces the orientations around it to agree.
Integral elimination along a spanning tree leaves one free L coordinate
per component and, on a cyclic component, the single equation

```text
sum_(edges on the directed cycle) sum_(b in its B prefix) [b]=0. (5)
```

The B prefix labeling a→ell starts at the source of a
and ends at the source of ell. Thus the prefixes around
this directed cycle concatenate to a closed directed ordinary B walk.
Its occurrence-count vector is exactly (5), with all coefficients nonnegative.
The walk can repeat arrows, and no survival of its total product
is asserted. These qualifications prevent an unwarranted primitivity conclusion.

The R graph has the same construction from Section 4. Its
edge a→ell is labelled by the B suffix running from the
target of ell to the target of a. Following a graph
cycle in reverse order therefore concatenates those suffixes into a closed
directed B walk, again giving (5).

These eliminations concern disjoint sets of one-sided ordinary-arrow variables,
so they can be performed together. The remaining type-B essential rows
must still be imposed, with the eliminated variables substituted into them.
No independence of those remaining rows and the periods (5) is
claimed.

## 7. The remaining mixed rows can use interior arrows

The masks give a useful exact distinction for a path with B
output. It can be all-B, or its effective substitution sum is

```text
sum_(initial B prefix) [b] + [ell_L] + [ell_R]
                         + sum_(terminal B suffix) [b].       (6)
```

To prove (6), strip off successive initial B arrows. At each
cut the remaining suffix is B and both shifted terms survive.
At the first L arrow, the remaining suffix is R. Strip
terminal B arrows from that suffix using the dual rule. Its
last R arrow supplies the remaining contribution; all substitutions strictly
between the displayed L and R arrows vanish. Empty B prefixes
and suffixes are allowed, but their emptiness has not been proved
for essential paths.

This matters for a proposed further elimination. An L arrow which
is literally first in a B essential path is a sink of
the L graph: an outgoing L row would give a second essential
whole ray at that controlling source. The dual assertion holds for
a literal R terminal arrow. However, with a nonempty B prefix,
ell_L is based at an interior object, so controlling-source uniqueness
does not make it a sink. Moreover another B row may enter
the same graph component through such an interior arrow. Even an
endpoint sink therefore need not give a private component variable after
tree elimination.

Thus the rows from B essential contours cannot presently be eliminated
by a private-variable argument. An attempted induction that a B first
arrow makes the whole path all-B is invalid: the product types
B,L,R satisfy every product mask and give a B output. This
is a statement about the permitted masks, not an asserted example
of an actual representation-finite companion. The missing restriction concerns
the interior L/R positions in essential paths.

## 8. Audit and remaining problem

The independent auditor checked the two forbidden full subposets, every
missing comparison, the two explicit infinite families, and the substitution
formula. Its requested use of full ray weights, rather than categorical
degrees alone, is incorporated in Section 3. It separately checked
Section 5 at local length two and the whole-reverse-factor argument.
The exact-text audit checked Section 6 including multiedges, isolated vertices,
both orientations of the closed walks, and the unrestricted repetition of
B arrows. The auditor also rejected the private-variable proposal described
in Section 7; its precise mask error and missing hypothesis are
recorded there. That proposal is not a proved assertion of this note.

This proof uses the already reconstructed finite grading cover, projective
incidence quotient, primitive-return chain, and product masks. It adds the
displayed six-point tree argument and imports no old endpoint-factor lemma,
contour classification, or generated diagram certificate.

The remaining square-zero question is integral compatibility of the closed-
walk periods with the two-sided essential rows. The result does not
prove their combined lattice saturated, the weaker coverage condition T⊂K,
or vanishing of actual positive Hochschild classes. The full characteristic-
two normed-basis goal remains open.

## Canonical implications

Controlled-contour geometry now includes the endpoint-type restriction and
absence of reverse products for essential whole B rays. In the
square-zero case, one-sided contour periods have the closed-walk description
above. These strengthen the existing contour claim without resolving global
indicator coverage.
