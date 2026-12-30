Date: 2026-09-19T18:18:19+09:00
Agent: Codex (GPT-6)
Status: proved/agent; no independent audit of this replacement proof

# Integral partial lifts by a centralizer retract

The centralizer quotient gives a shorter proof of the full integral
partial-lifting theorem, once the existing restrictions on whole contours
and proper products are retained. The new step is a retraction of abelian
groups. There is no need first to prove freeness of the whole-output
group, truncate the coefficient problem, or calculate weighted returning
cycles.

This note assumes the elementary ray geometry established before the
partial-lifting theorem. It gives the complete new presentation argument
and identifies the local restrictions it uses. It does not replace those
restrictions by a general assertion that every quotient of a free group is
free.

## 1. The group and the auxiliary algebra

Let A=kP be the normalized categorical companion of a finite-dimensional
representation-finite algebra over an algebraically closed field. We use
right modules and compose paths from left to right. Fix a positive primitive
character χ in the fine ray-weight lattice. Write q_x for the local radical
generator when its character is χ, and set q_x=0 otherwise. At a supporting
vertex, q_x has nilpotence index N_x.

A ray r:x→y is shiftable if its weight plus χ is the weight of another ray
r⁺ with the same endpoints. Endpoint generation and primitivity give
exactly the types

    L: q_xr=r⁺, rq_y=0;
    R: q_xr=0, rq_y=r⁺;
    B: q_xr=rq_y=r⁺.

A whole ray generates its endpoint Hom; the whole local ray is the
identity. Depth is its exponent in the chain of powers of a controlling
local generator. All nonidentity ordinary arrows in a Hom of dimension at
least two are whole, except for ordinary local loops.

Let G=G_χ(A) have generators [r] for shiftable nonidentity rays and relations

    [rs]=ε_L[r]+ε_R[s]                              (1)

for nonzero products with shiftable output. Here ε_L and ε_R record whether
substituting the respective successor survives. Identity and unshiftable
symbols are zero. No zero-product relation is imposed.

Put q=Σ_x q_x and

    C={a∈A:aq=qa},       I={c∈C:qc=0},       B_χ=C/I.

The [centralizer quotient theorem](2026-09-19-175008-two-sided-successors-as-a-finite-type-quotient.md)
proves that B_χ is a representation-finite ray linearization kQ_χ. Its
nonidentity ray basis is precisely the original B rays; its identities
are the supporting identities. A B Hom of original dimension m loses
its last layer, and a supporting local ring loses its last power.

For clarity, representation finiteness follows from a C-bimodule projection
A→C/I extending the quotient map. For a right C/I-module N, the maps
N→N⊗_C A→N split after restriction to C. Krull–Schmidt and finite
representation type of A then give finite representation type of C/I.
The product-type rule makes the projection which retains B rays and
supporting identities a C-bimodule map. This argument precedes the local
contour restrictions.

By the earlier scalar-normalization homology argument, the group

    W=W(Q_χ)=Z⟨[r]: r a nonidentity ray of Q_χ⟩
                  /⟨[rs]−[r]−[s]: rs≠0 in Q_χ⟩

is finite free abelian. That argument is Lemma `scalar-coefficient-free`
in the integral-lifting source;
it does not use integral partial lifting. Sending each retained B ray to
its coefficient defines a homomorphism

    ψ:W→G.                                         (2)

We will not assume that this map is injective.

## 2. A presentation before truncation

Let G_whole have generators for whole shiftable nonidentity rays, with
only the relations (1) whose output is whole. Every effective input in
such a relation is whole, by the whole-factor lemma. We make no freeness
assumption on G_whole.

Adjoin z_x at each supporting vertex with N_x≥3. Impose these rows:

| Kind | Row | Scope |
|---|---|---|
| Primitive factorization | z_x=[f]+[h] | Whole nonidentity fh=q_x |
| Equal endpoint actions | z_x=z_y | A B Hom A(x,y) of dimension at least three |
| External return | 2z_x=[e]+[l] | Whole L,R rays e:x→y, l:y→x with el=q_x² and q_x³≠0 |

