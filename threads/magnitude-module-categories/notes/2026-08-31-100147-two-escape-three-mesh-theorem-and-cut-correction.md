# Two-escape three-mesh theorem and cut correction

Date: 2026-08-31T10:01:47+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note strengthens Claim 74: a nonlocal fixed-cokernel continuation at a
three-middle mesh factors through both complementary mixed bridges, not only
one.  The dual assertion holds for fixed-kernel continuations.  The theorem
is `proved/agent` and uses no covering or hammock theory.

The note also corrects the proposed single-bridge waist-cut balance `(WCB)`.
That strengthening is false already for a hereditary Dynkin `D6` algebra.
The original minimum-over-actual-escapes depth transfer `(DT)` remains open
and has no failure in the established 748-state diagnostic.

## 1. Both alternatives are escapes

Write the almost-split sequence as

```text
0 -> A --(a_1,a_2,a_3)^T-> B_1 direct_sum B_2 direct_sum B_3
     --(b_1,b_2,b_3)-> X -> 0.                           (1)
```

Fix a lower monic component `b_j`, put `C=coker(b_j)`, and let `q:X->C`
be the quotient.  Let `i,k` be the other two indices and put

```text
h_i=q b_i,                         h_k=q b_k.             (2)
```

Suppose an inequivalent irreducible-monomorphism quotient `q':X'->C`
satisfies

```text
q'=q s.                                                    (3)
```

For each `r` in `{i,k}`, Auslander--Reiten--Smalø,
Proposition V.5.6, gives one of the alternatives

```text
h_r=q't_r,                         or                 q'=h_r r_r.   (4)
```

Claim 74 proves that the second alternative holds for at least one index.
We prove that it holds for both.

If not, interchange `i,k` if necessary and suppose

```text
h_i=q't_i,                         q'=h_k r_k.             (5)
```

Then `h_i=h_k(r_k t_i)`.  Writing `u=r_k t_i:B_i->B_k`, equation `(2)`
gives `q(b_i-b_k u)=0`.  Since `ker(q)=im(b_j)`, there is a map
`d:B_i->B_j` such that

```text
b_i=b_j d+b_k u.                                          (6)
```

Precompose the minimal right almost-split map in `(1)` by the triangular
automorphism of `B_j direct_sum B_i direct_sum B_k` which replaces its
`B_i` component by `b_i-b_jd-b_ku=0`.  The resulting map is still minimal
right almost split, but it vanishes on the nonzero direct summand `B_i`.
This is impossible: the endomorphism which is zero on `B_i` and the identity
on the other summands fixes the map but is not invertible.  Thus the mixed
pair of alternatives `(5)` cannot occur.  The first alternative for both
indices is already excluded in the proof of Claim 74.  Hence

```text
q'=h_i r_i=h_k r_k.                                      (7)
```

Both `h_i` and `h_k` are epimorphisms because `q'` is epic.  By Claim 74's
bridge calculation, the opposite upper components `a_k` and `a_i` are epic
and there are two nonsplit exact mixed bridges

```text
0 -> ker(a_k) -> B_i --h_i-> C -> 0,
0 -> ker(a_i) -> B_k --h_k-> C -> 0.                    (8)
```

Therefore a nonlocal monic factor-order continuation has exactly the two
complementary upper epic escape ports.  Its three-mesh type has `p<=1`; if
`p=1`, the sole upper monic component is aligned with the chosen lower port
`j`.

Dualizing proves that every nonlocal fixed-kernel continuation through an
upper epic port factors through both complementary lower monic bridges.  Its
mesh has `q>=2`; if `q=2`, the sole lower epic component is aligned with the
chosen upper port.

## 2. The two bridge images make the radical

Let `W_q=Im Hom(-,q)` inside `Hom(-,C)`.  The natural epimorphism
`Hom(-,X)->W_q` is a projective cover in the finite functor category.
Indeed, `Hom(-,X)` is indecomposable projective and the kernel is proper,
hence contained in its unique maximal subfunctor.  The minimal right
almost-split map in `(1)` generates `rad Hom(-,X)`, so

