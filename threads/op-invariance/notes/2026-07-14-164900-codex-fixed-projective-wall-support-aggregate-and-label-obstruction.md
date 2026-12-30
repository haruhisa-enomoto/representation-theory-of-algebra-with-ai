Date: 2026-07-14T16:49:00+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: endpoint reduced-basis transgression; projective-wall side atom; boundary-moment current

# Fixed projective-wall aggregation is scalar-exact but loses the exterior-root labels

## 1. Outcome

Fix a good two-base `B` and sum only its localized coefficient over every
five-support obtained by adding three spectators.  There is an exact formula
depending on its global available set `A(B)` and its unavailable `S/L`
partition.  If

```text
m=|A(B)|,       s=|S(B)|,       ell=|L(B)|,
u=s+ell,
```

then the scalar aggregate is

```text
(1/6)(m binom(u,2)-binom(m,2)u)
 =m u(u-m)/12.                                      (1.1)
```

When `m=u`, (1.1) is the boundary of a canonical rational chain on a
Johnson-type **support-exchange graph**.  That graph changes the
five-support while keeping the same base; its edges are not Hasse edges of
the good-base antimatroid and are not supplied by the sigma/contact
differential.

There is also an exact support-uniform lift using actual good-base Hasse
edges.  It moves the fixed-base coefficient to the upper bases and exposes
their activation transitions.  In the strict exterior-root square, this
lift gives

```text
partial H_ext=-1/6[B]+1/6[BPR].                      (1.2)
```

The top `BPR` has available degree zero because the hook endpoint remains
unavailable.  Thus (1.2) moves, but does not close, the exterior atom.

The hereditary-`D4` wall base `B={0,11}` is decisive.  It has five
available and five unavailable extensions, so (1.1) vanishes.  However the
vanishing is

```text
pure-S sector:       -5/3,
L-containing sector: +5/3.                           (1.3)
```

The exterior atom is one distinguished `L` term.  Forgetting AR labels
counts six available pairs avoiding `tau(11)`, while only one is a pair of
direct projective roots.  Hence scalar/binomial aggregation does not supply
the missing decorated `+1/6`.

Finally, the tempting balance

```text
K_direct(5/6)-H_sus(2/3)+Xi_ext(-1/6)=0              (1.4)
```

is only an augmentation identity.  The first difference is the scalar side
atom.  That side atom occurs at a matched wall; it is absent in the exterior
row.  Moreover a two-root packet requires its literal root-pair overlap and
lower-root current, and the `H_sus` endpoint decoration does not match the
direct-root continuation.

## 2. Exact fixed-base current

Let `G` be a finite antimatroid on `E` and let `B in G` have size two.  Put

```text
A=A(B)={x notin B:B+x in G},
U=E-(B union A)=S(B) disjoint_union L(B).             (2.1)
```

For a triple `T subset E-B`, the corresponding five-support is `B union T`,
and the available degree of `B` in that support is exactly

```text
r_T(B)=|T cap A|.                                    (2.2)
```

Retain each support as an occurrence label.  The fixed-base part of the
localized curvature is

```text
Gamma_B
 =(1/6) sum_(p in A) sum_({x,y} subset U)
          [B; p | x_(chi(x)),y_(chi(y))]

 -(1/6) sum_({p,r} subset A) sum_(x in U)
          [B; p,r | x_(chi(x))],                     (2.3)
```

where `chi(x)=S` or `L`.  The first line is precisely the `N_(2,1)`
sector and the second the `N_(2,2)` sector.  In particular, the exact color
multiplicities are

```text
N_(2,1):
  SS =m binom(s,2),       SL=m s ell,
  LL =m binom(ell,2);

N_(2,2):
  S  =binom(m,2)s,        L=binom(m,2)ell.             (2.4)
```

Applying scalar augmentation to (2.3) gives (1.1).  No AR statement enters
this derivation; it is the exact localization of the established weights

```text
w_5(2,1)=+1/6,       w_5(2,2)=-1/6.                  (2.5)
```

