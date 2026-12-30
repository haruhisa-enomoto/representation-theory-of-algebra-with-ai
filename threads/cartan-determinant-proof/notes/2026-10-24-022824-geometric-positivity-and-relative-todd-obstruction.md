# Relative Todd obstruction for the geometric Cartan route

Date: 2026-10-24T02:28:24+09:00
Agent: /root/geometric_orientation (constructing arguments); /root (integration)
Status: source-matched literature inputs; proved/agent elementary deductions
below. No independent audit or owner check. The full Cartan determinant
conjecture remains open here.

## 1. Sources checked

Liu–Shen–Zhang, *Cartan Determinants in algebraic geometry*,
arXiv:2609.29598v1. The local catalog had no copy; fetched the versioned TeX
source with the repository helper. Main file:
`references/items/arxiv/2609.29598v1/source/variety2.tex`.

- Lines 350–367 already give the Orlov realization and the identity
  `1=det M_chi(A) det M_chi(C)` for its residual category, concluding only
  unimodularity and leaving the dg sign question open.
- Lines 393–401: positivity for smooth projective varieties of odd dimension,
  or of even dimension satisfying the numerical Hodge standard conjecture.
- Lines 566–634: remove multiplication by the Todd class on the entire
  numerical Chow space; that multiplication is unipotent and has determinant
  one.
- Lines 638–745: in odd dimension the resulting form is skew-symmetric, hence
  has positive determinant.
- Lines 751–798 and 863–986: in even dimension numerical Hodge positivity and
  full Lefschetz chains cancel the negative middle/nonmiddle determinant
  parities.

Orlov, *Finite-dimensional differential graded algebras and their geometric
realizations*, arXiv:1907.08162v2, already local:
`references/items/arxiv/1907.08162v2/source/arxiv-source.tex`.

- Lines 1796–1811: a finite-dimensional dg algebra with separable semisimple
  part embeds as perfect complexes on a smooth projective scheme with a full
  separable semi-exceptional collection; smoothness makes its image admissible.
- Over an algebraically closed field this applies to every finite-dimensional
  algebra of finite global dimension and gives a full exceptional ambient
  category. Its Euler determinant is already one, without the new geometric
  theorem.

I did not audit all dependencies or the long list of examples in the new
paper. Only the stated input and the relative-use boundary were checked.

## 2. The complement's sign is exactly the original sign

Let `A` be finite-dimensional of finite global dimension over an algebraically
closed field. Choose the Orlov realization and write

`Perf(X)=<Perf(A), C>`.

Its numerical Euler matrix in the corresponding direct-sum basis is block
upper triangular. Hence

`1=det chi_X=det chi_A det chi_C`.

Since `det chi_A=det C(A)=±1`, it follows that

`det chi_C=det C(A)`.

Thus proving positivity of these particular residual categories for every A
is equivalent to CDC, not a consequence of positivity of the ambient variety.
The new source itself explicitly stops at this identity. A positivity theorem
for arbitrary smooth proper dg categories is a stronger unresolved question
in that source.

## 3. A precise relative Todd lemma

Write `V=N^*(X)_Q`, `d=dim X`, and let

`B(x,y)=integral_X x^vee y`, where `x^vee=sum_i (-1)^i x_i`.

Let `T` be multiplication by `td(X)`. Riemann–Roch says
`chi(x,y)=B(x,Ty)`. The operator `T-I` raises codimension, hence is nilpotent.
For a fully faithful admissible realization let
`W=ch(K_num(A)_Q) subset V`. Its restricted Euler form is nondegenerate.

### Todd-invariant odd-dimensional case

If `d` is odd and `T(W) subset W`, then `det chi_A>0`.

Indeed `T|W` is unipotent and invertible. The restricted form factors as
`chi_W=B_W T_W`, so nondegeneracy of `chi_W` implies nondegeneracy of `B_W`.
Since `d` is odd, `B_W` is skew-symmetric. Its determinant is the nonzero square
of its Pfaffian. Therefore

`det chi_W=det B_W det T_W=det B_W>0`.

Consequently A has Cartan determinant one. This is a sufficient geometric
criterion, not a general theorem about admissible embeddings.

It cannot hold for all admissible subcategories even at the easiest ordinary
algebra. On `X=P^1`, let `W=Q ch(O)=Q·1`. The object O is exceptional, so this
is an admissible copy of `Perf(k)`, with Euler form `[1]`. But
`td(P^1)=1+H`, `T(1)=1+H` is not in W, and `B|W=0`.
Thus directly restricting the paper's Todd-free form loses nondegeneracy.

There are two further exact necessary conditions for this criterion:

- `dim W` must be even, by nondegeneracy of the skew form.
- `chi_W` cannot be symmetric unless W is zero. To see this, write its matrix
  as E and that of T_W as U. Skewness of `EU^{-1}` gives
  `E^t U=-U^t E`. If `E^t=E`, this implies
  `U=-E^{-1}U^t E`, so `trace U=0`. But unipotence gives
  `trace U=dim W`, a contradiction over Q.

