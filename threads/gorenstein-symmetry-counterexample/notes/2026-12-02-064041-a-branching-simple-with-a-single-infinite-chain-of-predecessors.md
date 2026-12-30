# A simple module with a branching syzygy and predecessors of every depth

Date: 2026-12-02T06:40:41+09:00
Agent: Codex and receiver

**Status.** Proved/agent, using the recorded rational Strong Nakayama example. The modules whose syzygies branch in the constructions below are right modules.

## Turning an omitted simple into an exact projective coresolution

Let $L$ be a split basic finite-dimensional algebra and $M$ a split simple left module with $\operatorname{Ext}^i_L(M,L)=0$ for every $i\ge0$, including $\operatorname{Hom}_L(M,L)=0$. Let $j$ be its vertex, $I=D(e_jL)$ its left injective envelope, and $P_\bullet\to M$ a minimal resolution by finite left projectives. Its right projective dual $Q_i=\operatorname{Hom}_L(P_i,L)$ gives an exact complex

$$
0\longrightarrow Q_0\longrightarrow Q_1\longrightarrow Q_2\longrightarrow\cdots.
$$

For an algebra $A$ with idempotents $e+h=1$ assume $eAe=L$ and $eAh=I\otimes_k W$ as an $(L,hAh)$-bimodule, for an ordinary right $hAh$-module $W$. Apply $-\otimes_L eA$ to the displayed complex, giving right $A$-projectives $T_i=Q_i\otimes_L eA$. At $e$ the resulting complex is the original exact complex. At $h$ it is naturally $\operatorname{Hom}_L(P_\bullet,I)\otimes_k W$. Its sole cohomology is in degree zero and equals $W$, since $I$ is injective and $\operatorname{Hom}_L(M,I)=k$. Consequently there is an exact sequence of right $A$-modules

$$
0\longrightarrow W\longrightarrow T_0\longrightarrow T_1\longrightarrow T_2\longrightarrow\cdots,
$$

where $W$ has zero $e$-component. This conclusion holds regardless of the opposite bimodule $hAe$ and both off-diagonal pairings. The induced action on the kernel identifies the right $hAh$-action with the prescribed one.

All matrices between consecutive $T_i$ are radical: they come from the radical maps between indecomposable old projectives, and the corner radical is $e(\operatorname{rad}A)e$. If $W$ is a nonprojective indecomposable, its image in $T_0$ lies in the radical whenever $W$ is simple. More generally this image lies in the radical in both constructions below for every $W$ supported at the new vertices, since $T_0$ has top supported on the old vertices. In this case set $Y_1=T_0/W$, and $Y_n=\operatorname{coker}(T_{n-2}\to T_{n-1})$ for $n\ge2$. The exact sequence furnishes minimal projective covers and gives the actual module isomorphisms $\Omega^nY_n\simeq W$ and $\Omega Y_{n+1}\simeq Y_n$.

## A one-step branch

Take $C=k\oplus k^r$ with square-zero radical and $r\ge2$. Take $A=\left(\begin{smallmatrix}L&I\\0&C\end{smallmatrix}\right)$ where $I_C$ uses the augmentation. For the right simple $S$ at the new scalar vertex $h$, the cover is $hA=C$ and $\Omega S=S^r$. The preceding coresolution provides predecessors of $S$ of every depth.

Both ordinary regular injective dimensions are infinite. On the right, applying $\operatorname{Hom}_A(-,hA)$ to the right resolution at $h$ is the same as applying $\operatorname{Hom}_C(-,C)$ to the resolution of $k$. Its first Ext has dimension $r^2-1$, since the restriction $\operatorname{End}_C(C)\to\operatorname{Hom}_C(\operatorname{rad}C,C)$ has one-dimensional image and the target has dimension $r^2$. The branch gives nonzero Ext in every subsequent degree. For left regular injective dimension, consider the injective right module $D(Ah)$. Its old part is the projective $DI=e_jL$, its new part is $DC$, and its structure map is evaluation onto the one-dimensional socle of $DC$. Its minimal cover is $e_jA\oplus(hA)^r$. This is the identity on the old part. At the new vertex its kernel lies in $(e_j I)\oplus(\operatorname{rad}C)^r$ and is semisimple. Counting dimensions gives

$$
\Omega D(Ah)\simeq S^{\,\dim(e_j I)+r^2-1}.
$$

More generally, the triangular algebra with lower corner any $C$ and upper-right bimodule $I\otimes_k W$ gives the same coresolution of $W$. All its forward syzygies are the inflations of the ordinary right $C$-syzygies because the new right projectives are supported entirely in the $C$-corner.

## A two-step branch with a nonzero product through the old corner

Take the split algebra $D$ on $f,g$, with one arrow $\alpha:f\to g$, $r\ge2$ arrows $\beta_1,\dots,\beta_r:g\to f$, and radical square zero. Use travel order, with $e_aDe_b$ consisting of paths from $a$ to $b$. Let $S_f$ be the simple right $D$-module at $f$, and set

