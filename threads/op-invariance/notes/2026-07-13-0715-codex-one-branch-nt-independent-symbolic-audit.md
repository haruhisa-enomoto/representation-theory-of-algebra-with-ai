Date: 2026-07-13 07:15 JST
Agent: codex
Type: proof

# Independent symbolic proof of the normalized one-branch tensor identity

## Outcome

I independently reconstructed the one-exceptional-mesh reduction in
`2026-07-13-0655-codex-one-branching-mesh-packet-handoff.md` and
`2026-07-13-0700-codex-one-branch-local-tensor-reduction.md`.  The remaining
normalized tensor identity `(NT)` is true.  In fact its local sum has a closed
normal form whose only nontrivial correction is symmetric in the two
one-sided wall counts.

Consequently, combining the local ladder reduction with the sigma-string
factorization proves the following class theorem.

> **One-branch TQ theorem.**  Let `Gamma` be a finite acyclic exact
> multiplicity-free marked translation quiver for which every nonprojective
> mesh is nonempty and singleton except possibly one mesh.  If the full vertex
> set is good for both factor ladders, then the Q and S ladder profiles agree.

In particular, over an algebraically closed field, OP holds for every basic
representation-finite algebra whose AR quiver is acyclic and for which at
most one almost-split sequence has decomposable middle term, provided that
the summands in that middle occur with multiplicity one.

The proof below is independent of a pointwise matching of arm states; such a
matching is false.  Cancellation occurs after the complete Boolean sum.

## 1. The sigma-induced variables, rather than free arm weights

Let the exceptional mesh end at `b`, put `a=tau(b)`, and write its predecessor
set as `N`.  Partition

```text
C=N cap P cap I,       U=N cap (P-I),
V=N cap (I-P),         W=N-(P union I),

c=|C|,                 p=|U|,
i=|V|,                 n=|W|.
```

Put

```text
e_Q=1_(a in P),        e_S=1_(b in I),
r=1+t.
```

The singleton meshes adjacent to the branch impose the following relations.
They are the information lost if the arm-state weights are treated as freely
independent.

1. Every member of `V union W` is, on Q, a singleton leaf rooted at `a`.
   Hence it may be selected only when `e_Q=1` and `a` is selected.
2. Every member of `U union W` is, on S, a singleton leaf rooted at `b`.
   Hence it may be selected only when `e_S=1` and `b` is selected.
3. A member of `U` has no ordinary Q leaf outside the exceptional packet.
   Indeed, if `u=tau(x_u)` and a singleton arrow `u->x` existed, translation
   incidence would put `x` in the singleton mesh ending at `x_u`, whose unique
   predecessor is `b`; thus `x=b`, the exceptional endpoint.  The dual
   statement holds for `V` on S.
4. For `d in C`, ordinary singleton leaves rooted at `d` pair rootwise under
   sigma reversal.  If their common number is `d_d`, selecting `d` and an
   arbitrary subset of those leaves has the same weight on both sides:

   ```text
   w_d=t r^(d_d).
   ```

Thus all common-wall decorations enter through the single product

```text
X=product_(d in C) (1+w_d).                                  (1.1)
```

All positive ordinary star degrees outside this packet pair along the
remaining finite sigma strings.  After those common factors are cancelled,
only degree-zero wall variables remain.  Since `|P|=|I|`, their imbalance is
exactly the imbalance of the central wall sets

```text
P_0={a if a in P} union C union U,
I_0={b if b in I} union C union V.
```

Therefore the global comparison is precisely

```text
L_Q/r^(c+p+e_Q) = L_S/r^(c+i+e_S).                            (NT)
```

This also verifies that `(NT)` contains the entire sigma-induced singleton
environment: no independent weights may be attached to `U,V,W`.

Finally, goodness of the full vertex set supplies the only endpoint
restrictions used below.  If a member of `V union W` exists, its full-set Q
ladder is the singleton ladder rooted at `a`; it can reach an old wall only
when `a in P`.  Dually,

```text
e_Q=0  implies i=n=0,
e_S=0  implies p=n=0.                                       (1.2)
```

The stronger full-coverage conditions on the exceptional mesh are not needed
for the algebraic identity.

## 2. Exact closed form for one side

Let `L(e;p,i,n;X)` denote the Q local sum, with `e=1_(a in P)`.  It includes
the choices of the central wall roots and their singleton leaves, the branch
endpoint `b`, and all immediate successors `x_y=tau^(-1)y`, `y in U union W`.

For a fixed arm state `T subset N`, the independently reconstructed branch
calculation is

```text
H_Q(T) = [T cap (C union U) nonempty]
         or [a selected and |T cap (V union W)|>=2],

b contributes       1+t 1_(H_Q(T)) r^m,

m=#{y in U union W : H_Q(T-{y})}.                            (2.1)
```

Members of `V union W` are selectable only with the selected root `a`, as in
Section 1.  Formula `(2.1)` is therefore a complete finite Boolean sum.

The closed form is

```text
L(0;p,i,n;X)
 = X r^p (1+t r^(p+n))
   - t r^(p+n-1)(r+p t^2),                                  (2.2)

L(1;p,i,n;X)
 = X r^p (1+t r^(i+n))(1+t r^(p+n))
   - t r^p G_(p,i,n),                                       (2.3)
```

