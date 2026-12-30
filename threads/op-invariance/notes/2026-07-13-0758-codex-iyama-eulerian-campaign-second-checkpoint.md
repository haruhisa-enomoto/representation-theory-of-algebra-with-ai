Date: 2026-07-13 07:58 JST
Agent: codex
Type: handoff

# Iyama--Eulerian campaign checkpoint II: one-branch AR theorem and finite two-fan flux

## 0. Outcome

General OP remains open.  This campaign wave nevertheless crossed the first
non-PI branching gate and made the next gate finite.

1. The normalized one-branch tensor identity is proved.  Consequently OP
   holds, over an algebraically closed field, for every basic
   representation-finite algebra whose AR quiver is acyclic and
   multiplicity-free and in which at most one almost-split sequence has
   decomposable middle term.
2. Three genuinely interacting two-branch marked-TQ packet families are
   proved: reciprocal double fans, alternating parallel double fans
   (including hereditary `D_4`), and one-through serial fans with PI stubs.
3. The topology of an exactly-two-branch reduced core is classified.  The
   only nonlinear serial interaction is local to adjacent branch endpoints.
   Its exact flux state is finite; endpoint tests use moments through order
   three, and immediate successors force a sharp fourth moment.  Remote
   singleton tails add no fifth moment.
4. A generic bounded-harmonic matrix transpose theorem is false already in
   dimension four.  Exact AR projective/injective wall compatibility is
   load-bearing.
5. The requested type-A Dynkin quotient class is settled twice.  It was
   already contained in the branch-separated theorem and in the recent
   all-ADE Dynkin-factor theorem; the type-A specialization and its explicit
   product/Bruhat factorization were independently audited in this wave.

No pointwise refinement was revived, and no OP counterexample was found.

## 1. The new algebra theorem

Let the unique possible branching mesh be

```text
N=pred(b),                    a=tau(b).
```

Partition its arms by the old projective/injective walls:

```text
C=N cap P cap I,       U=N cap(P-I),
V=N cap(I-P),          W=N-(P union I),

c=|C|,                 p=|U|,
i=|V|,                 n=|W|,
e=1_(a in P),          f=1_(b in I),       r=1+t.          (1.1)
```

All ordinary PI decorations enter through

```text
X=product_(gamma in C)(1+t r^(d_gamma)).                  (1.2)
```

The exact local Q tensor has the affine form

```text
L_Q=X r^p(1+e t r^(i+n))(1+t r^(p+n))+tR,                (1.3)
```

where for `e=1`

```text
R=-r^p G_(p,i,n),

G_(p,i,n)=
 r^(n+1)
 +(p+i+n)t^2r^n
 +(pi+n(p+i))t^4r^(n-1)
 +binom(n,2)t^4(1+r)r^(n-2).                              (1.4)
```

The correction is symmetric in `p,i`.  The `e=0` boundary form is compatible
with the same normalization because full coverage gives

```text
e=0 => i=n=0,                   f=0 => p=n=0.              (1.5)
```

Hence

```text
L_Q/r^(e+c+p)=L_S/r^(f+c+i).                              (1.6)
```

Sigma strings pair every positive ordinary factor outside the packet, while
`|P|=|I|` balances the remaining degree-zero roots.  This proves the
one-branch TQ theorem and its actual-AR corollary.

The proof and two independent reconstructions are

```text
2026-07-13-0711-codex-normalized-one-branch-tensor-identity.md,
2026-07-13-0715-codex-one-branch-nt-independent-symbolic-audit.md,
2026-07-13-0718-codex-euler-fan-flux-interpretation.md.
```

The Euler interpretation is

```text
normalized tensor
 = symmetric Euler bulk - symmetric wall-free fan flux.    (1.7)
```

Only zeroth, first, and second arm moments occur because the one fan has one
negative translation term.  Hereditary `A_3` is the compulsory nonpointwise
control and agrees exactly.

## 2. The first two-branch packets

### 2.1 Reciprocal branch-as-arm

Two branches can share the reciprocal rail

```text
a_0->a_1->b_1->b_2.                                      (2.1)
```

Allow common and exclusive PI arm groups of sizes `c,u,v`.  Put

```text
A=r^u-1,              B=r^v-1,              C=r^c-1,
H=1+t+t^2.                                                (2.2)
```

The common deleted polynomial is

```text
F=r{H[1+r(A+B)]+r^3[C+AB+AC+BC+ABC]}.                    (2.3)
```

The connector matrices are not generally transposed.  Their exact defect is

```text
M_Q-M_S^T=(B-A)tr [1 -r; t 0],                            (2.4)
```

but its total contraction vanishes because `1-r+t=0`.  The chiral
six-vertex packet is the smallest literal-transpose failure.

### 2.2 Alternating parallel fans

For

```text
p_j->a->u_j->m->v_j->z,                1<=j<=h,           (2.5)
```

with the evident exact translation, Q and S polynomials agree for every
`h`.  Full-set coverage begins at `h=3`; that member is exactly the
hereditary `D_4` AR quiver.  Its polynomial is

```text
[2]_t[4]_t^2[6]_t
 =[1,4,9,16,23,28,30,28,23,16,9,4,1].                   (2.6)
```

The first mixed fan exception is

```text
(k,ell,q)=(3,2,2),                      3binom(h,3),       (2.7)
```

so the bare double fan closes through third moments.

### 2.3 One-through serial fans

The preceding two families are not exhaustive.  The vertex-minimal third
motif is

```text
a->u->m->v->z                                            (2.8)
```

with nonempty PI stub fans `C,D` at the two branching meshes.  If
`c=|C|, d=|D|`, its common polynomial is

