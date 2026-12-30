# Torsion parts and brick chain filtrations over arbitrary Artin algebras

Date: 2026-09-06T23:56:04+09:00
Agent: codex
Status: proved/agent; authoring-agent proof audit, not owner-checked

## The full Artin-algebra statement

**Theorem.** Let A be an Artin algebra and M a finitely generated left
A-module. There are only finitely many actual submodules U of M satisfying

```text
Hom_A(U,M/U)=0.
```

Call such a submodule solid.

Equivalently, M has only finitely many torsion parts as the torsion class
varies over tors(mod A). Consequently M has only finitely many actual brick
chain filtrations, and only finitely many brick isomorphism classes occur
in their types. No assumption on the characteristic, residue fields,
splitting, or representation type is required.

This answers Pavón's question in *Detecting derived equivalences with the
CHZ criterion*, arXiv:2509.12983v2, source lines 1087–1090, in its full
Artin-algebra scope. It also answers Ringel's finiteness question in
*Brick chain filtrations*, arXiv:2411.18427v4, `bricks5.tex`, lines 613–618,
and the label-finiteness question in *The brick chain complexity of an
artin algebra*, arXiv:2606.27879v1, `complexity.tex`, lines 137–139.
These are source-stated questions, not formally labelled conjectures.

The previous field-algebra theorem and its quantitative bounds remain
valid. The new argument closes the non-field Artin-base boundary. It proves
qualitative finiteness there; it does not extend the numerical field bounds.

## 1. Reduction to an algebraically closed residue field

Write R for a commutative Artin base over which A is finite. Decompose R
into its finitely many local factors. The corresponding central idempotents
decompose A, M, and every submodule of M. Hom-vanishing holds exactly when
it holds in every factor. It suffices to treat local R with residue field k.

Choose an algebraic closure K of k. There is a flat local extension

```text
R -> R',       m_(R')=m_R R',       R'/m_(R')=K.
```

This is Stacks Project, Lemma 10.159.1, tag 03C3. The map is faithfully
flat because it is local. Moreover R' is Artinian: tensor a composition
series of the R-module R with R'. Exactness gives a finite filtration of
R' whose factors are K, which is simple as an R'-module. In particular R'
is again a permissible Artin base. This works for inseparable residue-field
extensions as well; separability is not an assumption of the lemma.

Put A'=R' tensor_R A and M'=R' tensor_R M. For a submodule U of M,
flatness and a finite A-presentation of U give

```text
R' tensor_R Hom_A(U,M/U)
    = Hom_(A')(R' tensor_R U, R' tensor_R (M/U)).
```

For clarity, this identity follows by applying Hom to a presentation by
finite free A-modules and then tensoring its kernel description with the
flat R-module R'. Thus solid submodules stay solid. Faithful flatness also
distinguishes submodules: equality of the scalar extensions of U and V
forces both (U+V)/U and (U+V)/V to vanish. Hence finiteness after this
extension implies finiteness before it.

We may therefore assume that R has algebraically closed residue field K.

## 2. Coefficient rings and truncated Witt modules

If R contains a field, the Cohen structure theorem supplies a coefficient
field K in R. A and M are then finite-dimensional over K, and the existing
field proof applies. This includes both equicharacteristic possibilities.

In mixed characteristic let p be the residue characteristic and choose
N with p^N R=0. Since K is perfect, W(K), the ring of p-typical Witt
vectors, is a complete discrete valuation ring with uniformizer p and
residue field K. The Cohen structure theorem supplies a coefficient map
W(K)->R inducing the identity on K. It factors through

```text
W = W_N(K) = W(K)/(p^N).
```

Here one may use W(K) as the Cohen ring in the proof of Stacks tag 032A;
its formal-smoothness input is tag 0329. Neither the coefficient map nor
the original Artin-base map needs to be injective.

