Date: 2026-07-21T14:54:35+09:00
Agent: claude
Type: computation (certified family through r = 4) + conjectured general pattern

# A cover family attaining the optimal dominant dimension `2n-2` at every `n`

## The family

For `r >= 2` and a nonzero scalar `q`, let `B_r` be the `Z_r`-Galois cover
of the (quantum) complete intersection

```text
K<x,y> / (x^{r+1}, y^2, yx - q*xy)
```

for the grading `deg x = 1, deg y = 0 (mod r)`: quiver with vertices
`Z_r`, x-arrows `a_i : i -> i+1` forming an `r`-cycle, y-loops at every
vertex; relations: all length-`(r+1)` x-paths, all squared loops, and the
skew-commutation `(loop at i) a_i = q * a_i (loop at i+1)`.  Let
`M_r = a_0 B_r` (the lift of the cyclic base module `xB`).  Certified
through the Rust QPA port for `r = 2, 3, 4`:

```text
 r   dim B   B selfinj  dim M   Ext-profile of M          phi
 2     12       yes        4    [0,0,2,2] repeating         3
 3     24       yes        6    [0,0,0,0,2,2] repeating     5
 4     40       yes        8    [0,...,0,2,2] (6 zeros)     7
```

so `phi(M_r) = 2r - 1`, saturating the graded-cover cap `phi <= 2r - 1`
(13:51/14:44 notes).  In each case `M_r` is indecomposable and
`C_r = End_{B_r}(B_r + M_r)` is a connected non-self-injective algebra
with `n = r + 1` simple modules and

```text
 r   dim C   simples n   domdim C (certified)   gldim C
 2     22        3              4 = 2n-2        infinite
 3     38        4              6 = 2n-2        infinite
 4     58        5              8 = 2n-2        infinite
```

`domdim` was computed directly on `C_r` by minimal injective resolutions
(bounds 14/16/20), agreeing with Mueller's formula `phi + 1`.  Moreover
`injdim(C_r) = 2r = domdim(C_r)` for `r = 2, 3, 4` (all certified): each `C_r` is a **minimal Auslander--Gorenstein algebra** in
the sense of Iyama--Solberg (arXiv:1608.04179), equivalently
`B_r + M_r` is a `(2r-1)`-precluster-tilting module over the wild
self-injective algebra `B_r` — apparently the first such examples with
non-representation-finite base (their known examples and the
Marczinzik--Owens local example are rep-finite-flavored).
Verified coefficient scope: `r = 2`: chars 0/13/101, `q = 1, 2, 3, 5`;
`r = 3`: char 0 (`q = 2`), char 13 (`q = 1`); `r = 4`: char 0 (`q = 2`).
At `q = 1` the base is the commutative complete intersection
`K[x,y]/(x^{r+1}, y^2)`.

Conjectured general pattern (`open`, looks provable by the graded
bookkeeping of the base CI-module `xB` whose syzygy pair alternates
`(2r, 2)`-dimensionally): for every `r >= 2` the same data gives
`phi = 2r - 1` and `domdim C_r = 2n - 2` at `n = r + 1`.

## Significance

- Attains Marczinzik's optimal monomial/Nakayama bound `2n - 2` at every
  `n` by a mechanism with completely different homological character.
  Novelty sweep (2026-07-21): all previously known attainers are higher
  Auslander (Nakayama) algebras with FINITE `gldim = 2n - 2` over
  representation-finite bases (Hu--Yin arXiv:2208.03464 Prop. 8.1 and
  Thm. 7.1; Madsen--Marczinzik--Zaimi arXiv:1910.04633); `C_r` cannot be
  Morita equivalent to them (the base `e C_r e = B_r` is a Morita
  invariant and is wild, and `gldim C_r` is infinite).  By Erdmann--Holm
  (arXiv:math/0603672) a self-injective algebra with a maximal
  `n`-orthogonal module has all complexity `<= 1`, while `B_r` carries
  complexity-2 modules — so infinite `gldim` is forced: no
  cluster-tilting analogue of the known attainers can exist over these
  bases.  Useful alternative description found in the sweep: `B_r` is the
  `sigma`-twisted trivial extension `T_sigma(N_{r, r+1})` of the
  symmetric Nakayama algebra with `r` simples and Loewy length `r + 1`
  (`sigma` scales arrows by `q`); the closest studied relatives are
  Erdmann's Double Nakayama algebras (arXiv:1511.01418 §4: `Z_r`-covers
  of the q-exterior algebra with a different grading, used for
  tail-vanishing, never for initial windows or dominant dimension).
  Follow-ups before any priority claim: Hu--Yin's rigidity-dimension
  paper (arXiv:2311.12697) and the Iyama--Solberg minimal
  Auslander--Gorenstein framework (arXiv:1608.04179): check whether
  `C_r` satisfies `domdim = injdim = 2r` (`(2r-1)`-precluster-tilting
  candidate).
- Contains, at `r = 2`, the first depth-two-window rigid module over a
  **wild** two-simple self-injective algebra (14:44 note, corrected:
  representation-finite Nakayama instances were known via Hu--Yin), and
  extends it to windows `[1, 2r - 2]` at `r` simples.
- Saturation of the cap at every `r` is strong evidence that the graded
  world cannot exceed `2n - 2`: the refutation hunt for YamDom must use
  non-graded mechanisms.  Conversely, proving the cap as a theorem for a
  class of algebras would establish YamDom-type bounds for that class.

## Reproduction

From `experiments/yamdom-counterexample/dual-regular-window-rust-qpa/`
(spec strings for all three `r` in
`data/yamdom-counterexample/cover-family-optimal-domdim.json`), e.g.
`r = 3`:

```bash
cargo run --release -- rigid 'char=0; depth=14; certify=16; vertices=3; \
arrows=1-2,2-3,3-1,1-1,2-2,3-3; rel=1*abca; rel=1*bcab; rel=1*cabc; \
rel=1*dd; rel=1*ee; rel=1*ff; rel=1*da + -2*ae; rel=1*eb + -2*bf; \
rel=1*fc + -2*cd; u=1*a'
```

## Canonical implications

- Thread record inventory: certified `2n-2` attainment at `n = 3, 4, 5`
  by the new family; record targets are now strictly-beyond-`2n-2`
  values.
- The `open` general-`r` pattern is a natural small proof target; with a
  proof, the family becomes a clean theorem (candidate for the paper
  discussed with the owner if novelty holds).