## 3. What the scalar zero actually fills

Suppose `m=u>=2`.  Let `V_-` be the negative occurrences

```text
({p,r},x),       {p,r} subset A, x in U,
```

and let `V_+` be the positive occurrences

```text
(p,{x,y}),       p in A, {x,y} subset U.
```

Join a negative and a positive occurrence when one available and one
unavailable label are retained and the other two labels are exchanged.  A
negative vertex has degree `2(u-1)` and a positive vertex has degree
`2(m-1)`.  These agree.  Orient every edge from `V_-` to `V_+` and put

```text
J_supp=1/(12(m-1)) sum_(exchange edges e) e.          (3.1)
```

Then literal expansion gives

```text
partial J_supp=Gamma_B.                              (3.2)
```

Equation (3.2) is canonical under permutations preserving `A` and `U`.
It explains the scalar/binomial zero, but it is not an occurrence theorem:

- an edge replaces one spectator by another and therefore changes the
  five-support;
- the good base remains `B`, so it is not a good-base cover edge;
- with AR decorations retained, an edge can remove a direct root and insert
  an inaccessible spectator, or mix `S` and `L` sectors;
- no established sigma/contact differential contains these exchanges.

If `m!=u` and `m,u>0`, (1.1) has nonzero augmentation, so no ordinary graph
boundary on just these fixed-base occurrence vertices can equal `Gamma_B`.

## 4. Exact lift to actual Hasse edges

For a good cover `B->B+x`, recall the activation hyperedge

```text
C_B(x)=U(B)-U(B+x).                                  (4.1)
```

For a support triple `T` with `r=|T cap A|`, put

```text
c_T(x)=|(T cap U) cap C_B(x)|.                        (4.2)
```

Union closure keeps every other initially available coordinate available,
so the upper-base degree is exactly

```text
r_T(B+x)=r-1+c_T(x).                                 (4.3)
```

Let `w_1=1/6` and `w_2=-1/6`.  On support-labelled actual Hasse edges define

```text
J_B^H
 =-sum_(T: r_T(B)=1 or 2) (w_r/r)
     sum_(x in T cap A) [B->B+x;T].                  (4.4)
```

Every displayed edge is an actual good-base cover.  Its boundary is

```text
partial J_B^H=Gamma_B+R_B,

R_B=-sum_T (w_r/r) sum_(x in T cap A)[B+x;T].        (4.5)
```

Thus an `N_(2,1)` occurrence produces an upper residual `-1/6`, while an
`N_(2,2)` occurrence produces two upper residuals `+1/12`.  By (4.3), an
upper base is an actual `N_(3,1)` cell of weight `+1/2` only when
`r-1+c_T(x)=1`; otherwise its localized coefficient is zero.  The global
numbers `m,u` do not determine this.  The activation hyperedge and the
individual `S/L -> S/L/A` transitions are load-bearing.

Now take the strict exterior wall support

```text
T={P,R,d},       P,R in A,       d in L,
t=tau(a) notin {P,R}.                                (4.6)
```

Assume the established strict row: `d` remains unavailable above `B`, and
the interval above `B` is the Boolean square

```text
B -> BP -> BPR,
B -> BR -> BPR.                                      (4.7)
```

The exterior atom is `Xi_ext=-1/6[B;P,R,d]`.  The first-edge part of (4.4)
gives

```text
partial (1/12([B->BP]+[B->BR]))
 =Xi_ext+1/12[BP]+1/12[BR].                          (4.8)
```

Completing both saturated paths gives the canonical root-symmetric chain

```text
H_ext=1/12(
 [B->BP]+[BP->BPR]+[B->BR]+[BR->BPR]),               (4.9)

partial H_ext=Xi_ext+1/6[BPR].                       (4.10)
```

But `d` is still unavailable at `BPR`.  Hence `BPR` has degree zero in the
five-support, contributes no `N_(4,1)` term, and has no cover to `BPRd`.
The actual Hasse lift therefore transfers the missing augmentation to a
terminal unweighted vertex.  This is a no-go only for the fixed support and
its actual upper interval; it does not exclude a future cross-support sigma
partner.

