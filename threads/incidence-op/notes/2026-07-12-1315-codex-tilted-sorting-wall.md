Date: 2026-07-12 13:15 JST
Agent: codex
Type: proof

# Tilted hearts: normal/conormal wall formulas and a Coxeter-sorting opening

## Outcome

The tilted-heart flank produces one obstruction and one substantially stronger
positive mechanism.

First, there is an exact simultaneous formula for basic normal and conormal
modules at an APR simple.  If `S` is the deleted simple projective and `E` the
new simple injective, then `S` is a free coordinate for normality and `E` is a
free coordinate for conormality.  The other two fibers are cut out by the
single boundary tests

```text
Hom(S,M)=0,                    Hom(M,E)=0.                 (0.1)
```

This does not give a tilt induction.  At the smallest nonhereditary tilted
wall

```text
A=k(1->2->3)/(ab)   ----APR---->   B=k(1->3->2),          (0.2)
```

the bivariate signed normal-minus-conormal densities are

```text
D_A(x,t)=x(t-x)(2x+1),
D_B(x,t)=(x-t)(2x-t)(x+1).                                (0.3)
```

They are neither equal nor negatives.  Already over the empty common sector,
`D_A(0,t)=0` while `D_B(0,t)=t^2`: the mixed module together with the new
simple is normal but not conormal.  Global compensation still makes both
hearts weak-OP positive.  Thus knowing OP in the old heart does not determine
the new heart through normal/conormal common fibers.

Second, (0.2) is nevertheless **positive** for a more global mechanism.  The
deletion antimatroid (complements of quotient-closed sets) of `A` is exactly
Armstrong's sorting antimatroid for the reduced word

```text
12132  = 3421 in W(A3)=S4,
```

and that of `B` is the sorting antimatroid for

```text
121321 = 4321=w0.                                          (0.4)
```

The APR wall is word insertion `12132 -> 121321`, accompanied by a global
relabeling of module positions.  It is not a correspondence on the four
common indecomposables.

The nonpalindromic tilted-`A5` crossing gives a stronger fixed certificate:
its 504-state deletion antimatroid is isomorphic to the sorting antimatroid
of

```text
omega=2432143254324,       <omega>=564312 in S6.           (0.5)
```

Consequently its **reversed/missing** profile, not its selected-object
profile, is the principal Bruhat interval polynomial of `[e,564312]`.
This corrects the scope of the older direct-profile no-match experiment; the
old arithmetic was right, but it tested the wrong grading for the ORT sorting
mechanism.

Armstrong proves for every finite reduced word `omega` in an arbitrary
Coxeter system that its lexicographically leftmost reduced subwords form a
supersolvable antimatroid on the Bruhat set `[e,<omega>]`.  Therefore the
following is now a precise sufficient theorem for Incidence OP:

> construct for every connected representation-finite incidence algebra a
> reduced word `omega_P`, and identify its deletion antimatroid with the
> `omega_P`-sorting antimatroid, in such a way that poset duality replaces
> `omega_P` by its reverse word.

Inversion identifies `[e,w]` with `[e,w^{-1}]` and preserves Coxeter length,
so this would prove graded OP immediately, for finite or infinite hereditary
type.  The primary tilted/ORT/Armstrong sources do not contain this bridge.
Happel--Ringel's sincere-directed realization supplies the natural place to
look for it: an incidence algebra has a sincere directing indecomposable and
is `End_H(T)` with that module cut out by one primitive idempotent.  The next
proof obligation is to turn the corresponding complete-slice/AR window into
`omega_P` and prove the leftmost-subword criterion for ambient quotients of
direct sums.

No OP or weak-OP counterexample is found.

## 1. Literature boundary

Only primary sources are used here.

1. Happel--Reiten--Smalø construct the heart associated with a torsion pair in
   Proposition 2.1; the torsion-pair definition and heart are at
   `references/derived/text/happel-reiten-smalo-tilting-in-abelian-categories.txt:741-779`.
   Their introduction records the APR module and the equivalence on the
   nonexceptional sector at lines `178-198`.  This supplies the heart setup,
   not a closure-profile transfer.
