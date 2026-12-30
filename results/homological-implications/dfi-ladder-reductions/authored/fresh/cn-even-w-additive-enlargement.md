# All sources in the even W-only CN tail

Constructing author: `/root/fresh_candidates`, 2026-09-27.
This is an original symbolic construction. Its final application uses the
core/cap bounds supplied by `/root/homological_candidates`; those bounds
are not independently audited here.

## Statement

Use the CN incidence convention of `cn-both-free.md`. Let column h be the
rightmost occupied ordinary column, with b_h selected and a_h free. Let
`d=L-h` be positive and even, and leave every ordinary vertex to the right
of h free. At the fork C1 is selected and D1,C2,D2 are free. Put

```
E=a_(h+1),  T=M ⊕ a_h ⊕ E.
```

For every original source v strictly right of h, its right add(T)
approximation has kernel and middle satisfying

```
K_v ∈ add(E,C1),
T_v ∈ add(a_h,b_h,E,C1).
```

In particular every proper T-kernel is zero. The assertion includes both
ordinary and fork sources. The newly selected source E uses its trivial
approximation.

## Formal generating functions

Translate h to zero. Thus both a_0,b_0 and also a_1=E are selected. All
other ordinary vertices in columns 1,...,d are free. The selected wall
prevents a right-side source from producing retained coordinates to its
left.

Write z for a formal variable and use the same lowercase symbols for the
generating functions of retained coordinates. Write A_i and B_i for the
initial impulses at a_i and b_i, respectively. They are nonnegative
constants; A_1=0. At the fork write c,d_1,d_2 for the generating functions
at C2,D1,D2 and c^0,d_1^0,d_2^0 for their initial impulses. It is enough
to treat arbitrary nonnegative source impulses simultaneously.

First solve the *unclipped* linear recurrence on the free coordinates.
We will prove that its solution consists of polynomials with nonnegative
coefficients. It therefore also solves the actual clipped recurrence.

Put X=a_d, Y=b_d. The fork equations are

```
d_1=d_1^0+zX,
c=c^0+zY-z²d_2,
d_2=d_2^0+zX-z²c,
X=A_d+z b_(d-1)+z c-z²Y,
Y=B_d+z a_(d-1)+z d_1+z d_2-z²X.
```

Set

```
F=X-z b_(d-1),  G=Y-z a_(d-1).
```

Cancellation in these equations gives

```
F=A_d+z c^0-z³d_2,
G=B_d+z d_1^0+z d_2,
S:=F+z²G=A_d+z c^0+z²B_d+z³d_1^0.
```

In particular S is a nonnegative polynomial containing only initial
impulses.

For the ordinary strip introduce

```
α_i=a_i-z b_(i-1)   (i≥2),
β_i=b_i-z a_(i-1)   (i≥1).
```

The ordinary recurrence is exactly

```
α_i=A_i+z α_(i+1),
β_i=B_i+z β_(i+1),
α_d=F, β_d=G.
```

Consequently, with empty sums equal to zero,

```
P_i=Σ_(j=i)^(d-1) z^(j-i) A_j,
Q_i=Σ_(j=i)^(d-1) z^(j-i) B_j,
α_i=P_i+z^(d-i)F,
β_i=Q_i+z^(d-i)G.
```

Recover the coordinates successively from a_1=0 and

```
a_i=z b_(i-1)+α_i,  b_i=z a_(i-1)+β_i.
```

Let `U_r=1+z⁴+...+z^(4r-4)` for r≥1 and U_0=0. Pairing each α-term with
the following zβ-term shows, for each i≥2,

```
a_i=P_i^a+z^(d-i) U_floor(i/2) S,
```

where P_i^a is the nonnegative polynomial obtained by retaining only the
P- and Q-terms in this successive expansion. The analogous expansion of
b_i, including i=1, gives

```
b_i=P_i^b+z^(d-i+2) U_floor((i-1)/2) S+z^(d-i)G.
```