## 5. The exterior-root subcurrent needs more than `A(B)`

Let `R_q(B) subset A(B)` be the direct projective predecessors of the wall
vertex `q`, and retain the translate label `t=tau(a)`.  For a fixed strict
hook endpoint `d`, the exterior part of (2.3) is

```text
Xi_ext(B,a,d)
 =-1/6 sum_({P,R} subset R_q(B)-{t})
       [B;P,R,d; t notin {P,R}].                     (5.1)
```

If `rho=|R_q(B)|` and `t in R_q(B)`, its multiplicity is
`binom(rho-1,2)`.  Replacing `rho` by `m=|A(B)|` is invalid: available
extensions need not be direct roots, and their activation behavior at `d`
can differ.  Pairs containing `t` are the matched-wall sector already closed
by the side atom; pairs avoiding `t` are (5.1).

## 6. Exact hereditary-`D4` certificate

Use the embedded `D4_star` Q mesh.  It has

```text
tau(11)=3,       tau(8)=0,
direct projective predecessors of 0: {1,2,3}.        (6.1)
```

For the projective-wall base

```text
B={0,11},       q=0,       a=11,       t=3,       d=8,
```

the exact factor-ladder family gives

```text
A(B)={1,2,3,9,10},
S(B)={4,5,6,7},
L(B)={8}.                                             (6.2)
```

The four `S` vertices are unrooted over `B`.  The vertex `8` is rooted along
`0->11->8` but its ladder is killed by `tau(8)=0`, so it has color `L`.
Equations (2.4) give the complete fixed-base table

| sector | multiplicity | weight per occurrence | total |
|---|---:|---:|---:|
| `N_(2,1), SS` | `30` | `+1/6` | `+5` |
| `N_(2,1), LS` | `20` | `+1/6` | `+10/3` |
| `N_(2,2), S` | `40` | `-1/6` | `-20/3` |
| `N_(2,2), L` | `10` | `-1/6` | `-5/3` |

Thus the total is zero, but the pure-`S` total is `5-20/3=-5/3` and the
`L`-containing total is `10/3-5/3=+5/3`, proving (1.3).

There are six pairs in `binom(A(B)-{t},2)`, but only

```text
{P,R}={1,2}                                          (6.3)
```

is a pair of direct projective roots.  It gives the unique exterior support

```text
{0,11,1,2,8}.                                        (6.4)
```

The other five pairs use `9` or `10`.  The actual activation split is

```text
d notin C_B(x) for x=1,2,3:       d:L->L,
d in C_B(x) for x=9,10:           d:L->A.             (6.5)
```

On (6.4), both upper edges preserve `d:L->L`, the other root stays `A`,
and (4.9)--(4.10) end at the degree-zero base `B12`.  The matched supports
using pairs `{1,3}` and `{2,3}` have the same unmarked availability and
`L->L` pattern; only the translate label `t=3` distinguishes them from
(6.4).  Activation data without the translate label is therefore still too
coarse.

The twenty positive `LS` occurrences containing `d` split further:

```text
12 with x in {1,2,3}: upper degree zero, principal value 1/6;
 8 with x in {9,10}: d undergoes L->A, principal value 2/3. (6.6)
```

The latter are ladder repairs, not primitive `H_sus` endpoints.  In the
formal support-exchange filling (3.1), the exterior vertex (6.4) is joined
to eight positive `LS` vertices by retaining one of `1,2` and replacing the
other by one of `4,5,6,7`.  Each formal edge has coefficient `1/48`.  This
explicitly drops one root label and inserts an `S` spectator.

The existing exact check

```text
ulimit -v 524288;
uv run python experiments/op-invariance/ladder_deletability_law.py D4_star
```