2. Happel--Ringel prove that a representation-finite directed algebra with a
   sincere indecomposable is tilted and realize the sincere object from a
   primitive idempotent of the hereditary algebra.  See
   `references/derived/text/ringel-tilted-algebras.txt:90-127,2756-2770`.
3. ORT encode the **missing** hereditary indecomposables by a leftmost subword
   of `c^infinity`; see
   `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex:269-287,453-499`.
   They explicitly identify inclusion with Armstrong's sorting order, not
   Bruhat order, at lines `348-352`.
4. Armstrong defines the `omega`-sorted word as the lexicographically least
   reduced subword at
   `references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex:330-343`.
   His Theorem at lines `595-602` proves that the sorted position sets form a
   supersolvable antimatroid; lines `630-647` identify its rank with Coxeter
   length and its underlying group set with the principal Bruhat interval.

Thus a Bruhat interval need not itself be a lattice.  The lattice is the
sorting order on the same graded set.  This distinction is essential below.

## 2. Normal and conormal coordinates

Let `A` be representation-finite and let `E=ind A`.  For `I subset E` put

```text
M_I = direct-sum_(X in I) X.
```

It is **normal** when no summand is generated by the other summands:

```text
X notin Fac(M_(I\{X}))       for every X in I.             (2.1)
```

It is **conormal** when the dual condition with `Sub` holds.  Normalizing the
basic additive generator of a quotient-closed class gives its unique normal
generator; conversely `Fac(M)` is quotient-closed for every normal `M`.
Hence

```text
{basic normal modules}   <--> L_Q(A),
{basic conormal modules} <--> L_S(A).                       (2.2)
```

For completeness, injectivity in (2.2) is Roiter normalization: if two normal
basic modules generate each other, each is a minimal generator of their
direct sum, hence they are isomorphic.  Surjectivity follows by normalizing
the direct sum of all indecomposables in the closed class.  Dually for
conormalization.  In particular

```text
|L_Q(A)| = # basic normal modules,
|L_S(A)| = # basic conormal modules.                         (2.3)
```

The graded OP polynomial is recovered by weighting a normal module `M` by
`|ind Fac(M)|`, not by the number of summands of `M`.

## 3. Exact one-simple recurrence

### Proposition 3.1

Let `S` be a simple projective `A`-module and put `U=ind A\{S}`.  For
`C subset U` define

```text
n_Q(C)=1[M_C normal],       n_S(C)=1[M_C conormal],
epsilon_S(C)=1[Hom_A(S,M_C)=0].                              (3.1)
```

If `t` records whether `S` is adjoined, the exact normal/conormal fibers are

```text
A_Q(C;t) = (1+t)n_Q(C),
A_S(C;t) = (1+t epsilon_S(C))n_S(C).                         (3.2)
```

Dually, let `E` be a simple injective `B`-module and
`V=ind B\{E}`.  For `C subset V`, put

```text
epsilon_E(C)=1[Hom_B(M_C,E)=0].
```

Then

```text
B_Q(C;t) = (1+t epsilon_E(C))n_Q(C),
B_S(C;t) = (1+t)n_S(C).                                     (3.3)
```

These formulas apply simultaneously to the two exceptional simples in a
classical APR tilt.  All mixed target indecomposables remain in `V`; they are
not discarded.

### Proof

If `X` is indecomposable and not isomorphic to the simple projective `S`,
then `Hom(X,S)=0`: a nonzero map is epic and splits, contradicting
indecomposability.  Suppose an epimorphism

```text
M_(C\{X})^r + S^m ->> X                                    (3.4)
```

exists.  Quotient `X` by the image of the first summand.  The result is in
`add S`; if nonzero it gives a split quotient `X->>S`, again a contradiction.
Thus the first summand already generates `X`.  Moreover `S` cannot be
generated by `M_C`, since any such epimorphism would split.  Hence adjoining
`S` neither changes normality of the old summands nor violates normality of
`S`.  This proves the first formula in (3.2).

Adding `S` also cannot help cogenerate an old `X`, because every map `X->S`
is zero.  The new summand `S` is private precisely when no nonzero map
`S->M_C` exists; a nonzero such map is monic because `S` is simple.  This is
the second formula in (3.2).

