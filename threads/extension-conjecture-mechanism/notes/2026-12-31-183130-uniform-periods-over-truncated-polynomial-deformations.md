Date: 2026-12-31T18:31:30+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent. No independent audit or novelty claim.

# Uniform periods over positive-characteristic truncated polynomial deformations

## Statements

Let $k$ have characteristic $p>0$. No algebraicity assumption over a
finite field is needed. Let $A$ be a finite-dimensional $k$-algebra,
free over $k[t]/(t^m)$ for $m\ge2$, and put $R=A/tA$. Suppose either
that $t$ is central or that there is a $k$-algebra automorphism $\sigma$
of $A$ satisfying

$$
a t=t\sigma(a)\quad(a\in A),\qquad \sigma(t)=t .
\tag{1}
$$

Use $\sigma=1$ in the central case. For an integer $d\ge0$ set
$N(d)=2P$, where $P$ is the smallest power of $p$, including $1$,
such that $2P\ge d$.

1. Let $U$ be a nonzero finite right $R$-module with
   $\operatorname{pd}_R U=d<\infty$, inflated to $A$. For $N=N(d)$
   and all $j\ge1$,
   $$
   \operatorname{Ext}_A^{jN}\big(U,U_{\sigma^{-jmN/2}}\big)\ne0.
   $$
   Here $U_\tau$ means twisting the right action by $\tau$. The class
   restricts to the identity times the scalar periodicity class in this
   degree. The minimal projective resolution of $U$ is eventually
   periodic up to the displayed twist for $j=1$. In particular each
   such **simple** has infinitely many self-extensions, since twisting
   permutes a finite set of simple isomorphism classes. For central $t$
   the nonvanishing holds for $U$ itself in every positive multiple of $N$.

2. Suppose $t$ is central and $D=\operatorname{pd}_{R^{\mathrm{op}}\otimes_k R}R$
   is finite. Then the diagonal $A$-bimodule has an eventually periodic
   projective resolution with period $N(D)$. All finite $A$-modules
   have eventually periodic minimal syzygies with this common period,
   allowing the zero tail. In particular this holds if $R$ has finite
   global dimension $g$ and separable semisimple quotient, when one
   can take the common period $N(2g)$. Every module of infinite
   projective dimension then has nonzero self-extensions in infinitely
   many degrees.

Thus over $\mathbb F_p(v)$ the proposed replacement of successive
integer coefficients by geometric sums cannot give bounded self-Ext
in a free central deformation with finite-global-dimension fibre.
The simple-module obstruction also applies under (1). For a merely
normal nilpotent element the existence of an automorphism as in (1)
is an additional hypothesis.

## An exact pair and a projective resolution

We give the construction for a finite-dimensional algebra $C$ with
an exact pair $x,y$. Assume that $xC=Cx$ is nilpotent and

$$
xy=yx=0,\qquad
\{a: ax=0\}=Cy,\qquad \{a: ay=0\}=Cx,
$$

with the analogous left annihilators. Assume that commuting
automorphisms $\sigma_x,\sigma_y$ fix $x,y$ and satisfy
$a x=x\sigma_x(a)$, $a y=y\sigma_y(a)$. Central pairs use identity
automorphisms. For (1) take $C=A$, $x=t$, $y=t^{m-1}$,
$\sigma_x=\sigma$, $\sigma_y=\sigma^{m-1}$. Freeness gives the
annihilator equations on one side, and (1) gives them on both sides.

Let $U$ have a projective resolution of length $d$ over $C/xC$ with
finite terms. Lift the terms to columns $e_a C^{n_a}$ by idempotent
lifting and the differentials to matrices $H_1$ over $C$. In matrix
notation an idempotent on a column acts on the left. We suppress
the horizontal index $a$ on the differential matrices. For $b\ge0$ put

$$
\theta_{2\ell}=(\sigma_x\sigma_y)^\ell,\qquad
\theta_{2\ell+1}=(\sigma_x\sigma_y)^\ell\sigma_x .
$$

At bidegree $(a,b)$ take the projective
$\theta_b(e_a)C^{n_a}$ in homological degree $a+b$.
Let $\partial_0$ lower $b$ by one, by left multiplication by $x$ for
odd $b$ and by $y$ for positive even $b$, and vanish at zero. These
maps commute with the idempotent projections in adjacent rows by
the normalizing identities. Each column is a summand of the scalar
exact complex, with homology its reduced projective at $b=0$.

For $1\le r\le d$ define $\partial_r$ of bidegree $(-r,r-1)$ by
the following matrices on index $b=2\ell+\varepsilon$:

