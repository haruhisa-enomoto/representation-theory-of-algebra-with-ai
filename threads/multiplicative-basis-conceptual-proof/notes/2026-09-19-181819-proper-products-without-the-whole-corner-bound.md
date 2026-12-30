Date: 2026-09-19T18:18:19+09:00
Agent: Codex (GPT-6)
Status: proved/agent; no independent audit of this replacement argument

# Proper products without the bound on the entire cyclic corner

The direct coefficient presentation and centralizer retraction in the
[companion proof](2026-09-19-181819-integral-partial-lifts-by-a-centralizer-retract.md)
remove the need to show that return-arrow variables occur in no proper
row of a cubic coefficient quotient. The stronger local statement used
for that purpose can then be removed from the basis proof: one does not
need to bound every external Hom controlled anywhere in the cyclic
corner of a nondeep return.

The proper-product proof also cites that stronger statement. We replace
that use here. All assertions below concern a normalized representation-finite
companion A=kP over an algebraically closed field, with a fixed positive
primitive fine character χ. Products are composed left to right. The
notation L,R,B, q_x, N_x, whole rays and depth is as in the companion
note.

## 1. The retained local input

We use the following established restrictions, whose proofs precede the
bound being removed in the
local-ray source.

* A one-sided controlled Hom has dimension at most three. Dimension three
  requires its controlling local ring to have length three. In particular,
  at a controlling length at least four every such Hom has dimension two.
* If whole L,R rays e:b→y, l:y→b satisfy el=q_b^a with a≥2 and
  q_b^(a+1)≠0, the two-object return lemma gives a=2 and N_b=4.
* At such a base b, there is no external B Hom with surviving χ-action
  at b. This is the four-point crown argument immediately before the
  stronger bound in the current source.
* For a whole LR product with nonlocal proper shiftable output
  rs=q_x^j f=fq_z^j, j≥1, the endpoints x,z lie in the same primitive
  cyclic corner and the middle vertex y lies outside it. At least one
  endpoint admits a whole nondeep return through y. The complementary
  path argument proving this uses the general one-sided bound, the
  two-object lemma, absence of external B Homs at a nondeep base, and the
  specified six-vertex tree. It does not use the stronger whole-corner
  bound.

For the last assertion, the same-corner reduction is the paragraph
beginning “Suppose now whole r…” in the current source. The endpoint
return is established by Steps 1–3 of “A complementary path forces an
endpoint return.” In those steps the only length bound on cross Homs
is the first item above. The earlier
[endpoint-return note](2026-09-08-131835-complementary-paths-force-endpoint-nondeep-returns.md)
also isolates this assertion before the depth-two conclusion.

The local cubic ray-ideal fact is retained: J=(q_v³: the character of
q_v is χ) deletes exactly χ-controlled endpoint depths at least three.
Its proof transfers the middle power in u q_v³ w to an outside endpoint
using the opposite-controls restriction. It does not use a proper-product
restriction. Fine weights of the quotient map to the old fine weights;
retained local characters mapping to χ are positive primitive and may
split into several distinct characters. This is the geometric part of
Sections 2–3 of the
[ray-ideal note](2026-09-08-133610-loop-truncation-and-local-return-equations.md),
without its subsequent coefficient-group application.

## 2. Depth and endpoint lengths

Take a whole nonlocal LR product

    r:x→y,       s:y→z,
    rs=q_x^j f=fq_z^j,

with j≥1 and surviving successor. At least one endpoint has a nondeep
return through y, hence has local length four. The Hom of f has length
at least j+2 and at most either controlling local length. Therefore
j≤2. No estimate at any other vertex in the cyclic corner is needed.

Suppose j=1. Pass to A/J using the preceding ray-ideal fact. The rays
r,s,f and the primitive complement g:z→x, with fg=q_x and gf=q_z,
retain the actions required by the endpoint-return argument. In
particular q_x²f=fq_z² survives, so the output remains proper and
shiftable. The quotient's L,R,B types are retained. Equality of the
surviving B actions on f identifies the fine characters of q_x and
q_z in the quotient. Apply the endpoint-return assertion to that
character. It forces an endpoint of local length four, but all its
supporting local rings have been truncated to length at most three.
This contradiction excludes j=1. Hence j=2.

