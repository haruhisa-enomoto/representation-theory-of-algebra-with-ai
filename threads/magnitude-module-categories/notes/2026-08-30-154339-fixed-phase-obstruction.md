# The fixed three-mesh phase table is not universal

Date: 2026-08-30T15:43:39+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note tests the fixed 25-state potential of Claim 47 outside its recorded
748-state scope.  It gives a representation-finite radical-square-zero
algebra for which the fixed phase-shift inequality fails, while every actual
transport interval inequality succeeds.  The computation is
`verified-computationally`; the representation-finiteness and magnitude are
also independently identified by the separated-quiver theorem.

The result refutes only the universality of the particular phase table.  It
does not refute Claim 46's conditional combinatorial lemma, Claim 45's finite
census, the tau-orbit interval target, or the magnitude conjecture.

## 1. The algebra

Let `A=kQ/J^2`, where `Q` has vertices `0,1,2,3`, has one arrow in each
direction between `0` and each of `1,2,3`, and no other arrows.  Thus every
path of length two is zero.  Its separated quiver is a disjoint union of two
`D4` quivers.  Hence `A` is representation-finite by the radical-square-zero
separated-quiver criterion.

For this algebra the radical-square-zero formula also gives

```text
Magnitude(A-mod)
  = 4 + 2(6-4-1)
  = 6,
```

because the Coxeter number of `D4` is six.  The source statement and formula
are in `references/items/arxiv/2607.07555v1/source/magnitude.tex`, lines
1002--1028.

## 2. Exact terminal certificate

Over `GF(2)`, exact uncapped QPA knitting produces 20 indecomposable right
modules and one terminal state.  Its numerical data are

```text
AR vertices       20
irreducible arrows 30
meshes             16
chi                 6
rank                4
surplus             2
projective-injectives 0
```

There is one linear three-arm block, with type word, gap word, and surplus

```text
(03,33,00,03),
(0,3,0),
2.
```

Every contiguous gap interval satisfies

```text
sum_(i=a)^b d_i >= b-a.
```

However, the fixed potential of Claim 47 assigns phase zero to both the
source triple `(03,33,00)` and the target triple `(33,00,03)`.  At the last
gap the claimed shift inequality becomes

```text
0 >= 1+0-0,
```

which is false.  The verifier asserts every displayed count, the unique
block, absence of interval failures, and this unique phase-table failure.

Exact command:

```text
uv run python \
  experiments/magnitude-module-categories/verify_rsz_phase_obstruction.py \
  --output data/magnitude-module-categories/rsz-phase-obstruction.json
```

Conventions: QPA Python binding (source-faithful Rust port), right modules,
`GF(2)`, and left-to-right path composition.

## 3. Corrected combinatorial target

The gap word `(0,3,0)` explains the failure.  A first zero creates a one-unit
deficit, the middle gap `3` more than discharges it, and the final zero is
therefore legal.  A phase read only from the latest triple of mesh types has
forgotten that reserve.

For an arbitrary nonnegative gap word, put

```text
C_0=0,
C_t=sum_(i=1)^t(d_i-1),
r_t=max_(0<=s<=t) C_s-C_t.
```

Then all transport interval inequalities hold exactly when `r_t<=1` for
every `t`, and

```text
r_(t+1)=max(0,r_t+1-d_(t+1)).
```

Thus a zero gap is allowed precisely when the incoming reserve is zero; it
stores one unit of deficit, while a gap at least two discharges that unit.
Equivalently, the whole interval theorem says simply:

```text
between every two consecutive zero entries in the gap word,
at least one intervening gap is at least two.                 (Z10Z)
```

Indeed, put `w_i=d_i-1`.  If `(Z10Z)` holds, any interval containing `z`
zero entries contains at least `z-1` positive units between consecutive
zeros, so its total weight is at least `-z+(z-1)=-1`.  Conversely, if
`(Z10Z)` fails, the interval from one zero to the next has word
`0,1,...,1,0` and total weight `-2`.  This proves the equivalence with every
interval inequality.

This is an equivalent-strength combinatorial reformulation, not a proof of
the interval theorem.  It identifies the genuine representation-theoretic
task: use the boundary-free persistence at a zero gap from Claim 48 and
Brenner's no-hook mechanism to show that every stored zero is discharged
before the next zero.

## Canonical implications

- Add the exact obstruction as Claim 49.
- Retain Claim 47 only as its explicitly bounded census; remove the fixed
  phase table as a universal theorem target.
- Strengthen Claim 48: a zero gap has no projective or injective middle
  occurrence, so all three arms continue with persistent orientation.
- Replace the four-mesh phase task by a reserve-carrying no-hook proof of the
  full interval inequality.