Denote the resulting group by T. There is a natural isomorphism

    T ≅ G.                                         (3)

Every displayed row holds in G, with z_x=[q_x]. To prove the converse
integrally, regard the generators of T as coefficients in T itself;
this allows torsion and avoids a test which would see only integer duals.
For a whole nonlocal generator f define all proper coefficients by

    d_(q_x^a f)=d_f+a z_x,       d_(q_x^a)=a z_x,    (4)

and use the right endpoint formula when it controls the Hom. These
formulas are only required for shiftable displayed rays. If a≥1 then
q_x²≠0, so z_x exists. If a B Hom has a proper shiftable ray, its dimension
is at least three, and the equal-endpoint row makes the two formulas
agree. The whole generator and each shiftable layer have the same type.

Let D(r)=d_r r⁺, with D zero on identities and unshiftable rays, as a
cochain on ZP with values in ZP⊗T. Formula (4) satisfies all equations
with a local input. Indeed, any nonzero action of an endpoint which does
not generate the Hom lands in its socle and has unshiftable output.
Every action with shiftable output is consequently a power of the
controlling χ-action, or its equal action at the other endpoint.
At zero pairs with a local input, all successor substitutions vanish:
an active zero pair has types R,L, whereas every shiftable local ray
is B.

It follows that μ=dD vanishes whenever either input is local. The cocycle
identity dμ=0 gives, for local b,

    μ(br,s)=bμ(r,s),   μ(r,sb)=μ(r,s)b,
    μ(rb,s)=μ(r,bs).                                (5)

These identities hold with coefficients in T, including its torsion.

We check the products of whole nonidentity inputs. Whole outputs already
have their equations in G_whole. Unshiftable outputs have no surviving
substitution. The proper-product restrictions,
Proposition `proper-ray-products`, leave precisely the following cases.

* **BB.** A local proper output is q_x, giving a primitive-factorization
  row. A nonlocal proper output has depth one. One input has a primitive
  reverse; choosing that input first, write ru=q_x, s=uf, rs=q_xf.
  The three equations d_s=d_u+d_f, z_x=d_r+d_u and
  d_(q_xf)=z_x+d_f imply the required equation. All factors have their
  successors: r,u factor q_x with q_x²≠0, and s is shiftable. If the
  reverse belongs to the second input, use the dual calculation.
* **BL.** Write rs=q_xf, where f is whole L. The restriction places r
  inside the primitive cyclic corner of x. Its whole complement u
  satisfies ru=q_x and ur=q_y. Moreover s=uf. To check the last equality
  even when N_y=2, use
  q_y s=urs=u q_xf=q_y(uf)≠0; nonzero cancellation gives s=uf.
  Nonvanishing follows from r(u q_xf)=q_x²f≠0. The same three equations
  as above apply. No coefficient z_y is needed. The RB case is dual.
* **LR.** A proper shiftable output has depth two. A local output gives
  an external-return row. A nonlocal output has either r=fa, as=q_z²,
  or dually s=bf, rb=q_x², with the displayed return whole and nondeep.
  In the first case, the cocycle identity on f,a,s gives μ(r,s)=0:
  μ(a,s)=0 is the return row, μ(f,as)=0 has local input, and
  μ(f,a)=0 has whole output r. The second case is dual.

For arbitrary nonlocal inputs with shiftable output, the product-type
table completes the check. If the output is B, the inputs are BB or LR.
Extract their powers at the outside endpoints, r=q_x^a r_0 and
s=s_0q_z^b; (5) reduces to the whole pair r_0,s_0. If the output is L
and the first input is B, the second is L; balance its source power
across the first B factor to obtain the same reduction. If both first
input and output are L, the depth-preservation restriction says their
depths agree. Removing the first input's source power therefore leaves
a whole output with surviving successor. The whole-factor lemma makes
the other input whole, and (5) applies. The R cases are dual. These
are all rows of the product-type table, including an unshiftable factor
whose own substitution is ineffective.

