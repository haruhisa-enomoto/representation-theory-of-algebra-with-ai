# A finite decision procedure for uniserial extensions

Date: 2026-09-05T23:08:06+09:00
Agent: codex
Status: proved/agent

## Statement and scope

Let `Lambda` be an Artin algebra over a commutative Artin ring `R`, and put
`J=rad Lambda`. All modules in the theorem are finitely generated left
`Lambda`-modules. A module is uniserial when its submodules are totally ordered
by inclusion. The length `ell` below is composition length over `Lambda`,
not length over `R` or vector-space dimension.

Given nonzero uniserial modules `U,V`, put `c=ell(V)`. Choose a finite
projective presentation

```text
0 -> K --i--> P --p--> V -> 0.
```

Here `K=ker p`; only `P` is required to be projective. A finite free
presentation is sufficient. Since `J^c V=0`, the actual submodule `J^c P`
lies in `K`. Let `q:U->U/JU` be the top projection. Define the `R`-linear map

```text
rho: Hom_Lambda(K,U) -> Hom_Lambda(J^c P,U/JU),
rho(f) = q o f|_(J^c P).
```

**Theorem.** There exists an exact sequence

```text
0 -> U -> E -> V -> 0
```

with `E` uniserial if and only if `rho` is nonzero. More precisely, the
pushout extension associated to a map `f:K->U` has uniserial middle term if
and only if `rho(f)!=0`. Whenever this holds, `f` is surjective and the
middle term can be constructed as `P/ker f`, viewing `ker f` inside `P`.

This gives a finite module-theoretic decision procedure in the full Artin
scope of ARS Problem 3. For a finite-dimensional algebra over a field it is
an explicit linear-algebra algorithm: compute a basis of `Hom(K,U)` and test
the restrictions of its basis elements. It uses no algebraic closure,
splitting, characteristic, representation-type, or projective-dimension
assumption. As with ordinary module algorithms, an executable implementation
presupposes exact arithmetic and effective presentations of the coefficient
ring. No assertion of computability for an unencoded arbitrary ring is needed.

## The radical criterion

First recall two finite-length facts, with their proofs.

If `W` is a nonzero uniserial module, `W/JW` is simple: it is both semisimple
and uniserial. Repeating this for each radical gives a composition series

```text
W > JW > ... > J^(ell(W)-1)W > 0.
```

All submodules of `W` occur in this chain, since each length occurs once in
a totally ordered finite-length submodule lattice. In particular, a submodule
of colength `c` is exactly `J^c W`.

Conversely, a finite-length module whose nonzero radical layers are simple is
uniserial. Given a nonzero submodule `N` of such a module `W`, choose `a` with
`N subset J^a W` but `N` not contained in `J^(a+1)W`. Simplicity of the
layer gives `N+J^(a+1)W=J^a W`. Nakayama's lemma applied to `J^a W/N` gives
`N=J^a W`. Thus all its submodules are radical powers.

Now consider an extension `0->U->E->V->0`, identifying `U` with its image.
Since `J^cV=0`, always `J^cE subset U`. We claim

```text
E is uniserial  <=>  J^c E=U.                         (1)
```

The forward implication follows from the colength assertion above. For the
reverse implication, `U=J^cE subset J^aE` for every `0<=a<=c`, and the
quotient map identifies

```text
J^a E/U = J^a V,               0<=a<=c.
```

Consequently the first `c` radical layers of `E` are the simple radical
layers of `V`. Its remaining layers are those of `U`, since
`J^(c+b)E=J^bU` for `b>=0`. Every nonzero radical layer is therefore simple,
which proves (1).

## Proof of the restriction test

For `f:K->U`, form the pushout explicitly:

```text
E_f = (U direct_sum P) / {(f(k),-i(k)): k in K}.
```

The map `U->E_f`, `u |-> [(u,0)]`, is injective because `i` is injective.
The rule `[(u,z)] |-> p(z)` gives a surjection to `V` with kernel `U`.
Hence `E_f` is an extension with the required end terms for every `f`.

Radical multiplication commutes with this quotient. For `z in J^cP subset K`
the pushout relation says `[(0,z)]=[(f(z),0)]`. Therefore, inside the
embedded copy of `U`,

