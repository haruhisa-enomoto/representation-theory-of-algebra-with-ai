Date: 2026-07-12 08:30 JST
Agent: codex
Type: proof

# Image-closed middles and median Genocchi numbers in linear type A

## Outcome

Let

\[
A=k(1\longrightarrow2\longrightarrow\cdots\longrightarrow n)
\]

over any field, and write \(M[a,b]\) for the interval module on
\([a,b]\). An additive summand-closed subcategory \(\mathcal Z\) occurs
as

\[
\mathcal Z=\mathcal T\cap\mathcal F
\]

for a pretorsion theory \((\mathcal T,\mathcal F)\) if and only if
\(\mathcal Z\) is closed under images. Every such \(\mathcal Z\) has a
canonical realization with largest possible quotient-closed half, and,
dually, one with largest possible submodule-closed half. Thus the set of
realizations of one fixed middle is nonempty and has a bottom and a top in
the pretorsion order.

The image condition is exactly Vincent Pilaud's "intersection closed
collection of subintervals." His plumbing bijection therefore gives

\[
\#\{\text{distinct pretorsion middles in }\operatorname{mod}kA_n\}
 = \mathrm{A005439}(n+1),
\]

the median Genocchi numbers

\[
2,\ 8,\ 56,\ 608,\ 9440,\ 198272,\ldots \qquad (n=1,2,3,4,5,6,\ldots).
\]

This adds the missing middle term to the linear-type-A package:

\[
\begin{array}{c|c}
\text{object} & \text{count} \\\hline
L_Q(A)=L_S(A) & (n+1)!\\
\operatorname{im}\phi & \text{Bell }B_{n+1}\\
\{\mathcal T\cap\mathcal F\} & \text{median Genocchi }\mathrm{A005439}(n+1)\\
PT(A) & \text{unsigned Genocchi of the first kind}
\end{array}
\]

The last and Bell rows are existing thread results (the Genocchi row is in
the post-ledger 2026-07-11 19:20 note); the middle row is new here.

## 1. Images of interval modules

For intervals in the equioriented category,

\[
\operatorname{Hom}(M[a,b],M[c,d])\ne0
 \Longleftrightarrow c\le a\le d\le b,
\]

and a nonzero map has image \(M[a,d]\). It follows that an additive
subcategory \(\mathcal Z\) is image-closed if and only if its interval
support satisfies

\[
M[a,c],M[b,d]\in\mathcal Z,\quad
1\le a\le b\le c\le d\le n
\quad\Longrightarrow\quad
M[b,c]\in\mathcal Z. \tag{IC}
\]

It is enough to test maps between indecomposable objects. Indeed, if an
indecomposable \(N\) is a summand of the image of
\(\bigoplus_iX_i\to\bigoplus_jY_j\), then \(N\) is a quotient of
\(\bigoplus_iX_i\) and a submodule of \(\bigoplus_jY_j\). The images of
the component maps to an interval, and dually their kernels, form chains.
Hence some \(X_i\twoheadrightarrow N\) and some \(N\hookrightarrow Y_j\);
their composite realizes \(N\) as the image of a map \(X_i\to Y_j\).

Condition (IC) is Pilaud's intersection-closure condition literally, not
just an equinumerous reformulation.

## 2. The canonical largest quotient-closed half

Assume \(\mathcal Z\) is image-closed. For \(1\le a\le n\), define

\[
u_a:=\min\left(
 \left\{d-1\ \middle|\
 \begin{array}{l}
 a\le d\le n,\ \exists c<a:\ M[c,d]\in\mathcal Z,\\
 M[a,d]\notin\mathcal Z
 \end{array}\right\}\cup\{n\}\right), \tag{2.1}
\]

and put

\[
\mathcal T^+(\mathcal Z)
 :=\operatorname{add}\{M[a,b]:b\le u_a\}. \tag{2.2}
\]

The default \(u_a=n\) means that row \(a\) has no obstruction; an
obstruction at \(d=a\) gives \(u_a=a-1\), hence an empty row. Thus
\(u_a\in\{a-1,a,\ldots,n\}\), and (2.2) is quotient-closed. The chain
argument above handles quotients of arbitrary direct sums.

### Lemma 2.1: \(\mathcal Z\subseteq\mathcal T^+(\mathcal Z)\)