Every finite R-module has finite length over W: a composition series over
R has factors K, and these remain simple over W. Thus A is a finite
W-algebra and M a finite W-module. It remains to prove the theorem for
all such pairs. No freeness over W is assumed.

The elementary divisor theorem over W(K) gives every finite W-module the
form

```text
V_b = direct-sum_i W/(p^(b_i)),       1<=b_i<=N.
```

Only finitely many lists b, up to reordering, can occur for quotients of
a fixed M, because their sums are bounded by length_W M. We will treat
one quotient type at a time.

## 3. Polynomial coordinates including nonfree modules

W_r(K) has underlying set K^r, and its addition and multiplication are
given by universal polynomials. Truncation of Witt vectors is a coordinate
projection. A chosen lift from W_r(K) to W_N(K), obtained by appending
zero Witt coordinates, is also polynomial as a map of affine spaces; it
is not asserted to be a ring homomorphism.

For cyclic W-modules, a map from W/(p^a) to W/(p^b) is uniquely specified by

```text
1 |-> p^max(b-a,0) c,       c in W_min(a,b)(K).
```

Consequently the set of W-linear maps V_a->V_b has coordinates in a
finite-dimensional affine space over K, one truncated Witt vector per
matrix entry. These are coordinates on the coefficient c, not coordinates
obtained by treating an inverse Frobenius as a regular map.

Addition, scalar multiplication, and composition of these maps are
polynomial in the chosen coordinates. To check the potentially delicate
composition assertion, consider a cyclic source of length a, intermediate
summand of length b, and target of length c. After factoring the power of
p prescribed for the source-to-target entry, its contribution has coefficient

```text
p^e v u,
e = max(c-b,0)+max(b-a,0)-max(c-a,0) >= 0,
```

reduced modulo p^min(a,c). Compute this with zero-padded Witt lifts of u
and v. The answer is independent of those lifts since it represents the
composition of the original module maps. Summing the contributions uses
Witt addition. There is no division by p in this coordinate formula.

Two further linear-algebra operations are regular in these coordinates.
For an endomorphism of V_b with entry from a length-b_j summand to a
length-b_i summand specified by c_ij:

- its action on V_b/pV_b has entry c_ij mod p when b_i<=b_j and zero
  otherwise;
- its action on V_b[p]={v:pv=0} has entry c_ij mod p when b_i>=b_j and
  zero otherwise, using the basis p^(b_i-1)e_i of V_b[p].

The same first formula describes reduction modulo p of a map between
different module types. In particular surjectivity of a W-linear map
M->V_b is the full-row-rank condition on the induced K-linear map
M/pM->V_b/pV_b, by Nakayama's lemma. It is a Zariski-open condition.

For example, on V=W_2(K) direct-sum K, an endomorphism has the form
`[[a,pb],[c,d]]`, with a in W_2(K) and b,c,d in K. Its top and
p-socle matrices are respectively `[[a mod p,0],[c,d]]` and
`[[a mod p,b],[0,d]]`. This checks the opposite length inequalities
in the two formulas on the first nonfree mixed-length example.

## 4. Hom-vanishing is open in each module type

Fix a finite A-module U and allow an A-action rho on the fixed underlying
W-module V_b to vary. There is an identity

```text
Hom_A(U,V_b)[p]
    = Hom_(A/pA)(U/pU, V_b[p]).                       (1)
```

A map on the left has image in V_b[p] and kills pU, which proves the
identity in both directions. Moreover a nonzero W-module killed by p^N
always contains a nonzero element killed by p: multiply a nonzero element
by the largest power of p which does not kill it. Therefore

```text
Hom_A(U,V_b)=0
    iff Hom_(A/pA)(U/pU,V_b[p])=0.                   (2)
```

The right-hand side is ordinary finite-dimensional linear algebra over K.
Choose finitely many W-algebra generators a_s of A. If T_s denotes their
fixed action on U/pU and S_s(rho) their action on V_b[p], the Hom space
is the kernel of

