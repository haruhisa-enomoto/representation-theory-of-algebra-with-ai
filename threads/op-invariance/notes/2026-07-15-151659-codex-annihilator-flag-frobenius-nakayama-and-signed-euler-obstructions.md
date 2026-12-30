Date: 2026-07-15T15:16:59+09:00
Agent: codex
Type: counterexample

# Annihilator flags do not produce a Frobenius, Nakayama, or signed Euler equality

## Outcome

The exact full-colon flags on a coordinate quotient are genuinely structural,
but they do not extend to a uniform Frobenius or Nakayama identification.
The costable Auslander algebra need not be self-injective. In each mandatory
crossing, loop, hereditary D4, and hereditary D5 control it fails a necessary
Cartan condition for being Frobenius. The stronger boundary-module candidate

\[
        D(aH)\simeq Hb
\]

already fails by dimension vector in all four controls.

Natural scalar repairs also fail. Quotient dimensions, boundary-dimension
defects, traces of the formal Cartan-Nakayama matrix, and its fixed determinant
have unequal alternating sums on an exact hereditary D5 fiber. A
coordinate-dependent boundary L1 norm which survived the maximal crossing,
loop, D4, and D5 controls fails on a two-cell nonmaximal hereditary D4 fiber.
On the tested coordinate quotients every Cartan determinant is \(1\), so a
determinant-line weight collapses to unit weight and supplies no new
conservation law.

This is a no-go for these canonical duality weights, not for every possible
nonfunctorial signed equality. In particular, an OP-equivalent rephrasing
should remain active when it exposes an independent tool; the present tests say
which standard tools do not provide that extra mechanism.

## Setup and the handed flags

Write

\[
 H=\Gamma/\Gamma i\Gamma,\qquad
 J_R=He_RH,\qquad A_R=H/J_R,
\]

and let \(U=HaH\), \(V=HbH\) be the two boundary ideals. For an exact fiber
over \(J_K\), put \(M=J_K/J_R\). The full-colon calculation gives

\[
\begin{array}{c|cc}
 & \operatorname{Ann}_r(\overline U)
 & \operatorname{Ann}_\ell(\overline V)\\ \hline
 Q & 0 & M\\
 S & M & 0 .
\end{array}
\]

Finite-dimensional duality exchanges handedness, but by itself it does not
identify a left module over \(A_R\) with a prescribed right module over the
same coordinate quotient. The natural candidate is the Nakayama functor

\[
        \nu(-)=D\operatorname{Hom}_{A_R}(-,A_R).
\]

It sends projectives to injectives. It is not an autoequivalence of
\(\operatorname{mod} A_R\) without a self-injectivity hypothesis, and neither
the full-colon identities nor finite-dimensional duality supplies coordinate
preservation.

## A necessary Frobenius test

Let \(C_{xy}=\dim_k e_xHe_y\). If \(H\) is Frobenius, then it is
self-injective and there is a Nakayama permutation \(\pi\) such that

\[
        D(e_xH)\simeq He_{\pi(x)}.
\]

Consequently the multiset of row dimension vectors of \(C\) equals the
multiset of column dimension vectors. This is only a necessary test, but its
failure is enough to disprove Frobenius/self-injectivity.

The exact GF(2) calculations give:

