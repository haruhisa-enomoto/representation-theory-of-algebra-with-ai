Date: 2026-12-31T18:29:16+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent. No independent audit or novelty claim.

# Reading the degree-three differential from the multiplication

Let $A$ be a finite-dimensional algebra over a field $k$, free over a
central $B=k[t]/(t^3)$. Put $R=A/tA$. Choose a unital linear section
$R\to A$ and use its $B$-basis to write the multiplication as

$$
a*b=ab+t\mu_1(a,b)+t^2\mu_2(a,b)\qquad(a,b\in R).
$$

The same formula defines a possibly nonassociative product on $R[[t]]$.
The coefficient of $t^3$ in $(a*b)*c-a*(b*c)$ is

$$
\begin{aligned}
\beta(a,b,c)={}&\mu_1(\mu_2(a,b),c)+\mu_2(\mu_1(a,b),c)\\
 &-\mu_1(a,\mu_2(b,c))-\mu_2(a,\mu_1(b,c)).
\end{aligned}
$$

This is the usual obstruction to extending the multiplication by one
order. Below it also computes the differential in scalar degree two.
In the graded Koszul case the computation takes place on cubic overlaps
of the quadratic relations, before any higher resolution is constructed.

## Conclusions

For a nonzero finite right $R$-module $U$ use the ordinary right bar
resolution to form classes

$$
\alpha_U=[u\mid a\mid b\mapsto u\mu_1(a,b)]\in\operatorname{Ext}_R^2(U,U),
\qquad
\beta_U=[u\mid a\mid b\mid c\mapsto u\beta(a,b,c)]
 \in\operatorname{Ext}_R^3(U,U).
$$

The notation omits the terminal free $R$-factor. View $U$ as an
$A$-module. The scalar two-periodicity class, meaning the identity of
the vector space $U$ times the usual generator of $\operatorname{Ext}_B^2(k,k)$,
belongs to the image of restriction from $\operatorname{Ext}_A^2(U,U)$
if and only if

$$
\beta_U\in \operatorname{Ext}_R^1(U,U)\circ\alpha_U .
\tag{1}
$$

Here composition means first applying $\alpha_U$ and then the shifted
degree-one class. If (1) holds, $U$ has nonzero self-extensions over $A$
in every positive even degree. In particular **a free associative lift
of $A$ by one further order, to $k[t]/(t^4)$, rules out bounded self-Ext**
for every such $U$.

Suppose in addition that $A$ is nonnegatively graded, $t$ has degree
one, $A_0=E$ is a product of copies of $k$, and $R$ is Koszul.
For vertex simples $S_i,S_j$ put $W=\operatorname{Ext}_R^*(S_i,S_j)$.
The operator $L$ on $W$ is composition with $\beta_{S_i}$ on the
source side, with the sign convention below. In these hypotheses the
**whole** Ext calculation over $A$ has cochains $W h_b$ for $b\ge0$,
total degree $|w|+b$, and differential

$$
w h_b\ \longmapsto\ (-1)^b\lfloor b/2\rfloor L(w) h_{b-2}.
\tag{2}
$$

For $b<2$ this means zero. In characteristic zero $L^2=0$ and the
Hilbert series of $\operatorname{Ext}_A^*(S_i,S_j)$ is

$$
(1+q)\operatorname{Hilb}(W/LW)
+\frac{q^2}{1-q}\operatorname{Hilb}(\ker L/\operatorname{im}L).
\tag{3}
$$

For finite-dimensional $W$, bounded Ext is equivalent in characteristic
zero to $\ker L=\operatorname{im} L$. In positive characteristic $p$,
the identity of $S_i$ survives in every scalar degree $2pj$.
These conclusions do not assume Tang's specific algebra.

## Lifting a resolution

Fix a right projective $R$-resolution $P$ of $U$, with finite terms
and differential $d$. Lift its terms to projectives over $A$ and its
differential to arbitrary maps $D$ reducing to $d$. This can be done
by idempotent lifting modulo the nilpotent ideal. For the ordinary bar
resolution one simply lifts matrices on free modules. We use columns
for right modules, with matrices acting on the left. Choose operators
$X,Z$ lowering the resolution index by two and three such that

$$
D^2=tX,\qquad XD-DX=t^2 Z.
\tag{4}
$$

The second choice is possible since $t(XD-DX)=0$. The required
divisibility statements hold in Hom between finite projectives
because these spaces are direct summands of finite free $B$-modules.

Take a copy of each lifted $P_a$ at every scalar index $b\ge0$, in
total homological degree $a+b$. Write $\partial_r$ for the component
lowering $a$ by $r$ and raising $b$ by $r-1$. The first components on
scalar index $b$ are

$$
\begin{array}{ll}
\partial_0=t & b\text{ odd},\\
\partial_0=t^2 & b>0\text{ even},\\
\partial_0=0 & b=0,\\[2pt]
\partial_1=(-1)^bD,\qquad
\partial_2=\begin{cases}-X & b\text{ even},\\ 0 & b\text{ odd},\end{cases}
&\displaystyle \partial_3=(-1)^b(\lfloor b/2\rfloor+1)Z .
\end{array}
$$