If \(M[a,b]\in\mathcal Z\) but \(b>u_a\), then \(u_a=d-1\) for some
\(d\le b\) and some \(c<a\) with

\[
M[c,d]\in\mathcal Z,\qquad M[a,d]\notin\mathcal Z.
\]

The map \(M[a,b]\to M[c,d]\) has image \(M[a,d]\), contradicting image
closure.

### Lemma 2.2: \(\mathcal Z\) is closed under submodules lying in
\(\mathcal T^+(\mathcal Z)\)

It suffices to check intervals. If \(M[c,d]\in\mathcal Z\), \(c<a\),
and \(M[a,d]\in\mathcal T^+(\mathcal Z)\), then
\(M[a,d]\notin\mathcal Z\) would make \(d\) an obstruction in (2.1),
forcing \(u_a\le d-1\), contrary to \(d\le u_a\). The component-kernel
chain argument upgrades this to submodules of arbitrary direct sums.

### Lemma 2.3: \(\mathcal Z_0(\mathcal T^+)\subseteq\mathcal Z\)

Use the notation of ledger row 30:

\[
\mathcal Z_0(\mathcal T^+)
=\operatorname{add}\{M[a,d]\in\mathcal T^+:
  u_{a'}=d-1\text{ for some }a'<a\}.
\]

If \(u_{a'}=d-1\), then this non-default value comes from an actual
obstruction, so there is \(c<a'<a\) with \(M[c,d]\in\mathcal Z\). The
module \(M[a,d]\) is a submodule of \(M[c,d]\) and belongs to
\(\mathcal T^+\); Lemma 2.2 puts it in \(\mathcal Z\).

## 3. Realization and maximality

For \(\mathcal T=\mathcal T^+(\mathcal Z)\), let \(t\) be its trace and
define

\[
\mathcal F^-(\mathcal Z):=\{Y:t(Y)\in\mathcal Z\}. \tag{3.1}
\]

Lemmas 2.2 and 2.3 are exactly the two hypotheses in the linear-A
realizability theorem (ledger row 30): \(\mathcal Z\) is closed under
submodules lying in \(\mathcal T\), and
\(\mathcal Z_0(\mathcal T)\subseteq\mathcal Z\). Therefore

\[
(\mathcal T^+(\mathcal Z),\mathcal F^-(\mathcal Z))
\]

is a pretorsion theory and its intersection is \(\mathcal Z\).

This invocation was independently audited in this session against the
trace/reject criterion of ledger row 1. For a row vector \(\beta\),

\[
t(M[p,q])=M[s,q],\qquad
s=\min\{a\in[p,q]:\beta_a\ge q\},
\]

with trace zero if the set is empty. Combining the column-closure in
Lemma 2.2 with the fact that no row above a non-\(\mathcal Z\) trace can
stop one position short (Lemma 2.3) gives

\[
r(X)=r(t(X)),\qquad
t(X/r(X))=t(X)/r(X)
\]

for every interval \(X\), hence for every module. No
representation-finiteness or field assumption enters this check. The
result is ultimately conditional only on the exact criterion in ledger
row 1, which already has two independent Codex audits.

Now let \((\mathcal T,\mathcal F)\) be any realization of the same
\(\mathcal Z\), and write its quotient-closed row vector as \(\beta\).
For every obstruction \(d\) in (2.1), \(M[a,d]\notin\mathcal T\): if it
were in \(\mathcal T\), then as a submodule of
\(M[c,d]\in\mathcal Z\subseteq\mathcal F\), it would also lie in
\(\mathcal F\), hence in \(\mathcal Z\), a contradiction. Thus

\[
\beta_a\le u_a\quad\text{for all }a,
\qquad
\mathcal T\subseteq\mathcal T^+(\mathcal Z). \tag{3.2}
\]

So (2.2) is the largest possible quotient-closed first half, not merely
one convenient construction.

## 4. The dual endpoint

Define

\[
\ell_b:=\max\left(
 \left\{a+1\ \middle|\
 \begin{array}{l}
 1\le a\le b,\ \exists d>b:\ M[a,d]\in\mathcal Z,\\
 M[a,b]\notin\mathcal Z
 \end{array}\right\}\cup\{1\}\right) \tag{4.1}
\]

and

\[
\mathcal F^+(\mathcal Z)
 :=\operatorname{add}\{M[a,b]:a\ge\ell_b\}. \tag{4.2}
\]

Applying the exact contravariant self-duality

\[
M[a,b]\longmapsto M[n+1-b,n+1-a]
\]

to the preceding construction shows that \(\mathcal F^+(\mathcal Z)\)
is the largest possible submodule-closed second half and participates in
a pretorsion theory

\[
(\mathcal T^-(\mathcal Z),\mathcal F^+(\mathcal Z)),
\qquad
\mathcal T^-(\mathcal Z)
=\{X:X/r_{\mathcal F^+}(X)\in\mathcal Z\}. \tag{4.3}
\]

For fixed \(\mathcal Z\), relative orthogonality gives antitonicity of
the two halves. Consequently every realization satisfies

\[
(\mathcal T^-,\mathcal F^+)
\ \le\ (\mathcal T,\mathcal F)\ \le\
(\mathcal T^+,\mathcal F^-), \tag{4.4}
\]

where the pretorsion order is
\((\mathcal T,\mathcal F)\le(\mathcal T',\mathcal F')\) iff
\(\mathcal T\subseteq\mathcal T'\) and
\(\mathcal F\supseteq\mathcal F'\). Thus every fixed-middle fiber is
bounded. This does not assert that the fiber is an interval or a lattice.

## 5. Median Genocchi identification

Vincent Pilaud, *Plumbing bijections*, arXiv:2512.05001v1, gives
size-preserving bijections between:

1. collections of subintervals satisfying precisely (IC);
2. the dual union-closed collections;
3. Yoshi permutations of \([2n]\).

The exact definition and median-Genocchi identification are in
`references/items/arxiv/2512.05001v1/source/MarioLuigi.tex`, lines
201--208. The general plumbing theorem and its subword-complex proof are
at lines 242--256; the Yoshi-hill specialization is justified at lines
258--261. This is an exact source match, including the weak endpoint
inequalities and the indexing set of intervals.

Combining that source-checked combinatorics with Sections 1--3 gives

\[
|\operatorname{Mid}(kA_n^{\mathrm{lin}})|
=\mathrm{A005439}(n+1).
\]

## 6. Computational certificate

The durable verifier is

`experiments/pretorsion-partner/pretorsion_middle_image_closed_linear_a.py`.

Exact command:

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_middle_image_closed_linear_a.py
```

It exhaustively checks all additive subcategories for \(n\le5\), verifies
the three construction lemmas, compares the image-closed masks with every
middle in the stored QPA pretorsion censuses, and checks both extremal
halves in every fixed-middle fiber. The paired outputs are

- `data/pretorsion-partner/pretorsion_middle_image_closed_linear_a.json`;
- `results/pretorsion-partner/pretorsion_middle_image_closed_linear_a.md`.

The counts are:

\[
\begin{array}{c|rrrrr}
n&1&2&3&4&5\\\hline
\#\text{ image-closed}&2&8&56&608&9440\\
\#\text{ realized middles}&-&8&56&608&9440
\end{array}
\]

Every comparison and extremality check passes. The computation is a
certificate, not an input to the proof.

## 7. New directions suggested by the theorem

1. Determine whether image closure is sufficient for other orientations
   of type A or more generally hereditary Dynkin algebras. The existing
   realized-middle counts are orientation-dependent, so any extension
   must retain orientation data.
2. Identify the two endpoint realizations (4.4) directly under Pilaud's
   greedy/antigreedy plumbing bijections.
3. Transport the size-preserving plumbing statistics to the grading by
   the number of indecomposable trivial objects \(|\mathcal Z|\).
4. Study whether fixed-middle fibers are lattices; boundedness alone does
   not settle this.

## Proposed ledger changes

- Add the image-closed middle theorem for linear \(A_n\), any field:
  `proved/agent` (codex 2026-07-12; conditional only on ledger row 1;
  the needed row-30 implication was independently audited in this
  session).
- Add the explicit canonical extremal halves \(\mathcal T^+,\mathcal F^+\)
  and boundedness of every fixed-middle fiber: `proved/agent`.
- Add
  \(|\operatorname{Mid}(kA_n^{\mathrm{lin}})|=
  \mathrm{A005439}(n+1)\), with the representation-theoretic reduction
  `proved/agent` and Pilaud's interval-family enumeration
  exact-source matched at the local TeX lines cited above.
- Record the exhaustive certificate for \(n\le5\) and narrow the middle
  frontier beyond linear orientation to other orientations and Dynkin
  types.
