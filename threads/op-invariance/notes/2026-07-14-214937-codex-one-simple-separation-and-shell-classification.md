Date: 2026-07-14T21:49:37+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: one-simple-factor-separation
Related strands: cotilting-factors, factor-tau-ladders, op-induction

# The one-simple separation theorem and surviving-shell classification

## 0. Outcome

Let `A` be a basic representation-finite artin algebra, let `S` be simple,
and give

```text
E = (mod A)/[add S]
```

the canonical `add S`-conflation exact structure.  For a full additive
subcategory `D` of `E`, let `B` be its full inverse image in `mod A`.  Then

```text
Qamb(D) => Dfl(D) = RR(D),
Samb(D) => Infl(D) = LR(D).                                  (0.1)
```

The equalities are proved in
`2026-07-14-214324-codex-one-simple-exact-rejectivity-equivalence-correction.md`.
The remaining inclusions have the following complete classification:

```text
Qamb = Dfl = RR as families
iff pi(tau^-S)=0;

Samb = Infl = LR as families
iff pi(tau S)=0.                                               (0.2)
```

Here an undefined translate is zero, and `pi(tau^-S)=0` also includes the
periodic possibility `tau^-S isomorphic to S`; similarly on the other side.
If the relevant shell survives, the inclusion is strict and has a canonical
coatom witness.  Thus the initial exact subcampaign is resolved: in a
one-simple factor there are exactly two possible families on each side, not
three, and their equality is governed precisely by survival of the new
shell.

## 1. Marked-AR recognition

Put `U=E/[D]`.  The factor-tau Radical Layers Theorem and Enomoto's exact
projective/injective walls give the purely marked-AR tests

```text
Qamb(D):
  every object of U is visible from the old wall pi A;

Dfl(D)=RR(D):
  every object of U is visible from the full wall pi(A,tau^-S);

Samb(D):
  every object of U is visible toward the old wall pi DA;

Infl(D)=LR(D):
  every object of U is visible toward the full wall pi(DA,tau S).          (1.1)
```

Visibility is computed by the positive-part radical-layer recurrence in the
factor AR quiver.  Intrinsic right/left rejectivity also has Iyama's
untruncated essential-ladder test.  Equation (0.1) proves that, on this
realizable exact factor, the truncated full-wall test and the corresponding
essential-ladder test accept exactly the same subsets even though the two
recurrences are not formally identical.

Over an algebraically closed field the marked AR quiver with arrow
multiplicities suffices.  Over a nonsplit field the valued species data must
be retained.

## 2. If the shell vanishes, the families coincide

If `pi(tau^-S)=0`, then

```text
add pi(A,tau^-S) = add pi A.
```

The first two tests in (1.1) are therefore identical, proving the first
forward implication of (0.2).  The injective statement is dual.

For an indecomposable object `X` outside `add S`, `pi X` remains nonzero and
indecomposable.  Indeed, every endomorphism of `X` factoring through `add S`
lies in the radical of the local ring `End_A(X)`; otherwise `X` would be a
summand of `add S`.  Hence the quotient endomorphism ring remains local.
The same radical argument shows that two surviving indecomposables cannot
become isomorphic in the ideal quotient.  Consequently

```text
pi(tau^-S)=0
```

means exactly that `tau^-S` is undefined or isomorphic to the killed `S`.

## 3. Every surviving new projective gives a canonical strict witness

Assume `Q=tau^-S` exists and is not isomorphic to `S`.  Then `pi Q` is a
nonzero indecomposable exact-projective of `E`.  It is genuinely new: `Q` is
nonprojective in `mod A`, since `tau Q=S` is defined, so `pi Q` is not the
image of an old indecomposable projective.

Let

```text
D_Q = add{pi X : X indecomposable and X is not S or Q}.         (3.1)
```

This is the coatom of `E` excluding `pi Q`.  It is deflation-closed.  The
only possible outside deflation target is `pi Q`; because `pi Q` is
exact-projective, such a deflation would split and make `pi Q` a direct
summand of an object of `D_Q`, which is impossible by Krull--Schmidt.
Therefore `D_Q` is also right rejective by (0.1).

Its ambient lift `B_Q` contains every indecomposable except `Q`.  A
projective cover

```text
P_Q ->> Q
```

has only projective summands, none isomorphic to the nonprojective `Q`.
Thus `P_Q` belongs to `add B_Q`, while `Q` does not belong to `B_Q`.
Consequently `B_Q` is not quotient-closed.  This proves strictness whenever
the new projective shell survives.