For a simple injective `E`, every map `E->X` to a different indecomposable is
zero: it is monic and splits.  The dual argument gives (3.3).  QED.

At `t=1`, summing (3.2)--(3.3) gives a genuine weak-count recurrence.  APR
does not identify its residual summands: `Hom(T,-)` reaches only the
Brenner--Butler sector, while `V` also contains every mixed object.

## 4. The exact signed-fiber obstruction

### 4.1 Hereditary `A2` control

At a BGP reflection of `A2`, let `x` count common summands and `t` the old or
new simple.  The normal-minus-conormal densities on the two sides are

```text
D_old(x,t)=x(t-x),          D_new(x,t)=-x(t-x).             (4.1)
```

Thus the smallest free reflection has the attractive sign-swap property.

### 4.2 Radical-square-zero `A3`

Use the labels from the APR wall (0.2).  Its common sector is
`{p,b,c,d}`; the old exceptional object is `s`, and the new exceptional
objects are the simple `e` and the unique mixed object `m`.  The complete
generation/cogeneration rules are

```text
A Q: p->c, b->d;              A S: p->d, b->s,
B Q: p->m->c, d->e;           B S: p->d->b, m->e.           (4.2)
```

Every rule is unary, so normal and conormal modules are just antichains in
the displayed disjoint chains.  Weighting a common summand by `x` and an
exceptional one by `t` gives

```text
N_Q(A;x,t)=(1+t)(1+2x)^2,
N_S(A;x,t)=(1+x)(1+2x)(1+x+t),

N_Q(B;x,t)=(1+x)(1+x+t)(1+2x+t),
N_S(B;x,t)=(1+x)(1+3x)(1+2t).                               (4.3)
```

Subtracting proves (0.3).  In particular the old and new signed fiber
multisets cannot be related by a permutation, invariance, or sign reversal.
The coefficient `t^2` in `D_B(0,t)` has the hand witness `m+e`: neither
summand generates the other, but `e` embeds in `m`, so the module is normal
and not conormal.

Both differences vanish at `t=x`.  This recovers equality of the
generator-size enumerators in this example, but it is cancellation after
summing different common fibers, not an APR consequence of old OP.

## 5. Why the global sorting word survives the same wall

The Q-closed system of `A` in (0.2) is

```text
p->c,     b->d,     s free.                                 (5.1)
```

Its deletion antimatroid therefore has the contrapositive implications

```text
missing c -> missing p,      missing d -> missing b.         (5.2)
```

For `omega=12132`, direct use of Armstrong's sorting algorithm gives exactly
the subsets of positions satisfying

```text
3->2,       5->4,       position 1 free.                     (5.3)
```

Label positions `(1,2,3,4,5)` by `(s,p,c,b,d)`.  Then (5.2) and (5.3)
are identical.  The word is reduced and has product `3421`; hence the 18
states live on the principal Bruhat set `[e,3421]`, although their inclusion
order is the sorting lattice, not Bruhat order.

For the hereditary target, the deletion implications are

```text
missing e -> missing d,
missing c -> missing m -> missing p,
missing b free.                                               (5.4)
```

The word `121321` has sorted-set implications

```text
3->2,       6->5->4,       position 1 free.                   (5.5)
```

Label its positions `(b,d,e,p,m,c)`.  Equations (5.4)--(5.5) agree.  Thus
the APR step appends the last `1`, while the four common modules move to new
positions.  This is why the word mechanism is compatible with the exact
failure in Section 4: it never promised a common-sector or pointwise map.

The hand systems and all sorted subsets are reverified by the fixed artifact

```text
experiments/incidence-op/tilted_sorting_wall_certificate.py
data/incidence-op/tilted_sorting_wall_certificate.json
results/incidence-op/tilted_sorting_wall_certificate.md.
```

## 6. Nonpalindromic tilted crossing: exact antimatroid certificate

