Date: 2026-07-13 17:00 JST
Agent: codex
Type: proof

# Two serial tails on the double fork: triangular transfer and a symmetric two-parameter OP family

## 0. Outcome

Let `A_(r,s)`, for `r,s>=0`, be the split bound-quiver algebra

```text
x_r -> ... -> x_1 -> 2 --b--> v --e--> w --g--> 5
                               |          ^          \
                             c |          | f         -> y_1 -> ... -> y_s
                               v          |
                               3          4
```

with relations

```text
bc=0,                         fg=0.                    (0.1)
```

Both displayed tails are equioriented along the main through path.  Over an
algebraically closed field,

```text
R_Q(A_(r,s);q)=R_S(A_(r,s);q)
 =[r+s+5]!_q
    ( [5]_q[r+s+6]_q+q^4[r+1]_q[s+1]_q ).             (0.2)
```

The proof is an incoming-source triangular transfer in `r`, with `s` held
fixed.  Unlike the one-tail proof, no compressed square identity and no
marked `X/Y/Z` base table are required.  The transfer gives a scalar
recurrence for the whole profile once one retains only the sector in which
the `4` branch is absent.

The base `r=0` is the reflected half of the already proved one-arm theorem
in
`2026-07-13-1638-codex-through-arm-op-independent-audit-and-retraction.md`.
The other base quantity is a terminal two-walk profile.  Sections 2--4 give
the complete trace audit, including quotients of arbitrary direct sums.

## 1. String classification and the four raw sectors

The underlying graph is a tree and `(0.1)` makes `A_(r,s)` a string
algebra.  A reduced walk on a tree cannot repeat an edge without immediate
backtracking, so there is no band.  Thus the algebra is representation
finite and its indecomposables are the split thin string modules on the
allowed paths.

Write

```text
M_f=(4 -> w),
```

and call a string an `f`-string if its support uses the arrow `f`.  Every
`f`-string has the simple `S_4` as a quotient.  Split the quotient-closed
categories into four disjoint sectors:

```text
X  : S_4 is absent;
Y  : S_4 and M_f are selected;
Z_0: S_4 is selected, M_f is absent, and no other f-string is selected;
Z_1: S_4 is selected, M_f is absent, and some longer f-string is selected.
                                                               (1.1)
```

Let `X_(r,s),Y_(r,s),Z_(0;r,s),Z_(1;r,s)` denote their **ordinary**, not
normalized, rank profiles.  They partition the whole system, so

```text
R_(r,s):=R_Q(A_(r,s);q)
 =X_(r,s)+Y_(r,s)+Z_(0;r,s)+Z_(1;r,s).                 (1.2)
```

Adding `S_4` gives a rank-one shift bijection from `X` to `Z_0`.  Indeed,
absence of `S_4` excludes every `f`-string.  Conversely a `Z_0` category
has no object supported at `4` except `S_4`; removing it cannot change the
trace in any selected target, and no remaining source can generate it.
Therefore

```text
Z_(0;r,s)=q X_(r,s).                                    (1.3)
```

This toggle remains literal in the presence of the entire right tail.

## 2. The new block under one incoming-source extension

Fix `s` and let `r>=1`.  Deleting the new source `x_r` gives
`A_(r-1,s)`.  The new indecomposables are exactly

```text
N_0,N_1,...,N_(r+s+3), F_r.                             (2.1)
```

The `r+s+4` modules `N_i` start at `x_r` and end successively at

```text
x_r,...,x_1,2,v,w,5,y_1,...,y_s,                       (2.2)
```

while

```text
F_r=x_r-...-x_1-2-v-w-4.                               (2.3)
```

The relation `bc=0` excludes the `3` branch from a string entering through
`2`, and `fg=0` excludes the right tail from a string using the `4` branch;
hence `(2.1)` is complete.

Put

```text
L=r+s+4,                    a=r+2.                      (2.4)
```

Thus `L` is the length of the `N` chain and the first `a` members are the
prefixes ending no later than `v`.  The exact closure rules are:

1. `N_j` forces all earlier `N_i`, `i<j`.
2. `F_r` forces `S_4` and the first `a=r+2` members of the `N` chain.
3. If an old selected source uses `f`, then selecting the prefix through
   `w` forces `F_r`.  It is enough that the old source be `M_f` or any
   longer old `f`-string.

For rule 3, the image of `N_w` supplies the new main arm through `w`, and
the image of the old `f`-source supplies the `4-w` carrier; their sum is all
of `F_r`.  Any later `N_i` already forces `N_w`.