```text
J^c E_f = J^c U + f(J^c P).                           (2)
```

Since `c>=1`, `J^cU subset JU`. If `rho(f)=0`, both terms on the right of
(2) lie in `JU`, so `J^cE_f != U`. Equation (1) says that `E_f` is not
uniserial.

If `rho(f)!=0`, the submodule `f(J^cP)` of `U` is not contained in `JU`.
As `U/JU` is simple, `f(J^cP)+JU=U`; Nakayama's lemma gives
`f(J^cP)=U`. Equation (2) now gives `J^cE_f=U`, and (1) proves uniseriality.
It also follows that `f(K)=U`. The induced map `P->E_f` is consequently
surjective, with kernel `i(ker f)`, proving the claimed construction.

Finally, every extension with end terms `U,V` is obtained in this way.
Projectivity lifts `p:P->V` to a map `t:P->E`. Its restriction to `K` has
image in `U` and defines `f:K->U`. The map

```text
U direct_sum P -> E,        (u,z) |-> u+t(z)
```

is surjective, and its kernel consists exactly of the pushout relations
above. This proves both directions of the theorem, without a minimality
assumption on `p`.

## A finite procedure and a witness

The map `rho` is between finite-length `R`-modules. In particular
`Hom_Lambda(K,U)` is finitely generated over `R`. Choose generators
`f_1,...,f_m`. Then

```text
rho != 0  <=>  rho(f_j) != 0 for some j.
```

Thus no search through all extension classes or all prospective middle terms
remains. A successful generator constructs a middle term; if every
restriction vanishes, the finite generator calculation is a negative
certificate.

Over the Artin ground ring, `Hom_Lambda(K,U)` can be presented as the kernel
of the finite collection of `R`-linear commutation constraints inside
`Hom_R(K,U)`, using finite `R`-module presentations. Thus the generating set
is obtained from ordinary finite module calculations on the inputs, rather
than from a classification of extensions.

If either given end module is zero, the answer is positive with the other
module as middle term. For nonzero ends, apply the test above.

For explicit finite-dimensional algebras over a field `k`, carry out the
following operations over `k`:

1. Compute `J`, the radical chain of `V`, and `c=Loewy(V)=ell(V)`.
2. Take a finite free surjection `P->V`, or a smaller projective cover, and
   compute its kernel `K` and the inclusion `J^cP->K`.
3. Compute `U/JU` and its projection `q`.
4. Solve the homogeneous linear equations for module homomorphisms `K->U`.
   In column-vector conventions these are
   `F A_K(a)=A_U(a) F` for algebra generators `a`, or for a vector-space
   basis of the algebra. Let `F_1,...,F_m` be a basis of solutions.
5. If `T` is the matrix of `J^cP->K` and `Q` that of `q`, test the matrices
   `Q F_j T`. All are zero exactly when the answer is negative.
6. For any nonzero `Q F_j T`, construct `P/ker f_j`. Its copy of `U` is
   induced by the isomorphism `K/ker f_j -> U` given by `f_j`; the quotient
   is the original `V`.

These are finite kernel, quotient, radical, and linear-equation calculations
on the given algebra and modules. Once the radical is supplied or computed,
no nonlinear equations or enumeration of field elements is required.
The procedure therefore applies just as well over infinite fields as over
finite ones. The computation below enumerates maps only to verify the test;
enumeration is not part of the decision algorithm.

## Extension classes

Changing a representative by a map extending to `P` does not change `rho`:
for `h:P->U`,

```text
h(J^c P) subset J^c U subset JU.
```

Thus `rho` descends to a map on
`Ext^1_Lambda(V,U)=Hom(K,U)/im Hom(P,U)`. Its kernel is exactly the set of
extension classes whose middle term is not uniserial. In particular, over a
field the uniserial extension classes are the complement of a linear
subspace of `Ext^1(V,U)`. The map's displayed target uses the selected
presentation; its kernel describes the intrinsic property of the extension.

This also explains why nonzero `Ext^1(V,U)` alone cannot decide the problem:
the induced restriction map can be zero on all of `Ext^1(V,U)`.

## Checks of the proof and construction

