Date: 2026-12-31T19:00:11+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent refutation over every field. No independent audit or owner check.

# A pure incidence algebra which is not Auslander regular

## Result

There is a bounded poset of sixteen elements whose incidence algebra
over every field has global dimension four and a pure minimal injective
coresolution of the regular right module, but fails the Auslander bound
already in degree one.

This refutes Conjecture A and the proposed unrestricted global
higher-grade interval obstruction from [claim 9](../CLAIMS.md).
It also answers negatively the general question in
Gottesman–Klász–Kleinau–Marczinzik, arXiv:2511.03385v2, TeX lines
468–471. The argument below gives all the coresolutions and treats
arbitrary submodules of the full terms, including mixed submodules.
No computation or restriction on the characteristic is needed.

## The poset

Use indices $i,j\in\{1,2\}$ and let $\bar i=3-i$. Take a minimum $0$
and maximum $1$. The covers, written upwards, are

$$
\begin{aligned}
  &0\lessdot a_i,b_j,\\
  &a_i,b_j\lessdot e_{ij},\\
  &e_{ij}\lessdot u_i,v_j,\\
  &u_i\lessdot U,\qquad v_j\lessdot V,\\
  &U,V\lessdot 1 .
\end{aligned}
$$

There are no other covers. Interchanging $a$ and $b$, interchanging
$u,U$ with $v,V$ and transposing the subscripts of $e$ gives a symmetry.
The common lower bounds of $U,V$ have four maxima $e_{ij}$, so the
poset is not a lattice.

Let $A$ be its incidence algebra over a field $K$. All modules are
right modules. Use $P_x$ and $I_x$ for the thin modules on the
principal up-set and down-set at $x$, respectively. For a down-set
$D$ write $K[D]$ for its thin module, with one copy of the field at
each vertex in $D$ and identity maps inside $D$.

## The complete minimal coresolutions

In each row the module in the first column embeds in the degree-zero
term. Blank entries are zero. Include the transposed rows by symmetry.

| Module | Degree 0 | Degree 1 | Degree 2 | Degree 3 | Degree 4 |
|---|---|---|---|---|---|
| $P_0$ | $I_1$ | | | | |
| $P_{a_i}$ | $I_1$ | $I_{u_{\bar i}}$ | | | |
| $P_{e_{ij}}$ | $I_1$ | $I_{u_{\bar i}}\oplus I_{v_{\bar j}}$ | $I_{e_{\bar i\bar j}}$ | | |
| $P_{u_i}$ | $I_1$ | $I_V\oplus I_{u_{\bar i}}$ | $\bigoplus_j I_{e_{\bar i j}}$ | $I_{a_{\bar i}}$ | |
| $P_U$ | $I_1$ | $I_V\oplus I_{u_1}\oplus I_{u_2}$ | $\bigoplus_{i,j} I_{e_{ij}}$ | $I_{a_1}\oplus I_{a_2}$ | |
| $P_1$ | $I_1$ | $I_U\oplus I_V$ | $\bigoplus_{i,j} I_{e_{ij}}$ | $\bigoplus_i I_{a_i}\oplus\bigoplus_j I_{b_j}$ | $I_0$ |

Here is a verification of exactness and minimality. At every step
use the injective envelope, so it suffices to identify each cokernel.
Every $P_x$ has envelope $I_1=P_0$ and cokernel $K[D_x]$ for
$D_x=P\setminus\uparrow x$. The envelope of $K[D]$ is
$\bigoplus_{z\in\max D} I_z$, via the diagonal restrictions, since it
contains precisely the same socle. For two maxima its cokernel is
the thin module on the intersection of the two principal ideals,
by taking the difference of coordinates.

The first three rows follow immediately. In fact
$D_{a_i}=\downarrow u_{\bar i}$ and
$D_{e_{ij}}=\downarrow u_{\bar i}\cup\downarrow v_{\bar j}$,
with intersection $\downarrow e_{\bar i\bar j}$.
For $P_{u_i}$ the two ideals are $\downarrow V$ and
$\downarrow u_{\bar i}$. Their intersection is

$$
 E_{\bar i}=\downarrow e_{\bar i 1}\cup\downarrow e_{\bar i 2}.
$$

The two ideals defining $E_{\bar i}$ intersect in
$\downarrow a_{\bar i}$, giving the next row of the table.

For $P_U$, the maximal elements of $D_U$ are $V,u_1,u_2$.
The intersection of $\downarrow u_1$ and $\downarrow u_2$ is
contained in $\downarrow V$. Thus taking the differences between
the $u_i$ and $V$ coordinates on $E_i$ gives cokernel
$K[E_1]\oplus K[E_2]$. Indeed, at a vertex below $V$, all other
present coordinates may be compared with the $V$ coordinate, and
at a vertex outside $\downarrow V$ there is at most one coordinate.
This proves the $P_U$ row.

