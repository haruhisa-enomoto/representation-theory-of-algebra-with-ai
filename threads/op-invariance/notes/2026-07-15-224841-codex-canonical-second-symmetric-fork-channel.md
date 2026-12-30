Date: 2026-07-15T22:48:41+09:00
Agent: codex
Type: computation
Campaign: representation-directed-op-algebraically-closed
Strand: common-core-operators
Related strands: acyclic-branch-interaction

# A canonical second-symmetric fork channel repairs the crossing control

## Outcome

The representation-labelled common-core operator previously repaired the
crossing control only after choosing one quadratic fork label by inspection.
That choice can now be removed.  Sum every quadratic fork feature with
coefficient one on each shore.  This uniform, relabelling-invariant update has
full filtered rank on all three exact controls:

| control | relative dimension | linear rank | all-fork rank |
|---|---:|---:|---:|
| crossing `7961` | 19 | 18 | 19 |
| loop with two exits `1991` | 7 | 7 | 7 |
| mixed hereditary D5 `519186` | 41 | 41 | 41 |

Every square full-rank block has an explicitly checked two-sided inverse over
`F_1000003`.  Hence the resulting relative operators satisfy the finite-core
partial-inverse equations `XY=p` and `YX=q` on these controls.

This is a finite-control theorem and mechanism discriminator, not a proof of
OP for representation-directed algebras.

## Canonical quadratic feature

Use the notation of the representation-labelled tensor-channel experiment.
For a Q-state `A`, prefix label `x`, and middle vertex `m`, put

    a_{x,m}(A) = (dim (L_A J_x)(s,m))_s.

Define the top-centred Q-feature

    Phi_Q(A) = sum_{x,m} e_2(a_{x,m}(A))
               - sum_{x,m} e_2(a_{x,m}(top)),

where `e_2(z_1,...,z_r)=sum_{i<j} z_i z_j`.  Dually, for an S-state `B`,
let

    b_{y,m}(B) = (dim (J_y R_B)(m,t))_t

and define

    Phi_S(B) = sum_{y,m} e_2(b_{y,m}(B))
               - sum_{y,m} e_2(b_{y,m}(top)).

Thus every unordered pair of distinct source blocks, respectively target
blocks, occurs exactly once.  No coefficient or label is fitted to a control.
The corrected block is the linear tensor-channel block plus the outer product
`Phi_Q Phi_S^T`.

## Exact crossing certificate

The only deficient linear block occurs at kept-set rank five.  Its six Q-states
are

    [6424, 6920, 6928, 7432, 7440, 7936]

and its six S-states are

    [1561, 2585, 3097, 4633, 5145, 6169].

The linear block has rank five.  A left relation and a right relation are

    ell = [1,-1,0,0,-1,1],
    r   = [1,0,-1,-1,0,1].

On these ordered state sets the coefficient-one totals are

    Phi_Q = [-6,-6,-6,-6,-6,-5],
    Phi_S = [-5,-6,-6,-6,-6,-6].

Consequently `ell Phi_Q = 1` and `Phi_S^T r = 1`.  The elementary rank-one
update criterion therefore raises the rank from five to six: if a square
matrix `M` has corank one with left and right nullvectors `ell,r`, then
`M+uv^T` is nonsingular exactly when both `ell u` and `v^T r` are nonzero.
The resulting determinant is also nonzero modulo `1000003`, and the computed
inverse passes both multiplication checks.

The individual-pair audit is sharper.  Of the seven nonzero Q fork labels,
exactly `(x,m,s_1,s_2)=(0,0,3,4)` pairs nontrivially with `ell`, with pairing
one.  Of the seven nonzero S fork labels, exactly
`(y,m,t_1,t_2)=(8,8,11,12)` pairs nontrivially with `r`, again with pairing
one.  All other fork terms are invisible to the missing rectangle relation.
Thus the all-fork sum succeeds because it contains the unique joint-branch
minor on each shore; coefficient-one summation neither cancels nor rescales
that detector.

## Interpretation and remaining gate

The missing crossing direction is not detected by any linear sum of the
unreduced labelled blocks, but it is detected by a second elementary symmetric
function of the block-dimension vector.  Equivalently, it is a two-branch
minor: precisely the kind of datum lost when the two branches are contracted
separately.

What remains open is structural rather than a normalization problem.  One
must:

1. derive `Phi_Q` and `Phi_S` as a categorical boundary, determinant-line, or
   exterior-square term attached to an AR mesh;
2. replace the independently specialized linear-channel coefficients by a
   universal construction; and
3. prove that the combined operator has filtered partial inverses on every
   representation-directed common core.

The first item is now a precise target: explain why the second elementary
symmetric sum, with coefficient one, is forced by branch-joint assembly.

## Reproduction

- Script:
  `experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
- Command:
  `bash tools/uv-run python experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
- Certificate:
  `data/op-invariance/representation_labelled_tensor_channel_operator.json`
- Human-readable result:
  `results/op-invariance/representation_labelled_tensor_channel_operator.md`
- Recorded run: `2026-07-15T22:47:33+09:00`

## Proposed ledger changes

1. Extend the representation-labelled channel checkpoint by recording that the
   crossing-specific quadratic label selection is eliminated: the canonical
   coefficient-one second-symmetric fork sum repairs the crossing and preserves
   the two controls.
2. Replace the old empirical-label gate by the structural gate of deriving the
   all-fork `e_2` term from AR branch-joint assembly and constructing universal
   linear coefficients.
3. Keep the claim at `verified-computationally` on the three named exact cores;
   do not promote it to a general OP theorem.
