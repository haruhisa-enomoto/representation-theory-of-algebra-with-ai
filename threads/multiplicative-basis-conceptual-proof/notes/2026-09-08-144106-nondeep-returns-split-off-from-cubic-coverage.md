Date: 2026-09-08T14:41:06+09:00
Agent: Codex; bounded independent audits by /root/audit_two_object_return
Status: proved/agent; general cubic coverage and the full basis theorem remain open

# Nondeep returns have independent coefficients in the cubic quotient

## 1. Statements

Let A0=kP be an actual categorical companion over an algebraically closed
field of any characteristic. Fix a positive primitive ray-weight character chi.
Use left-to-right products and the types L,R,B for surviving endpoint actions.
Put Y={x:c_x=chi}, J_3=(q_x³:x∈Y), and C=A0/J_3.
Let Xi be the distinct new fine characters eta_x of the retained
supporting local generators. As in the
[cubic presentation theorem](2026-09-08-140605-cubic-truncation-isolates-local-return-equations.md), set

```text
G_3=⊕_(eta∈Xi) G_eta(C).
```

These groups impose the masked Leibniz equations at nonzero products only.
Let D_chi be the set of vertices having a local external nondeep
return: whole L,R rays e:x→y,l:y→x with el=q_x² and q_x³≠0.
Write m=|D_chi|. We prove:

1. The canonical surjection G_3→G_chi(A0) has a split free kernel
   of rank m. Thus, noncanonically,

   ```text
   G_3 ≅ G_chi(A0) ⊕ Z^m.                         (1)
   ```

   The map identifies their torsion subgroups and their full 2-primary
   torsion images modulo two. In characteristic two, indicator coverage for
   every eta∈Xi therefore implies coverage for chi. Supporting local lengths
   at most three suffice for the general coverage problem.
2. If every one-sided chi-shiftable nonidentity ray in A0 is whole,
   then G_chi(A0) is free abelian, allowing arbitrary cyclic corners and
   nondeep returns. Equivalently, it suffices that there be no one-sided
   chi-Hom of dimension three controlled at local length three. In
   characteristic two this gives indicator coverage for chi.

The hypothesis in part 2 is not used in part 1. The
remaining general problem may involve three-dimensional one-sided Homs at local length
three. Neither part proves coverage in that case.

## 2. A path presentation with occurrence counts

We first record a presentation valid without any bound on local lengths.
Let E be free on the chi-shiftable ordinary arrows, including an ordinary
local loop when it is shiftable. For an ordinary path p representing
a shiftable ray t, let L_chi(p) sum the symbols of those arrow
occurrences whose replacement by their chi-successor has nonzero product. Each surviving
replacement equals t^+. Arrows may occur repeatedly; multiplicities are retained.
Then

```text
G_chi=E/⟨L_chi(p)-L_chi(p'): p,p' represent the same shiftable ray⟩. (2)
```