### Targetwise completeness and direct sums

These three rules exhaust quotient closure under arbitrary finite direct
sums.

* For an old target, the morphism equation on
  `x_r->x_(r-1)` kills a map from any `N_i`, then propagates zero along its
  support.  The same argument kills a map from `F_r` on the main arm.  Its
  only possible old quotient image is supported at `4`, hence factors
  through `S_4`, which rule 2 already requires.  In particular a new
  source cannot create a missing old long `f`-string.
* For a target `N_j`, every old-source image misses the one-dimensional
  space at `x_r`.  A new `N_i` has nonzero trace there exactly when
  `i>=j`; this is the prefix rule.  A map from `F_r` can cover `x_r` in
  `N_j` exactly when `N_j` ends no later than `v`.  If the target reaches
  `w`, the morphism equation on `4->w` kills the `w` component and then the
  whole main component.  Since an epimorphic sum must cover the space at
  `x_r`, no other joint epimorphism is possible.
* For target `F_r`, a prefix ending before `w` has zero map on `x_r`: the
  first target arrow beyond its endpoint kills the endpoint component and
  propagates zero backwards.  A prefix through `w` (or farther) supplies
  the whole new main arm but misses the `4` branch.  Every old source misses
  `x_r`; an old `f`-source supplies the missing carrier, while a source not
  using `f` cannot do so.  Therefore the only way to generate an unselected
  `F_r` is precisely rule 3.  Notice also that `S_4` alone has zero map to
  `F_r`, because the equation on the incoming arrow `4->w` kills its
  `4` component.

Every trace is the sum of the component images just listed.  The argument
therefore tests `Fac(add C)` itself, rather than only quotients of one
indecomposable.

## 3. The four-sector triangular transfer

Fix an old quotient-closed category and choose its subset of the new block.
The selected `N_i` always form a prefix of the length-`L` chain.

In sector `X`, `S_4` is absent, so `F_r` is forbidden.  An arbitrary `N`
prefix has sizes `0,...,L`, giving `[L+1]=[r+s+5]`.

In sectors `Y` and `Z_1`, an old `f`-source is present.  If `F_r` is
absent, the `N` prefix may have size only `0,...,a`; if `F_r` is present,
it has size `a,...,L`, and the extra selected object shifts these ranks to
`a+1,...,L+1`.  There is consequently one lift in every new rank
`0,...,L+1`, giving `[L+2]=[r+s+6]`.

In sector `Z_0`, if `F_r` is absent then the `N` prefix is arbitrary and
the lift stays in `Z_0`.  If `F_r` is selected, it forces the `a=r+2`
prefixes through `v`; these objects together have size `r+3`.  One may
then extend the prefix through any initial part of

```text
N_w,N_5,N_(y_1),...,N_(y_s),                            (3.1)
```

a chain of `s+2` optional objects.  This contributes
`q^(r+3)[s+3]` and moves the lift to `Z_1`.

Therefore, with

```text
alpha=[r+s+5],       beta=[r+s+6],
gamma=q^(r+3)[s+3],                                      (3.2)
```

the exact transfer is

```text
X_(r,s)     =alpha X_(r-1,s),
Y_(r,s)     =beta  Y_(r-1,s),
Z_(0;r,s)   =alpha Z_(0;r-1,s),
Z_(1;r,s)   =beta  Z_(1;r-1,s)+gamma Z_(0;r-1,s).       (3.3)
```

This is triangular for every fixed `s`; there is no bounded-length
interpolation in `(3.3)`.

## 4. Scalar recurrence for the complete profile

Sum `(3.3)`, use `(1.2)--(1.3)`, and put `m=r+s`.  Since

```text
alpha-beta=-q^(m+5),
[s+3]-q^(s+1)[2]=[s+1],                                 (4.1)
```

one obtains

```text
R_(r,s)
 =beta R_(r-1,s)+(alpha-beta)(X_(r-1,s)+Z_(0;r-1,s))
       +gamma Z_(0;r-1,s)

 =[r+s+6]R_(r-1,s)+q^(r+4)[s+1]X_(r-1,s).              (4.2)
```

Thus the complicated `Y/Z_1` boundary data cancel from the global
recurrence.  This cancellation is the two-tail replacement for the
one-tail square identity.

## 5. The two base inputs

First, the reflected one-arm theorem gives

```text
R_(0,s)
 =[s+5]! ( [5][s+6]+q^4[s+1] ).                        (5.1)
```