$$
\begin{aligned}
\partial_{2j+1,b}
  &=(-1)^b\binom{\ell+j}{j}\theta_{b+2j}(H_{2j+1}),\\
\partial_{2j+2,b}
  &=
   \begin{cases}
   \binom{\ell+j}{j}\theta_{b+2j+1}(H_{2j+2}) & \varepsilon=0,\\
   0 & \varepsilon=1 .
   \end{cases}
\end{aligned}
\tag{2}
$$

Here $H_r$ maps from the column cut out by
$\theta_{r-1}^{-1}(e_a)$ to that cut out by $e_{a-r}$.
Indeed $\theta_{b+r-1}=\theta_b\theta_{r-1}$ whenever the indicated
coefficient can be nonzero. The signs in (2) give
$\partial_0\partial_1+\partial_1\partial_0=0$.

We construct $H_r$ inductively to make the total differential square
zero. With components through $r-1$ chosen, the first possible term
in its square at horizontal drop $r$ is

$$
G_r=\sum_{i=1}^{r-1}\partial_i\partial_{r-i}.
$$

By associativity of composition $\partial_0 G_r=G_r\partial_0$.
There is a single matrix $W$ per horizontal index with the following
description of $G_r$.

* If $r=2j+2$, it equals
  $\binom{\ell+j}{j}\theta_{b+2j}(W)$ on both parities.
* If $r=2j+3$, it equals
  $\binom{\ell+j}{j}\theta_{b+2j+1}(W)$ on even $b$, and zero on odd $b$.

To see this, composing two even-indexed components gives zero. For
two odd indices both signs multiply to $+1$. For mixed indices only
even starting $b$ survives, with a sign fixed by the order. In a
surviving product normalize both matrices by the automorphism of
the final scalar row. This applies the inverse automorphism of the
second shift to the first matrix, independent of $\ell$. The two
coefficients apart from signs multiply according to

$$
\binom{\ell+u}{u}\binom{\ell+u+v}{v}
=\binom{\ell+u+v}{u+v}\binom{u+v}{u}
$$

with $u+v=j$. This proves the two descriptions.

For even $r=2j+2$ choose $H_r x=-W$. When $r=2$ this is possible
since $W=H_1^2$ vanishes modulo $x$. For $r\ge4$, commuting $G_r$
with $\partial_0$ on $b=0$ gives $y\theta_{2j}(W)=0$, or $Wy=0$,
so again the division is possible. For odd $r=2j+3$ choose
$H_r y=-W$. The same argument gives $x\theta_{2j+1}(W)=0$, or $Wx=0$.
The solutions can be projected onto the stated idempotents. For example
when dividing by $x$,
$\theta_{r-1}^{-1}(e_a)x=x\theta_{r-2}^{-1}(e_a)$, exactly the source
projection of $W$ after the division. For $y$ the analogous equality
holds when $r$ is odd.

For even $r$ the anticommutator
$\partial_0\partial_r+\partial_r\partial_0$ is the first displayed
form for $G_r$ with $W$ replaced by $H_r x$. For odd $r$ the
anticommutator is the second form with $W$ replaced by $H_r y$.
Indeed on even $b$ in the odd case the needed identity is

$$
\binom{\ell+j+1}{j+1}-\binom{\ell+j}{j+1}
=\binom{\ell+j}{j},
$$

and on odd $b$ the two signs cancel. Moving the scalar to the right
uses $x\theta_{b+1}(H)=\theta_b(H)x$ for even $b$ and the corresponding
identity with $y$ for odd $b$. Hence the new component cancels $G_r$.
This proves the square-zero assertion by induction. Filtering by $a$
leaves the reduced resolution of $U$ on the scalar homology page.
The total complex $\mathcal P$ is therefore a projective resolution.

## Period and detection on restriction

Put $N=2P=N(d)$. Every index $j$ in (2) is strictly less than $P$.
The binomial coefficient is unchanged on replacing $\ell$ by $\ell+P$,
by $(1+z)^P=1+z^P$ in characteristic $p$. Also, if $b<N$ and a
shift in (2) would reach $b+r-1\ge N$, its coefficient is zero.
Indeed for the allowed parity this requires $\ell<P\le\ell+j$.
The coefficient of $z^j$ in $(1+z)^P(1+z)^{\ell+j-P}$ then vanishes.

These facts give a chain comparison

$$
T:\mathcal P\longrightarrow(\mathcal P)_{\theta_N^{-1}}[N],
\qquad
T_b=\begin{cases}
0 & b<N,\\
\theta_N^{-1}\text{ on column entries, lowering }b\text{ by }N
   & b\ge N .
\end{cases}
$$

