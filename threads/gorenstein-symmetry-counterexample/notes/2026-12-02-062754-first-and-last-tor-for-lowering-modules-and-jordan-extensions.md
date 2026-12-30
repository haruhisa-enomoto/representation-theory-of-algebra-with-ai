# The first nonzero Tor and the width of the lowering family

Date: 2026-12-02T06:27:54+09:00
Agent: Codex and receiver

**Status.** Proved/agent over $\mathbb Q$ using the established lowering and central-character formulas.

Let $R=\Gamma\ltimes J$ be the rational 336-dimensional algebra, and let $N_m=N(V_m,-m)$ be the left lowering module of projective dimension $4+2m$. Use homological indexing, so $[1]$ raises homology degree one. Write $i$ for inflation from $\Gamma$ to $R$. For a bounded finite-dimensional right $R$-complex $U$, put

$$
F_m=U\otimes_R^{\mathbf L}iN_m,\qquad
G_m=(U|_\Gamma)\otimes_\Gamma^{\mathbf L}N_m.
$$

There is a number $b$ independent of $m$ with $H_j(G_m)=0$ for $j>b$ because $\operatorname{gldim}\Gamma=4$. For an ordinary $U$ one may take $b=4$.

## Why a strip of fixed width is impossible

The split extension gives the triangle $i(J\otimes_\Gamma^{\mathbf L}N_m)\to R\otimes_\Gamma^{\mathbf L}N_m\to iN_m\to$. For $m=0$ its first term is zero. For $m\ge1$ the old tensor $J\otimes_\Gamma^{\mathbf L}N_m$ has $N_{m-1}$ for its homology in degrees zero and one. Its extension class vanishes since $\operatorname{Ext}^2_\Gamma(N_{m-1},N_{m-1})=0$. Indeed the five-term resolution computes the Lie cohomology of $\mathfrak{sl}_2\oplus kt$ on $\operatorname{End}(V_{m-1})$; the Whitehead lemmas give vanishing in degrees one and two on $\mathfrak{sl}_2$, and the central line acts trivially here. Thus tensoring with $U$ gives $F_0=G_0$ and triangles

$$
F_{m-1}\oplus F_{m-1}[1]\longrightarrow G_m\longrightarrow
F_m\longrightarrow F_{m-1}[1]\oplus F_{m-1}[2].
$$

In every degree $j\ge b+2$ this identifies $H_j(F_m)$ with $H_{j-1}(F_{m-1})\oplus H_{j-2}(F_{m-1})$. If $H_r(F_a)\ne0$ for any $r\ge b+1$, induction gives $\binom n k$ copies of that group in $H_{r+n+k}(F_{a+n})$ for $0\le k\le n$. All degrees of the interval $[r+n,r+2n]$ are therefore present. Even a subsequence of arbitrarily late nonzero tensors near the top cannot stay within a fixed-width strip. This conclusion requires no hypothesis on low Tor.

If the first nonzero degrees tend to infinity, the triangles and the uniform bound force $G_m=0$ for large $m$. Indeed the groups of both flanking objects vanish through degree $b$. On any nonzero tail the full Poincaré polynomials then satisfy $P_m(z)=(z+z^2)P_{m-1}(z)$. The first degree increases by one, the last increases by two, and the highest multiplicity is constant.

## Exact coefficients for ordinary detectors

Fix $\ell\ge0$ and take $U=iDN_\ell$. Duality identifies $G_m$ with the vector-space dual of $\operatorname{RHom}_\Gamma(N_m,N_\ell)$, with Tor dimensions in homological degrees corresponding to the Ext degrees. When $m\ne\ell$, contraction with the central element divided by $m-\ell$ contracts the Lie cochain complex. When $m=\ell$ the $\mathfrak{sl}_2$-invariants are scalars, the first and second cohomologies vanish by the Whitehead lemmas, and the degree-three cohomology is one-dimensional by unimodular duality. The exterior cohomology of the central line yields $h(z)=1+z+z^3+z^4$. The preceding triangles therefore give the full Tor polynomial

$$
P_m(iDN_\ell;z)=
\begin{cases}0&m<\ell,\\
(z+z^2)^{m-\ell}h(z)&m\ge\ell.
\end{cases}
$$

For the ordinary right terminal module $T=\operatorname{Ext}^{4+2m}_R(iN_m,R)$, use $T=(DN_0)\otimes_\Gamma R$. This follows at $m=0$ by dualizing the old five-term projectives, since the derived projective dual of $N_0$ over $\Gamma$ is $DN_0[-4]$ in cohomological convention and $R\otimes_\Gamma^{\mathbf L}N_0\simeq iN_0$. The other homology of $(DN_0)\otimes_\Gamma^{\mathbf L}R$ is $iDN_1$ in homological degree one. In fact the algebra anti-involution sends $DN_0$ to $L_0=N(V_0,2)$, sends $DN_1$ to $L_1=N(V_1,3)$, and preserves $J$. Now use $\operatorname{Tor}^\Gamma_1(J,L_0)=L_1$, with all higher Tor zero. The right $R$-action on positive Tor factors through $\Gamma$: in a projective resolution over $\Gamma$ tensored into $R=\Gamma\oplus J$, every positive cycle class has a representative in the $J$-summand, and $J^2=0$. Truncation yields

