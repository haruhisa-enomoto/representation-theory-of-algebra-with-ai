Date: 2026-07-15T07:21:36+09:00
Agent: codex
Type: correction
Strand: marked-ideal-factors
Campaign: universal-op-algebraically-closed
Related strands: factor-tau-ladders, cumulative-refinement, op-induction

# Independent audit of the cumulative mandatory-wall theorem

## Verdict

The mathematical core of
`2026-07-15-070746-codex-cumulative-mandatory-wall-mobius-theorem.md`
passes an independent hostile audit.  In the actual application

```text
C_B=(mod A)/[B],
```

all hypotheses needed for the unique-minimal-wall lemma are present, the
principal-upset conclusion is correct, the Boolean Möbius coefficient has
sign `+1`, and the `t=0` and `t=1` identities follow exactly as stated.

Two scope/terminology corrections are needed for safe reuse:

1. For a proper prefix `R subset B`, the category used in the displayed
   deflation-closure interpretation is the **native** prefix envelope
   `E_R/[R]`, whose projective wall is transported to the common additive
   quotient `C_B`.  It is not the cumulative-Fubini category `E_B/[R]` from
   ledger row 65.  The asserted equivalence remains true by the static
   visibility dictionary, and no native Markov iteration is used, but calling
   this an application of cumulative refinement conflates two different exact
   structures.
2. The permanent verifier covers exactly the six displayed unvalued controls.
   This is not the complete first-contact battery in the 06:32 campaign
   mandate, which also names the other A3 control, bowties, `loop_x2`, the
   commutative square, Brauer star/line, and a valued `B2` test.  The exact
   six-case computational claim is sound; only the phrase “complete control
   battery” is too broad.

Neither correction changes the proved theorem or the exact OP-equivalent
reduction.

## 1. Strictness and the Iyama realization are applicable

The factor `C_B` is Hom-finite, Krull--Schmidt, and has finitely many
indecomposables.  Its additive generator has a finite-dimensional
endomorphism algebra, so `C_B` is an artinian tau-category with
`J^infinity=0`.

Let `P_tau^+(C_B)` denote its intrinsic tau-projective wall.  If a subset
`W subset P_tau^+(C_B)` weakly generates, then for every indecomposable `X`
there is `P in P_tau^+(C_B)` with `C_B(P,X) nonzero`.  This is exactly
condition (4) in the modern restatement at

```text
references/items/arxiv/1805.03776v3/source/
Extriangulated_AR_arXiv_revised2023.tex:3382--3399,
```

whose implication to strictness is explicitly the dual of Iyama,
*tau-Categories I*, 7.4(2).  The original OCR statement and proof are at

```text
references/derived/text/iyama-tau-categories-i.txt:1454--1496.
```

Thus the handed Hom direction in the theorem note is correct.

Conversely, suppose `C_B` is strict.  Choose an additive generator and write
`C_B equivalent to pr Gamma`.  The endomorphism algebra `Gamma` is an artin
algebra, so XBA applies: strictness realizes `C_B` as a faithful torsionfree
class

```text
F subset mod Lambda.
```

This is precisely XBA(3) equivalent to XBA(2), at
`TAU4new.tex:451--467,546--559`.  XCB(2), at
`TAU4new.tex:641--671`, identifies the intrinsic tau-projectives under the
minimal realization with all indecomposable projective `Lambda`-modules.
No Auslander-regular or hereditary-torsion assumption from XCA is being used.

For a simple `Lambda`-module `S`, write `P(S)` for its projective cover.
Because `F` is submodule-closed and contains `Lambda`, both `P(S)` and
`rad P(S)` lie in `F`, and the positive boundary map at `P(S)` is

```text
rad P(S) -> P(S).
```

It is a categorical epimorphism in `F` exactly when `S` does not belong to
`F`: failure of epicity is equivalent to a nonzero map `S -> X` with
`X in F`, and submodule closure then puts `S` in `F`.  Hence

```text
S+(C_B)={P(S): S simple and S in F}.
```

Every nonzero object of `F` contains such a simple submodule, so this set
weakly generates.  Conversely, the object `S` receives a nonzero map from
`P(T)` only for `T isomorphic to S`; therefore every weak tau-projective
generator contains `P(S)`.  This independently proves

```text
W weakly generates C_B
iff C_B is strict and S+(C_B) subset W.
```

The minus statement is its categorical opposite.  This also verifies that
the proof uses categorical epicity in the torsionfree class, not ambient
surjectivity.

## 2. Principal support and cut obstruction

For fixed `B`, the walls satisfy

```text
W_B^+(R) subset E_B^+ subset P_tau^+(C_B)
```

and are monotone in `R`.  If `W_B^+(R)` weakly generates for any prefix, the
wall lemma forces strictness.  If an element of `S+(C_B)` is a cut vertex
outside `E_B^+`, no prefix can contain it.  These are exactly the two ways
that the whole prefix function is zero.

Otherwise the old-wall members of `S+` are present for every prefix and each
remaining member is a genuine shell with a unique label.  If their label set
is `sigma_B^+`, the wall lemma gives

```text
h_B^+(R)=1 iff sigma_B^+ subset R.
```