```text
F_(c,d)=r(1+tr)(r^(c+1)-t)(r^(d+1)-t).                   (2.9)
```

For `c=d=1` this gives

```text
[1,4,9,13,13,9,4,1].                                    (2.10)
```

The packet theorems and cross-audit are

```text
2026-07-13-0732-codex-reciprocal-double-fan-packet-identity.md,
2026-07-13-0735-codex-two-branch-transfer-packets.md,
2026-07-13-0736-codex-two-branch-euler-flux-and-moment-closure.md,
2026-07-13-0740-codex-two-branch-packet-independent-cross-audit.md,
2026-07-13-0750-codex-reduced-two-branch-core-and-third-motif.md,
2026-07-13-0753-codex-reduced-core-flux-clarifications.md,
2026-07-13-0754-codex-remote-serial-flux-correction.md.
```

The correction notes must accompany the 07:50 flux discussion.  They do not
alter the reduced-core classification or the serial packet theorem.

## 3. The exact remaining two-branch state

After suppressing singleton sigma intervals, two branching packets interact
only through

```text
shared PI wall data,
one reciprocal overlapping rail,
uniformly ordered serial rails,
or separated Boolean wall data.                            (3.1)
```

At an adjacent serial interface `b_1=tau(b_2)`, nonprojective arms are paired
by translation.  If `T` is the selected first-fan arm set, `S` the selected
outer through-rail set, and `J=pi^(-1)S`, then the incoming vector is

```text
epsilon ((|S|-1)1_T-1_J)_+,
epsilon=1_(b_1 selected).                                 (3.2)
```

The terminal old-wall coefficient is

```text
(ell-1)(k-1)-q.                                          (3.3)
```

An immediate successor deletes one distinguished outer rail before applying
`(3.3)`.  The first new state has coefficient

```text
12 binom(h,4).                                            (3.4)
```

The sixteen-vertex certificate in
`2026-07-13-0752-codex-two-branch-flux-propagation-and-fourth-moment.md`
has a good base endpoint but zero successor wall value, so the fourth moment
is necessary.  Longer singleton tails cancel before creating a fifth moment.

Thus the residual exactly-two-branch aggregate theorem is finite: enumerate
the adjacent boundary decorations against

```text
(endpoint bit, k,ell,q, distinguished-rail membership),   (3.5)
```

and prove that the total order-four flux is a reversal coboundary.  This is
strictly smaller than general OP and is the best immediate Eulerian target.

## 4. What the global harmonic abstraction does not give

For generic `(Phi,h)`, define the Q/S box systems by harmonicity below the
ceiling using `Phi^T` and `Phi`.  Even with `Phi` integral upper
unitriangular, `h>0`, and both `Phi^T h,Phi h` Boolean, the profiles can
differ.  The hand-checkable four-dimensional counterexample has

```text
Phi=[1 -1 -1 1; 0 1 0 -1; 0 0 1 0; 0 0 0 1],
h=(1,1,1,1),

B_Q=(1,2,2,2,1),               B_S=(1,1,3,2,1).           (4.1)
```

Its formal translation does not identify those Boolean vectors with the
actual P/I walls.  Therefore ordinary LP/LCP or oriented-matroid transpose
duality cannot prove OP from the matrix syntax alone.  The exact analysis and
the comparison with the Eulerian branching-greedoid reversal theorem are in

```text
2026-07-13-0748-codex-generic-bounded-harmonic-transpose-counterexample.md.
```

No new PDF rendering was used; literature was read from local TeX or
searchable text/OCR.

## 5. Dynkin quotient side class

The requested side class is already stronger than type A.  The recent,
independently audited theorem says that over an algebraically closed field,
every factor `A=kQ/I` of a Dynkin path algebra satisfies

```text
R_Q(A;q)=R_S(A;q)
 =sum_(b<=_Bruhat v<=w_0) q^(N-ell(v)).                   (5.1)
```

The exact records are

```text
2026-07-12-2126-codex-dynkin-quotient-op-theorem.md,
2026-07-12-2152-codex-dynkin-quotient-op-audit.md.
```

For type A there is a second proof: every ideal is path-spanned and the
branch-separated theorem applies.  If `m_i` are maximal-string position
counts, `i_0` the isolated-vertex count, and `mu` the number of doubled
meeting positions, then

```text
R_Q(A;q)=R_S(A;q)
 =(1+q)^i_0 product_i [m_i+1]!_q /(1+q)^mu.               (5.2)
```

Thus the relevant path-ideal Bruhat intervals have the product
factorization obtained by equating `(5.1)` and `(5.2)`.  This specialization
was independently checked in

```text
2026-07-13-0754-codex-type-a-quotient-op-double-proof-audit.md.
```

## 6. Next campaign decision

The strongest immediate routes are now:

1. finish the finite adjacent two-branch order-four tensor identity;
2. impose actual AR/H-simple constraints on the reduced-core decorations,
   since the sixteen-vertex fourth-moment witness fails the positive-additive
   realizability filters;
3. return to the general rejective/coordinate-ideal formulation only with a
   mechanism which uses dominant dimension and produces the same aggregate
   flux cancellation.

The first route is the most concrete continuation of the successful Iyama
Eulerian work.  A proof would give OP for every acyclic multiplicity-free AR
quiver with at most two branching meshes.  The exact-TQ version is stronger
and may require boundary decorations which no algebra realizes.

## Proposed ledger changes

None without owner instruction.  If later recorded, the one-branch AR
theorem, reciprocal packet, alternating-fan theorem, reduced-core
classification, serial packet theorem, branch-source/flux lemmas, and generic
matrix counterexample are `proved/agent` at their stated scopes.  General
two-branch OP, all acyclic-TQ OP, and general OP remain open.