It remains to show both endpoint lengths equal four. Suppose the
known return is at z, so N_z=4. We already have N_x≥4. If N_x≥5,
then

    r(sg)=q_x³,       r((sg)q_x)=q_x⁴≠0.           (1)

Thus sg is shiftable of type R: its left χ-action is zero because
s is R, and its right action is nonzero by (1). Its controlling
endpoint x has length at least five, so the general one-sided bound
makes its Hom two-dimensional. Every shiftable ray in such a Hom is
whole. Consequently r and sg are whole L,R rays forming a return of
exponent three with surviving next power, contrary to the two-object
lemma. Therefore N_x=4. The case of a known return at x is dual.

For a local output x=z, the two-object lemma already gives j=2 and
N_x=4, so the argument covers every proper whole LR product.

## 3. Transport and the ordinary return arrows

If the return through y is at z, its whole entry into z is the
original whole generator s. Write its exit as a:z→y, so as=q_z².
Then

    (fa)s=fq_z²=rs≠0,

and nonzero cancellation gives r=fa. The exit a is whole L by the
two-object lemma. A return at x gives the dual form s=bf,
rb=q_x². If both forms held, then

    r=fa,       s=bf,       f(ab)=q_x²=q_xfg,

and cancellation gives ab=q_zg. Its successor q_z²g is nonzero:
the primitive complement Hom has length at least three because
N_x=N_z=4. This is the excluded depth-one whole LR product. Thus the
two transport forms are mutually exclusive.

The unique ordinary exit and entry at a nondeep base now follow by
the existing short argument, without a bound on the rest of its
cyclic corner. If e:x→y begins with a nonidentity internal whole
factor f:x→v, write e=fa and let g:v→x be its primitive complement.
From el=q_x² one gets al=q_vg by cancellation. The Hom of g has
length at least three because N_x=4, so q_v²g≠0. The whole-factor
lemma makes a whole L; thus al is again a forbidden depth-one
whole LR product.

Every ordinary path for e therefore starts with an L arrow at x.
Indeed its first arrow has surviving left action, cannot be a local
loop since e is whole, and if it were B it would be internal by
the retained no-external-B assertion. The external outgoing chain
allows at most one ordinary L arrow at x: a nonidentity comparison
would factor an ordinary arrow. Dually every path for l ends with
the same ordinary R arrow at x. This is exactly the return-arrow
input used to eliminate the coefficient row 2c_x−a_x−b_x.

## 4. Scope of the shortening

The proof route can omit the paragraph block starting “We next prove the
stronger bound used in (4)” and ending with the “whole-corner dimension
bound” in the current local-ray source. It retains the preceding
no-external-B crown argument. Replace the subsequent use of the stronger
bound, just after the endpoint-return proof, by Section 2 above.

In Proposition `proper-ray-products`(4), the surviving statements needed
for the basis theorem are absence of external B Homs at the nondeep base
and the unique ordinary exit and entry there. The stronger intermediate
claim remains an established research result; it is unnecessary in this
replacement proof. Its previous role in the cubic split-kernel proof also
disappears because the companion argument presents G directly at arbitrary
local lengths.

This is not a removal of all local cases. The two-object and complementary
path exclusions remain, as does the single geometric quotient by cubes
which excludes depth one. With the earlier homogeneous transfer and
dimension-count alternatives, the retained exclusions need neither finite
cyclic covers nor separate explicit module families, but their Hom and
factorization checks still have to be given.

## Canonical implications

The centralizer-retraction proof requires a weaker local package than the
old cubic split-kernel route. Proper whole LR products and their unique
return transport can be proved without the bound on all external Homs
around a nondeep return's entire cyclic corner. This is a proved/agent
dependency reduction, not a stronger proper-product theorem or an
independently audited manuscript revision.