The local-endomorphism ideal argument from the arbitrary-packet package is
enough here: a surviving indecomposable stays indecomposable, distinct
survivors cannot become isomorphic, and a genuine shell is not an old-wall
object.  Thus no hidden label collision occurs.  The minus proof is dual.

The categorical interpretation for a proper prefix should be stated as

```text
h_B^+(R)=1
iff B/R is deflation-closed in the native U_R=E_R/[R],
```

by applying the static projective-root visibility theorem to `U_R` and then
taking the further **additive** ideal quotient by `B/R`.  The image of
`Proj(U_R)` in that additive quotient is exactly `W_B^+(R)`.  This argument
does not endow the second quotient with the native iterated extriangulated
structure and hence does not contradict row 65.  In contrast, the genuine
cumulative-Fubini category `E_B/[R]` has the final `B`-relative structure
already installed and generally has a different projective wall.

## 3. Möbius sign and endpoint identities

For `h(R)=1_(sigma subset R)` on the Boolean interval `[empty,B]`, the stated
lower Möbius transform is

```text
mu(T)=sum_(R subset T)(-1)^(|T|-|R|)h(R).
```

If `T` does not contain `sigma`, the sum is zero.  If it does, the sum is

```text
sum_(sigma subset R subset T)(-1)^(|T|-|R|)
  =(1-1)^(|T|-|sigma|),
```

so it is `+1` exactly at `T=sigma`, not `-1`.  The implementation in
`mobius_transform` performs this same lower Boolean transform coordinate by
coordinate.

At `t=0`, only `T=empty` survives, with the formal convention `t^0=1`.
Thus

```text
M_Q(A;q,0)=sum_B q^|B| h_B^+(empty)=R_Q(A;q),
```

because old-projective-wall visibility in `(mod A)/[B]` is exactly quotient
closure of `B`; the minus identity is dual.

At `t=1`, Möbius inversion gives

```text
sum_(T subset B) mu_B^+(T)=h_B^+(B),
```

and similarly on the minus side.  The full-prefix values agree packetwise.
Indeed, in `U_B=E_B/[B]`, failure of zero to be deflation-closed is an
extriangle `X -> 0 -> Y` with `Y nonzero`, while failure of inflation closure
is such an extriangle with `X nonzero`.  In an extriangle with zero middle,
one endpoint is zero only if the extension is split, in which case the other
endpoint is also zero.  Hence the two failures coincide and

```text
M_Q(A;q,1)=M_S(A;q,1)
```

coefficientwise without OP.

## 4. Exact sense of OP-equivalence

Let `Acal(A)` be the common full-prefix admissible packet locus.  Within this
locus,

```text
B is quotient-closed iff sigma_B^+ is empty,
B is submodule-closed iff sigma_B^- is empty.
```

Therefore, with `T_A(q)=sum_(B in Acal(A))q^|B|`, one has

```text
R_Q=T_A-sum_(B in Acal, sigma_B^+ nonempty)q^|B|,
R_S=T_A-sum_(B in Acal, sigma_B^- nonempty)q^|B|.
```

For a fixed algebra `A`, graded OP is consequently equivalent, coefficient by
coefficient in the **ambient packet rank** `|B|`, to equality of the two sums
over packets carrying a nonempty mandatory mark.  Weak OP is the same
equivalence after setting `q=1`.

This equivalence forgets the content and even the cardinality of the mark; it
retains only whether the mark is empty and the rank of its ambient packet.
Thus it is not a pointwise correspondence of packets, not a bijection of
marks, and not equality of mark-size profiles.  Equality of the full
bivariate polynomials would be a strictly stronger refinement because it also
matches `|sigma_B^+|` and `|sigma_B^-|` in aggregate.

## 5. Verifier audit

The permanent verifier and paired artifacts are internally consistent.  Its
hypergraph criterion is equivalent to principality: in a positive transversal
CNF, a label is forced precisely by a singleton edge, and the union of all
singleton edges is the mandatory set exactly when it meets every edge.  The
explicit Boolean transform through `n<=13` uses the correct sign convention.
The ideal-deletion rule, projective old wall, shell labels, and positive-part
radical recurrence agree with the theorem's handed conventions.

The opposite-side implementation reverses arrows and translation.  This is
appropriate for the split unvalued controls in the artifact and for the stated
algebraically closed scope; it should not be cited as a valued-species
verification without retaining both valuations.

The artifact certifies exactly A2, inward A3, D4 star, lollipop, crossing, and
the uncrossed double fork, with explicit transforms through `n=13` and the
equivalent principal criterion at `n=19`.  Its bivariate equality remains
computational evidence, not a consequence of the proved principal-upset
theorem.

## Proposed ledger changes

- Admit the unique-minimal-wall, principal-upset, delta-Möbius, and endpoint
  package as `proved/agent`, independently reproved by codex on 2026-07-15.
- Clarify that the proper-prefix deflation interpretation uses the native
  `E_R/[R]` transported to the common additive quotient; reserve
  “cumulative-refinement Fubini” for `E_B/[R]` as in row 65.
- State the computational scope as the exact six listed unvalued controls,
  not the campaign's complete first-contact battery.
- Phrase the OP-equivalent remainder as ambient-packet-rank balance among
  nonempty marks; mark-size balance is the stronger open bivariate claim.