Finally $D_1$ has maxima $U,V$, whose principal ideals intersect
in the down-set $E$ of the four vertices $e_{ij}$ and everything
below them. The cokernel $Q$ of
$K[E]\hookrightarrow\bigoplus_{i,j}I_{e_{ij}}$ has dimension one
at each atom $a_i,b_j$ and at the bottom has space
$K^4/K(1,1,1,1)$. Its maps from the bottom to the atoms are the
four differences along rows and columns of the square of coordinates
indexed by $(i,j)$. They have joint kernel zero because equality
along all four edges forces all four coordinates equal. Therefore
the socle of $Q$ lies exactly at the four atoms, and the cokernel
of its embedding in the sum of the four corresponding injectives
has dimension one at the bottom only. This is $I_0$, as required.

Write $I^d$ for the terms of the minimal coresolution of $A_A$.
By the table every $I_z$ occurs in exactly one degree $p_z$, given by

| $z$ | $1$ | $U,V,u_i,v_j$ | $e_{ij}$ | $a_i,b_j$ | $0$ |
|---|---|---|---|---|---|
| $p_z$ | 0 | 1 | 2 | 3 | 4 |

In particular $p_z$ is order reversing. Minimality implies that the
simple $S_z$ has nonzero $\operatorname{Ext}^d_A(S_z,A)$ exactly
in degree $p_z$, since the differentials kill the socles.
Incidence algebras of finite posets have finite global dimension,
as is also seen by resolving simples from the maximal vertices
down. Top Ext into the regular module detects the projective
dimension, so $\operatorname{pd} S_z=p_z$ and the global dimension
is four.

## Purity in all degrees

Let $0\ne N\subseteq I^d$. Every vertex $z$ of its support satisfies
$p_z\ge d$ by the down-set description and order reversal. Since
$\operatorname{Hom}_A(N,I_z)$ is dual to $N e_z$, where $e_z$ here
denotes a primitive idempotent, we get
$\operatorname{Hom}_A(N,I^h)=0$ for $h<d$. In particular the grade
of $N$ is at least $d$.

Any nonzero map from $N$ into an injective that occurs as a summand
of a **last nonzero** degree-$d$ term in the table proves that the
grade is exactly $d$. Indeed the map gives a cycle with no possible
incoming boundary in the Hom complex for that projective.

For $d=0,2,3,4$ every injective type in the column is such a terminal
summand. Project $N$ nontrivially onto one coordinate. For $d=1$,
all four $I_{u_i},I_{v_j}$ are terminal in the atom rows, so the
same argument applies if $N$ is nonzero at any $u_i,v_j$.

It remains to treat $d=1$ when $N$ vanishes at all four of those
vertices. Then $N$ is supported on $\{U,V\}$. Indeed every vertex
below either coatom, other than the coatom itself, lies below a
$u_i$ or $v_j$ on its way up to that coatom. In any one coordinate
of $I^1$ where a vector of $N$ is nonzero at such a lower vertex,
the coordinate remains nonzero on the way up to the label of that
coordinate, contradicting the assumed vanishing. Thus $N$ is a
nonzero sum of copies of $S_U,S_V$. Both simples have grade one
by the table. This proves purity without any need to enumerate
submodules.

## Failure of the Auslander bound

The complement of $\downarrow U$ consists of $v_1,v_2,V,1$.
It is the union of the principal up-sets of $v_1,v_2$ with
intersection $\uparrow V$. Hence there is a minimal projective
resolution

$$
0\longrightarrow P_V\longrightarrow P_{v_1}\oplus P_{v_2}
\longrightarrow P_0\longrightarrow I_U\longrightarrow0
$$

using the signed inclusions and the natural restrictions.
Exactness follows pointwise and the maps between projectives have
entries in the radical since all label inequalities are strict.
Consequently $\operatorname{pd}I_U=2$, although $I_U$ occurs in $I^1$.
By symmetry the same holds for $I_V$. The incidence algebra fails
the Auslander condition.

## Canonical implications

Purity of the minimal injective coresolution fails to imply Auslander
regularity even for bounded incidence algebras. In this example
every simple is perfect and every nonzero submodule of $I_z$ has
grade $p_z$. In particular no principal interval inside any $I_z$
can have grade greater than $\operatorname{pd}S_z$. The finite
calculations in claims 8 and 9 keep their stated scopes.

The expected classification by Auslander regularity, diagonality
and perfection of injectives cannot characterize purity among all
bounded posets. The obstruction to Auslander regularity here is that
two injective types are absent from all last terms. Their lower
vertices are nevertheless detected by other terminal types in the
same column, which suffices for purity.