Over `Lambda=k[x]/(x^4)`, take `U=V=k[x]/(x^2)`. Then `P=Lambda`,
`K=J^2P=(x^2)`, and a map is determined by
`f(x^2)=a+b x` in `U`. The criterion says exactly `a!=0`. When `a=0,b!=0`,
the extension is nonsplit but its middle term is not uniserial; when `a!=0`,
the middle term is `Lambda`.

Over `k[x]/(x^3)` with the same end terms, every map `(x^2)->U` lands in
`soc U=JU`. The restriction is zero. Nonsplit extensions exist, but no
middle term of length four is uniserial over this Loewy-length-three algebra.

For right modules over the path algebra of `1->2,1->3`, take `U=S_3` and
`V` supported on `1->2`. Its projective-cover kernel is `S_3`, and the
nonzero map to `U` gives the indecomposable projective with radical
`S_2 direct_sum S_3`. Here `c=2` and `PJ^2=0`, so the test correctly rejects
even this indecomposable nonsplit extension. On the oriented line
`1->2->3`, the same end terms instead admit the uniserial projective as
middle term, and the restriction is nonzero. Right modules here are left
modules over the opposite algebra, so these examples check the theorem's
side transport as well.

The [QPA check](../../../results/auslander-reiten-smalo-book-problems/uniserial-extension-criterion.md)
exhausts 146 maps for 86 ordered pairs over `F_2` in these four algebras.
It compares the restriction test with the actual radical layers of each
pushout and also checks `P/ker f` for successful maps. This is finite
verification of the implementation, not a substitute for the Artin-algebra
proof. The proof was checked by the authoring agent in both directions; no
independent-agent or owner audit is asserted.

## Source match and selection audit

The exact target is Auslander--Reiten--Smalø, *Representation Theory of Artin
Algebras*, Cambridge Studies in Advanced Mathematics 36 (1995), printed
p. 411, Problem (3); local coordinate `P3`. The archived scan's PDF page 421
was visually checked for this proof. Its request is a method deciding
existence for the given uniserial end modules; it does not require a
classification of all middle terms.

D'Este--Kaynarca--Keskin Tütüncü, *Extensions of uniserial modules*,
Rend. Sem. Mat. Univ. Padova 144 (2020), 73–86,
[doi:10.4171/rsmup/57](https://www.numdam.org/articles/10.4171/rsmup/57/),
restates this problem on p. 73 and reports its openness in the acknowledgment
on p. 86. Both pages were visually checked. Its results concern the structure
of extensions with uniserial ends and do not provide the decision procedure
proved here. The reusable local text is
`references/derived/text/deste-kaynarca-keskin-extensions-uniserial-2020.txt`.

The internal catalog and settled-conjecture registry check found no previous
P3 resolution. Current searches on 2026-09-05 used the exact title and
variants of `uniserial extension deciding`, `uniserial Problem 3 solution`,
`uniserial extensions linear subspace`, and `uniserial restriction map`.
The first `tools/reference_citations.py doi:10.4171/rsmup/57 --json` run
successfully resolved and fully paginated both Semantic Scholar and OpenAlex;
both returned zero citations. This records provider coverage, not a proof
that the paper has no citations or that the result is unpublished.
A later attempt to save a repeat query encountered HTTP 429 at Semantic
Scholar, while OpenAlex again completed with zero citations. The repeat is
incomplete; the earlier successful same-session query is the recorded audit.

The neighboring Campanini--Facchini source arXiv:2504.12873v1 was fetched
and checked: its introduction, TeX lines 74–92, and principal theorem,
lines 173–197, concern endomorphism rings of extension sequences and their
direct sums, not the present decision problem. Despite its 2025 arXiv upload,
the 2020 paper already cites its published 2018 version (p. 86, reference
[5]); the upload date must not be mistaken for the research date.

The theorem above was obtained in this campaign. No claim of publication
novelty follows from the bounded literature audit.

## Canonical implications

- ARS `P3` has a finite decision procedure at `proved/agent` in its
  Artin-algebra module-theoretic scope, including a concrete linear-algebra
  algorithm over fields and a construction of a middle term on every
  positive instance.
- No restriction to a nearly trivial field case is used.
- The target is a book problem, so its closure belongs to this catalog rather
  than the formal-paper-conjecture-only settled registry.
