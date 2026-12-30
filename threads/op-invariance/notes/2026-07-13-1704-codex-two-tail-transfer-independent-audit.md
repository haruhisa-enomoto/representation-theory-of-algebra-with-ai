Date: 2026-07-13 17:04 JST
Agent: codex
Type: proof

# Independent audit of the two-tail double-fork transfer

## 0. Verdict

I independently audited

```text
2026-07-13-1700-codex-two-tail-double-fork-transfer.md
2026-07-13-1702-codex-two-tail-base-provenance-correction.md.
```

The corrected proof passes.  For the equioriented split gentle algebra

```text
x_r -> ... -> x_1 -> 2 -> v -> w -> 5 -> y_1 -> ... -> y_s,
                              |     ^
                              v     |
                              3     4,

(2 -> v -> 3)=0,             (4 -> w -> 5)=0,
```

over an algebraically closed field and for all `r,s>=0`, one has

```text
R_Q(A_(r,s);q)=R_S(A_(r,s);q)
 =[r+s+5]!_q
    ( [5]_q[r+s+6]_q+q^4[r+1]_q[s+1]_q ).             (0.1)
```

The new argument is a genuine all-length source-extension proof.  Its only
inputs are the already certified reflected one-arm base and the separately
proved **uniform-overlap** two-walk theorem.  It does not use the withdrawn
arbitrary-overlap parabolic-gate argument.

## 1. Raw sectors and the exact toggle

Let `f:4->w`.  For a quotient-closed category in `A_(r,s)`, use the three
aggregate sectors

```text
X: S_4 is absent;
Z: S_4 is present but no selected string uses f;
W: some selected string uses f.                           (1.1)
```

Every string using `f` has quotient `S_4`, so these sectors are exhaustive.
There is a rank-one bijection

```text
Z_(r,s)=q X_(r,s).                                       (1.2)
```

Indeed an `X` category contains no module supported at `4`.  Adjoining
`S_4` cannot generate a missing `f`-string: the arrow equation on
`4->w` gives `Hom(S_4,M)=0` for every string `M` using `f`.  It also has
zero maps to targets avoiding `4`.  Conversely, after removing `S_4` from
a `Z` category, every remaining source has zero space at `4`, so it cannot
generate `S_4` or any target using `f`.  This proves the toggle for
`Fac(add -)`, not merely for single-object quotients.

Write

```text
T_(r,s)=R_Q(A_(r,s);q)=X_(r,s)+Z_(r,s)+W_(r,s).          (1.3)
```

The four sectors `X,Y,Z_0,Z_1` of the primary note are the refinement in
which `W=Y disjoint-union Z_1` and `Z=Z_0`.

## 2. Source extension and targetwise trace audit

Fix `s` and take `r>=1`.  Deleting the new source `x_r` gives
`A_(r-1,s)`.  Put

```text
n=r+s,             L=n+4,             a=r+2.             (2.1)
```

The new strings are a chain `N_0,...,N_(L-1)` beginning at `x_r` and
ending successively at

```text
x_r,...,x_1,2,v,w,5,y_1,...,y_s,
```

together with

```text
F_r=x_r-...-x_1-2-v-w-4.                                (2.2)
```

There are no others: the first zero relation forbids continuation from the
incoming tail to `3`, and the second forbids continuation through both
`4` and the outgoing tail.

The complete closure rules are:

1. the selected `N_i` form a prefix of their `L`-element chain;
2. `F_r` forces `S_4` and the first `a=r+2` prefixes, through `N_v`;
3. if an old selected source uses `f`, then `N_w` forces `F_r`.

Rule 3 is the joint epimorphism in which the `N_w` image covers the new
main arm and the old `f`-string image covers the `4-w` carrier.

I rechecked completeness target by target.  An old source misses the space
at `x_r`, so it cannot generate a new target top.  Among the new chain
sources, only a later `N_i` maps onto a given `N_j`; `F_r` can cover such a
target only through `N_v`.  For target `F_r`, a new prefix reaching `w`
covers the new main arm but misses `4`, while an old source can meet `4`
usefully only if it uses `f`; `S_4` itself maps trivially to `F_r` by the
equation on `4->w`.  Finally, a map from a new source to an old target is
zero on the main arm across the new arrow, and the only surviving old
quotient of `F_r` is `S_4`, already forced by rule 2.  Since generation is
the sum of all component images, this also excludes every hidden epimorphism
from an arbitrary direct sum.

## 3. Fiber polynomials and scalar recurrence

Over an old `X` category, `F_r` is forbidden and the arbitrary `N` prefix
contributes

```text
alpha=[L+1]=[n+5].                                       (3.1)
```

Over an old `W` category, the two ranges

```text
F_r absent:  prefix sizes 0,...,a;
F_r present: prefix sizes a,...,L, shifted up by one,
```

give exactly one lift in each rank `0,...,L+1`, hence

```text
beta=[L+2]=[n+6].                                        (3.2)
```

