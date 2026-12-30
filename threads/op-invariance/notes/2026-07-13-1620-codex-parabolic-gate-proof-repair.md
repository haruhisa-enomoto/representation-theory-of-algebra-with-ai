Date: 2026-07-13 16:20 JST
Agent: codex
Type: correction

# Repair of the parabolic gate proof: source-deletion support plus gate-invisible rows

## 0. Mandatory correction

The generic braid-composition claim in Sections 3.2--3.3 of
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md`, even with the
local-carrier detail in
`2026-07-13-1610-codex-parabolic-gate-local-carrier-addendum.md`, is not a
valid proof.  An isolated `212` carrier pair need not extend through an
arbitrary upstream context.  For example, in the `S_4` word

```text
23 . 212 = 23212,
```

with the boundary after vertex 2, the paired tile inputs `1234` and `1324`
have prefix exterior traces respectively

```text
{00,01,10,11}                  and                  {01,11}.
```

Thus the traces `00,10` cannot be paired.  Generic braid invariance is
false, and neither earlier note should be cited for it.

The parabolic gate lemma itself is not refuted.  It has a different proof
which uses the special shape of the actual oriented type-`A` extension.
The repair separates two statements:

1. direct ORT source deletion changes only overlap intervals in explicitly
   identified **outgoing-cut rows**;
2. those rows are invisible to every leaving-arm extension by a direct-sum-
   safe factorization argument.

No local carrier pairs are composed through arbitrary contexts.

## 1. The outgoing-cut rows

Let `H=k eta` be the oriented overlap path on `z_1,...,z_e`.  Write
`eta_r=R` for `z_r->z_(r+1)` and `eta_r=L` for
`z_(r+1)->z_r`.  Label the interval indecomposable on
`z_i,...,z_j` by `[i,j]`.

Define

```text
D_eta = {[i,j] : 2<=i<=j<=e and eta_(i-1)=L},             (1.1)
B_eta = ind H minus D_eta.                                (1.2)
```

Thus `[i,j]` is in `D_eta` exactly when the arrow at its left cut is

```text
z_i -> z_(i-1),                                           (1.3)
```

pointing out of its support toward the boundary vertex `z_1`.  Every prefix
`[1,j]` belongs to `B_eta`.

## 2. ORT source-deletion lemma

Let `Q^+` be obtained from `H` by adjoining a new source

```text
x -> z_1.                                                 (2.1)
```

Index `L_Q(kQ^+)` by `w in S_(e+2)`.  Delete the value `1` from the one-line
word `w`, subtract one from the remaining values, and call the resulting
permutation `u in S_(e+1)`.  Put

```text
F_w=C_w(Q^+) intersect ind H,             E_u=C_u(H).     (2.2)
```

> **Source-deletion support lemma.**  The two exact overlap states agree on
> all boundary-visible rows:
>
> ```text
> F_w intersect B_eta = E_u intersect B_eta.              (SDL)
> ```
>
> Equivalently, their symmetric difference is contained in `D_eta`.

### Proof

Use the root-labelled ORT comparator network.  If `d` is a compatible
sink-first Coxeter word for `H`, then, up to commuting letters,

```text
c(Q^+)=d^[1] s_1.                                        (2.3)
```

Erase the initial wire `1` and follow it through the `c`-sorting network
for `w_0`.  Disjoint comparator moves do not affect a surviving root slot.
The only noncommuting move is the rank-two zipper

```text
121 <-> 212.                                              (2.4)
```

For the same incoming relative order, the complete kept-root table is

| incoming | kept for `121` | kept for `212` |
|---|---|---|
| `123` | `{a,h,b}` | `{a,h,b}` |
| `132` | `{a,b}` | `{a,h}` |
| `213` | `{h,b}` | `{a,b}` |
| `231` | `{b}` | `{b}` |
| `312` | `{a}` | `{a}` |
| `321` | `empty` | `empty` |

Here `a,h` meet the erased wire and `b` is the surviving overlap root.
Consequently the status of `b` can change only in the `132` row.  This is a
same-input comparison inside the actual direct network; it does not use the
invalid opposite-side pairing from the earlier notes.

It remains to identify the surviving roots which can occur as `b` in such a
zipper.  In a sink-first word, the relative order of the adjacent overlap
generators at the left endpoint `i` is

```text
s_(i-1) before s_i   iff   z_i -> z_(i-1),                (2.5)
s_i before s_(i-1)   iff   z_(i-1) -> z_i.
```

Trace the erased strand through one `d`-scan.  A noncommuting zipper at the
left endpoint of the root `[i,j]` occurs precisely in the first case of
`(2.5)`; in the second case the two crossings are already in deletion order
and only disjoint commutations occur.  The right endpoint `j` merely records
how far the same strand has travelled before this left-end zipper.  Hence
the possibly changed surviving roots are exactly

```text
[i,j] with eta_(i-1)=L,
```

namely `D_eta`.  Removing the erased wire leaves the `d`-sorting network on
the standardized input `u`, so its final surviving state is `E_u`, whereas
the initial overlap state is `F_w`.  Every root in `B_eta` retained the same
status, proving `(SDL)`.

For an entering arm of length `k`, delete its wires successively from the
far end.  The remaining internal entering edges and the boundary edge are
all `R`, so they create no outgoing-cut row; the only rows which can ever
change on the fixed overlap are still `(1.1)`.  If

```text
w=tilde(u)x,       u in S_(e+1), x in ^J S_(e+k+1),       (2.6)
```

is the left-parabolic decomposition, repeated `(SDL)` gives

```text
(C_w(U_k) intersect ind H) intersect B_eta
  = C_u(H) intersect B_eta.                               (2.7)
