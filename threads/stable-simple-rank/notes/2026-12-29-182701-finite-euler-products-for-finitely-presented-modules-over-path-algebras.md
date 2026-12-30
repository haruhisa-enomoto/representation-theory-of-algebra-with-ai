# Finite formulas for Euler products of finitely presented modules over path algebras

Date: 2026-12-29T18:27:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use path algebras of finite quivers over $\mathbb C$, with no relations.
They may be infinite dimensional. This note uses compactly supported
Euler characteristic $\chi$, with integration meaning Euler integration
of constructible functions. All formal series in the proof are computed
in finite dimensions coefficient by coefficient. In particular we never
change the order of two unbounded Euler sums.

## A finite formula on a path algebra

Let $R$ be such a path algebra, $S$ its vertex algebra and $H$ its arrow
bimodule, with $R=T_S H$. Write $h$ for the matrix taking vertex dimension
vectors of $V$ to those of $HV=H\otimes_S V$, using columns. Omit tensor
symbols over $S$. Take a finite vertex space $V$, a subspace $D\subset HV$
and a linear map $c:D\to V$, all respecting vertices. Put
$$
 W=RV/(d-c(d): d\in D)
$$
where we quotient by the generated submodule. Every finitely presented
left module has this form. First introduce generators for prefixes to
make all relations linear in arrows. Quotient the generator space by all
pure degree-zero relations among the generators and repeat until projection
of the space of relations to degree one is injective. Equivalently one
can take the span of all the chosen generators in the module and push
the linear relations to it. That introduces no new quotient since all
relations among the generators in degree zero already hold.

Call $U\subset V$ closed if $c(D\cap HU)\subset U$. Denote by
$\mu_c(U,V)$ the signed Euler characteristic of the chains of closed
subspaces from $U$ to $V$, with sign $(-1)^r$ for $r$ strict steps.
Define
$$
 Z_W(t)=\sum_x \left(\int_{L\subset W,\ \dim(W/L)=x}\mu(0,W/L)\,d\chi(L)\right)\,t^x.
$$
Here $L$ is a submodule and the Möbius weight is now for the ordinary
submodule lattice of the finite
quotient. Use quotient varieties with the quotient map remembered
up to isomorphism. These are ordinary framed representation spaces.
One may construct them in bounded path coordinates as in the proof below.

**Formula.** With $v=\dim V$ and $u=\dim U$ one has
$$
 Z_W(t)=\int_{U\ {\rm closed}}\mu_c(U,V)\, t^{v-u}\,d\chi(U).       \tag{1}
$$
In particular $Z_W$ is a polynomial, computed entirely on subspaces
of the finite generator space. The corresponding Euler product is
$$
 Z_W(t)=\prod_{x\ne 0}(1-t^x)^{e_x(W)},\qquad
 e_x(W)=\int_{X\ {\rm simple},\ \dim X=x}
           \dim\operatorname{Hom}_R(W,X)\,d\chi(X).               \tag{2}
$$
In (2) integrate over isomorphism classes. A polynomial in (1) need
not give finite support for the exponents in (2).


### Quotients without weights

Use $[W]=v-\dim D$ in projective coordinates. In fact
$$
 0\to RD\xrightarrow{d\mapsto d-c(d)}RV\to W\to 0
$$
is exact, as follows by taking highest degree. For any vertex complement
$Z$ to $D$ in $HV$ there is a vector space decomposition
$W=V\oplus R Z$. Reduce a word starting at its first arrow on $V$.
Independence follows by taking highest degrees again. Thus $V$ embeds
in $W$. When $U$ is closed take the complement adapted also to $HU$.
Then the generated submodule $W_U$ has linear presentation with data
$U,D\cap HU,c|_{D\cap HU}$, and $W_U\cap V=U$. Its quotient has
presentation on $V/U$ with relations given by the projection of $D$.
The closed subspaces for the two presentations are the intervals
$[0,U]$ and $[U,V]$ respectively. Every submodule $L$ gives a closed
$U=L\cap V$.

