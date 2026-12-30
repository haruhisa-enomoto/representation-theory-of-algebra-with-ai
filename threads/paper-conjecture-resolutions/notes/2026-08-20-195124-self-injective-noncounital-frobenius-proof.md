# Self-injective algebras are non-counital Frobenius

Date: 2026-08-20T19:51:24+09:00
Agent: Codex (GPT-5)

## Target and literature status

Hernandez--Walton--Yadav, *On non-counital Frobenius algebras*,
arXiv:2204.14182v3, Conjecture 1.8 (`main-conj`, source TeX lines
269--271), conjectures that every self-injective algebra is non-counital
Frobenius.  More explicitly, every member `A` of such a class should admit a
nonzero coassociative `A`-bimodule map

```text
Delta:A -> A tensor A,
```

and `Delta` can be chosen counital precisely when `A` is Frobenius.  The
paper's standing scope is finite-dimensional unital associative algebras over
a characteristic-zero field (lines 194--195).

The exact versioned source is present in the local source catalog.  The
initial targeted searches missed Alexandru Chirvasitu, *Coassociative
structures on self-injective algebras*, arXiv:2509.21435v1, whose Theorem 1.1
already proves the stronger injective-map statement.  The correction and
exact locators are recorded in
[`2026-08-20-211723-chirvasitu-settles-noncounital-frobenius.md`](2026-08-20-211723-chirvasitu-settles-noncounital-frobenius.md).
The argument below is an independent proof, not a new campaign resolution.

## Proof

Let `A` be a finite-dimensional self-injective algebra over `k`, and put

```text
R = A^e = A tensor_k A^op.
```

We first show that `R` is self-injective.  Let `B` be the basic algebra Morita
equivalent to `A`.  Self-injectivity is Morita invariant, so `B` is basic and
self-injective.  The Skowronski--Yamagata theorem quoted in the source paper
(lines 223--225), applied with every projective multiplicity equal to one,
says that `B` is Frobenius.  Consequently

```text
B^e = B tensor_k B^op
```

is Frobenius: tensor the Frobenius isomorphisms for `B` and `B^op` (with the
tensor factors interchanged in the dual).  Hence `B^e` is self-injective.
Morita equivalence of `A` and `B` induces Morita equivalence of their
enveloping algebras, so `R=A^e` is self-injective as claimed.

For a finite-dimensional self-injective algebra, the regular left module is
an injective cogenerator.  Regard `A` as a nonzero finite-length left
`R`-module by

```text
(a tensor b^op) x = axb.
```

Choose a simple submodule `S` of `A`.  Since the regular module `R` is a
cogenerator, there is an embedding `S -> R`.  Since `R` is injective, this
embedding extends across `S -> A` to an `R`-linear map

```text
f:A -> R.
```

The restriction of `f` to `S` is the chosen embedding, so `f` is nonzero.

There is an isomorphism of left `R`-modules

```text
R -> A tensor_k A,
a tensor b^op |-> a tensor b,
```

where the right-hand side has the outer bimodule action.  Indeed, left
multiplication by `x tensor y^op` becomes

```text
(x tensor y^op)(a tensor b) = xa tensor by.
```

Thus `f` gives a nonzero `A`-bimodule map

```text
Delta:A -> A tensor A.
```

Write `Delta(1)=sum_i a_i tensor b_i`.  Right and left `A`-linearity give,
for every `x in A`,

```text
Delta(x) = sum_i a_i tensor b_i x
         = sum_i x a_i tensor b_i.
```

This is exactly the Casimir relation in the source paper's Lemma
`lem:coassoc` (lines 651--680).  That lemma proves that `Delta` is
coassociative; hence `A` is non-counital Frobenius.

It remains to check the last clause of the conjecture.  If `A` is Frobenius,
choose its usual counital Frobenius comultiplication instead.  Conversely, if
one of these bimodule comultiplications is counital, Definition-Theorem 1.1
of the source paper (lines 197--208) says precisely that `A` is Frobenius.
Therefore a qualifying `Delta` can be chosen counital exactly for the
Frobenius members of the class.

## Scope and guards

The proof establishes the full conjecture, not merely one of the NSY or weak
Hopf subclasses treated in the source.  It uses no characteristic-zero step;
once the standard finite-dimensional Morita and Frobenius facts are invoked,
the same argument works over an arbitrary field.  The canonical claim is
nevertheless stated first at the paper's exact characteristic-zero scope.

The extension `A -> A^e` need not be canonical or explicit.  The conjecture
asks for existence, so injective extension is sufficient.  For a Frobenius
algebra the extension-produced comultiplication need not itself be counital;
the final clause is obtained by choosing the standard counital Frobenius
comultiplication in that case.

## Canonical implications

- Hernandez--Walton--Yadav Conjecture 1.8 is `proved/literature` at full
  scope and independently reproved/agent here.
- The conjecture is settled and excluded from future target selection.
- Because the literature settlement predates this proof, Claim 35 does not
  satisfy the full-resolution campaign return condition.
