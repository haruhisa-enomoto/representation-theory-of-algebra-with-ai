Date: 2026-07-13 04:36 JST
Agent: codex
Type: counterexample

# Exact valuation scope of the corank-four proof, and a finite-field B2-species obstruction

## 0. Outcome

I audited every load-bearing gate of
`2026-07-13-0345-codex-corank4-complete-assembly.md` and its independent
audit against valued Auslander--Reiten species.  There are two rigorous
conclusions.

First, algebraic closedness can be weakened to an exact categorical
hypothesis.

> **Theorem C4-TV.**  Let `A` be a basic representation-finite
> finite-dimensional algebra over an arbitrary field.  Suppose every arrow
> of its Auslander--Reiten quiver has trivial valuation `(1,1)`.  If
> `n=|ind A|`, then
>
> ```text
> [q^(n-4)] R_Q(A;q) = [q^(n-4)] R_S(A;q).
> ```

The existing proof goes through verbatim after replacing “algebraically
closed” by “trivially valued AR quiver.”  Vertex residue division rings need
not equal the ground field: Iyama's radical-layer criterion uses only their
positive dimensions, and every later gate uses the coefficient-one AR middle
terms, finite composition length, and incidence.

Second, neither “finite field” nor “perfect field” is a valid replacement.
Over `k=F_2` there is an actual representation-finite `B_2` species whose
underlying unvalued AR quiver contains a marked hook, but the associated
factor ladder is

```text
W,  2U,  2P-P=P,
```

so it reaches the deleted projective rather than dying.  After adjoining one
semisimple spectator this is a rooted deleted four-set and is a literal
counterexample to the unvalued marked-hook law.  Since `F_2` is finite and
perfect, the first gate of the corank-four assembly genuinely fails under
both proposed field weakenings.

This is **not** a counterexample to corank four or to OP.  It proves that the
present assembly does not extend to nontrivial valuations by forgetting the
weights.  The valued corank-four identity remains open.

## 1. Source conventions for valuations and ladders

For an arrow `X->Y` of valuation `(a,b)`, the first coordinate is the
multiplicity of `X` in a minimal right almost-split middle ending at `Y`, and
the second is the multiplicity of `Y` in a minimal left almost-split middle
starting at `X`.  This is ARS, *Representation Theory of Artin Algebras*,
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 11160--11177 and 11405--11418.  Mesh rotation transposes the valuation,
lines 11420--11468.

Iyama's positive ladder recursion is intrinsically valued:

```text
theta_0 X=X,
theta_1 X=theta X,
theta_n X=(theta theta_(n-1)X-tau theta_(n-2)X)_+.
```

Here `theta X` is the actual direct-sum middle, with multiplicities.  See
Iyama, *tau-Categories I: Ladders*,
`references/derived/text/iyama-tau-categories-i.txt`, lines 1365--1437;
termination is lines 1438--1452.  The factor category by the kept objects is
again a tau-category and retains the restricted AR **species**, not merely
the underlying graph: Iyama, *tau-Categories II*,
`references/derived/text/iyama-tau-categories-ii.txt`, lines 308--348 and
395--498.  Consequently the uniform factor-ladder law was already proved for
all representation-finite Artin algebras; what was valuation-one was its
four-vertex marked-hook simplification.

ARS VII.2 Proposition 2.2 and Corollary 2.3 explain the original field
hypothesis.  In finite type, once every residue division ring

```text
D_X=End_A(X)/rad End_A(X)
```

is the ground field, every valuation is symmetric `(m,m)` and finite type
forces `m=1`.  The exact local text is the same ARS extraction, lines
11761--11792.  Thus `D_X=k` for every indecomposable is a sufficient
field-independent condition for Theorem C4-TV.  It should not be confused
with a bare assumption on `k`, or with merely requiring the simple
`A`-modules to split.

## 2. Gate-by-gate audit

The following table records the exact status, rather than attributing the
whole proof to base change.