The crossing algebra `A_(1,1)` from the gentle campaign is tilted of type
`A5`.  This was independently checked against Assem's primary criterion:
the underlying graph is a tree, the central four-valent vertex has the two
crossed zero relations displayed in his theorem, and no forbidden `G_t`
occurs.  The source is
`references/derived/text/assem-tilted-algebras-type-An.txt:38-88` with its
four-valent diagram retained in
`references/derived/pages/tilted-algebras-of-type-An_p2.png`.

Its Q profile is

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1].                    (6.1)
```

The deletion/missing profile is the reversal

```text
[1,5,14,29,49,69,82,83,71,51,30,14,5,1].                    (6.2)
```

The fixed verifier proves more than (6.2): after the explicit 13-coordinate
permutation stored in its JSON, all 504 feasible missing sets equal the
`2432143254324`-sorted position sets.  The word is reduced, has product
`564312`, and Armstrong's theorem identifies the group set with
`[e,564312]`.

The embedded raw FAC certificate has SHA-256
`cf44e2476b074fa5f9879d6c7fff1020ce2bc3151cbf4bdf9b5c0bf76c4822d5`,
which matches the durable exact-Horn provenance in
`data/op-invariance/projective_trace_flag_obstruction.json`.  Thus direct
sums are included.  The computation is exactly these three fixed systems,
not a search over algebras or a positive census.

The older `coxeter_interval_profile_probe` compared (6.1), rather than
(6.2), to Bruhat rank polynomials and correctly found no direct match.  That
does not obstruct the deletion-antimatroid mechanism; (6.2) is an exact
match and the full antimatroids are isomorphic.

## 7. Exact sufficient theorem and remaining bridge

Let `A` have `N` indecomposables and define its deletion antimatroid

```text
F_Q(A)={ind A \ C : C in L_Q(A)}.                             (7.1)
```

Suppose there is a Coxeter system and a reduced word `omega` for `w` such
that `(7.1)` is isomorphic, as a set system, to the `omega`-sorting
antimatroid.  Armstrong then gives

```text
R_Q(A;q)=q^N sum_(v<=_Bruhat w) q^(-ell(v)).                  (7.2)
```

If the corresponding word for `A^op` is the reverse word, its product is
`w^(-1)`.  Inversion is a length-preserving automorphism of Bruhat order, so
(7.2) is unchanged.  Since `R_S(A)=R_Q(A^op)`, graded OP follows.

For incidence algebras, Happel--Ringel's theorem and the canonical sincere
module provide a hereditary algebra, a complete slice, and a finite directed
AR window.  ORT already labels a hereditary preprojective window by the
letters in `c^infinity`.  The precise new theorem to prove is:

1. splice the two Brenner--Butler sectors of the tilted heart into one finite
   reduced AR word `omega_P`;
2. identify indecomposables of the heart with its word positions;
3. prove that ambient quotient deletion is exactly lexicographic subword
   deletion, including every collective/direct-sum rule;
4. show that `P -> P^op` reverses the word up to commuting adjacent commuting
   reflections.

Neither sector equivalence alone nor the normal/conormal recurrence proves
items 1--3.  The A3 wall and crossing certificate show, however, that mixed
objects are compatible with the global word after nonlocal relabeling.  This
route is therefore live and materially stronger than equality of root sets
or Bruhat rank polynomials alone.

## Proposed ledger changes

1. Record Proposition 3.1 as a proved/agent normal/conormal recurrence at a
   simple projective/injective, with all mixed modules retained in the target
   residual set.
2. Record the exact obstruction (0.3): normal-minus-conormal common-sector
   fibers are neither tilt-invariant nor sign-reversed at radical-square-zero
   `A3`, although the global counts agree.
3. Add the three-case sorting certificate as verified computational evidence:
   radical-square-zero `A3`, its hereditary APR target, and the nonpalindromic
   tilted-`A5` crossing have deletion antimatroids equal to explicit Armstrong
   sorting antimatroids.
4. Correct the interpretation of the old direct Coxeter-interval probe:
   the relevant polynomial is the reversed/missing profile.  Do not alter its
   correct direct-profile no-match statement.
5. Promote the sincere tilted AR-window/sorting-word theorem in Section 7 to
   the main proof frontier.  No full-class theorem or counterexample is
   claimed.
