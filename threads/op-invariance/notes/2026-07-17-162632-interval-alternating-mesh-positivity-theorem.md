Date: 2026-07-17T16:26:32+09:00
Agent: codex
Type: proof
Strand: Coxeter/mesh injectivity

# Coefficientwise positivity for reduced interval-alternating word meshes

## Outcome

The interval-alternating mesh conjecture from
`2026-07-17-160743-split-orbit-reduction-interval-alternating-frontier.md`
holds, including its graded form.

Let `Q=(i_1,...,i_m)` be a word in the vertices of a finite simply-laced
graph `Sigma`.  Assume that, for every edge `i--j`, the binary projection of
`Q` has no constant run of length greater than one except possibly its
initial and terminal runs.  Form the graded local word-mesh matrix `K_Q(t)`:
at position `q` of label `i`, its column has

```text
+1       at q,
+t^2     at the preceding occurrence p of i, if it exists,
-t       at the last occurrence of every neighbor j after p,
```

where the lower bound is omitted when `q` is the first `i`.

> **Theorem.**  If `Q` is Coxeter-reduced, then every coefficient of every
> entry of `K_Q(t)^(-1)` is a nonnegative integer.

At `t=1` this gives entrywise nonnegativity of the ordinary inverse.  Combined
with the split-orbit theorem in the cited note, it gives the same graded
positivity for every principal mesh `K_DD(t)` obtained from a reduced
selection in a finite full interval translation subquiver of `Z Delta`.

The proof has two ingredients.  Inversion-root heights supply a positive
**right** additive function; the relevant positive boundary is the first
occurrence of each letter, not the generally troublesome terminal/left
boundary.  Iyama's right-additive-function theorem then makes the word mesh
category strict.  Its homogeneous mesh resolutions identify the inverse
matrix with a Hilbert matrix.

## 1. The local word quiver is a translation quiver

Give the positions `1,...,m` their word order.  Put an ordinary arrow
`r -> q` for every `-t` entry in column `q`, and put `tau q=p` when `p` is
the preceding occurrence of the label at `q`.  First occurrences are the
projective vertices and last occurrences are the injective vertices.

This is an unvalued translation quiver.  Indeed, let `q` be a repeated `i`,
with preceding occurrence `p`.  For every neighbor `j` of `i`, the `j`'s
strictly between `p` and `q` form an internal constant run in the binary
`i/j` projection.  Interval alternation says that this run has at most one
term.  Thus an arrow `r -> q` is the same thing as the occurrence of a
neighbor `j` with

```text
p < r < q.
```

There is no `i` between `p,r`, and no `j` between `p,r`; hence the local
word rule also gives the paired arrow `p -> r`.  Conversely every arrow out
of `p` which is paired across this mesh has this form.  Therefore arrows
into `q` and arrows out of `tau q=p` are paired with the same multiplicity.
All ordinary arrows point forward in word order, so the quiver is finite and
acyclic.

Fix a field `k` and take the standard unvalued modulation.  Let `C_Q` be the
additive hull of its graded mesh category, with ordinary arrows in degree one
and mesh relations in degree two.  A mesh category of a tau-species is a
tau-category by Iyama, *tau-Categories I*, 2.2(3); see
`references/derived/text/iyama-tau-categories-i.txt`, lines 314--315.  Since
the arrow quiver is finite and acyclic, all Hom spaces of `C_Q` are
finite-dimensional.  Hence, for an additive generator `T`, the category is
equivalent to `pr Gamma` for the finite-dimensional algebra
`Gamma=End_C_Q(T)^op`.

## 2. Inversion roots give a positive right additive function

Use the standard geometric representation of `W(Sigma)`, with simple roots
`alpha_i`, and put

```text
w_<r = s_(i_1) ... s_(i_(r-1)),
beta_r = w_<r(alpha_(i_r)).
```

Since `Q` is reduced, every inversion root `beta_r` is positive.  Let
`ht(sum_i c_i alpha_i)=sum_i c_i` and define

```text
l(r)=ht(beta_r)>0.
```

We compute its right mesh defects.  The convention is exactly Iyama's

```text
phi^+ q = q - theta^+ q + tau q,
l(phi^+ q) >= 0,
```

with equality away from the projective vertices.  Thus it is the columns of
`K_Q(1)`, and the boundary to check consists of the **first** occurrences.

### Repeated occurrence

Suppose `q` is a repeated `i`, `p` is the preceding `i`, and write

```text
x = w_<p,
v = s_(i_(p+1)) ... s_(i_(q-1)).
```

There is no `i` in the intermediate word.  Appending its reflections one at
a time gives the telescoping identity

```text
v(alpha_i)
 = alpha_i
   + sum_(p<r<q, i_r--i) v_<r(alpha_(i_r)),                 (2.1)
```

because `s_j(alpha_i)-alpha_i` is `alpha_j` for `j--i` and is
zero for a nonneighbor.  Apply `x s_i` to (2.1).  Since
`x s_i(alpha_i)=-beta_p` and the other summands become the corresponding
inversion roots, this gives