We use homological shifts, so the target in degree $s$ is
$(\mathcal P_{s-N})_{\theta_N^{-1}}$. Entrywise application of the
automorphism is linear into this twist. The boundary at $b=N$
commutes with $\partial_0$ because the target scalar differential
at zero vanishes. Formula (2) and the crossing calculation handle
all other components. The comparison is an isomorphism in total
degrees at least $N+d$. The same construction works at any multiple
$jN$ by iteration. The actual high syzygies of this resolution therefore
repeat up to twist. Passing to minimal syzygies preserves eventual
repetition. Indeed Schanuel's lemma identifies any two syzygies at a
fixed degree up to projective summands, which are removed by taking
one further minimal syzygy.

For $C=A$, $x=t$, $y=t^{m-1}$ we have $\theta_{jN}=\sigma^{jmN/2}$.
Lift the vector space $U$ linearly to the projective in bidegree
$(0,0)$, say $u\mapsto v_u$. The scalar resolution over $k[t]/(t^m)$
with coefficients in $U$ maps into the restricted resolution by
$u\otimes1\mapsto\theta_b(v_u)$ in bidegree $(0,b)$.
This is a chain map by the scalar normalizing identities, and lifts
the identity. The comparison at $jN$ followed by the twisted
augmentation restricts to $u\mapsto u$ in degree $jN$. All scalar
cochain differentials into the twisted module vanish. This proves
the claimed nonzero classes, including when $d=0$.

## The diagonal bimodule

Return to a central $t$ and put $C=A^{\mathrm{op}}\otimes_k A$.
Write $s=t\otimes1$ and $u=1\otimes t$. The central elements

$$
x=s-u,\qquad y=\sum_{i=0}^{m-1}s^i u^{m-1-i}
$$

form an exact pair. Indeed $C$ is free over
$k[s,u]/(s^m,u^m)$. In this scalar algebra the quotient by $x$ has
dimension $m$ and $xy=0$. The $m$ elements $s^i y$ for $0\le i<m$
are nonzero in distinct degrees, so the image of $y$ equals the
kernel of $x$ by dimension. Interchanging image and kernel gives
the other equality.

Now $C/xC=A^{\mathrm{op}}\otimes_B A$ is $B$-free, as is the diagonal
module $A$. Reduction modulo $t$ of its minimal projective resolution
over $C/xC$ remains exact and minimal. Each syzygy sequence splits
over $B$ by induction from freeness, and the ideal of reduction is
nilpotent, so projective terms remain nonzero when nonzero before
reduction. Thus its projective dimension over $C/xC$ equals $D$,
the dimension over the reduced algebra $R^{\mathrm{op}}\otimes_k R$.
The exact-pair construction gives eventual period $N(D)$ for the
diagonal resolution over $C$.

Tensoring on the left by any finite right $A$-module preserves this
resolution and its tail comparison. Indeed the augmented bimodule
resolution splits as a complex of left $A$-modules, and each bimodule
projective yields a projective right module on tensoring. This proves
the common bound. If $R$ has finite global dimension $g$ and separable
semisimple quotient $E$, then $E^{\mathrm{op}}\otimes_k E$ is semisimple
with nilpotent kernel of the quotient map from $R^{\mathrm{op}}\otimes_k R$.
Tensoring the two projective resolutions of $E$ gives projective
dimension at most $2g$ for this quotient. Every simple bimodule is a
summand of it. By finite length $D\le2g$, as required.

Finally $D<\infty$ implies finite global dimension of $R$ by tensoring
the diagonal resolution. Both regular injective dimensions of $A$ are
therefore finite by [the parameter reduction](../../gorenstein-symmetry-counterexample/notes/2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md).
For a module $M$ of infinite projective dimension, choose a periodic
nonprojective minimal syzygy $Y=\Omega^r M$. An isomorphism
$\Omega^\ell Y\to Y$ at any positive multiple of its period gives a
nonzero class in $\operatorname{Ext}^\ell_A(Y,Y)$, since an extension
of that map across the preceding projective would split off $Y$.
Above the right regular injective dimension, shifting both arguments
identifies this group with $\operatorname{Ext}_A^\ell(M,M)$.

## Canonical implications

The positive-characteristic periodicity mechanism does not require
descent to finite fields in the central smooth-fibre case or for
inflated modules of finite fibre projective dimension. For a simple
one may also use (1), which rules out obtaining the proposed geometric
coefficients by a normalizing automorphism fixing $t$. This conclusion
does not decide the unrestricted elementary positive-characteristic
Extension question. The earlier locally finite field result for
arbitrary finite-global-dimension fibres remains valid.
