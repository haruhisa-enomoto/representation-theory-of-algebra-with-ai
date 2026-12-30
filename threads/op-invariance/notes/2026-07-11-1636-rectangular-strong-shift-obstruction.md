Date: 2026-07-11 16:36 JST
Agent: codex
Type: proof

# Rectangular strong shift: a genuine bi-closure factor and the invertibility wall

## Outcome

Rectangular maps do produce one natural, independently defined cyclic trace:
alternating quotient and submodule closure through their common exact-sequence
state counts precisely the **bi-closed** subcategories.  This explains why the
bi-closure refinement is the sole robust common refinement in the ledger.

They do not weaken the aggregate Holant problem.  The aggregate operators
`A_Q(z)` and `A_S(z)^t` are invertible over `Q(z)`.  For invertible operators,
an elementary strong-shift factorization

```text
A_Q(z) = X(z)Y(z),             A_S(z)^t = Y(z)X(z)
```

forces the two rectangular state spaces to have the same dimension, forces
`X,Y` to be isomorphisms, and is exactly an ordinary similarity.  By the
Holant spectral theorem, its existence is therefore equivalent to OP.

This immediately rules out a raw-state factorization in hereditary `A3`
(`128` versus `64` states) and `D4`
(`2^19=524288` versus `5*2^11=10240` states).  Passing to full reachable
closure states removes the dimension mismatch but also removes the mechanism:
choosing arbitrary equal-rank blocks is precisely assuming OP.

## 1. Strong shift collapses to similarity for invertible operators

Work over a field `F`.  Let `A in M_m(F)`, `B in M_n(F)`.

### Lemma 1.1 (invertible rectangular factorization)

If `A` and `B` are invertible, then matrices

\[
 X\in M_{m\times n}(F),\qquad Y\in M_{n\times m}(F) \tag{1.1}
\]

satisfying

\[
 A=XY,\qquad B=YX \tag{1.2}
\]

exist if and only if `m=n` and `A,B` are similar.

### Proof

Invertibility of `XY` gives `rank X=rank Y=m`, hence `m<=n`.  Invertibility of
`YX` gives `rank X=rank Y=n`, hence `n<=m`.  Therefore `m=n`, and both `X,Y`
are invertible.  Now

\[
 B=YX=X^{-1}(XY)X=X^{-1}AX.
\]

Conversely, if `B=X^{-1}AX`, put `Y=X^{-1}A`; then `XY=A` and `YX=B`. ∎

The same dimension obstruction holds for a longer cyclic factorization.  If
finite-dimensional spaces `V_0,...,V_{r-1}` are linked cyclically by maps and
the cyclic product based at every `V_i` is invertible, the rank inequalities
around the cycle force all dimensions equal and every link to be an
isomorphism.  Thus inserting a third "exact-sequence state space" does not
evade Lemma 1.1 when the products are the aggregate invertible operators.

## 2. Application to the aggregate Holant operators

Use the notation and the proved global-state reconstruction theorem of
`2026-07-11-1551-holant-transpose-obstruction.md`.  On the reachable global
join blocks, put

\[
 A_Q(z)=\prod_{U\in\operatorname{ind}A}(I+zJ_U^Q),\qquad
 A_S(z)=\prod_{U\in\operatorname{ind}A}(I+zJ_U^S). \tag{2.1}
\]

Every join pushforward is idempotent.  Hence

\[
 (I+zJ)^{-1}=I-\frac{z}{1+z}J \tag{2.2}
\]

over `F=Q(z)`.  Both aggregate operators are invertible.

For independence, I rechecked the spectral input directly.  If `Z` is the
zeta matrix of the reachable join semilattice, then
`Z J_U = D_U Z`, where `D_U` is the diagonal indicator that the state contains
the generator `U`.  A reachable global state reconstructs the closed set of
all generators below it.  Therefore the product in (2.1) is diagonal in the
zeta basis, with eigenvalue `(1+z)^r` having
multiplicity equal to the number of one-sided closed sets of rank `r`.
Consequently Lemma 1.1 and the Holant spectral theorem give the exact result:

### Theorem 2.1 (rectangular aggregate factorization is OP-equivalent)

There exist rectangular matrices, over `Q(z)`, satisfying

\[
 A_Q(z)=X(z)Y(z),\qquad A_S(z)^t=Y(z)X(z) \tag{2.3}
\]

if and only if

\[
 R_Q(A;q)=R_S(A;q). \tag{2.4}
\]

### Proof

If (2.3) holds, Lemma 1.1 makes the operators similar, and their distinct
eigenvalues `(1+z)^r` have equal multiplicities.  This is (2.4).  Conversely,
(2.4) gives a similarity `T` by matching equal-rank eigenspaces.  Setting

\[
 X=T,qquad Y=T^{-1}A_Q(z)
\]

gives (2.3). ∎

The converse construction exposes the circularity.  It first chooses an
arbitrary bijection inside every equal-rank block of the **full closure
lattices**.  It is available only after all coefficient equalities are known.
It is not a categorical factorization hiding behind rectangular linear
algebra.

One can make a product singular by subtracting an eigenvalue or projecting
away rank blocks.  This only discards the killed multiplicities.  Because the
eigenvalues `(1+z)^r` are distinct, recovering the discarded blocks requires
their dimensions rank by rank, which is again (2.4).  Padding the smaller raw
space by zero blocks likewise makes the padded operator singular and no
longer equal to the desired aggregate operator.

## 3. Exact-sequence incidence gives commuting closures

There is nevertheless a genuine common state, obtained without OP.  Let

```text
P = cl_Q,             S = cl_S
```

on subsets of `E=ind A`.  Then

\[
 PS=SP=B, \tag{3.1}
\]

where `B` is the smallest bi-closure.

Here is an independent exact-sequence proof.  A submodule of a quotient of a
finite sum of objects of `C` is a quotient of its inverse-image submodule.
Thus

\[
 \operatorname{Sub}(\operatorname{Fac}C)
 \subseteq\operatorname{Fac}(\operatorname{Sub}C).
\]

Conversely, if a submodule `N -> M` is quotiented onto `Q`, push out the
monomorphism along `N -> Q`.  The pushout embeds `Q` into a quotient of `M`.
This proves the reverse inclusion and hence (3.1).  Repeating either closure
does nothing, so the common value is both quotient- and submodule-closed.

This is the exact-sequence incidence supplied by the abelian category.  The
next section determines its cyclic trace completely.

## 4. The canonical rectangular factor counts bi-closed states

Let `Omega=2^E`, and let `W` have basis `(e_C)_(C in Omega)`.  Write `P,S`
also for their deterministic pushforward matrices

\[
 Pe_C=e_{P(C)},\qquad Se_C=e_{S(C)}. \tag{4.1}
\]

Their image spaces have the canonical bases

\[
 V_Q=\langle e_C:P(C)=C\rangle,qquad
 V_S=\langle e_D:S(D)=D\rangle. \tag{4.2}
\]

Let `D_q e_C=q^{|C|}e_C`.  Define, without making any rank comparison,

\[
 X(q)=P D_q|_{V_S}:V_S\longrightarrow V_Q,qquad
 Y=S|_{V_Q}:V_Q\longrightarrow V_S. \tag{4.3}
\]

These are genuinely rectangular when the numbers of Q- and S-closed states
differ.

### Theorem 4.1 (bi-closure cyclic factorization)

The two cyclic products satisfy

\[
 \operatorname{tr}_{V_Q}(X(q)Y)
 =\operatorname{tr}_{V_S}(YX(q))
 =\sum_{C\in\mathcal L_Q(A)\cap\mathcal L_S(A)}q^{|C|}. \tag{4.4}
\]

### Proof

For Q-closed `C`,

