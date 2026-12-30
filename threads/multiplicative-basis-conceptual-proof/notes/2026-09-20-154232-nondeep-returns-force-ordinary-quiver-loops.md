Date: 2026-09-20T15:42:32+09:00
Agent: Codex (GPT-6)
Status: proved/agent for Sections 1–4; the global localization in Section 5 remains open in this proof route; no independent audit

# Nondeep returns force loops in the original quiver

The owner asked for a direct recovery of the characteristic-two implication
“nonstandard implies an ordinary quiver loop,” starting from the conceptual
deformation proof. This investigation proves the geometric step for every
nondeep return and for the existing return-chain detectors. It does not prove
that every nonzero residual class has such a detector.

Work with a normalized representation-finite companion A0=kP over an
algebraically closed field, in any characteristic. Products are composed from
left to right. Fix a positive primitive fine character χ. At a supporting
vertex b, its local radical generator q has character χ. A whole ray generates
its entire endpoint Hom bimodule. Types L,R,B indicate whether its surviving
χ-successor is obtained only at the source, only at the target, or at both.
An ordinary loop means a nonzero class in e_b(rad A0/rad² A0)e_b, without
deleting any vertices.

## 1. Statement and retained inputs

**Theorem.** Suppose whole rays e:b→x and l:x→b, with x outside the primitive
return corner S_b, satisfy qel≠0. Then q is an ordinary loop in the full
quiver of A0. In particular S_b={b}, and b has no nonlocal two-sided
χ-shiftable Hom in either direction.

The existing two-object reduction gives

    el=q²,       q³≠0,       q⁴=0,
    e of type L,       l of type R.

We use two other already established local assertions:

1. A factorization of the primitive-character q through another vertex gives
   whole rays u:b→c and v:c→b with uv=q and vu=q_c. These are two-sided,
   and c belongs to S_b.
2. Every ordinary path of a nondeep return exit e starts with an L arrow;
   every ordinary path of its entry l ends with an R arrow. In particular
   e cannot have a nonidentity two-sided prefix and l cannot have a
   nonidentity two-sided suffix.

For item 2, a two-sided prefix or suffix in one of these one-sided products
has only two-sided ordinary paths. This is the two-sided-factor-path lemma.
Thus it really contradicts the first- or last-arrow assertion, even when
the factor itself is not an ordinary arrow.

