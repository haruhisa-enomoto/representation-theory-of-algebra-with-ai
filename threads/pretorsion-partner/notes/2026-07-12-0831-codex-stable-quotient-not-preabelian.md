Date: 2026-07-12 08:31 JST
Agent: codex
Type: counterexample

# The stable quotient of a pretorsion theory need not be preabelian

## Literature boundary

The initial ideal-quotient route is already a theorem of Federico
Campanini and Francesca Fedele, *Building pretorsion theories from torsion
theories*, Algebras and Representation Theory 28 (2025), 737--753. If
\((\mathcal T,\mathcal F)\) is a pretorsion theory in an additive category
and \(\mathcal Z=\mathcal T\cap\mathcal F\), then the ideal quotient

\[
\Sigma:\mathcal C\longrightarrow\mathcal C/[\mathcal Z]
\]

sends \((\mathcal T,\mathcal F)\) to a genuine torsion theory in the
pointed additive quotient. In particular, every canonical short
\(\mathcal Z\)-exact sequence becomes a kernel--cokernel sequence. The
exact statement and proof are in
`references/items/papers/campanini-fedele-building-pretorsion/source/main.tex`,
lines 431--498, especially Theorem 5.4 at lines 459--498.

The same paper warns that the quotient need not be abelian and distinguishes
it from a Gabriel/Serre quotient (`main.tex`, lines 620--632). The example
below sharpens the boundary: the ideal quotient need not even be preabelian.

## Counterexample

Let \(A=k(1\to2\to3)\), abbreviate \(M[a,b]\) by \(M_{ab}\), and take

\[
\begin{aligned}
\mathcal T&=\operatorname{add}(M_{11},M_{12},M_{13}),\\
\mathcal F&=\operatorname{add}(M_{13},M_{22},M_{23},M_{33}),\\
\mathcal Z&=\mathcal T\cap\mathcal F=\operatorname{add}M_{13}.
\end{aligned}
\]

Here \(\mathcal T\) is quotient-closed, \(\mathcal F\) is
submodule-closed, and
\(\operatorname{add}(\mathcal T\cup\mathcal F)=\operatorname{mod}A\).
Thus the CFY sufficient criterion makes \((\mathcal T,\mathcal F)\) a
pretorsion theory. It is also one of the stored full-QPA census pairs.

In the ideal quotient by maps factoring through \(M_{13}\), the surviving
indecomposables, in the order

\[
M_{11},M_{12},M_{22},M_{23},M_{33},
\]

have quotient Hom-dimension matrix

\[
\begin{pmatrix}
1&0&0&0&0\\
1&1&0&0&0\\
0&1&1&0&0\\
0&0&1&1&0\\
0&0&0&1&1
\end{pmatrix}. \tag{1}
\]

Indeed, for intervals,

\[
\operatorname{Hom}(M[a,b],M[c,d])\ne0
\Longleftrightarrow c\le a\le d\le b,
\]

and every such Hom space is one-dimensional. Modding out by maps through
\(M_{13}\) kills the otherwise nonzero composite
\(M_{23}\to M_{12}\), producing (1).

Consider the nonzero map

\[
p:M_{12}\longrightarrow M_{11}.
\]

If a kernel \(K\) existed in the quotient, the representable functor
\(\overline{\operatorname{Hom}}(-,K)\) would be the pointwise kernel of
composition with \(p\). Evaluated on the five surviving indecomposables,
that kernel functor has dimension vector

\[
(0,0,1,0,0). \tag{2}
\]

The indecomposable representable dimension vectors are the columns of
(1):

\[
\begin{aligned}
&(1,1,0,0,0),\quad(0,1,1,0,0),\quad(0,0,1,1,0),\\
&(0,0,0,1,1),\quad(0,0,0,0,1).
\end{aligned}
\]

No nonnegative integral sum of these vectors equals (2): a summand
contributing at the third coordinate necessarily also contributes at the
second or fourth coordinate. Every object of the quotient is represented
by an ordinary \(A\)-module, hence by a direct sum of these surviving
indecomposables and trivial \(M_{13}\)-summands. Therefore the kernel
functor is not representable and \(p\) has no kernel.

Consequently \(\operatorname{mod}A/[\mathcal Z]\) is not preabelian.
Campanini--Fedele's theorem is optimal in the relevant sense: it guarantees
kernels and cokernels for the canonical torsion sequences, not arbitrary
morphisms in the quotient.

## Certificate and re-verification

The fixed witness verifier is

`experiments/pretorsion-partner/pretorsion_stable_quotient_a3.py`.

Exact command:

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_stable_quotient_a3.py
```

It verifies the stored pretorsion pair, recomputes (1), recomputes (2),
and exhausts all possible sums of indecomposable representables. The paired
certificate and summary are

- `data/pretorsion-partner/pretorsion_stable_quotient_a3.json`;
- `results/pretorsion-partner/pretorsion_stable_quotient_a3.md`.

## Proposed ledger changes

- Add the exact Campanini--Fedele stable-quotient theorem as a literature
  pointer/source match; it conceptually explains why pretorsion theories
  are ordinary pointed torsion theories after killing trivial morphisms.
- Add the linear-\(A_3\), \(\mathcal Z=\operatorname{add}M_{13}\) witness
  that the ideal quotient need not be preabelian:
  `proved/agent` with the attached computational certificate.
- Record the guardrail: the stable quotient is an ideal quotient, not an
  exact/Gabriel localization; do not infer that ordinary short exact
  sequences with \(\mathcal Z\)-factors become isomorphisms.
