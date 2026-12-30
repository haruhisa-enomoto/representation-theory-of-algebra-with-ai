# Single-mesh length data cannot carry the tau reserve

Date: 2026-08-30T16:23:35+09:00

Agent: Codex (GPT-5.6)

## Scope and status

After Claim 49 refuted the fixed type-triple phase, this note tests whether
the missing binary reserve can instead be read from the complete
composition-length profile of one three-arm mesh.  Two hereditary `D5`
orientations force opposite phase values on the same profile.  The result is
`verified-computationally` and closes this particular local-potential route.

It does not refute the interval inequality, a phase using genuinely global
strand ancestry, or a direct no-hook proof.

## 1. The required phase inequality

For a block with gaps `d_i`, a binary phase on its meshes would prove every
interval inequality if

```text
d_i >= 1+h_i-h_(i+1).                                  (1)
```

Indeed, summing `(1)` over any interval with `r` transitions gives at least
`r+h_a-h_(b+1)>=r-1`.  At a zero gap, `(1)` forces

```text
h_i=0,             h_(i+1)=1.                          (2)
```

Thus a universal one-mesh phase must distinguish the two sides of every
zero transition.

## 2. Two hereditary D5 orientations

Use the `D5` graph with edges

```text
(0,2), (1,2), (2,3), (3,4).
```

Compare the orientations

```text
mask 0: 0->2, 1->2, 2->3, 3->4,
mask 3: 2->0, 2->1, 2->3, 3->4.
```

Both path algebras are representation-finite by Gabriel's theorem.  Over
`GF(2)`, exact uncapped QPA knitting gives 20 indecomposable right modules in
each case and a unique terminal state.

For a three-arm mesh ending at `X`, define its unordered length signature by

```text
sigma(X)=((p_X,q_X), length(tau X), length(X),
          sorted multiset of the three middle lengths).
```

Both orientations contain a mesh with

```text
sigma=((0,2),7,5,(3,3,6)).                              (3)
```

In mask 0 the unique block is

```text
types (02,02,23),       gaps (2,0).
```

The mesh `(3)` is the middle mesh, hence the left endpoint of the zero gap.
Equation `(2)` forces its phase to be zero.  In mask 3 the unique block is

```text
types (00,02,03),       gaps (0,2).
```

The same signature `(3)` is again the middle mesh, now the right endpoint of
the zero gap.  Equation `(2)` forces its phase to be one.  No function of the
single-mesh signature can satisfy `(1)` in both hereditary algebras.

Every contiguous interval inequality succeeds in both blocks, so this is an
obstruction to the proposed proof mechanism, not to the transport theorem.

## 3. Exact verification and consequence

The durable verifier asserts the module counts, the two block words, the
identical signature, its two forced positions, and absence of interval
failures.  Exact command:

```text
uv run python \
  experiments/magnitude-module-categories/verify_length_signature_phase_obstruction.py \
  --output data/magnitude-module-categories/length-signature-phase-obstruction.json
```

Conventions: QPA Python binding (source-faithful Rust port), right modules,
`GF(2)`, left-to-right path composition, and uncapped knitting.

The central-slope phase `1_(length(X)>length(tau X))` is a special case and
is therefore refuted as well.  More importantly, even the full unordered
one-mesh length profile forgets whether the current zero deficit has already
been stored.  The remaining admissible route must retain history: direct
sectional packet ancestry, fixed-charge strand order, or another genuinely
global invariant.  Brenner's composition-length no-hook remark remains
relevant as a propagation theorem inside such a global construction, but it
does not by itself manufacture a local phase.

## Canonical implications

- Add the exact obstruction as Claim 51.
- Remove single-mesh composition-length phases from the active route.
- Return to a global sectional-branching or fixed-charge-strand proof of the
  mono-prefix and epi-suffix balances in Claim 45.

