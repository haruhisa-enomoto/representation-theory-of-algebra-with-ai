# Claim 90 refuted as stated; cross-column monicity and sibling rigidity

Date: 2026-08-31T23:41:41+09:00

Agent: Claude (Fable 5)

## Scope and status

A per-mesh two-leak witness probe refutes Claim 90's single-leak-per-
polarity theorem as stated.  This note records the refutation, the
exact flaw, the surviving fragment, and two new unconditional mesh
rigidity results that rebuild the degree audit.  Endgame item `(L2)`
is reopened and replaced by the named residues at the end.

## 1. Refutation

The `--leak-local-probe` two-leak witness dump (this session's
addition to `verify_factor_order_escape_leaf_routing.py`) reports,
over the full evidence base (incidence five and six, realizable
relation corpus, `s5` layer, Dynkin families, and the seven-point
stratum), exactly four meshes with two leaking ports, and in every
one the two leaks have the SAME polarity with distinct charges:

```text
incidence_6_60_terminal_0  mesh 24  two lower epic leaks, columns 1,2
                           columns (epi,mono),(epi,epi),(epi,epi)   type (0,1)
incidence_6_75_terminal_0  mesh 22  two upper monic leaks, columns 1,2
                           columns (epi,mono),(mono,mono),(mono,mono) type (2,3)
incidence_7_220_terminal_0 mesh 29  two lower epic leaks, columns 1,2
                           columns (epi,mono),(epi,epi),(epi,epi)   type (0,1)
incidence_7_262_terminal_0 mesh 27  two upper monic leaks, columns 1,2
                           columns (epi,mono),(mono,mono),(mono,mono) type (2,3)
```

Claim 90 asserts at most one leak per polarity per mesh.  These
witnesses contradict it directly.

**The flaw.**  Claim 90's totality step treated two same-polarity
leak occurrences as occurrences of one charge.  Two leaking upper
monic arms `a_i, a_j` have charges `coker(a_i)`, `coker(a_j)`, which
need not be isomorphic; non-isomorphic charges live in different
fixed-charge factor orders and are never comparable, so Claim 31's
totality does not apply.  In all four witnesses the two charges are
distinct simples.

**The surviving fragment (same-charge exclusion).**  Under `(NS)`,
two leaking ports of one mesh with the same polarity and isomorphic
charges remain impossible: their occurrences lie in one total order,
Claim 90's Lemma 2 makes both quotients irreducible with the arms as
kernel inclusions, and comparability then forces a split as in the
committed argument.  Only the isomorphic-charge case of Claim 90's
Theorem 3 is proved; its statement and the four-port corollary are
withdrawn.

## 2. Cross-column monicity (unconditional)

**Proposition 1.**  Let `0 -> A -> B_1+B_2+B_3 -> X -> 0` be almost
split with upper arms `a_k: A -> B_k` and lower arms `b_k: B_k -> X`.
If `a_i` is monic then `b_j` is monic for BOTH `j != i`.  Dually, if
`b_l` is epic then `a_j` is epic for both `j != l`.

*Proof.*  Fix `j != i` and let `l` be the third index.  The map
`phi: B_i + B_l -> X/im(b_j)`, `(u,v) -> b_i u + b_l v`, is epic
because the total lower map is.  Its kernel is the image of
`(a_i, a_l): A -> B_i + B_l`: if `b_i u + b_l v = b_j w` then
`(u, -w, v)` lies in the kernel of the total lower map, which is the
image of the total upper map.  With `a_i` monic this kernel is a copy
of `A`, so

```text
length(coker b_j) = length(B_i) + length(B_l) - length(A)
                  = length(X) - length(B_j)
```

by the mesh length identity, forcing `ker(b_j) = 0`.  The dual
statement is the same computation in the dual module category.  ∎

The same computation, continued, recovers Claim 56's sequence
`0 -> B_l -> coker(b_j) -> coker(a_i) -> 0` without assuming `b_j`
monic: `B_l` embeds because `a_i` is monic, and the quotient is
`B_i/im(a_i)`.

**Corollary 2 (allowed types).**  Every three-middle mesh has type in

```text
(0,0) (0,1) (0,2) (0,3) (1,2) (1,3) (2,3) (3,3),
```