```

## 3. Gate-invisibility lemma, including direct sums

Let `V_m` be the leaving hereditary line

```text
z_1 -> w_1 -> ... -> w_m
```

attached to the arbitrarily oriented overlap `H`.  Its indecomposables not
in `H` have two forms:

* pure-arm intervals, supported only on the `w` vertices;
* crossing intervals `X_(s,j)` supported on
  `w_1,...,w_s,z_1,...,z_j`, for `1<=s<=m`, `1<=j<=e`.

For a quotient-closed overlap state `E`, retain the exact support system

```text
Sigma_m(E)={T subset ind(V_m)-ind(H):E union T is quotient-closed}. (3.1)
```

> **Gate-invisibility lemma.**  If `E,E' in L_Q(H)` agree on `B_eta`, then
>
> ```text
> Sigma_m(E)=Sigma_m(E')                                  (GI)
> ```
>
> for every `m>=0`.

### Proof

There are two elementary map facts.

**(a) Outgoing-cut modules do not map to exterior modules.**  Let
`M=[i,j] in D_eta`.  At its left cut the arrow is `z_i->z_(i-1)`.
If a crossing target `X_(s,t)` reaches `z_i`, its arrow map on this edge is
the identity, while the source `M` has zero space at `z_(i-1)`.  The
morphism equation is

```text
id . f_(z_i) = f_(z_(i-1)) . 0 = 0,                       (3.2)
```

so `f_(z_i)=0`, and connectedness forces the whole map to vanish.  If the
target stops before `z_i`, the supports are disjoint.  Maps from `M` to a
pure-arm interval also vanish.  Therefore

```text
Hom(D_eta, ind(V_m)-ind H)=0.                              (3.3)
```

This holds for arbitrary direct sums as well.

**(b) Every exterior-to-overlap map factors through a boundary prefix.**
For a crossing interval there is a canonical epimorphism

```text
pi_(s,j):X_(s,j) ->> P_j=[1,j]                            (3.4)
```

which kills the `w` arm.  Every map from `X_(s,j)` to an overlap module
factors through `(3.4)`, since the target is zero on all `w` vertices.
Pure-arm modules have no maps to `H`.

Now fix an exterior set `T`.  If `E union T` is quotient-closed and
`X_(s,j) in T`, then its quotient `P_j` lies in `E`.  The same condition
holds for `E'` because every `P_j` is in `B_eta` and `E,E'` agree there.
If this prefix condition fails, both unions fail to be closed.

Assume it holds.  By `(3.4)`, every component of every map from `add T` to
an overlap target factors through objects `P_j in E` (and also in `E'`).
Thus a quotient of a direct sum from `E union T` which lies in `H` is already
generated by `add E`; it belongs to `E` because `E` is quotient-closed.
The same statement holds for `E'`.  This explicitly handles joint
epimorphisms from several crossing modules: replace each component by its
prefix factorization before using closure of `E`.

For an exterior target, `(3.3)` says that the `D_eta` portion of `E` supplies
no image at all.  Hence its full trace from `add(E union T)` is the same as
its trace from `add((E intersect B_eta) union T)`.  Since

```text
E intersect B_eta=E' intersect B_eta,                     (3.5)
```

an exterior indecomposable is generated on one side exactly when it is
generated on the other.  Therefore the two unions are simultaneously
quotient-closed, proving `(GI)`.

The proof used traces/components of maps from arbitrary direct sums, not
single-module quotient closure or an unproved peak-stem shortcut.

## 4. Repaired parabolic gate lemma and theorem

Let `F_w=C_w(U_k) intersect ind H` and `E_u=C_u(H)` as in the main note.
Equation `(2.7)` and `(GI)` give

```text
Sigma_m(F_w)=Sigma_m(E_u).                                (4.1)
```

This is precisely the parabolic gate lemma, now proved without generic
braid composition.  The parabolic grading and factorial assembly in Section
4 of `2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md` are
unaffected:

```text
R_Q(A;q)
 =[e+k+1]!_q[e+m+1]!_q/[e+1]!_q.                         (4.2)
```

The terminal full-fiber wash gives arbitrary internal arm senses, and
applying `(4.2)` to the literal opposite swaps `k,m` and reverses the still-
arbitrary overlap orientation.  Hence the graded OP conclusion also remains

```text
R_Q(A;q)=R_S(A;q)
 =[e+k+1]!_q[e+m+1]!_q/[e+1]!_q.                         (4.3)
```

The exact certificate in
`experiments/op-invariance/parabolic_gate_twowalk_certificate.py` continues
to provide a bounded independent control: zero gate failures on all 90
stored cases.  The proof input is `(SDL)+(GI)`, not that computation.

## 5. Correct citation status

The theorem should be cited through this repair note together with
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md` for its setup and
parabolic sum.  The generic composition paragraphs of that note and all of
`2026-07-13-1610-codex-parabolic-gate-local-carrier-addendum.md` are
superseded and must not be used.

## Proposed ledger changes

None without owner instruction.  If the arbitrary-overlap two-walk theorem
is later recorded, cite this correction as the load-bearing proof of the
parabolic gate lemma and explicitly note that the earlier generic carrier
composition was invalid and superseded.
