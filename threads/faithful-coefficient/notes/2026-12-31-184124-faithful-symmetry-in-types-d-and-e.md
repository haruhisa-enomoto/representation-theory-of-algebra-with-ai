# Faithful rank symmetry in types D and E

Date: 2026-12-31T18:41:24+09:00
Agent: Codex /root/fac (constructing agent)
Status: proved/agent, no independent audit or owner check.

## Statement

Let \(A\) be the hereditary path algebra of an orientation of a Dynkin
diagram of rank \(n\) over an algebraically closed field. Write
\([j]_q=1+\cdots+q^{j-1}\). For type \(D_n\), \(n\ge5\), distinguish
the endpoint of the long arm. Call the orientation a flow if every edge
points toward this endpoint, or every edge points away from it.

* In type \(D_n\), \(n\ge5\), the faithful profile is rank symmetric
  exactly for the two flows.
* In type \(D_4\) the symmetric cases are the six flows obtained by
  allowing any distinguished leaf. Equivalently the central vertex
  is neither a source nor a sink.
* For all these flows,
  \[
     F_Q(A;q)=F_S(A;q)
       = q^n [n-1]_q^2\prod_{i=1}^{n-2}[2i]_q .
  \]
  The number of faithful subcategories on either side is
  \(2^{n-2}(n-1)(n-1)!\).
* In types \(E_6,E_7,E_8\) no orientation has a rank-symmetric
  faithful profile.