Successive path cuts express every ray coefficient as this sum. An
unshiftable segment has no surviving substitution and contributes zero. Conversely,
concatenation partitions the substitutions into the two factor sums, with precisely
the product's survival masks. This constructs the inverse presentation map.
It is the direct argument in Section 5 of
[the simple-path note](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
without its later coefficient-zero-or-one conclusion: that conclusion required simple
paths, whereas (2) does not.

Relations with whole common ray reduce to essential whole-contour relations.
Indeed, all their proper path segments are whole by Section 4 of
the same note. In a substitution p=u v w, p'=u v' w,
with v,v' representing h, the outside contributions cancel. The inside
contribution is zero when h is unshiftable or u h^+ w=0;
otherwise it is the row comparing v,v'. A nonidentity outside context
strictly lowers the degree of the whole common ray. Induction therefore
stays among whole common rays and ends at essential whole contours.
This is the interlacing argument of Section 6 of
[the essential-row theorem](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md),
with the whole-segment hypothesis made explicit instead of importing its square-zero
conclusion beyond that scope.

The characteristic-free
[essential-contour alternatives](2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md),
Sections 1–3, say that the common ray is B and has exactly
two paths. Either both paths are all B, or one is all
B and the other starts with L and ends with R, with only
those endpoint substitutions effective among its one-sided arrows. In the latter case the controlling
source and target local generators square to zero. Their sources, and
separately their targets, are distinct among essential whole contours. Thus each
effective one-sided ordinary variable occurs in at most one such essential row.
These assertions concern whole contours; no analogous classification of proper contours
is being assumed.

## 3. The first and last arrows of a nondeep return

Fix x∈D_chi and a pair e,l there. Write S=S_x. The existing
return theorem gives N_x=4. Suppose e=f a with a nontrivial whole
internal B ray f:x→v, where v≠x lies in S. Whole-factor extraction
makes a whole, and the product masks make it L. Let g:v→x
be the primitive complement, so fg=q_x and gf=q_v. Then

```text
f(a l)=q_x²=f(q_v g),        hence a l=q_v g.        (3)
```

The primitive-return length bound gives dim A0(v,x)≥N_x−1=3. Consequently
q_v²g≠0: (3) is a proper whole LR product of depth one
with a surviving successor. This contradicts Section 5 of
[the local-return transport theorem](2026-09-08-133610-loop-truncation-and-local-return-equations.md).
The incoming assertion is dual.

Take any ordinary path for e. Its first arrow has a surviving
left chi-action. It cannot be a local loop, since e is whole.
If it were B, its target would lie in S by the
[exclusion of external B Homs at a nondeep base](2026-09-08-080150-nondeep-return-bases-have-no-external-two-sided-homs.md).
It would then contradict (3). Thus the first arrow is L and
starts at x. Dually every ordinary path for l ends in an
R arrow at x.

There is at most one ordinary L arrow out of x: the
[external outgoing chain](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md),
Section 2, compares any two, and a nontrivial comparison would factor
one ordinary arrow. The incoming chain gives the dual assertion. Denote
these unique arrows by a_x and b_x. The whole-output masks give,
for every return pair at x,

```text
[e]=[a_x],        [l]=[b_x].                         (4)
```

For example e=a_x u has type L with first input L, so
only the a_x coefficient contributes. These equalities use whole-output equations
and remain valid in C.

The arrows and their successors survive C and remain ordinary. Their types
are retained under their new fine character: equal B endpoint successors
survive together, and zero actions stay zero. Each x now has local
length exactly three. All vertices of its original S have length three
in C, since their original lengths were three or four and all
primitive-return products survive.

## 4. Proper-output equations do not use these arrows

No global hypothesis on other one-sided Homs is needed here. We prove
that a_x has no effective occurrence in any ordinary C-path with proper
eta_x-shiftable output. Suppose such a path has form u a_x v and
the replacement u a_x^+ v is nonzero.

If u is nonidentity, the product masks for u a_x with effective
second term force u to be B and r=u a_x to be
L. If u is an identity, put r=a_x. The original no-external-B
property at x places the source z of r in the original
S_x, with z=x in the identity case. Type preservation justifies applying
that original property to the retained quotient ray u.

The [whole-corner bound](2026-09-08-090715-nondeep-returns-bound-their-whole-cyclic-corners.md),
Section 1, says that an exterior Hom with surviving action at an
endpoint in S_x has dimension two. An L Hom is exterior to
this cyclic corner, whose internal actions agree. Hence r is whole
in a two-dimensional Hom. This uses the inside action precisely as stated
in that bound; it does not bound arbitrary Homs controlled only outside S_x.

The surviving r^+v makes the final output L or B. A proper
L output contradicts depth preservation for an L input r of depth
zero. For a B output the suffix v is R. If v
is proper, the [proper-input LR theorem](2026-09-08-125807-depth-two-bound-for-one-sided-excursions.md),
Section 6, forces the Hom of r to have dimension three, a
contradiction. If v is whole, a proper shiftable whole LR product
would force a supporting local length four, impossible in C. An identity
suffix gives r itself, already whole. This proves the assertion. The proof
for b_x is dual.

In the presentation (2) of G_3, keep all proper-common-ray rows and
reduce only the whole rows as in Section 2. The former have
zero coefficients at a_x,b_x by the preceding argument. An effective a_x
in an essential whole row would be its first L arrow, requiring
its source local length two. That source is x, whose length in
C is three. The R assertion is dual. Therefore every relation in
this presentation avoids a_x and b_x entirely.

## 5. Split elimination and cubic coverage

For distinct bases x the a_x are distinct by source, the b_x
are distinct by target, and no a_x equals any b_y because their
original chi-types are L and R. Fine-character splitting makes no additional
identification. We have proved a decomposition

```text
G_3=H ⊕ ⊕_(x∈D_chi)(Z[a_x] ⊕ Z[b_x]),             (5)
```

where H may have torsion.

The variable z_x=[q_x] belongs to H. To see this without a
short-Hom hypothesis, take an ordinary path for q_x. The
[primitive-factorization theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Section 7, makes every proper nonidentity prefix a whole B ray; the nonzero
q_x² supplies its successor. Successive B-output masks make every arrow of
the path B. The same argument applies in C at its primitive
eta_x. Thus the coefficient of q_x is a sum of B-arrow coefficients,
containing none of the one-sided coordinates removed from H.

The cubic presentation theorem and (4) now identify G_chi(A0) with the
quotient of (5) by precisely one distinct row for each base x:

```text
2z_x-[a_x]-[b_x]=0.                                 (6)
```

Each row has its own unit coefficient at [a_x]. These coordinates
occur in no other row, including inside the terms z_y. Eliminating
them gives H⊕⊕_x Z[b_x]. The original kernel is free on (6)
and is split, proving (1), including the torsion assertions.

In characteristic two, let T denote the image of full 2-primary torsion
modulo two and K the span of active zero-pair equations. Section 7
of the cubic presentation theorem proves that K_3 maps into K_A; it
does not assert equality. By (5)–(6), the map identifies T_3 and T_A.
Hence T_3⊂K_3 implies T_A⊂K_A. The exact coverage criterion gives
part 1, with fine-character summands treated separately. Together with the existing
integration and marking transport, coverage for all companions at supporting local
lengths at most three suffices for the full normed-basis theorem, including
original nonbasic sizes.

## 6. Freeness when one-sided shiftable rays are whole

Assume now the hypothesis of part 2. It passes to every eta
in C: a new one-sided successor was one-sided for the old chi,
and its original whole generator survives. Fix one such eta. Its supporting
local lengths are at most three.

Every ordinary path representing a proper eta-shiftable ray t is all B.
Indeed t must be B by hypothesis. At the first non-B arrow
of a hypothetical other path, the nonzero left action on t transfers
through the preceding B prefix. This arrow is L, and the prefix
r ending there is L. The remaining suffix s is R: its
right action survives, while type B would give rsq=rq s=0.
Both r,s are whole by hypothesis. Their proper shiftable product would
be a whole LR product, requiring local length four, a contradiction.

Use (2), retaining all proper-common-ray rows and reducing whole rows to
essential contours. The proper rows now use only B variables, with their
full occurrence multiplicities. The essential whole rows have the two alternatives
in Section 2. Eliminate each mixed row at its private L variable;
it occurs in no proper row. If E_B is free on the B
ordinary arrows, and R_B consists of all proper-common-ray rows and the
all-B essential whole rows, this gives

```text
G_eta(C) ≅ E_B/R_B ⊕ Z^s.                           (7)
```

The quotient E_B/R_B is the scalar ray-weight group of an actual
ray-ideal quotient. Let J be generated by all nonidentity rays of C
that are not B, including unshiftable rays, and put Q=C/J. A ray
survives exactly when it is B and every ordinary C-path representing
it is all B. For the nontrivial direction, an ideal factorization u v w
with v not B can be expanded into a path; transfer of the
complete product's surviving B action would make its segment v B, a
contradiction. This is the precise survival argument from Section 5 of
the [square-zero freeness proof](2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md);
it uses the surviving action on the complete product, not a bound on
local lengths.

The ordinary arrows of Q are exactly the B ordinary arrows of C.
Every proper shiftable ray survives by the preceding all-paths result; every
all-B essential whole common ray survives because its exactly two paths
are all B. Thus R_B is among the scalar path relations of Q.
Conversely, for parallel paths of Q with proper common ray the row
is already included. If the common ray is whole, the interlacing reduction
stays among whole B subsegments. Every alternative for such a segment
remains B, since a non-B alternative would yield a non-B path for
the surviving full ray. Hence only the all-B essential whole rows occur.
We obtain the exact equality of integral presentations

```text
E_B/R_B = W(Q),                                    (8)
```

where W(Q) is generated by nonidentity rays with scalar additivity on
nonzero products.

The reconstructed scalar free-H1 theorem makes W(Q) free. The exact
arbitrary ray-ideal quotient interface is Section 2 of
[the unequal-action theorem](2026-09-08-033956-unequal-endpoint-actions-contain-positive-obstructions.md)
and Sections 5–6 of the square-zero freeness proof. In characteristic
other than two, use the reconstructed away-from-two projective walk cover directly.
In characteristic two, use the fixed integral companion and its same ray
ideal; the independently realized generic fibre is representation-finite. The walk cover
then proves freeness for the universal integral group W(Q), not merely
its weight dual. No characteristic-two basis theorem supplies this input.

Equations (7)–(8) make every summand of G_3 free. Part 1 now
makes G_chi(A0) free, even with nondeep returns. Finally, Section 2 of
the [proper-product theorem](2026-09-08-123852-proper-whole-products-and-cyclic-return-corners.md)
identifies a proper one-sided shiftable ray exactly with depth one in a
three-dimensional one-sided Hom controlled at local length three. This proves the
stated equivalent sufficient hypothesis. Indicator coverage and the conditional full
basis conclusion follow in characteristic two.

## 7. The remaining cubic equations concern cycle coefficients

There is a further exact presentation, with no hypothesis on one-sided Homs.
Let B0 be any actual companion with all generators supporting chi of
local length at most three. Write G_whole for its whole-output group,
proved free in the loop-truncation theorem. Adjoin a variable z_x for
each supporting root of length three. Then

```text
G_chi(B0) ≅ (G_whole ⊕ ⊕_(c_x=chi,N_x=3) Z z_x) / R, (9)
```

where R consists of precisely these two kinds of row:

```text
z_x-[f]-[g]     for whole nonidentity f,g with fg=q_x, N_x=3;
z_x-z_y        for a two-sided Hom B0(x,y) of dimension three. (10)
```

There is no z_x or cycle row at a length-two root. The
second kind has both endpoint lengths three. The assertion is about all
listed primitive factorizations, not an unproved choice of one per corner.

Endpoint equations eliminate every proper ray coefficient as z_x+[r0], with
r0 its whole generator, and identify the two endpoint expressions exactly
by the second row in (10). Local q_x coefficients are the adjoined
z_x. The power reconstruction and proper-input reduction in the cubic presentation
theorem show that it remains to check whole input pairs.

Proper whole LR products are absent at these local lengths. Local proper
BB products are the first rows in (10). For a nonlocal proper
BB product rs=q_x f, the proper-product theorem supplies a primitive reverse
for one factor. If ru=q_x, it also gives s=uf. Thus its
row follows from the whole-output row [s]=[u]+[f], the primitive-cycle
row z_x=[r]+[u], and the endpoint row [q_x f]=z_x+[f].
The other case is dual, with the necessary endpoint equality supplied by
(10) since the output Hom has a surviving second action.

For a proper whole BL product fs=q_x r, the proper-product theorem
puts f:x→v inside S_x and makes r whole L. Let g:v→x
be its primitive complement. The successor q_x²r is nonzero, and

```text
f(g q_x r)=q_x²r≠0,
q_v s=gfs=g q_x r=q_v(gr)≠0.
```

Nonzero homogeneous cancellation gives s=gr. Consequently the three rows

```text
[s]=[g]+[r],        z_x=[f]+[g],
[q_x r]=z_x+[r]
```

imply the original BL row. Every displayed output has its required successor;
in particular q_v s≠0 verifies the whole B,L row even when N_v=2
and no z_v exists. The RB case is dual. This also shows
that an ordinary L arrow cannot be the right-hand input s of
such a proper BL product, since s=gr is a nontrivial factorization.

Thus all whole-input rows follow from (10), whole-output rows, and endpoint
rows. Using the universal torsion-valued cochain and local-ring relativity exactly as
in the cubic presentation theorem proves the reverse presentation map, including
all proper inputs. This establishes (9) integrally. It does not show
that R is saturated in the free group on the right.

## 8. Dependencies, audit, and remaining problem

The new arguments use the already reconstructed product masks, whole-path facts,
essential whole-contour alternatives, external chains, nondeep-corner bounds, primitive factors,
and cubic presentation. The scalar quotient in Section 6 is an actual
quotient with the precisely matched integral-lift and topology interfaces. No new
diagram, literature source, computer calculation, or normalization black box is added.

The bounded independent audits checked the internal-factor contradiction and its
surviving complement power, ordinary-arrow uniqueness, the proper-path exclusion without a
global short-Hom hypothesis, and the primitive-cycle expression for z_x. They checked
the split quotient with torsion in H and its coverage implication. The
separate short-Hom audit checked occurrence counts, whole-only interlacing, private-variable elimination,
both directions of the actual scalar-quotient identification, and the exact topology
interface. The assembled text passed after making the first-local-loop exclusion and
proper-prefix convention explicit. A further bounded audit checked all successors and
masks in Section 7 and completeness of its cycle-coefficient presentation. These
are audits of the stated reductions and interfaces, not a fresh audit
of the entire characteristic-two program.

The characteristic-two task is now reduced to supporting local lengths at
most three. Nondeep-return relations have been eliminated independently of any
compatibility problem elsewhere. In the remaining range, a failure of freeness
requires a three-dimensional one-sided Hom. Freeness or the weaker coverage condition
when those Homs occur remains open, as does the full normed-basis theorem.

## Canonical implications

Cubic coverage now suffices in general, and all characters without a
three-dimensional one-sided Hom admit integral partial lifts. Nondeep returns no longer
require a separate compatibility theorem once the cubic presentation is solved.
The full characteristic-two goal remains open.
