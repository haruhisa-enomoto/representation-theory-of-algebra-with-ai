Date: 2026-12-31T21:48:32+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent over every field. No independent audit or owner check.

# Gluing along two monotone maps to a two-element chain

This uses the [filter criterion](2026-12-31-214643-testing-coxeter-pivots-on-filters-of-matched-labels.md).
Write \(E(P,p)\) for the Coxeter condition with row pivots \(p\), and
\(H(P,p)\) for Auslander regularity over the given field with those
pivots. The theorem below preserves and reflects each condition.
It does not require the factors to be lattices.

## Theorem

Take two nontrivial finite bounded posets \(P_i\) with permutations
\(p_i\) satisfying \(p_i(0)=1\) and \(x\nleq p_i(x)\) for \(x\ne0\).
Suppose order-preserving maps \(f_i:P_i\to\{0,1\}\) satisfy
\[
                 f_i(p_i(x))=1-f_i(x).
\]
Then \(f_i(0)=0,\ f_i(1)=1\). Form the induced poset
\[
 P=\{(x_1,x_2):f_1(x_1)=f_2(x_2)\},\qquad
 p(x_1,x_2)=(p_1(x_1),p_2(x_2)).
\]
For each \(J=E,H\) one has
\[
 J(P,p)\quad\Longleftrightarrow\quad
 J(P_1,p_1)\ \text{and}\ J(P_2,p_2).
\]

For a Boolean MacNeille completion one uses the complementary pivots.
In that case the filters of the preceding note become, with their
order reversed,
\[
   \{A\in P:\varnothing\ne A\subseteq X\cap Y\},\qquad X,Y\in P .
\]
Indeed take \(z=\bar Y\); then \(z\in D_X\) means \(X\cap Y\ne\varnothing\)
and \(z\in F_X\) means \(Y\subseteq X\), when this poset has a
maximum. Hence the numerical and homological tests on a
complement-closed family containing all singletons are just Euler
characteristic one and acyclicity, respectively, for these nonempty
intersections. In particular no extra sphere test on diagonal intervals
is necessary.

Starting with Boolean lattices, the theorem gives the converse in
arbitrary order dimension for every iterated construction above, using
any monotone self-dual binary map on the output of the preceding step.
If each map is zero on singletons, then all singletons and their
complements remain present. This includes the simultaneous block
construction of [Claim 5](../CLAIMS.md) by using the common value at
each intermediate step. The map chosen at a later step need not be
the common value, and may use overlapping coordinates of the earlier
construction.

## The two halves of a product

Here is the simplicial argument. Let \(H_i\) be finite posets with
bottom \(o_i\), colored by monotone maps \(c_i\) to the binary chain,
with \(c_i(o_i)=0\). Put \(L_i=H_i\setminus\{o_i\}\) and
\(A_i=\{a\in L_i:c_i(a)=0\}\). Remove the bottom from
\(H_1\times H_2\) to get \(L\), and let \(W\) be its subposet where
the colors agree. The order complex of \(L\) is the union of the
order complexes of the two halves \(U_+,U_-\) defined by \(c_1\ge c_2\)
and \(c_1\le c_2\). Indeed two strict discrepancies in opposite
directions cannot occur in the same chain. The intersection is
\(\Delta W\). We have the homotopy equivalences
\[
   \Delta L\simeq\Delta L_1 * \Delta L_2,\quad
   \Delta U_+\simeq\Delta L_1 * \Delta A_2,\quad
   \Delta U_-\simeq\Delta A_1 * \Delta L_2.
\]
Use the simplicial convention that joining with the complex of an
empty poset leaves the other complex unchanged.

For the first equivalence cover by the subposets with first or second
coordinate different from its bottom. They cover all chains by their
first vertices. Their complexes retract to the two factors
\(\Delta L_i\) by replacing the other coordinate by its bottom,
and the intersection realizes the product of the factors. The two
projection maps have homotopy pushout the join, by its double mapping
cylinder description. This proves the equivalence since the original
inclusions are inclusions of subcomplexes. The empty cases are direct.