| gate | arbitrary valued AR species | trivial valuation `(1,1)` |
|---|---|---|
| factor-Hom identity and Iyama Theorem L | valid; actual `theta` multiplicities retained | valid |
| rooted/corooted Theorem R | valid on the underlying finite translation quiver; valuations do not enter | valid |
| acyclic marked-hook law | **false** after forgetting valuations; Section 3 is an actual finite-field witness | valid, because every displayed `(x-x)_+` is literal |
| cyclic marked-hook exhaustion R1--R11 | checker is coefficient-one; Lemma D and the R11 transport were not proved for asymmetric valuations | valid: every checker ladder and every transported middle multiplicity is one |
| satellite expansion and `K4=W4tot-B4` | not available once the hook law fails | valid; it is then set-theoretic inclusion--exclusion |
| Theorem E0 | the fixed-neighbour orbit identity is underlying translation-quiver combinatorics | valid |
| raw B4 balance | the incidence identity still makes sense, but it no longer counts the overlap correction for valued killed sets | valid; Lemma D/X and active cross-isolation have the required scope |
| ordered E1 grid | its square/flux part is incidence-only, but the matrices were derived from the unvalued hook incidence and therefore do not compute valued kills | valid |
| CBHR no-bypass theorem | valid for every representation-finite Artin algebra | valid |
| absence of sectional cycles | valid for every Artin algebra | valid |
| 2-cycle package | Lemma C and the strict-wall length argument tolerate multiplicities; the periodic proof of Lemma D and R11 are only certified in coefficient-one form | all certified proofs apply |

For the two literature-wide incidence facts: Crawley-Boevey--Happel--Ringel,
*A bypass of an arrow is sectional*, proves the finite-type application for
Artin algebras in
`references/derived/text/crawleyboevey-happel-ringel-bypass-of-an-arrow-is-sectional.txt`,
lines 101--136.  ARS Corollary VII.2.6 excludes sectional cycles for every
Artin algebra in the ARS extraction, lines 11883--11897.

The entries in the last column prove Theorem C4-TV: Theorem L and Theorem R
need no field hypothesis; trivial valuation supplies exactly the
coefficient-one hypothesis of the hook checker, B4, and ordered E1; CBHR,
sectional-cycle exclusion, and all positive-length arguments are already
Artin-algebra statements.  No scalar decomposition of an endomorphism modulo
its radical is used in the corank-four assembly.

## 3. The actual finite-field species boundary

Let

```text
k=F_2,
K=F_4=F_2[omega]/(omega^2+omega+1),
Lambda = [[K,K],[0,k]].
```

A right `Lambda`-module is a triple

```text
(X_K,Y_k,f:X -> Y),
```

where `f` is `k`-linear.  Put `lambda(a+b omega)=b` and define

```text
Q=(0,k),
P=(K,K,id),
U=(K,k,lambda),
W=(K,0).
```

### 3.1 These are all indecomposables

For an arbitrary representation, split a complement of `im f` in `Y`; it
gives copies of `Q`.  For the remaining surjection, let `L=ker f`, a
`k`-subspace of `K^a`.  Split off the largest `K`-subspace contained in
`L`.  In the quotient choose a `k`-basis `v_1,...,v_s` of the remaining
`L`.  These vectors are `K`-linearly independent: in a minimal relation,
write every coefficient as `b_i+c_i omega`; if
`v=sum c_i v_i` is nonzero, both `v` and `omega v` lie in `L`, producing a
forbidden `K`-line, while `v=0` contradicts `k`-linear independence.

Extending the `v_i` to a `K`-basis therefore puts `L` in the normal form

```text
K^r direct-sum k^s direct-sum 0.
```

The corresponding summands are exactly `W`, `U`, and `P`, together with the
previous `Q` summands.  Hence `Lambda` is representation-finite with precisely
these four indecomposables.

### 3.2 The almost-split sequences

There are exact sequences

```text
0 -> Q -> P -> U -> 0,                                  (3.1)
0 -> P -> U^2 -> W -> 0.                                (3.2)
```

For (3.1), the last map is `(id_K,lambda)` and its kernel is `Q`.
Every non-retraction to `U` factors through it: maps from `P` are indexed by
`K`, maps from `Q` by `k`, `End(U)=k`, and there are no nonzero maps
`W->U`.

For (3.2), use the `K`-linear row

```text
g_X=[1,omega]:K^2 -> K
```

and the zero map on the `Y`-parts.  Its kernel is generated over `K` by
`(omega,1)`, and its structure map is

```text
z |-> (lambda(omega z),lambda(z)):K -> k^2,
```

an isomorphism; hence the kernel is `P`.  Since `End(U)=k` and
`{1,omega}` is a `k`-basis of `K`, every map from `U` to `W` factors through
`g`.  Maps from `P` factor through a component via (3.1), the remaining
indecomposables give only zero, and the two components are right-minimal.
Thus (3.1)--(3.2) are almost split.

The AR data are consequently

