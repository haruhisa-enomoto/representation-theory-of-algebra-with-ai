Date: 2026-07-12 14:25 JST
Agent: codex
Type: proof

# Hom-forward orders are one commutation class of reduced root words

## Outcome

Let `H=kQ` be hereditary over an algebraically closed field, let `T` be a
basic tilting `H`-module, and put

```text
B=End_H(T).
```

Assume that `B` is representation finite.  Retain the AIRT word and root
isometry from
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md`:

```text
Omega=a b,
phi:K_0(B) -> root lattice of Q,
M_1,...,M_N=Y(U_r),...,Y(U_1),X(F_1),...,X(F_s).             (0.1)
```

The new conclusions are:

1. the literal order in (0.1) is Hom-forward;
2. **every** Hom-forward total order of `ind B` is the inversion-root order
   of a reduced expression for the same Weyl-group element, using the fixed
   isometry `phi`;
3. all those expressions are related to `Omega` only by commuting adjacent
   simple reflections;
4. their first occurrences label exactly the indecomposable projectives;
5. in every such order `M'_1,...,M'_N`,

   ```text
   Hom_B(M'_j,M'_i)=0                     for i<j,
   Ext^q_B(M'_i,M'_j)=0                   for i<j and q=1,2. (0.2)
   ```

Thus the root-word obligation `(R)` from
`2026-07-12-1335-codex-directed-supersolvable-antimatroid.md` is now proved
for every representation-finite tilted algebra, hence for every
representation-finite incidence algebra by the structural theorem.  The
remaining obstruction is not convexity or choice of Hom order.  It is the
trace/sorting circuit comparison in Section 6 below.

There is also a new fixed tilted-`A6` statewise certificate.  Its 7,980
Hom-forward orders are connected by the predicted commutations and lie in one
commutation class; its sorting antimatroid is exactly its quotient-deletion
antimatroid on all 3,120 states.

## 1. The AIRT splice is Hom-forward

AIRT's `c`-sortable layers satisfy

```text
Hom_H(F_j,F_k)=0 for j>k.                                   (1.1)
```

This is Corollary `propertiesofL` in
`references/items/arxiv/1002.4131/source/csortable5.tex:846-861`.
The dual co-`c`-sortable construction gives

```text
Hom_H(U_j,U_k)=0 for j<k;                                   (1.2)
```

see the dual construction and theorem at the same source, lines
`1046-1130`.  The Brenner--Butler functors are fully faithful on their two
sectors, so (1.1) kills maps from later to earlier inside

```text
X(F_1),...,X(F_s),
```

and (1.2) does the same inside

```text
Y(U_r),...,Y(U_1).
```

Finally `(X_B,Y_B)` is the splitting torsion pair in `mod B`, hence

```text
Hom_B(X_B,Y_B)=0.                                           (1.3)
```

These are precisely the backward cross-wall maps in (0.1).  Therefore

```text
Hom_B(M_j,M_i)=0 whenever j>i.                              (1.4)
```

In particular, reachability by chains of nonzero nonisomorphisms is a
partial order on `ind B`, and (0.1) is one of its linear extensions.

## 2. Ext forces reverse reachability

Write `N prec M` when there is a chain of nonzero nonisomorphisms from `N`
to `M`.

### Lemma 2.1

For indecomposable `B`-modules `M,N`,

```text
Ext^1_B(M,N) != 0  =>  N prec M.                            (2.1)
```

### Proof

The assertion is empty when `M` is projective.  Otherwise the
Auslander--Reiten formula gives a nonzero stable map

```text
N -> tau M.
```

The almost-split sequence ending at `M` supplies a path

```text
tau M -> ... -> M.
```

Concatenating and suppressing an isomorphism if one occurs gives (2.1).
QED

### Lemma 2.2

For indecomposable `B`-modules `M,N`,

```text
Ext^2_B(M,N) != 0  =>  N prec M.                            (2.2)
```

### Proof

Take a projective cover with kernel `Omega M`:

```text
0 -> Omega M -> P -> M -> 0.
```

Dimension shift gives

```text
Ext^2_B(M,N) = Ext^1_B(Omega M,N).
```

Hence some indecomposable summand `K` of `Omega M` has
`Ext^1_B(K,N)!=0`, and Lemma 2.1 gives `N prec K`.  A nonzero component of
`K -> P`, followed by the corresponding nonzero projective-cover component
`P_i -> M`, gives a path `K -> P_i -> M`; any isomorphism may again be
suppressed.  Thus `N prec M`.  QED

Since a tilted algebra has global dimension at most two, these lemmas imply
the second line of (0.2) in every linear extension of `prec`.

## 3. Incomparable modules have orthogonal roots

Let `M,N` be incomparable for `prec`.  Then Hom vanishes both ways.  Lemmas
2.1 and 2.2 show that `Ext^1` and `Ext^2` also vanish both ways.  Therefore
the symmetrized Euler pairing is zero:

```text
<[M],[N]>_B + <[N],[M]>_B = 0.                              (3.1)
```

The derived equivalence used in (0.1) preserves the Euler form, and the
Weyl-group factor in `phi` preserves its symmetrization.  Consequently

```text
(phi[M],phi[N])=0.                                          (3.2)
```

This is the representation-theoretic reason that changing a Hom order can
require only Coxeter commutations: adjacent swappable modules have
orthogonal inversion roots.

## 4. Linear-extension swaps are Coxeter commutations

Suppose a reduced word has adjacent letters `s_i s_j`, prefix `p`, and
adjacent inversion roots

```text
beta=p(alpha_i),       gamma=p s_i(alpha_j).                 (4.1)
```

Weyl invariance and the reflection formula give

```text
(beta,gamma)=-(alpha_i,alpha_j).                             (4.2)
```

If the two module labels are incomparable, (3.2) makes the left side zero.
Thus the two simple roots are orthogonal, so `s_i s_j=s_j s_i`.  Replacing
the adjacent segment by `s_j s_i` swaps exactly the two roots in (4.1) and
leaves all other inversion roots fixed.

Any two linear extensions of a finite poset are connected by adjacent swaps
of incomparable elements.  Start with the AIRT order (0.1), whose root
sequence is that of the reduced word `Omega`.  Applying the preceding
commutation at every linear-extension swap proves inductively:

### Theorem 4.1

For the fixed AIRT root isometry `phi`, every Hom-forward order of `ind B`
is the inversion sequence of a reduced expression commutation-equivalent to
`Omega`.  The graph of Hom-forward orders is connected by the
module-incomparable commutations constructed above, so all of them lie in one
commutation class.  This does not assert that every other expression in the
full Coxeter commutation class is Hom-forward.

The first occurrence of a letter is unchanged, as a labelled module, when
two distinct commuting letters are swapped.  The projective-first-occurrence
theorem for `Omega` therefore proves assertion 4 in the Outcome for every
Hom-forward order.

In finite crystallographic type this also verifies Papi's two special-order
conditions automatically.  Namely, if two roots in the inversion set have a
root as their sum, the sum also belongs and lies between them; if a sum root
belongs, at least one summand belongs and precedes the sum.  The exact
characterization is
Paolo Papi, *A characterization of a special ordering in a root system*,
Proc. Amer. Math. Soc. 120 (1994), 661-665.  The reduced-word theorem above
does not need finite type or Papi's characterization.

## 5. Commutation also removes the choice of Hom order from sorting

Transport a word's positions to their module labels.  Armstrong's sorted
support family is invariant under an adjacent commuting move when the two
module labels move with their letters.

Indeed, for a segment `s_i s_j` with `s_i s_j=s_j s_i`, suffix products for
positions before the segment are unchanged.  At the two moved positions,

```text
s_i in Des_L(s_j x) iff s_i in Des_L(x),
s_j in Des_L(s_i x) iff s_j in Des_L(x),                    (5.1)
```

because the two generators commute.  Armstrong's suffix left-descent
criterion is therefore unchanged for every module subset.  See
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex:403-454`.

