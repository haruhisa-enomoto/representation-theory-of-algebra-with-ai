Date: 2026-07-12 21:26 JST
Agent: codex
Type: proof

# OP for every factor algebra of a hereditary Dynkin algebra: the bifeasible subword is unique and the profile is one Bruhat interval

## 0. The theorem

Let `k` be algebraically closed, let `Q` be a Dynkin quiver, put `H = kQ`,
and let `A = H/I` for an arbitrary two-sided ideal `I` (vertices may also be
killed). Write `W` for the finite Weyl group, `w_0` for its longest element,
and `N = ell(w_0) = |ind H|`.

> **THEOREM DQ.** Every factor algebra `A = kQ/I` satisfies graded OP:
>
> ```text
> R_Q(A;q) = R_S(A;q).
> ```
>
> More precisely, for a reduced AR-reading word `omega` for `w_0`, the
> complement `B = ind H minus ind A` is the unique reduced subword of
> `omega` for an element `b in W`, and
>
> ```text
> R_Q(A;q) = R_S(A;q)
>          = sum_{b <=_Bruhat v <=_Bruhat w_0} q^(N-ell(v)).       (DQ)
> ```

This includes all orientations and all relations of Dynkin types A, D, E.
It is strictly broader than the previously proved hereditary theorem and,
in types D/E, is not contained in the string/gentle class theorems.

The proof uses the exact Oppermann--Reiten--Thomas correspondence, but the
new ingredient is the elementary bifeasible-subword lemma in Section 2.

## 1. ORT in a dual-compatible reading order

Choose an ordering

```text
M_1, M_2, ..., M_N
```

of `ind H` which respects the AR quiver: an irreducible arrow `M_r -> M_s`
implies `r < s`. Replace each `M_r = tau^(-a) P_i` by `s_i`; the resulting
word

```text
omega = (omega_1,...,omega_N)
```

is a reduced word for `w_0`. ORT says that a subset `C of ind H` is
quotient-closed exactly when its missing position set

```text
F(C) = {r : M_r notin C}
```

is the lexicographically leftmost reduced subword of `omega` for its Weyl
group element. The exact source is S. Oppermann, I. Reiten, H. Thomas,
*Quotient closed subcategories of quiver representations*: main bijection
and leftmost-word description in
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`,
lines 415--420 and 453--500. Their lines 3227--3241 verify that any reading
order respecting the AR quiver gives a reduced `w_0`-word in the same
commutation class and the same quotient-closed subsets.

Use the reverse dual order

```text
D M_N, D M_(N-1), ..., D M_1
```

for `ind H^op`. It respects the opposite AR quiver. Its reflection word is
the reversal of `omega`, up to the fixed Dynkin diagram automorphism
`s_i |-> s_(i*)` defined by `w_0 s_i w_0 = s_(i*)`. Applying a diagram
automorphism and reversing a word preserves reducedness and turns the
represented element into the corresponding automorphic inverse. Hence a
leftmost reduced position set in the opposite word becomes, after mapping
positions back, the **rightmost** reduced position set in `omega`, where
rightmost means colexicographically maximal (maximize the last position,
then the next-to-last, and so on).

Consequently:

```text
C quotient-closed in mod H  iff F(C) is leftmost in omega;
C submodule-closed in mod H iff F(C) is rightmost in omega.       (1.1)
```

This is also consistent with ORT's independent Dynkin subclosed
classification and its duality proof, source lines 2581--2600.

## 2. Coxeter lemma: leftmost plus rightmost forces uniqueness

Let `omega = (omega_1,...,omega_N)` be **any reduced word** in a Coxeter
system. For a reduced position subset `E`, write `<E>` for its product.
Lex order compares from the left; colex order compares from the right.

> **LEMMA B (bifeasible = unique).** Suppose a reduced position subset
> `B` is simultaneously the lexicographically least and the
> colexicographically greatest reduced subword of `omega` for
> `b = <B>`. Then `B` is the unique reduced subword of `omega` for `b`.

Proof. Suppose another reduced position subset for `b` exists. Choose one,
say `C`, whose initial membership string agrees with `B` for as long as
possible. Let `i` be their first differing position. Since `B` is lex-least,

```text
i in B minus C.                                               (2.1)
```

Cancel the common prefix in the two products. The remaining word from `B`
has the form `omega_i beta`, while the remaining word from `C` is `gamma`,
and

```text
<gamma> = omega_i <beta>.
```

The word `gamma` has one more letter than `beta`; hence `omega_i` is a left
descent of `<gamma>`. By Exchange, deleting one letter of `gamma`, at some
position `j > i`, gives a reduced word for `omega_i <gamma> = <beta>`.
Therefore

```text
C' = (C union {i}) minus {j}
```

is another reduced position subset for `b`. It agrees with `B` through
position `i`, so maximality of the initial agreement forces `C' = B`.
Thus `C = (B minus {i}) union {j}` with `j > i`. But then `C` is strictly
colexicographically greater than `B`, contradicting that `B` was rightmost.
Therefore no `C` exists. QED