| control | \(\#H\)-vertices | \(\dim H\) | row/column multisets equal? |
|---|---:|---:|---|
| crossing | 8 | 21 | no |
| loop with two exits | 8 | 28 | no |
| hereditary D4 | 8 | 28 | no |
| hereditary D5 | 15 | 90 | no |

Moreover, with \(a\) the projective noninjective boundary and
\(b=\tau(\operatorname{Inj}\setminus\operatorname{Proj})\), the left
dimension vectors of \(D(aH)\) and \(Hb\) are:

    crossing:
      D(aH) = [3,1,1,1,2,2,0,0]
      Hb    = [1,0,0,3,2,2,1,1]

    loop_two_exits:
      D(aH) = [3,1,1,0,4,2,2,3]
      Hb    = [3,2,2,2,0,1,1,1]

    D4:
      D(aH) = [4,1,1,1,5,3,3,3]
      Hb    = [5,3,3,3,1,2,2,2]

    D5:
      D(aH) = [5,2,1,1,1,1,7,4,4,4,5,6,3,3,3]
      Hb    = [7,4,4,4,1,3,5,6,3,3,1,2,2,2,3].

Thus neither a Frobenius form nor the boundary identification
\(D(aH)\simeq Hb\) is available uniformly. This calculation does not assert
that these algebras fail every Gorenstein property. Finite injective dimension
would still not by itself yield a Frobenius pairing or an equivalence on all
coordinate quotients, so no such stronger hypothesis is being smuggled into the
argument.

## Quotient Nakayama and Euler obstructions

For each coordinate quotient, let \(C_R\) be its Cartan matrix and define the
formal matrix

\[
        N_R=C_R^{-1}C_R^t.
\]

The word formal matters: this is a numerical Cartan transform, not a claim
that the Nakayama functor is an autoequivalence of the quotient module category.

### The loop already kills statewise matching

On loop core \(1991\), the unique rank-five states are \(R_Q=1984\) and
\(R_S=199\). Their exact invariants are

| invariant | Q | S |
|---|---:|---:|
| \(\dim A_R\) | 5 | 3 |
| Cartan row/column multiset test | false | true |
| \(\operatorname{tr}N_R\) | 1 | 3 |
| \(\operatorname{tr}N_R^2\) | -1 | 3 |

Thus even the smallest nontrivial loop fiber admits no statewise
Nakayama/Coxeter matching of these quantities.

### Mixed hereditary D5 kills alternating scalar weights

The mixed-sign exact core \(519186\) has 42 states on each shore. With sign
\((-1)^{|R|}\), its Q/S alternating sums are:

| invariant | Q | S |
|---|---:|---:|
| \(\dim A_R\) | -1 | -3 |
| boundary ideal \(\dim U_R\) | -1 | 0 |
| boundary ideal \(\dim V_R\) | 0 | -3 |
| boundary dimension defect | -1 | 3 |
| \(\operatorname{tr}N_R\) | -1 | 0 |
| \(\operatorname{tr}N_R^2\) | -1 | 0 |
| \(\det(I-N_R)\) | -10 | 0 |

This refutes the natural signed Euler, Nakayama-trace, and fixed-determinant
weights. The maximal D5 core \(1047583\) supplies an independent obstruction:
the alternating fixed determinants are \(-79\) and \(-92\).

Every one of the 800 selected quotient occurrences, counting both shores and
repeated states in the six selected cores, has \(\det C_R=1\). Hence weighting
by the quotient Cartan determinant is just counting cells on this scope. It
does not independently prove their equality. No universal theorem
\(\det C_R=1\) is claimed here.

## The last small-control scalar fails on a two-cell D4 fiber

The only scalar which survived the initially requested maximal controls was

\[
 \lambda(R)=
 \left\|
   \underline{\dim}D(aA_R)-\underline{\dim}(A_Rb)
 \right\|_1.
\]

It is coordinate-dependent and had no categorical interpretation, but its
alternating sums happened to agree on crossing, the loop maximal core, D4
maximal core, mixed D5, and maximal D5.

Hereditary D4 core

\[
       K=1800=\{3,8,9,10\}
\]

is the exact counterexample:

    Q exact fiber = {1792,1800},   lambda = {6,4};
    S exact fiber = {1544,1800},   lambda = {4,4}.

The ranks are \(3,4\), so the alternating sums are

\[
        -6+4=-2,\qquad -4+4=0.
\]

For a hand-checkable certificate, the two bottom quotient Cartan matrices and
boundary vectors are

\[
C_Q=
\begin{pmatrix}
1&0&0&0&1\\
1&1&0&0&1\\
1&0&1&0&1\\
1&0&0&1&0\\
0&0&0&0&1
\end{pmatrix},
\quad
d_a^Q=(4,1,1,1,3),\quad h_b^Q=(1,1,1,0,1),
\]

\[
C_S=
\begin{pmatrix}
1&0&0&0&1\\
1&1&0&0&1\\
1&0&1&0&1\\
0&0&0&1&0\\
0&0&0&1&1
\end{pmatrix},
\quad
d_a^S=(3,1,1,0,3),\quad h_b^S=(1,1,1,1,2).
\]

Their L1 distances are \(6\) and \(4\). A full scan of the 77 hereditary D4
exact cores finds nine failures of this signed L1 equality.

## Adversarial audit

- No self-injectivity, Frobenius, symmetry, or Gorenstein property of \(H\) was
  assumed. Self-injectivity is instead disproved in the four controls by a
  necessary Cartan test.
- The quotient calculations use the canonical closed stable-coordinate
  lattice and factor all morphisms through injectives and the killed
  coordinate vertices.
- Crossing, the loop, D4, mixed-sign D5 core \(519186\), and maximal D5 core
  \(1047583\) were tested explicitly.
- Unequal scalar invariants are used only to refute proposed mechanisms. No
  converse or categorical nonexistence statement is inferred from them.
- The determinant-one observation is confined to the recorded 800 quotient
  occurrences and is not promoted to a general theorem.
- The surviving target remains a genuinely nonfunctorial signed equality, if
  one can define it independently. Merely choosing a weight whose equality is
  equivalent to exact-fiber equinumeration would not complete OP, though a
  tool-bearing formulation may still be useful.

## Reproduction

Artifacts:

    experiments/op-invariance/annihilator_flag_duality_obstruction.py
    data/op-invariance/annihilator_flag_duality_obstruction.json
    results/op-invariance/annihilator_flag_duality_obstruction.md

Command:

    bash tools/uv-run python experiments/op-invariance/annihilator_flag_duality_obstruction.py

The JSON includes the exact D4 quotient matrices, all asserted witnesses, and
the compact exact log. The experiment regenerates both paired outputs and
asserts the stated values.

## Proposed ledger changes

- Under the annihilator-flag/full-colon opportunity, record
  proved/agent: a uniform Frobenius/Nakayama boundary identification cannot
  hold for the general representation-finite scope; crossing, loop, D4, and D5
  costable Auslander algebras all fail a necessary self-injectivity Cartan test,
  and \(D(aH)\not\simeq Hb\) already by dimension vector.
- Record verified-computationally: on the stated six exact GF(2) controls,
  quotient dimension, boundary-ideal dimension, formal Nakayama traces, and
  fixed-determinant weights do not give a universal alternating equality; cite
  the loop, D5 core \(519186\), D5 maximal core \(1047583\), and D4 core \(1800\)
  witnesses above.
- Keep a genuinely independently defined nonfunctorial signed equality open.
  Do not treat OP-equivalent strength alone as a reason to discard a
  rephrasing which exposes new tools.
