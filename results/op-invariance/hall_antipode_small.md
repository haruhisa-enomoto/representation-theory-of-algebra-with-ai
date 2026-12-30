# Small hereditary Hall-antipode calculation

Date: `2026-07-11T17:02:25+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/hall_antipode_small.py --fields 2,3`

Convention: Xiao/Green twisted Takeuchi formula with top-to-bottom flag factors and Euler weight `q^(sum_{i<j}<dim Mi,dim Mj>)`.  Right modules for `1 -> 2` and `1 -> 2 <- 3`.  Coefficients are exact rational numbers.

The exact general-`q` formulas checked by every requested field are:

```text
A2: Sbar[u_(a+b)] = q^-1 (u_x + u_(a+b))
A2: Sbar[u_x]     = q^-1 ((q-1)u_(a+b) - u_x)
A3: Sbar[u_t]     = q^-2 (-u_t + (q-1)(u_(c+x)+u_(a+y))
                           - (q-1)^2 u_(a+b+c))
A3: Sbar[u_(x+y)] = q^-2 (u_(x+y)
                           - (q-1)(u_(b+t)+u_(b+c+x)+u_(a+b+y))
                           + (q-1)(q^2-1)u_(a+2b+c))
```

Here `Sbar` is the module-basis coefficient part.  In the standard extended twisted Hall algebra, every displayed expansion has the common left factor `K_{-dim(source)}`.

## GF(2)

- `A2 S^t([a+b]) = {'x': '1/2', 'a+b': '1/2'}`
  (untwisted: `{'x': '1', 'a+b': '1'}`)
- `A2 S^t([x]) = {'x': '-1/2', 'a+b': '1/2'}`
  (untwisted: `{'a+b': '1'}`)
- `A3 S^t([x]) = {'x': '-1/2', 'a+b': '1/2'}`
  (untwisted: `{'a+b': '1'}`)
- `A3 S^t([y]) = {'y': '-1/2', 'b+c': '1/2'}`
  (untwisted: `{'b+c': '1'}`)
- `A3 S^t([t]) = {'t': '-1/4', 'c+x': '1/4', 'a+y': '1/4', 'a+b+c': '-1/4'}`
  (untwisted: `{'a+b+c': '-1'}`)
- `A3 S^t([x+y]) = {'x+y': '1/4', 'b+t': '-1/4', 'b+c+x': '-1/4', 'a+b+y': '-1/4', 'a+2b+c': '3/4'}`
  (untwisted: `{'x+y': '-1', 'b+t': '-1', 'a+2b+c': '3'}`)

## GF(3)

- `A2 S^t([a+b]) = {'x': '1/3', 'a+b': '1/3'}`
  (untwisted: `{'x': '1', 'a+b': '1'}`)
- `A2 S^t([x]) = {'x': '-1/3', 'a+b': '2/3'}`
  (untwisted: `{'x': '1', 'a+b': '2'}`)
- `A3 S^t([x]) = {'x': '-1/3', 'a+b': '2/3'}`
  (untwisted: `{'x': '1', 'a+b': '2'}`)
- `A3 S^t([y]) = {'y': '-1/3', 'b+c': '2/3'}`
  (untwisted: `{'y': '1', 'b+c': '2'}`)
- `A3 S^t([t]) = {'t': '-1/9', 'c+x': '2/9', 'a+y': '2/9', 'a+b+c': '-4/9'}`
  (untwisted: `{'t': '-1', 'c+x': '-2', 'a+y': '-2', 'a+b+c': '-4'}`)
- `A3 S^t([x+y]) = {'x+y': '1/9', 'b+t': '-2/9', 'b+c+x': '-2/9', 'a+b+y': '-2/9', 'a+2b+c': '16/9'}`
  (untwisted: `{'x+y': '-7', 'b+t': '-6', 'b+c+x': '2', 'a+b+y': '2', 'a+2b+c': '16'}`)

## Coordinate support conclusions

For A2, the quotient-closed coordinate set `{a,b}` has degree `(1,1)` line spanned by `[a+b]`; its final twisted antipode has nonzero `[x]` coefficient.  For A3, the mandatory coordinate set `{a,c,x,y,t}` omits `b`, and its degree `(1,2,1)` line is spanned by `[x+y]`; the final antipode has nonzero coefficients on modules with a `b` summand, including `[b+t]`.  These are final summed coefficients, not uncancelled intermediate flag terms.
