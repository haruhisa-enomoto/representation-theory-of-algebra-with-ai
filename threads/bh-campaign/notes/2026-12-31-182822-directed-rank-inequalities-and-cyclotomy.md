# Bottom-heaviness and the palindromy test for representation-directed algebras

Date: 2026-12-31T18:28:22+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

This addresses O4 and the rank inequalities in claims 1–2. It is a
consequence of the directed sorting theorem and published Bruhat
interval results. It uses no local assembly of rank differences.

## Theorem

Let \(A\) be representation-directed and finite-dimensional over an
algebraically closed field. Write \(n=|\operatorname{ind} A|\),
\(R_A(q)=\sum_{i=0}^n a_i q^i\), where each quotient-closed additive
subcategory contributes according to its number of indecomposable types.
For the Coxeter group \(W\) and element \(w=w_A\) of the directed
sorting theorem the following hold.

1. \(a_i\ge a_j\) for \(0\le i<j\le n\) with \(i+j\ge n\).
   This proves bottom-heaviness in every rank and gives a weakly
   decreasing sequence starting at \(\lfloor n/2\rfloor\).
2. Palindromy is equivalent to \(P_{e,w}(q)=1\), where \(P_{e,w}\)
   denotes the Kazhdan–Lusztig polynomial. If palindromy fails and the
   first nonconstant term is \(\beta_d q^d\), then the first strict
   bottom-heavy difference occurs at \(d\) and \(a_d-a_{n-d}=\beta_d\).
   Every palindromic profile in this class is unimodal.
3. If in addition \(W\) is finite, palindromy is equivalent to
   \(R_A(q)\) being a product of cyclotomic polynomials.

The same conclusions hold when \(A\) is representation-finite over \(k\)
with \(\operatorname{End}_A(X)/\operatorname{rad}\operatorname{End}_A(X)=k\)
as \(k\)-algebras for every indecomposable \(X\), and is directed. In that
case use the word after scalar extension to an algebraic closure.
[op-invariance:36](../../op-invariance/notes/2026-11-12-020510-split-scalar-extension-and-covering-power-counterexample.md)
preserves finite type and the two ranked lattices. Directedness persists
because Hom spaces extend by scalars, the indecomposable labels remain
distinct, and the original endomorphism rings of indecomposables equal
\(k\) by directedness.

## Proof of the inequalities and the test

Use a basic representative, which preserves the rank data. The input is
[op-invariance:14](../../op-invariance/representation-directed-graded-op-categorical-proof.tex),
lines 184–214 and 2193–2229. Its Coxeter graph is a finite simple graph,
so its Coxeter orders on distinct generators are 2 and 3. In particular
the group is crystallographic, whether finite or infinite. The word is
reduced of length \(n\). If \(f_i\) counts elements of length \(i\)
in the Bruhat interval \([e,w]\), the theorem gives \(a_i=f_{n-i}\).
The reversal is essential because Coxeter length counts missing modules.

Björner and Ekedahl, [On the shape of Bruhat intervals](https://arxiv.org/abs/math/0508022v1),
`Bruhat.tex` lines 77–108, Theorem A with \(J=\varnothing\), gives
\(f_s\le f_t\) for \(0\le s<t\le n-s\). Substitute \(s=n-j\)
and \(t=n-i\). This proves (1) and, by reflection in the palindromic
case, the asserted unimodality. Their Theorem C, lines 134–169, says
that equality of the first and last \(k+1\) levels in opposite orders
is equivalent to vanishing of the positive-degree Kazhdan–Lusztig
coefficients through \(k\), for \(0\le k\le\lfloor(n-1)/2\rfloor\).
If equality holds through \(k\) and \(k<\lfloor(n-1)/2\rfloor\),
the next difference \(f_{n-k-1}-f_{k+1}\) equals the coefficient
at \(k+1\). This proves (2), with the empty word immediate.

## Cyclotomy in finite Coxeter type

Suppose \(W\) finite, so it is a finite simply-laced Weyl group.
For \(u\in W\) write \(B_u(q)=\sum_{v\le u}q^{\ell(v)}\).
If \(R_A\) is palindromic then \(R_A=B_w\). We show by induction on
length that a palindromic \(B_u\) is a product of Poincaré polynomials
of full finite parabolic quotients.

Use Richmond and Slofstra,
[Billey–Postnikov decompositions and the fibre bundle structure of Schubert varieties](https://arxiv.org/abs/1408.0084v2),
`bpgeom.tex` lines 247–249, 374–397, 418–429, 541–547, 575–616 and
800–806 (`D:BP`, `T:bp2`, `T:ratgrass`, `L:ratsmooth`).
One may restrict to the standard parabolic on the support by the subword
property. The length-zero and support-size-one cases are immediate.
Otherwise palindromy is rational smoothness, so the Grassmannian
Billey–Postnikov decomposition supplies \(u=vt\) with
\[
 B_u(q)=B_v^K(q)B_t(q),\qquad
 B_v^K(q)=\sum_{z\le v,\ z\in W^K}q^{\ell(z)}
\]
for a maximal proper parabolic label set \(K\) in that support.
Both factors are palindromic by `L:ratsmooth`. The factor \(t\) belongs
to \(W_K\) and has smaller length. Restricting \(v\) to its own support
\(I\) leaves the first sum unchanged and gives the Grassmannian quotient
of \(W_I\) by \(W_{I\cap K}\). This support is connected, since a
nontrivial component contained in \(K\) would contribute a right descent
in \(K\). In simply-laced finite type the exceptional list in
`T:ratgrass` is empty, so \(v\) is the maximum in this smaller quotient.
Thus
\[
 B_v^K(q)=
 \frac{\sum_{x\in W_I}q^{\ell(x)}}{\sum_{x\in W_{I\cap K}}q^{\ell(x)}}
\]
by unique length-additive parabolic decomposition, proving the induction.

The Poincaré polynomial of each finite Coxeter group is a product of
\(q\)-integers indexed by its degrees, as recalled for example by Gaetz
and Gao, [Billey–Postnikov posets, rationally smooth Schubert varieties,
and Poincaré duality](https://arxiv.org/abs/2512.08168v2), `main.tex`
lines 144–149. Therefore all roots of each polynomial quotient above
are roots of unity, proving cyclotomy. Conversely a product of cyclotomic
polynomials with positive value at 1 excludes the factor \(q-1\) and
is palindromic. This proves (3).

The extra finite-group hypothesis in (3) is deliberate. A finite Coxeter
graph in the sorting theorem need not by itself give a finite group.
Likewise the Bruhat comparison yields rank inequalities here. Bruhat
chains alone need not be chains of comparable sorted supports.
