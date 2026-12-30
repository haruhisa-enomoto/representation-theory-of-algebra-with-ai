Date: 2026-09-19T19:33:32+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-checked, without an independent audit

# Direct coefficient extension by four-point crowns

A four-point crown argument makes the remaining coefficient equations
particularly simple: equations that share a one-sided ordinary-arrow
variable have the same two-sided label. Each connected component of
their bipartite graph therefore has one constant label. Its equations
are solved by one free parameter, over any abelian coefficient group.

This proves the free-extension theorem without the separated-quiver
forest argument or any classification of essential two-sided contours.
In particular, the conditional mixed-terminal analysis, including its
nine-object exclusion, is unnecessary. The exclusion of one-sided
essential whole contours and some proper-product geometry remain.

## 1. Setting and statement

Let A=kP be the normalized categorical companion of a finite-dimensional
representation-finite algebra over an algebraically closed field, in
any characteristic. Use right modules and compose paths from left to
right. Fix a positive primitive fine character χ. At an object x,
put q_x equal to the local radical generator when its character is χ,
and put q_x=0 otherwise. Write q=Σ_x q_x.

A nonidentity ray r is shiftable if there is a ray r⁺ with character
ℓ(r)+χ. The three types are

    L: qr=r⁺, rq=0;   R: qr=0, rq=r⁺;   B: qr=rq=r⁺.

A whole ray generates its endpoint Hom; the whole local ray is the
identity. Its endpoint radical layers are called proper rays. Ordinary
arrows are the rays with no nontrivial radical factorization.

Let G be the abelian group on shiftable nonidentity rays, with the
masked Leibniz relations at nonzero products only. Thus a homomorphism
G→M gives coefficients of a normalized cochain D(r)=d_r r⁺ with
values in an abelian group M, whose Leibniz defect vanishes on every
nonzero product.

By the [centralizer quotient theorem](2026-09-19-175008-two-sided-successors-as-a-finite-type-quotient.md),

    C={a∈A:aq=qa},   I={c∈C:qc=0},   C/I=kQ

is a representation-finite ray linearization. Its nonidentity rays
are exactly the B rays of A. Let

    W=Z⟨[b]: b a B ray⟩ / ⟨[rs]−[r]−[s]: r,s,rs of type B⟩.

This is the scalar coefficient group of Q and is free by the preceding
scalar-normalization theorem. There is a natural map i:W→G.

**Theorem.** The map i is injective with free abelian cokernel. More
precisely, the graph constructed below has c connected components,
including its isolated vertices, and

    G ≅ W ⊕ Z^c

through i. Consequently every compatible assignment of B coefficients
extends to all nonzero-product equations over every abelian group.

The retained local inputs are the elementary product masks, whole-path
and endpoint-chain facts, primitive reverses of whole B rays with a
nonzero reverse product, the four-point crown exclusion, and the
following two packages.

* There are no essential whole L or R common rays. Equivalently, all
  ordinary paths for a whole one-sided ray are connected by replacements
  of equal-ray proper subpaths with a nonidentity outside context. Such
  replacements are called interlacings. Ordinary paths for whole
  shiftable rays are vertex-simple, and their nonempty segments are whole.
* One-sided depth preservation, the proper whole BL/RB restriction,
  and the existence of transport of every proper whole LR product to
  a local nondeep return are retained. A local nondeep return consists
  of whole L,R rays e:x→y, l:y→x with el=q_x² and q_x³≠0; its
  base has local length four. No proper whole LR product has depth one.

Section 7 gives the smaller proper-product statement needed here.
Neither uniqueness of transport nor uniqueness of the ordinary exit
and entry at a return base is an input. The [previous extension proof](2026-09-19-190139-one-sided-coefficients-over-the-centralizer-forest.md)
records the product and local-relativity interfaces used below.

## 2. Elementary path facts and one-sided coefficients

Say that a B ray has an LR factorization if it is a nonzero product
of an L ray and an R ray. Any ordinary path for a B ray which is
not all B gives such a factorization: cut immediately after the first
L arrow and include its preceding all-B prefix in the left factor.
The product masks make the remaining factor R.

A B ray with an LR factorization cannot be the first factor of a
shiftable BL product or the second factor of a shiftable RB product.
For the first assertion write b=uv with u L and v R and suppose
bs has type L. Its surviving source action gives

    qbs=bqs=u(vqs)≠0.