The square vanishes through horizontal drop three. Indeed the
anticommutator of $\partial_0,\partial_2$ cancels $D^2$. The sum
$\partial_1\partial_2+\partial_2\partial_1$ equals $-t^2 Z$ on even
indices and zero on odd ones. Consecutive coefficients of $\partial_3$
give exactly the opposite terms against $\partial_0$.

For completeness, these maps can always be continued. Suppose the
square vanishes through drop $r-1$, with $r\ge4$. For the partial
differential $\partial$ the component $G$ of $\partial^2$ at drop
$r$ commutes with $\partial_0$ by $\partial\partial^2=\partial^2\partial$.
It raises scalar degree by $r-2>0$. Solve
$\partial_0\partial_r+\partial_r\partial_0=-G$ in increasing order
of scalar index. At index zero the right side is a cycle in positive
scalar degree. At later indices subtract the term already defined
on the preceding index. The remainder is again a cycle by the
commutation and the preceding equation. Exactness of each positive
scalar column and projectivity of the source give the required lift.
All sums are locally finite. Filtering by $a$ gives first the scalar
homology, concentrated at $b=0$, and then the given resolution $P$.
Thus the total complex is an ordinary projective $A$-resolution of $U$.

## The first two higher differentials

For inflated $V$, applying $\operatorname{Hom}_A(-,V)$ kills $\partial_0$.
The filtration gives one copy of $\operatorname{Ext}_R^a(U,V)$ in
each scalar degree $b$ on page two. Write bars for reduction modulo $t$.
Use the cochain differential $f\mapsto f\partial$. Then $d_2$ is
precomposition by $-\bar X$ from odd scalar rows and zero from even
ones. On page three the differential is

$$
[f]h_b\ \longmapsto\
(-1)^b\lfloor b/2\rfloor [f\bar Z]h_{b-2}.
\tag{5}
$$

Indeed $\bar X$ commutes with $d$ by (4), and $\bar Z$ anticommutes
with $d$ because $t^2(DZ+ZD)=XD^2-D^2X=0$. For a representative
in an odd row whose $d_2$ vanishes in cohomology, the correcting
cochain is in an even row and its $\partial_2$ term is zero. From
an even row no correction is needed. This proves (5) on the kernels
and quotients of page three.

The matrices in (4) can be chosen directly from the multiplication.
For free modules, lift each matrix entry of $D$ to $R[[t]]$, denoting
the result by $\widetilde D$. The product $\widetilde D*\widetilde D$
has zero constant term. Use $X$ given by reducing its quotient by $t$
modulo $t^3$. Then $\bar Z$ is exactly

$$
\beta(d,d,d),
\tag{6}
$$

where the three inputs are consecutive differential matrices and the
intermediate indices are summed. Indeed the matrix associator of
$\widetilde D$ with itself three times is $t$ times the corresponding
commutator with the quotient. Its coefficient at $t^3$ depends only
on the constant terms of the three inputs. For projective summands
take matrices supported on the lifted idempotents and project the
chosen $X$ on both ends. The expression $XD-DX$ is then the same
projection of the free-matrix commutator since $D$ is already supported
on its idempotents. Thus (6) holds with these endpoint projections.

To compare choices or resolutions, lift a chain map $f:P\to P'$ to
matrices $F$ over $A$. Write $D'F-FD=tG$. Squaring gives
$X'F-FX=D'G+GD+t^2H$ for some $H$. Substitution in (4) gives

$$
t^2(Z'F-FZ)=t^2(HD-D'H).
$$

Thus $\bar X'f-f\bar X=d'\bar G+\bar Gd$ and
$\bar Z'f-f\bar Z=\bar H d-d'\bar H$. These are the required
homotopies. In particular one may identify the classes on the free
bar resolution and compute them on a linear resolution.

In the right bar resolution take the first face $u a_1$ with sign
$+1$, and the last face, multiplying $a_j$ into the free factor,
with sign $(-1)^j$. Lift all matrix entries by the chosen section.
The only nonscalar entries arise from the last face. Both $\mu_1$
and $\beta$ vanish on a scalar input. The last two faces in degrees
two and one give sign $-1$, so $-\bar X$ followed by augmentation
represents $\alpha_U$. The last three faces give sign $+1$, so
$\bar Z$ followed by augmentation represents $\beta_U$. This proves
in particular the stated cocycle assertions. It identifies the
operators on Ext by composition with these degree-two and degree-three
classes, using precomposition by the indicated homogeneous chain maps.

Take $V=U$. At bidegree $(0,2)$ the identity has no incoming differential,
no outgoing $d_2$, and no possible outgoing differential after $d_3$.
The target of its $d_3$ is $\operatorname{Ext}_R^3(U,U)$ modulo
the image of $d_2$ from $(1,1)$. Thus it survives precisely under (1).
To see the restriction interpretation, choose a $k$-linear lifting
of $U$ to the lifted $P_0$. On every scalar index this defines a
$B$-chain comparison from the scalar resolution of $U$ to the restricted
total resolution, entirely in column zero. It lifts the identity.
Hence the component at $(0,2)$ induces the restriction to $B$.
Conversely any cocycle with that restriction represents the identity
in this entry. The square-period shift on the scalar resolution shows
that the powers of this class restrict to nonzero classes in every
positive even degree.

