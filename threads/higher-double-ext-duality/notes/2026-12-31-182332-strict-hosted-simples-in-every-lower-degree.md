Date: 2026-12-31T18:23:32+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent. Symbolic proof over any field, without a computational search or independent audit.

# Strict hosted simples in every degree and every lower slot

## Statement

Fix a field $k$, an integer $n\ge2$ and any $0\le i\le n-2$.
There is a finite-dimensional $k$-algebra and a simple right module $S$
of grade $n$ embedded in $E_nM$, where $M$ is a simple left module of
grade $n$ and $E_nM$ also has grade $n$. Write $E_a$ for Ext in degree
$a$ into the regular module, alternating sides. Then

$$
E_a E_n S\ne0 \quad\Longleftrightarrow\quad a\in\{i,n\}
\qquad(a\ge0).
$$

In particular, the adjacent vanishing holds and any one specified lower
vanishing can fail in isolation. Passing to the opposite algebra gives
the left-simple convention of the [hosted-simple
criterion](2026-08-07-085757-ext-host-delooping-purity.md). The separation
is for an individual simple.

## A ladder for the degree-zero obstruction

Put $d=n-i\ge2$. Start with a quiver having vertices
$t_0,\ldots,t_d$, $b_0,\ldots,b_d$, $w,v$, and arrows

$$
x_j:t_{j-1}\to t_j,\qquad y_j:b_{j-1}\to b_j
\quad(1\le j\le d),\qquad
z_j:t_j\to b_j\quad(0\le j\le d),
$$

together with $p:w\to b_d$ and $h:b_d\to v$. Read paths from left to
right. Define $A$ by the relations

$$
x_jx_{j+1}=y_jy_{j+1}=0\ (1\le j<d),\qquad
x_j z_j=z_{j-1}y_j\ (1\le j\le d),\qquad
y_d h=z_d h=p h=0.
$$

Besides the stationary paths and the arrows, a basis consists of the
$d$ diagonals $x_jz_j$. Indeed the displayed homogeneous relations
identify the two paths across each square and kill all other paths of
length two. Every path of length three vanishes by these same relations,
using the square relation to bring successive horizontal arrows together.
The smallest case of this family, $d=2$, has eight vertices and dimension
nineteen.

Write $P_u=e_uA$ and $Q_u=Ae_u$. Let $S_0$ be the simple right module at
$b_0$. It has projective resolution

$$
0\to P_v\xrightarrow{h}P_{b_d}\xrightarrow{y_d}P_{b_{d-1}}
\to\cdots\xrightarrow{y_1}P_{b_0}\to S_0\to0.
$$

Indeed each bottom-row projective has a single outgoing arrow spanning
its radical. After dualizing, the maps are right multiplications by the
successive $y_j$ and then by $h$. For $j<d$, multiplication by $y_{j+1}$
on $Q_{b_j}$ sends $e_{b_j},z_j$ to $y_{j+1},x_{j+1}z_{j+1}$. The only
other basis vectors, present for $j\ge1$, are $y_j,x_jz_j$, precisely
a basis for the kernel and the preceding image. At the last bottom
vertex, the kernel of multiplication by $h$ is spanned by

$$
y_d,\ x_dz_d,\ z_d,\ p.
$$

The first two form the preceding image. Modulo that image, $z_d$ spans
the simple left module $M_0$ at $t_d$, while $p$ spans the projective
left simple $Q_w$. Consequently

$$
\operatorname{grade} S_0=d,\qquad E_d S_0\simeq M_0\oplus Q_w.
$$

The top row gives a projective resolution of $M_0$ by right
multiplications,

$$
0\to Q_{t_0}\xrightarrow{x_1}Q_{t_1}\to\cdots
\xrightarrow{x_d} Q_{t_d}\to M_0\to0.
$$

Indeed $Q_{t_j}$ has basis $e_{t_j},x_j$ for $j>0$, and $Q_{t_0}$ is
simple. In the dual complex, left multiplication by $x_j$ on $P_{t_j}$
maps $e_{t_j},z_j$ to $x_j,x_jz_j$. Its kernel is zero for $j=d$ and
is spanned by $x_{j+1},x_{j+1}z_{j+1}$ for $j<d$. This proves

$$
E_a M_0=0\quad(a\ne d),\qquad E_dM_0=B:=P_{t_0}/x_1P_{t_1}.
$$

The dual complex, augmented by $B$, is a projective resolution of $B$.
Dualizing again recovers the top-row complex. Thus $B$ has grade $d$.
Its basis consists of the classes of $e_{t_0},z_0$. The second spans a
copy of $S_0$, since $z_0y_1=x_1z_1$ is zero in the quotient. This is
the required embedding. We have proved

$$
E_a E_d S_0\simeq
\begin{cases}
P_w & a=0,\\
B   & a=d,\\
0   & \text{otherwise}.
\end{cases}
$$

The commutative squares produce the embedding through the class of
$z_0$. The extra arrow $p$ contributes the projective summand of the
first Ext module, hence the isolated lower obstruction.

## Choosing the missing degree

Let $R$ be the radical-square-zero algebra of the line
$0\to1\to\cdots\to i$, taking $R=k$ for $i=0$. Let $U$ be its right
simple at $0$ and $V$ its left simple at $i$. Then $E_i^R U=V$ and
$E_i^R V=U$, with all other Ext degrees zero. Indeed the right projectives
along the line resolve $U$, and their duals in reverse order resolve $V$,
since each nonzero radical is spanned by the corresponding arrow.

Over $A\otimes_k R$ take $S=S_0\otimes U$ and $M=M_0\otimes V$,
both one-dimensional and simple. For tensor products of our modules
the Ext groups into the regular module decompose as

$$
E_a^{A\otimes R}(X\otimes Y)\simeq
\bigoplus_{j+\ell=a} E_j^A X\otimes E_\ell^R Y.
$$

Indeed tensoring the projective resolutions over $k$ and totalizing
gives a projective resolution. Its dual is the total tensor product of
the duals by finite projectivity. Over a field the cohomology splits as
displayed. The argument works on either side.

It follows that $S,M$ have grade $d+i=n$, and $S$ embeds in
$E_nM=B\otimes U$, which also has grade $n$. Moreover

$$
E_n S=(M_0\oplus Q_w)\otimes V,\qquad
E_a E_n S\simeq
\begin{cases}
P_w\otimes U & a=i,\\
B\otimes U   & a=n,\\
0 & \text{otherwise}.
\end{cases}
$$

This proves the statement for every allowed pair $(n,i)$.

## Canonical implications

The strict hosted-simple target is settled. The adjacent obstruction in
the Ext-host theorem can vanish while any prescribed lower double-Ext
group is nonzero. Its module-level delooping bound applies to these
simples. No simultaneous verification of the hypotheses for all simples
of one algebra is claimed.
