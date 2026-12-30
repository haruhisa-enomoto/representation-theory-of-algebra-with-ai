# A nonzero product through the old corner repairs a primitive injective

Date: 2026-12-02T07:14:14+09:00
Agent: receiver and Codex
Status: proved/agent.

**Status.** Proved/agent over $\mathbb Q$. A separate 29-dimensional presentation checks the local resolutions in both specializations with QPA. The 10,108-dimensional example below uses the established rational omitted simple for its infinite chain.

Use travel-order paths and right modules. For the resulting algebra $A$ write $P_v=e_vA$ and $I_v=D_{\mathbb Q}(Ae_v)$. In particular the vertex named $k$ below is a quiver label.

## Construction

Take $L_0$ to be the 8,917-dimensional rational algebra with omitted left simple $M$ at $j=9$. Put $a=4$. The right projective $e_aL_0$ has dimension 23 by the old Cartan matrix. Adjoin a source $q$ with old row $e_aL_0$ to obtain $L'$. Thus $Q=e_qL'$ has one-dimensional top at $q$ and radical $e_aL_0$. Set

$$
L=L'\times \mathbb Q(b\xrightarrow{u} d\xrightarrow{c}k)/(uc).
$$

Write $P_v^L=e_vL$. The left ideal $T=Le_d$ has components $\mathbb Q$ at $b,d$, and the right ideal $P_b^L$ also has these two components. Multiplication into the old path $u$ identifies $DT=P_b^L$. Put $I=D_{\mathbb Q}(e_j L)$ and $K=P_k^L\oplus P_b^L\oplus Q$. Use the two-vertex algebra $D$ with one arrow $\alpha:f\to g$, two arrows $\beta_1,\beta_2:g\to f$ and radical square zero. Form the block algebra

$$
A=\begin{pmatrix}L&J\\V&D\end{pmatrix},\qquad
J=(I\otimes S_f)\oplus(T\otimes fD),\qquad V=De_g\otimes K.
$$

Unadorned tensor products are over $\mathbb Q$. For a scalar $\lambda$ the product $JV\to L$ vanishes on the $I$-term. Identify the other balanced tensor with $T\otimes K$ by the basis $\alpha$ of $e_fDe_g$, and send $t\otimes x$ to $\lambda t c\,\mathrm{pr}_k(x)$, where $\mathrm{pr}_k$ is the projection to $P_k^L=\mathbb Q e_k$. For $VJ\to D$ take the $T$-term, project $K\otimes_L T$ to $e_bLe_d=\mathbb Q u$, and send the coefficient of $u$ to $\beta_1$, extending $D$-bilinearly. Take zero on the $I$-term. This pairing is nonzero at every $\lambda$. The ideal $\mathbb Qc$ annihilates $J$ on the left and $Kc=0$. The image $\mathbb Q\beta_1$ annihilates $V$ on the left and $J$ on the right. These identities give both Morita-context associativity conditions.

For $\lambda=1$ the old arrow $c$ is the composite $d\to f\xrightarrow{\alpha}g\to k$, and $\beta_1$ is the composite $g\to b\xrightarrow{u}d\to f$. Both products are nonzero. The old $L_0$ and the new component are connected in both directions, using $I$ into $f$ and $g\to q\to a$ in the other direction. The dimensions of $L,J,V,D$ are respectively $8,946,1,103,54,5$. The total is $10,108$ for either $\lambda=0$ or $\lambda=1$. The $1,099$-dimensional $I$ and the dimension at $a$ follow from [the stated Cartan convention and rows](../../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-005502-action-cones-on-the-rational-nakayama-examples.md).

## The recurrent simple

As before, multiplication by $\alpha:gA\to fA$ is the identity on the two copies of the old $K$. On the new part its image is $\mathbb Q\alpha$ and its kernel is spanned by $\beta_1,\beta_2$. Hence $\Omega^2S_f=S_f^2$. It has actual coherent predecessors at every depth. To see this the old minimal resolution of $M$ induces to $L$ with its only additional nontrivial vertex complex at $q$ given by $e_aL_0\otimes_{L_0}P_\bullet$. This is acyclic because $a\ne j$. Dualization over $L$ gives the original acyclic projective dual over $L_0$. In the construction with $eA$, $e$ the sum of old vertices, $I\otimes S_f$ supplies the single cohomology $S_f$. The $T\otimes fD$ term contributes nothing: the dual projectives are all at vertices of $L_0$ and $T$ is supported on $b,d$. Thus the [minimal predecessor construction](2026-12-02-064041-a-branching-simple-with-a-single-infinite-chain-of-predecessors.md) applies for both products.

