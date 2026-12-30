# Uncountably many compact DG-module types over a three-dimensional algebra

Date: 2026-09-27T14:49:43+09:00
Agent: /root, preserving the construction and proof of /root/paper_candidates

Constructing proof by `/root/paper_candidates`, 2026-09-27.
Evidence: proved/agent, with the fixed-vector integer certificate completed;
no independent mathematical audit and no owner check have been performed.

## Exact target and result

Schmidt, *Auslander–Reiten theory for simply connected differential graded
algebras*, arXiv:0801.0651v1, formally states Conjecture6.1 at
`source/arxiv-source.tex:1635–1637`. Its surrounding scope is a simply
connected Gorenstein DG algebra of finite type (line1608). It predicts
finiteness of indecomposable compact DG modules at each value of
`f(M)=dim_k H* RHom_A(M,k)`, and consequently countably many Auslander–Reiten
components, when `dim_k H*(A)=3` and `dim_k H^e(A)≤1` for every e. Its
immediately following sentence singles out `A=k[x]/(x³)`, `|x|=2` as an
unresolved example.

We work over k=C and prove the following stronger counterstatement for
exactly that example:

> In per(A), uncountably many isomorphism classes occur among compact DG
> modules with f=64 and one fixed graded free module underneath. There is
> an integer 1≤n≤64 for which uncountably many indecomposable compact DG
> modules have f=n, even after identification by suspension. The
> Auslander–Reiten quiver of per(A) has uncountably many components.

Thus the counterexample does not use the omitted shift qualification in
the printed finiteness assertion. It refutes the intended discreteness
claim and its explicitly stated countability consequence.

## 1. Algebra and finite free DG modules

Let `A=C[x]/(x³)` with x in cohomological degree2 and zero differential.
Its cohomology is one-dimensional in degrees0,2,4 and zero otherwise. In
particular, A is simply connected of finite type in Schmidt's definition
at line672. The coefficient-of-x² pairing is a nondegenerate graded
Frobenius pairing, so `D A ≅ Σ⁴A` as graded A-bimodules. This verifies the
Poincare-duality/Gorenstein hypothesis in his theorem labelled
`thm:poincare`, lines825ff, and standing definition at line867.

For each integer i, let P_i be the graded vector space with basis a_i in
degree i and b_i in degree i−1, equipped with the degree−1 map
`C(a_i)=b_i`, `C(b_i)=0`. Choose nonnegative integers p_i of finite support
and put

```
V = direct_sum_i P_i^{p_i}.
```

Regard `F=V⊗_C A` as a graded right A-module. Since x has even degree, it
is harmless to write its coefficients on the left. For any degree−3
linear map D:V→V, define the degree+1 A-linear differential

```
d_D = x C + x² D.
```

Its square is `x² C² + x³(CD+DC) + x⁴D²=0`. Every term of d_D lowers
the generator degree, by1 or3. Filtering F by increasing generator
degree is therefore a finite semifree filtration. Consequently
`M_D=(F,d_D)` is a compact DG module, and its semifree model is minimal:
all matrix entries of d_D belong to the augmentation ideal (x).

Applying Hom_A(−,C) gives zero differential. Hence

```
f(M_D)=dim_C V=2 sum_i p_i.
```

## 2. Derived isomorphisms are strict isomorphisms here

Finite semifree modules are homotopically projective. If two of the
M_D are isomorphic in D(A), there are DG maps f and g that are inverse up
to homotopy. Reduce the homotopy equations modulo (x). Since the
differentials vanish modulo (x), the induced maps f_0 and g_0 on V are
inverse graded vector-space maps. Thus f is invertible as a graded
A-module map: after factoring out an invertible lift of f_0, it is
`1+N` with entries in the nilpotent ideal (x), and its inverse is
`1−N+N²`. Its inverse commutes with the differentials because f does.
Therefore a derived isomorphism between these minimal semifree modules
is represented by a strict DG isomorphism.

Every degree-zero graded A-linear endomorphism of F has a unique
expression

```
f=f_0+xU+x²W,
deg(f_0)=0, deg(U)=−2, deg(W)=−4.
```

It is invertible exactly when f_0 is invertible. The chain-map identity
`d_{D'} f = f d_D` is equivalent to

```
C f_0 = f_0 C,
D' f_0 = f_0 D + U C − C U.                 (1)
```

The variable W imposes no condition and has no effect.

## 3. Parameter quotient and its symmetry group

Write H^r=Hom_C^r(V,V), where the superscript denotes the degree of a
graded linear map, and define

```
δ : H^(−2) → H^(−3),    U ↦ U C − C U,
Q = H^(−3) / image(δ),
G = Aut^0(V,C).
```