$$
(iDN_1)[1]\longrightarrow DN_0\otimes_\Gamma^{\mathbf L}R
\longrightarrow T\longrightarrow(iDN_1)[2].
$$

After tensoring with $iN_m$ the middle term vanishes for $m\ge1$ by the distinct central characters. For $m=0$ the first and last terms vanish instead by the preceding coefficient formula. Consequently

$$
P_m(T;z)=
\begin{cases}h(z)&m=0,\\
z^2(z+z^2)^{m-1}h(z)&m\ge1.
\end{cases}
$$

In particular for $m\ge1$ the first nonzero degree is $m+1$, the last is $2m+4$, and their dimensions are both one. The degree immediately below the last has dimension $m$. Thus the terminal module has genuinely late first Tor and bounded last multiplicity, with width exactly $m+3$.

The [source lowering](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md), [two central characters, Lie complexes and the raising step](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md), [projective dual calculation](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), and [terminal module with nonzero ideal action](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md) give the input formulas.

## Ordinary modules with successive nonzero returns

In this section write $F(Z)=iDN_0\otimes_R^{\mathbf L}Z$, $Q=J\otimes_\Gamma^{\mathbf L}-$, $p=z+z^2$ and $h=1+z+z^3+z^4$.

Let $B_j=N_j^{(r_j)}$ be the old Lie module obtained by letting the central element act by $-j+\epsilon$ on $r_j$ copies of the highest-weight representation $V_j$, where $\epsilon$ is one nilpotent Jordan block. At $j\ge1$ the old transfer operator on $V_1\otimes V_j$ is $-\epsilon$ on the lower summand and $2(j+1)-\epsilon$ on the upper one. Thus the old transfer has $H_0(QB_j)=N_{j-1}$ from the coefficient head and $H_1(QB_j)=N_{j-1}$ from the coefficient socle. These identifications are natural in maps commuting with $\epsilon$, by the explicit kernel and cokernel descriptions in the old transfer calculation. The other homology groups vanish. At $j=0$ the whole transfer vanishes. Since $\operatorname{Ext}_\Gamma^2(N_{j-1},N_{j-1})=0$, the canonical map $QB_j\to H_0(QB_j)$ is a projection with complementary summand $N_{j-1}[1]$, after a choice of splitting. Also $U|_\Gamma\otimes_\Gamma^{\mathbf L}B_j=0$ for $j>0$, by filtering the central Jordan block and using the distinct central characters.

Let $X_m$ have underlying $\Gamma$-module $\bigoplus_{j=0}^mB_j$. Give it the return from $B_j$ to $B_{j-1}$ by the composite $J\otimes_\Gamma B_j\simeq N_{j-1}\hookrightarrow B_{j-1}$ onto the coefficient socle. All other components vanish. This is an ordinary $R$-module when $r_j\ge2$ for $0<j<m$, with either endpoint of any positive length. Indeed the underived transfer of the socle inclusion $N_j\hookrightarrow B_j$ is zero when $r_j\ge2$, since on cokernels of $-\epsilon$ it is the map from the socle to the head. Therefore every composition of two returns is zero. A single internal block of length one would instead give a nonzero composition when both adjacent return arrows are present.

These are indecomposable noninflated modules for $m\ge1$. The degree-zero Lie Hom calculation identifies $\operatorname{End}_\Gamma(B_j)$ with the centralizer of one Jordan block, namely $k[\epsilon]/(\epsilon^{r_j})$. There are no old Hom spaces between distinct levels since their central characters differ. A tuple of these endomorphisms commutes with the returns precisely when the constant terms agree at consecutive levels. The resulting endomorphism algebra is local, with nilpotent kernel of the common-constant map to $k$. Moreover $\operatorname{pd}_R X_m=2m+4$. The filtration by levels and subsequently by central powers has factors $iN_j$, giving the upper bound. In the final-level sequence the earlier levels have dimension bound $2m+2$. The calculation of $F(iB_m)$ below gives nonzero homology in degree $2m+4$, which therefore survives in $F(X_m)$.

### Complete profile for internally doubled strings

Assume $m\ge1$ and $r_j=2$ for $0<j<m$. With simple bottom $r_0=1$ one has, for arbitrary positive $r_m$,

$$
P(F(X_m))=z^2h\sum_{j=0}^{m-1}p^j.
$$

With double bottom $r_0=2$, for the same range of tops, one has

$$
P(F(X_m))=h+z^2h\sum_{j=0}^{m-1}p^j.
$$

