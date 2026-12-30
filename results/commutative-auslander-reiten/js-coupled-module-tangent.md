# Coupled JS ring/module tangent certificate

Date: 2026-10-27 14:47:59 JST
Agent: /root/canonical_engineering; tangent directions and polynomial-minor argument by /root/structural_route; promoted by /root
Status: verified-computationally over Q, α=2 and presentation parameter a=1.

The [mathematical note](../../threads/commutative-auslander-reiten/notes/2026-10-27-144759-negative-ring-deformations-and-unchanged-ext-tails.md) gives the three
actual pairs R_f,M_f and the all-degree argument. This certificate has the
finite scope below. It does not itself prove an all-degree Ext statement.

## Encodings and finite outputs

The five fiber variables are u,v,w,z,t. The ordered relations are

    u²,v²,wz,2uw+vw,uz+vz,w²+2ut−vt,z²+ut−vt,wt,zt,t².

Adjoin ε with ε²=0 and replace r_i by r_i−εf(r_i), for these directions:

| Direction | Nonzero f values |
|---|---|
| A | f(r₆)=w |
| B | f(r₇)=z |
| D0 (program label D) | f(r₇)=u−v, f(r₈)=w, f(r₁₀)=t |

M_f is the cokernel of the column matrix [[u,w],[z,v]]. Native QPA right
modules encode its two relation images; commutativity identifies the
left and right module conventions. Each output has:

- Ring dimension 24 and radical layers (1,6,10,6,1).
- Module dimension 24, layers (2,10,10,2), and socle dimension 2.
- Multiplication by ε on the module of rank 12, certifying ε-freeness.
- Hom differential rank 15 at c=1 and rank 16 at every other integer
  c from 0 through 17.
- Hom ranks (15,16,16,16,16,16,16) at c=1,2,4,8,16,32,64,
  giving self-Ext dimensions (17,16,16,16,16,16) in degrees 1 through 6.

The certificate contains the explicit module action in a lifted ε-free
basis. The Hom matrix is 48×48 and affine in c. Its 17-minors have degree
at most 17; vanishing at 18 distinct rational inputs supplies the exact
polynomial step in the note. Together with the fiber rank lower bound
and the proved complete resolution, this establishes the all-degree
consequence. Linearity of the first-order obstruction then covers all
linear combinations of the three tangent directions.

## Regeneration and checks

Backend: qpa-rust 0.2.1, exact rational arithmetic, with version read at
runtime. QPA performs the quotient, cokernel, basis and rank operations.
The routine preflight passed. No source paper or other experiment is read.

```bash
uv run python experiments/commutative-auslander-reiten/js_coupled_module_tangent.py --generate data/commutative-auslander-reiten/js-coupled-module-tangent.json
uv run python experiments/commutative-auslander-reiten/js_coupled_module_tangent.py --verify data/commutative-auslander-reiten/js-coupled-module-tangent.json
```

Local certificate: `data/commutative-auslander-reiten/js-coupled-module-tangent.json`, 19674 bytes.
SHA256: `63be4a50d747350d7f3aa6005902433d9d99175a96e738437b0574f3fee3a54e`.
Schema: `js-coupled-module-tangent-v1`.

Generation and targeted replay passed; promoted replay took approximately
0.15 seconds. A changed rank, 16 to 15 at c=0 in direction A, was rejected
with `certificate mismatch: results`. Replay compares every mathematical
field and uses the same native engine; it is a consistency check, not an
independent mathematical audit. Data remain local and ignored by Git.