```text
L_rho: Mat_(dim V_b[p], dim U/pU)(K) -> direct-sum_s Mat(K),
       H |-> (S_s(rho) H - H T_s)_s.
```

Section 3 shows that the entries of S_s(rho) are regular functions of
the action coordinates. Thus injectivity of L_rho is a full-column-rank
condition, and Hom_A(U,V_b)=0 is open. This argument covers nonfree U
and V_b and does not assume that their reductions form a flat family of
A/pA-modules of any additional kind.

## 5. Finitely many solid kernels

Fix a quotient type V_b. Consider pairs (rho,q), where rho is an A-action
on V_b extending its fixed W-action and q:M->V_b is a surjective A-map.
They form a finite-type locally closed algebraic set X_b over K.

Here is an explicit justification of finite type. Choose cyclic-summand
generators in an elementary divisor decomposition of the W-module A,
their p-power annihilator relations, their multiplication table, and an
expression for 1. These give a finite W-algebra presentation of A.
Represent the action of each generator by a variable in the affine space
End_W(V_b). The presentation identities and the equations
q a_s=rho(a_s) q are polynomial by Section 3. Surjectivity is the open
rank condition from that section. This constructs X_b without a Quot scheme
or a quotient by an automorphism group.

Let U be a solid submodule of M with M/U of W-type b. On X_b impose

```text
Hom_A(U,(V_b,rho))=0.
```

This defines a nonempty open subset O_U: choose any W-module isomorphism
M/U->V_b and transport the quotient action to obtain one of its points.
For every (rho,q) in O_U, the composite U->M->V_b is zero, so U is
contained in ker q. Both kernels have W-length length_W M-length_W V_b,
and hence U=ker q. Conversely every point with this kernel belongs to O_U.

Distinct solid U with quotient type b consequently give disjoint nonempty
open subsets of X_b. There are only finitely many such subsets: each meets
an irreducible component, two disjoint open subsets cannot both meet one
irreducible component, and X_b has finitely many irreducible components.
Thus there are finitely many solid kernels of type b. There are finitely
many possible b, proving the theorem over W and, by Sections 1–2, over
every Artin algebra.

## 6. Torsion parts, filtrations, and a homological consequence

If U=t_T(M), then U is torsion and M/U is torsion-free, so Hom(U,M/U)=0.
Conversely, for a solid U, take T=T(U), the smallest torsion class containing
U. Hom-vanishing is preserved under quotients, finite sums, and extensions
in its first variable, so M/U belongs to T^perp. Thus U=t_T(M).

The torsion classes giving the same U are exactly the interval

```text
[ T(U),  ^perp(M/U) ].                              (3)
```

These intervals give a finite partition of tors(mod A) for every fixed M.
They need not be finite intervals, and the whole torsion lattice need not
be finite.

Every term M_i of a brick chain filtration satisfies Hom(M_i,M/M_i)=0:
the ordered brick Hom-vanishing extends through the filtrations on both
sides of the cut. Its terms therefore belong to the finite set just proved
finite. There are finitely many strict flags in a finite set. The brick
type of each nonzero homogeneous factor is unique, by Ringel's Lemma 9.7
(`bricks5.tex`, lines 1446–1463), so the union of all occurring brick labels
is finite as well. This proves both Ringel consequences in full scope.

There is also a homological consequence in full Artin scope. If gldim A<=2
and G=A direct-sum DA, Pavón's Corollary `derived-partition` states that
each interval (3) for M=G either entirely gives HRS derived equivalence or
entirely fails it. Here D is the usual Artin duality from an injective
cogenerator of the base, not an assumed field dual. The source statement
explicitly includes Artin algebras: v2 TeX lines 936–950. Consequently the
torsion pairs whose HRS tilts give derived equivalence form a finite union
of these intervals for every Artin algebra of global dimension at most two.
This is a corollary of the new finiteness theorem and that checked source;
it is not a global finiteness assertion about torsion classes.

