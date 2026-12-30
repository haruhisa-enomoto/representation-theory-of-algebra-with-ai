# Necessary conditions for the embedding in Problem 12

Date: 2026-11-06T11:06:15+09:00
Agent: Codex

Status: proved/agent for the necessary conditions below. Problem 12 remains
unresolved. This is a constructing-agent argument, not independently audited
or owner-checked. No computational evidence is used.

## Target and conventions

Ringel's Problem 12 asks whether every homogeneous tube of a connected tame
algebra over an algebraically closed field is contained in the essential image
of a controlled exact embedding `F:L→mod A`. Here `L` is the full exact
subcategory of the Kronecker category obtained by removing modules with a
simple direct summand. Control has the survey's meaning: there is a class
`C=add C` such that

```text
Hom_A(FX,FY) = F Hom_L(X,Y) ⊕ [C](FX,FY),
```

where `[C]` is the ideal of maps factoring through objects of `C`.
Neither preservation of all indecomposables nor a finite control class is
assumed. In particular, one must not replace this definition by the stronger
one used in some later work.

Use left representations of `1 ⇉ 2`, with both arrows from 1 to 2. Write
`P_n` for the preprojective of dimension `(n,n+1)`, `I_n` for the
preinjective of dimension `(n+1,n)`, and `R_{λ,n}` for the regular module
of quasi-length `n` at `λ∈P¹(k)`. Thus `L` has the indecomposables
`P_n,I_n,R_{λ,n}` for `n≥1`; `P_0,I_0` are the omitted simples.

Let `T` be a homogeneous tube of `A`, with modules `S_n` of quasi-length
`n≥1`. Write `d=dim S_1`, using a fixed complete set of primitive
idempotents of a basic algebra `A`. Passing to a basic algebra does not
change the question. The almost split sequences in the tube imply
`dim S_n=n d`.

The arguments in Sections 1–3 only need an additive controlled exact
embedding. Section 4's matrix-pencil and determination assertions additionally
assume that `F` is `k`-linear. This qualification is explicit because the
survey's general definition does not separately state linearity.

## 1. Irreducible maps cannot come entirely from control

If `FX` is a nonzero indecomposable, then `X` is indecomposable and
`FX` does not belong to `C`. The first assertion follows from additivity
and faithfulness. For the second, otherwise its identity would lie in both
summands of the control decomposition.

Suppose `FX` and `FY` are indecomposable. Every controlled map between
them lies in the square of the radical of `mod A`. Indeed, its intermediate
object decomposes into indecomposables belonging to `C`, none isomorphic
to either endpoint. Both maps in each resulting factorization are radical.

Control also makes `F` reflect sections and retractions. For example, if
`h Ff=1`, decompose `h=Fg+c`. Then

```text
1 = F(gf) + c Ff.
```

The second term is controlled; uniqueness in the direct sum implies
`gf=1`. The retraction argument is dual.

Consequently, if `f:X→Y` factors through `Z` with its first factor not a
section and its second not a retraction, and `FX,FY` are indecomposable,
then `Ff` belongs to the radical square. Reflection of sections and
retractions gives this conclusion even when `FZ` is decomposable.

In particular, if there is an irreducible map `FX→FY`, then
`Hom_L(X,Y)≠0`: in its control decomposition the uncontrolled summand
cannot vanish, since a controlled map is in the radical square.

## 2. The source tube and quasi-lengths are forced

**Proposition.** If the essential image of `F` contains every `S_n`, then
there is a single parameter `λ_0∈P¹(k)` such that

```text
F(R_{λ_0,n}) ≅ S_n       for every n≥1.
```

**Proof.** Choose indecomposable `X_n∈L` with `FX_n≅S_n`. Neighboring
modules of a homogeneous tube have irreducible maps in both directions.
Section 1 therefore gives nonzero maps in both directions between
`X_n` and `X_{n+1}`.

The Kronecker Hom formulas show that two distinct indecomposables with
nonzero maps in both directions must be regular modules in the same
homogeneous tube. Among preprojectives or among preinjectives, Hom is zero
in one direction; between the three different types it is zero in one
direction; and different regular tubes are orthogonal. Thus
`X_n=R_{λ_0,r_n}` for one parameter `λ_0` and positive integers `r_n`.

Put `v=dim F(R_{λ_0,1})`. Exactness and the usual regular filtration give
`dim F(R_{λ_0,r})=r v`. Comparing dimensions with the target tube gives
`r_n v=n d`, hence `r_n=n r_1`.

