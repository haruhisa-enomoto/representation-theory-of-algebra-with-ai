# Tilting completions and the Frobenius reduction

Date: 2026-10-08T22:00:48+09:00
Agent: /root

The owner authorized the next attack on the missing counting-to-dimension
implication. The result below weakens the hypothesis needed for the entire
tilting-completion branch from counting to the common Frobenius assertion.
It does not supply completions in general, or prove the full implication.
All deductions have status proved/agent, without independent audit or
owner check. No novelty claim is made.

## Conventions

Fix a field k and use finite left modules over finite-dimensional
k-algebras. Perpendiculars use every positive Ext degree. Exact structures
on module subcategories are inherited; subcategories are full, additive
and summand-closed. A classical tilting completion of T means a classical
tilting module S with add T contained in add S. It is not required to be
a Bongartz completion with the same right perpendicular.

The following assertions are quantified universally over this fixed field:

- C: resolving projective–injective counting.
- D: every good Wakamatsu module of finite projective dimension is tilting,
  equivalently dualizing exact-category dimension symmetry.
- F: a dualizing exact category with finite exact projective generator and
  injective cogenerator is Frobenius whenever its projective and injective
  classes are comparable.
- K: every good Wakamatsu module of finite projective dimension admits a
  finite-dimensional classical tilting completion.

F is already equivalent to every good Wakamatsu projective module being a
generator, and C and D each imply F. K is the existing completion question,
not a newly allocated independent campaign.

## Finite-pd objects are determined by the injective cogenerator

**Lemma.** Let C be any resolving subcategory of mod A with exact injective
cogenerator T. Then

```text
C intersect P^{<infinity}(A) = ^perp T intersect P^{<infinity}(A).       (1)
```

Neither approximation finiteness of C nor finite pd_A T is required.

**Proof.** Resolvingness and injectivity of T give C contained in ^perp T.
For the opposite inclusion, induct on n=pd_A X for X in ^perp T. The
case n=0 is immediate. For n>0 choose

```text
0 -> L -> Q -> X -> 0
```

with Q projective. Then L is again in ^perp T and has smaller projective
dimension, so L belongs to C by induction. Choose a C-conflation
0 -> L -> T_L -> L' -> 0 with T_L in add T. Its pushout along L -> Q
gives exact sequences

```text
0 -> Q   -> Y -> L' -> 0,
0 -> T_L -> Y -> X  -> 0.
```

The first places Y in C. The second splits because Ext_A^1(X,T_L)=0,
so X is a summand of Y and belongs to C. QED.

Thus the independence of the chosen complete cotorsion pair in the previous
note does not require tilting: the finite-pd part is always determined by
the core. The earlier tilting-only statement remains correct but is weaker.
For the maximal Wakamatsu category this formula is already recorded in
Chen–Hu, Lemma `prop:3.3`(1); the pushout proves it for every resolving
realization with that exact injective cogenerator.

## Restriction along a classical tilting module

**Proposition.** Let (C,V) be a complete hereditary cotorsion pair in mod A
with core add T. Let S be a classical tilting A-module satisfying
Ext_A^{>0}(S,T)=0. Put

```text
H = C intersect S^perp.
```

Then H is a dualizing exact category with projective generator S and
injective cogenerator T. Consequently, for B=End_A(S)^op, the module

```text
U = Hom_A(S,T)
```

is good Wakamatsu tilting over B.

**Proof.** Since S has finite projective dimension and belongs to ^perp T,
(1) implies S belongs to C. Since S is tilting, S belongs to S^perp, so
S lies in H. Also T lies in H by hypothesis. The intersection H is
extension-closed and summand-closed.

Classical tilting theory gives an exact projective generator S for
S^perp. For X in H choose

```text
0 -> X' -> S_X -> X -> 0,
```

with S_X in add S and X' in S^perp. Since S_X and X belong to C,
resolvingness puts X' in C. Thus S is a projective generator in H;
its projectivity is also immediate from the definition of S^perp.

For injectives, take a C-conflation

```text
0 -> X -> T_X -> X'' -> 0.
```

Both X and T_X belong to S^perp. Its coresolving property gives X''
in S^perp, hence in H. Relative injectivity of T restricts from C to H.
Thus T is an injective cogenerator of H.

It remains to establish the finiteness condition; arbitrary intersections
of approximation-finite subcategories are not assumed approximation-finite.
Classical tilting theory makes S^perp covariantly finite and coresolving,
so the dual Krause–Solberg theorem makes it functorially finite in mod A.
For Y in S^perp take the special C-approximation from completeness,

```text
0 -> V_Y -> C_Y -> Y -> 0.
```

Since S belongs to C and V_Y belongs to V, hereditary orthogonality gives
V_Y in S^perp. Hence C_Y also belongs to S^perp and therefore to H.
The map C_Y -> Y is a right H-approximation: it is already a right
C-approximation. Compose these maps with right S^perp-approximations
of arbitrary A-modules. This proves that H is contravariantly finite
in mod A.

Approximating ambient kernels supplies weak kernels in H. H has the
finite exact projective generator S and enough injectives just proved,
so the intrinsic criterion resolving-pic:8 makes H dualizing. This last
step avoids any unwarranted use of the resolving Krause–Solberg theorem
on H itself, which need not be resolving in mod A.

Finally the exact Morita embedding Hom_A(S,-) identifies H with a
contravariantly finite resolving subcategory of mod B. Its injective
cogenerator is U, so resolving-pic:3 implies U is good. QED.

