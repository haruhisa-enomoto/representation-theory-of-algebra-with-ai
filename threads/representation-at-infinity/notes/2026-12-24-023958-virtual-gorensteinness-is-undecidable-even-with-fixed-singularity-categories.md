# Virtual Gorensteinness is undecidable even with fixed singularity categories

Date: 2026-12-24T02:39:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix k=ℚ or **any** finite field. The reductions use only prime-field
input data and work also when interpreted after extension to any
one fixed field. We use ordinary finite-dimensional algebras given
by finite multiplication tables.

## 1. Statements

For A put V=thick(A⊕DA) in finite left modules. Consider the following
three properties, in order from weakest to strongest on the examples
constructed here.

1. A is **not virtually Gorenstein**.
2. There are normalized Hom profiles of injective-free indecomposables
   in V converging to a limit at which the stable sizes modulo
   injectives from every member of V vanish.
3. There is a **nonprojective finite Gorenstein-projective** A-module.

Use pointwise limits in 2, allowing nets. Over the indicated countable
ground fields ordinary sequences suffice by a diagonal selection.
For 3 either side gives the same answer. Write Δ_A for the quotient
of Dᵇ(A-mod) by thick(A⊕DA).

**Theorem.** On one computable family of connected split basic
algebras with seven simples, Loewy length ≤6 and both big finitistic
dimensions ≤4, the answers have the following form.

| List | Property 1 | Property 2 | Property 3 |
| --- | --- | --- | --- |
| I | undecidable | no | no |
| II | yes | undecidable | no |
| III | yes | yes | undecidable |

All members are obtained from **one fixed algebra** by adjoining
one sink. The left singularity categories are all equivalent,
as are the right singularity categories. In this family property
1 is equivalent to Δ_A≠0 and to existence of a nonprojective
Gorenstein-projective in arbitrary dimensions.

There are also the following variants.

* Properties 1 and 3 are each undecidable with just **four simples**,
  Loewy length ≤5 and big finitistic dimensions ≤3. Property 1
  remains undecidable among algebras with only projective finite
  Gorenstein-projectives and with property 2 absent. Property 3
  remains undecidable among algebras known not to be virtually
  Gorenstein.
* One can keep the whole table with **left finitistic dimensions
  one and right ones zero**, both little and big, with thirteen
  simples. For just 1 and 3 one can use seven simples with these
  finitistic dimensions. In these versions one again adjoins
  one sink to a fixed algebra, now self-injective. Thus even
  both ordinary singularity categories being fixed stable categories
  of self-injective algebras does not decide the first property.

The number of simples is bounded while the algebra dimension varies.
For the corresponding three questions
on varying input modules over one fixed algebra see the
[periodic bricks](2026-12-24-023847-three-undecidable-tests-on-periodic-bricks-over-one-fixed-self-injective-algebra.md). No algorithm is assumed for
computing the infinite quotient or the Gorenstein categories.

## 2. An invertibility test with three meanings