Thus vqs≠0 with v of type R and s of type L. The product masks
force vs=0: otherwise the surviving insertion would make vs shiftable,
but no nonzero shiftable output allows R,L input types. This contradicts
bs≠0. The other assertion is dual.

If a whole L ray has an ordinary path starting with an L arrow a,
then every ordinary path for it starts with a. Indeed every proper
prefix of the given path is L. A B prefix would have an LR
factorization and could not be followed to give an L output. All
paths are interlaced by the retained one-sided-contour exclusion.
In an interlacing which changes the first arrow, the replaced proper
prefix is a whole L ray of smaller positive categorical degree.
Induction preserves its first arrow. Replacements farther along the
path preserve it directly. The dual assertion says that a whole R
ray with a path ending in an R arrow b has every path ending in b.

Let E be free on symbols X_a for ordinary L arrows and Y_b for
ordinary R arrows. For a whole L ray r choose an ordinary path,
let a be its first L arrow, and let p be the all-B prefix before a.
For a whole R ray s use its last R arrow b and the all-B suffix p'
after it. Define initially in W⊕E

    d_r=[p]+X_a,       d_s=Y_b+[p'].                 (1)

An empty prefix or suffix has scalar sum zero. These formulas are
path independent. For L rays, induct on degree and use interlacing.
A replacement after the first L arrow does not change (1). Otherwise
the common prefix is all B and transfers the source action to the
replaced segment h. If h is L, use induction. If h is B, the
remaining suffix is L; the preceding BL observation makes every
ordinary path for h all B. Their scalar sums all equal [h] in W.
These are all possibilities. The R argument is dual.

Concatenation proves all whole-output equations with L or R output.
In particular a whole BL product rs=t gives d_t=[r]+d_s, whereas
an L first factor and L output give d_t=d_r. The latter assertion
allows an unshiftable second factor. The R equations are dual.

For a whole B ray f represented by a path whose first arrow a is
L and whose last arrow b is R, the remaining equation is

    X_a+Y_b=[f].                                  (2)

Indeed f=av with v whole R; its chosen path ends in b, so (1)
gives d_v=Y_b and the LR product equation gives (2).

Every whole LR equation reduces to one of these equations. Strip
the initial all-B portion of the L input and the terminal all-B
portion of the R input. The middle ray f is whole by the whole-factor
lemma and is B by transfer of the surviving outside actions. Additivity
in W strips exactly the same scalar portions from the output.

## 3. A common one-sided first arrow forces comparability

Fix an ordinary L arrow a:x→y. Suppose B rays f and t both have
ordinary paths starting with a. They need not be whole. Then f and
t are comparable by right factorization.

Suppose otherwise. In faithful projective support at x consider

    lower points: q_x, a;    upper points: q_x f, q_x t.          (3)

All four upward comparisons exist. The comparisons from q_x are
immediate. Writing f=av and using that f is B gives
q_xf=fq_z=a(vq_z), and similarly for t.

The lower points are incomparable. A factorization through q_x
would factor the ordinary arrow a. If ah=q_x, then

    a(ha)=q_xa≠0.

The local ray ha has character χ. Since χ is primitive, ha is
the local generator q_y of that character. Thus aq_y=q_xa≠0,
contradicting type L. Comparisons between the upper points cancel
q_x and compare f,t. An upper point cannot lie below a, since
this factors a through q_x; it cannot lie below q_x by positivity
of categorical degree. The four points therefore form a full crown,
contrary to finite representation type. This proves comparability.

The dual statement applies to B rays whose paths end in a fixed
ordinary R arrow. This argument uses only the four-point crown,
not the separated quiver of Q.

## 4. Whole-output equations sharing a variable have the same output

Suppose whole B rays f,t have paths starting with the same ordinary
L arrow a and ending in ordinary R arrows. We claim f=t.

By Section 3 they are comparable. If, say, fh=t with h nonidentity,
the product masks make h B. Write the chosen paths as f=av and
t=aw. The whole tails v,w are R, and cancellation gives

    vh=w.

The RB observation of Section 2 shows that every ordinary path for
h is all B. Concatenating a path for v with such a nonempty path
gives a path for w ending in a B arrow. But w has its chosen path
ending in an R arrow, and the last-arrow assertion of Section 2
requires every path to end in that same R arrow. This is a
contradiction. The other strict comparison is excluded in the same
way. The dual argument proves the assertion for a common ordinary
R last arrow.

Consequently two equations (2) sharing any variable have exactly the
same ray f on the right. No classification of the paths of an
essential B common ray has entered the argument. It is unnecessary
to distinguish ordinary from decomposable rays of Q.

## 5. Local nondeep-return equations fit the same pattern

Consider a local nondeep return el=q_x². Every path for the whole
L exit e starts with an L arrow. To prove this, suppose it starts
with a B arrow u:x→v, and write e=uc. Then c is whole L and

    u(cl)=q_x²≠0.

The whole B ray u has a nonzero reverse product, so it has a whole
primitive reverse g with ug=q_x and gu=q_v. Cancelling u gives

    cl=q_v g.

This is a proper whole LR product of depth one with surviving
successor: u(q_v²g)=q_x³≠0. It contradicts the retained exclusion
of depth one. A local first arrow is already excluded by wholeness.
The dual proves that every path for l ends in an R arrow. Section 2
makes these first and last arrows well defined for each e and l;
call them a and b. No assertion that all exits at x use the same
a, or all entries use the same b, is needed.

The return equation is therefore

    X_a+Y_b=2[q_x].                               (4)

Its variables occur in no whole-output equation (2). For example,
if a whole B ray f has a path starting with a, compare f with
q_x² by Section 3, using the path el for q_x². A factorization
q_x²h=f violates wholeness. A factorization fh=q_x² gives f a
primitive reverse g' with fg'=q_x. Substituting the path for f
starting with a makes a have a primitive return, and hence makes
a B as in Section 3. Both are impossible. The incoming argument
is dual.

Two return equations sharing an L variable have the same base x,
because that variable's source is x. Two sharing an R variable
have the same base because its target is x. Thus they have the
same label 2[q_x]. This uses neither uniqueness of the ordinary
exit and entry nor the absence of external B Homs at the base.

## 6. One constant label on each component

Make a bipartite graph on all ordinary L and R variables. Include
all edges (2) and (4), with the indicated label in W. Repeated
edges are allowed. By Sections 4–5, edges meeting at a vertex have
the same label. Hence each component containing an edge has one
label ω∈W.

Let T be the quotient of W⊕E by these edge equations. On a
component with label ω, the equations are solved exactly by

    X_a=ω+z,       Y_b=−z,                        (5)

with one free parameter z. Connectivity shows that every solution
has this form. An isolated vertex contributes one free parameter
as well. Consequently T≅W⊕Z^c, preserving W. Equivalently, after
subtracting ω from the L variables and changing signs on the R
variables, the equations merely identify variables in a component.
There is no remaining cycle-label calculation or saturation question.

We verify T=G. The map T→G is defined by the ray coefficients:
(2) is a whole-output Leibniz row expanded along a path, and (4)
is a local-return row together with [q_x²]=2[q_x] in W.

In the other direction use T-valued coefficients. Give B rays their
classes in W and whole one-sided rays their coefficients (1). For
proper one-sided rays put

    d_(q_x^j r)=j[q_x]+d_r,
    d_(s q_z^j)=d_s+j[q_z],                       (6)

with r,s whole and only shiftable displayed rays considered. The local
class [q_x] or [q_z] exists whenever it occurs in (6). Give identities
and unshiftable rays coefficient zero. Let μ=dD be the Leibniz defect.

All local-input equations hold by (6), by the equations of W, and
by the endpoint-socle property for noncontrolling local actions. At a
zero product with a local input all substitutions vanish: active zero
pairs have types R,L. The identity dμ=0 therefore gives, for local b,

    μ(br,s)=bμ(r,s),   μ(r,sb)=μ(r,s)b,
    μ(rb,s)=μ(r,bs).                              (7)

A nonzero unshiftable output has no effective substitutions. Whole
outputs have already been checked in Section 2 and in (2). Every
BB product, proper or whole, is handled in W.

For a proper whole BL product rs=q_x f, the retained restriction
gives r a whole primitive reverse u, with ru=q_x and ur=q_y.
Here u is shiftable B. The surviving successor makes q_y s nonzero;
the equality q_y(uf)=q_y s and cancellation give uf=s. This is a
whole BL product, so d_s=[u]+d_f. Since [q_x]=[r]+[u] in W,
formula (6) gives d_(rs)=[r]+d_s. The RB case is dual.

A proper whole LR product is local, when (4) applies, or has a
transport r=fa, as=q_z², or the dual form. In the first form the
cocycle identity on f,a,s gives μ(r,s)=0: μ(a,s)=0 is a local
return row, μ(f,as)=0 has local input, and μ(f,a)=0 has whole
L output. Existence of either transport form suffices.

For proper inputs and B output, the BB case is already in W; in
the LR case extract the outside endpoint powers and use (7) to
reduce to whole inputs. For L output with a B first factor,
balance middle powers and transfer them across that B factor.
For L first factor and L output, depth preservation allows removal
of the first factor's source power, leaving a whole output. The
whole-factor lemma makes the other input whole; use (7) and the
whole-output equation. The R cases are dual. These exhaust the
product masks, so all nonzero-product equations hold in T.

Thus there is also a map G→T. In G, every coefficient is already
expressed in terms of B rays and ordinary one-sided arrows by
(1) and (6). The maps are inverse on those generators, and hence
everywhere. This proves the theorem. All verification works over
arbitrary abelian coefficients; no division or prior freeness of G
has been used.

## 7. The smaller proper-product input

The [shortened proper-product proof](2026-09-19-181819-proper-products-without-the-whole-corner-bound.md)
can be shortened further for this application. Retain its endpoint-return
assertion: for a whole nonlocal LR product

    rs=q_x^j f=fq_z^j,   j≥1,

with surviving successor, the endpoints lie in the same primitive
cyclic corner and at least one endpoint has a local nondeep return
through the middle object. That endpoint has local length four.
The Hom of f has length at least j+2, so j≤2.

Its geometric quotient by the cubes q_v³ excludes j=1. If j=1,
the rays r,s,f and its primitive complement, together with the
required successor actions, survive in the quotient. The surviving
B actions on f tie the endpoint characters together. The endpoint-return
assertion in this quotient forces a supporting local ring of length
four, although all such rings have length at most three. Thus j=2.
This retains the fine-character and survival checks in the cited proof.

If the chosen return is at z, its whole entry is s, so it is
as=q_z² for a whole L ray a. Then (fa)s=fq_z²=rs≠0, and
cancellation gives r=fa. A return at x gives the dual transport.
For a local output the two-object return lemma directly gives depth
two and local length four.

This is enough for Sections 5–6. We do not need the additional
argument that the other endpoint also has local length four, or
the proof that the two transport forms are mutually exclusive.
We also replace the old proof of unique ordinary exit and entry
by the shorter initial-L and terminal-R argument in Section 5.
These omissions concern the extension proof's dependencies; the
stronger established local statements are not being refuted.

## 8. Dependency reduction

The extension proof now omits the entire B-contour classification in
the current local-ray source:
both “Mixed terminal arrows” and “Two right-sided terminals and the
remaining case.” Neither the primitive reverses in a mixed contour,
its square-zero endpoint conclusions, nor its all-B alternative path
are required. The no-return assertion for an essential B common ray
and uniqueness of essential B common rays at a controlling endpoint
are also unnecessary for this route. The retained proof excluding
one-sided essential contours does not use these B-contour assertions.

The separated-quiver forest argument of the previous extension proof
is replaced by Sections 3–6. The proper whole BB classification,
coefficient truncations and split-kernel argument, and weighted returning
cycles remain unnecessary. The additional proper-product conclusions
identified in Section 7 can also be omitted from the lifting route.

The retained one-sided-contour proof still uses its six-object and
eight-object exclusions. Proper products still use the one-sided
bounds, the two-object and complementary-path arguments, and the
small geometric cubic quotient. The absence of external B Homs at
a nondeep base remains inside the endpoint-return argument, although
it is no longer used to separate coefficient variables. Homogeneous
transfer and the uniform dimension count continue to replace the
local finite covers and explicit infinite families. The initial
universal walk cover and the earlier scalar-normalization proof that
W is free are unchanged mathematical inputs.

The additional zero-product equations are excluded throughout. They
can connect these components and impose nonzero relations on W;
for example a local return row with label 2[q_x] can combine with
an active zero-pair row to require 2[q_x]=0. The theorem does not
extend arbitrary B coefficients to actual derivations.

## Canonical implications

The free extension W→G has a direct proof using four-point crowns
and a bipartite graph with constant label on each component. It
requires no classification of essential B contours and no separated-quiver
forest. Its proper-product input needs only existence of return
transport and initial-L/terminal-R paths at a nondeep base. This
strictly reduces the local input of claim 66 and therefore of
integral partial lifting and indicator coverage. The proof is
proved/agent with author-side dependency checks; no independent audit,
manuscript integration, computation, or data output is claimed.