Over an old `Z` category, the `F_r`-absent lifts stay in `Z` and contribute
`alpha`.  The `F_r`-present lifts move to `W`; their least size is
`a+1=r+3`, and the prefix may end successively at
`v,w,5,y_1,...,y_s`.  Thus their polynomial is

```text
gamma=q^(r+3)[s+3].                                      (3.3)
```

Consequently

```text
T_(r,s)
 =alpha(X+Z)+beta W+gamma Z
 =beta T_(r-1,s)+(alpha-beta)[2]X_(r-1,s)
                    +q gamma X_(r-1,s).
```

Here all profiles on the right have indices `(r-1,s)`.  Using

```text
beta-alpha=q^(n+5),
[s+3]-q^(s+1)[2]=[s+1],                                  (3.4)
```

gives the exact scalar recurrence

```text
T_(r,s)
 =[r+s+6]T_(r-1,s)
   +q^(r+4)[s+1]X_(r-1,s).                               (3.5)
```

The exponent in the correction is therefore `r+4`, not `r+s+4`; the
missing `s` is precisely cancelled by the second identity in `(3.4)`.

## 4. The two certified inputs

Deleting vertex `4` identifies sector `X` with the quotient-closure system
of a uniform-overlap two-walk algebra.  Its common terminal overlap

```text
v-w-5-y_1-...-y_s
```

has `e=s+3` vertices, and its exterior arms have `k=r+1` and `m=1`
vertices.  The dead turn is `2->v->3`.  The theorem and independent audit
in

```text
2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md
2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md
```

therefore give

```text
X_(r,s)
 =[e+k+1]![e+m+1]!/[e+1]!
 =[s+5][r+s+5]!.                                         (4.1)
```

This is exactly the already proved equioriented-overlap scope; no claim
about arbitrary mixed overlaps is being imported.

For the scalar base, the relabeling in Section 6 below gives

```text
A_(0,s) isomorphic to A_(s,0)^op.
```

The reflected one-arm theorem, independently audited in
`2026-07-13-1638-codex-through-arm-op-independent-audit-and-retraction.md`,
therefore supplies

```text
T_(0,s)=[s+5]!([5][s+6]+q^4[s+1]).                       (4.2)
```

This audit verifies the specialization and relabeling in `(4.2)`; it does
not replace the earlier independent audit of the one-arm theorem.

## 5. Algebraic solution and q-shift check

Let

```text
F_(r,s)=[r+s+5]!
          ( [5][r+s+6]+q^4[r+1][s+1] ).                 (5.1)
```

It has the base `(4.2)`.  Put `n=r+s`.  The non-crossing terms cancel in
the recurrence difference, and the remaining identity is

```text
[n+5][r+1]-[n+6][r]=q^r[s+5].                            (5.2)
```

Indeed

```text
[n+5][r+1]-[n+6][r]
 =q^r[n+5]-q^(n+5)[r]
 =q^r([n+5]-q^(s+5)[r])
 =q^r[s+5].
```

It follows that

```text
F_(r,s)-[n+6]F_(r-1,s)
 =q^(r+4)[s+1][s+5][n+4]!,                              (5.3)
```

which is `(3.5)` after substituting `(4.1)`.  Induction proves `(0.1)` on
the quotient side.  As a mechanical guard, I expanded `(5.3)` in
`Z[q]` for every `1<=r<=5`, `0<=s<=5`; all 30 differences vanished.

The degree of `(5.1)` is

```text
( (r+s)^2+11(r+s)+38 )/2,
```

and its increment in `r` is `r+s+5`, exactly the number `L+1` of new
strings in `(2.2)`.  This is an independent check of the endpoint count and
the grading shifts in `(3.1)--(3.3)`.

## 6. Opposite relabeling

In `A_(r,s)^op`, relabel

```text
old 5  -> new 2,       old w -> new v,
old v  -> new w,       old 2 -> new 5,
old 4  -> new 3,       old 3 -> new 4,
old y_i -> new x_i,    old x_i -> new y_i.               (6.1)
```

The reversed relation `5->w->4=0` becomes the new
`2->v->3=0`, and `3->v->2=0` becomes the new
`4->w->5=0`.  Hence

```text
A_(r,s)^op isomorphic to A_(s,r).                         (6.2)
```

Formula `(5.1)` is symmetric in `r,s`.  Therefore

```text
R_Q(A_(r,s)^op;q)=R_Q(A_(s,r);q)=R_Q(A_(r,s);q),
```

and duality gives the asserted equality with `R_S`.  No palindromicity or
rank reversal is used.

At `q=1`, the common number of closed subcategories is

```text
(r+s+5)! (5(r+s+6)+(r+1)(s+1)).                          (6.3)
```

## Proposed ledger changes

- None without owner instruction.  This note independently supports the
  two-parameter equioriented double-fork theorem as `proved/agent`; cite
  the `17:00` proof, its `17:02` provenance correction, the one-arm audit
  at `16:38`, and the uniform-overlap theorem/audit at `10:32/10:41`.
