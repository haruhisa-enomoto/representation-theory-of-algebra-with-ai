Date: 2026-07-13 13:25 JST
Agent: codex
Type: proof

# Independent prefix layers give exact q-chain factors; rejective chains alone do not

## 0. Outcome

There is a clean finite closure-system theorem behind a rejective “row.”  The
load-bearing hypothesis is not the existence of a cosemisimple rejective
chain.  It is **fiberwise prefix independence**, equivalently semantic
trace-orthogonality of the row from its complement.

Let `R=(r_1,...,r_m)` be an ordered layer.  If every closed-set fiber over
`E-R` consists of exactly

```text
empty, {r_1}, {r_1,r_2}, ..., {r_1,...,r_m},              (0.1)
```

then the rank polynomial has the exact factor

```text
R_L(q)=[m+1]_q R_(L|_(E-R))(q).                           (0.2)
```

The proof is a literal product decomposition of finite closure systems.  It
applies to arbitrary Horn hypergraphs and therefore to the exact Fac/Sub
Horn systems, including direct-sum generation.

I scanned the fixed sixteen-algebra QPA corpus with this semantic condition.
The paired artifacts are

```text
experiments/op-invariance/rejective_prefix_chain_factor.py
data/op-invariance/rejective_prefix_chain_factor.json
results/op-invariance/rejective_prefix_chain_factor.md.   (0.3)
```

Run with

```bash
bash tools/uv-run python \
  experiments/op-invariance/rejective_prefix_chain_factor.py
```

The scan finds no new long factor outside the expected linearly oriented
`A`/Nakayama mechanisms.  Outside those controls, the only multiplier
available on both Q and S is `[2]_q`, already explained by the simple-
projective/simple-injective Boolean factor.  No proper nonempty coordinate
layer is independently prefix-factorized on the same module set for both Q
and S.

Finally, the minimal counterexample to “cosemisimple rejection implies a
chain multiplier” is already `k[x]/(x^2)`.  The one-object rejection of its
projective is two-sided and cosemisimple, but the two fibers have unequal
sizes, and `[2]_q` does not divide the profile in the asserted way.

## 1. The finite closure-system condition

Let `E` be finite and let `L subset 2^E` be a closure system containing the
empty set.  Fix distinct elements

```text
R=(r_1,...,r_m),               B=E-R,                    (1.1)
```

and write

```text
P_j={r_1,...,r_j},             0<=j<=m.                  (1.2)
```

Let

```text
L_B={X cap B : X in L}                                  (1.3)
```

be the projected residual family.  Projection commutes with intersections,
so `L_B` is again a closure system.

> **Definition (independent prefix layer).**  The ordered set `R` is an
> independent prefix layer when the map
>
> ```text
> Phi: L_B x {0,...,m} -> L,
>      (C,j) |-> C union P_j                              (1.4)
> ```
>
> is a bijection.

This is the exact finite condition.  It may be separated into two tests:

```text
(prefix)       X cap R is a prefix P_j for every X in L;

(independence) for every C in L_B, every C union P_j lies in L. (1.5)
```

Equivalently, `(prefix)` says each fiber has at most `m+1` points, while
the cardinality identity

```text
|L|=(m+1)|L_B|                                           (1.6)
```

then forces every fiber to contain every prefix.  This is the exact test
implemented in `(0.3)`.

## 2. Horn and trace-orthogonality form

Let `H` be any Horn implication system on `E`, and let `cl_H` be its semantic
closure operator.  An implication is allowed to have a multi-element
premise; this is essential for Fac closure under quotients of direct sums.

The independent-prefix condition is equivalent to the closure splitting

```text
cl_H(X)
 =cl_B(X cap B) union P_(max{i:r_i in X}),                (2.1)
```

for every `X subset E`, where the maximum of the empty set is zero and
`cl_B` is the residual closure on `B`.  In particular:

```text
no choice inside R changes the closure outside R;
no outside choice changes the eventual prefix except through its
already fixed R coordinates.                              (2.2)
```

I call `(2.1)` **semantic trace-orthogonality**.  A convenient syntactic
presentation consists of

```text
r_j -> r_(j-1)                    (2<=j<=m),
Horn rules entirely inside B,
no essential implication crossing R|B.                   (2.3)
```

But `(2.3)` must be read semantically: a nonminimal Horn dump may contain a
redundant cross-rule without changing the closure system.  The invariant
criterion is `(1.4)` or `(2.1)`, not disconnectedness of one chosen rule
presentation.

For modules, `(2.1)` says exactly that for every outside set `C` and every
prefix `P_j`,

```text
ind Fac(add(C union P_j)) cap B
   =ind Fac(add C) cap B,                                 (2.4)
```

and that the part generated inside `R` is the prescribed prefix.  The dual
joint-kernel statement is the S-side condition.  This is substantially
stronger than saying that the top complements

```text
B union P_m > B union P_(m-1) > ... > B                  (2.5)
```

are one-sided rejective subcategories.

## 3. Proof of the q-chain multiplier

Give every closed set weight `q^|X|`.  By the bijection `(1.4)`,

```text
sum_(X in L) q^|X|
 =sum_(C in L_B) sum_(j=0)^m q^(|C|+j)

 =(1+q+...+q^m) sum_(C in L_B) q^|C|.                   (3.1)
```

This proves `(0.2)`.

For disjoint independent layers `R_1,...,R_s`, iterating the same bijection
gives

```text
R_L(q)=product_i [|R_i|+1]_q R_res(q).                   (3.2)
```

If Q and S have independent layers of the same length `m`—the coordinate
sets need not be identical—then

```text
R_Q=[m+1]_q R_Q^res,          R_S=[m+1]_q R_S^res.        (3.3)
```

Thus residual equality proves OP for the original system.  Conversely, if
the full profiles are already equal, cancellation in `Z[q]` proves equality
of the two residual profiles.  This is a genuine profile reduction, although
it becomes an OP proof only when the residual equality has an independent
argument.

## 4. Minimal failure of rejective-chain reasoning

Let

```text
A=k[x]/(x^2).
```

There are two indecomposables: the simple `S` and the projective-injective
`P=A`.  On both Q and S the exact closed family is

```text
empty,              {S},              {S,P}.             (4.1)
```

Indeed `S` is both a quotient and a submodule of `P`.  The subcategory
`add S` is closed under quotients and submodules, hence is simultaneously
right and left rejective.  The adjacent quotient by `add S` has only the
image of `P`, with division endomorphism ring, so this is a one-object
cosemisimple rejection step.

Nevertheless the proposed singleton row `R={P}` is not independent.  Over
the base state `empty`, only the empty prefix is closed because `{P}` is not
closed.  Over the base state `{S}`, both prefixes occur.  The two fibers have
sizes one and two.  Correspondingly,

```text
R_Q(A;q)=R_S(A;q)=1+q+q^2=[3]_q,                         (4.2)
```

whereas an independent singleton multiplier would give

```text
[2]_q(1+q)=(1+q)^2 != 1+q+q^2.                           (4.3)
```

The whole ordered layer `(S,P)` is of course a prefix chain over the empty
base and gives the correct factor `[3]_q`.  The failure is precisely that
one cosemisimple step cannot be detached from the earlier prefix.

This example is minimal in ground-set size: a one-element closure system has
no lower base state on which fiber constancy can fail.

## 5. Fixed-corpus scan

The exact GF(2) Fac/Sub Horn systems were regenerated for all sixteen cases
in `ladder_law_full_verification_v1.json`.  The search checks

```text
every layer of size at most four,
every nontrivial Horn-dependency component,
every forward and dual composition-factor hammock.       (5.1)
```

Every candidate is accepted only by the semantic family test `(1.4)`; rule
components are used to propose candidates, not to certify them.

