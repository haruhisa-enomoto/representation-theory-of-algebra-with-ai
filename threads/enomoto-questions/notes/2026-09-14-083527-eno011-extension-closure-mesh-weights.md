Date: 2026-09-14T08:35:27+09:00
Agent: /root
Type: proof and source audit
Status: proved/agent

# Extension-closed supports are zero sets of nonnegative mesh weights

## Statement

Let A be a representation-finite Artin algebra, let Ω be its finite set of
indecomposable module classes, and let K⊆Ω. Write C=add K. For each
nonprojective X, write the ambient almost split sequence as

```text
0 → τX → E_X → X → 0.
```

Then the following are equivalent.

1. C is extension-closed.
2. There are rational numbers w_T, for T∈Ω, such that

   ```text
   w_T = 0  for T∈K,
   w_T ≥ 1  for T∉K,
   w_X + w_(τX) − Σ_T [E_X:T] w_T ≥ 0
                                      for every nonprojective X.
   ```

Here [E_X:T] is the actual indecomposable multiplicity, supplied by the
appropriate arrow valuation. There is no mesh inequality at a projective
vertex. The lower bound 1 is just a normalization of strict positivity;
finitely many positive rational weights can be scaled to satisfy it.

Consequently, the ordinary marked valued AR translation graph determines
every extension- and summand-closed vertex support, its inclusion poset,
and the extension-and-summand closure of any support. Testing one support
requires a finite system of rational linear inequalities. No standardness,
algebraic closedness, or dimension labels are assumed.

This resolves ENO-011 at proved/agent. It is a synthesis of classical
Hom-order theory, degeneration closure, and finite-dimensional separation;
no claim of literature novelty is made. The proof does not require ENO-018.

## 1. Mesh coordinates and Hom order

Use the split Grothendieck coordinates Z^Ω: e_X denotes the multiplicity
vector of X. Form the square mesh matrix B with columns

```text
B e_X = e_X − [E_X] + e_(τX)       if X is nonprojective,
B e_P = e_P − [rad P]              if P is projective.
```

Let Δ_T=End_A(T)/rad End_A(T), and let d_T be its length over the
commutative Artin base R. The normalized Hom matrix is

```text
H_(T,X) = length_R Hom_A(T,X) / d_T.
```

These are integers: they are lengths under precomposition by End_A(T).
The representable projective resolutions of the simple functors give
HB=I. Thus B is unimodular and H=B^(-1). This also explains why valuation
multiplicities, rather than unweighted adjacency, must be used. See the
[finite-AR audit](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md)
for the existing normalization convention.

For a short exact sequence 0→U→V→W→0 put z=[U]+[W]−[V]. Its
contravariant defect has normalized composition vector a=Hz≥0, with
a_P=0 at all ambient projectives. Hence

```text
z = B a = Σ_(X nonprojective) a_X (e_X + e_(τX) − [E_X]).       (1)
```

Conversely, if a is any nonnegative integral vector supported on the
nonprojectives, put z=Ba and define actual modules N and M by

```text
[N]=z_+,             [M]=(−z)_+.
```

The mesh relations imply that N and M have the same ordinary K₀ class.
Moreover H([N]−[M])=a≥0. In particular they have the same R-length and

```text
length_R Hom_A(T,M) ≤ length_R Hom_A(T,N)  for every T.        (2)
```

The algebraic Hom-order theorem for representation-finite Artin algebras
now supplies an exact sequence

```text
0 → Z → Z ⊕ M → N → 0.                                      (3)
```

Smalø states precisely this Artin scope; a proof with the source's
typographical reversals corrected is included in Section 5 below. Thus (3)
is not obtained by extrapolating the algebraically closed field theorem.

## 2. Why summand closure permits reversing a degeneration

We use the following fact for any Artin algebra, without assuming finite
representation type:

> If C is extension- and summand-closed, N∈C, and an exact sequence (3)
> exists, then M∈C.

Write its injection as (f,g):Z→Z⊕M. By the Fitting decomposition, split Z
into the invertible and nilpotent parts of f. An automorphism of Z⊕M
eliminates the component of g on the invertible part; cancel that split
identity sequence. We can therefore suppose that f^r=0 for some r≥1.

