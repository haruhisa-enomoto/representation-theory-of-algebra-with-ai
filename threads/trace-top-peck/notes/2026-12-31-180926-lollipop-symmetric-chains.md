# Symmetric chains for every lollipop algebra

Date: 2026-12-31T18:09:26+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

This settles P1 (claim 16). The interval parametrization, polynomial and
mutual-dependency pattern were conjectured from the GF(2) calculations in
`results/lollipop_supersolvable_family.md` and the 2026-06-09 Codex note
`archive/2026-07-11-structural-reset/agents/codex/2026-06-09-0820-lollipop-nonsupersolvable-peck.md`.
The proof below is uniform and field-independent.

## Modules and generation

Let \(k\) be any field, \(r\ge2\), and use finite-dimensional right modules for
the algebra of \(1\xrightarrow{a}2\) with loop \(x\) at 2 and relations
\(ax=x^r=0\) in travel order. Put \(J_i=k[x]/(x^i)\).
Write \(U_i=(0,J_i)\) and \(W_i=(k,J_i)\), where \(a(1)=x^{i-1}\)
in the latter, for \(1\le i\le r\). Write \(W_0=(k,0)\).

These are precisely the \(2r+1\) indecomposables. They are distinguished by
dimension vector and each has simple socle. For completeness, split off the
kernel of \(a\) as copies of \(W_0\), then write the second space as
\(V=\bigoplus_i J_i^{m_i}\) by nilpotent Jordan form. The image of \(a\) is a
subspace of \(F_1=\ker x\). The automorphisms of \(V\) induce the entire
stabilizer of the flag \(F_i=\ker x\cap x^{i-1}V\) on \(F_1\). Indeed, a block
\(J_i\to J_j\) can induce any scalar between socles if \(i\le j\), by sending
1 to a multiple of \(x^{j-i}\), and induces zero if \(i>j\). A lift invertible
on the socle has zero kernel. A flag-adapted basis containing a basis of the
image exists by successively extending bases of its intersections with the
flag, starting at the smallest flag space. Thus one can arrange that the image
is spanned by individual block socles, giving exactly the asserted summands.

Generation by a collection means being a quotient of a finite sum with
repetitions. It suffices that maps from the collection span the target top,
by Nakayama's lemma. The following tests are for a target absent from the
collection.

* \(U_j\) needs one \(U_i\) with \(i>j\) or \(W_i\) with \(i>j\).
  A surjection \(J_i\to J_j\) requires \(i\ge j\), and a map from \(W_i\)
  must also kill the socle of \(J_i\).
* \(W_0\) needs some \(W_i\) with \(i>0\). No collection omitting \(W_1\)
  generates \(W_1\).
* \(W_j\), \(j\ge2\), needs both a \(W_h\) with \(1\le h<j\) and either a
  \(U_i\) with \(i\ge j\) or a \(W_i\) with \(i>j\).
  Indeed the first vertex is hit precisely by maps from positive \(W_h\)
  inducing a nonzero socle map \(J_h\to J_j\), requiring \(h\le j\).
  This also explains the \(W_1\) clause. The other top summand requires a
  surjection onto \(J_j\), which for an absent target gives exactly the
  second condition. Both maps exist by the same block formulas.

## Closed sets and symmetric chains

For \(0\le i\le r\) put
\[
 A_i=\{U_1,\ldots,U_i\},\qquad B_i=A_i\cup\{W_0\}.
\]
For \(1\le s\le t\le r\) put
\[
 C_{s,t}=B_{t-1}\cup\{W_s,\ldots,W_t\},\qquad
 D_{s,t}=B_t\cup\{W_s,\ldots,W_t\}.
\]
These exhaust the closed sets without repetition. The \(U\)'s form an initial
segment. If there are positive \(W\)'s with least and greatest indices \(s,t\),
they force \(W_0\), all \(U_i\) for \(i<t\), and every intermediate \(W_j\)
using \(W_s,W_t\). A \(U_i\) with \(i>t\) would force \(W_{t+1}\) together
with \(W_s\). Conversely each displayed set passes the tests above.

For each \(1\le s\le r\) take the chain
\[
 A_{s-1}\subset B_{s-1}\subset
 C_{s,s}\subset D_{s,s}\subset
 \cdots\subset C_{s,r}\subset D_{s,r},
\]
using each pair \(C_{s,t},D_{s,t}\) exactly once for \(s\le t\le r\).
Take also \(A_r\subset B_r\). These chains partition the lattice. Each step
adds one point and the ranks of the endpoints sum to \(2r+1\). There is
exactly one chain beginning at every rank \(0,\ldots,r\). Thus the ranks
are symmetric and unimodal with sizes \(1,2,\ldots,r+1,r+1,\ldots,2,1\),
in particular log-concave. The polynomial is
\([r+1]_q[r+2]_q\) with \([m]_q=1+\cdots+q^{m-1}\), and the lattice
has \((r+1)(r+2)\) elements.

For \(1\le p\le 2r+2\), a family with no chain of size \(p+1\) occupies at
most \(\min(p,\ell)\) elements of each chain of size \(\ell\). A union of
the \(p\) central ranks (either choice at a tie) attains every bound
simultaneously. This proves strong Sperner and hence Peckness.

## Matching and dependencies

Normalized matching requires that each subset of a rank have an upper
shadow occupying at least the same fraction of the next rank. For \(r\ge3\),
\(C_{1,1}\) has only one upper neighbor \(D_{1,1}\), while ranks 2 and 3
have sizes 3 and 4. For \(r=2\) the ranks of sizes 2, 3, 3, 2 are
\[
 (A_1,B_0),\quad (A_2,B_1,C_{1,1}),\quad
 (B_2,C_{2,2},D_{1,1}),\quad (D_{2,2},C_{1,2}).
\]
The central pair has a perfect matching in the displayed order. Each
element on the size-two side of either outer pair meets two neighbors,
together covering the size-three side. This verifies normalized matching
in both directions there, and the singleton end ranks are immediate.

By the dependency criterion of claim 1, edges run from members of inclusion-
minimal generating teams to their absent target. For \(2\le h<j\le r\)
the teams \(\{W_h,U_j\}\) for \(W_j\) and \(\{W_1,W_j\}\) for \(W_h\)
are minimal. Thus \(W_2,\ldots,W_r\) form a complete mutual-dependency
graph. There are no other mutual pairs. Edges among the \(U\)'s decrease
index, \(W_0\) is a sink and \(W_1\) a source, while \(U_i\to W_j\) for
\(j\ge2\) requires \(i\ge j\) and the reverse requires \(j>i\).
For \(r=2\), \(U_2,W_1,W_2,U_1,W_0\) is a topological order.
Consequently the lattice is supersolvable exactly at \(r=2\).