Suppose `r=r_1>1`. Every map `R_{λ_0,r}→R_{λ_0,2r}` factors through
`R_{λ_0,r+1}`, with neither factor split. For example, in the
`k[t]` description, a map `k[t]/t^r→k[t]/t^{2r}` sends 1 to
`t^r q(t)` and factors through `k[t]/t^{r+1}` by sending 1 first to
`t q(t)`, then sending 1 to `t^{r-1}`. The zero map can be treated
separately. Both nonzero factors are between indecomposables of distinct
lengths and cannot split.

Now decompose an irreducible map `S_1→S_2` into an image map plus a
controlled map. The image map is in the radical square by the preceding
factorization and Section 1. The controlled map is also in the radical
square. This contradicts irreducibility. Therefore `r_1=1`, proving the
proposition.

This conclusion applies to the essential image itself, not merely to the
indecomposable summands outside the control class. It uses no assumption
that `F` preserves indecomposability elsewhere in `L`.

## 3. Exactness bounds the dimensions of the remaining images

In the Grothendieck group of the exact category `L`, let
`p=[P_1]` and `r=[R_{λ,1}]`. The latter is independent of `λ`.
To see this, realize `P_n` as

```text
k[X,Y]_(n−1) ⇉ k[X,Y]_n,
```

with arrows multiplication by `X,Y`. Multiplication by any nonzero linear
form yields an exact sequence

```text
0 → P_n → P_{n+1} → R_{λ,1} → 0,
```

and its quotient parameter runs over `P¹(k)`. Taking `n=1` gives
`r=[P_2]−[P_1]`, independently of the parameter. Duality gives the analogous
relations for the preinjectives, and regular filtrations give
`[R_{λ,n}]=nr`.

Finally, there is an exact sequence in `L`

```text
0 → P_1 → R_{0,3} → I_1 → 0.
```

For an explicit construction, take the regular arrows `1,N` on `k³`,
where `N(e_1)=e_2`, `N(e_2)=e_3`, and `N(e_3)=0`. Use `ke_1` at the
source and `ke_1+ke_2` at the sink for the subrepresentation. This is
`P_1`; its quotient is `I_1`. Hence `[I_1]=3r−p`.

The classification of Kronecker indecomposables now shows that `K_0(L)`
is generated by `p,r`. Their dimension vectors `(1,2),(1,1)` are a
unimodular basis of `Z²`, so there are no further relations. Explicitly,
for a module `X` of dimension `(a,b)`,

```text
[X] = (b−a)p + (2a−b)r.
```

Under the hypothesis of Section 2, `F` sends `r` to `d`. Set
`w=dim F(P_1)−d`. It follows that

```text
dim F(X)   = a d + (b−a)w,
dim F(P_1) = d+w,
dim F(P_2) = 2d+w,
dim F(I_1) = 2d−w.
```

Nonnegativity of the first and last special cases gives the componentwise
bounds

```text
−d ≤ w ≤ 2d.
```

In particular, all objects of `F(L)` are supported on the support of
`S_1`. The possible dimension vectors of `F(P_1)` and `F(P_2)` lie
respectively between `0,3d` and `d,4d`. The zero lower bound is
componentwise: the entire module `F(P_1)` is nonzero by faithfulness.

Thus the two image dimension vectors have finitely many possibilities.
This does not make the possible modules or functors a finite set.

## 4. The resulting matrix-pencil test in the linear case

Assume additionally that `F` is `k`-linear. Let `f_0,f_1:P_1→P_2` be
multiplication by `X,Y`. These form a basis of `Hom(P_1,P_2)`. Every
nonzero linear combination is a monomorphism with a regular simple
cokernel. Consequently, with

```text
U=F(P_1),  V=F(P_2),  g_0=F(f_0),  g_1=F(f_1),
```

every map `a g_0+b g_1`, for `(a,b)≠(0,0)`, must be injective. At the
parameter corresponding to `λ_0`, its cokernel is `S_1`. Here
`dim V−dim U=d`, `dim U≤3d`, and `dim V≤4d` componentwise.

There is a useful reason to focus on this pair of modules and maps.
`P_1⊕P_2` is a projective generator of the exact category `L`, and every
object has a projective presentation of length at most one. The following
argument records this assertion so that determination by the pencil does
not rely on an unproved analogy with an abelian category.