Indeed `A_(0,s)` is the literal opposite/reflection of the incoming
one-arm algebra of length `s`; `(5.1)` is exactly the reflected formula
audited in
`2026-07-13-1638-codex-through-arm-op-independent-audit-and-retraction.md`.
I rechecked that the reflection swaps the two zero turns, so no
self-opposite assumption or grading reversal enters this use of the base
theorem.

Second, sector `X` contains no `f`-string and is exactly the quotient
closure system of the algebra obtained by deleting vertex `4`.  At `r=0`
this deletion algebra has the two maximal hereditary lines

```text
2-v-w-5-y_1-...-y_s,
3-v-w-5-y_1-...-y_s,                                    (5.2)
```

each on `s+4` vertices, with common terminal line

```text
v-w-5-y_1-...-y_s                                      (5.3)
```

on `s+3` vertices.  The two exterior arrows are `2->v->3` and their
composite is precisely the killed relation `bc`.  Hence the repaired
terminal two-walk formula gives

```text
X_(0,s)
 =[s+5]!^2/[s+4]!
 =[s+5][s+5]!.                                          (5.4)
```

For this application I independently checked the special-case hypotheses
and direct-sum guard: the two line categories meet exactly in `(5.3)`,
every cross-line image is an overlap module, and the equioriented overlap
is in the source-deletion/gate scope repaired by
`2026-07-13-1630-codex-sdl-ar-heap-proof.md` and independently expanded in
`2026-07-13-1635-codex-source-deletion-heap-audit.md`.  Thus `(5.4)` does
not rely on the superseded generic carrier pairing from the earlier
two-walk notes.

Iterating the first line of `(3.3)` now gives, for `r>=1`,

```text
X_(r-1,s)=[s+5][r+s+4]!.                                (5.5)
```

## 6. Solution of the recurrence

Assume the formula `(0.2)` at `r-1`, and again put `m=r+s`.  Substitution
of `(5.5)` into `(4.2)` gives

```text
R_(r,s)
 =[m+6][m+4]! ( [5][m+5]+q^4[r][s+1] )
   +q^(r+4)[s+1][s+5][m+4]!.                            (6.1)
```

The elementary identity

```text
[m+6][r]+q^r[s+5]=[m+5][r+1]                            (6.2)
```

follows from `m=r+s`, `[r+1]=[r]+q^r`, and
`[m+5]=[s+5]+q^(s+5)[r]`.  Applying `(6.2)` to `(6.1)`
and factoring `[m+5]=[m+5]!/[m+4]!` yields

```text
R_(r,s)
 =[m+5]! ( [5][m+6]+q^4[r+1][s+1] ),                   (6.3)
```

which proves the direct quotient formula for all `r,s`.

## 7. Opposite symmetry and OP

There is a bound-quiver isomorphism

```text
A_(r,s)^op isomorphic to A_(s,r).                        (7.1)
```

Reverse the main path and relabel

```text
2' =5,       v'=w,       w'=v,       5'=2,
3' =4,       4'=3;                                      (7.2)
```

the old `y` tail becomes the new incoming tail and the old `x` tail the
new outgoing tail.  Under `(7.2)` the two opposite zero relations exchange
places and become the defining relations `(0.1)` for `A_(s,r)`.

The right side of `(6.3)` is symmetric in `r,s`.  Module duality and
`(7.1)` therefore give

```text
R_S(A_(r,s);q)
 =R_Q(A_(r,s)^op;q)
 =R_Q(A_(s,r);q)
 =R_Q(A_(r,s);q),                                       (7.3)
```

proving `(0.2)`.

At `q=1`, the number of quotient-closed (and submodule-closed)
subcategories is

```text
(r+s+5)! ( 5(r+s+6)+(r+1)(s+1) ).                       (7.4)
```

The ORT computations supplied with the campaign check `(0.2)` for
`0<=r,s<=2` with `r+s<=3`; those checks are finite controls, not proof
input.  The trace proof itself is field-independent for the displayed
split thin strings, but the theorem is conservatively stated over an
algebraically closed field because that is the scope of the two base
theorems.

## Proposed ledger changes

- None without owner instruction.  If consolidated, record the
  two-parameter equioriented double-fork family `(0.1)` as
  `proved/agent`, with profile `(0.2)` and opposite isomorphism `(7.1)`.
  Cite this note, the reflected one-arm theorem at `16:38`, and the
  repaired source-deletion/gate proof chain at `16:30/16:35`.
