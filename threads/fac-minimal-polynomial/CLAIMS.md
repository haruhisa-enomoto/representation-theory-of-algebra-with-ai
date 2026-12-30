# Claims: fac-minimal-polynomial

### 1. Fac-independence complex and Boolean-interval transform

Status: proved/agent

Statement: For a representation-finite Artin algebra `A`, the subsets
`I subset ind A` whose basic direct sum is normal form a simplicial complex
`Delta_Fac(A)`.  Quotient closure gives a bijection
`Delta_Fac(A) -> L_Q(A)` with inverse `C |-> ex(C)`, and the minimal
nonfaces of `Delta_Fac(A)` are exactly the supports of the rooted circuits
of quotient closure.  If `b_r(A)` is the number of Boolean rank-`r`
intervals in `L_Q(A)`, then
`F_A(1+u)=sum_(r>=0)b_r(A)u^r`.  Thus the coefficients of `F_A` satisfy
the Kruskal--Katona inequalities, and
`F_A'(1)` is the number of covers of `L_Q(A)`.

Evidence:

- `notes/2026-07-30-222941-fac-independence-complex-and-ulc-frontier.md`

Dependencies: none.

### 2. Distributive reduction and the Nakayama formula

Status: proved/agent

Statement: If `L_Q(A)` is distributive, then `F_A(t)` is the antichain
polynomial of the poset on `ind A` defined by
`X<=Y` exactly when `X in Fac(Y)`.  In particular, for a basic Nakayama
algebra whose indecomposable projectives have lengths
`ell_1,...,ell_r`,
`F_A(t)=product_i(1+ell_i t)`.  Hence the Fac-minimal
ultra-log-concavity conjecture holds for Nakayama algebras.  For the
equioriented hereditary algebra of type `A_n`, the coefficient of `t^k`
is the unsigned Stirling number `c(n+1,n+1-k)`.

Evidence:

- `notes/2026-07-30-222941-fac-independence-complex-and-ulc-frontier.md`

Dependencies: `fac-minimal-polynomial:1`.

### 3. Dynkin sorting-ascent formula

Status: proved/agent

Statement: Let `Q` be a simply-laced Dynkin quiver over an algebraically
closed field, let `W=W_Q`, and let `c` be the orientation-compatible
Coxeter element in the right-module convention.  If `omega_c=sort_c(w_0)`
and `P_c` is Armstrong's sorting order on `W` defined by inclusion of the
lexicographically first reduced position sets in `omega_c`, then

```text
F_(kQ)(t) = sum_(w in W) t^udeg_(P_c)(w),
```

where `udeg_(P_c)(w)` is the number of upper covers of `w` in `P_c`.
The formula depends only on the orientation-determined commutation class.
It uses all elements of `W`, not only the `c`-sortable elements.

Evidence:

- `notes/2026-07-30-235504-dynkin-sorting-ascent-formula.md`

Dependencies: `fac-minimal-polynomial:1`.

### 4. Distributive type-A sorting-order product

Status: proved/agent

Statement: Let `Q` have Dynkin type `A_m` over an algebraically closed
field and suppose its orientation-adapted sorting order is distributive.
Let `T` be the binary tree with `m+1` leaves supplied by the type-A
middle-order classification, and for each internal vertex `v` let
`a_v,b_v` be the leaf counts of its two subtrees.  Then

```text
F_(kQ)(t)
 = product_(v in Int(T))
     sum_(r=0)^min(a_v,b_v) binom(a_v,r)binom(b_v,r)t^r.
```

This polynomial is real-rooted with all roots negative, and hence
satisfies the Fac-minimal ultra-log-concavity conjecture.  The comb
case is the equioriented product in Claim 2; the balanced four-leaf
tree gives the outward-`A_3` polynomial
`(1+t)^2(1+4t+t^2)`.

Evidence:

- `notes/2026-07-30-235504-dynkin-sorting-ascent-formula.md`

Dependencies: `fac-minimal-polynomial:2`, `fac-minimal-polynomial:3`.

### 5. Normal/conormal summand equidistribution fails

Status: proved/agent

Statement: Over every field, for
`A=k(1 -> 2 <- 3)`,

```text
F_A(t)     = 1+6t+11t^2+6t^3,
F_(A^op)(t)= 1+6t+10t^2+6t^3+t^4.
```

Thus basic normal and conormal modules are not equidistributed by their
number of indecomposable summands, even though both totals are `24`.

Evidence:

- `notes/2026-07-30-222941-fac-independence-complex-and-ulc-frontier.md`
- `../../data/op-invariance/extreme_point_bivariate_profile.json`

Dependencies: `fac-minimal-polynomial:1`.

### 6. Fac-minimal ultra-log-concavity conjecture

Status: open

Statement: If `A` is representation-finite,
`N=|ind A|`, and `F_A(t)=sum_k a_k t^k`, then

```text
(a_k/binom(N,k))^2
  >= (a_(k-1)/binom(N,k-1))(a_(k+1)/binom(N,k+1))
```

for every internal `k`.

Evidence:

- `notes/2026-07-30-222941-fac-independence-complex-and-ulc-frontier.md`
- `../../results/fac-minimal-polynomial/existing_profile_shape_audit.md`
- `../../data/fac-minimal-polynomial/existing_profile_shape_audit.json`

Dependencies: `fac-minimal-polynomial:1`, `fac-minimal-polynomial:2`.

### 7. Universal real-rootedness fails

Status: refuted; verified-computationally over `GF(2)` for the stated
bowtie algebra

Statement: The assertion that `F_A(t)` is real-rooted for every
representation-finite algebra is false.  For the `GF(2)` bowtie algebra
defined by `FL1_CASES["bowtie"]` in
`lib/python/subcat/faithful_oracle.py`,

```text
F_A(t)=1+11t+42t^2+59t^3+13t^4
      =(t^2+4t+1)(13t^2+7t+1),
```

and the second quadratic has discriminant `-3`.

Evidence:

- `notes/2026-07-30-222941-fac-independence-complex-and-ulc-frontier.md`
- `../../data/op-invariance/extreme_point_bivariate_profile.json`
- `../../results/op-invariance/extreme_point_bivariate_profile.md`

Dependencies: `fac-minimal-polynomial:1`.