Both modules are projective in `L`: `P_1` is projective in the ambient
Kronecker category, and the Kronecker Ext formulas give
`Ext¹(P_2,X)=0` for every `X∈L`. For an indecomposable `X≠P_1`, put
`h=dim Hom(P_2,X)` and take its evaluation map `P_2^h→X`.
It is surjective. For preprojectives this follows from multiplication of
binary forms; for a regular module with arrows `1,T`, maps out of `P_2`
are parametrized by a vector `v`, with source columns `v,Tv` and sink
columns `v,Tv,T²v`, which span at both vertices as `v` varies. The infinite
regular parameter follows by exchanging the arrows. For a preinjective
`I_m`, with arrows `[I_m 0]` and `[0 I_m]`, a map out of `P_2` has
source columns `u,v` satisfying `u_(j+1)=v_j` for `1≤j≤m`; the free
choices span both vertices, again proving surjectivity.

Let `K` be the evaluation kernel. Since it embeds into a sum of copies of
`P_2`, the Hom formulas imply that its indecomposable summands can only
be `P_0,P_1,P_2`. Applying `Hom(P_2,−)` to the evaluation sequence gives
`Hom(P_2,K)=0=Ext¹(P_2,K)`, because evaluation is an isomorphism on this
Hom space. The Hom vanishing excludes `P_2`, and the Ext vanishing excludes
`P_0`. Hence `K` is a sum of copies of `P_1`. In particular, its sequence
is a conflation of `L`.

The resulting presentations are

```text
0 → P_1^(n−2) → P_2^(n−1) → P_n     → 0     (n≥2),
0 → P_1^n     → P_2^n     → R_{λ,n} → 0,
0 → P_1^(n+3) → P_2^(n+2) → I_n    → 0     (n≥1).
```

An exact linear functor is therefore determined up to natural isomorphism
by its restriction to `add(P_1⊕P_2)`, hence by `U,V,g_0,g_1`. Indeed,
projective presentations determine the images as cokernels, and projectivity
lifts morphisms to presentations; different lifts induce the same cokernel
map. No assertion that every pencil gives an exact or controlled functor is
being made.

## What remains unresolved

These are necessary conditions, not a resolution or a sufficient criterion.
The remaining issue is to construct such an exact controlled functor for an
arbitrary tame homogeneous tube, or exhibit a tube for which no functor can
meet these conditions. Even in the linear case, a pencil of monomorphisms
with the right cokernel is not enough: exactness on all of `L` and the
factorization ideal required by control still need proof.

The next concrete route is to examine non-generalized-standard homogeneous
tubes using these bounded image modules. Their extra endomorphisms must be
accounted for by a control class that avoids every image object in the target
tube. For each candidate, first test the forced tube assignment and the
dimension bounds; only then attempt the pencil and its control ideal.
If the proposed obstruction uses the linear pencil, the linearity convention
must first be settled or the argument extended to additive embeddings.

Ordinary parametrizations of a tube by nilpotent `k[t]`-modules do not solve
this problem: the functor must also include the preprojective and preinjective
objects of `L`. This is precisely where the bounded presentation condition
adds information.

## Source checks and search scope

- Ringel, [*Combinatorial Representation Theory: History and Future*](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf),
  pp. 11 and 13: the control definition and exact Problem 12. Both source
  pages were visually checked. The same-day failed forward-citation lookups
  and their limitations remain recorded in the
  [literature note](2026-11-06-101943-literature-status.md#f-search-coverage-and-remaining-gaps).
- Auslander–Reiten–Smalø, *Representation Theory of Artin Algebras*,
  Chapter VIII, Section 7, especially Theorem 7.5, printed pp. 308–309:
  the classification and Hom/Ext formulas for Kronecker modules. The local
  Benson PDF is `maths-papers/an/auslander-reiten-smalo/representation-theory-of-Artin-algebras.pdf`.
  The existing derivatives `ars-kronecker-normal-forms.ocr.txt` and
  `ars-kronecker-formulas.ocr.txt` were read; PDF pages 318–319 were visually
  checked against the formulas. Our `P_n` is the book's `Q_n`.
- Gregory–Prest, [arXiv:1411.3221v2](https://arxiv.org/abs/1411.3221v2),
  was consulted as related controlled-embedding work. Its finite-control and
  indecomposability hypotheses are not substituted for the survey's definition.

Local catalog and focused public searches for the exact embedding, tube,
and problem-number phrases did not locate a full resolution. This is not a
certification of present-day openness or novelty of these necessary conditions.
No already settled question is counted as a new campaign resolution.

## Canonical implications

The active campaign now targets Problem 12 while retaining the owner's
broader mandate to settle one remaining precise survey question. Its status
stays unresolved. The necessary conditions provide the present research
boundary and a specific next test; they do not satisfy the completion goal.
Problem 8 remains excluded as already settled in this thread.
