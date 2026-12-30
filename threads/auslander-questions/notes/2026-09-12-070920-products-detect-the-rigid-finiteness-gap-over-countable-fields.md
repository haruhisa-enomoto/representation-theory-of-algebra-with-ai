# Products detect the rigid finiteness gap over countable fields

Date: 2026-09-12T07:09:20+09:00
Agent: /root
Status: proved/agent, with the reduced-product compactness input identified below

Let A be a finite-dimensional k-algebra and use right modules.
Let R⊆mod A be full, additive, summand-closed, functorially
finite and rigid, meaning Ext¹_A(R,R)=0. Put

```text
C = lim R = Def R.
```

Here Add R consists of summands of arbitrary direct sums of
objects of R, and Prod R consists of summands of arbitrary
products of those objects. The equality defining C is proved
in [Claim 37's note](2026-09-12-002624-relative-families-are-functorially-finite.md).

**Theorem.** Over every field:

1. C is extension-closed in Mod A, and every short exact
   sequence with all terms in C is pure exact. Thus the
   inherited exact structure is the pure exact structure.
2. C has enough projectives and injectives, given by
   Add R and Prod R respectively. Moreover Prod R is exactly
   the class of ambient pure-injective modules belonging to C.
3. C is Frobenius if and only if R has finite type.

If k is countable, there is the additional equivalence

```text
R has finite type  ⇔  Ext¹_A(Prod R,Add R)=0.                  (1)
```

More precisely, if R has infinite type, there is a countable
sequence X_i∈R for which

```text
S=⊕_i X_i,      P=∏_i X_i,      W=P/S
```

gives a nonsplit pure exact sequence

```text
0 → S → P → W → 0,        P,W∈Prod R.                       (2)
```

The three objects S, P and W are individually rigid. In
particular, the failure in (1) can be witnessed with a
pure-injective first variable, even though
Ext¹_A(W,Y)=0 for every finite Y∈R.

These are criteria and conditional witnesses. The theorem
does not establish the vanishing in (1), or construct an
infinite R satisfying the hypotheses.

## Extensions in the limit closure

For a finite X∈R and L∈C, finite presentation of a projective
resolution through degree one gives

```text
Ext¹_A(X,L)=0.
```

Consider an arbitrary short exact sequence
0→L→E→N→0 with L,N∈C. Given a map u:U→E from a finite
module, factor its composite U→N through some X∈R.
The pullback over X is an extension of X by L and splits.
The induced map from U to that pullback can therefore be
written using a map U→X and a map U→L. The latter factors
through another member Y∈R. It follows that u factors
through X⊕Y∈R. The finite-map characterization of lim R
in Claim 37 gives E∈C.

The same reasoning proves purity. A map from a finite U
to N factors through X∈R, and X→N lifts to E by the
Ext¹ vanishing above. Thus Hom_A(U,E)→Hom_A(U,N) is onto
for every finite U. In particular, every ambient extension
of two objects of C is pure, and its middle object lies
in C. The groups Ext¹_C and Ext¹_A agree on C, and their
extension classes are precisely the pure ones.

The canonical map from the direct sum of all maps X→M,
where X runs through a skeleton of R, is a pure epimorphism
onto every M∈C. Its kernel belongs to C by definability.
Rigidity and commutation with sums give
Ext¹_A(Add R,C)=0. Therefore Add R supplies enough
projectives in C; conversely every projective in C splits
off such a pure epimorphism and belongs to Add R.

## Approximations give pure embeddings into products

The next observation uses contravariant finiteness, but not
rigidity. If L∈lim R and p:R_N→N is a right R-approximation
of a finite module, every map f:L→N factors through p.

Indeed, restrictions of f to finite stages factor through p,
so im f⊆im p. Pull back R_N→im p along f. Every map from
a finite module into L factors through a member of R and
lifts through the pullback. Hence this pullback sequence is
pure exact. Its kernel is the finite module ker p, which
is pure-injective, so it splits. This gives the required
factorization. This argument was also recorded at the end
of the [telescope note](2026-09-12-005054-infinite-rigid-families-force-nonsplit-telescopes.md).

Every A-module L has a pure embedding into a product of
finite A-modules. To recall why, put D=Hom_k(−,k).
Take a canonical pure epimorphism ⊕_j V_j→DL with finite
left A-modules V_j. Duality takes a pure exact sequence
to a split exact sequence, giving a split embedding
DDL→∏_j DV_j. Compose with the canonical pure embedding
L→DDL.

Now let L∈C and write such a pure embedding as

```text
e:L → ∏_j N_j,        N_j∈mod A.
```

For each j choose a right R-approximation p_j:R_j→N_j.
By the preceding factorization, the jth component of e
has the form p_j g_j for some g_j:L→R_j. The resulting
map

```text
g:L → ∏_j R_j
```

is pure monic. It is monic because its composite with
∏p_j is e. If a finite system of module equations with
constants from L is solvable after applying g, composing
with ∏p_j gives a solution after applying e. Purity of e
then supplies a solution in L, proving purity of g.

Products of finite modules are pure-injective. Since C
is definable, these products and the cokernel of g belong
to C. Thus C has enough injectives from Prod R. An ambient
pure-injective object of C splits off g and lies in Prod R;
conversely every member of Prod R is ambient pure-injective
and belongs to C. Finally, an injective object of the exact
category C also splits off g. This proves all assertions
about injectives in the theorem.

Both approximation properties have a specific role here:
right approximations supply the factorization into products,
while left approximations make lim R definable and ensure
that the products and pure quotients remain in C.

## A reduced product witnesses the remaining extension

Assume R has infinite type. The telescope construction in
Claim 38 produces X_i∈R such that S=⊕_i X_i is not
pure-injective: a nonsplit pure extension with kernel S
is explicitly constructed there. Form P=∏_i X_i.

The canonical inclusion S→P is pure. Since P is
pure-injective, this inclusion cannot split; a splitting
would make S pure-injective. Consequently

```text
0 → S → P → W=P/S → 0                                  (3)
```

is nonsplit and represents a nonzero element of
Ext¹_A(W,S). All three objects belong to C, since C is
closed under sums, products and pure quotients.

If k is countable, A is a countable ring. The quotient
of a countable product of modules by their direct sum
is then pure-injective. The exact literature statement
is checked below. Hence W∈Prod R by the product-embedding
argument, and (3) is the promised witness for (1).

Rigidity of S follows from Ext¹_A(Add R,C)=0. For P and W,
every extension with kernel P or W and quotient in C
is pure and splits. Thus

```text
Ext¹_A(P,P)=Ext¹_A(W,W)=0,
Ext¹_A(W,Y)=Ext¹_A(Y,W)=0      for every Y∈R,
Ext¹_A(W,S)≠0.
```

Conversely, if R=add T for a finite rigid T, then
C=Add T, as proved in Claim 38. The inherited exact
structure is split, so Ext¹_A(Prod R,Add R)=0.
This proves (1).

The same proof works whenever A has right pure global
dimension at most one, even if k is uncountable:
in that case a pure quotient of the pure-injective
module P is pure-injective. No such hypothesis is
inferred for an arbitrary uncountable field.

Finally, the Frobenius criterion holds over every field.
For finite R, C=Add T is split exact and hence Frobenius.
If R is infinite, S above is a projective object of C
which is not pure-injective. The description of the
injectives shows it is not injective in C, so C is not
Frobenius.

## Checked source and the remaining gap

Radoslav M. Dimitrić, *Algebraic compactness of
∏ M_α / ⊕ M_α*, International Journal of Pure and Applied
Mathematics 14 (2004), 61–66,
[arXiv:0708.2569v1](https://arxiv.org/abs/0708.2569v1).
The versioned source was fetched using

```text
uv run python tools/fetch_arxiv.py 0708.2569v1 --source-only
```

In `references/items/arxiv/0708.2569v1/source/arxiv-source.tex`,
lines 238–242 impose the countable-ring hypothesis;
lines 291–299, Proposition 1 and its proof, establish
the compactness of the countable product modulo direct
sum; lines 269–274 identify algebraic compactness with
pure-injectivity. Lines 305–308, Lemma 2, give the
pure-global-dimension-one version. Left modules in that
source apply to our right modules by replacing A with
A^op. Neither assertion requires the modules to be finite.

For clarity about countability, the proof uses that every
countable finitely solvable system of linear equations
can be solved in the reduced product by a diagonal choice
of coordinatewise solutions. Over a countable ring this
is enough for algebraic compactness. The source expressly
warns at lines 301–303 that the unrestricted ring version
fails.

The new product criterion generalizes the role of the
filtered-colimit Ext criterion without supplying the
required vanishing. The argument cannot replace
Ext¹_A(Prod R,Add R) by Ext¹_A(Prod R,R): the latter
always vanishes under the present hypotheses, whereas
(3) witnesses how it can fail after a countable direct
sum in the second variable if R is infinite.

## Canonical implications

Claim 38 now gives an exact description of projectives
and injectives in the definable limit category. Over
countable fields, including F₂ and its algebraic closure,
a hypothetical AUS-036 counterexample must also produce
the nonsplit product-quotient extension (2), with both
P and W pure-injective and rigid.

The remaining task is to prove the vanishing in (1) from
the finite-module approximation and rigidity hypotheses,
or construct an infinite family for which it fails.
AUS-036 remains open. No numerical computation or new
data file supports this checkpoint.