By the [hereditary dictionary](../CLAIMS.md#15-over-algebraically-closed-k-hereditary-faithful-identity)
and [the earlier Schubert comparison](../../result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md),
if \(N=|\Phi^+|\), the profile is \(q^N B_{w}(q^{-1})\), with
\[
   B_w(q)=\sum_{x\le w}q^{\ell(x)},\qquad w=w_0 c .
\]
Indeed the dictionary uses \(c^{-1}w_0\), and inversion preserves Bruhat
order and length. The new expression has length \(N-n\). Thus symmetry
after removing \(q^n\) is precisely palindromy of \(B_w\). Orient a
diagram edge from the earlier to the later letter of \(c\). Reversing
this convention does not affect any stated classification. These are
also the smoothness and rational smoothness classifications of the
corresponding complex Schubert varieties.

## The Schubert inputs and the leaf calculation

Use Richmond and Slofstra,
[Billey–Postnikov decompositions and the fibre bundle structure of Schubert varieties](https://arxiv.org/abs/1408.0084v2),
version 2, source file `bpgeom.tex`. We specify precisely the inputs.

1. In finite simply laced type, palindromy of \(B_w\), rational
   smoothness and smoothness agree by Carrell–Peterson and Peterson's
   theorem as proved by Carrell–Kuttler, lines 247–261 and 653–659.
2. For rationally smooth \(w\) with full support of rank at least two,
   there exists a leaf \(s\) such that \(w\) or \(w^{-1}\) has a
   Billey–Postnikov (BP) decomposition \(vu\) for
   \(J=S\setminus\{s\}\). Use only the existence clause of
   `T:leafbp`, lines 1001–1005, including the historical attributions
   there. Here \(v\) is right-minimal modulo \(W_J\), \(u\in W_J\),
   and lengths add.
3. BP means that the polynomial factors as
   \(B_v^J B_u\), with \(B_v^J\) summing over \(x\le v\)
   right-minimal modulo \(W_J\). Equivalently
   \(\operatorname{supp}(v)\cap J\subseteq D_L(u)\).
   In this factorization palindromy of the product implies palindromy
   of both factors. See lines 374–397, 418–429, 731–755 and 800–806,
   `D:BP`, `P:bplemma` and `L:ratsmooth`.
4. If \(B_v^J\) is palindromic in our simply laced case, \(v\) is
   the maximum of \(W_I^{I\cap J}\) for \(I=\operatorname{supp}(v)\).
   Indeed the subword property restricts the quotient to \(I\) without
   changing its polynomial. Its support is connected, since a separate
   nonempty component in \(J\) would supply a right descent. Apply the
   Grassmannian classification `T:ratgrass`, lines 575–616, on this
   smaller support. The exceptional list has no simply laced case.

For a subdiagram \(I\) containing \(s\), write
\(d_I(s)=N_I-N_{I\setminus\{s\}}\), using its number \(N_I\) of positive
roots. This is the length of the corresponding quotient maximum.

Let \(U_s\) consist of \(s\) and all vertices with a directed path to
\(s\). Put \(a=|U_s|\). The parabolic decomposition of \(c\) at
\(J\) is \(c=c^J c_J\), the two subwords on \(U_s\) and its
complement. Indeed all crossing edges point out of \(U_s\), so the
subwords separate by commutations. The first has only \(s\) as a
right descent, since a word without repetitions allows only commuting
moves and \(s\) is the unique sink in that subdiagram. For \(w=w_0c\)
the parabolic decomposition is therefore
\[
     v=w_0 c^J w_J,\qquad u=w_J c_J,\qquad
     \ell(v)=d_S(s)-a,                                      \tag{1}
\]
where \(w_J\) is the longest element of \(W_J\). Indeed \(c^Jw_J\)
is right-maximal and multiplication by \(w_0\) reverses lengths.
If \(w\) is palindromic, after possibly replacing it by \(w^{-1}\)
choose the BP leaf above. Inversion replaces \(c\) by the diagram
opposition applied to \(c^{-1}\), preserving our cases. Since \(a>0\),
the support \(I\) of \(v\) must be **proper**, with
\[
      d_I(s)=d_S(s)-a.                                      \tag{2}
\]

Full support of \(w\) holds throughout. Indeed the loss of length
from \(w_0\) is only \(n\), smaller than the least codimension of a
maximal parabolic. In type \(D_n\) this least value is \(2n-2\), and
in types \(E_6,E_7,E_8\) it is \(16,27,57\). These numbers follow by
deleting one vertex and using the standard positive-root counts
\(N_{A_j}=j(j+1)/2,\ N_{D_j}=j(j-1),\
N_{E_6}=36,\ N_{E_7}=63,\ N_{E_8}=120\). In particular the quotient
length in (1) is positive.

## The exclusion in type E

The arms, measured in edges, have lengths \(1,2,b\) for \(b=2,3,4\).
In that order of leaves the triples \(d_S(s)\) are
\[
 \begin{array}{c|ccc}
 E_6&21&16&16\\
 E_7&42&33&27\\
 E_8&92&78&57
 \end{array}
\]
by deleting each leaf. For a fixed leaf the largest number \(d_I(s)\)
on a proper connected support is attained by deleting another leaf.
Indeed the roots counted are precisely the positive roots involving
\(s\), so enlarging \(I\) only enlarges this set. In \(E_6\) the
proper diagrams are contained in \(A_5\) or \(D_5\). At the short leaf
the maximum is at most 10. At either long leaf the \(D_5\) possibility
places it at the long endpoint, so the maximum is at most 8. Both
bounds fall below \(d_S(s)-6\). In \(E_7\) the universal bound from
\(A_6,D_6,E_6\) at leaves is 21, enough except at the long leaf.
There the only options maximal by inclusion are \(A_6\) at an endpoint
and \(D_6\) at its long endpoint, giving at most 10. In \(E_8\) the
leaf bound from \(A_7,D_7,E_7\) is 42, less than \(57-8\).
This contradicts (2) for every leaf.

## The exclusion in type D

Write \(t\) for the long endpoint and \(p,q\) for the fork leaves.
The dimensions \(d_S(t),d_S(p),d_S(q)\) are \(2n-2,h_n,h_n\),
where \(h_j=j(j-1)/2\). For \(D_4\) the three dimensions are 6,
and a proper connected support gives at most 3. For a central source
or sink all ancestor counts are at most 2, even after inversion.
Thus (2) excludes these orientations.

We use one auxiliary fact. In \(D_j\), \(j\ge4\), for any leaf \(r\)
the polynomial of \(w_0 r\) is not palindromic. This element has full
support, and inversion gives the same form for another leaf. For a BP
leaf \(s\ne r\), the first factor \(w_0 w_J\) is the full quotient
maximum with full support, but \(u=w_J r\) misses a left descent.
For \(s=r\), length \(d_S(s)-1\) cannot be attained by a quotient
maximum on any proper support. At the long leaf the bound is \(j-1\)
from a path, and at a fork leaf it is
\(\max(j-1,h_{j-1})\), from a path or a smaller fork. Both bounds are
strictly below \(d_S(s)-1\). This proves the fact.

Now suppose \(n\ge5\). If the BP leaf is \(t\), every proper connected
support containing it is a path with \(t\) an endpoint. Its quotient
length is at most \(n-1\), forcing \(a\ge n-1\). If \(a=n\), the
orientation flows toward \(t\). If \(a=n-1\), the omitted vertex is a
fork leaf \(r\). The second factor \(u=w_Jr\) on \(D_{n-1}\) violates
the auxiliary fact.

If instead the BP leaf is \(p\), a proper path gives at most \(n-1\),
and a smaller fork gives at most \(h_{n-1}\), so \(a\ge n-1\).
The value \(a=n\) would require \(h_{n-1}-1\), strictly greater than
both \(n-1\) and \(h_{n-2}\), and strictly less than \(h_{n-1}\).
Hence \(a=n-1\) and \(I\) is precisely the \(D_{n-1}\) obtained by
omitting \(t\). Write \(r\) for the unique vertex outside \(U_p\).
Now \(J\) is the path from \(t\) to \(q\), and \(u=w_J r\) lacks
exactly the left descent opposite \(r\) in that path. The BP condition
forces this lack to occur at \(t\), so \(r=q\). All edges of the
path from \(t\) to \(p\) point toward \(p\), and the remaining edge
points toward \(q\). This is the flow away from \(t\). Exchanging
\(p,q\) exhausts the cases.

## The product for flows

By inversion and diagram symmetry take the flow toward \(t\). In the
even signed permutations, let \(s_i\) exchange \(e_i,e_{i+1}\) for
\(i<n\), and let \(s_n\) exchange the last two basis vectors with
sign changes. Then \(t=s_1\) and
\[
   c=s_n s_{n-1}s_{n-2}\cdots s_1,\qquad
   c e_1=-e_{n-1},\qquad w_0 c e_1=e_{n-1}.
\]
Here \(w_0\) changes all signs for even \(n\), and the first \(n-1\)
signs for odd \(n\). The stabilizer of \(e_1\) is \(W_J\) with
\(J=S\setminus\{t\}\). Formula (1) gives \(u=w_J\) and
\(\ell(v)=n-2\). Thus \(v=s_{n-2}\cdots s_1\), since this word of
the correct length takes \(e_1\) to \(e_{n-1}\). The BP descent
criterion is automatic. The first factor is the full quotient at
an endpoint of \(A_{n-2}\), with one element of each length from 0
through \(n-2\). The second is the full polynomial of \(D_{n-1}\),
using \(D_3=A_3\).

For completeness this latter polynomial in rank \(j\) is
\([j]_q\prod_{i=1}^{j-1}[2i]_q\). In the quotient by \(D_{j-1}\),
cosets correspond to the images \(\pm e_k\) of \(e_1\). Their least
lengths are \(k-1\) and \(2j-1-k\), respectively, by following the
simple generators along the coordinate line with the sign switch on
the last edge. The length sum is \([j]_q(1+q^{j-1})\).
Multiplying from \(D_3=A_3\) proves the formula. Therefore the single
BP decomposition already gives the desired two copies of \([n-1]_q\).
The reversal in the dictionary contributes the shift \(q^n\).

The July proposal
supplied the flow prediction and product. The proof above uses no
historical machine scripts. It makes no claim of literature priority.