Write $H_W(z)$ for the series of Euler characteristics of finite
quotients with no weight. Write $H_i$ for that of the free module
on one generator at vertex $i$, and $H^d=\prod_i H_i^{d_i}$.
For a free module with generator vector $d$ the series is $H^d$.
More explicitly, consider the forest of paths starting at each
generator, with those generators as roots. Choose a prefix-closed
basis forest greedily in breadth-first order, refining within levels
in a way compatible with extension by an arrow. On a fixed finite
basis forest the quotient data are affine. Each unused root and each
unused immediate child of a basis vector goes to an arbitrary linear
combination of earlier basis vectors at its vertex. All other values
are forced. Conversely these choices give a representation with the
stated greedy basis. This is the forest count of Engel and Reineke,
[Smooth models of quiver moduli](https://arxiv.org/abs/0706.4306v2)
(see the cell decomposition in `source/nchilbert.tex`
in the local source). In particular
$$
 H_i=1+z_i H^{h e_i}.
$$

For a linear presentation as above, the quotients for which $V$
embeds have series $z^v H^{hv-\dim D}$. In the forest procedure use
all of $V$ as mandatory basis and a basis of $Z$ for the additional
roots. The action on $D$ is prescribed, so the remaining choices are
exactly as in the free case with extra components allowed in the
earlier basis $V$. They are still affine. All conditions and changes
of bases used here are constructible in families by choosing minors.
Consequently
$$
 H_W(z)=\int_{U\ {\rm closed}} z^{v-u} H^{h(v-u)-\dim D+\dim(D\cap HU)}
 \,d\chi(U).
$$
Set $t_i=z_i H^{(h-1)e_i}=1-H_i^{-1}$, an invertible formal change
with identity linear term. We obtain
$$
 H_W(z)/H^{[W]}=\int_{U\ {\rm closed}} t^{v-u}(1-t)^{[W_U]}\,d\chi(U).
                                                               \tag{3}
$$


### Inversion

For a submodule $L$ with finite quotient $Y=W/L$ of vector $x$,
put $U=L\cap V$. Then
$$
 L\simeq W_U\oplus\text{a free module on }
                 [W]-[W_U]+(h-1)x\ \text{generators by vertex}. \tag{4}
$$
Here and below free refers to a sum of vertex projectives. In fact
$Y$ has the tautological linear presentation on its whole vertex
space with relation space $HY$ and $c$ given by action. The presentation
of $W/W_U$ embeds termwise in it because $V/U$ embeds in $Y$.
The cokernel of this map of presentations gives a split exact sequence
$$
 0\to L/W_U\to R(HY/\overline D)\to R(Y/(V/U))\to0
$$
where $\overline D$ is the image of $D$ in $H(V/U)$. A submodule of
a free module over a path algebra is free in the indicated sense.
To see this, filter by path length, choose homogeneous generators of
the associated graded submodule complementary in each degree to its
arrow multiple from the preceding degree and lift them. They generate
freely by independence of all extensions with distinct last arrows
and induction in the degree. The split sequence makes this a finite
list and reduction modulo all arrows gives the displayed multiplicities.
This proves (4).

Let $Z_W^{=U}$ impose $L\cap V=U$ in the definition of $Z_W$.
Euler integration of the Möbius identity over finite quotients of $W$
gives
$$
 1=\int_{L} z^{\dim W/L}\mu(0,W/L)\,H_L(z)\,d\chi(L).
$$
Indeed for fixed $N\subseteq L$ the weight sums over the interval
$[N,W]$ to zero unless $N=W$. All intervals are submodule lattices
of finite modules. By (4) the identity becomes
$$
 (1-t)^{[W]}=\int_{U\ {\rm closed}}
 Z_W^{=U}(t)\ H_{W_U}(z)/H^{[W_U]}\,d\chi(U).                  \tag{5}
$$
This determines the series with $U=0$ by induction on the generator
dimension. For $U\ne0$ they are the corresponding zero-intersection
series for $W/W_U$. The solutions are
$Z_W^{=U}=\mu_c(U,V)t^{v-u}$. Indeed substitution using (3) for
$W_U$ reduces (5) to integrating
$\mu_c(U,V)t^{v-u'}(1-t)^{[W_{U'}]}$ over $U'\subseteq U\subseteq V$
closed. For fixed $U'$ only $U'=V$ contributes after integrating
over $U$. This proves (1).


### Euler product

For a finite module $Y$, $\mu(0,Y)$ vanishes unless $Y$ is semisimple,
when it is $(-1)^\ell$ with $\ell$ the length. This follows by induction
since all semisimple subobjects lie in the socle and the Euler
characteristics of ordinary Grassmannians are binomial coefficients.
For a semisimple quotient the multiplicity $r$ of a fixed simple $X$
amounts to choosing an $r$-dimensional subspace of
$\operatorname{Hom}(W,X)$. Linear independence is precisely the
surjectivity condition on that component, and distinct types do not
interfere. Thus the single-point series is
$(1-t^{\dim X})^{\dim\operatorname{Hom}(W,X)}$. Integrating over
unordered configurations gives (2), since the configuration space
of $r$ distinct unordered points in a constructible set of Euler
characteristic $e$ has Euler characteristic $\binom er$, by inclusion
and exclusion on ordered tuples. Apply this on strata of constant
dimension and constant Hom dimension.