In particular merely duplicating an exceptional subcategory to make its rank
even does not make Todd invariance automatic.

### Graded nondegenerate subspaces

A useful variant does not require T-invariance. Suppose W is graded by
codimension and `B|W` is nondegenerate. Then

`det chi_W=det B_W`.

Proof: the B-orthogonal complement of W is graded because B pairs codimensions
adding to d. Therefore the projection `p:V->W` along that complement preserves
codimension. For `x,y in W`,

`chi(x,y)=B(x,pTy)`.

The operator `pT|W-I` strictly raises codimension, so is nilpotent and has
determinant one. The determinant identity follows. In odd ambient dimension
this proves positivity immediately.

### Full Lefschetz-chain criterion in even dimension

Suppose `d=2m`, X satisfies numerical Hodge positivity for an ample class L,
and W has the form

`W=direct_sum_(0<=i<=m) direct_sum_(0<=j<=d-2i) L^j U_i`,

where each `U_i` is a subspace of the numerical primitive space `P^i(X,L)`.
Then `det chi_W>0`.

Here W is graded. Distinct primitive-chain types are B-orthogonal. For a fixed
i put `q=d-2i=2r`. If `Q_i` is the positive-definite Hodge form on U_i, then

`B(L^a u,L^b v)=0` for `a+b != q`,
`B(L^a u,L^(q-a) v)=(-1)^a Q_i(u,v)`.

For a Q_i-orthogonal real basis of U_i each chain gives an antidiagonal
matrix of size `2r+1`. Its antidiagonal reversal contributes `(-1)^r`,
and the product of the antidiagonal signs also contributes `(-1)^r`.
Its determinant is positive. All chains are nondegenerate and have positive
determinant. The previous graded-subspace lemma removes the Todd factor.

This makes the missing geometric compatibility concrete: one needs whole
primitive Lefschetz strings, not merely a positive ambient Hodge metric.
Admissibility alone supplies neither this grading nor these strings. For
example the admissible copy of Perf(k) generated by O on P^2 has Chow image
Q·1, which is not closed under multiplication by an ample class.

## 4. Integral lattice obstruction inside P^2

The following is an obstruction to a purely lattice/polarization deduction,
not a counterexample to CDC and not a claim that the displayed summands are
admissible categories.

Use the basis `e0=[O], e1=[O(1)], e2=[O(2)]` of `K_0(P^2)`.
Line-bundle cohomology gives its Euler matrix

```
U = [[1,3,6],
     [0,1,3],
     [0,0,1]].
```

Set `w=-e0+e1`, `c1=-e0+2e1`, and `c2=e2`. This is an integral basis, since
the column-change matrix has determinant -1. In this basis the Euler form is

```
[[-1,-3,-3],
 [ 0,-1, 0],
 [ 0, 0, 1]].
```

Thus the integral lattice splits semiorthogonally into rank-one and rank-two
unimodular sublattices, both with determinant -1, although P^2 has a full
exceptional collection and satisfies Hodge positivity.

The rank-two negative block can even have all entries strictly positive.
Replace `(c1,c2)` by `(f1,f2)=(c1+2c2,2c1+3c2)`, another integral basis of that
summand. Its Euler matrix becomes

`[[3,4],[4,5]]`, with determinant -1.

The entire matrix in `(w,f1,f2)` is

```
[[-1,-9,-15],
 [ 0, 3,  4],
 [ 0, 4,  5]],
```

whose determinant is one. Hence ambient geometric Hodge positivity, integral
unimodularity, a semiorthogonal lattice splitting, and positivity of the
candidate rank-two block's entries do not force its determinant sign.
Actual categorical admissibility is the missing condition in this example.

## 5. Discriminator and disposition

The meaningful next discriminator for this route would be a property of the
actual Fourier–Mukai projector for the ordinary-algebra realization that
forces the graded/full-Lefschetz condition above, or otherwise controls the
Todd compression. The published realization theorem supplies no such
compatibility. The simplest admissible ordinary examples already rule out
universal Todd invariance and universal grading/Lefschetz stability.

Alternatively, one needs a separate positive-sign theorem for the specific
Orlov residual dg categories. Their sign is exactly det C(A), and repeated
ambient realizations only transport it. No field assumption extracted from
the two source theorems repairs this missing categorical input.

The new source therefore gives conditional geometric criteria but no
field-wide CDC proof. The [construction-level follow-up](2026-10-24-022824-orlov-auslander-residual-and-its-finite-length-heart.md)
locates the remaining sign in the algebraic Auslander residual before geometry.
No data/ outputs are involved.

## Canonical implications

Keep ambient geometric positivity separate from positivity for an admissible
subcategory. The relative Todd and Lefschetz conditions above are additional
hypotheses, not consequences of geometric realization. The full proof goal
remains unresolved; retain this source-use boundary in the active route map.