Thus μ vanishes on every nonzero product. Each successor coefficient is
the corresponding relation (1) in T, so every relation of G holds in T.
Conversely, the endpoint rows in G give (4). The maps are inverse, proving
(3) without a coefficient truncation.

The local-relativity argument is the one in Sections 3–5 of the
[earlier cubic presentation proof](2026-09-08-140605-cubic-truncation-isolates-local-return-equations.md).
The primitive-factorization calculation is Section 7 of the
[whole-output presentation note](2026-09-08-144106-nondeep-returns-split-off-from-cubic-coverage.md).
Here their arguments are applied directly to the original algebra, with
the external-return rows present from the start.

## 3. Eliminate the one-sided variables

Let E_B be free on the original ordinary B arrows, including shiftable
ordinary local loops. Let R_B consist of the ordinary path-sum differences
for essential whole contours whose two paths are all B.

At each supporting high vertex x, the primitive cyclic-corner lemma
gives a unique ordinary path p_x representing q_x. Every vertex occurring
in a factorization of q_x lies in that corner. An ordinary arrow of the
corner cannot acquire a factorization through an outside vertex: inserting
it into the cycle would factor q_x through that vertex. The cyclic
Nakayama presentation therefore gives the asserted unique path in A.
Since q_x²≠0, every arrow of p_x is B. This includes the single ordinary
local loop when the corner has only one vertex. Write

    c_x = the sum of the ordinary arrow symbols of p_x in E_B.

Eliminate z_x by c_x. When q_x is not ordinary, every primitive-factorization
row is a cut of p_x and gives the same equation after expanding the whole
factors. When q_x is ordinary, this simply renames z_x as its local loop
symbol. No weighted-cycle calculation or primitivity of c_x in an
abelian quotient is being used.

The path presentation of G_whole reduces to essential whole contours.
All path segments are whole; interlacing replaces a segment with smaller
degree, and its contribution is either its own whole-output row or zero
when the contextual successor vanishes. The existing
[whole-contour restrictions](2026-09-08-144106-nondeep-returns-split-off-from-cubic-coverage.md),
Section 2, give two possibilities: an all-B row in R_B, or

    P_B−[a]−[b]=0,                                 (6)

where P_B is the sum on the B path, a is the first L arrow of the mixed
path, and b is its last R arrow. Only those two mixed-path substitutions
are effective. Each such a occurs in at most one essential row. Its
source has local length two; dually b has target of local length two.

For each vertex x admitting an external nondeep return, all ordinary
paths for its whole exit e start with the same ordinary L arrow a_x,
and all paths for its whole entry l end with the same ordinary R arrow
b_x. The whole-output equations give

    [e]=[a_x],       [l]=[b_x].

This is the ordinary-arrow assertion in Proposition `proper-ray-products`(4),
also proved in Section 3 of the cited note. It uses absence of an external
B Hom at the base and absence of a depth-one whole LR product; it does
not need the bound on all external Homs around the entire cyclic corner.
Consequently all external-return rows at x reduce to the single row

    2c_x−[a_x]−[b_x]=0.                            (7)

The variables a_x have distinct sources for distinct bases, the variables
b_x have distinct targets, and no L variable equals an R variable.
These variables cannot be the private L or R variables in (6): here the
controlling base has length four, whereas the corresponding endpoint
in (6) has length two. All other rows involve only B variables.

Eliminate one private L variable in each row (6), and a_x in each row
(7). Each elimination has coefficient −1, including when the remaining
group has torsion. The uneliminated one-sided variables are free. Thus
(3) gives an isomorphism preserving the ordinary B symbols,

    G ≅ H ⊕ Z^s,
    H = E_B / (R_B + ⟨c_x−c_y : A(x,y) is B,
                                      dim A(x,y)≥3⟩).                (8)

This is a presentation for arbitrary supporting local lengths. In
particular we have not used the old split-kernel theorem for the cubic
coefficient quotient, or freeness of G_whole.