```text
beta_q + beta_p
 = sum_(p<r<q, i_r--i) beta_r.                              (2.2)
```

Interval alternation puts at most one occurrence of each neighbor between
`p,q`, so the right side of (2.2) is exactly the middle `theta^+ q` of the
local word mesh, with neither omissions nor repetitions.  Consequently

```text
l(q)-sum_(r->q)l(r)+l(p)=0.                                 (2.3)
```

### First occurrence and the side of the boundary

Now suppose `q` is the first occurrence of `i`.  For the successive prefixes
`u_r=s_(i_1)...s_(i_r)`, one has

```text
u_r(alpha_i)-u_(r-1)(alpha_i)
 = w_<r(s_(i_r)(alpha_i)-alpha_i)
 = beta_r          if i_r--i,
 = 0               otherwise.                              (2.4)
```

There is no earlier `i`, so telescoping gives

```text
beta_q = alpha_i + sum_(r<q, i_r--i) beta_r.                (2.5)
```

The local word middle contains only the **last** prior occurrence of each
neighbor.  If `A_q` is that set of positions, (2.5) yields the exact vector
defect

```text
beta_q - sum_(a in A_q) beta_a
 = alpha_i
   + sum_(r<q, i_r--i, r notin A_q) beta_r.                 (2.6)
```

Every summand on the right is a positive root, and `alpha_i` is present.
Taking heights in (2.6) proves

```text
l(q)-sum_(r->q)l(r) > 0.                                   (2.7)
```

Equations (2.3) and (2.7) say precisely that `l` is a positive right
additive function on `C_Q`.  Notice that no claim is made about the terminal
left-additive defects.  The previously observed negative terminal defect for
the interval word `0,1,0` is therefore harmless.

## 3. Right additivity forces strictness

Iyama defines a positive right additive function by the inequalities and
equalities used above in
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 403--405.
His Theorem XBA states, for `C=pr Gamma` with `Gamma` an artin algebra, that

```text
C is a tau-category with a right additive function
  <=> C is a strict tau-category;
```

see the same TeX source, lines 454--467.  The direct implication used here
is proved at lines 555--557.  It proves right strictness from the right
additive function; tau-Categories I, 7.4(1) proves that right strictness is
already strictness when the infinite radical is zero.  In the present finite
acyclic mesh category the latter condition is automatic.

The hypotheses were checked in section 1: `C_Q` is a tau-category and is
`pr Gamma` for a finite-dimensional algebra.  Hence `C_Q` is strict.

## 4. Strictness gives the graded inverse

For positions `a,b`, define the graded Hom matrix

```text
H_Q(t)[a,b] = sum_(d>=0) dim_k C_Q(a,b)_d t^d.
```

Strictness says that the canonical minimal mesh resolution of the simple
functor at `b` is exact also at its leftmost term.  With
`P_x=C_Q(-,x)`, its graded form is

```text
0 -> P_(tau b)(-2)
  -> direct-sum_(r->b) P_r(-1)
  -> P_b -> S_b -> 0,                                      (4.1)
```

where the first term is omitted at a projective/first occurrence.  At a
projective vertex the remaining presentation is already exact by the
tau-category axiom; strictness supplies the missing left injectivity at the
nonprojective vertices.  All maps in (4.1) are homogeneous because the mesh
relations are quadratic.

Evaluate (4.1) at every `a` and take Hilbert series.  Column `b` gives

```text
H_Q(t)[a,b]
 - t sum_(r->b) H_Q(t)[a,r]
 + t^2 H_Q(t)[a,tau b]
 = delta_(a,b).
```

With the matrix convention of the theorem this is

```text
H_Q(t) K_Q(t) = I.                                          (4.2)
```

The matrix `K_Q(t)` is upper unitriangular, so (4.2) implies

```text
K_Q(t)^(-1) = H_Q(t).
```

Every coefficient on the right is a graded Hom-space dimension.  This proves
the coefficientwise nonnegative conclusion.

## 5. Relation to the representation-directed OP route

The split-orbit theorem proves that a reduced selected orbit word in a finite
full interval subquiver becomes a Coxeter-reduced word on its actual split
component graph, that its local word mesh is exactly the selected principal
mesh `K_DD`, and that the split word is interval-alternating.  Applying the
theorem above therefore proves the previously open graded mesh-injectivity
statement for every such reduced selection.  This closes that isolated
`gamma_1`/left-mesh-injectivity gap; it does not by itself assert the final OP
identification of the relevant closure families.

## Proposed ledger changes

- Record the interval-alternating mesh conjecture as proved in its full
  coefficientwise graded form: Coxeter reducedness implies
  `K_Q(t)^(-1) in Mat(N[t])`.
- Record the resulting corollary for reduced selections in finite full
  interval translation subquivers, using the split-orbit theorem to identify
  `K(Q_split)=K_DD`.
- Mark the earlier negative terminal inversion-root defect as a left-boundary
  obstruction only; inversion-root heights have strictly positive defects at
  the first/projective boundary and are a right additive function.