$$
J=I\otimes_k S_f,\qquad V=De_g\otimes_k K,\qquad
A=\begin{pmatrix}L&J\\V&D\end{pmatrix},
$$

where $K$ is the right dual of a split simple quotient of the left $L$-module $I$. In particular $K$ is one-dimensional. A quotient map $I\to DK$ gives a nonzero functional $\lambda:K\otimes_L I\to k$. The product $J\otimes_D V\to L$ is necessarily zero because $S_fe_g=0$. Set the other product $V\otimes_L J\to D$ by the $D$-bilinear extension of

$$
(e_g\otimes w)(i\otimes s_f)=\lambda(w\otimes i)\beta_1
$$

for a chosen basis element $s_f$. This map is well-defined because $\beta_1$ is killed by the right radical and lies in $e_gDe_f$. Both Morita-context identities hold because every $\beta_i$ kills $V$ on the left, and the right radical kills $J$. This constructs an ordinary algebra with two nonzero off-diagonal bimodules and a nonzero product $VJ=k\beta_1$.

The right projective map $gA\to fA$ is left multiplication by $\alpha$. It is an isomorphism $K\to K$ on the old components. On new components it has image $k\alpha$ and kernel $\bigoplus_i k\beta_i$. Its image is therefore $\operatorname{rad}(fA)$. Its kernel is annihilated by $V$ and by the radical of $D$. We obtain a minimal sequence

$$
0\longrightarrow S_f^r\longrightarrow gA\xrightarrow{\alpha}fA\longrightarrow S_f\longrightarrow0.
$$

In particular $\Omega^2S_f=S_f^r$, while $\Omega S_f$ has nonzero old restriction $K$ and top $S_g$. The arbitrary-depth coresolution holds with $h=f+g$ and $W=S_f$ as above. Applying $\operatorname{Hom}_A(-,gA)$ to this sequence gives $\dim\operatorname{Ext}^2_{\mathrm{right}\,A}(S_f,gA)=r^2-1$, since $\operatorname{Hom}_A(S_f,gA)$ has basis the $\beta_i$ and $\operatorname{End}_A(gA)=k$ restricts with rank one. The branching then gives infinite right regular injective dimension.

There is also an elementary left-side obstruction for this rank-one mixed product. Let $H=D(Af)$, a right injective. Its old part is $DI=e_jL$, and its new part $D(Df)$ has top $S_g^r$ and socle $S_f$. The old projective $e_jA$ maps identically on $DI$, with its $f$-space $e_jI$ mapping onto $k$ by evaluation. A minimal cover of $H$ is $e_jA\oplus(gA)^r$ provided $e_jL$ is nonsimple. Indeed the old contributions from the $g$ generators factor through the simple $K$, and any such submodule of the indecomposable nonsimple projective $e_jL$ lies in its radical. The kernel vanishes at $g$ and its entire $f$-space is killed by all outgoing radical actions: the $e_jI$ component uses $JV=0$, and each $\beta_i$ kills $V$. At $f$ the cover has space $(e_jI)\oplus(k^r)^r$, with rows indexed by the $r$ projective summands $gA$ and columns by the arrows $\beta_i$. Project this space onto the $r(r-1)$ entries in columns $2,\ldots,r$. On the kernel the projection is onto, since its value in $Hf=k$ can always be canceled using $e_jI$. The projection annihilates the radical of the kernel: the only remaining possible source of these entries is the old component acting by $J$, which lands in column one by $VJ=k\beta_1$. Thus at least $r(r-1)$ copies of $S_f$ split from the first syzygy of $H$. Explicitly choose an $f$-space complement representing these entries; it is in the socle and independent modulo the radical, so the corresponding maps from and to the $f$-simple split. Consequently $D(Af)$ has infinite projective dimension and the left regular injective dimension is infinite as well.

## Sizes over the rationals

Take the rational Strong Nakayama algebra $L=\operatorname{End}_\Lambda(\Lambda\oplus Z)^{\mathrm{op}}$ of dimension $8,917$, and its omitted ninth left simple $M$. Its left injective envelope $I=D(e_9L)$ is dual to the **row** at vertex nine for the convention $C_{ab}=\dim e_a L e_b$. That row is $(256,256,400,153,6,2,8,5,13)$, of sum $1,099$, and $\dim e_9 I=13$. The one-step algebra has dimension $10,017+r$, in particular $10,019$ for $r=2$. At that value its new right injective has first syzygy $S^{16}$. The two-step algebra has dimension $8,917+1,099+2+(r+3)=10,021+r$, hence $10,023$ for $r=2$. These are mathematical dimensions obtained from the established old input and the displayed vector-space constructions.

Inputs: [the rational omitted left simple and exact algebra size](../../auslander-reiten-counterexample/notes/2026-10-10-085618-exact-algebra-and-module-dimensions.md), and [the ninth row and column with the module convention](2026-12-02-005502-action-cones-on-the-rational-nakayama-examples.md).
