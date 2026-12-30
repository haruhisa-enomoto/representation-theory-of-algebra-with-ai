Date: 2026-07-11 15:15 JST
Agent: codex
Type: correction

# The canonical coordinate--Serre mutation already fails for hereditary A2

## Campaign context

The OP ledger row 32 records a candidate global mechanism.  If

\[
\Gamma=\operatorname{End}_A(G),\qquad
B_C=\Gamma/\Gamma e_C\Gamma
\]

is the Auslander-algebra coordinate quotient attached to a quotient-closed
subcategory `C`, then `D^b(B_C)` is an admissible coordinate subcategory of
`D^b(Γ)`.  The proposal was to mutate it through a derived orthogonal and obtain
a coordinate quotient satisfying the left-projective condition.  The unresolved
word was *coordinate*.

This note shows that the canonical orthogonal rotations, namely the Serre and
inverse-Serre rotations, do not preserve coordinate subcategories even for the
Auslander algebra of hereditary `A2`.  Consequently row 32 cannot be pursued as
a uniform Serre-rotation theorem.  A more elaborate mutation chosen separately
from the full closed set would require a genuinely new rule; existence of an
unspecified such choice is target-strength.

## The A2 calculation

Let `A` be the path algebra of `1 -> 2`, with indecomposables ordered

\[
M_1=S_1,\qquad M_2=S_2,\qquad M_3=E=(k\xrightarrow{1}k).
\]

Thus `E` has quotient `S_1` and submodule `S_2`.  Put

\[
G=M_1\oplus M_2\oplus M_3,
\qquad \Gamma=\operatorname{End}_A(G).
\]

With columns indexed by the projectives
`Hom_A(G,M_j)`, the Cartan matrix is the Hom-dimension matrix

\[
\mathsf C_{ij}=\dim_k\operatorname{Hom}_A(M_i,M_j)
=
\begin{pmatrix}
1&0&0\\
0&1&1\\
1&0&1
\end{pmatrix}.
\]

Indeed, besides identities, the only irreducible-direction Hom spaces are
`Hom(S_2,E)` and `Hom(E,S_1)`.

Let `S_Γ=-\otimes_Γ^L DΓ` be the Serre functor on `D^b(mod Γ)`.  In the basis
of simple `Γ`-modules, its Grothendieck-group matrix is

\[
\mathsf S=\mathsf C^t\mathsf C^{-1}
=
\begin{pmatrix}
0&0&1\\
1&1&-1\\
0&1&0
\end{pmatrix},
\qquad
\mathsf S^{-1}=
\begin{pmatrix}
1&1&-1\\
0&0&1\\
1&0&0
\end{pmatrix}.
\]

The formula follows because Serre sends the `j`-th projective, whose class is
the `j`-th column of `C`, to the `j`-th injective, whose class is the `j`-th
column of `C^t`.

A coordinate quotient obtained by killing the vertices in `C` has Grothendieck
group equal to the coordinate span of the simple basis vectors with indices not
in `C`.

### Serre direction fails

The set

\[
C_1=\{S_1,E\}=\{M_1,M_3\}
\]

is quotient-closed: the only proper indecomposable quotient of `E` is `S_1`.
The coordinate quotient `B_{C_1}` has rank one and Grothendieck group
`span(e_2)`.  But

\[
\mathsf S e_2=e_2+e_3,
\]

which spans no coordinate line.  Therefore the Serre rotation of
`D^b(B_{C_1})` is not a coordinate quotient.

### Inverse-Serre direction fails

The singleton

\[
C_2=\{S_2\}=\{M_2\}
\]

is quotient-closed.  Its quotient has Grothendieck group
`span(e_1,e_3)`.  Under inverse Serre the two generators become

\[
\mathsf S^{-1}e_1=e_1+e_3,
\qquad
\mathsf S^{-1}e_3=-e_1+e_2.
\]

Their span is not any coordinate plane: none of the three coordinates vanishes
identically on it.  Hence inverse-Serre rotation also fails to preserve all
right-projective coordinate quotients.

These failures are complementary: in this example one direction happens to be
coordinate on one of the two states, but no fixed direction works on both.

## Why these are the canonical orthogonal rotations

For an admissible subcategory `U` of a Hom-finite triangulated category with
Serre functor `S`, Serre duality gives

\[
S({}^{\perp}U)=U^{\perp}.
\]

Indeed, `Hom(X,U)=0` if and only if `Hom(U,SX)=0`.  Thus rotating a
semiorthogonal decomposition from one orthogonal side to the other applies
`S` (or `S^{-1}` in the reverse direction).  The calculation above therefore
rules out the natural uniform reading of the proposed “mutation through the
appropriate derived orthogonal.”

It does **not** rule out a new, state-dependent sequence of mutations.  However,
until such a sequence is defined independently and coordinate preservation is
proved, the assertion that some coordinate left-pd-one output of equal rank
exists merely asks for a rank-preserving pairing between the two sides and is
therefore equivalent-strength bookkeeping, not a proof mechanism.

## Reproduction

The only machine assistance was exact integer matrix arithmetic:

```bash
bash tools/uv-run python - <<'PY'
import sympy as s
C = s.Matrix([[1, 0, 0], [0, 1, 1], [1, 0, 1]])
S = C.T * C.inv()
print(S)
print(S.inv())
PY
```

SymPy returned exactly the two displayed matrices.  All coordinate-subspace
claims above are immediate from their columns.

## Proposed ledger changes

- Add under row 32 or Dead ends: the uniform coordinate--Serre/orthogonal
  mutation theorem is refuted already by the Auslander algebra of hereditary
  `A2`; direct Serre fails on `C={S1,E}` and inverse Serre fails on `C={S2}`.
- Keep genuinely state-dependent coordinate mutation open only if supplied with
  a new independently defined mutation rule; unspecified existence is
  target-strength.