If the product lifts freely modulo $t^4$, choose coordinates extending
the given basis. The extra term $t^3\mu_3$ changes the order-three
associator by the negative Hochschild coboundary of $\mu_3$.
Consequently $\beta$ is a coboundary, and so is its action on $U$
in the bar complex. This proves the assertion about lifts.

## Why no further correction is needed for linear resolutions

In the graded situation take a linear resolution of $S_i$ over $R$
and a homogeneous $E$-bimodule section, identical on $E$. Take $D$
by lifting each degree-one entry using this section. Then $X$ in
(4) has entries in $A_1$ and $Z$ has entries in $A_0=E$, by degree.
The entries of $DZ+ZD$ lie in the chosen complement of $tE$ in $A_1$
and are annihilated by $t^2$. Thus $DZ+ZD=0$ already over $A$.
Also $t(XZ-ZX)=D^2Z-ZD^2=0$, whence $XZ=ZX$ since degree one
meets $t^2A$ trivially. Finally $XD-DX$ anticommutes with $Z$,
so $2t^2 Z^2=0$, giving $2Z^2=0$.

It follows that $\partial_0+\partial_1+\partial_2+\partial_3$
already squares to zero. Indeed $\partial_2^2=0$ by parity,
the remaining two mixed terms vanish by the identities just proved,
and $\partial_3^2=0$ since the product of consecutive integral
coefficients is even. This also works in characteristic two.
Only $\partial_3$ contributes to cochains against $S_j$ since every
other component has entries of positive degree. This proves (2).
In characteristic zero the two bottom rows contribute $W/LW$ and
each later row contributes $\ker L/\operatorname{im}L$, proving (3).
In characteristic $p>0$ every identity class in scalar degree $2pj$
has zero outgoing differential and no incoming differential for degree
reasons.

## Computing the operator on quadratic relations

Write $R=T_E(V)/(J)$ with $V=R_1$. Multiplication of the lifted
arrows on a relation $r\in J$ gives $t\ell(r)+t^2 c(r)$ in the chosen
coordinates, with $\ell:J\to V$ and $c:J\to E$. Put
$K=(J\otimes_E V)\cap(V\otimes_E J)$. On this overlap space,

$$
\beta|_K=c\big(\ell\otimes 1-1\otimes\ell\big)|_K.
\tag{7}
$$

Indeed, expanding associativity in order one on $K$ shows that
$(\ell\otimes 1-1\otimes\ell)K\subseteq J$. The terms of $\beta$
with outer operation $\mu_1$ vanish because $\mu_2(J)\subseteq E$
and the section is $E$-bilinear. What remains is (7). This calculation
requires just the quadratic multiplication and the overlap space.

With the endpoint convention of
[Tang, hexagon:2611.01451v1](https://hexagonmath.org/2611.01451v1),
the spaces $J,K$ are dual to $F_2,F_3$ and the relation has
$\ell=-\delta^\vee$ and $c=-X_0^\vee$. The signed Leibniz rule
identifies $(\ell\otimes1-1\otimes\ell)|_K$ with the negative transpose
of $\delta:F_2\to F_3$. Thus (7) is dual to $\delta X_0$.
The terminal differential in Koszul degree $a$ has sign $(-1)^a$.
In (6) the three terminal signs multiply to $(-1)^{a-1}$ on input
degree $a$, so at degree three the sign is positive. On cochains of
degree $u=a-3$ this gives right multiplication by the cubic element
with sign $(-1)^u$. It equals left multiplication since
$\delta X_0$ is graded central. Indeed applying the derivation to
$\delta^2(f)=[X_0,f]$ and comparing with $\delta^2(\delta f)$ gives
$[\delta X_0,f]_{\mathrm{gr}}=0$.

At the marked vertex the element is exactly $z$. Scaling the parameter
by $s$ scales $\mu_1,\mu_2$ by $s,s^2$ and hence (7) by $s^3$.
The split fibre gives zero. The nonzero fibres give the six pairs of
[claim 2](2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md).
In particular those deformations cannot be lifted freely by one more
order, even without a grading constraint on the lift.

The source conventions and inputs just used are in
`references/items/hexagon/2611.01451v1/source/extension_counterexample.tex`,
lines 275–313, 530–611 and 717–780. The thread's existing
[finite input and endpoint conventions](../../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md)
are unchanged.

## Canonical implications

The opportunity on recognizing the degree-three differential from
multiplication is settled by (5)–(7). Formula (2) gives the complete
graded Koszul case, while (1) detects the degree-two scalar class
also in ungraded central cubic deformations. No collapse at page four
is assumed for a general ungraded deformation.