\[
 XY e_C=q^{|S(C)|}e_{PS(C)}.
\]

It contributes to the diagonal exactly when `PS(C)=C`.  Extensivity gives

\[
 C\subseteq S(C)\subseteq PS(C)=C,
\]

so this happens exactly when `C` is also S-closed; its weight is then
`q^{|C|}`.  The same calculation on an S-closed `D` gives

\[
 YX e_D=q^{|D|}e_{SP(D)},
\]

and a diagonal contribution exactly at the bi-closed states.  The equality is
also ordinary rectangular trace cyclicity. ∎

This factorization is positive structure, but it computes the already-known
bi-closure polynomial rather than either one-sided polynomial.

### Proposition 4.2 (monotone cyclic words see only common fixed points)

Take any cyclic word made from deterministic closure pushforwards and diagonal
weight operators.  A diagonal contribution follows a chain of subsets which
can only grow at a closure step.  If the final subset equals the initial one,
every closure in the word must have fixed it.  Therefore a cyclic word
containing both `P` and `S` is supported only on bi-closed states.

In particular, rearranging or adding size diagonals cannot make cyclicity turn
a Q-fixed-point trace into an S-fixed-point trace: every cyclic rotation has
the same closure factors.  If both occur, all rotations see the common fixed
set; if only one occurs, no rotation introduces the other.

## 5. Mandatory diagnostics

The paired calculation is

