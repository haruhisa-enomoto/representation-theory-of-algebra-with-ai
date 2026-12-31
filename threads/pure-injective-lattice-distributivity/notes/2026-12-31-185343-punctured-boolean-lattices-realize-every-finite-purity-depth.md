Date: 2026-12-31T18:53:43+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent refutation of Conjecture B. No independent audit or owner check.

# Punctured Boolean lattices have every positive finite purity depth

## Statement

For $r\ge2$ and $n\ge2r$, choose a set $X$ of size $r$ in $[n]$.
Let $P$ be the Boolean lattice on $[n]$ with just $X$ deleted, with
the induced partial order. Write $A=KP$ over any field, with right
modules. Let $I^a$ be the terms in the minimal injective coresolution
of $A_A$.

Then every nonzero submodule of $I^a$ has grade $a$ for $0\le a<r$,
but $I^r$ contains a nonzero submodule of grade greater than $r$.
Thus the purity depth is exactly $r-1$. In particular $r=3,n=6$
gives a 63-element bounded poset of depth two. Together with the
depth-zero lattices and the pure ones in [claim 3](../CLAIMS.md),
the possible depths for bounded posets are all nonnegative integers
and infinity.

## The low injective terms

Write $P_B$ and $I_B$ for the indecomposable right projective and
injective labelled by a subset $B$ in the poset. They are thin modules
on the principal up-set and down-set, respectively. For any
$U\subseteq[n]$, even a missing vertex, let $D_U$ be the thin module
on all vertices disjoint from $U$. Thus $D_U=I_{U^c}$ when $U^c$
is present.

For a vertex $B$, use the complex with terms

$$
C^a(B)=\bigoplus_{\substack{U\subseteq B\\ |U|=a}} D_U
$$

and the signed restrictions adding one element to $U$, with the usual
simplex signs for a fixed total order. The initial term is
$C^0(B)=I_{[n]}$ and the augmentation is $P_B\hookrightarrow C^0(B)$.
This complex is exact. At a vertex $Z$, the summands that are nonzero
correspond to subsets of $B\setminus Z$. If the difference is nonempty
we obtain the augmented simplex cochain complex. Otherwise $P_B$
accounts for the lone surviving term.

For $a<r$, every $U^c$ in this formula is present since $|U|<r\le n-r$.
These injective terms are minimal. Each summand's socle at $U^c$
is killed by the next differential since all the next subsets strictly
contain $U$ along the arrows of the complex. Thus the cycles contain
the entire socle of every such term. In particular $I^a$ is a sum of
the $I_{U^c}$ with $|U|=a$ for $a<r$, and every proper initial
segment used here is a minimal injective coresolution segment.

Let $0\ne L\subseteq I^a$, $a<r$. Its support consists of subsets of
sizes at most $n-a$. Hence $\operatorname{Hom}(L,I^b)=0$ for $b<a$,
using $\operatorname{Hom}(L,I_Z)=D(L e_Z)$ with $D$ the field dual.
Choose a nonzero projection $L\to I_{U^c}$ onto a summand. Since
$|U|=a<r$, $U$ itself is a vertex. Taking $B=U$ above gives a full
injective coresolution of $P_U$ ending at $I_{U^c}$ in degree $a$.
The chosen projection gives a nonzero class in
$\operatorname{Ext}^a_A(L,P_U)$ as there are no incoming maps.
This proves purity of the whole term, including mixed submodules.

## A higher-grade summand

Set $Y=X^c$, which is present even if $|Y|=|X|$. In $C^r([n])$
the summand $D_X$ equals $I_Y$, and its socle is killed by the next
differential. The cycles at this stage are the cosyzygy after the
preceding minimal injective terms. Their socle contains the simple
at $Y$, so $I_Y$ is a summand of $I^r$. This reasoning also covers
$n=2r$, when another summand in $C^r([n])$ need not be injective.

Dually, write $F_U$ for the thin module on all vertices containing
$U$, so $F_U=P_U$ at a present vertex. The exact sequence

$$
0\to F_X\to\bigoplus_{\substack{U\subset X\\ |U|=r-1}}P_U\to\cdots
\to\bigoplus_{i\in X}P_{\{i\}}\to P_\varnothing\to I_Y\to0
$$

uses the signed inclusions deleting one element. At $Z$ it is the
simplex chain calculation on $Z\cap X$. The last kernel $F_X$
at the left need not be projective.

For a vertex $B$, the space $\operatorname{Hom}(F_X,P_B)$ is
one-dimensional if $B\subseteq X$ and zero otherwise. In fact any
map is determined by its scalar at the top, and a nonzero scalar
requires $B$ to be contained in every proper superset of $X$. Their
intersection is $X$, since $n-r\ge2$. Conversely such a containment
gives the inclusion. This is the same formula as
$\operatorname{Hom}(P_U,P_B)$ for a present $U$, with $B\subseteq U$.
All nonzero induced face maps are identities up to the signs.

Consequently the displayed terms after applying
$\operatorname{Hom}(-,P_B)$ give either the zero complex if
$B\not\subseteq X$, or the augmented simplex cochain complex on
$X\setminus B$, up to shift and choice of signs. This difference is
nonempty since $B=X$ is unavailable. The sign convention is immaterial:
one can take the order with $B$ first by a signed change of basis.
Thus all these cohomology groups vanish. They compute Ext through
degree $r$, including degree $r$ itself by dimension shifting, where
the answer is the cokernel of the map to $\operatorname{Hom}(F_X,P_B)$.
It follows that $\operatorname{grade}I_Y>r$. This proves the claim.

## Canonical implications

Conjecture B is false for bounded posets, with unbounded finite purity
depth over every field. The lattice trichotomy of claim 3 remains true.
This example fails purity and does not decide Conjecture A.
