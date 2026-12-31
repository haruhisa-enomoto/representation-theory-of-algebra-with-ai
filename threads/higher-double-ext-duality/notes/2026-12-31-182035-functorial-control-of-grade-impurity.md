Date: 2026-12-31T18:20:35+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent. No independent audit or novelty claim.

# A functorial description of grade n−1 impurity

## Statement

Let Λ be two-sided Noetherian semiperfect and two-sided quasi
$n$-Gorenstein, $n\ge1$. This includes two-sided quasi Auslander–Gorenstein
rings. Work with finitely presented modules. Write $E_j=\operatorname{Ext}^j(-,Λ)$,
alternating the side, and give zero grade infinity. Strong grade at least
$j$ means that every submodule has grade at least $j$. Purity of grade
$j$ means that every nonzero submodule has grade exactly $j$.

Take a right module $M$ of grade $n$, let $N=E_nM$, set $r=n-1$ and
write $I^i$ for term $i$ of the minimal injective resolution of the **left**
regular module. For any left submodule $L\subseteq N$ define

$$
S(L)=\bigcap_{f:L\to I^r}\ker f,\qquad
T(L)=\ker\sigma_r(L),\qquad Q(L)=L/T(L),
$$

where $\sigma_j$ is the higher evaluation into $E_jE_j$, with ordinary
evaluation for $j=0$.

The filtration $0\subseteq S(L)\subseteq T(L)\subseteq L$ is functorial
for arbitrary homomorphisms between such modules.

* $S(L)=L\cap S(N)$ is the largest submodule of strong grade at least
  $n$. If nonzero it is pure of grade $n$.
* $T(L)$ is the largest submodule of ordinary grade at least $n$.
  If nonzero it has grade $n$ and delooping level at most $n$.
  In particular $T(N)=N$. If $T(L)/S(L)$ is nonzero it has grade $n$,
  yet every nonzero submodule of it contains a submodule of grade $r$.
* $Q(L)$ and $E_rL$ are simultaneously zero exactly when $L=T(L)$.
  Otherwise both are pure of grade $r$ and have delooping level at most
  $r$. There are natural identifications
  $$
  E_rQ(L)\simeq E_rL
    \simeq\ker\big(E_n(N/L)\longrightarrow E_nN\big).
  $$
  The second is natural for maps of pairs. In particular, every nonzero
  $L$ has grade $n$ or $r$.

The individual host $N$ is pure exactly when
$\operatorname{Tor}^{Λ}_n(M,I^r)=0$. At a fixed degree $n$, the following
conditions on Λ are equivalent.

1. $E_nM$ is pure for every right module $M$ of grade $n$.
2. Every finitely presented left module of grade at least $n$ has strong
   grade at least $n$.
3. $E_nZ$ has strong grade at least $n$ for **every** finitely presented
   right module $Z$.
4. The flat dimension of $I^r$ is at most $n-1$.

The statements also hold with the sides interchanged. Thus, at all degrees
through $n$, purity on first Ext images detects the corresponding Auslander
bounds on the injective resolution.

## Grade and evaluation facts

