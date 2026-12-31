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

### 3. Sorting ascents for representation-directed algebras

Status: proved/agent

Statement: Let `A` be basic representation-directed over an algebraically
closed field. On the Bruhat interval of the reduced Auslander–Reiten word
`ω` for `A`, order elements by inclusion of their lexicographically first
reduced supports in `ω`. The joint enumerator of size and extreme count
in `L_Q(A)` is `Σ_w q^(|ind A|−ℓ(w)) t^udeg(w)`, using upper covers in
this order. The reversed word gives the conormal formula. In simply
laced hereditary Dynkin type one uses the full Weyl group and the
orientation-adapted `c`-sorting word for the longest element.

Evidence:

- [Dynkin formula](notes/2026-07-30-235504-dynkin-sorting-ascent-formula.md)
- [Directed formula and reflection test](notes/2026-12-31-175828-ultra-log-concavity-fails-in-type-a.md#the-sorting-formula-beyond-hereditary-algebras)

Dependencies: `fac-minimal-polynomial:1`, `op-invariance:14`.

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
satisfies the normalized coefficient inequalities of Claim 6.  The comb
case is the equioriented product in Claim 2; the balanced four-leaf
tree gives the outward-`A_3` polynomial
`(1+t)^2(1+4t+t^2)`.

Evidence:

- `notes/2026-07-30-235504-dynkin-sorting-ascent-formula.md`

Dependencies: `fac-minimal-polynomial:2`, `fac-minimal-polynomial:3`.

### 5. Products and conormal dominance for string algebras of out-degree at most one

Status: proved/agent

Statement: Let `A` be a finite-dimensional string algebra over any field
whose quiver has out-degree at most one. For each vertex write `m,n` for its two
maximal incoming path lengths, one per final arrow and zero if absent.
For `P_d = ∏_(i=1)^d (1+t(q+...+q^i))` the joint enumerator `B_A(q,t)`
of size and extreme count in `L_Q(A)` is `∏_v P_(m+n+1)/(P_m P_n)`.
Both `F_A` and `F_(A^op)` have only negative real roots.
The differences `(F_(A^op)(t)−F_A(t))/(t−1)` and
`B_(A^op)(q,1+u)−B_A(q,1+u)` have nonnegative coefficients.
Each vanishes identically exactly when all in-degrees are at most one.

Evidence:

- [Product formula, summand counts and Boolean intervals](notes/2026-12-31-175828-minimal-generators-at-each-level-for-string-algebras.md)

Dependencies: `fac-minimal-polynomial:1`, `op-invariance:4` (grid model).

### 6. Fac-minimal ultra-log-concavity fails in hereditary type A

Status: refuted

Statement: The assertion that `p_k = [t^k] F_A(t) / binom(|ind A|,k)`
is log-concave for every representation-finite Artin algebra is false.
For each fixed `k ≥ 4` there are arbitrarily large oriented lines whose
path algebras over every field satisfy `p_k² < p_(k−1) p_(k+1)`.

Evidence:

- [Family and counting proof](notes/2026-12-31-175828-ultra-log-concavity-fails-in-type-a.md)

Dependencies: none.

### 7. Orientation tests on the line

Status: proved/agent

Statement: For any field and any admissible quotient of an oriented
line, `L_Q` is distributive exactly when there is no interior sink.
For the path algebra itself on `n` vertices, with `N=n(n+1)/2`, let
`L,R` be the left and right arrow indices. Then
`[t²] F_A = binom(N,2)−binom(n+1,3)−Σ_(i<j, i∈L, j∈R) i(n−j)`.
The maximum is attained precisely when there is no interior source,
equivalently `F_A = ∏_(i=1)^n (1+i t)`.

Evidence:

- [Orientation tests and the interval recurrence](notes/2026-12-31-175828-ultra-log-concavity-fails-in-type-a.md#the-quadratic-coefficient-in-any-orientation)

Dependencies: `fac-minimal-polynomial:5`.
