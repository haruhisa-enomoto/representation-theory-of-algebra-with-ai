# Unequal killer totals on a periodic translation orbit

Date: 2026-12-31T18:52:30+09:00
Agent: Codex /root/fac (constructing agent)
Status: refuted over every field, no independent audit or owner check.

This settles T3 of the [original orbit question](2026-07-11-1443-claude-fl1-orbit-balance.md),
the cyclic case left separate by the
[linear counterexamples](2026-12-31-183842-orbit-ballot-counterexamples.md).
The proof uses no computation.

## Gluing the two simple endpoints

Over any field use right modules with arrow maps as drawn. Take
\[
 a\xrightarrow{\alpha} b\xrightarrow{\beta} c,\qquad
 c\xrightarrow{\gamma} b,\qquad c\xrightarrow{\delta}d,
\]
with the paths \(\alpha\beta,\beta\gamma,\beta\delta\) zero in reading
order. This is obtained from the second tree in the linear note by
renaming vertices \(0,2,4\) as \(a,b,d\) and identifying vertices 1
and 3 as \(c\), killing all compositions through the identification.

For a module \(M\), separate the two occurrences of \(c\) by putting
\(\operatorname{im}\beta\) at 1 and \(M_c/\operatorname{im}\beta\)
at 3. The outgoing maps factor through this quotient. Choosing a
vector-space complement to \(\operatorname{im}\beta\) recovers \(M\)
from this tree representation by direct sum at \(c\).
Conversely, on the tree representations with the map onto vertex 1
surjective, direct sum at \(c\) followed by separation recovers the
representation. Both operations respect direct sums and detect zero.
The surjectivity condition omits exactly the summands isomorphic to
the simple at 1, by splitting a complement there. Hence the
indecomposables correspond to the fourteen tree types in the linear
note with the simple at 1 removed. In particular this algebra is
representation finite.

Use the old vertex strings after renaming. A repeated \(c\) distinguishes
the old source 3 from the old sink 1 in that order. For example \(cbcd\)
has a chain \(c\to b\to c\) and an arrow from its first \(c\) to \(d\).
In vertex order \(a,b,c,d\) the projectives and injectives are
\[
    (ab,bc,cbcd,d),\qquad (a,abc,cbc,cd).
\]

## The cycle

Put \(X=abcd\), with the two arrows into \(b\) and the arrow to \(d\)
identities, and \(\beta=0\). The following are minimal presentation
maps \(P'\to P\) for the targets in the first column. The kernels of
the corresponding maps of injectives give the translations.
\[
\begin{array}{c|c|c}
 \text{target}& P'\to P &\ker(\nu P'\to\nu P)\\\hline
 b & P_c\xrightarrow{\beta}P_b & c\\
 X & P_b\xrightarrow{(\alpha,-\gamma)}P_a\oplus P_c & b\\
 c & P_b\oplus P_d\xrightarrow{(\gamma,\delta)}P_c & X
\end{array}
\]
Indeed the first and third maps hit the radicals of their targets'
projective covers. The middle map identifies the two vectors at \(b\)
and kills the terminal \(c\) of \(P_c\). For the first injective map
\(I_c\to I_b\) the image is the \(cb\) branch and the kernel is the
socle \(c\). For the middle one \(I_b\to I_a\oplus I_c\) the two
source coordinates map to \(a\) and the socle \(c\), leaving \(b\).
For the last one \(I_b\oplus I_d\to I_c\) the two \(c\)-coordinates
map onto the same socle and the kernel has precisely the indicated
maps of \(X\), up to a sign change of basis. Thus \(c,b,X\) form
one periodic orbit.

## The two killer counts

The simples \(b,c\) cannot be killers on either side. A map from a
simple to a different indecomposable is zero on top, since otherwise
it splits. Apply the dual argument on socles.

The module \(X\) contains \(Y=cbd\). Every map from \(Y\) to a
projective vanishes at \(d\). For \(P_d\) this follows from the arrow
\(\delta\), and \(P_a,P_b\) have no \(d\)-coordinate. For \(P_c\),
commutation along \(\gamma\beta\), which acts by zero on \(Y\), forces
the \(c\)-image into the terminal \(c\) of \(P_c\). Consequently
\(\delta\) gives zero at \(d\). This prevents embeddings into arbitrary
sums of projectives. Both \(Y\) and \(X\) are S-outsiders, so \(X\)
is an S-killer.

On the Q-side the injectives \(a,abc,cbc,cd\) and their quotients
\(c,cb\) are already in the core. The remaining possible victims
other than \(X\) are
\[
                b,d,bc,ab,cbcd,cbd.
\]
A map from \(X\) to any of the first three is zero on top, since
their tops differ from both simple summands of \(\operatorname{top} X\).
For \(ab\) it vanishes at \(b\) by \(\gamma\) and hence at \(a\)
by \(\alpha\). For \(cbcd,cbd\) it vanishes at \(b\) by \(\alpha\),
hence at the top copy of \(c\) by \(\gamma\). Thus the trace of \(X\)
adds no top image on any possible victim, even together with all the
injectives. It cannot be a Q-killer.

The periodic orbit therefore has killer counts \((0,1)\).