where

```text
G_(p,i,n)
 = r^(n+1)
   +(p+i+n)t^2 r^n
   +(pi+n(p+i))t^4 r^(n-1)
   +binom(n,2)t^4(1+r)r^(n-2).                              (2.4)
```

Negative displayed exponents in `(2.2)` or `(2.4)` cause no problem: their
coefficients vanish in the only boundary cases where they could occur, and
the expressions are Laurent normal forms of polynomials.

The crucial feature is visible:

```text
G_(p,i,n)=G_(i,p,n).                                        (2.5)
```

## 3. Derivation by the exceptional small states

Use as baseline the Boolean sum in which the branch endpoint and all of its
`p+n` immediate successors are eligible.  Ordinary arm choices then give

```text
K_e=r^p(1+e t r^(i+n))(1+t r^(p+n)),                         (3.1)
```

and any nonempty selected subset of `C` really has this behavior.  Hence the
baseline contribution is `X K_e`.  Corrections occur only when no member of
`C` is selected.

For `e=0`, the `V,W` arms are forced absent.  If no `U` arm is selected, the
branch endpoint is actually ineligible, giving deficit `-t r^(p+n)`.  If
exactly one `U` arm is selected, deletion of that arm destroys coverage for
its associated successor; the total deficit is

```text
-p t^3 r^(p+n-1).
```

Their sum proves `(2.2)`.

Now let `e=1`.  When `a` is absent, the same two deficits occur.  When `a` is
present, write `k` for the number of selected `U` arms and `q` for the number
of selected `V union W` arms.  Every state agrees with the baseline except

```text
k=0, q<=1;       k=1, q<=1;       k=0, q=2.                  (3.2)
```

The first family says that the branch endpoint is not covered; the second
loses the successor indexed by the unique selected `U`; in the last family,
each selected `W` loses its own successor.  Summing these states gives

```text
-t r^(p+n) - p t^3 r^(p+n-1)
-t^2 r^(p+n) -(i+n)t^3 r^(p+n)
-p t^4 r^(p+n-1)-p(i+n)t^5 r^(p+n-1)
-in t^5 r^(p+n-1)
-binom(n,2)t^5(1+r)r^(p+n-2).                               (3.3)
```

Using `r=1+t`, the first six terms group exactly as

```text
-t r^p [r^(n+1)+(p+i+n)t^2 r^n
         +(pi+n(p+i))t^4 r^(n-1)],
```

and the last term supplies the final summand of `(2.4)`.  This proves
`(2.3)`--`(2.4)` directly from the full Boolean enumerator.

As a diagnostic independent of this derivation, a scratch symbolic enumerator
which retains every arm choice, successor eligibility, and the empty/nonempty
`C` distinction agrees with `(2.2)`--`(2.4)` for both endpoint types and all
`0<=p,i,n<5` (250 symbolic parameter tuples).  This bounded check is not proof
input and is not promoted to a permanent computation.

## 4. Proof of `(NT)`

There are four endpoint cases.

If `e_Q=e_S=1`, divide `(2.3)` by the relevant central-wall powers.  Both
sides become

```text
r^(-c) [ X/r (1+t r^(p+n))(1+t r^(i+n))
         -t/r G_(p,i,n) ],                                  (4.1)
```

by the symmetry `(2.5)`.

If `(e_Q,e_S)=(0,1)`, relation `(1.2)` gives `i=n=0`.  The Q normalization
of `(2.2)` and the S normalization of `(2.3)`, with `p` and `i` exchanged,
both equal

```text
r^(-c) [ X(1+t r^p)-t/r (r+p t^2) ].                        (4.2)
```

The case `(1,0)` is dual.  Finally, if both endpoint indicators vanish,
`(1.2)` gives `p=i=n=0`; both normalized sums are

```text
r^(-c)(Xr-t).                                                (4.3)
```

This proves `(NT)` in all full-coverage cases.

## 5. Passage to the class theorem

The branch formula `(2.1)` handles the unique nonsingleton mesh.  Every other
nonwall start is either one of its immediate successors, already included in
`L`, or has the ordinary singleton-star behavior.  The latter factors pair
along sigma strings, as in Section 1.  Multiplying `(NT)` by these common
positive-degree factors and by the correctly balanced degree-zero powers
proves equality of the complete deleted-size polynomials.  Replacing deleted
size by kept size proves the one-branch TQ theorem.

For a basic representation-finite algebra over an algebraically closed field,
the Krull--Schmidt multiplicities in almost-split middle terms are the arrow
multiplicities in the AR quiver.  The stated hypothesis therefore gives the
exact multiplicity-free one-branch TQ conditions.  The full deleted set is
good because the empty additive subcategory is both quotient- and
submodule-closed.  The factor-ladder characterization now identifies the two
ladder profiles with `R_Q(A;q)` and `R_S(A;q)`, proving the algebraic
corollary.

## Proposed ledger changes

None without owner instruction.  If later recorded, `(NT)`, the one-branch
TQ theorem, and its acyclic AR corollary should be `proved/agent`; cite this
note as an independent symbolic proof/audit of the local tensor identity.
