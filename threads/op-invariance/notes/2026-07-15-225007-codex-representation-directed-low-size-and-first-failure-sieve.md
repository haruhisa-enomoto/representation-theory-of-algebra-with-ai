Date: 2026-07-15T22:50:07+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: acyclic-branch-interaction
Related strands: common-core-operators, realizable-search

# Representation-directed low-size theorem and first-failure sieve

## Theorem

Let `A` be a basic representation-directed finite-dimensional algebra over an
algebraically closed field, and let `n=|ind A|`.  Put

    D_A(q)=R_Q(A;q)-R_S(A;q).

Then

    D_A(q)=q^5(q+1)H_A(q),          deg H_A <= n-11

for some `H_A(q) in Z[q]`, with the convention that a polynomial of negative
degree is zero.  Consequently:

1. `A` satisfies graded OP whenever `n<=10`;
2. if `n=11`, then `D_A(q)=a q^5(q+1)` for some integer `a`; hence graded OP
   and weak OP are equivalent at the first possible size; and
3. any graded counterexample has at least three almost-split sequences with
   decomposable middle term.

The first two statements are a formal consequence of two already proved and
independently audited thread results.  I checked their hypotheses in the
representation-directed algebraic setting and the deduction below.  Their
correctness status remains `proved/agent`, not `proved/owner-checked`.

## Proof of the divisibility sieve

The universal low-coefficient theorem over an algebraically closed field gives

    [q^i]D_A(q)=0                         for 0 <= i <= 4,
    [q^i]D_A(q)=0                         for n-4 <= i <= n.

Here levels zero through three are Claim 10/29 and level four is Claim 35.
Therefore

    D_A(q)=q^5 E_A(q),                   deg E_A <= n-10.       (2.1)

A representation-directed algebra is representation-finite and its AR quiver
is acyclic.  Over an algebraically closed field all residue division algebras
are the ground field.  The finite-type valuation restriction makes every AR
valuation `(1,1)`, so the AR quiver belongs to the finite acyclic exact
nonempty-mesh tier of the two-shore minus-one theorem.  That theorem gives

    R_Q(A;-1)=R_S(A;-1),

hence `D_A(-1)=0`.  Equation (2.1) gives `E_A(-1)=0`, so the monic polynomial
`q+1` divides `E_A` in `Z[q]`.  This proves

    D_A(q)=q^5(q+1)H_A(q),               deg H_A <= n-11.

If `n<=10`, the degree bound forces `H_A=0`.  If `n=11`, `H_A=a` is constant.
In the latter case

    R_Q(A;1)-R_S(A;1)=D_A(1)=2a,

so weak equality holds exactly when `a=0`, which is also exactly graded
equality.

## Branch-count sieve

In the same algebraic scope, the two-branch AR theorem applies to every
representation-directed algebra with at most two decomposable almost-split
middle terms: algebraic closedness and finite representation type give
multiplicity one, directedness gives acyclicity, the dimension vector supplies
the positive additive function with wall defects, and the remaining exact AR
hypotheses are automatic.  Such an algebra satisfies graded OP.  Therefore a
counterexample must have at least three decomposable almost-split middles.

This condition is necessary but not close to sufficient.  The recorded
hereditary A4 three-branch motif already has `n=10`, so it is covered by the
theorem.  The recorded `n=11` commutative-square three-branch motif also has
`R_Q=R_S`.  It is nevertheless the correct first search boundary: at `n=11`,
any nonzero middle coefficient would simultaneously refute graded and weak OP.

## Campaign consequences

- No realizable counterexample search below `n=11` can contribute new evidence.
- At `n=11`, it suffices to test the single middle difference
  `[q^5]D_A=[q^6]D_A`; a nonzero value is automatically a weak counterexample.
- Beyond `n=11`, the unknown quotient is `H_A`, not an arbitrary discrepancy
  polynomial.  Search and structural arguments should impose both the low-rank
  vanishing and the factor `q+1` from the outset.
- The weak fallback does not simplify the first possible size.  It becomes a
  genuinely weaker target only from `n>=12` onward.

## Evidence used

- Universal levels zero through four: Claims 10, 29, and 35 in `CLAIMS.md`,
  especially
  `2026-07-13-1947-codex-rank4-corank4-consolidated-proof.md` and
  `2026-07-13-2151-codex-simple-corank4-proof.md`.
- Acyclic exact `q=-1` equality:
  `2026-07-15-102655-codex-source-toggle-proof-repair-and-two-shore-minus-one-theorem.md`.
- Algebraically closed valuation-one audit:
  `2026-07-13-0452-codex-valued-corank4-independent-adversarial-audit.md`.
- Two-branch theorem and assembly repair:
  `2026-07-13-0853-codex-at-most-two-branch-op-theorem.md` and
  `2026-07-13-0901-codex-two-branch-assembly-h0-audit.md`.
- First three-branch controls:
  `2026-07-13-1245-codex-three-branch-a5-hs-frontier.md`.

## Proposed ledger changes

1. Add the representation-directed divisibility sieve
   `D_A=q^5(q+1)H_A`, `deg H_A<=n-11`, at `proved/agent`.
2. Record graded OP for every representation-directed algebra over an
   algebraically closed field with at most ten indecomposables.
3. Record that at `n=11` graded OP is equivalent to weak OP, and any
   counterexample must have at least three decomposable almost-split middles.
4. Set the realizable search floor to `n=11` and make the single middle
   coefficient the first exact target.