```text
Q -> P -> U -> W,
tau(U)=Q,       theta(U)=P,
tau(W)=P,       theta(W)=2U.
```

In ARS's convention `U->W` has valuation `(2,1)` and its mesh rotate
`P->U` has valuation `(1,2)`.

### 3.3 A rooted four-set with a false unvalued hook verdict

Set

```text
A=Lambda x k
```

and let `R` be the indecomposable projective of the extra semisimple factor.
In `ind A` delete

```text
D={P,U,W,R},             keep {Q}.
```

The set is rooted: `P->U->W`, and `R` is itself a projective root.  Its
underlying unvalued pattern contains the marked hook

```text
P->U->W,       tau(W)=P,
N^-(U) cap D={P},       N^-(W) cap D={U},       U notin proj A.
```

But the factor species retains

```text
theta_bar(W)=2U,       tau_bar(W)=P,
theta_bar(U)=P,        tau_bar(U)=0,
```

and hence

```text
theta_0(W)=W,
theta_1(W)=2U,
theta_2(W)=(2P-P)_+=P.
```

The ladder reaches the original deleted projective.  The other deleted
objects are also covered (`P,R` at layer zero and `U` through `P` at layer
one).  Equivalently, the kept subcategory is `add(Q)`, plainly closed under
quotients because `Q` is simple projective.  Thus `D` is not killed.

The permanent certificate is

```text
experiments/op-invariance/valued_b2_hook_boundary.py
data/op-invariance/valued_b2_hook_boundary.json
results/op-invariance/valued_b2_hook_boundary.md
```

and is regenerated by

```text
bash tools/uv-run python experiments/op-invariance/valued_b2_hook_boundary.py
```

It checks the `F_4` arithmetic, all Hom-cardinalities between the four
indecomposables, the right-almost-split factorization tables, exactness, and
the displayed ladder.  The adapted-basis argument above is the unbounded
representation-finite certification.

## 4. Why Galois unfolding does not prove arbitrary-field corank four

Since `K/k` is separable,

```text
K tensor_k kbar = kbar x kbar.
```

Thus `Lambda tensor kbar` is the hereditary `A_3` fork obtained by splitting
the `K`-vertex into two Galois-conjugate arms.  The four base-field
indecomposables become four Galois orbits among the six split
indecomposables; some orbits have size two.  A base-field deleted set is
therefore a union of whole Galois orbits, and its cardinality is the number
of orbits, not the number of split vertices.

Accordingly, the base corank-four coefficient is a Galois-stable,
orbit-cardinality refinement of the split closure lattice.  The ordinary
algebraically closed corank-four identity neither restricts to invariant
subsets nor preserves this orbit grading.  The failure above is the local
manifestation: one valued middle `2U` unfolds into two conjugate channels.
Any unfolding proof would need a new equivariant/orbit-weighted identity; a
bare application of algebraically closed OP or base change is invalid.

## 5. The precise next valued problem

For an isolated hook whose edge valuation is `(a,b)`, the first potential
cancellation is

```text
theta_2(w)=(ab-1)x.
```

It dies at that layer exactly for `(a,b)=(1,1)`.  More importantly, merely
retaining only such “thin hooks” is not a complete formal repair.  On a
four-chain with both returns and consecutive right-middle multiplicities
`a,b,c`, after the first nonzero residue the next projective coefficient is

```text
(bc-1)a-c.
```

For the reciprocal pattern `(a,b,c)=(1,2,1)` or `(2,1,2)` this vanishes.
Thus asymmetric valuations permit delayed two-return cancellation even when
neither individual hook is thin.  This is an arithmetic boundary statement,
not an assertion that every such bare pattern is AR-realizable.

The honest valued extension must therefore replace Boolean marked hooks by
short positive-ladder words carrying the alternating valuation pair, and
must prove reversal of their continued-fraction residues.  Theorem R and
the raw decorated-grid mechanisms remain available; the first missing
theorem is a valued four-vertex kill/overlap classification, not another
field-extension argument.

## Proposed ledger changes

None without owner instruction.  If recorded:

1. strengthen algebraically closed corank four to Theorem C4-TV, namely every
   representation-finite algebra over any field with trivially valued AR
   quiver;
2. record the `F_2/F_4` `B_2` species as a certified counterexample to the
   valuation-forgetting marked-hook law, explicitly not to OP;
3. keep corank four over genuinely valued AR species open, with the valued
   four-vertex ladder classification as the exact first gate.