We use both sided versions of Huang–Qin, [Lemma 2.1 and Definition
2.2](https://arxiv.org/abs/math/0409161v2), local
`references/items/arxiv/math-0409161v2/source/arxiv-source.tex`,
lines 145–177. In either orientation and for $1\le j\le n$ we have

$$
\operatorname{grade}E_jX\ge j,\qquad
\operatorname{s.grade}E_{j+1}X\ge j.
$$

Thus $N$ has grade at least $n$ and strong grade at least $r$. By
[the Ext-host theorem](2026-08-07-085757-ext-host-delooping-purity.md),
any nonzero submodule of $N$ of grade at least $n$ has grade exactly $n$.
Its adjacent vanishing follows from the ordinary grade bound on $E_n$,
so its delooping level is at most $n$. We use the same argument on either
side in each positive degree at most $n$.

For $0\le j\le n$ and $\operatorname{grade}X\ge j$, the following
kernel formula is the part of Huang–Qin's proof of Theorem 3.2,
equations (2)–(4), that we need. We include the construction to identify
the map and account for the finite range. Write $P_\bullet\to X$ for a
resolution by finitely generated projectives, $(-)^*=E_0$ and

$$
C_i=\operatorname{coker}(P_{i-1}^*\longrightarrow P_i^*)\quad(i\ge1).
$$

When $j>0$, the grade hypothesis gives the projective resolution
$0\to P_0^*\to\cdots\to P_j^*\to C_j\to0$. Biduality identifies
$E_jC_j$ with $X$. Put $Y=\operatorname{im}(C_j\to P_{j+1}^*)$.
We have exact sequences

$$
0\to E_jX\to C_j\to Y\to0,\qquad
0\to Y\to P_{j+1}^*\to C_{j+1}\to0.
$$

Applying $E_j$ to the first inclusion gives precisely $\sigma_j(X)$
under the above identification, by the projective construction of higher
evaluation. The induced map $E_jY\to E_jC_j$ is injective by
$E_{j-1}E_jX=0$. Dimension shifting therefore gives

$$
\ker\sigma_j(X)\simeq E_{j+1}C_{j+1}.
$$

For $j=0$ the formula follows from the ordinary transpose sequence.
Indeed, put $Y=\operatorname{im}(P_0^*\to P_1^*)$. Then
$Y^*\subseteq P_0^{**}$ is the kernel of $P_0^{**}\to X^{**}$.
Quotienting by the image of $P_1^{**}$ identifies the evaluation
kernel with $\operatorname{coker}(P_1^{**}\to Y^*)=E_1C_1$.

We also need that any module $X$ of grade at least $n+1$ has strong
grade at least $n$. The same truncated projective resolution gives
$X\simeq E_{n+1}C_{n+1}$, so this follows from the second quasi bound.

## Proof of the filtration

The kernel formula at $j=r$ gives $\operatorname{grade}T(L)\ge n$ by
the ordinary grade bound. For any $U\subseteq L$ of grade at least $n$,
$\sigma_r(U)$ has zero target. Naturality for $U\hookrightarrow L$
gives $U\subseteq T(L)$. This proves maximality, and the Ext-host theorem
gives the asserted grade and delooping bound. Naturality also gives
functoriality under all maps between the modules in question.

If $V$ is a nonzero submodule of $Q(L)$, lift it to $H\subseteq L$
containing $T(L)$. The sequence $0\to T(L)\to H\to V\to0$ gives
$\operatorname{grade}V\ge r$, since $H$ has grade at least $r$.
If $V$ had grade at least $n$, so would $H$, violating maximality.
Thus $Q(L)$ is pure of grade $r$ when nonzero. The same exact sequence
for $H=L$ gives $E_rQ(L)\simeq E_rL$. The sequence
$0\to L\to N\to N/L\to0$ gives the stated kernel description since
$E_rN=0$. Consequently $E_rL$ is a submodule of $E_n(N/L)$, hence has
**strong** grade at least $r$.

Suppose now that $Q(L)\ne0$, so $L$ has grade $r$. For $r>0$, every
nonzero submodule of $E_rL$ therefore satisfies the Ext-host theorem in
degree $r$, giving purity and the delooping bound. Moreover $Q(L)$
embeds by construction into $E_r(E_rL)$, where $E_rL$ has exact grade
$r$. A second application gives the bound for $Q(L)$. For $r=0$, both
$E_0L$ and $Q(L)\subseteq E_0E_0L$ embed into finitely generated
projectives, by dualizing finite free presentations. Hence they are
torsionless, pure of grade zero and of delooping level zero.

For a left module $B$, strong grade at least $d$ is equivalent to
$\operatorname{Hom}(B,I^i)=0$ for $0\le i<d$. Indeed, vanishing passes
to submodules by injectivity and gives the grade bound there. Conversely
take the least $i<d$ admitting a nonzero map $B\to I^i$. The cycles of
$I^i$ are essential by minimality. Restricting to their inverse image
gives a nonzero cocycle on a submodule, with zero incoming boundaries
by minimal choice of $i$ and injectivity of $I^{i-1}$ if $i>0$.

Apply this criterion to $L$, already of strong grade at least $r$.
Every map $S(L)\to I^r$ extends to $L$, hence vanishes. This proves
that $S(L)$ has strong grade at least $n$. Maximality follows directly,
as do functoriality and $S(L)\subseteq T(L)$. Extension of maps from
$L$ to $N$ gives $S(L)=L\cap S(N)$. Purity follows from the Ext-host
theorem. Every nonzero submodule of $L/S(L)$ admits a nonzero map to
$I^r$ by construction, and has strong grade at least $r$ by the same
criterion, which passes to quotients. Thus each contains a submodule
of grade $r$. Finally $T(L)/S(L)$ has grade at least $n$ by the long
exact sequence. If its grade were at least $n+1$, its strong grade
would be at least $n$ as shown above, forcing it to vanish.

## Detecting the Auslander bound

For any finitely presented right module $Z$ we have a natural isomorphism

$$
\operatorname{Hom}_{Λ^{\mathrm{op}}}(E_nZ,I^r)
     \simeq\operatorname{Tor}^{Λ}_n(Z,I^r).
$$

Apply the exact contravariant functor $\operatorname{Hom}_{Λ^{\mathrm{op}}}(-,I^r)$
to the dual of a resolution by finitely generated projectives and use
$\operatorname{Hom}_{Λ^{\mathrm{op}}}(P^*,I^r)\simeq P\otimes_Λ I^r$.
Since $E_nZ$ always has strong grade at least $r$, vanishing is equivalent
to strong grade at least $n$. For $Z=M$ this is exactly host purity by
the Ext-host theorem. For all $Z$ it is equivalent to condition 4,
by commutation of Tor with filtered colimits and the flat dimension
criterion. This proves the individual test and $3\Leftrightarrow4$.

To prove $1\Rightarrow2$, take a left module $X$ of grade at least $n$.
The kernel formula at $j=n$ shows that $\ker\sigma_n(X)$ has strong
grade at least $n$ by the second quasi bound. The right module $E_nX$
has grade at least $n$. If its grade is larger then $E_nE_nX=0$,
and otherwise condition 1 gives purity of $E_nE_nX$. In either case
the image of $\sigma_n(X)$ has strong grade at least $n$. The same
holds for $X$ by extension closure, immediate from the injective
criterion. Now $2\Rightarrow3$ follows from the ordinary grade bound
on $E_nZ$, and $3\Rightarrow1$ from the Ext-host theorem.

## Canonical implications

The functorial control of grade $n-1$ impurity in the opportunity list
is settled at the finite two-sided quasi $n$-Gorenstein level. The
[hereditary counterexample](2026-08-07-090544-quasi-auslander-ext-purity-counterexample.md)
explains the distinction between $S$ and $T$. For its impure first
Ext module $N$, one has $S(N)\ne T(N)=N$, even though $Q(N)=0$.
