# Jordan–Hölder and the projective count in every finite-type exact category

Date: 2026-11-09T22:31:48+09:00
Agent: OpenAI coding agent
Status: proved/agent; a deduction from checked literature inputs, not independently audited or owner-checked
Question: finite-exact-jhp-projective-count

## Question and answer

The owner asked whether a Hom-finite Krull–Schmidt exact k-category E with
finitely many indecomposable isomorphism classes satisfies Jordan–Hölder
exactly when its numbers of intrinsic simple and indecomposable projective
objects agree. The motivating case is an extension- and summand-closed
subcategory of mod A for a finite-dimensional algebra A.

Serves: deciding whether the numerical criterion used in the string study
requires any string or cotilting hypothesis. A positive answer establishes
its general exact-category scope; a negative answer would identify an extra
hypothesis needed for the numerical argument.

**Theorem.** Let k be any field and E a Hom-finite Krull–Schmidt exact
k-category with finitely many indecomposable isomorphism classes. Write
n=|ind E|, p=|ind proj E|, i=|ind inj E| and s=|simp E|, where simples,
projectives and injectives refer to the given exact structure. Then:

1. E is a length exact category and has finitely many simple isomorphism classes.
2. K₀(E) is free abelian of rank p, and p=i.
3. E has JHP if and only if s=p, equivalently if and only if s=i.

Thus the answer is affirmative in the full abstract setting of the question.
In the module-subcategory application, only E must have finite type; A need
not be representation-finite. No cotilting assumption is needed.

## Literature inputs and scope

The local catalog was checked first. Both sources were already available as
versioned TeX; their precise statements and relevant hypotheses were read.
A focused public search and the official arXiv records confirmed their
bibliographic identities. The conclusion here is presented as a consequence
of these results, without a novelty claim.

- Haruhisa Enomoto, *Classifications of exact structures and
  Cohen–Macaulay-finite algebras*, Adv. Math. 335 (2018), 838–877,
  [arXiv:1705.02163v4](https://arxiv.org/abs/1705.02163v4).
  Local source: `references/items/arxiv/1705.02163v4/source/arxiv-source.tex`.
  Proposition A.3 and Corollary A.4 (source lines 1597–1620) supply AR
  conflations at every nonprojective indecomposable. Corollary 3.18
  (`grocor`, lines 1337–1342) says Ex(E)=AR(E). Its hypotheses hold with
  the noetherian complete local base ring R=k, which is artinian.
  Equivalently, End(G) is finite-dimensional for an additive generator G,
  so every defect functor has finite length and the exact structure is
  admissible (lines 1004–1007); Theorem `groth`, lines 1307–1335, applies.
- Haruhisa Enomoto, *The Jordan–Hölder property and Grothendieck monoids
  of exact categories*, Adv. Math. 396 (2022), 108167,
  [arXiv:1908.05446v3](https://arxiv.org/abs/1908.05446v3).
  Local source: `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`.
  Theorem 4.12 (`JHchar1.5`, lines 1147–1166) characterizes JHP for a
  length exact category by independence of its simple classes in K₀.
  The subsequent theorem `JHchar2` (lines 1169–1185) gives the free-rank
  criterion. The module realization used in its later counting theorem
  requires E≃⊥U with id U finite (`assumperp`, lines 1273–1275;
  `assumprop`, lines 1300–1311; `artinmain`, lines 1324–1330).
  The proof below obtains the requisite free-rank statement by finite-type
  AR theory instead, so that module realization is unnecessary.

These are checked literature inputs. The all-field normalization and their
assembly into the stated theorem are recorded as the constructing agent's
argument below.

## Proof

### Finite composition series

Choose an additive generator G consisting of one representative of every
indecomposable class. The functor Hom(G,−) is fully faithful on E=add G.
For an inflation X→Y, the induced map Hom(G,X)→Hom(G,Y) is injective.
If its dimensions agree, it is an isomorphism, hence X→Y is an isomorphism
by full faithfulness. Consequently every proper inflation strictly increases
the nonnegative integer dim_k Hom(G,−).

For any fixed object Y, every chain of proper admissible subobjects has
length at most dim_k Hom(G,Y). A chain of maximal length has simple
successive quotients: a proper admissible subobject of any quotient could
be pulled back to refine the chain. Thus every object has a composition
series and E is a length exact category. Every simple object is
indecomposable, since a nontrivial direct sum has a proper split admissible
subobject. In particular s≤n is finite. The simple classes generate K₀(E).

### A direct summand of relations

Let F=K₀^sp(E), the split Grothendieck group, which is ℤⁿ by
Krull–Schmidt. For every nonprojective indecomposable T choose its AR
conflation

    0 → τT → B_T → T → 0,

and put r_T=[τT]−[B_T]+[T] in F. The first literature input says that
these n−p elements generate the entire subgroup R of exact relations.
Thus K₀(E)=F/R.

For each indecomposable U let

    D_U=End_E(U)/rad End_E(U),     d_U=dim_k D_U.

The ring End_E(U) is finite-dimensional and local. Every finite-dimensional
right module over it has a composition series all of whose factors are its
unique simple module D_U. In particular the function

    h_U([X]) = dim_k Hom_E(U,X)/d_U

is integer-valued and defines a homomorphism F→ℤ. This division is justified
by module length over End_E(U); it does not assert that Hom_E(U,X) itself
is a module over D_U.

Apply Hom_E(U,−) to the AR conflation ending at T. Its cokernel is zero
when U is not isomorphic to T, because every map from that indecomposable
U to T is a non-retraction and therefore factors through B_T→T. When
U=T the cokernel is D_T, since the image in End_E(T) is precisely its
radical. Left exactness and the chosen normalization therefore give

    h_U(r_T)=δ_(U,T).

Restrict U to the nonprojective indecomposables and assemble these maps:

    H:F→ℤ^(n−p),       H(x)=(h_U(x))_U.

If j:ℤ^(n−p)→F sends the standard basis vector e_T to r_T, then Hj=id.
Hence j is a split injection, its image is R, and

    F = R ⊕ ker H,       K₀(E) ≅ ker H ≅ ℤᵖ.

Applying the same argument to E^op gives rank K₀(E)=i, since reversing
conflations leaves their Grothendieck relations unchanged. Therefore p=i.
No projective-resolution hypothesis has entered the argument.

### The count and JHP

Write the intrinsic simple classes as S₁,…,S_s. Their composition series
give a surjection

    φ:ℤˢ → K₀(E),       e_a ↦ [S_a].

If s=p, this is a surjection between free abelian groups of the same finite
rank, hence an isomorphism. Any two composition series of an object X give
vectors in ℕˢ with the same image [X] under φ. Injectivity makes their
factor multiplicities equal. Thus E has JHP.

Conversely, if E has JHP, the vector of simple-factor multiplicities is
well-defined for every object. For a conflation X→Y→Z, concatenate a
composition series of X with the inverse images of a composition series
of Z. Exact-category pullbacks give a composition series of Y. Therefore
the multiplicity vector is additive on conflations and induces an inverse
to φ. Hence K₀(E)≅ℤˢ, so s=rank K₀(E)=p. This also proves the relevant
instance of the second literature input directly. ∎

## Canonical implications

The projective/simple counting part of claim 20 is a special case of this
general exact-category theorem. Its string-combinatorial descriptions of
simples and JHP obstructions remain separate results. Add the general
statement as claim 41 and link it from the thread's theory map. No live
research question is retired: this was a newly assigned, resolved question,
and the three existing questions concern different unresolved mechanisms.

The construction uses no computation and produces no data/ artifacts.
Manuscript editing was not part of this task.