## The injectives at three vertices

First, $I_g=P_b$. Multiplication into $e_bAe_g=\mathbb Q(u\otimes\alpha)$ pairs the components of $e_bA$ and $Ae_g$ perfectly. These are four one-dimensional pairings, at $b,d,f,g$, represented by the subpaths of $b\to d\to f\to g$. This is independent of $\lambda$.

Second, $I_d$ has minimal resolution

$$
0\longrightarrow P_k\oplus P_q\longrightarrow P_f\longrightarrow I_d\longrightarrow0.
$$

Indeed $I_d$ restricts on the old vertices to $DT=P_b^L$. Its new part is $fD$, since $Ke_d=\mathbb Q u$. Evaluation into the vector at $(f,d)$ identifies the new part of $P_f$ with that of $I_d$. On the old part it is the projection $K\to P_b^L$ by multiplication into $u$. Its kernel is $P_k^L\oplus Q$ with zero new part. Both are $A$-projectives: $e_k J=e_qJ=0$. This proves projective dimension one.

Finally, when $\lambda=1$, one has

$$
I_k=P_d.
$$

Multiplication into the line $\mathbb Q c=e_dAe_k$ pairs the four one-dimensional components on each side at $d,f,g,k$. The pairing at $f$ multiplies the old-to-$f$ vector by $\alpha\otimes e_k$; the pairing at $g$ multiplies the old-to-$g$ vector by $e_g\otimes e_k$. Their common value is $\lambda c$. The endpoint pairings use the two idempotents. This proves nondegeneracy on all four components, hence the right-module isomorphism.

For $\lambda=0$, the same primitive injective has infinite projective dimension. Denote by $iK$ the right module on the old part $K$ with zero new components and by $F$ the right module on $fD$ with zero old components. Both are modules even at $\lambda=1$ since $Kc=0$ and $fD\beta_1=0$. The cover of $I_k$ at $\lambda=0$ is $P_d\oplus P_f$: $P_d$ maps isomorphically on the old component, with zero map on its new component, and $P_f$ maps isomorphically on the new component. The old component of the kernel is the graph of the projection of $K$ onto $P_k^L$ inside $P_d$. Its new component is the $fD$ in $P_d$. They have zero connecting maps because $e_kJ=0$, $\alpha\beta_1=0$ and $JV=0$. Therefore

$$
\Omega I_k=iK\oplus F\quad(\lambda=0).
$$

At either parameter, the natural surjections $P_f\to F$ and $P_b\to iP_b^L$ give $\Omega F=iK$ and $\Omega(iP_b^L)=F$. The latter kernel is a pure $fD$ since $uc=0$. As $P_b^L$ is a summand of $K$, the left branch $\lambda=0$ has $\operatorname{pd} I_k=\infty$. Thus the change to $\lambda=1$ genuinely lowers this primitive projective dimension from infinity to zero.

Other injectives still obstruct a finite regular side. For example, $I_q$ has old component the right simple at $q$ and new component $fD$, since $Ke_q=\mathbb Qe_q$. Its cover $P_f\to I_q$ induces the top quotient of $Q$ on the old part (and kills $P_k^L\oplus P_b^L$), and is an isomorphism on $fD$. Thus $\Omega I_q$ contains $iP_b^L$ as a direct summand and has infinite projective dimension for both choices. The branching simple has nonzero $\operatorname{Ext}^2_{\mathrm{right}\ A}(S_f,gA)$ of dimension three by the same two-term resolution as in the predecessor construction. These give both infinite regular dimensions.

## Bounded ordinary replay

In [check_factored_bridge.py](../../../experiments/gorenstein-symmetry-counterexample/verify_factored_bridge.py) replace $L_0$ by the two isolated rational scalar vertices $j,a$. The resulting two 29-dimensional algebras verify all three primitive calculations above, the doubling of $S_f$, the $iP_b^L$ return, and its occurrence in $\Omega I_q$. This small test concerns the local module calculations. The infinite predecessors use the rational omitted simple in the full construction. [Exact rational output](../../../results/gorenstein-symmetry-counterexample/factored-bridge.md).