These inputs are proved in the
[primitive-return argument](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Sections 3 and 7, the
[nondeep-return reduction](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md),
Section 3, and the
[proper-product replacement](2026-09-19-181819-proper-products-without-the-whole-corner-bound.md),
Sections 2–3. The last input uses the existing exclusion of a depth-one
whole LR product; it does not assume the theorem proved here. The
[direct coefficient proof](2026-09-19-193332-direct-coefficient-extension-by-four-point-crowns.md)
also gives the two-sided-factor-path assertion. We retain these dependencies;
we are not re-proving their earlier local exclusions.

## 2. A factorization of q produces a forbidden six-point tree

Suppose q is not ordinary. Since the multiplication basis is homogeneous
and normed, q∈rad² A0 gives a nonzero product of two radical basis elements
equal to q. The intermediate vertex cannot be b: products of two local
radicals lie in (q²). Item 1 therefore supplies u,v through c≠b.
Here c≠x because x is outside S_b.

Use faithful homogeneous projective support at b, in which rays from b
are ordered by right factorization. This poset and all its full subposets
have representation-finite incidence algebras. One can construct the
required finite homogeneous category directly, using the labels below
together with (b,0), by the
[homogeneous projection lemma](2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md),
Section 1. No covering-module classification is needed.

Retain these six points, labelled by their nonzero rays from b:

    U=u,       B1=q,       B2=q²,       V=q²u,
    X=e,       Y=qe.

They are distinct: their underlying vertices are respectively c,b,b,c,x,x,
and the two occurrences of each vertex have different positive weights.
The point V survives because (q²u)v=q³≠0. The following comparisons occur:

    U --v--> B1 --q--> B2 --u--> V,
                  |       ^
                  e       l
                  v       |
                  Y       X.

Every path in this tree acts nontrivially. In particular uve=qe,
el=q², elu=q²u, and uvqu=q²u. The full order is exactly the path order of
the displayed tree. There are just five pairs not already comparable by
its paths; we check both directions of each.

* U and X: uh=e is forbidden by the two-sided-prefix assertion. If eh=u,
  then ehv=q; this primitive return would make e two-sided, a contradiction.
* B1 and X: qh=e contradicts wholeness of e. A return eh=q again makes e
  two-sided.
* B2 and Y: q²h=qe cancels to qh=e; qeh=q² cancels to eh=q. These are the
  preceding two impossibilities.
* V and Y: q²uh=qe cancels to quh=e, again making e proper. In the other
  direction qeh=q²u gives eh=qu. Multiplying by v and cancelling e in
  ehv=q²=el gives hv=l. This is a forbidden two-sided suffix of l.
* X and Y: eh=qe requires a local ray h at x of character χ. Primitivity
  makes h the supporting local generator, so e would be two-sided. A map
  from Y to X has negative categorical degree and cannot exist.

All cancellations concern nonzero parallel ray products. In the first
two items, a return eh=q has a surviving successor because qe≠0; the
primitive-return argument applies whether or not h was initially whole.

The incidence algebra of this six-point poset is representation-infinite.
For an elementary dimension proof, put dimension two at B1,B2 and dimension
one at the four leaves. Its representation variety is affine space of
dimension 12. The vertex base-change group also has dimension 12, but its
common scalar subgroup fixes every representation. Every orbit therefore
has dimension at most 11, so there are infinitely many orbits of this fixed
dimension vector. Finite representation type would give only finitely many
such orbits, a contradiction.

Thus q is ordinary. Any additional vertex of S_b would factor q through
that vertex, so S_b={b}. The existing exclusion of two-sided Homs outside
S_b now excludes every nonlocal two-sided χ-successor incident to b.

This proves the theorem in every characteristic. The argument establishes
a loop of A0 itself, not merely a loop in a corner obtained by deletion.

## 3. Proper whole LR products are necessarily local

The current proper-product theorem says that a proper χ-shiftable product
of whole L,R rays r:x→y and s:y→z has the form

    rs=q_x²f=fq_z²,

where x,z belong to one primitive return corner, and one endpoint has a
nondeep return through y. The theorem above makes the primitive return
corner at that endpoint a singleton. Consequently x=z, f=1_x, and

    rs=q_x²,       q_x³≠0,       q_x⁴=0,

with q_x an ordinary loop.

Hence the previously retained nonlocal transport alternatives for proper
whole LR products are empty. They may be used inside the earlier proof
of the depth-one exclusion and then eliminated by this additional argument;
one must not delete those upstream arguments before checking the dependency.
The final coefficient verification no longer needs to treat a nonlocal
proper whole LR output. Proper BL/RB products and products with proper
inputs are unaffected by this assertion.

For every existing return-chain detector of a residual class, its base
therefore carries an ordinary loop. This remains true when the detector
needs three objects instead of two, or its diagonal middle insertions vanish.

## 4. The indicator family preserves the ordinary radical grading

Here is the transport back to the original algebra, independent of the
localization question. Let A_t be any scalar fibre of the associative
zero-pair indicator family. On its common ray-labelled vector space the
old nonzero basis products are unchanged, while a changed zero product is

    r ·_t s = a_(r,s) r q_y s.

The expression on the right is evaluated in A0; q_y is a nonidentity local
radical generator. The coefficients a_(r,s) may be zero. Idempotent products
are fixed.

Let J be the span of the nonidentity rays. Positive categorical degrees
make J a nilpotent ideal in every fibre, and A_t/J is the fixed product of
copies of k. Thus J=rad A_t=rad A0 as vector subspaces.

The powers J0^n in A0 are ray-spanned. A ray lies in J0^n exactly when it
is a nonzero product of at least n radical basis elements, because the
basis is multiplicative. For rays r∈J0^p and s∈J0^q, every new correction
r q_y s belongs to J0^(p+q+1). Therefore J0^p ·_t J0^q⊆J0^(p+q).
This gives (rad A_t)^n⊆J0^n.

Conversely, every nonzero old product of n radical basis elements has all
its partial products nonzero. Each multiplication along it is unchanged in
A_t. The ray basis of J0^n is consequently contained in (rad A_t)^n.
Thus all these ordinary radical powers coincide, and the identity on their
common graded vector space induces an algebra isomorphism

    gr_rad A_t ≅ gr_rad A0.

In particular the ordinary quiver, with its labelled vertices and arrow
spaces, is constant throughout the family. The reconstruction theorem
identifies the original basic algebra with an appropriate fibre. Every
ordinary loop established in Section 2 therefore transfers to that algebra.
This is equality of associated graded algebras across the family, not a
claim that an algebra is isomorphic to its own ordinary radical grading.

## 5. The precise global step still missing

The established coverage theorem says that positive Hochschild classes are
spanned by zero-pair indicators. The return-chain theorem supplies nonzero
classes when a nondeep return has an active middle insertion. Neither
assertion proves the converse localization:

    Every nonzero residual class is detected at a nondeep return.

That assertion would now prove the requested loop-free standardness result.
For each nonzero marking, its detecting return would give an ordinary loop
by Section 2, and Section 4 would transfer it to the original algebra.
The localization assertion is stronger than the first target itself.

There is an exact algebraic way to state the remaining obstruction. Let
G_χ be the existing free abelian presentation on coefficients [r] of
shiftable rays, with all nonzero-product Leibniz equations imposed. Put

    H_χ = G_χ / < [r]+[s] : rs=0 and r q_y s≠0,
                            with middle generator of character χ >.

Hom(H_χ,M) gives the full normalized weight-χ derivations with coefficients
in M: each extra relation is exactly the Leibniz equation on an active
zero pair. In particular the modulo-four Bockstein theorem gives

    HH²(A_F2)_χ=0
      iff every homomorphism H_χ→F2 lifts to H_χ→Z/4.

For the reverse direction of this equivalence, vanishing makes the
Bockstein zero, so each derivation class lifts to HH¹ over Z/4. The
remaining difference is an inner derivation, which lifts by lifting its
defining element. Thus actual normalized derivations lift as well.
This uses the existing surjectivity of the Bockstein, not an assumed
Hochschild base-change identity.

Eliminating nondeep-return rows removes the explicit coefficients 2[q_x]
from the presentation of G_χ. It does not by itself prove this lifting
property after the zero-pair rows are added. Mixed cycles of those rows
with whole-output rows remain to be controlled. Freeness of G_χ alone
does not establish the needed assertion about its quotient H_χ.
This is an equivalent-strength criterion for vanishing in each character,
not a completed proof of vanishing or a counterexample to localization.

The attempted route through two-object restriction also stops here:
restriction was classified locally, but its universal injectivity was
never proved. The new six-point argument repairs the ordinary-quiver step
after detection; it does not silently supply injectivity.

For comparison only, the classical full conclusion is consistent with
Bongartz, *On representation-finite algebras and beyond*, arXiv:1301.4088v2,
the theorem labelled `char2` in Section “The case of characteristic 2,”
source lines 750–769. Its classification uses subsets of specified
penny-farthings, whose square relation uses an ordinary loop. The source
was checked in `references/items/arxiv/1301.4088v2/source/arxiv-source.tex`.
That classification is not an input to any proof above and is not being
claimed as a new result. The outstanding problem is recovering its
loop-free consequence within the present conceptual route.

## Canonical implications

The nondeep-return geometry strengthens: its primitive return corner is a
singleton and its base generator is an ordinary loop of the full algebra.
The proper whole LR classification consequently has only its local case.
The indicator family also preserves the ordinary radical associated graded
algebra, so ordinary loops transport to every marked form. These conclusions
are proved/agent with the explicit local dependencies above; no separate
review or computation was performed. The live manuscript was not edited.

The general first target remains open in this proof route. The next substantive
question is global localization, or the weaker modulo-four lifting statement
for loop-free companions. Finding a loop in a selected corner and showing
that indicators span cohomology are not substitutes for that step.
