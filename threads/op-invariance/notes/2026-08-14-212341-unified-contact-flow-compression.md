Date: 2026-08-14T21:23:41+09:00
Agent: Codex
Type: proof-compression checkpoint
Campaign: computer-assisted cosize-proof compression

# Unified contact flow and the exact marked-blocker table

## Outcome

The long distinct-orbit and repeated-orbit counts in
`paper/op_conjecture/four-ladders-count.tex` admit a common proof architecture.
The unbounded part is one short decorated-contact telescoping lemma.  The local
incoming-blocker classification is finite and is now part of the exact R1--R8
four-support certificate.

The resulting architecture can replace most of the present proofs of
`lem:alternative-contact-rectangle` and `lem:alternative-self-contact`.  This
note does not edit the manuscript.

Evidence status: the contact telescoping and diagonal reassembly below are
`proved/agent`; the marked local table is `verified-computationally` over the
complete R1--R8 four-vertex over-approximation, with an independent verifier.

## 1. Raw contact balance does not require distinct orbits

Let `H=(y_0,...,y_L)` be a chain sigma-orbit and let
`C=(x_0,...,x_M)` be another chain orbit.  Retain the occurrence indices and
put

```text
zeta(f,e)=[x_f=y_e].
```

Translation and its injectivity give

```text
zeta(f+2,e+2)=zeta(f,e)
```

whenever both cells exist.  In the interior contact rectangle, the nonzero
cells are therefore disjoint paths under the square shift.  The injective and
projective wall zeros force every path to have one southwest endpoint and one
northeast endpoint.  The southwest endpoints are exactly the reversed-side
raw signed channels, and the northeast endpoints are exactly the
quotient-side raw signed channels.  Thus

```text
U_Q(H,C)=U_S(H,C).                                      (1.1)
```

Crucially, this proof never uses `C!=H`.  The occurrence labels keep different
contacts separate even when `C=H` or a vertex repeats.  The same cyclic shift
proves (1.1) when `C` is cyclic.  Lengths three and four are the two finite
overlap tables already displayed in the manuscript; the square shift verifies
them directly.

Consequently the arbitrary-length mathematical content should remain as a
short telescoping lemma.  It is not appropriate to replace (1.1) by bounded
enumeration: its one-path-one-endpoint proof is shorter and proves all orbit
lengths at once.

## 2. Exact marked-blocker certificate

Fix an induced projective-end hook `(P,u,b)` on three vertices and a fourth
nonprojective vertex `z`.  Mark a preliminary exit `u->z` or `b->z`, before
excluding `z->u` and `z->b`.

The generator now exhausts every marked exit in every terminating rooted
R1--R8 decorated four-vertex pattern.  The 528 labelled marked exits split as
follows:

| outcome | labelled occurrences |
|---|---:|
| survives | 384 |
| fixed return `u<->z` | 48 |
| diagonal return, necessarily `tau z=u` | 72 |
| row T | 24 |

There are no multiple exits, multiple blockers, returns at `b`, transitive
bypasses, nonstandard nonsectional triangles, or unclassified states.  Every
fixed return has a tau-fixed member.

This is stronger than separately discussing the four formal blocker shapes.
It proves, inside the complete R1--R8 over-approximation, that every excluded
preliminary term is exactly one of

```text
fixed return, diagonal return, or T.                    (2.1)
```

The diagonal outcome is precisely the sector `C=H`; hence for `C!=H`, (2.1)
reduces to fixed return or T.

The discovery command is

```text
PYTHONPYCACHEPREFIX=/tmp/op-cosize-pycache \
bash tools/uv-run python \
  experiments/op-invariance/cyclic_hook_law_constrained_check.py \
  --contact-blocker-audit --write-current-certificate
```

The independent verifier is

```text
PYTHONPYCACHEPREFIX=/tmp/op-cosize-pycache \
bash tools/uv-run python \
  experiments/op-invariance/verify_four_support_ft_certificate.py
```

The permanent aggregate certificate is
`data/op-invariance/four_support_ft_exact_v1.json`, summarized in
`results/op-invariance/four_support_ft_exact_v1.md`.

## 3. Distinct orbit reassembly

For `C!=H`, let `R^fix_x(H,C)` count the fixed returns.  The marked table gives

```text
e_x(H,C)+T_x(H,C)=U_x(H,C)-R^fix_x(H,C).                (3.1)
```

Successive sigma-translates take a fixed return at one wall to the fixed
return at the other wall.  For even `L` this is a bijection; for odd `L` the
two-cycle wall obstruction makes both sides zero.  The length-three and
length-four overlaps are the same finite wall table.  Therefore

```text
R^fix_Q(H,C)=R^fix_S(H,C).                              (3.2)
```

Equations (1.1)--(3.2) prove the current distinct-orbit lemma.  The machine
table replaces the manuscript's long cases (i)--(iv), while the short human
argument (3.2) remains.

## 4. The diagonal sector without period/offset formulas

Now put `C=H` and assume `L>=5`.  Let `c_x(H)` be the number of physical
`m_4` terms and let `r_x(H)` be the number of preliminary physical `m_3`
terms on side `x`.  Reading the diagonal contact boundary gives

```text
U_x(H,H)=c_x(H)+r_x(H).                                 (4.1)
```

This is an occurrencewise statement: all off-diagonal contacts are literal
physical terms, and the unique wall overlap cancels the `m_1` occurrence
against its adjacent `m_4` occurrence.  Repeated bare vertices cause no
identification because the two occurrence indices are retained.

At either wall, `m_1=1` and `m_2=0`.  Let `delta_x` indicate whether the
exceptional preliminary self-exit is blocked.  Then

```text
m_3=r_x-delta_x,        m_4=c_x,
B_x=1-delta_x.
```

The last identity is local: the same wall arrow either blocks the exceptional
self-exit or supplies the consecutive second hook, but not both.  Therefore

```text
e_x(H,H)-B_x(H)
 = -1+(r_x-delta_x)+c_x-(1-delta_x)
 = U_x(H,H)-2.                                         (4.2)
```

Combining (4.2) with the raw balance (1.1) proves the repeated-orbit lemma.
No classification of the two parity rails by an arbitrary period `p` or
offset `k` is needed.  Those formulas compute `c_x` and `r_x` separately,
whereas (4.2) only needs their sum, which is already the contact flux.

The short diagonal rows remain finite: direct substitution gives `-1` for
`L=3` and `0` for `L=4` on both sides; `L<=2` has no contribution.  These
belong in the finite channel certificate rather than in the unbounded
argument.

## 5. Expected manuscript compression

Subject to an owner-authorized later paper edit, the present proof architecture
can be shortened in two independent places:

1. `four-ladders.tex`, approximately lines 439--644: replace the hookless
   four-support and double-hook case analyses by the exact
   hook/double-hook/F/T certificate.
2. `four-ladders-count.tex`, approximately lines 211--415 and 437--550:
   replace the distinct-orbit blocker cases and the period/offset self-orbit
   calculation by Sections 1--4 above.

The second replacement removes roughly 250 TeX source lines; together with
the first certificate it removes roughly 450--500 lines of the hardest case
analysis.  The exact PDF-page saving depends on final exposition, but a total
reduction of about five to seven manuscript pages is realistic.

The cyclic-hook and fixed-configuration arguments should remain human.  They
are already short conceptual orbit-shift proofs.  Likewise the raw contact
telescoping lemma should remain human because a bounded computation would be
strictly weaker than its one-line arbitrary-length mechanism.