It follows that the module-labelled sorting antimatroid attached to the
AIRT root identification is independent of the chosen Hom-forward order.
Call it

```text
A_sort(B;H,T,phi).                                          (5.2)
```

The notation retains `(H,T,phi)`: the tilted `A6` computation below shows
that an abstract module-root set can have more than one Weyl embedding.
The theorem removes the total-order ambiguity after the embedding is fixed;
it does not prove uniqueness of the embedding.

## 6. Exact remaining condition: trace circuits equal sorting circuits

Let `E=ind B`.  For `T subset E` and `Z in E`, put

```text
Tr_T(Z)=sum of the images of all maps X -> Z with X in T.    (6.1)
```

Then `C subset E` is quotient-closed exactly when

```text
Tr_C(Z)=Z  =>  Z in C                                      (6.2)
```

for every `Z`.  Thus the irredundant Horn data of quotient closure consist
of the inclusion-minimal nontrivial implications

```text
T => Z,       Z notin T,       Tr_T(Z)=Z.                   (6.3)
```

Every member of a minimal `T` maps nontrivially to `Z`, so a Hom-forward
order puts all of `T` strictly before `Z`.  This explains directed
supersolvability, but not the Coxeter closure.

Take complements of the sorted supports in (5.2), and let their closure
operator have rooted circuits `(T,Z)`.  Equality of the quotient-deletion and
sorting antimatroids is equivalent to the following local statement:

> **Trace--sorting circuit lemma (open).**  For every `Z` and every
> inclusion-minimal `T subset E\{Z}`,
>
> ```text
> Tr_T(Z)=Z
> iff
> (T,Z) is a rooted circuit of the sorting closure.           (6.4)
> ```

Equivalently, for the word `s_(i_1)...s_(i_N)` and labels `M_j`, one must
prove for every subset `C` that (6.2) is equivalent to

```text
s_(i_j) is not a left descent of
product_(k>j, M_k notin C) s_(i_k)
for every j with M_j in C.                                  (6.5)
```

This is an exact residual obligation, not a reduction in strength.  The
root theorem proves the order and braid input to (6.4), but says nothing
that identifies a sum of several Hom-images with a suffix descent.  Even the
general singleton-circuit comparison is not proved here.  What is automatic
at missing rank one is only that singleton feasible deletions are the
projectives, matching first occurrences.  Premises of size at least two are
the genuinely collective part forbidden by the campaign's direct-sum
checklist.

## 7. Opposite root compatibility

Let the root sequence of `Omega` be `beta_1,...,beta_N` and let its product
be `w`.  As proved in the earlier AIRT note, the reverse word has roots

```text
gamma_(N+1-j)=-w^(-1) beta_j.                               (7.1)
```

Under duality define

```text
phi_op([D M])=-w^(-1)phi([M]).                              (7.2)
```

Then `D M_N,...,D M_1` is both the root sequence of the reverse word and a
Hom-forward order for `B^op`.  The proof of Theorem 4.1, with this root
isometry, shows that every `B^op` Hom-forward order in this presentation is
commutation-equivalent to the reverse word.

This closes opposite compatibility at the root/order level.  It does not
prove (6.4) for `B^op`, nor that the reverse presentation has the required
quotient-sorting closure.  That trace statement remains exactly where OP can
still fail.

## 8. Fixed tilted-A6 statewise verification

The durable calculation is

```text
experiments/incidence-op/tilted_a6_hom_forward_sorting_certificate.py
data/incidence-op/tilted_a6_hom_forward_sorting_certificate.json
results/incidence-op/tilted_a6_hom_forward_sorting_certificate.md
```

Run:

```text
bash tools/uv-run python experiments/incidence-op/tilted_a6_hom_forward_sorting_certificate.py
```

For the non-self-opposite tilted-`A6` crossing-tail algebra over `GF(2)`,
fresh QPA gives

```text
18 indecomposables,
73 nonzero Hom pairs,
128 reachability pairs,
7,980 Hom-forward linear extensions.                       (8.1)
```

The earlier exhaustive Tits-root battery supplied eight inversion-set
embeddings into `A6`.  Exactly embeddings 2 and 5 satisfy both Papi
conditions as forced by Hom reachability.  Both are projective-adapted.  For
each, all 7,980 Hom orders recover reduced words and every adjacent
linear-extension swap is a commuting Coxeter move.  Canonical words are

```text
243214563452345232,
534563214325432545.                                        (8.2)
```

The complete FAC trace system has 50 serialized minimal rules (including the
serializer's trivial identity implications), with raw premise-size profile

```text
size 1: 40,       size 2: 10.                               (8.3)
```

It has 3,120 quotient-deletion masks.  For each word in (8.2), all 3,120
transported Armstrong supports equal those masks statewise.  By Section 5,
the same module-labelled equality holds for every Hom-forward word in either
embedding.  The paired JSON retains explicit Papi
boundary witnesses for all six failed embeddings; direct enumeration also
checks that none of their 7,980 Hom-forward orders is a reduced root order.

This is a fixed algebra computation, not a proof of (6.4) for the tilted or
incidence class.  It is stronger than the earlier profile-only `A6` battery
and confirms that collective binary trace premises can be encoded by the
sorting closure in a genuinely non-hereditary example.

## Proposed ledger changes

- Add `proved/agent`: for every representation-finite tilted algebra, the
  AIRT two-sector word is Hom-forward, and every Hom-forward total order is
  a projective-adapted reduced inversion word in one Coxeter commutation
  class; record the Hom/Ext triangularity (0.2).
- Mark the root-word obligation `(R)` as proved for the full incidence
  campaign via the structural tilted theorem.  Replace it in the frontier by
  the trace--sorting circuit lemma (6.4), explicitly including singleton and
  collective direct-sum premises.
- Add the opposite root-order statement (7.1)--(7.2), without claiming the
  still-open quotient-sorting equality for the reverse word.
- Add `verified-computationally` for the fixed tilted-`A6` `GF(2)` algebra:
  both Hom-compatible embeddings, all 7,980 Hom-forward orders, and the
  3,120-state quotient/sorting equality, citing the paired script/JSON/result.