For n≥1 define an injection

```text
i_n: Z → Z ⊕ M^n,
     z ↦ (f^n z, g f^(n−1) z, …, g f z, g z),
```

and put Q_n=coker i_n. These injections are composites of the injections

```text
j_n: Z ⊕ M^(n−1) → Z ⊕ M^n,
     (z,m) ↦ (f z,g z,m).
```

Every j_n has cokernel N. The cokernel sequence for two composable
monomorphisms gives

```text
Q_1 ≅ N,       0 → Q_(n−1) → Q_n → N → 0       (n≥2).
```

Thus all Q_n belong to C. Since f^r=0, i_r has zero component in the
first Z summand of its target, so

```text
Q_r ≅ Z ⊕ coker(Z → M^r).
```

Summand closure gives Z∈C. Sequence (3), with endpoints Z,N in C, now
gives Z⊕M∈C and hence M∈C. This proves the fact.

Over algebraically closed fields, this is the implication
extension-and-summand closure ⇒ degeneration openness in Pütz–Sauter.
The elementary argument above supplies exactly the Artin generality used
here. It does not assert that degeneration order equals extension order.
Those orders can differ even in finite representation type.

Combining Sections 1–2, C is extension-closed exactly when

```text
N∈C and M≤Hom N with [M]=[N] in K₀(A) imply M∈C.             (4)
```

For the reverse implication, any sequence 0→U→V→W→0 gives
V≤Hom U⊕W with equal K₀ classes, so (4) applies when U,W∈C.

## 3. The finite alternative and the proof of the criterion

Put D=Ω\K, and let A_D be the submatrix of B with rows in D and columns
at the nonprojectives. The weight problem in the statement is

```text
A_D^t w_D ≥ 0,             w_D ≥ 1.                         (5)
```

Farkas's lemma gives exactly one of the following alternatives:

```text
(i)  (5) has a rational solution;
(ii) there is a rational a≥0 with A_D a≤0 and Σ_(T∈D)(A_D a)_T<0.
```

Indeed apply the usual alternative to the inequalities with coefficient
matrix formed by stacking A_D^t and I. An infeasibility certificate is a
pair a,b≥0 with A_D a+b=0 and Σ b_T>0. All matrices are integral, so a
real feasible system has rational witnesses. Empty D causes no exception:
the zero weight solves (i), while (ii) is impossible.

Suppose C is extension-closed but (ii) holds. Scale a to be integral,
pad it by zero at projectives, and set z=Ba. Then z_D≤0 and at least one
coordinate of z_D is negative. The modules N=z_+, M=(−z)_+ constructed
in Section 1 satisfy N∈C, M∉C and M≤Hom N. This contradicts (4).
Therefore the weights in (i) exist.

Conversely suppose the weights exist and extend them additively to
modules. For any short exact sequence, (1) implies

```text
w(U)+w(W)−w(V) = Σ_(X nonprojective) a_X w(B e_X) ≥ 0.
```

If U,W∈C, the left side is −w(V). Nonnegativity of all weights forces
w(V)=0, which, by positivity outside K, means V∈C. This proves the
theorem in both directions.

The negative certificate is a combination of meshes; an individual mesh
need not already have both endpoints in K. This distinction is essential.

## 4. A small example of the distinction

For right modules over k(1→2→3), let S_i be the simples,
P₂=[2,3], P₁=[1,3], and L=[1,2]. Take C=add(S₁⊕P₂).
There is an exact sequence

```text
0 → P₂ → P₁ → S₁ → 0,
```

so C is not extension-closed, although no ambient AR sequence has both
endpoints in C. The meshes ending at S₁ and L are

```text
b₁ = [S₁]+[S₂]−[L],
b_L = [L]+[P₂]−[S₂]−[P₁].
```

Their sum is [S₁]+[P₂]−[P₁]. The two weight inequalities would force
0≥w(P₁)>0. This is an exact mesh-combination obstruction visible directly
in the graph. It illustrates why merely closing supports under individual
AR middle terms is insufficient.

