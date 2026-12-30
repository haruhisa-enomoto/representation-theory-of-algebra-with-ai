# Cubic marks relocate to one terminating seam rewrite

Date: 2026-08-26T04:10:23+09:00
Agent: codex
Status: proved/agent

## Proposition 163

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field of characteristic two. There is a semi-normed
multiplicative basis of `A` whose associated base category has ray category
`P=ray(A)`.

More explicitly, choose the characteristic-two carrier normalization of
claims 60--62. Let `Y` be the set of critical folded sites whose normalized
return is

```text
U=r^2+r^3.                                                (163.1)
```

At each member of `Y`, replace the first cycle-arrow representative by

```text
beta* = beta+r beta.                                      (163.2)
```

Then the long folded contour becomes literal and the former zero seam is
replaced by one binomial rule:

```text
U*=r^2,                  delta beta*=delta r beta*.        (163.3)
```

All unmarked singular pairs remain zero. Every path therefore reduces,
strictly upward in radical degree, either to zero or to a stable path of
`P`. One stable path for each nonzero ray evaluates to a semi-normed basis.
Denote its associated base category by `P_Y`. Its composition is associative
because it is the multiplication of this basis inside `A`, and

```text
ray(k P_Y)=P,                  A is isomorphic to k_c P_Y  (163.4)
```

for a scalar `2`-cocycle `c`. Locally, `P_Y` differs from `P` precisely by
the marked seam law in `(163.3)`; this is the intrinsic ray/stem relocation
of the cubic mark.

The proposition proves the semi-normed multiplicative-basis stage in
arbitrary characteristic. It does not yet prove that `c` is a coboundary, or
that the set `Y` is independent of all choices of normalized presentation.

## 1. The local relocation is exact

On a critical completed fold, claims 32 and 38 give

```text
U=beta u' delta=r^2+r^3,
delta beta=0,
delta r beta!=0,
delta r^2 beta=0,
r^4=0.                                                    (163.5)
```

In characteristic two, `(163.2)` gives

```text
U*=U+rU=(r^2+r^3)+r^3=r^2.
```

It also gives

```text
delta beta*=delta r beta,
delta r beta*=delta r beta+delta r^2 beta=delta r beta.
```

This proves `(163.3)` with no omitted higher term. At a critical site with
zero cubic coefficient no change is needed. At a noncritical site claim 60
already clears the cubic term while retaining the zero seam.

The singular-pair matching explains why `(163.2)` has no uncontrolled zero
effect. The critical seam is the unique singular pair containing `beta`.
We intentionally leave that pair uncompensated, and it becomes the nonzero
binomial seam in `(163.3)`. Every other singular pair is either untouched or
is the compensated pair of claim 60.

## 2. The remaining carrier corrections are still triangular

The changes `(163.2)` can alter an ordinary diamond comparison if a folded
cycle meets a diamond along its one-way arm. Apply the local correction part
of claim 58 after all fold relocations. It uses a private forward arrow from
a bidirected diamond pair. Proposition 161 proves that such an arrow lies on
no folded cycle, so it cannot feed back into `(163.3)`. It is bitransit and
therefore belongs to no singular pair. The overlap theorem gives pairwise
distinct private variables, so every diamond is scalar simultaneously.

Next propagate the bridge loops as in Proposition 162, keeping the unique
possible folded anchor fixed. No diamond vertex has a quiver loop. Thus this
last stage changes neither `(163.3)` nor a diamond comparison. We obtain one
lift `L*` with the following exact path-level behavior:

- every unmarked singular pair evaluates to zero;
- every marked singular pair has the rewrite `(163.3)`;
- all original nondeep essential contours of `P` evaluate proportionally.

The last assertion follows from the carrier exhaustion of claims 29--32,
42--43, and 56, followed by the proper-whisker induction used in Theorem
159. Deep contours require no zero-detection hypothesis: by definition every
choice of their arrow representatives lies in the one-dimensional endpoint
bimodule socle, so parallel deep paths are automatically proportional.

## 3. Marked seam reduction terminates

Take any quiver path `p` which is zero in `P`. The singular-path theorem
behind claim 36 says that `p` contains a singular length-two factor. If the
factor is unmarked, `L*(p)=0`. If it is a marked seam, equation `(163.3)`
replaces that factor by the same path with one extra base loop inserted:

```text
... delta beta ...   ->   ... delta r beta ... .          (163.6)
```

The two paths in `(163.6)` have equal ordinary value, while the right side
has radical degree one larger. Repeat. Since `rad(A)^N=0` for some finite
`N`, no nonzero reduction sequence can continue indefinitely. A terminal
path is either nonzero in `P`, hence stable, or is still zero in `P`; in the
latter case it contains an unmarked singular pair and evaluates to zero.

Consequently every path value under `L*` is either zero or the value of a
stable `P`-path. Different choices of marked seam to reduce cannot cause an
ambiguity: both reduction sequences preserve the actual value in the
associative algebra `A`, and terminal stable paths in one ray fibre are
proportional by Section 2.

## 4. The semi-normed basis and `P_Y`

For each nonzero ray `s` of `P`, choose one stable path `p(s)` representing
it and put

```text
b_s=L*(p(s)).                                             (163.7)
```

Same-ray changes of quiver-arrow representatives do not change the leading
ray layer. Thus, in each uniserial Hom-space, the elements `(163.7)` are a
triangular choice of one generator in every ray layer. They form a vector
space basis of `A` together with the identities.

The product `b_s b_t` is the value of the concatenated path `p(s)p(t)`.
Section 3 reduces it either to zero or to a stable path value. Section 2
makes the latter a nonzero scalar multiple of the chosen `b_u` in its ray
fibre. Hence this basis is semi-normed.

Let `P_Y` be its associated base category: the nonzero basis elements are
its morphisms and their product records which basis line contains the
ordinary product. Associativity is inherited from `A`; it is not a separate
patching assertion. The scalar structure constants form a normalized
`2`-cocycle `c` and give the isomorphism in `(163.4)`.

Finally scalar twisting does not change unit rays. Since `A` has ray category
`P`, the ray category associated with `P_Y` is also `P`. On a marked carrier
the displayed relations `(163.3)` are exactly the local stem law; off the
marked reductions, composition retains the ray law. This justifies the
notation `P_Y` without importing the BGRS form theorem.

## Canonical implications

- The arbitrary-characteristic multiplicative-basis problem is reduced from
  additive arrow corrections to a scalar cocycle on the explicit marked base
  category `P_Y`.
- Associativity of the marked form is automatic from the in-algebra
  seam-reduction construction.
- The remaining Aim I gate is `H^2(P_Y,k^*)=0`; the remaining form-theory
  gate is intrinsic invariance and completeness of the marked set `Y`.