- `experiments/op-invariance/rectangular_closure_factor_probe.py`;
- `data/op-invariance/rectangular_closure_factor_probe.json`;
- `results/op-invariance/rectangular_closure_factor_probe.md`.

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/rectangular_closure_factor_probe.py
```

It uses the exact multi-source Fac Horn systems and independent joint-kernel
Sub systems over `GF(2)`.  The natural cross-closure maps in (4.3) are
noninjective in every mandatory test:

| algebra | Q states | S states | bi states | largest Q-to-S fiber |
|---|---:|---:|---:|---:|
| hereditary `A3` fork | 24 | 24 | 13 | 8 |
| hereditary `D4` | 192 | 192 | 35 | 104 |
| bowtie | 126 | 126 | 38 | 8 |
| crossing | 504 | 504 | 116 | 32 |
| `Aus(A4-left-cut)` | 40,320 | 40,320 | 3,692 | 144 |

Thus the independently defined factor passes through a much smaller common
image and cannot equal the invertible aggregate operator.

### 5.1 A3 and D4 raw states

On the raw Holant products, all factors `I+zJ_U` are still invertible.  The
exact dimensions from the Holant note are

```text
A3:   dim V_Q^raw=2^7=128,       dim V_S^raw=2^6=64,
D4:   dim V_Q^raw=2^19=524288,   dim V_S^raw=5*2^11=10240.
```

The displayed D4 labels use the orientation of the Holant note; reversing the
quiver swaps the Q/S labels, while the unequal unordered pair is unchanged.

Lemma 1.1 therefore rules out a raw `XY/YX` factorization immediately; the
larger invertible product cannot have rank at most the smaller dimension.
On reachable states the dimensions become `24,24` and `192,192`, but these
states are canonically the full closure lattices.  Theorem 2.1 then applies.

### 5.2 Bowtie attachment

The singular bi-closure factor is allowed to forget one-sided states.  It
cannot be promoted to a local compositional aggregate factor by a scalar
correction.  The exact A3 boundary has four independently distinguishable
characters, and legal unary attachments generate the full four-dimensional
matrix state, with determinant

\[
 -q^{14}(2q+1)\ne0.
\]

Attaching both arms gives the bowtie scalar-compression defect

\[
 -2q^4-3q^5-2q^6.
\]

These are the independently proved calculations in
`2026-07-11-1553-ar-mesh-lattice-interface.md` and
`2026-07-11-1551-holant-transpose-obstruction.md`.  Rectangularity does not
invalidate them: an exact factor for the invertible aggregate must retain all
four characters, while the natural singular factor retains only the
bi-closed image (`38` of `126` bowtie states).

I also re-evaluated the two displayed certificates directly from
`B=diag(q^3,-q(1+q)^2)` and
`U=[[1,q],[0,1+q]]`: vectorizing
`B,BU,U^tB,U^tBU` gives determinant `-q^14(2q+1)`, and contracting
`U^tBU` against `(1+q,q)^t` gives `-q^4(2q^2+3q+2)`.

### 5.3 Crossing

The crossing flag diagnostics happen to match, so the new flag obstruction is
not being used as an automatic killer.  Nevertheless the canonical closure
factor has only `116` bi-closed states versus `504` states on either one-sided
closure lattice; both cross-closure maps are noninjective, with largest fiber
`32`.  A full `504`-state factor can be manufactured by rank-block similarity
because crossing OP is already certified, but Theorem 2.1 says that this is
exactly the coefficient equality, not an independent construction.

### 5.4 The A4-left-cut flag mismatch

For `Aus(A4-left-cut)`, the right and left cover-edge profiles agree but the
two-step flag counts first differ at lower rank five:

\[
 36331\ne36332.
\]

This does **not** refute an arbitrary rectangular factor: a similarity may
ignore all incidence, and an abstract one exists after choosing equal-rank
blocks.  It is instead a diagnostic on categorical candidates.  Any proposed
`X,Y` built from coordinate inclusions or two-step rejective incidence must
explain how it loses that flag information.  The canonical closure maps do
lose it, but they lose far too much: they collapse `40,320` one-sided states
to `3,692` bi-closed states and hence give (4.4), not OP.

## 6. Exact remaining possibility

The route leaves only a sharply constrained possibility.  One could seek
nonmonotone rectangular maps defined from extension or composition incidence
whose cyclic products are not the aggregate operators but whose **first
traces** evaluate to `R_Q` and `R_S`.  Lemma 1.1 does not prohibit such
singular products.  However:

1. deterministic Q/S/bi-closure words provably reduce to the bi-closed trace;
2. raw local aggregate products cannot factor because they are invertible and
   dimension-mismatched;
3. the A3/bowtie calculation forces full boundary-character memory under
   attachment;
4. passing to that full reachable memory reconstructs the closure lattices;
5. an arbitrary full-state factor is equivalent to OP by Theorem 2.1.

No independently defined extension-incidence pair escaping this dichotomy is
known.  Merely declaring maps between equal-rank eigenspaces or taking the
full closure lattices as the intermediate state is exactly equivalent-strength
bookkeeping, so this route stops here.  OP itself is not refuted.

## 7. Adversarial audit

1. **Independence from OP:** (3.1), (4.3), and (4.4) are defined and proved
   before any equality of one-sided ranks is used.
2. **Direct sums:** all computational closures use the exact Hom-image and
   joint-kernel Horn rules.
3. **Raw versus reachable:** the A3/D4 raw dimension obstruction is kept
   separate from the equal-dimensional full closure blocks.
4. **Flag diagnostics:** crossing shows that matching flags do not construct a
   factor; A4-left-cut shows that a rectangular similarity need not preserve
   flags.  No automatic flag-based refutation is claimed.
5. **Scope:** A3, D4, bowtie attachment, crossing, and the A4 two-step mismatch
   are all tested explicitly; no census generalization is made.

## Proposed ledger changes

None without owner instruction.  If accepted, record Theorem 2.1 as the exact
strong-shift obstruction: because the aggregate Holant operators are
invertible, rectangular `XY/YX` factorization is equivalent to similarity and
hence to OP.  Record Theorem 4.1 as a positive independent identity: the
canonical rectangular factor from commuting Q/S closures computes the
bi-closed rank polynomial.  Mark deterministic closure/bi-closure cyclic
factorizations as insufficient for OP, while leaving genuinely nonmonotone
extension-incidence trace identities open.
