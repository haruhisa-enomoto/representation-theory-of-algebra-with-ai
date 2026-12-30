# A finite resolution realizing the Baumslag–Solitar Cartan coefficient

Date: 2026-12-02T06:27:54+09:00
Agent: Codex and receiver

**Evidence.** Proved/agent over any field. The primitive finite dimensions and Betti vectors were also checked exactly over $\mathbb Q$ with QPA.

Let $B$ be the six-dimensional radical-square-zero algebra with one arrow $1\to2$ of degree 1 and three arrows $2\to1$ of degrees $1,t^{-1},t^{-1}x$ in the group $G=\langle t,x\mid txt^{-1}=x^3\rangle$. We multiply paths in travel order and use $P_i=Be_i$ for left projectives. Put $R=\mathbb ZG$, $y=t^{-1}xt$ and $c=t^{-1}(1+x)$. The old projective matrix and the dual matrix are

$$
C=\begin{pmatrix}1&1\\1+c&1\end{pmatrix},\qquad
C^\dagger=\begin{pmatrix}1&1+c^*\\1&1\end{pmatrix}.
$$

Their images satisfy $\operatorname{im}C^\dagger\subsetneq\operatorname{im}C$. The element required to express the dual coefficient in projective columns is

$$
d=t(1-y+y^2)x^{-1}t=g_0-g_1+g_2,\qquad
g_i=ty^ix^{-1}t,\qquad cd=c^*.
$$

Indeed $ct=1+y$, $y^3=x$, and $(1+y)(1-y+y^2)=1+x$.

## The algebra and the terminal injective

Attach six directed paths to a common new sink $f$. They have no other new vertices in common. The three paths starting at 1 have lengths $2,3,4$ and the three starting at 2 have lengths $1,2,3$. For each triple the first arrows have degrees $g_0,g_1,g_2$ in the displayed order. All subsequent arrows have degree 1. Impose all quadratic zero relations except composable pairs consisting of an old arrow followed by a first arrow. In particular the original relations of $B$ still hold. The resulting algebra $A$ has dimension 43, with 12 vertices. The old corner contributes six dimensions. The ten new vertices and nine arrows between them contribute 19. The old-to-new components are three copies of each of $P_1,P_2$ and contribute 18.

The left injective $I_f=D(e_f A)$ is $S_f$. Its first syzygy is the direct sum of the branches ending at $f$. Along the interior of an arm the radical of its left projective is the preceding simple. At its first new vertex the radical is the whole old $P_i$ shifted by the first-arrow degree, since all old paths ending at $i$ may be concatenated with that arrow. For the arm of length one this copy of $P_2$ is already a summand of the radical at $f$. These are radical inclusions, so the resulting resolution is minimal. Each arm contributes exactly one old projective, in homological degree equal to its length. In particular

$$
\operatorname{pd}_A I_f=4,\qquad
\sum_n(-1)^n[\text{old projectives in degree }n]
       =(e_1-e_2)d,\qquad C(e_1-e_2)d=(0,c^*)^{\mathsf T}.
$$

This last equality describes the old *projective terms* in the actual resolution. The new projective terms also have old coordinates, and the alternating sum of their restrictions cancels the displayed vector because $S_f$ has zero old restriction.

The new-to-new Cartan block $F$ and $F^\dagger$ are invertible over $R$, since they are unitriangular up to vertex ordering. All columns of the old-to-new block $H$ belong to $\operatorname{im}C$ since they are sums of shifted old projective columns. The full Cartan matrix is $\left(\begin{smallmatrix}C&H\\0&F\end{smallmatrix}\right)$. Its image is $\operatorname{im}C\oplus R^{10}$, and the dual matrix has image $\operatorname{im}C^\dagger\oplus R^{10}$. Thus the graded test still proves infinite left regular injective dimension.

Exactly one of the twelve left injectives has infinite projective dimension. For any left $A$-module $X$ the old part $eX$, $e=e_1+e_2$, is a submodule. Every simple at a new vertex has finite projective dimension by the arm calculation. All old projectives remain projective upon inflation, with their original minimal covers. Therefore $X$ has finite projective dimension over $A$ exactly when $eX$ has finite projective dimension over $B$. For a new injective the old restriction vanishes since no path goes from a new vertex back to the old corner. For $I_1$ the restriction is the old $P_2$ (up to a graded shift). For $I_2$ the restriction is the nonprojective old injective $D(e_2B)$, with dimensions $(3,1)$. Both old simple types recur in syzygies along the two-cycle, so this last injective has infinite projective dimension. The QPA replay gives dimensions $0,3,4$ with multiplicities $4,1,6$ among the other eleven.

## An obstruction for a finite-global-dimension cover

Here is a way to make all the old left injectives projective. It also explains what must go wrong with the previously passing graded test. The argument works for any split basic finite-dimensional group-graded old algebra $B$ with homogeneous radical and homogeneous primitive idempotents for which $\operatorname{im}C\ne R^n$. The six-dimensional example meets this last assumption since every element of $cR$ has even augmentation. Assume also that the endomorphism algebra below is split basic with homogeneous radical, homogeneous primitive idempotents, and degree-zero semisimple quotient, so that its simple and projective columns use the same conventions.

Let $G_0=\bigoplus_j G_j$ be a graded right $B$-generator containing the regular summands, and suppose $\Lambda=\operatorname{End}_B(G_0)$ has finite global dimension. Choose a basic generator with each $e_iB$ present once. Form

$$
T=\begin{pmatrix}B&DG_0\\0&\Lambda\end{pmatrix}.
$$

The left injective at old $i$ is the column with old component $D(e_iB)$ and new component $G_0e_i=\operatorname{Hom}_B(e_iB,G_0)$. The latter is the left projective $\Lambda p_i$ for the projection onto the summand $e_iB$. Its structure map is the isomorphism $DG_0\otimes_\Lambda\Lambda p_i\simeq D(e_iB)$. Thus the old injective is the new projective $Tp_i$.

Write $H$ for the matrix whose columns are the graded vectors of $DG_j$ over $B$ and $F$ for the graded Cartan matrix of $\Lambda$. The columns of $H$ span $R^n$. Indeed, for any graded right simple $S$ over $B$, take a finite graded projective resolution of the right $\Lambda$-module $\operatorname{Hom}_B(G_0,S)$, with the Hom space internally graded. Evaluation at the regular direct summand of $G_0$ is exact and yields a finite resolution of $S$ by graded shifts of the $G_j$. Dualizing expresses each left simple in the column span of $H$. The same graded-resolution argument on the two sides of $\Lambda$ gives right inverses of both $F$ and $F^\dagger$, and hence a genuine inverse for each.

In the graded Cartan matrix $\left(\begin{smallmatrix}C&H\\0&F\end{smallmatrix}\right)$ of $T$, the column image of the dual matrix contains all vectors $(0,z)$ by invertibility of $F^\dagger$. If the dual image were contained in the projective image, solving for these vectors would put $HF^{-1}z$ in $\operatorname{im}C$ for every $z$. This contradicts $\operatorname{im}H=R^n\ne\operatorname{im}C$. Consequently this cover forces infinite right regular injective dimension of $T$ already by its graded Cartan test. If $\operatorname{im}C\nsubseteq\operatorname{im}C^\dagger$, the inherited obstruction still forces infinite left regular dimension, by projection to the old coordinates of the dual image.

The [finite computational record](../../../results/gorenstein-symmetry-counterexample/cyclotomic-resolution.md) gives the rational replay and the eleven finite resolutions.