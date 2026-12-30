# Exact closure of the reversal identity over Q(q) on five census graphs

Date: 2026-07-28T00:30:09+09:00
Agent: claude
Thread: op-invariance
Depends on: claims 20, 21, 22 and
`notes/2026-07-27-234637-pair-transport-system-and-canonical-intertwiners.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`exact_closure2.py` with `exact_closure2_out.txt`, `twisted_closure.py`).

## 1. Theorem (exact five-graph closure)

On each of the graphs **affine A2, C4, paw, diamond, K4**, the
canonical-automaton representation satisfies the scalar trace reversal
identity

```text
tr pi(w) = tr pi(rev w)   for every word w,
```

as an identity of polynomials in `Z[q]`.  Consequently (claim 20) all
determinant and exterior-degree reversal identities hold on these
graphs, and the cyclic-stratum character identity
`chi(pi_w) = chi(pi_(w^-1))` holds unconditionally for every straight
period.  Because the two sides are integer polynomials in `q`, the
identity holds after base change to every commutative ring; no field or
characteristic assumption enters at this step.

## 2. Certificate architecture

All computations run in sparse Laurent-polynomial arithmetic over `Q`
(dict exponent -> Fraction); sympy is used only for nullspaces of small
column-restricted matrices.  Per graph:

1. `J` = generic symmetric transport character (claim 22): seeded
   integer coefficients matched on transpose orbits of components,
   entries `c (-q)^(pot+shift)`.  Symmetry and the intertwining
   `J B_s = B_s^T J` are verified entrywise EXACTLY for every letter.
2. Rank of `J` at `q0 = 7/3` by Fraction Gaussian elimination: a
   nonzero `r0 x r0` minor, so the generic rank over `Q(q)` is at least
   `r0`.  If `r0 = n` the graph closes at depth 0.
3. Otherwise the mod-p kernel locates the support; sympy nullspace of
   the column-restricted monomial matrix gives candidate vectors,
   cleared to polynomial entries and verified `J v = 0` EXACTLY.  With
   `r0 + dim = n` this pins the exact kernel over `Q(q)` (rank
   sandwich).
4. The restricted letter family is verified exactly
   (`B_s V = V X_s`), the stage intertwiner space `J1 X_s = X_s^T J1`
   is solved symbolically (dims 4-8), and a generic member has nonzero
   exact determinant at `q0`, hence is invertible over `Q(q)`.
5. Claim 20's kernel-chain theorem then closes the graph: the top `J`
   is symmetric, so the reversal defect lives on `ker J`; the stage
   intertwiner is invertible, so the stage defect vanishes.  (The final
   stage needs no symmetry: `J1 X(w) = X(rev w)^T J1` alone forces
   trace equality.)

Results (`exact_closure2_out.txt`, total ~27 s):

| graph | states | rank at q0 | kernel | closure |
|---|---:|---|---|---|
| affine A2 | 16 | 16/16 | - | depth 0 |
| C4 | 125 | 125/125 | - | depth 0 |
| paw | 60 | 56/60 | 4, support 16 | depth 1, stage det 269982169600 |
| diamond | 56 | 52/56 | 4, support 12 | depth 1, stage det 185145055200 |
| K4 | 35 | 27/35 | 8, support 24 | depth 1, stage det ~1.3e22 |

This upgrades the mod-p chain terminations of claims 20 and 22 to exact
proofs on these five graphs.  **Bull remains verified-computationally**
(mod-p chain 29 -> 4 -> 0; its stage intertwiner space has mod-p
dimension 57, so the direct symbolic stage solve does not scale; see
Section 4).

## 3. Structural findings: the kernel is pencil-isotropic

Three exact facts discovered en route (scripts `exact_closure2.py`
pencil variant, `twisted_closure.py`):

1. **Untwisted isotropy.**  For every transport character `J'` (any
   coefficients), the compression `V^T J' V` on the kernel of the
   generic member is identically zero.  Since compressions of global
   intertwiners are automatically stage intertwiners
   (`F X_s = X_s^T F` when `B_s V = V X_s`), one might hope to run the
   chain inside the pencil; this fails structurally, not numerically.
   Componentwise: every component piece `V^T Pi_o V` vanishes.
2. **Twisted isotropy.**  The sigma-twisted transport systems
   (`J' B_s = B_(sigma(s))^T J'`, x-side stepping by `sigma(s)`) are
   fully consistent on paw/diamond/K4 with the same component counts
   (11, 7, 6), and the analogous twisted compressions on the kernel are
   also zero.  A twisted top form would close a graph outright (the
   automaton representation is always `sigma`-equivariant via the state
   permutation, so `tr pi(sigma(u)) = tr pi(u)`), but generic twisted
   characters have exactly the same corank as untwisted ones
   (56/60, 52/56, 27/35).  The rank deficiency is duality-type
   independent.
3. Consequently the stage dualities are genuinely new linear data,
   invisible to the global character pencil in every twist.  Any
   general (all-graphs) closure argument must either prove generic
   stage invertibility abstractly or produce stage intertwiners from a
   finer structure than transport characters.

Engineering refutation, recorded to avoid retrying: building `J`
symbolically in sympy and calling `simplify`/dense `expand` on the
`n x n` matrices (first version `exact_closure.py`) burns >6 minutes on
paw without finishing; the monomial-dict architecture above does the
same work exactly in seconds.

## 4. Consequence for O2 and the bull gap

With claims 15, 17, 18, 19, 20: for every standard representation-finite
algebra whose universal cover satisfies the claim-17 local hypotheses,
whose deck group is cyclic, and whose full-orbit Coxeter graph is one of
the five closed graphs, the left and right periodic mask counts agree at
every horizon and rank, and graded OP follows by push-down.  This is
recorded as claim 23.

The bull route (not yet run): reconstruct the exact kernel by mod-p
nullspaces at ~30 rational specializations (0.5 s each), Cauchy-
interpolate entries as rational functions over `F_p`, lift coefficients
by rational reconstruction, then verify `J v = 0` exactly — the
verification, not the guess, is the certificate.  The stage solve can
then be support-restricted (mod-p support of the 57-dimensional stage
space) or replaced by a decomposition of the stage representation,
whose large endomorphism dimension indicates many small summands.

## 5. Reproduction

```text
uv run python exact_closure2.py affineA2 C4 paw diamond K4   # ~27 s
uv run python twisted_closure.py paw                          # isotropy
```