The proposition changes the ambient algebra from A to B. It proves
preservation of goodness in this specific classical tilting construction;
it is not an assertion about arbitrary derived equivalences or arbitrary
intersections of subcategories.

## Completion reduces to the projective case

**Theorem.** F implies that every good Wakamatsu module admitting a
classical tilting completion is tilting.

**Proof.** Let T be good over A and S a classical tilting completion.
Choose a complete hereditary cotorsion pair (C,V) with core add T.
Self-orthogonality of S gives Ext_A^{>0}(S,T)=0. Apply the proposition.
In H the projectives are add S and the injectives are add T. The
completion condition gives

```text
Inj(H) = add T  subseteq  add S = Proj(H).
```

F makes H Frobenius, so add T=add S and T is tilting. Equivalently,
U=Hom_A(S,T) is a good projective B-module; the projective module form
of F makes it a generator. Fully faithfulness on add S again yields
add T=add S. QED.

For a fixed input T,S only the good-projective assertion for
B=End_A(S)^op is needed. Resolving PIC for the original A still suffices
by the earlier direct rank proof, but is not what the new proof uses.

This gives a useful counterexample transfer with no conjectural assumption:
if a good Wakamatsu T is a proper summand, up to additive closure, of a
classical tilting S, then Hom_A(S,T) is a good projective nongenerator
over B. Thus a failure in the completable case produces a failure of F
already in projective dimension zero over a different algebra.

## Equivalent formulations and the revised map

**Corollary.** Universally over the fixed field, the following are equivalent:

1. F.
2. Every good Wakamatsu module admitting a classical tilting completion
   is tilting.
3. Every good Wakamatsu module of projective dimension at most one is tilting.
4. For every dualizing exact category E with exact generators P,I,
   pd_E I≤1 if and only if id_E P≤1.

We have proved (1) implies (2). Bongartz completion gives (2) implies (3).
For (3) implies (1), apply (3) to projective good modules. A projective
classical tilting module is a generator, and this is the existing module
form of F. Transport to exact categories proves (3) implies (4), with
the length-one bound from classical tilting; applying the assertion to
E^op gives both directions. Conversely (4) applies when pd_E I=0.
Its finite I-coresolution of P has projective terms and hence splits
backwards, proving F for Inj(E) contained in Proj(E). Use E^op for
the other inclusion.

Furthermore,

```text
D  iff  F and K.                                                  (2)
```

D implies F by the earlier argument, and K trivially because T itself
is then a completion. Conversely K supplies a completion and the theorem
applies F. This strengthens the previous factorization through counting
for finite-pd good modules: full numerical equality is unnecessary in
the completable branch.

Under F, D is also equivalent to either of the assertions that every
finite-pd good T has T^perp with a finite cover, or that all these
perpendiculars are covariantly finite. The classical completion criterion
gives a tilting completion from either assumption; conversely D makes T
tilting and supplies both properties. This does not identify arbitrary
tilting completions with Bongartz completions without F.

## The remaining obstruction

The new reduction does not prove C implies D. Under C, F is available,
and the remaining assertion in (2) is K: existence of tilting completions
for all finite-pd good modules. The construction cannot be applied with
a completion S before such an S is supplied.

In particular, assuming F already suffices to force any counterexample to
D to have projective dimension at least two, no classical tilting
completion, and T^perp with neither a finite cover nor covariant finiteness.
By (1), its finite-pd subcategory is canonically
^perp T intersect P^{<infinity}(A), independently of the complete pair
used to realize goodness. Changing to another pair with the same core
cannot repair the failure of approximation finiteness of this subcategory.

The finite-pd cosyzygy obstruction from resolving-pic:12 remains in force.
No construction here proves finite generation or weak kernels for that
subcategory in the noncompletable case.

## Literature and provenance

- The tilting inputs are classical Auslander–Reiten approximation theory
  and Bongartz completion. The exact generator and approximation assertions
  are recalled in Haruhisa Enomoto, *Maximal self-orthogonal modules and a
  new generalization of tilting modules*, arXiv:2301.13498v2,
  https://arxiv.org/abs/2301.13498v2. Local source
  `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
  lines 514–543 (tilting, exact projective generation and covariant
  finiteness), 582–592 (compatibility and pd≤1 completion), and 626–639
  (finite-cover and covariant-finiteness criteria). The paper uses right
  modules; the statements here are their left-module versions.
- Hongxing Chen and Jiangsheng Hu, *Resolving dualities and applications
  to homological invariants*, arXiv:2209.11627v1,
  https://arxiv.org/abs/2209.11627v1, local source
  `references/items/arxiv/2209.11627v1/source/arxiv-source.tex`,
  lines 467–494, Lemma `prop:3.3`(1), proves the analogous finite-pd
  identity for the maximal Wakamatsu category. The first lemma above
  proves the version for an arbitrary resolving category with cogenerator T.
- The good/core dictionary, exact Morita embedding, weak-kernel criterion,
  and Frobenius module equivalence are resolving-pic:3, 8 and 10, with
  their original provenance preserved. The intersection argument above
  is supplied in full; no exact literature match or priority claim is made.

## Canonical implications

Strengthen the completion bridge with F in place of universal counting,
record D iff F and K, and record the finite-pd independence lemma and
tilting restriction as reusable mechanisms. Keep both central conjectures
and the missing completion assertion open. No manuscript or data/ output
was produced.