The long common multiplier lengths are:

```text
A3_line:       m=1,2,3;
A3_rad2:       m=1,2;
k[x]/(x^4):    m=4, whole ground set;
k[x]/(x^5):    m=5, whole ground set;
nak2c3:        m=3;
A4_line:       m=1,2,3,4.                                (5.2)
```

These are the expected linearly oriented `A` and Nakayama mechanisms.  No
new `m>=2` common factor occurs outside those controls.

The non-A/Nakayama controls

```text
A3_fork, D4_star, crossing, comm_square,
A4_mixed, A5_zigzag, poset_n5_a, poset_n5_b              (5.3)
```

have only the common length `m=1`.  These `[2]_q` factors are the already
proved simple-projective/simple-injective Boolean factors, not a new
rejective-row class theorem.  `lollipop_dual` and `loop_two_exits` do not
even have a common Q/S layer length in this scan.

No proper nonempty coordinate subset is an independent prefix factor for
both Q and S simultaneously.  The only same-coordinate rows are the whole-
ground Nakayama chains `k[x]/(x^4)` and `k[x]/(x^5)`.

The scan also records many top singleton deletions which are closed but not
independent; for example `k[x]/(x^4)` has its expected top rejection but no
proper singleton factor.  This is the four-indec fixed-corpus version of the
minimal example in Section 4.

## 6. The proposed simple-top hammock criterion

For each projective `P_E`, the scan reconstructs the mesh-Hom composition-
factor hammock

```text
H_E={X: Hom(P_E,X) != 0}.                                (6.1)
```

It identifies the simple `E` by its delta column over projectives, then
tests:

```text
all Hom(P_E,X) on H_E have multiplicity one;
every X in H_E has unique simple quotient E;
the quotient-closed subsets contained in H_E form one prefix chain;
H_E is trace-orthogonal to its complement, i.e. (1.4).    (6.2)
```

The first three clauses are the proposed multiplicity-one simple-top chain
criterion; the last is the independent-row condition which makes the
multiplier follow.

The criterion fires exactly on the following fixed-corpus rows:

```text
A3_line:   Q and S, hammock size 3;
A3_rad2:   Q and S, hammock size 2;
A4_line:   Q and S, hammock size 4.                       (6.3)
```

Every row in `(6.3)` is trace-orthogonal and gives the corresponding long
factor.  Thus the proposed criterion cleanly detects the linearly oriented
`A_n` row and its radical-square-zero Nakayama control.  It produces no new
non-A/Nakayama row in the fixed corpus.  It also does not capture the cyclic
Nakayama whole-ground chains, whose composition multiplicities violate the
multiplicity-one premise; those remain governed by the ordinary cutoff-chain
argument.

The scan found no counterexample to

```text
multiplicity-one simple-top internal chain
   => trace-orthogonal independent row,                   (6.4)
```

but does not prove `(6.4)`: the first three conditions control only the
internal quotient order, while an outside direct sum could still generate a
row object or a row prefix could generate an outside object.  Any theorem
from `(6.2)` must either assume `(2.4)` or derive it from an additional
module-theoretic Hom/trace vanishing statement.

## 7. Verdict

The q-chain multiplier is now exact at the closure-hypergraph level.  Its
new content is the separation between

```text
rejective/cosemisimple prefix at the top:     not enough;
fiberwise trace-orthogonal prefix row:        exact [m+1]_q factor. (7.1)
```

The fixed corpus yields no new class beyond the known A/Nakayama rows and
the already proved Boolean wall factor.  The result is still useful as a
sharp test for future Iyama rejection arguments: a proposed row reduction
must establish fiber constancy `(1.5)`, not merely exhibit a total rejective
chain.

## Proposed ledger changes

None without owner instruction.  The independent-prefix multiplier is
`proved/agent`; the corpus statements have the exact fixed scope in `(5.1)`;
general OP remains open.
