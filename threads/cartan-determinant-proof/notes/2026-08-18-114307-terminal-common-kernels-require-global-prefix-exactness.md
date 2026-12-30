# Terminal common kernels require global prefix exactness

Date: 2026-08-18T11:43:07+09:00

Agent: codex; the common-kernel audit and stress tests were supplied by
internal agent `minimal_cobar` and independently audited by lead codex

## Status

The terminal-star cohomology formula, the associativity complex, and the
formal local countermodel below are proved/agent.  They identify a precise
obstruction to the next minimal-cobar proof step.  No determinant theorem
for global dimension at least four is proved.

Update (2026-08-18): the global two-sided prefix theorem proposed here is now
proved for the actual terminal twist tuples in
[`2026-08-18-120905-two-sided-prefix-excision-gives-selected-common-kernels.md`](2026-08-18-120905-two-sided-prefix-excision-gives-selected-common-kernels.md).
The local impossibility result and formal countermodel below remain valid.

## 1. Exact terminal-star cohomology

Retain Claim 43's finite unshifted right twisted resolution over the proper
minimal Yoneda `A_infinity` algebra `E`.  In rank two, suppose the top is
supported in the corner

```text
T=e_a E^D e_d.
```

Let `b` be the other row vertex.  In the resolution of `S_a`, cut immediately
before the last cell of type `a`.  Strong no-loop makes every twist among the
later type-`b` cells zero, so the terminal quotient has the exact form

```text
Q_L^q=e_aE^q direct_sum (e_bE^q)^r,
d_Q(v;u_1,...,u_r)=(L_q(u_1,...,u_r);0,...,0),
L_q(u_1,...,u_r)=sum_p m_2(alpha_p,u_p).             (1)
```

It follows directly that

```text
H^q(Q_L)=coker L_(q-1) direct_sum ker L_q.           (2)
```

Claim 43 gives surjectivity of `L_(D-1)`.  If `F_L` is the discarded prefix,
the long exact sequence for `F_L -> P_a -> Q_L` gives

```text
H^D(F_L)
  ~=coker L_(D-2) direct_sum ker L_(D-1).            (3)
```

The opposite resolution gives the analogous right-product formula

```text
H^D(F_R)
  ~=coker R_(D-2) direct_sum ker R_(D-1).            (4)
```

Thus the top-product kernels are not unseen terminal boundaries: each is a
direct summand of the top cohomology carried by its discarded prefix.  The
two prefix groups arise from different resolutions and have no automatic
chain-level identification.

## 2. What the local identities actually say

Every twist in either terminal star points directly from a tail cell to the
root.  There is no composable string of two twists.  Since `m_1=0`, the local
Maurer--Cartan equation is therefore vacuous.

The first identity shared by the left and right top products is ordinary
associativity.  Put

```text
A=e_aE^1e_b,       B=e_cE^1e_d,
U=e_bE^(D-1)e_d,   V=e_aE^(D-1)e_c,
W=e_bE^(D-2)e_c,   T=e_aE^De_d.
```

The two top products `A tensor U -> T` and `V tensor B -> T` are surjective.
Associativity gives the complex

```text
A tensor W tensor B --d_1--> (A tensor U) direct_sum (V tensor B)
                         --d_0--> T -> 0,            (5)
```

where

```text
d_1(alpha tensor z tensor beta)
 =(alpha tensor m_2(z,beta),m_2(alpha,z) tensor beta),
d_0(x,y)=m_2(x)-m_2(y).
```

The arity-three Stasheff identity proves exactly

```text
im d_1 subseteq ker d_0.                             (6)
```

It does not prove equality.  Minimality removes the `m_1m_3` terms, so an
`m_3(alpha,z,beta)` value cannot repair (6) locally.

## 3. A sharp local countermodel

Use the proper graded two-vertex bimodule dimensions

```text
B_0=I,
B_1=[[0,3],[3,0]],
B_2=[[3,2],[2,6]],
B_3=[[1,5],[5,9]],
B_4=[[2,9],[9,0]],
B_5=[[9,0],[0,0]].                                  (7)
```

Their Euler matrix is

```text
sum_q (-1)^q B_q=[[-4,3],[3,-2]]=[[2,3],[3,4]]^(-1),
```

so this is the determinant-negative unimodular formal table from Claim 42.
Make it a strictly unital associative graded algebra by choosing three
arrows in each off-diagonal direction, bases

```text
U=e_2E^4e_1=<u_1,...,u_9>,
V=e_1E^4e_2=<v_1,...,v_9>,
T=e_1E^5e_1=<t_1,...,t_9>,
```

and defining only

```text
alpha_j u_i=t_i,                  v_i beta_j=t_i
```

among positive-degree products.  Set every `m_n`, `n>=3`, to zero.  This is
associative because every nonzero reduced product lands in top degree.  Both
top products are surjective, no degree-one loop exists, and every local
Stasheff and Maurer--Cartan identity holds.  But the products adjacent to
`W=e_2E^3e_2` vanish, so

```text
d_1=0,                         dim ker d_0=45.        (8)
```

This is not an ordinary-algebra counterexample: it lacks the full exact
twisted resolutions, and Claim 42 already excludes (7) by quadratic relation
capacity.  Its exact force is negative: properness, no loops, terminal
surjectivity, and all local `A_infinity` identities cannot imply middle
exactness in (5).

## 4. Actual-algebra stress tests and the global target

For Happel's rank-two global-dimension-three algebra, both top products have
one-dimensional kernels and (5) is middle-exact; the common predecessor is
the quadratic-dual overlap word.  Thus injectivity of either top product is
false even in a positive actual algebra, while the proposed global comparison
passes this test.

For the pure-`m_3` cyclic Nakayama model with Kupisch series `(3,4,3,5,4)`,
higher operations re-enter after crossing the terminal cut.  Therefore a
proof cannot freeze the `m_2` page.

The audit isolated the following genuinely global statement:

> The full right and opposite minimal unshifted resolutions induce a filtered
> enhancement of (5), exact at the middle term, whose higher pages transport
> the two prefix obstruction groups (3)--(4) to common predecessors.

Claim 44 now proves its selected-twist form by two-sided prefix excision.
Neither terminal-cell induction nor a local Stasheff calculation could have
done so; the universal arrow-space upgrade remains false without additional
input because Happel's terminal twists do not span all arrows.

## Canonical implications

- The former “common terminal kernel” attack is closed in its local form.
- Claim 44 supplies global selected prefix exactness; its actual predecessor
  rank, rather than universal arrow-space spanning, is the present frontier.
- Any proposed proof must pass both Happel's noninjective top products and the
  pure-`m_3` higher-page stress test.