Here G is the group of invertible degree-zero maps commuting with C.
It acts algebraically on Q by conjugation; the image of δ is stable
under this action. Equation(1) shows that the set of isomorphism classes
of the modules M_D is exactly the orbit set Q/G. More explicitly, an
isomorphism implies `[D']=[f_0 D f_0^(−1)]`. Conversely, a difference
of these representatives in image(δ) can be supplied by U in(1),
producing an isomorphism. A linear section Q→H^(−3) supplies a family
with parameter space Q itself.

We now compute both dimensions entirely by two-generator blocks.
There are precisely two cases of nonzero degree-zero chain maps
P_i→P_j:

| j | map space |
|---|---|
| i | scalar identity on a_i and b_i |
| i+1 | a_i→b_(i+1), b_i→0 |

Thus the algebra End^0(V,C) has dimension

```
g = sum_i p_i² + sum_i p_i p_(i+1).
```

G is the nonempty open subset of invertible elements in this
finite-dimensional algebra, so dim G=g.

For Q, decompose δ into the ordered block pairs P_i→P_j. A degree−3
map is possible only in the following three cases:

| j | degree−3 maps | image of δ | quotient dimension |
|---|---|---|---|
| i−2 | a_i→b_j | the whole one-dimensional space | 0 |
| i−3 | a_i→a_j and b_i→b_j | span of (1,−1) | 1 |
| i−4 | b_i→a_j | zero | 1 |

For j=i−2, degree−2 maps on the two corresponding diagonal positions
give the displayed surjection. For j=i−3, the sole degree−2 position
is b_i→a_j; its commutator has diagonal coefficients(1,−1). For
j=i−4 there is no degree−2 position. All other degree−3 block spaces
vanish. Multiplicities tensor these calculations with rectangular
matrix spaces. Therefore

```
e = dim Q = sum_i p_i p_(i−3) + sum_i p_i p_(i−4).
```

These calculations also give a particularly simple section Q→H^(−3):
choose representatives supported on a_i→a_(i−3), and on
b_i→a_(i−4), with arbitrary matrices between the multiplicity spaces.

## 4. A fixed multiplicity vector with more parameters than symmetries

Take p_0,...,p_27 to be four copies of the word

```
(3,0,0,3,1,0,1),
```

and set every other p_i to zero. Then

```
sum_i p_i = 32,
sum_i p_i² = 80,
sum_i p_i p_(i+1) = 21,
sum_i p_i p_(i+3) = 57,
sum_i p_i p_(i+4) = 48.
```

For clarity, the last three counts can be computed by copies of the
word. Adjacent products contribute3 within each of the four words and3
across each of the three joins, hence21. Distance-three products
contribute12 within each word and3 across each join, hence57.
Distance-four products contribute3 within each word and12 across each
join, hence48. Thus

```
f(M_D)=64,   dim Q=105,   dim G=101.
```

Every G-orbit has dimension at most101, and its Zariski closure is a
proper closed subset of Q≅C^105. Such a closed subset is nowhere dense
in the usual topology. Since C^105 is a Baire space, it cannot be the
union of countably many orbit closures. Hence Q/G is uncountable.
Equivalently, the fixed family contains uncountably many isomorphism
classes of compact DG modules with f=64.

## 5. Indecomposable objects, shifts, and AR components

The category per(A) is C-linear Hom-finite and idempotent complete,
hence Krull–Schmidt. The function f is additive on direct sums and
positive on every nonzero compact object. The positivity is also
Schmidt's minimal-semifree formula at lines903–905. Thus every
indecomposable summand of any M_D has 1≤f≤64.

If for each n in{1,...,64} there were only countably many
indecomposable isomorphism classes with f=n, there would be only
countably many finite direct sums of such objects. This contradicts
the uncountability of the isomorphism classes in our family. Therefore
some n in that finite range has uncountably many indecomposable
compact objects with f=n. Each suspension orbit is countable, so this
remains uncountable modulo suspensions.

The algebra A satisfies Schmidt's hypotheses, so his theorem
`thm:ZA` at lines890–893 identifies every AR component with Z A_infty.
Each such component has countably many vertices. Consequently the
uncountably many indecomposable objects force uncountably many AR
components. Alternatively, Hom-finiteness, Krull–Schmidt, and the
existence of AR triangles give finite valency and the same countability
of each connected component.

This proves the asserted counterstatement and refutes Schmidt's
Conjecture6.1, including its intended interpretation modulo shifts.

## Evidence and limits

The proof is symbolic; the only computer-assisted discovery was an
integer search for a finite multiplicity vector with e>g. No numerical
algebra/module computation, candidate enumeration, or QPA computation
is used in the argument. A small certificate verifies the explicit
vector and the five integer sums. The result does not specify which
integer n≤64 witnesses the indecomposable conclusion and does not
give normal forms for individual indecomposables; neither is needed
to refute the universal finiteness or countability assertion.

The author-run certificate is
`data/homological-implications/schmidt-dg-parameter-family/certificate.json`.
Its verifier is
`experiments/homological-implications/schmidt_dg_parameter_family.py`.
The exact generation-and-check invocation is