## 5. Audit of the Artin Hom-order input

Here is a complete version of the required implication in Smalø's
Theorem 5.2. We use equal K₀ classes, which suffices for this application.
Write h_V=Hom_A(−,V), and write [U,V] for length_R Hom_A(U,V) in this
section only.

First, if M≤Hom N, M,N have no common nonzero summand and both are
nonzero, then [N,M]<[N,N]. Otherwise choose generators of Hom_A(M,N)
over R and form the corresponding left add N-approximation f:M→N^s.
With T=coker f, the maps into N give

```text
[N^s,N]−[T,N]=[M,N].
```

The length of the image of Hom_A(N^s,M)→End_A(M) is

```text
[N^s,M]−[T,M] ≥ [N^s,N]−[T,N] = [M,N] ≥ [M,M].
```

Here the first inequality uses [N,M]=[N,N] and Hom order at T; the
last uses Hom order at M. The image is therefore all of End_A(M).
The identity factors through f, making M a summand of N^s, a contradiction.
After cancelling common summands, it follows that whenever M≤Hom N
are unequal but have equal K₀ classes, some indecomposable summand X of N
has [X,M]<[X,N]. This is the strictness assertion needed below.

The finite functor category mod(mod A) is an Artin module category of
global dimension at most two. Indeed a presentation h_V→h_W→F→0
extends to a resolution by adjoining h_(ker(V→W)). Choose a subfunctor
J⊆h_N minimal with respect to

```text
length_R J(T) ≥ length_R h_M(T)        for all indecomposable T.
```

Such J exists because h_N has finite length. At every ambient projective
P, J(P) and h_N(P) have the same length, since M,N have equal K₀ classes.
As a submodule of a projective in a category of global dimension at most
two, J has projective dimension at most one. Choose its minimal resolution

```text
0 → h_B → h_A → J → 0.
```

The inequalities give M⊕B≤Hom A; evaluation at ambient projectives
gives [M]+[B]=[A] in K₀(A). If the composition vector of J differs from
that of h_M, strictness supplies an indecomposable summand X of A with

```text
length_R J(X)−length_R h_M(X) ≥ d_X.
```

Minimality of the projective resolution implies im(h_B→h_A)⊆rad h_A.
Write A=X⊕A′ and replace h_A by rad h_X⊕h_(A′). Its image J′ in J
has quotient J/J′≅S_X, so it lowers the normalized composition vector
by exactly one at X and nowhere else. Then J′ still satisfies all the
required lower bounds, contradicting minimality of J. Therefore J and
h_M have the same composition vector.

Set F=h_N/J. A minimal projective resolution is

```text
0 → h_Z → h_Y → h_(N₀) → F → 0,
```

where N₀ is a summand of N: the projective cover of a quotient of h_N
is a summand of h_N. Since F vanishes on ambient projectives, evaluation
there shows that the underlying module sequence 0→Z→Y→N₀→0 is exact.
The composition-vector equality, together with invertibility of H, gives

```text
[Z]−[Y]+[N₀]=[N]−[M]                  in Z^Ω.
```

Write N=N₀⊕N₁. Then Z⊕M≅Y⊕N₁. Adjoin the split identity sequence
on N₁ to obtain 0→Z→Y⊕N₁→N→0, which is (3).

This proof follows Smalø's functor argument. The published sketch has
A,B reversed in the displayed presentation of J on p.35; its following
inequality and paragraph use the corrected order above. On p.37 the
assumed Hom equality also reverses M,N in one term; the displayed length
argument requires [N,M]=[N,N]. Both slips were verified in the PDF images
and corrected explicitly here. They do not affect the theorem statement.

## 6. Literature and exact locators