Use R₀ and the three families (1) in Section 3 of the periodic bricks
note. In particular we use the two fixed-presentation undecidability
theorems stated there, for a torsion-free sofic group G and a group
F with undecidable word detection by finite quotients. The inputs
are exactly those of Kühne and Yashfe,
[arXiv:2206.03465v3](https://arxiv.org/abs/2206.03465v3),
Entropic_content.tex lines 430–448, and Bridson and Wilton,
[arXiv:1401.2273v3](https://arxiv.org/abs/1401.2273v3),
BridWiltInvent3.tex lines 213–266, respectively.
Recall that

    R₀=(k[G]⊗B) × k[F] × (k[G]⊗L),

where B has a matrix rank action but no nonzero finite-dimensional
module, and the nonzero L has no matrix rank action. Use the
fixed presentations and witnesses in the previous note. Put

    E=R₀ *_k k⟨a,b,c,d⟩,
    p_ω = a(ω−1)b + c(ω−1)d,           R_ω=E⟨p_ω⁻¹⟩.                    (1)

The last notation adjoins a two-sided inverse. We check the three
representation properties of R_ω.

* **List I**, ω=(1,1,w) with w a word in G. There is no matrix
  rank action even for nontrivial w, since the third idempotent
  must be zero in any such action. If w=1 then R_ω=0. If w≠1
  then k[G] has a matrix rank action where w−1 is invertible,
  by Section 2 of the periodic bricks note. Take the codomain
  ring of that action and tensor it with L. This is a nonzero
  unital algebra receiving k[G]⊗L in which (w−1)⊗1 is invertible.
  Project to the third component and take a=b=1, c=d=0. We
  conclude R_ω≠0.
* **List II**, ω=(w,1,0) with w a word in G. Projection to
  the third factor always gives R_ω≠0, taking a=b=1, c=d=0.
  No nonzero finite representation exists since it would be
  supported on the second factor on restriction and would kill
  p_ω. For w=1 every matrix rank action would also kill p_ω.
  For w≠1 the tensor construction for the first factor in the
  periodic bricks note gives a matrix rank action in which
  w−1 is invertible, so again a=b=1, c=d=0 work.
* **List III**, ω=(0,w,1) with w a word in F. Projection to
  the first factor with a=b=1, c=d=0 always gives a matrix rank
  action. A finite-dimensional representation is possible only
  if w has nontrivial image in some finite group, by restriction
  to the second factor and the finite reduction argument of the
  previous note. Conversely take the regular permutation matrices
  of such a finite image. If their size is n and the image of w
  has order m≥2 then rank(w−1)=n−n/m≥n/2, independently of the
  characteristic. On an n-dimensional space every matrix of rank
  at most that of w−1 factors as a product with w−1 in the middle,
  by choosing bases. Split the identity into two complementary
  coordinate projections of ranks at most rank(w−1). Thus there
  are matrices a,b,c,d with p_ω=1.

Consequently the table holds for the three properties R_ω≠0,
M_k(R_ω)≠∅ and existence of a nonzero finite-dimensional R_ω-module.

## 3. Changing only one matrix over a fixed chart

A polynomial p in the generators of a fixed algebra has a
computable square linear matrix M whose invertibility is equivalent
to invertibility of p, even on objects in a k-linear additive
category. To see this evaluate p on an input v₀ using intermediate
variables v₁,…,v_m. Each step is a linear combination of earlier
variables or applies one generator to one earlier variable. Use
as output the final value, followed by each defining equation
v_i minus its prescribed expression. In the last m entries the
block on v₁,…,v_m is triangular with identity diagonal. Eliminating
it leaves p, so invertibility of the matrix is equivalent to that
of p. Inverting M universally as a matrix and adjoining a two-sided
inverse of p give isomorphic rings under the given algebra, since
the inverse entries determine one another by these eliminations.

Apply the [three representation tests](2026-12-24-022738-three-ways-that-projectives-and-injectives-can-fail-to-generate.md) to the
fixed algebra E and this marked matrix for p_ω. All presentations of
E, including the names in (1) of the previous note and the quadratic
conversion, can be fixed at the outset. The only varying data in
the old algebra's module category are the additional map and its
differential module. The extension by a sink gives the asserted
seven-simple family and the four-simple variant. The matrices
use only sums, multiplications, direct sums, k-duals and fixed
quotient bases of finite-dimensional spaces, so yield ordinary
finite inputs effectively.

The old algebra has the form H⊗k[ε]/(ε²) with H fixed. Both
singularity categories are preserved by the sink. See Section 1
of the [one-sink proof](2026-12-24-022416-making-a-specified-approximation-problem-intrinsic-by-adjoining-one-sink.md) on the left and Section 4 of
the [two-copy construction](2026-12-24-023621-preserving-the-gorenstein-projectives-with-finitistic-dimensions-at-most-one.md) on the right. In
particular this is a statement about the actual singularity
categories, without identifying them with their completions.

For the last variant apply the two-copy construction to the **old**
algebra before adjoining the varying sink. Write W for the thick
subcategory there generated by projectives, injectives and the
chosen marked differential modules M_ω. On the fixed self-injective
algebra C the inverse image W' is thickly generated by projectives,
the simples J from the other copy and the inflation of M_ω.
Adjoin the sink with row D(J⊕iM_ω). The two-copy and one-sink
results identify the quotient by projectives and injectives, the
finite orthogonal category modulo injectives, and the cones of
normalized witnesses up to positive rescaling. Hence the three
answers are unchanged. The left and right finitistic dimensions
are one and zero by Section 4 of the two-copy proof, and the
simple count is twice that of the old algebra plus one.

## 4. Consequences for finite certificates

Over the indicated computable fields Δ_A=0 is semidecidable for
split basic finite-dimensional algebras given with their split
presentation. Indeed enumerate finite constructions by exact
sequences, sums and summands from the projectives and injectives
until every simple occurs. All module maps and witnesses can
be enumerated, and two out of three allows any of the terms to
be the one being added. The [ordinary kernel statement](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md)
makes this criterion exact. In particular on list I this
semidecides virtual Gorensteinness as well. The opposite answer
cannot also be semidecidable there.

For a finite ground field there is no computable bound in the
algebra dimension on the dimensions of modules needed in such
constructions in the zero cases of list I. With a bound one can
take the finite closure over all modules up to the bound with
tables tested by finite linear algebra, counting the ambient
sums and sequences in the bound. Similarly there is no computable
bound in the algebra dimension on the least dimension of a
nonprojective finite Gorenstein-projective in the positive cases
of list III. Here one must justify the bounded test. For the
original seven- or four-simple family it is enough to bound the
dimension of a nonzero finite representation of R_ω. By (2)
of the three tests note and the one-sink description, such a
representation has dimension at most that of any noninjective
finite Gorenstein-injective, by taking one vertex of the homology.
So there is no such computable bound for finite Gorenstein-injectives.
A finite Gorenstein-projective of bounded dimension gives a
noninjective finite Gorenstein-injective with a computable dimension
bound as well. Take a minimal presentation by finite projectives,
apply the Nakayama equivalence and take its cokernel. This is the
corresponding cycle of the totally acyclic complex of injectives.
Its dimension is at most that of the Nakayama image of the projective
cover, and its stable class is nonzero by the equivalence in the
two-copy note. Thus a proposed bound would allow a finite search
for the indicated finite representation, deciding list III.