## Sources and verification

- Stacks Project, Lemma 10.159.1, [tag 03C3](https://stacks.math.columbia.edu/tag/03C3):
  flat local extension with prescribed residue field and unchanged extended
  maximal ideal. The theorem has no separability hypothesis. Its monogenic
  construction and transfinite passage were read directly.
- Stacks Project, Theorem 10.160.8, [tag 032A](https://stacks.math.columbia.edu/tag/032A),
  with Definition 10.160.4, tag 0326, and Lemma 10.160.7, tag 0329:
  coefficient rings, including coefficient fields and maps from a chosen
  Cohen ring. Every local Artin ring here is complete.
- Michiel Hazewinkel, *Witt vectors. Part 1*, arXiv:0804.3888v1:
  Section 5.9 and Theorem 5.14, p. 12, give polynomial ring operations;
  Sections 6.20 and 6.23, pp. 20–21, give the complete discrete valuation
  ring and Cohen-ring facts for perfect residue fields; Section 7.1,
  p. 23, gives finite-length Witt coordinates and truncation. The arXiv
  source is PDF-only. Reusable text is
  `references/derived/text/hazewinkel-witt-vector-coordinate-inputs.txt`;
  the four selected pages were checked against preserved source images.
- Pavón's exact question and interval corollary were read in
  `references/items/arxiv/2509.12983v2/source/2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex`,
  at the line ranges given above. Ringel's questions and uniqueness lemma
  were read in the versioned TeX sources named above. The arXiv abstract
  pages still list those versions as current at this checkpoint.

The authoring-agent audit checks faithfully flat preservation and descent
of solid cuts, finite length of the enlarged base, nonfree Witt-module
coordinates, the nonnegative exponent in every composition entry, both
top and p-socle action matrices, equivalence (2), and the disjoint-open-set
argument. A finite-field enumeration would not verify the infinite-residue
case or these reductions, so no computation is used as evidence.

The existing field proof, its alternative Hom-semicontinuity proof, and the
earlier independent audit retain their provenance. The independent audit
had suggested Greenberg realization as a possible route without attempting
it. This proof instead supplies explicit Witt-module coefficient spaces and
the p-torsion Hom test; no general Greenberg theorem is used.

## Selection and literature boundary

The union campaign selected Pavón's remaining full Artin-base question
after screening homological targets. The existing claims and notes recorded
only the field closure and explicitly left this boundary open. The settled
paper-conjecture index had no matching full-scope resolution.

The forward-citation check for Pavón v2 completed both Semantic Scholar and
OpenAlex with zero returned works. For Ringel's 2024 paper, Semantic Scholar
returned five works. The initial OpenAlex query failed on a malformed
catalog title; a retry by exact title completed with zero works. The five
Semantic Scholar leads concern one-point extension bricks, brick-splitting
torsion pairs, the Mousavand–Paquette brick survey and geometry, and the
Nasr-Isfahani semibrick paper; they were screened at bibliographic and
abstract/prior-local-status scope. For Ringel's 2026 paper, OpenAlex completed
with zero works and Semantic Scholar returned HTTP 429. Focused searches
found no matching full Artin-base finiteness statement. These checks do
not certify publication novelty, and the current proof has not received an
independent or owner audit.

## Canonical implications

- Strengthen Ringel-thread Claim 1 with qualitative finiteness over every
  Artin algebra, retaining the stronger quantitative bounds at field scope.
- Close the residual Artin-base versions of Pavón's torsion-part and
  Ringel's filtration and label questions. Count this package as one
  resolution of the selected Pavón target, not three separate resolutions.
- The finite-interval HRS consequence above now holds in full Artin scope.
  The existing sharper field statements and other filtration claims retain
  their individually recorded hypotheses.
- This is allocation twenty-one and resolution seventeen of the union
  campaign: ten positive results and seven refutations. It does not change
  the scope or edit authority of the owner's separate manuscript session.