For \(U_+\), delete the vertices with both colors one in increasing
order. At such a vertex \((a,b)\) the remaining strict lower set has
second color zero and contracts via
\[
                    (u,v)\le(a,v)\ge(a,o_2).
\]
Thus each deletion is a homotopy equivalence, since the full link
is the join with this contractible lower link. What remains is
\(H_1\times(A_2\cup\{o_2\})\) minus its bottom, giving the second
formula. Interchanging factors gives the third.

Consequently if both \(L_i\) have Euler characteristic one then so
does \(W\), by the join and union formulas. If both are acyclic then
\(W\) is acyclic by Mayer–Vietoris. Conversely, suppose \(L_2\) is
contractible and \(A_2\) has nonzero reduced Euler characteristic
(including the possible value \(-1\) when empty). Then \(\Delta L\)
and \(\Delta U_-\) are contractible. The reduced Euler characteristic
of \(W\) is that of \(U_+\), namely
\(-\widetilde\chi(L_1)\widetilde\chi(A_2)\), writing the poset for
its order complex. Also the reduced homology of \(W\) agrees with that
of \(U_+\) by Mayer–Vietoris. By the join homology formula over the
field, acyclicity of \(W\) implies acyclicity of \(L_1\) when \(L_1\)
is nonempty. If \(L_1\) is empty the numerical formula already
excludes acyclicity.

## Applying this to the matched filters

Fix \(x,z\in P\), with \(x\nleq z\). In each factor take
\[
 H_i=\{p_i(u):u\le x_i,\ p_i(u)\ge z_i\}^{op},\qquad
 c_i(t)=1-f_i(t).
\]
The bottom \(o_i\) is the original top. These are monotone colors
in the reversed order. Now \(W\) is the filter \(R_x(z)\) in the
product, with order reversed, since the matching condition on
\(p_i(u)\) is exactly that on \(u\). If \(x_i\nleq z_i\), the same
description makes \(L_i\) the corresponding reversed factor filter.
This filter has a maximum in the reversed order when \(z_i\in F_{x_i}\),
so either test on the factor guarantees the desired property of
\(L_i\). If both inequalities fail in the sense \(x_i\nleq z_i\)
for both indices, the two-halves argument proves the forward
construction.

If instead \(x_2\le z_2\), then \(L_2\) is empty and \(H_1\) is
entirely of color zero. Indeed
\[
 c_1(p_1(u))=f_1(u)\le f_1(x_1)=f_2(x_2)
 \le f_2(z_2)=f_1(z_1)\le f_1(p_1(u)).
\]
Thus \(W=L_1\). The other case is symmetric. This proves preservation
of each test, allowing also \(z\in F_x\) because then the product
filter already has a cone point.

For reflection of the tests assume first \(E(P,p)\). Choose in
each factor a minimal element \(s_i\) of color \(f_i=1\), and
take \(x=(s_1,s_2)\), \(z=p(x)\). Then \(L_i\) has maximum
\(p_i(s_i)\) in the reversed order. That maximum is the only vertex
of color \(c_i=1\), by minimality of \(s_i\). Thus \(W\) has maximum
\(z\) and
\[
          \Delta(W\setminus\{z\})\simeq \Delta A_1 *\Delta A_2.
\]
The reduced Euler characteristic here is nonzero. Indeed the
strict upper link of \(z\) in \(D_x\) has nonzero reduced Euler
characteristic by the pivot formula. Deleting its vertices outside
\(F_x\) in increasing order preserves that characteristic by the
filter argument. Reversing the result gives exactly \(W\setminus\{z\}\).
Both \(A_i\) for these fixed choices therefore have nonzero reduced
Euler characteristic.

Now test \(x_1\nleq z_1\) in the first factor. If
\(f_1(x_1)\le f_1(z_1)\), take \(x_2\le z_2\) to be bottom or top
according to the required colors. This gives \(W=L_1\) as before.
Otherwise take \(x_2=s_2,\ z_2=p_2(s_2)\), which have the required
colors. Now \(L_2\) is contractible and \(A_2\) has nonzero reduced
Euler characteristic by the previous paragraph. The converse part
of the two-halves argument proves the numerical test for \(L_1\).
If \(H(P,p)\) holds, the same numerical input applies and its
homological version proves acyclicity of \(L_1\). Interchanging the
roles proves both assertions for the other factor, completing the
theorem.