## 4. The retraction

Send an original ordinary B arrow to its retained ray in Q_χ. This
defines a homomorphism

    j:H→W.                                         (9)

Indeed each R_B row survives as a scalar path relation in Q_χ. If an
all-B path has B output, all its intermediate products are B, so none
is lost in the quotient. The unique path p_x similarly gives
j(c_x)=[q_x]. For a B Hom of dimension at least three with whole
generator f, the equality

    q_xf=fq_y

has B output: its successor q_x²f survives in A. It is therefore a
nonzero equality in Q_χ, and its scalar equations give
[q_x]+[f]=[f]+[q_y]. Hence j(c_x−c_y)=0, as required.

Under (8), the composite ψj:H→G is the inclusion of H, because both
maps preserve every ordinary B generator. If p:G→H is the projection
in (8), then

    pψj = id_H.                                    (10)

Thus H is a direct summand of the finite free group W. It is free,
and (8) proves that G is free. Every modulo-two solution of the
nonzero-product Leibniz equations consequently lifts to an integer
solution, and hence to Z_2. Together with the
[modulo-four Bockstein argument](2026-09-19-171534-modulo-four-bocksteins-without-completion.md),
this gives zero-pair indicator coverage in the basis proof.

Notice that (10) concerns H→W. It does not assert injectivity of W→G,
or that the one-sided cycle-label subgroup in the earlier graph
presentation is zero. It does imply that this subgroup is saturated,
since that presentation now has torsion-free total group. The proof uses
the existing local restrictions, rather than proving saturation from the
centralizer quotient alone.

## 5. The resulting proof structure

The replacement order is:

1. Establish the scalar-normalization theorem and the elementary endpoint
   and product-type facts.
2. Form C/I and prove its scalar coefficient group free by representation
   transfer and scalar normalization.
3. Prove the retained whole-contour and proper-product restrictions.
4. Use (3), eliminate the private one-sided variables, and apply (10).
5. Use modulo-four Bocksteins for indicator coverage.

In the current integral-lifting source,
this replaces the separate square-zero lifting lemma, the proof of
whole-output freeness by square truncation, the cubic coefficient
reduction and split-kernel proof, and the returning-rectangle and weighted
cycle-coordinate calculation. The definition of the coefficient group,
the whole-path presentation and the scalar coefficient lemma remain.
The short proof above also subsumes the use of whole-two-sided freeness
as a separate lemma.

Two small arguments currently embedded in the removed material must be
retained for the local geometry. First, an arrow in a whole B path with
a primitive reverse itself has a primitive reverse; the current contour
proof cites `returning-cycle-coordinates`(1) for this elementary fact.
For f=uav with fh=q_x, hf=q_y and q_xf≠0, a reverse of the arrow a is
vhu. Indeed u(avhu)=q_xu≠0, and the local ray avhu has character χ,
so primitivity makes it the local generator. The nonzero product
u(avhua)v=q_xf then makes vhua the target's local generator and
shows that a is B. This uses no contour classification.
Second, the ray ideal generated by q_x³ removes precisely endpoint depths
at least three, and the quotient's retained local characters remain positive primitive.
The local proof excluding depth-one LR products still uses this ray
quotient. Neither fact requires the deleted coefficient-group results.

The [companion local shortening](2026-09-19-181819-proper-products-without-the-whole-corner-bound.md)
removes the stronger bound on every external Hom around a nondeep
return's entire cyclic corner from this proof route. The first universal
walk cover and the remaining local factorization exclusions are still
dependencies. No claim of a cover-free or case-free full proof is made.

## Canonical implications

The full integral partial-lifting theorem now has a shorter proved/agent
proof through the centralizer quotient, using the retained local
restrictions and a direct abelian-group retraction. The previously open
step in that proposed replacement route is closed at this evidence level.
No new classification, computation or manuscript edit is involved. The
earlier independently audited proof remains available; this replacement
has been checked by its author but has not received an independent audit
or owner verification.
