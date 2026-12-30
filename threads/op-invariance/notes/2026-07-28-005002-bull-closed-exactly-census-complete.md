# Bull closed exactly at depth 2; the six-graph census is fully proved

Date: 2026-07-28T00:50:02+09:00
Agent: claude
Thread: op-invariance
Depends on: claims 20, 22, 23 and
`notes/2026-07-28-003009-exact-five-graph-closure-over-qq.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`bull_exact.py`, `bull_stage.py`, `bull_close2.py` with
`bull_close2_out.txt`, kernel data `bull_kernel.pkl`).

## 1. Result

The scalar trace reversal identity `tr pi(w) = tr pi(rev w)` holds for
every word on the **bull** graph as an identity in `Z[q]`.  With the
five graphs of the previous note, **all six census graphs are now
closed exactly**: affine A2, C4 (depth 0), paw, diamond, K4 (depth 1),
bull (depth 2).  Claim 23 is upgraded accordingly: every
verified-computationally chain of claims 20/22 is now a proof.

## 2. Bull certificate chain

Bull's stage-1 intertwiner space has mod-p dimension 57 (41 symmetric),
so the direct symbolic stage solve that worked at dims 4-8 does not
scale.  The closure instead reconstructs each object from mod-p samples
at ~24-40 rational `q`-values (RREF with a fixed pivot order, Cauchy
interpolation of every entry as a rational function over `F_p`, Wang
rational lifting), then **verifies exactly** in Laurent-polynomial
arithmetic over `Q`.  Only the verifications carry proof weight:

1. Top `J` (claim-22 generic symmetric character, seed 20260727):
   intertwining verified entrywise for all 5 letters; rank 207 at
   `q = 7/3` (nonzero minor); 29 candidate kernel vectors (119 nonzero
   cells, all entries rational functions of degree at most 2) verified
   `J v = 0` over `Q(q)`; sandwich `207 + 29 = 236` pins the kernel.
2. Stage-1 rep: RREF normalization makes the free rows of the kernel
   basis diagonal (`v_j[f_i] = d_j delta_ij`), so `X_s = diag(d)^-1 Y_s`
   with `Y_s[i][j] = (B_s v_j)[f_i]` polynomial, and membership
   `D (B_s v_j) = sum_i Y_s[i][j] (D/d_i) v_i` is a verified polynomial
   identity (`D = lcm(d)`; only two `d_j` are non-constant, degree 2).
3. Stage-1 intertwiner: the symmetric member `J1 = diag(d) M1 diag(d)`
   with `M1` reconstructed from the canonical member of the mod-p
   solution space (fixed free-cell values, 152 cells, degree at most 4)
   and verified exactly:
   `d_i (M1 Y_s)[i,j] = (Y_s^T M1)[i,j] d_j` for all letters; `M1`
   symmetric by construction.  Rank 25 at `q0`; the invariant subspace
   is `ker J1 = diag(d)^-1 ker M1` (a first attempt that descended to
   `ker M1` itself fails membership — the scaling matters); 4 exact
   kernel vectors verified, sandwich `25 + 4 = 29`.
4. Stage-2 rep on `ker J1` verified exactly (`X_s W = W Z_s`), stage-2
   intertwiner solved symbolically (6 free parameters), generic member
   determinant `6098933435728/9 != 0` at `q = 7/3`, hence invertible
   over `Q(q)`.  Claim 20's chain closes bull at depth 2.

Total runtime ~8 s (`uv run python bull_exact.py 40` then
`uv run python bull_close2.py 24`).

## 3. The kernel is canonical: common kernel of the component pieces

New structural theorem-shape, tested mod p at a generic specialization:
let `Pi_o` be the single-component characters (claim 22 basis).  Each
`Pi_o` is itself an intertwiner, so `K0 = cap_o ker Pi_o` is a
`B_s`-invariant subspace defined with no generic coefficients.  Measured
dimensions of `K0` against the generic kernel:

| graph | dim K0 | generic kernel |
|---|---:|---:|
| paw | 4 | 4 |
| diamond | 4 | 4 |
| K4 | 8 | 8 |
| bull | 28 | 29 |

On paw, diamond, K4 the generic kernel IS the canonical common kernel
(inclusion `K0 <= ker J(c)` always; equal dimension pins it).  This
explains the pencil isotropy of the previous note completely:
`Pi_o V = 0` makes `V^T J' V = 0` trivial for every pencil member.  On
bull there is exactly one extra kernel direction beyond `K0` — the
generic member degenerates one dimension more than the common kernel
forces, a determinantal identity of the pencil worth understanding
before attempting the general termination proof.  The near-constancy of
kernel entries in `q` (degree at most 2 on bull, constants on the
others) is consistent with the canonical description.

## 4. Consequences

The claim-23 weak OP theorem now covers all six census graphs: graded
OP holds for every standard representation-finite algebra whose
universal cover satisfies the claim-17 hypotheses with cyclic deck
group and full-orbit Coxeter graph among affine A2, C4, paw, diamond,
K4, bull.  The remaining O2 gap is graphs outside the census; the
canonical-kernel description of Section 3 is the new handle for a
general termination argument, and the reconstruct-and-verify method
scales to any individual graph an application needs.

## 5. Reproduction

```text
uv run python bull_exact.py 40     # kernel certificate, ~36 s
uv run python bull_close2.py 24    # stages, ~8 s
uv run python exact_closure2.py affineA2 C4 paw diamond K4   # ~27 s
```