For the proof first set $r_m=1$. With simple bottom there is a short exact sequence with kernel $\bigoplus_{j=0}^{m-1}iN_j$, the coefficient socles, and quotient $\bigoplus_{j=1}^m iN_j$, the heads. Between the two direct sums the connecting morphism has two kinds of nonzero entries. The diagonal entries from level $j$ to itself arise from the central Jordan extensions. The entries from $j$ to $j-1$ come from the return. The latter become split epimorphisms after applying $F$. To check this, recall the triangle

$$
iQN_j\longrightarrow R\otimes_\Gamma^{\mathbf L}N_j\longrightarrow iN_j\longrightarrow iQN_j[1].
$$

The induced term is killed by $F$ when $j>0$. Under the resulting identification $F(iN_j)=F(iQN_j)[1]$, the connecting map for the return extension is induced by $QN_j\to H_0(QN_j)=N_{j-1}$. Indeed this extension is split on restriction to $\Gamma$, and its return action is precisely that ordinary quotient map. More explicitly, push out the ordinary induction sequence $0\to i(J\otimes N_j)\to R\otimes N_j\to iN_j\to0$ by the return map. The natural maps from the displayed derived triangle to this ordinary sequence give the asserted connecting morphism.

The full connecting matrix is surjective on each homology group. Solve its target equations in increasing order beginning at level zero. At target $j-1$, the diagonal term is already fixed and the return from the as-yet unchosen source at level $j$ is surjective. Hence the total homology in each degree has the dimension of the kernel of the connecting map. Subtraction gives $\sum_{j=1}^mp^j h-z\sum_{j=0}^{m-1}p^j h=z^2 h\sum_{j=0}^{m-1}p^j$. Doubling the bottom adds $iN_0$ on the quotient side and a possible diagonal component from it to level zero. The preceding surjectivity is unchanged, adding precisely $h$ to the answer.

To allow an arbitrary $r_m$, filter off the top level, obtaining $0\to X_{m-1}\to X_m\to iB_m\to0$, where $X_{m-1}$ retains its prescribed block lengths. This sequence is split on restriction to $\Gamma$. The same induction-triangle argument identifies the connecting map under $F$ with the composite

$$
F(iB_m)\simeq F(iN_{m-1})[1]\oplus F(iN_{m-1})[2]
\xrightarrow{\mathrm{pr}_1}F(iN_{m-1})[1]\longrightarrow F(X_{m-1})[1],
$$

where the last map is induced by the coefficient socle inclusion. Neither the target nor this map depends on $r_m$. Its cone, up to the common shift, is $F(X_m)$.

With simple bottom the first nonzero Tor is in degree two for every $m\ge1$. With double bottom it has degree zero. In both cases the top is $2m+4$ with multiplicity one. The penultimate multiplicity is $m$.

### Other internal block lengths

The first-degree obstruction also holds for arbitrary $r_j\ge2$ at internal levels. For $r_0\ge2$, the quotient by $JX_m$ retains a nonzero head at central character zero. Thus $U\otimes_R X_m$ is nonzero. Its dimension is one by old Lie orthogonality and the scalar endomorphisms of $N_0$.

Suppose $r_0=1$. For $m=1$ the top-length argument gives the first Tor in degree two. Let $m\ge2$. For any $j\ge1$, $F(iB_j)$ has the same Poincaré polynomial $p^jh$ as $F(iN_j)$ by the lowering triangle, the splitting of $QB_j$, and old orthogonality. Filter $X_m$ by the substrings $X_{\le j}$. Levels $j\ge2$ contribute no degree zero or one, so both groups vanish in $F(X_m)$. At level two the group $H_2F(X_{\le2})$ surjects onto $H_2F(iB_2)$, of dimension one, since $H_1F(X_{\le1})=0$. If $m\ge3$, the only possible later differential killing this quotient comes from $H_3F(iB_3)$. Its composite into $H_2F(iB_2)$ factors through the map induced by the coefficient socle $N_2\hookrightarrow B_2$. This latter map is zero on the first homology degree two. Indeed the induction triangle identifies it naturally with the map in degree one after applying $F$ to $QN_2\to QB_2$. In degree one only $H_0(Q-)$ can contribute, since $F(iN_1)$ begins in degree one and $F(iN_1)[1]$ begins in degree two. The map on $H_0(Q-)$ is zero on the socle inclusion when $r_2\ge2$. Therefore the one-dimensional quotient survives level three. All levels $j\ge4$ have $H_2F(iB_j)=H_3F(iB_j)=0$ and cannot affect it. This proves that the first nonzero Tor is exactly two.

There is no bounded top strip even without the bottom calculation. The degree $2m+4-k$ coefficient from the final subquotient $iB_m$ is $m^k/k!+O_k(m^{k-1})$ for each fixed $k\ge1$. The target of its connecting morphism has dimension at most the sum of the coefficients in degree $2m+3-k$ of $p^jh$ over $j<m$. Only $j=m-d$ with $2d\le k+1$ contribute, and each dimension is $O_k(m^{k+1-2d})$. Thus the surviving group at every fixed depth $k$ below the top still has a lower bound $m^k/k!-O_k(m^{k-1})$. No derived splitting of the entire $R$-module string is used.