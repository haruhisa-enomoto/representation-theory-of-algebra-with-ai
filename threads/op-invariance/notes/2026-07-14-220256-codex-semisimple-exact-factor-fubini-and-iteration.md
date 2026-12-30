Date: 2026-07-14T22:02:56+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: semisimple-shell-interaction
Related strands: cotilting-factors, factor-tau-ladders, op-induction

# Semisimple exact factors satisfy a relative-conflation Fubini theorem

## 0. Outcome

Let `A` be an artin algebra and let `R_1,R_2` be additive subcategories for
which the direct ideal factor by `R_1 add R_2` has the canonical relative
exact structure.  Put

```text
E_1 = (mod A)/[R_1],             C_2 = pi_1(R_2).
```

The second factor must be formed by first refining the exact structure of
`E_1` to its `C_2`-conflations and then killing `C_2`.  With this meaning,
there is a canonical exact equivalence

```text
((mod A)/[R_1], refined by C_2)/[C_2]
       ~=exact
(mod A)/[R_1 add R_2].                                    (0.1)
```

In particular, a finite semisimple packet may be killed in any order and
the resulting exact category is the canonical simultaneous factor.  This is
stronger than additive ideal-quotient associativity.

It is not a literal reapplication of Enomoto's module-category theorem to
the first factor.  The first factor is generally not a module category, and
the next killed simple need not be closed under all categorical monomorphisms
or epimorphisms.  The correct mechanism is compatibility of successive
relative-conflation refinements.

## 1. Relative-conflation Fubini lemma

Write an `R_1`-conflation in `mod A` as

```text
xi: L -> M -> N.
```

Then

```text
pi_1(xi) is a C_2-conflation in E_1
iff
xi is an (R_1 add R_2)-conflation in mod A.                 (1.1)
```

For the covariant half, suppose first that every map from `pi_1 R_2` to
`pi_1 N` lifts through `pi_1 M`.  Given a representative `f:R_2->N`, this
means that there are maps `h:R_2->M`, `a:R_2->R'_1`, and `b:R'_1->N`, with
`R'_1` in `R_1`, such that

```text
f - d h = b a,
```

where `d:M->N` is the deflation in `xi`.  Since `xi` is already an
`(R_1,-)`-conflation, `b` lifts to a map `c:R'_1->M` with `d c=b`.  Hence

```text
f = d(h+c a),
```

so the quotient-surjectivity condition lifts to actual surjectivity of
`Hom_A(R_2,M)->Hom_A(R_2,N)`.  The converse is immediate.  The
contravariant half is dual: an error term factoring as
`L->R'_1->R_2` extends across `L->M` because `xi` is already a
`(-,R_1)`-conflation.  Thus the two Hom-exactness conditions for `R_2` in
the first quotient are precisely the two missing conditions for
`R_1 add R_2` upstairs.

Notice that this proof does not require `Hom(R_1,R_2)` or
`Hom(R_2,R_1)` to vanish.  Semisimplicity is used below to guarantee the
direct canonical factor, not in the Fubini calculation itself.

## 2. Exact iteration

Additive ideal-quotient associativity gives a canonical additive
equivalence

```text
(E_1/[C_2]) ~= (mod A)/[R_1 add R_2].                        (2.1)
```

Appendix B of Enomoto constructs the `C_2`-conflation refinement on the
exact category `E_1`.  By (1.1), its conflations are exactly the images of
the simultaneous `(R_1 add R_2)`-conflations.  If the simultaneous exact
factor exists, the equivalence (2.1) sends the candidate inflations and
deflations to the already-existing inflations and deflations there.
Consequently the exact ideal-quotient criterion applies and (2.1) is the
exact equivalence (0.1).

For a semisimple packet

```text
R = add(S_1+...+S_r),
```

the simultaneous factor exists by Enomoto's semisimple corollary.  Repeated
application of (0.1) therefore proves exact order independence for every
ordering of the `S_i`.