All the isomorphism-class data in this argument can for instance be
taken in trace coordinates. In fixed dimension the simple locus is
constructible. Traces of bounded words separate the semisimple classes.
Indeed on a pair of representations the image of the algebra on their
sum is spanned by words of length at most the square of the total
dimension, by stabilization. On the semisimple sum the ordinary
matrix traces on the distinct factors are independent. The images and
incidence relations in the trace coordinates are constructible by
elimination. Euler integration over the image thus only uses the
Grassmannian fibres just described and requires no global choice of
representatives.

As a check, for a free vertex module (1) gives $1-t_i$. For a finite
module one may take its whole vertex space as generators, and (2)
reads off its simple head. General presentations have more possibilities.
For example on one vertex take three loops, a two-dimensional space
$V$ and let $D$ be the sum of three independent lines, one in each
copy of $V$ in $HV$, using three distinct lines of $V$. Map each of
these three lines into a different line of $V$ from the one defining
it. The closed proper nonzero subspaces form the projective line
minus three points. Formula (1) gives $1+t-2t^2=(1-t)(1+2t)$, so
(2) has infinitely many nonzero exponents.


## Application to one dimension vector of a simple pair

Use the sections of [Claims 88–90](../CLAIMS.md) after separation,
and use the ordinary finite quiver representatives of the two path
algebras $R,S'$ (the vertex algebra $S$ above is no longer used).
Let $\widehat G=N\otimes_R-$ go from the $A$ to the $B$ sections.
Let $g$ be the matrix for $G$ on projective multiplicities and $p$
the matrix taking the ordinary composition vector of $T$ to the
projective multiplicities of $P T$ for the external projective
correction $P=GF-1$. For an $R$-simple $X$ put $x=\dim X$ and
write $y$ for the vertex dimension vector of the paired simple,
putting $y=0$ on the exceptional simples. Use $N^*=\operatorname{Hom}_{R^{op}}(N,R)$,
and form the finitely presented $R$-modules
$$
 W_j=N^*\otimes_{S'}\widehat P(B f_j)
$$
on the ordinary indecomposable $B$-projectives. Indeed $N$ is finite
projective on the right by Claim 89 and the inner modules are finite
dimensional. The Morita changes to the path representatives are
understood on all objects. Put $e_{x,y}$ equal to the Euler
characteristic of the locus of the indicated nonexceptional simple
pairs in the moduli of $R$-simples. This gives the same number if
taken on the other side. In fact the graph in trace coordinates is
constructible by the nonzero Hom condition from $\widehat G X$ onto
the nonexceptional simple. In each fixed dimension only finitely
many opposite dimensions occur by the subobject and quotient bounds
of Claim 90.

There is a rational series for every weighted product
$$
 \prod_{x,y\ne0}(1-t^x)^{y_l e_{x,y}}
 =\frac{\prod_i (1-t_i)^{g_{li}}}
             {\prod_j Z_{W_j}(t)^{p_{lj}}}.                    \tag{6}
$$
Indeed the maximal exceptional subobject of $\widehat G X$ is
$\widehat P T$ for some ordinary $B$-module $T$, with quotient
the paired simple or zero in the exceptional case. Its $j$th
composition multiplicity is exactly
$$
 \dim\operatorname{Hom}_{S'}(\widehat P(B f_j),\widehat G X)
   =\dim\operatorname{Hom}_R(W_j,X).
$$
The first description uses fullness and closure under subquotients,
the second ordinary adjunction for the right dual. Hence
$y=gx-p(\dim\operatorname{Hom}_R(W_j,X))_j$. Apply (2), using
the free vertex modules for the coordinates of $x$.
The dual construction, or application to the opposite path algebras
and the opposite adjunction, gives the corresponding statement for
the $x$ moments on the other side. In that construction the maximal
exceptional quotient of $\widehat F Y$ is dualized to a subobject.

This gives a finite computation of a first moment series despite the
unbounded sizes of the simple sections. It does not exchange the
unweighted Euler sums of Claim 92.