```text
rad(W_q)
 =Im Hom(-,q b_i)+Im Hom(-,q b_k)
 =Im Hom(-,h_i)+Im Hom(-,h_k).                          (9)
```

The missing `j` term is zero because `q b_j=0`.  Equation `(7)` also gives

```text
Im Hom(-,q')
  contained in Im Hom(-,h_i) intersection Im Hom(-,h_k). (10)
```

The containment in `(10)` can be strict; it must not be replaced by an
intersection equality.  Dually, the two complementary lower bridge images
generate the radical of the covariant image functor belonging to an upper
epic port.

Thus the surviving depth problem is intrinsically two-branch.  A proof may
use the radical sum `(9)`, but cannot analyze either bridge defect functor in
isolation.

## 3. Refutation of single-bridge cut balance

The proposed `(WCB)` assigned to one bridge `eta` the two complete
factor-order cut indices `m(eta),e(eta)` and asserted
`|e(eta)-m(eta)|<=1`.  The exact factorization probe refutes this.

Take the hereditary Dynkin `D6` quiver

```text
0 -> 2 <- 1,                    2 -> 3 -> 4 -> 5.        (11)
```

In its terminal AR category, a type `(0,2)` three-mesh has a nonlocal monic
cover with near and far depths `0` and `1`.  Its two actual upper epic escape
ports have depths `0` and `2`.  For the second bridge,

```text
m(eta)=0,                        e(eta)=2,               (12)
```

so `(WCB)` fails.  The first bridge still has depth zero, so `(DT)` holds.
The near and overshooting switch middle modules have dimension vectors
`(1,1,1,0,0,0)` and `(1,1,2,1,0,0)`.

Over all orientations of Dynkin `D4`, `D5`, `D6`, and `E6`, the directed
single-bridge cut-difference profile is

```text
-2:192,             -1:192,             0:272,
 1:96,               2:64.
```

There are 256 directed failures of `(WCB)`.  At the same time, every
nonlocal cover has two actual escapes and the minimum escape depth still
satisfies `(DT)` in this scope.  On the full established 748-state corpus,
the two-depth profiles can be highly asymmetric, for example `(0,4)` and
`(1,3)` relative to the near depth, but no profile has both entries at least
two.  This is precisely the minimum theorem `(DT)`.

The discovery probe is

```text
.research-scratch/magnitude-module-categories/factor_order_cover_gap_probe.py
```

It uses the source-faithful `qpa` Python binding, `GF(2)`, right modules,
left-to-right path composition, and uncapped knitting.  The hereditary
Dynkin modules in `(11)` are absolutely indecomposable, and the exact linear
factorization ranks persist under scalar extension to the algebraic closure
of `GF(2)`.  Thus the failure occurs over an algebraically closed field.  No
statement about the magnitude conjecture is refuted.

The focused durable verifier and computation record are

```text
experiments/magnitude-module-categories/verify_wcb_d6_counterexample.py
results/magnitude-module-categories/wcb-d6-counterexample.md
```

with local certificate
`data/magnitude-module-categories/wcb-d6-counterexample.json`.

## 4. Revised proof target

For a nonlocal monic cover with near depth `d` and far depth `d+1`, let
`e_i,e_k` be the two upper epic escape depths from `(8)`.  The exact target is

```text
min(e_i,e_k)<=d+1.                                      (DT_m)
```

The dual target is analogous.  A proof should use simultaneously

```text
Im(-,q') contained in H_i intersection H_k,
H_i+H_k=rad(W_q),
```

where `H_r=Im Hom(-,h_r)`, together with the fact that `W_q,W_q'` are
consecutive occurrence waists.  The individual inequalities
`e_i<=d+1` and `e_k<=d+1`, their sum, and the full-cut balance `(WCB)` are
all false strengthenings.

## Canonical implications

- Add the two-escape theorem and radical-sum identity to the claim catalog.
- Mark `(WCB)` and the proposed one-bridge interior waist-edge pairing as
  refuted; retain only the minimum-over-two-escapes `(DT)`.
- Restrict every nonlocal monic three-mesh event to `p<=1`, and every dual
  event to `q>=2`.
- Use the two bridge images jointly in the next defect/Auslander-bijection
  attack.
