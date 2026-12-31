Date: 2026-12-31T19:01:48+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent. No independent audit or owner check.

# A classification of pure finite posets by order complexes

The problem of Gottesman–Klász–Kleinau–Marczinzik,
arXiv:2511.03385v2, TeX lines 462–466, asks which finite posets
give incidence algebras with a pure minimal injective coresolution.
The criterion below uses the order and cohomology over the given
field. It applies in all characteristics, without assuming Auslander
regularity. There is one specified subset to test per vertex after
the initial degree calculation. For degree one this reduces to a
common-lower-bound condition with no cohomology calculations.

## The classification

Let $P$ be a nonempty finite poset and $K$ a field. Write $\Delta$
for the order complex. For a nonempty order-convex subset $W$
define

$$
 F_W=\uparrow W,\qquad G_W=F_W\setminus W,\qquad
 D_b=P\setminus\uparrow b.
$$

For $b\in P$ put
$$
 H_b^i(W)=H^i\bigl(\Delta F_W,\
       \Delta G_W\ \cup\ \Delta(F_W\cap D_b);K\bigr).
 \tag{1}
$$

Use ordinary relative simplicial cohomology. Here the union is a
union of subcomplexes, so in general it does not mean the full
complex on the union of their vertices. Let
$$
 B(W)=\{i\ge0:H_b^i(W)\ne0\ \text{for some }b\in P\}.
$$

**Theorem.** The incidence algebra $KP$ has a pure minimal injective
coresolution of the regular right module if and only if the following
three conditions hold.

1. For every $z$, $B(\{z\})$ is a singleton $\{p_z\}$.
2. The function $z\mapsto p_z$ is order reversing.
3. For each $z$, form the up-set of the induced poset $\downarrow z$
   given by
   $$
     W_z=\downarrow z\ \setminus\
         \bigcup_{\substack{r<z\\p_r=p_z}}\downarrow r.
   $$
   Then $p_z\in B(W_z)$.

In particular at most $2|P|^2$ relative complexes suffice. This is a
topological classification, without an enumeration of posets by
isomorphism type. The complexes can depend on the field through their
cohomology.

There is also a separate test for any single term. Define
$$
 T_i=\{z:i\in B(\{z\})\},\qquad
 W_{z,d}=\downarrow z\ \setminus\
        \bigcup_{\substack{r<z\\r\in T_d}}\downarrow r
        \quad (z\in T_d).
$$
Then every nonzero submodule of the degree-$d$ term has grade $d$
if and only if
$$
 \downarrow T_d\ \cap\ \bigcup_{h<d} T_h=\varnothing,
 \qquad
 d\in B(W_{z,d})\quad(z\in T_d).
 \tag{2}
$$
An empty term satisfies the condition vacuously.

## Relative cohomology and the occurring labels

For the thin right module $K[W]$ with identity structure maps inside
$W$, there is a natural isomorphism
$$
 \operatorname{Ext}^i_{KP}(K[W],P_b)=H_b^i(W).
 \tag{3}
$$
Indeed use the projective resolution with term in degree $q$
$$
 \bigoplus_{t_0<\cdots<t_q,\ t_0\in W} P_{t_q}.
$$
The differential is the alternating sum of face maps. Deleting the
initial vertex uses the structure map of $K[W]$, so it contributes
zero if the next vertex leaves $W$. Deleting the last vertex uses
the inclusion of projectives, and the internal faces use identities.
The augmentation uses the structure maps from each $t_0$ to the
evaluation vertex. At a vertex $v$ the resulting augmented complex
contracts by appending $v$ with sign $(-1)^{q+1}$ when $t_q<v$,
using zero when $t_q=v$, and sending the augmentation space at $v$
to the singleton chain $(v)$ when $v\in W$. The simplicial identities
apply because the coefficient maps are functorial.

After applying $\operatorname{Hom}(-,P_b)$ there is one scalar per
chain starting in $W$ and ending above or at $b$. Both $F_W$ and
$G_W$ are up-sets, the latter by convexity. Consequently the retained
chains are precisely the chains of $F_W$ outside the subcomplex in
(1), and the induced coboundary is the relative simplicial
coboundary. This proves (3).

Write $A=KP$, use $I_z$ for the injective on $\downarrow z$, and
let $I^\bullet$ denote the minimal injective coresolution of $A_A$.
The label set of $I^i$ is exactly $T_i$, since the differentials
kill the socles and (3) computes Ext from the simples. Each vertex
occurs in at least one $T_i$. Indeed the displayed finite resolution
gives finite projective dimension, and Ext from a nonzero module
into the regular module is nonzero in its projective dimension,
by minimality of the projective resolution.