- Grzegorz Zwara, *Degenerations for modules over representation-finite
  algebras*, Proc. Amer. Math. Soc. 127 (1999), 1313–1322,
  DOI [10.1090/S0002-9939-99-04714-0](https://doi.org/10.1090/S0002-9939-99-04714-0).
  Theorem 1 gives the two degeneration sequences; the introductory
  convention is an algebraically closed field. The existing derivative
  `references/derived/text/zwara-degenerations-representation-finite.txt`,
  lines 18–76, identifies this scope and explicitly warns that degeneration
  and extension orders can differ in finite type. This source is background
  for the general argument, not a substitute for the Artin statement.
- Sverre O. Smalø, *Lectures on algebras*, Rev. Un. Mat. Argentina 48(2)
  (2007), 21–45, [published PDF](https://inmabb.criba.edu.ar/revuma/pdf/v48n2/v48n2a03.pdf).
  Printed p.32 extends the convention to commutative Artin bases and defines
  degeneration by exact sequences. Theorem 5.2 and Lemma 5.3, pp.35–37,
  give the finite-type Artin Hom-order theorem and its strictness input.
  Local item `paper:smalo-lectures-on-algebras`; derivative
  `references/derived/text/smalo-lectures-on-algebras.txt`, lines 375–389,
  482–493, 516–640. PDF pages 12,15–17 were visually checked; Section 5
  supplies the corrected full argument for the precise input used here.
- Alexander Pütz and Julia Sauter, *Quasi-projective varieties are
  Grassmannians for fully exact subcategories of quiver representations*,
  [arXiv:2412.13710v1](https://arxiv.org/abs/2412.13710v1), published in
  Bull. London Math. Soc. (2025), DOI 10.1112/blms.70123. In the versioned
  `arxiv-source.tex`, lines 500–502 set the algebraically closed field scope;
  lines 527–539 state and prove the equivalence of degeneration openness
  and extension closure for additively closed subcategories. Section 2
  above proves the necessary algebraic form over any Artin base.

The local catalog was checked before discovery. Forward-citation queries
on 14 September 2026 exhausted both provider paginations for Zwara (63
deduplicated records) and Pütz–Sauter (zero returned records). The targeted
Smalø title query returned two Semantic Scholar records but failed exact-title
resolution at OpenAlex; that additional query is incomplete. No absence or
novelty inference is drawn from these counts. The relevant additional lead,
Mróz–Zwara's 2014 degeneration algorithms, concerns deciding degeneration
and its predecessors/successors; its publisher abstract was checked, not
used as proof evidence.

## 7. Exact computation and implementation

The method `FiniteARGraph.extension_closure_test` in
[`lib/finite_ar_reconstruction.py`](../../../lib/finite_ar_reconstruction.py)
returns either exact rational weights or a nonnegative rational combination
of nonprojective meshes obstructing them. Z3 solves quantifier-free rational
linear arithmetic, and returned certificates are checked with Python exact
fractions. Undecided solver results raise an error.

The [QPA computation manifest](../../../results/enomoto-questions/eno011-extension-check.md)
records all 4,240 supports across four complete indecomposable catalogs:
16 for k[t]/(t⁴) over GF(5), 64 for inward A₃ over GF(5), 64 for the
two-cycle truncated at length three over GF(5), and all 4,096 for inward
D₄ over GF(2). There are respectively 3,35,29,361 closed supports.

Every accepted support has a checked weight certificate. Every rejected
support has a concrete QPA extension with endpoints in the support and
a middle summand outside. All 369 extension classes between ordered
indecomposable pairs, including split classes, were covered in these
four examples. Thus this verification does not assume that testing
indecomposable endpoint pairs would suffice for an arbitrary algebra.
There are 428 accepted and 3,812 rejected supports. These finite-field
computations check the implementation; the proof supplies full Artin scope.

Six targeted tests passed, including the three existing approximation
tests, a valued B₂ case, the local cyclic case, semisimple boundaries,
and an A₃ obstruction requiring a combination of two meshes.

## Canonical implications

ENO-011 is affirmative at proved/agent, with primary ownership in
enomoto-questions:10. Together with op-invariance:32–33, this answers
ENO-011–018 at their intended representation-finite Artin scope.
The question catalog now records 29 answered items and 28 without a
complete answer, comprising 7 negative and 22 affirmative/constructive
answers. No owner proof check or manuscript authorization is inferred.