verified all `8192` Q/S deleted sets with zero mismatches.  The present
fixed-base enumeration then uses only (6.2) and the binomial formulas above.
The rerun used maximum RSS `142788 KiB`, below the requested `512 MiB` cap.
This is a mandatory-control certificate, not a promoted census pattern.

## 7. Audit of `5/6-2/3-1/6`

For one fixed good two-base in a hook-preserving principal interval, the
proved table is

```text
K(r,u)=(r+3u)/6.                                     (7.1)
```

Consequently

```text
K(2,1)-K(1,1)=5/6-2/3=+1/6.                         (7.2)
```

At an actual one-sided activation, (7.2) is not a bare scalar.  Its
decorated current is

```text
Omega_side=-1/3[old two-base]+1/2[born three-base],   (7.3)
```

with the established color transitions.  A matched projective wall supplies
the actual wall term `-1/6[qa]`, and the matched-wall Hasse primitive closes
that complete current.

For `Xi_ext`, however, `t` is outside the selected pair.  Both singleton
activation edges already exist in the nonwall row, so (7.3) is absent.  Thus
substituting `Xi_ext` for the matched wall term in

```text
K_direct-H_sus+Xi_ext
```

combines currents from different decorated contact rows.

There are two further independent failures.

1. An exterior atom uses two direct roots.  One `K_direct=5/6` is only one
   fixed-root chart.  The complete clean two-root current retains two such
   charts, their literal `+1/2` upper overlap, and the lower-root current
   `-1/6`:

   ```text
   5/6+5/6-1/2-1/6=1.                               (7.4)
   ```

   Omitting these cells violates the established root-pair Cech allocation.

2. The strict `H_sus` value `2/3` is the endpoint seat `+1/6` together with
   its primitive upper `+1/2` cell.  The `D4` fixed-base occurrences of value
   `2/3` retaining `d` instead have the `L->A` repairs in (6.6).  They do not
   have `H_sus` provenance.

The concurrent exact direct-root/hook audit
`2026-07-14-163807-codex-affine-returned-chart-root-lift-and-branching-obstruction.md`
gives the same obstruction at arrow level: the `5/6` direct-root continuation
and the `2/3` hook continuation have the scalar difference (7.3), but their
endpoint, cap, and arrow directions admit no decorated role map fixing the
common root stem.  Hence (1.4) is a scalar coincidence, not a consequence of
the fixed-base Hasse recurrence or a new three-charge boundary.

## 8. Scope and adversarial audit

- Equations (2.3), (3.2), and (4.5) hold for every finite antimatroid.  The
  coefficient values and the restriction to triples are corank-five data.
- The support-exchange chain is explicitly distinguished from the actual
  good-base Hasse graph and from the unproved global sigma differential.
- The `D4` test retains global goodness, direct-root labels, `tau(a)`, the
  hook endpoint, and every `S/L/A` transition used in the conclusion.
- No claim is made that every abstract root star is an AR realization or that
  the `D4` activation split is universal.
- The no-go is local to fixed-base aggregation and its upper Hasse interval.
  Pairing the sigma orbit of `Xi_ext` remains open.
- The candidate three-charge balance is audited through both mandatory traps:
  fixed-root intervals overlap, and scalar side atoms do not transport
  occurrence decorations automatically.

## Proposed ledger changes

- Record the exact fixed-two-base aggregate (2.3)--(2.4), its scalar value
  (1.1), and the warning that the canonical zero at `m=u` is only a formal
  support-exchange boundary.
- Record the actual-Hasse lift (4.4)--(4.5) and the strict exterior identity
  (4.10): it transfers `Xi_ext` to a degree-zero terminal upper base rather
  than supplying a weighted opposite atom.
- Add the exact `D4` certificate (6.2)--(6.6): the scalar zero mixes pure `S`
  and `L` sectors, and global availability overcounts the exterior direct-root
  pair six-to-one.
- Reject `5/6-2/3-1/6=0` as a decorated boundary; retain the root-pair overlap,
  endpoint-seat provenance, and the exterior-root sigma orbit as open.