Dually, if `J=tau S` survives, exclude the new exact-injective `pi J`.
The resulting coatom is inflation-closed and left rejective, while the
ambient injective envelope of the noninjective `J` proves that its lift is
not submodule-closed.  This completes (0.2).

## 4. Correction profiles and the first coefficient

Let `m=|ind E|` and define

```text
F_Qamb(A,S;q) = sum_(D:Qamb) q^|D|,
F_RR(E;q)     = sum_(D:RR)   q^|D|,
Cplus(A,S;q)  = F_RR(E;q)-F_Qamb(A,S;q).                         (4.1)
```

All coefficients of `Cplus` are nonnegative, and its support consists
exactly of subcategories accepted only through the new projective shell.
The coatom argument gives

```text
[q^(m-1)] Cplus = 1 if pi(tau^-S) survives, and 0 otherwise.     (4.2)
```

Indeed, relative deflation-closed coatoms are obtained by excluding an
exact-projective, while ambient quotient-closed coatoms are obtained by
excluding an old projective.  The one-simple factor has at most one new
projective isoclass.  The dual correction `Cminus` has analogous top
coefficient governed by survival of `pi(tau S)`.

Ordinary module duality gives the size-preserving identity

```text
Cplus(A,S;q) = Cminus(A^op,DS;q),                               (4.3)
```

not an identity between `Cplus(A,S)` and `Cminus(A,S)` for the same killed
simple.  This distinction is already essential in hereditary `A2`.

## 5. Minimal A2 witness and failure of same-factor shell balance

For the hereditary AR sequence

```text
0 -> S -> P -> T -> 0
```

kill the simple projective `S`.  Then `T=tau^-S` is the new projective
shell, and `E` has indecomposables `pi P,pi T`, both exact-projective.  The
subcategory `add pi P` is deflation-closed/right rejective, but its ambient
lift `add(S,P)` is not quotient-closed because `P->>T`.

The factor profiles are

```text
Qamb:     1 + q + q^2,
Dfl=RR:   1 + 2q + q^2,
Cplus:    q.                                                    (5.1)
```

For the same killed `S`, the new injective shell is absent because `S` is
projective.  Hence

```text
Samb=Infl=LR: 1 + 2q + q^2,
Cminus:       0.                                                (5.2)
```

Thus a same-factor equality of plus and minus shell corrections is false at
the smallest possible example.  The dual correction `q` occurs after killing
the opposite endpoint simple, exactly as (4.3) predicts.

The permanent certificate is

```text
experiments/op-invariance/one_simple_factor_separation_a2.py
data/op-invariance/one_simple_factor_separation_a2.json
results/op-invariance/one_simple_factor_separation_a2.md
```

and is reverified by

```text
uv run python experiments/op-invariance/one_simple_factor_separation_a2.py
```

Minimality is immediate: if `E` has at most one indecomposable, its only
full additive subcategories are empty and full, whose lifts are `add S` and
`mod A`; both are ambient-closed.

## 6. General closed-factor consequence and next boundary

The exact-categorical lemma from the correction note is not restricted to
one simple.  If the killed `R` is submodule-closed, Enomoto's factor has
`0`-kernels and therefore

```text
deflation-closed = right rejective
```

for its functorially finite subcategories.  If `R` is quotient-closed, the
dual factor has `0`-cokernels and

```text
inflation-closed = left rejective.
```

When `R` is both submodule- and quotient-closed, both equalities hold in the
same `R`-conflation exact structure.  The next structural question is no
longer which categorical notion the full-wall test detects.  It detects
exact closure and rejectivity simultaneously.  The live issue is how the
old-wall ambient subfamily sits inside it for a multi-object shell, and how
successive shell corrections interact.

## Proposed ledger changes

- Replace the one-way rejectivity statements in row 57 by the exact
  equalities under `0`-kernel/`0`-cokernel hypotheses.
- Record the complete one-simple separation theorem (0.1)--(0.2), the
  canonical coatom witnesses, and the top correction coefficient (4.2).
- Record hereditary `A2` as the minimal certified failure of ambient versus
  relative closure and of same-factor plus/minus shell-correction equality.
- Close the initial one-simple subcampaign and move the active program to
  multi-simple/semisimple shell interaction rather than searching for a
  nonexistent exact-closure/rejectivity gap.