## One test per occurring label

We prove (2). Suppose first that every nonzero submodule of $I^d$
has grade $d$. Every simple at a vertex of $\downarrow T_d$ occurs
as a composition factor of $I^d$. Write such a factor as $L/L'$ for
$L'\subset L\subseteq I^d$. The long exact Ext sequence and vanishing
below $d$ for $L,L'$ give vanishing below $d$ for the factor as well.
This proves disjointness in (2). Also $K[W_{z,d}]$ is a nonzero
submodule of $I_z$, so has grade $d$.

Conversely suppose (2) holds. For every module $N$ supported in
$\downarrow T_d$, there are no maps $N\to I^h$ for $h<d$, because
$\operatorname{Hom}(N,I_r)$ is the field dual of the space $N(r)$
at $r$. Put $C^d=\ker(I^d\to I^{d+1})$. In particular
$$
 \operatorname{Ext}^d_A(N,A)=\operatorname{Hom}_A(N,C^d)
 \tag{4}
$$
and lower Ext vanishes.

By (2) and (4) there exists a nonzero map
$K[W_{z,d}]\to C^d$ for each $z\in T_d$. Every such map is injective.
Indeed, the only vertex of $W_{z,d}$ belonging to $T_d$ is $z$.
The composite into $I^d$ must therefore be nonzero at $z$, and every
nonzero submodule of $K[W_{z,d}]$ contains its simple socle there.

Take now $0\ne N\subseteq I^d$, allowing arbitrary mixed submodules.
Its support meets $T_d$ because it contains a simple submodule.
Choose a minimal $z$ in that intersection. There is a nonzero map
$N\to I_z$ by evaluation at $z$. Its image is supported on $W_{z,d}$:
a nonzero image at any $t\le r<z$ with $r\in T_d$ would give a
nonzero image at $r$ along the identity maps in $I_z$, contradicting
minimality. Thus it factors through $K[W_{z,d}]$. Composing with the
injection into $C^d$ proves nonvanishing in (4), as required.

Imposing (2) in every degree first makes the $T_d$ a partition with
order-reversing degree function, and conversely these two properties
give all the disjointness conditions. The remaining tests are exactly
condition 3. This proves the theorem.

The same argument gives a useful consequence under full purity.
For any nonzero module $M$ one has
$$
 \operatorname{grade}M=\min\{p_z:M(z)\ne0\}.
$$
Indeed, for this minimum $d$ there are no maps $M\to I^h$ with $h<d$.
Choose a minimal $z$ in the support with $p_z=d$ and factor a nonzero
map $M\to I_z$ through $K[W_z]$ as above. Again the composite with
the injection to $C^d$ gives nonzero Ext in degree $d$.

## Degree one needs only comparisons

Let $P$ be bounded with minimum $m$ and maximum $M$. Set
$$
 T=\bigcup_b\max D_b,\qquad
 W_z=\downarrow z\ \setminus\
      \bigcup_{\substack{r<z\\r\in T}}\downarrow r,\qquad
 E_z=(\uparrow W_z)\setminus\downarrow z\quad(z\in T).
$$

**Corollary.** The first term is pure of grade one if and only if
for each $z\in T$ the set $E_z$ has a common lower bound $b$ with
$b\nleq z$. Equivalently every $E_z$ lies in a principal up-set
disjoint from $\downarrow z$.

Indeed $I^0$ is a sum of $I_M=P_m$ and
$C^1=\bigoplus_b K[D_b]$, by taking the quotient of each envelope
$P_b\hookrightarrow P_m$. Thus $T=T_1$ and the first condition
of (2) is automatic. For each $z\in T$, a nonzero map
$K[W_z]\to K[D_b]$ must be injective, as in the proof of (2).
This forces $z\in D_b$ and hence $W_z\subseteq D_b$. The map is
then given by one nonzero scalar on $W_z$, since $z$ is its maximum.
This scalar defines a module map precisely when no vertex of $D_b$
above $W_z$ is outside $W_z$. As $W_z$ is an up-set in
$\downarrow z$, this means $E_z\subseteq\uparrow b$, proving the
criterion over every field.

This replaces the test over all up-sets in the component-exit
criterion by one up-set per distinct label. It allows several
minimal vertices of $W_z$ and takes polynomially many order
comparisons.

## Canonical implications

The poset-classification problem has a necessary and sufficient
order-complex criterion over each given field. There is also a
termwise criterion and a comparison-only test in degree one on
bounded posets. No restriction to simple-perfect, lattice or
Auslander regular inputs is made.