```
uv run python experiments/homological-implications/schmidt_dg_parameter_family.py --write-certificate
```

Omit `--write-certificate` to check the existing file. The run passed all19
checks using Python3.12.11 and standard-library exact integer arithmetic.
The certificate SHA-256 is
`0a0f151a6bbd949fc251eebabb0084acb3b82d09b19a14df22f173144832090b`.
Its certified scope is the fixed multiplicity vector, graded generator
counts, parameter-block list, and integer dimension counts. The symbolic
proof above establishes their mathematical interpretation and all
uncountability conclusions.

Source-level eligibility screening is supplied separately by the lead,
including the journal version retaining the question and its forward
citations. The construction is not independently audited, is not
owner-checked, and makes no publication-priority claim. From the
constructing author's perspective no mathematical gap remains.

## Source eligibility and literature scope

The formally labelled target is Karsten Schmidt, *Auslander–Reiten theory
for simply connected differential graded algebras*,
[arXiv:0801.0651v1](https://arxiv.org/abs/0801.0651v1), Conjecture 6.1.
The current arXiv record still has only v1. The source file is
`references/items/arxiv/0801.0651v1/source/arxiv-source.tex`:

- Standing simply connected Gorenstein finite-type scope: line 1608.
- Formal conjecture: lines 1635–1637.
- Explicit unresolved truncated-cube example: line 1639.
- Definition of the additive function f: lines 894–905.

The published follow-up, *Families of Auslander–Reiten components for
simply connected differential graded algebras*, Math. Z. 264 (2010),
43–62, [DOI 10.1007/s00209-008-0451-1](https://doi.org/10.1007/s00209-008-0451-1),
retains the discreteness conjecture in §4.4, printed pp.59–60, and again
identifies the degree-two truncated cube as unresolved. The published
formulas and example were visually checked on PDF pages 17–18. Its Benson
original is
`[local literature archive: sa/schmidt_k/families-of-Auslander-Reiten-components-for-simply-connected-differential-graded-algebras.pdf]`,
SHA256 `f66665f6054baad4322d3ef24721300e9d1d82dc2503ac7351f563682ee6c281`.
The repository preparation tool produced
`references/derived/text/schmidt-2010-families.txt` and its metadata;
the relevant extracted passage is at lines 1285–1295.

Forward-citation checks were run separately against the thesis and journal
paper, with correct resolved identities and complete provider pagination:

| Source | Semantic Scholar | OpenAlex | Merged citing records |
|---|---:|---:|---:|
| arXiv:0801.0651 | 22/22 | 9/9 | 19 |
| DOI 10.1007/s00209-008-0451-1 | 8/8 | 9/9 | 8 |

The outputs are
`data/homological-implications/schmidt-compact-dg/citations-thesis.json`
and `data/homological-implications/schmidt-compact-dg/citations-journal.json`.
They can be refreshed, allowing for changes in the services, with
`uv run python tools/reference_citations.py arxiv:0801.0651 --json`
and the corresponding DOI query.

Targeted primary-source screening included:

- Jørgensen, [arXiv:0801.2052v2](https://arxiv.org/abs/0801.2052v2),
  *Calabi–Yau categories and Poincare duality spaces*. Its Open problems
  section, TeX lines 2166–2208, still identifies the thin-cohomology
  discrete-versus-continuous question as unresolved.
- Jin, [arXiv:1812.03737v3](https://arxiv.org/abs/1812.03737v3),
  *Cohen-Macaulay differential graded modules and negative Calabi–Yau
  configurations*. The standing assumptions are nonpositive, and §4,
  TeX lines 924–931, studies Cohen–Macaulay modules over truncated
  polynomial algebras with generator degree at most zero. This does not
  settle the present positive-degree compact-module conjecture.
- Mao–Zhu, [arXiv:2509.01120v2](https://arxiv.org/abs/2509.01120v2),
  *Quillen–Suslin Theorem for connected cochain DG algebras*. Its abstract
  and introduction concern semifreeness of semiprojective modules and
  equality of ghost and cone lengths; they do not supply the claimed
  discreteness resolution.
- Iyama–Nakaoka–Palu,
  [arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3),
  *Auslander–Reiten theory in extriangulated categories*. Its general
  Auslander–Reiten results cite Schmidt as an example of a dg setting;
  no settlement of this target was identified.

The remaining graph records were screened by bibliographic subject and
targeted discovery; they are not all claimed to have received full-text
review. No matching prior resolution was found. Complete pagination does
not certify complete scholarly coverage, and this record does not certify
publication priority. Source eligibility and citation screening are
separate from mathematical proof checking; the latter was deferred by the
owner and was not performed by the lead or an independent agent.

## Canonical implications

Claim 196 records the full refutation of Schmidt Conjecture 6.1 over C,
including its intended assertion modulo shifts and its countability
consequence. The tenth owner-authorized campaign is complete at
constructing-agent evidence level. The proof was preserved without a
lead mathematical recheck, independent audit or owner check.