> **LEMMA C (the contraction is Bruhat).** Under Lemma B, for every element
> `v` represented by a subword of `omega`, the following are equivalent:
>
> ```text
> b <=_Bruhat v;
> the leftmost reduced omega-subword for v contains B;
> the rightmost reduced omega-subword for v contains B.          (2.2)
> ```

Proof. Containment of `B` implies the Bruhat inequality by the subword
criterion. Conversely, fix any reduced `omega`-subword `V` for `v`. If
`b <=_Bruhat v`, the subword criterion applied to this fixed reduced word
`V` supplies a reduced subword of `V` for `b`. It is also a reduced subword
of `omega`, so Lemma B forces it to equal `B`. Thus **every** reduced
`omega`-subword for `v`, in particular the leftmost and rightmost ones,
contains `B`. QED

The definitions of lex-leftmost sorted subwords used here agree with
Armstrong, *The sorting order on a Coxeter group*,
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`,
lines 304--343. Lemmas B/C themselves are proved above and are not imported.

## 3. Passage from `H` to `A = H/I`

Let

```text
S = ind A subset ind H,       B = ind H minus S.
```

The full subcategory `mod A` inside `mod H` is closed under both quotients
and submodules: every such subquotient is still annihilated by `I`. Thus
`S` is both quotient-closed and submodule-closed in `mod H`. By (1.1), its
missing position set `B` is both the leftmost and the rightmost reduced
subword for its element `b`; Lemma B makes it unique. In particular

```text
|B| = ell(b),        |S| = N-ell(b).                         (3.1)
```

For `C subset S`, quotient closure is the same in `mod A` and `mod H`.
Indeed, the embedding `mod A -> mod H` is full, and every quotient of a
finite direct sum of `A`-modules is again annihilated by `I`. This explicitly
uses quotients of DIRECT SUMS. Therefore

```text
L_Q(A) = {C in L_Q(H) : C subset S}.                         (3.2)
```

For the ORT category indexed by `v`, condition `C_v subset S` says exactly
that its missing leftmost subword contains `B`. Lemma C turns this into
`b <=_Bruhat v`. Since ORT grades by the missing set,

```text
|C_v| = N-ell(v).
```

Equations (3.1)--(3.2) now give the Q-side formula in (DQ).

Dually, submodule closure agrees in `mod A` and `mod H`, and its missing
sets are the rightmost reduced subwords of `omega`. The same Lemma C gives
the **same** Bruhat interval and the same exponent `N-ell(v)`. This proves
the S-side formula and Theorem DQ. QED

## 4. Checks and scope audit

1. **Small control.** For linearly oriented A3 with its length-two path
   killed, `B` is the unique occurrence of the middle-wall reflection in
   the standard six-letter `w_0` word. Formula (DQ) gives
   `[1,3,5,5,3,1]`, total 18, agreeing with the independently stored
   `A3_rad2` closure count. This is a check, not proof input.
2. **Direct sums.** Section 3 uses the full `Fac(add C)` criterion, not
   quotients of single indecomposables.
3. **Grading.** The relative Bruhat rank is `ell(v)-ell(b)`, whereas the
   category size is its reverse `|S|-(ell(v)-ell(b)) = N-ell(v)`; no ORT
   grading reversal is suppressed.
4. **Field.** The proof uses ORT in its algebraically closed Dynkin scope.
   No arbitrary-field/valued extension is claimed here.
5. **No universal interval claim.** The theorem says Dynkin **factor
   algebras** have the interval form because `mod(H/I)` is bi-closed in a
   hereditary Dynkin category. It does not contradict
   `2026-07-11-1728-coxeter-interval-model-refuted.md`: the nonpalindromic
   bowtie is not such a factor algebra, and general rep-finite profiles need
   not be principal Coxeter-interval polynomials.
6. **Equivalent-strength filter.** The remaining statement after ORT is the
   independent Coxeter Lemma B/C, proved in Section 2; no OP-strength lemma
   is left open.

## Proposed ledger changes

If the owner records this as progress, add a `proved/agent` class row:

> Over an algebraically closed field, every factor algebra `kQ/I` of a
> hereditary Dynkin path algebra satisfies graded OP, with common profile
> the reverse-rank polynomial of the principal Bruhat interval `[b,w_0]`,
> where the deleted `H`-indecomposables form the unique `w_0`-subword for
> `b`.

Also record Lemma B/C as the Coxeter mechanism and cite this note plus the
exact ORT source lines above. Do not broaden the field scope without a
separate folded/valued-word audit.
