# Acyclic counterexamples to the KMT v2 question in unbounded dominant dimension

Date: 2026-12-31T20:24:42+09:00

Agent: Codex, constructing subagent coxeter
Status: refuted for the first question in arXiv:2501.09447v2, by a
proved/agent counterexample family. No independent audit or owner check.

## Scope

The first open question of Klász–Marczinzik–Thomas,
[arXiv:2501.09447v2](https://arxiv.org/abs/2501.09447v2),
local source,
lines 907–912, asks whether a 2-Gorenstein acyclic quiver algebra of
finite global dimension is Auslander regular if the Coxeter matrix in
an admissible order factors as a permutation times an upper triangular
matrix. We use the paper's right modules, non-increasing grades, Cartan
and Coxeter conventions (lines 220–228, 270–280). The
[earlier scope correction](2026-08-11-155106-kmt-v2-scope-correction.md)
still applies to the cyclic example for v1.

**The answer to v2 is negative over every field.** For each positive
multiple \(m\) of four there is a connected split basic algebra \(A\)
with acyclic quiver, \(3m\) simples, dimension \(6(2m-1)\), global
dimension \(3m-1\), and dominant dimension at least \(m-1\). Its
Coxeter matrix factors as \(PU\) in **every** admissible order, yet
the injective term of index \(3m-3\) in the minimal coresolution of
the regular module has projective dimension \(3m-1\). In particular
\(m=4\) gives a 42-dimensional example with twelve simples. This also
shows that no fixed number of initial Gorenstein conditions suffices.

## The algebra

Let \(k\) be any field. Take the six-dimensional algebra
\[
 B=k(1\xrightarrow{\alpha}2\xrightarrow{\beta}3,\quad
           1\xrightarrow{\gamma}3)/(\alpha\beta)
\]
with paths written left to right. Write \(D=\operatorname{Hom}_k(-,k)\).
Use the diagonal algebra \(B^m\) and the square-zero ideal consisting
of a copy of the ordinary bimodule \(DB\) in each block \((i,i+1)\),
\(1\le i<m\). Thus the underlying space of \(A\) is the direct sum of
the diagonal and first superdiagonal blocks. Multiply by the diagonal
actions and put all products of two superdiagonal entries equal to zero.

Write \(e_{i,x}\) for the idempotent at vertex \(x\) of copy \(i\),
\(e_i=\sum_x e_{i,x}\) and \(P_{i,x}, I_{i,x}, S_{i,x}\) for the
corresponding right projective, injective and simple. Without the layer
index write \(P_x,I_x,S_x\) for the \(B\)-modules. The subspace of
strictly upper triangular entries in the lexicographic vertex order is
a nilpotent ideal with quotient \(k^{3m}\), hence is the radical. In
particular lifting a basis of radical modulo radical square by vertex
pairs gives an acyclic bound quiver presentation. It is connected since
each diagonal copy is connected and successive copies have nonzero
intervening blocks. The projective resolution of a simple progresses
strictly forward in the vertex order at each step. Indeed the radical
of each projective has only later composition factors. This gives
global dimension at most \(3m-1\), and the same argument gives global
dimension at most two for \(B\).

For \(i<m\) there are isomorphisms
\[
                      P_{i,x}\simeq I_{i+1,x}.
\]
In layers \(i,i+1\) these identify
\(e_x B,e_x DB\) with \(D(DB e_x), D(B e_x)\), respectively, by
evaluation. The superdiagonal action is also evaluation under this
identification. The injectives \(I_{1,x}\) are the \(B\)-injectives
\(I_x\) supported on the first layer. The projectives \(P_{m,x}\)
are the \(B\)-projectives \(P_x\) supported on the last layer.

The anti-involution of \(B\) interchanging \(1,3\) and
\(\alpha,\beta\), fixing \(2,\gamma\), induces an anti-involution of
\(A\). Reflect the block positions across the antidiagonal and apply
the anti-involution on \(B\) and precomposition with it on \(DB\).
Composing vector space duality with this identification of \(A^{op}\)
and \(A\) gives a contravariant exact self-equivalence on modules. In
particular
\[
 \operatorname{Ext}_A^q(S_{1,x},A)
 \simeq \operatorname{Ext}_A^q(DA,S_{m,4-x}).
 \tag{1}
\]
On the right, the summands \(I_{i,y}\) of \(DA\) for \(i>1\) make
zero contribution even for \(q=0\), since these are projectives with
tops strictly before layer \(m\).

## Passage between layers

For a bounded complex \(Y\) of right \(B\)-modules let \(Y^{(i)}\)
be its inflation to layer \(i\), and put
\(\nu Y=Y\otimes_B^{\mathbf L}DB\). For \(i<m\) we have a triangle
\[
 (\nu Y)^{(i+1)}
 \longrightarrow Y\otimes_B^{\mathbf L}e_iA
 \longrightarrow Y^{(i)}
 \longrightarrow (\nu Y)^{(i+1)}[1].
\]
Indeed, use a bounded projective resolution of \(Y\) and tensor with
the bimodule sequence for \(e_iA\) whose submodule is the
superdiagonal \(DB\) and whose quotient is the diagonal \(B\).
The middle term is a bounded complex of sums and summands of \(e_iA\).
All its derived morphisms into any shift of \(S_{m,y}\) vanish. At
\(i=m\), the middle term computes \(Y^{(m)}\) and ordinary adjunction
identifies its morphisms to shifts of \(S_{m,y}\) with the corresponding
derived morphisms over \(B\). Iteration gives
\[
 \operatorname{Ext}_A^q(I_{1,x},S_{m,y})
 \simeq
 \operatorname{Hom}_{D^b(B)}
        \bigl(\nu^{m-1}I_x,S_y[q-(m-1)]\bigr).
 \tag{2}
\]
Each iterate \(\nu^r I_x\) has cohomology concentrated in nonpositive
degrees, so (2) vanishes for \(q<m-1\). By (1) the first-layer simples
all have grade at least \(m-1\). All other simples have grade zero
because their injective envelopes are projective.

In the minimal injective coresolution of \(A\), the multiplicity of
\(I_{i,x}\) in term \(q\) is
\(\dim_k\operatorname{Ext}_A^q(S_{i,x},A)\). This follows by applying
\(\operatorname{Hom}_A(S_{i,x},-)\), since the differentials vanish
on socles. Thus the terms of indices \(0,\ldots,m-2\) are projective.
This proves the dominant dimension bound and in particular the
2-Gorenstein hypothesis.

## An injective occurring too soon

Take \(X\) with spaces \(k,0,k\) and \(\gamma=1\). The injective
\(I_3\) has spaces \(k,k,k\) and \(\alpha=0,\ \beta=\gamma=1\).
Their projective resolutions are
\[
\begin{aligned}
 0&\longrightarrow P_3
 \xrightarrow{(\beta,0)^t}P_2\oplus P_3
 \xrightarrow{\left(\begin{smallmatrix}\alpha&\gamma\\0&-\beta\end{smallmatrix}\right)}
 P_1\oplus P_2\longrightarrow I_3\longrightarrow0,\\
 0&\longrightarrow P_3\xrightarrow{\beta}P_2
 \xrightarrow{\alpha}P_1\longrightarrow X\longrightarrow0 .
\end{aligned}
\]
In the first line the cover sends the generators at vertices 1 and 2
to the chosen unit vectors. Its kernel is generated by
\((\alpha,0)\) and \((\gamma,-\beta)\), a direct sum of \(S_2,S_3\).
In the second line the kernel of \(P_1\to X\) is generated by
\(\alpha\). After applying \(\nu\), the map corresponding to
\(\beta:P_3\to P_2\) is the dual of
\(B e_2\to B e_3\), \(e_2\mapsto\beta,\ \alpha\mapsto0\).
Its kernel in \(I_3\) is \(X\). Consequently
\[
             H^{-2}(\nu I_3)=X=H^{-2}(\nu X).
\]
If \(Y\) has cohomology in degrees at least \(a\), then \(\nu Y\)
has cohomology in degrees at least \(a-2\), with bottom term
\(\operatorname{Tor}_2^B(H^aY,DB)\). This follows by truncation and
the global dimension bound for \(B\). Hence for \(r=m-1\) and
\(Z=\nu^r I_3\) we have \(H^j Z=0\) for \(j<-2r\) and
\(H^{-2r}Z=X\).

The truncation triangle with bottom piece \(X[2r]\) gives
\[
 \operatorname{Hom}_{D^b(B)}(Z,S_3[2r+2])
 \simeq \operatorname{Ext}_B^2(X,S_3)=k.
\]
Indeed, the remaining cohomology is in degrees at least \(-2r+1\)
and contributes no morphisms to \(S_3[2r+2]\) or \(S_3[2r+3]\).
The last equality follows from the displayed resolution of \(X\).
Also \(S_1=I_1\) is injective, so
\[
 \operatorname{Hom}_{D^b(B)}(Z,S_1[2r])
 \simeq \operatorname{Hom}_B(X,S_1)=k .
\]
Equation (2) now shows that
\[
 \operatorname{Ext}_A^{3m-1}(I_{1,3},S_{m,3})\ne0,\qquad
 \operatorname{Ext}_A^{3m-3}(I_{1,3},S_{m,1})\ne0 .
\]
The first group proves \(\operatorname{pd} I_{1,3}
=\operatorname{gldim} A=3m-1\). By (1) the second forces \(I_{1,3}\)
to occur in the injective coresolution of \(A\) in degree \(3m-3\).
The Auslander condition therefore fails.

## The Coxeter factorization

In lexicographic order let \(W\) have the dimension vectors of the
right projectives as rows. Thus \(W=\omega_A^t\) and
\(-C_A=W W^{-t}\). Put
\[
 L=\begin{pmatrix}1&1&1\\0&1&1\\0&0&1\end{pmatrix},\qquad
 H=L L^{-t}=\begin{pmatrix}0&0&1\\-1&0&1\\0&-1&1\end{pmatrix}.
\]
The only nonzero blocks of \(W\) are \(L\) on the diagonal and
\(L^t\) on the first superdiagonal. Solving \(M W^t=W\) gives
\[
 M_{i,j}=\delta_{j,i+1}1_3\quad(i<m),\qquad
 M_{m,j}=(-1)^{m-j}H^{m-j+1}.
\]
Indeed the first \(m-1\) block rows of \(W\) coincide with the last
\(m-1\) block rows of \(W^t\). The last row of \(M\) starts from
\(M_{m,m}=H\) and satisfies \(M_{m,j}=-M_{m,j+1}H\).
The characteristic polynomial of \(H\) is \((t-1)(t^2+1)\), so
\(H^4=1_3\). Thus \(M_{m,1}=-1_3\) when \(4\mid m\).

In every admissible order all first-layer columns precede all others.
The rows indexed by the last layer have distinct singleton supports
within the first layer. Each of the remaining rows is supported at
one column, and these singletons exhaust the other columns without
repetition. The leftmost nonzero entries of \(C_A=-M\) therefore
occur in distinct columns. Permuting rows to put those entries on the
diagonal gives an invertible upper triangular matrix. This is the
required factorization.

Finally the three arrows of each diagonal copy survive in the Gabriel
quiver, since paths leaving a layer cannot return to it. The arrow
\(1\to3\) alongside \(1\to2\to3\) rules out a Hasse quiver. These
examples do not address the separate incidence-algebra question.