Here P_i^b is again a nonnegative sum of P- and Q-terms. To see the final
coefficient of G explicitly, the unpaired expression has coefficients
`z^(d-i+2)U_r` on F and `z^(d-i)U_(r+1)` on G, with
r=floor((i-1)/2); substituting F=S-z²G uses
`U_(r+1)-z⁴U_r=1`.

Thus every a_i is already a nonnegative polynomial. Every b_i will be
one once d_2, and hence G, is shown nonnegative.

## The remaining fork coordinate is nonnegative

Write d=2m. At the terminal column the preceding expansions read

```
X=P_X+U_m S,
Y=P_Y+z²U_(m-1)S+G,
```

where the source-only polynomials are explicitly

```
P_X=Σ_(r=0)^(m-1)
       (z^(2r)P_(d-2r)+z^(2r+1)Q_(d-2r-1)),
P_Y=Σ_(r=0)^(m-1) z^(2r)Q_(d-2r)
       +Σ_(r=0)^(m-2)z^(2r+1)P_(d-2r-1).
```

The equations for c and d_2 now yield

```
c=c^0+zP_Y+z³U_(m-1)S+zB_d+z²d_1^0,
d_2=d_2^0+zA_d+z(P_X-z²P_Y).
```

The difference in the last line is nonnegative, despite its presentation.
Indeed, fix an ordinary source impulse A_j, 2≤j≤d-1. Its contributions
to P_X are indexed by the even integers i with 2≤i≤j, with exponent
d+j-2i. Its contributions to z²P_Y are indexed by odd i with 3≤i≤j,
with exponent d+j-2i+2. They cancel in pairs, leaving z^(d-j) if j is
even and zero if j is odd. For B_j, 1≤j≤d-1, interchange the parity of
the indexing integers; the remainder is z^(d-j) if j is odd and zero
if j is even. Therefore the exact formula is

```
d_2=d_2^0
    +Σ_(2≤j≤d, j even) z^(d-j+1) A_j
    +Σ_(1≤j≤d-1, j odd) z^(d-j+1) B_j.
```

Every coefficient is nonnegative. Hence G, all b_i, and d_1 are
nonnegative polynomials as well; c is nonnegative by its displayed
formula. This constructs a finite polynomial solution on all free
coordinates. Uniqueness of the second-order recurrence, or induction on
the coefficient of z, shows that it is exactly the original clipped
recurrence. No negative residual occurs at a free coordinate.

## Kernel support and the Hom bound

The full selected wall blocks every retained term farther left. Neither
wall vertex can be a negative output: its τ-mate is also selected and
has retained coefficient zero. Hence the only possible negative selected
coordinates are E and C1. This proves K_v∈add(E,C1). Selected middle
terms can occur only at the two wall vertices, E, and C1, proving the
other asserted inclusion. The polynomial construction proves the
statement for every free ordinary or fork source, not only sources
entering from the core.

Let F_M=Hom_R(M,−). The separately constructed no-incoming core/cap
interface supplies

```
pd F_M(a_h)≤3,  pd F_M(E)≤2.
```

Since b_h and C1 are selected in M, their Hom modules are projective.
Applying F_M to the right add(T)-approximation gives a short exact
sequence

```
0 -> F_M(K_v) -> F_M(T_v) -> F_M(v) -> 0.
```

Surjectivity after F_M follows from M∈add(T); no surjectivity of the
underlying R-module approximation is assumed. Its end terms satisfy

```
pd F_M(K_v)≤2,  pd F_M(T_v)≤3,
```

so pd F_M(v)≤3 for every original right-tail/fork source. This is the
required arbitrary-source extension of the even W-only cap construction.
It asserts a projective-dimension bound, without requiring an exact
identification of every original proper kernel graph.

## Scope and provenance

The proof is symbolic for every positive even d. No bounded census or
algebra/module computation is a proof dependency, and no computational
certificate is claimed. The opposite boundary is irrelevant to the
add(T) construction because the full wall isolates the tail. The two
displayed original-core projective-dimension bounds remain supplied
inputs with their constructing author's provenance. No independent
audit, canonical edit, or data output was performed.