The same argument also shows that the still-unremoved part of a semisimple
packet is closed under admissible subobjects and quotients in an
intermediate factor.  A conflation with middle term in that packet lifts to
an ordinary short exact sequence whose middle term belongs to the whole
semisimple packet, so its end terms do too.  This admissible closure is all
the relative construction needs.

## 3. Why the module theorem cannot simply be iterated

Admissible closure is weaker than closure under arbitrary categorical
monomorphisms and epimorphisms.  The distinction is already forced by the
hereditary `A_2` AR sequence

```text
0 -> S -> P -> T -> 0.
```

After killing `S`, the surviving map

```text
pi(P) -> pi(T)
```

is both monic and epic but is not invertible.  Hence `add pi(T)` is not
closed under categorical subobjects: its categorical subobject `pi(P)` is
outside.  Dually, after killing `T`, the map `pi(S)->pi(P)` is monic and
epic but noninvertible, so `add pi(S)` is not closed under categorical
quotients.

Thus Theorem 5.1, whose input is an ordinary submodule-closed subcategory of
a module category, cannot be quoted again with `E_1` in place of
`mod A`.  The valid iteration is (0.1), obtained from the general Appendix B
relative-exact construction and the already-existing simultaneous factor.
The monic/epic assertions are reverified in
`experiments/op-invariance/one_simple_factor_separation_a2.py`.

## 4. Transported walls

For the simultaneous semisimple factor `E_R`, the safe wall formulas remain

```text
P(E_R) = add pi_R(A,tau^-R),
I(E_R) = add pi_R(DA,tau R).                                 (4.1)
```

At a two-stage refinement, before killing `C_2`, the projective wall of the
refined first factor is

```text
add pi_1(A,R_2,tau^-R_1,tau^-R_2),
```

and killing `C_2` leaves the first wall in (4.1).  The injective formula is
dual.  Therefore the full wall is order-independent, although its
decomposition into an already-present part and a shell born at the current
step is not.  An earlier shell can be the next killed object, a translate
can vanish on an internal tau edge, and every such zero/overlap must be
transported rather than forgotten.

For ambient closure, the image of the original module wall

```text
old P = pi_R A,             old I = pi_R DA
```

must remain separately marked throughout the iteration.  Relabelling the
full projective wall of an intermediate exact factor as the next ambient
"old wall" would incorrectly count earlier shells as original projectives
and change the ambient quotient-closed family.  Likewise, the safe labelled
shell is the transported module object `pi_R(tau^-_A S_i)`, not an
unproved replacement by an intrinsic translate in an intermediate factor.

Hence exact-category confluence is settled.  Reconstruction of the ambient
correction additionally requires the original old walls, the labelled
shells with their transported zero/overlap data, and the marked factor
Hom/AR incidence.  Scalar one-step correction polynomials alone discard
this state.

## 5. Source audit

The local arXiv source is
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex`.

- The module factor theorem and exact walls are at lines 1142--1152.
- The module quotient/submodule closure criterion is at lines 1166--1194.
- The simultaneous semisimple corollary is at lines 1272--1278.
- Relative `C`-conflations on an arbitrary exact category are constructed at
  lines 1651--1696.
- The exact ideal-quotient criterion is at lines 1699--1710.

No explicit successive-factor theorem was found in the paper or in the
focused literature audit.  The Fubini lemma and exact iteration theorem are
therefore recorded as `proved/agent`, using the published constructions as
inputs.

## Proposed ledger changes

- Record the relative-conflation Fubini lemma (1.1) and exact iteration
  theorem (0.1), hence order independence for every semisimple packet.
- Record that the remaining packet has admissible closure but can fail
  closure under categorical monos/epis already in hereditary `A_2`; do not
  iterate the module theorem literally.
- Refine the recursive marked state: retain the original old walls and the
  labelled transported shells, rather than relabelling each intermediate
  full wall as ambient-old.