at type `(1,2)` the monic upper and the epic lower share a column,
and the surplus `s = q - p - 1` is at least `-1`, with `s = -1`
exactly at `(0,0)` and `(3,3)`.  (If `p >= 1` then `q >= 2` with any
epic lower confined to the monic upper's column; if `p >= 2` two
distinct monic uppers cover all three lower columns, so `q = 3`.)
The corpus type census observes exactly these eight types.

## 3. Sibling rigidity (unconditional)

**Theorem 3.**  If two lower monic arms `b_m, b_n` of a three-middle
mesh have isomorphic cokernels, then all three upper arms are epic
(`p = 0`); the mesh has type `(0,2)` or `(0,3)` and surplus `s >= 1`.
Dually, if two upper epic arms have isomorphic kernels, then all
three lower arms are monic (`q = 3`); the type is `(0,3)` or `(1,3)`.

*Proof.*  The two occurrences `(b_m, q_m)`, `(b_n, q_n)` of the
common charge `c` are comparable in `c`'s total order (Claim 31);
say `q_n` is farther.  Claim 75 applied to this continuation past the
nearer port `m` makes both complementary uppers `a_n, a_l` epic, and
leaves `a_m` as the only monic candidate.  But `length(B_m) =
length(X) - length(c) = length(B_n)`, and an irreducible map is a
proper mono or a proper epi: `a_m` monic would give

```text
length(A) < length(B_m) = length(B_n) < length(A),
```

the right inequality since `a_n` is a proper epi.  So `a_m` is epic.
The dual argument uses the dual of Claim 75.  ∎

Theorem 3 upgrades this session's Proposition 2 of the collision
anatomy note (`p <= 1` there) to `p = 0`, and adds the dual.

## 4. Rebuilt degree audit

Leaks sit only on monic upper or epic lower arms with simple charges
(Claim 88), so a mesh of type `(p,q)` has at most `p` upper leaks and
`3 - q` lower leaks: at most `2 - s` in total (Claim 89's bound, now
seen as the count of leak-capable arms).  Consecutive collisions are
exactly adjacent sibling covers (collision anatomy note, Proposition
1; the far sibling's out-edge comes from the cover directly below it,
which is registered at the mesh only when the next-nearer occurrence
is the other sibling).  Theorem 3 confines them:

```text
type    leaks <=   sibling covers <=              distinct leaf components >=
(0,0)   3          0  (no monic lower pair, q<3)  3   RESIDUE (A)
(0,1)   2          0                              4
(0,2)   1          1  (one lower pair)            4
(0,3)   0          2+2 (lower and upper pairs)    2   RESIDUE (B)
(1,2)   2          0  (p=1 kills lower pairs,     4
                       q=2 kills upper pairs)
(1,3)   1          1  (one upper pair)            4
(2,3)   2          0                              4
(3,3)   3          0  (no epic upper pair, p>0)   3   RESIDUE (A)
```

**Residues.**

- `(A)` Third-leak exclusion: a type `(3,3)` mesh with three upper
  monic leaks (pairwise non-isomorphic simple cokernels, since the
  same-charge fragment survives), or dually `(0,0)` with three lower
  epic leaks.  Unobserved: no mesh in scope has three leaks.  Closing
  `(A)` restores the four-port bound at `s = -1` types.
- `(B)` Sibling-cover count at `(0,3)`: both-polarity adjacent
  sibling covers could total up to four; the surplus argument needs
  at most two.  Unobserved: no mesh in scope has two collisions.
- `(C)` Long-range collisions (ports of one mesh on one path at
  strip distance at least two).  Unobserved.

All other types now meet the four-component Hall degree bound with
only `(NS)` (for the leak classification) as hypothesis.

## Canonical implications

- Claim 90 is refuted as stated; its statement is amended to the
  same-charge exclusion, and endgame `(L2)` is reopened as residue
  `(A)`.
- Cross-column monicity and sibling rigidity are new unconditional
  claims; they close the previous collision-anatomy residue (the
  type `(1,2)` sibling-plus-two-leaks co-occurrence is now vacuous:
  sibling meshes have `p = 0`).
- `(L3)` reduces to residues `(B)` and `(C)`.
