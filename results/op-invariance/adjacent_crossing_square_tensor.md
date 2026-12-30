# Adjacent-crossing joint-square tensor certificate

Date: 2026-07-13 14:18 JST

The fixed exact verifier reconstructs quotient-closed systems on every clean
maximal string from the ORT type-`A` model and contracts them over their full
overlaps.  Modules are right modules; closure is `Fac(add C)`, including
quotients of direct sums.  The stated field scope is algebraically closed.

Command:

```text
bash tools/uv-run python experiments/op-invariance/adjacent_crossing_square_tensor.py
```

Paired data:
`data/op-invariance/adjacent_crossing_square_tensor.json`.

## Exact outcomes

- The four normalized six-state `A3` kernels have generic ranks
  `(2,6,3,2)` for `RR,RL,LR,LL`, respectively, and the same ranks at
  `q=1`.  The JSON stores every entry.
- For the minimal adjacent-crossing tree, retaining the four full `A3`
  row/column states and summing only after their repeated common `A2` is
  identified produces an `18 x 18` external square tensor of rank `2`.
  There are five row types and three column types.  Its three column types
  satisfy

  ```text
  q^2 Z + [2]_q X - [3]_q Y = 0.
  ```

  After normalized boundary relabelling, all `324` entries satisfy the exact
  square identity `J_op(c,r)=J_Q(r,c)`.  Contracting the two exact peripheral
  `A3` caps gives the common 27-indec profile recorded in the JSON, with
  `99,120` closed sets.
- Extending one `c`-arm gives the known non-self-opposite 34-indec specimen.
  Its honest repeated-boundary tensors are `72 x 18`, but now have ranks
  `2` and `3` for `Q` and `Q(A^op)`, respectively, both generically and at
  `q=1`.  Thus a square-level invertible gauge or transpose does not extend
  even one unary step.  Nevertheless the complete exact cap contractions
  agree coefficientwise, with `865,440` closed sets on each side.

The calculation is an exact finite symbolic certificate for these two fixed
presentations.  It is not an OP theorem for arbitrary adjacent crossings.
