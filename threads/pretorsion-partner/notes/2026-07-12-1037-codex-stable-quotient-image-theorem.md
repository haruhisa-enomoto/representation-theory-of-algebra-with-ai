Date: 2026-07-12 10:37 JST
Agent: codex
Type: proof

# Which stable torsion theories lift to pretorsion theories?

## Outcome

Let \(\mathcal C=\operatorname{mod}A\), let \(\mathcal Z\) be an
image-closed full additive summand-closed subcategory, and let

\[
 \pi:\mathcal C\longrightarrow\mathcal Q=\mathcal C/[\mathcal Z]
\]

be the ideal quotient by morphisms factoring through \(\mathcal Z\).
Campanini--Fedele send each pretorsion theory with middle \(\mathcal Z\) to a
pointed torsion theory in \(\mathcal Q\).  This note determines the image
exactly.

The stable map is an order embedding.  Its image consists of precisely those
torsion theories in \(\mathcal Q\) whose inverse-image first half is
quotient-closed in \(\mathcal C\) and whose inverse-image second half is
submodule-closed.  It is onto if and only if \(\mathcal Z\) itself is closed
under both quotients and submodules.  In that onto regime, the stable quotient
is preabelian, with explicit kernel and cokernel formulas.

Even an abelian stable quotient need not determine the fixed-middle fiber:
there is already a strict one-versus-four example in \(A_2\).

## 1. The order embedding and its image

Write \(\operatorname{Tor}(\mathcal Q)\) for pointed torsion theories in the
FFG sense.  An object \(\pi X\) is zero in \(\mathcal Q\) exactly when
\(1_X\) factors through an object of \(\mathcal Z\), equivalently when \(X\)
is a retract of a \(\mathcal Z\)-object.  Since \(\mathcal Z\) is
summand-closed,

\[
 \pi X=0\quad\Longleftrightarrow\quad X\in\mathcal Z.   \tag{1.1}
\]

For a torsion theory \((\mathcal U,\mathcal V)\) in \(\mathcal Q\), let

\[
 \mathcal T=\pi^{-1}\mathcal U,
 \qquad
 \mathcal F=\pi^{-1}\mathcal V                         \tag{1.2}
\]

denote its inverse-image object classes.  FFG relative-orthogonal
reconstruction gives

\[
 \mathcal T={}^{\perp_{\mathcal Z}}\mathcal F,
 \qquad
 \mathcal F=\mathcal T^{\perp_{\mathcal Z}},
 \qquad
 \mathcal T\cap\mathcal F=\mathcal Z.                  \tag{1.3}
\]

Conversely, Campanini--Fedele Theorem 5.4 sends every fixed-middle
pretorsion theory to a torsion theory in \(\mathcal Q\).  Pulling its image
back recovers the original halves by (1.3).  Thus the stable map

\[
 \Phi:PT_{\mathcal Z}(\mathcal C)
 \longrightarrow\operatorname{Tor}(\mathcal Q)          \tag{1.4}
\]

is injective and order-reflecting.

### Theorem 1.1: image characterization

A torsion theory \((\mathcal U,\mathcal V)\) of \(\mathcal Q\) lies in the
image of \(\Phi\) if and only if the classes in (1.2) satisfy

\[
 \mathcal T\in L_Q(A),
 \qquad
 \mathcal F\in L_S(A).                                 \tag{1.5}
\]

Proof.  Necessity is part of the definition of a pretorsion theory in the
present module-category conventions.

Conversely, assume (1.5).  The inverse images contain
\(\operatorname{Gen}\mathcal Z\) and
\(\operatorname{Cogen}\mathcal Z\), respectively.  If
\(T\in\mathcal T\) and \(T\to Z_0\), with \(Z_0\in\mathcal Z\), then its
image is a quotient of a \(\mathcal T\)-object and a submodule of a
\(\mathcal Z\)-object.  It therefore lies in
\(\mathcal T\cap\mathcal F=\mathcal Z\).  Thus
\(\mathcal T\subseteq\mathcal T^+(\mathcal Z)\); dually
\(\mathcal F\subseteq\mathcal F^+(\mathcal Z)\).

Equations (1.3) now say precisely that \((\mathcal T,\mathcal F)\) is a
fixed concept of the relative polarity.  The fixed-middle concept-lattice
theorem makes it a pretorsion theory, and its stable image is the given
torsion theory. \(\square\)

## 2. Exact criterion for surjectivity

Call \(\mathcal Z\) subquotient-closed when it is both quotient-closed and
submodule-closed.

### Theorem 2.1

The embedding (1.4) is onto if and only if \(\mathcal Z\) is
subquotient-closed.

Proof of sufficiency.  Assume \(\mathcal Z\) subquotient-closed, and take a
torsion theory \((\mathcal U,\mathcal V)\) in \(\mathcal Q\), with inverse
images \((\mathcal T,\mathcal F)\).

Let \(e:X\twoheadrightarrow Y\) be an epimorphism in \(\mathcal C\), with
\(X\in\mathcal T\).  For any \(h:Y\to F_0\), \(F_0\in\mathcal F\), the
composite \(he\) is zero in \(\mathcal Q\), so it factors through some
\(Z_0\in\mathcal Z\).  Its image is a subquotient of \(Z_0\), and hence
belongs to \(\mathcal Z\).  Since \(e\) is epic,
\(\operatorname{im}h=\operatorname{im}(he)\).  Thus every
\(Y\to\mathcal F\) is \(\mathcal Z\)-trivial, and (1.3) gives
\(Y\in\mathcal T\).  Hence \(\mathcal T\) is quotient-closed.

Dually, let \(W\hookrightarrow Y\) be monic with \(Y\in\mathcal F\), and
take \(T_0\to W\), \(T_0\in\mathcal T\).  Its composite with the inclusion
factors through a \(\mathcal Z\)-object; the image is a subquotient of that
object and hence belongs to \(\mathcal Z\).  Monicity identifies it with the
image in \(W\), so the original map is \(\mathcal Z\)-trivial.  Equation
(1.3) gives \(W\in\mathcal F\).  Thus \(\mathcal F\) is submodule-closed.
Theorem 1.1 proves surjectivity.

For necessity, \(\operatorname{Tor}(\mathcal Q)\) contains the two trivial
torsion theories \((0,\mathcal Q)\) and \((\mathcal Q,0)\).  By (1.1), their
inverse images are

\[
 (\mathcal Z,\mathcal C),
 \qquad
 (\mathcal C,\mathcal Z).                              \tag{2.1}
\]

If \(\Phi\) is onto, both are pretorsion theories.  Their first- and
second-half closure requirements say respectively that \(\mathcal Z\) is
quotient-closed and submodule-closed. \(\square\)

## 3. The stable quotient is preabelian in the onto regime

Assume from now on that \(\mathcal Z\) is subquotient-closed.  Put

\[
 \tau_{\mathcal Z}(Y)
 =\sum_{Z\to Y,\,Z\in\mathcal Z}\operatorname{im}(Z\to Y),
 \qquad
 \rho_{\mathcal Z}(X)
 =\bigcap_{X\to Z,\,Z\in\mathcal Z}\ker(X\to Z).       \tag{3.1}
\]

Finite length realizes the trace as a finite sum and the reject as a finite
intersection.  Therefore

\[
 \tau_{\mathcal Z}(Y)\in\mathcal Z,
 \qquad
 X/\rho_{\mathcal Z}(X)\in\mathcal Z.                  \tag{3.2}
\]

### Proposition 3.1: stable kernels

For \(f:X\to Y\), let

\[
 K=\ker_{\mathcal C}
 \left(X\xrightarrow{f}Y\longrightarrow
       Y/\tau_{\mathcal Z}(Y)\right).                   \tag{3.3}
\]

Then the inclusion \([K\hookrightarrow X]\) is the kernel of \([f]\) in
\(\mathcal Q\).

Indeed, if \([fh]=0\), then \(\operatorname{im}(fh)\) is a subquotient of
a \(\mathcal Z\)-object.  It lies in \(\mathcal Z\), hence inside
\(\tau_{\mathcal Z}(Y)\), and \(h\) factors uniquely in \(\mathcal C\)
through (3.3).  If two such factorizations become equal after the inclusion
only modulo \([\mathcal Z]\), then the image of their difference belongs to
\(\mathcal Z\); monicity of the inclusion gives equality modulo
\([\mathcal Z]\) already in the source.  This is precisely the stable
kernel universal property.

### Proposition 3.2: stable cokernels

Let \(j:\rho_{\mathcal Z}(X)\hookrightarrow X\), and put

\[
 c:Y\twoheadrightarrow C_f
 =\operatorname{coker}_{\mathcal C}(fj).                \tag{3.4}
\]

Then \([c]\) is the cokernel of \([f]\) in \(\mathcal Q\).

Since \(cf\) kills \(\rho_{\mathcal Z}(X)\), it factors through the
\(\mathcal Z\)-object \(X/\rho_{\mathcal Z}(X)\), so \([c][f]=0\).  If
\([h][f]=0\), write

\[
 hf:X\longrightarrow Z_0\longrightarrow W,
 \qquad Z_0\in\mathcal Z.
\]

The first map kills \(\rho_{\mathcal Z}(X)\) by definition.  Hence
\(hfj=0\) literally, and ordinary cokernel universality produces a unique
map \(\bar h:C_f\to W\) with \(\bar h c=h\).

For stable uniqueness, suppose \(\delta c\) factors through a
\(\mathcal Z\)-object.  Then \(\operatorname{im}(\delta c)\in\mathcal Z\)
by subquotient closure.  Since \(c\) is epic,
\(\operatorname{im}\delta=\operatorname{im}(\delta c)\).  Thus \(\delta\)
itself factors through its image in \(\mathcal Z\), proving uniqueness in
\(\mathcal Q\).

Propositions 3.1 and 3.2 show that \(\mathcal Q\) is preabelian.  This is a
sufficient statement tied to the onto criterion; it does not assert that
every preabelian stable quotient arises this way.

## 4. Lattice embedding and its boundary

For any nonempty family of fixed-middle theories, its fiber meet and join map
to their ambient meet and join among torsion theories in \(\mathcal Q\).
For example, any ambient lower bound has first half contained in the
intersection of the first halves; relative-orthogonal determination then
puts it below the stable image of the fiber meet.  The join statement is
dual.  Thus \(\Phi\) preserves all nonempty lattice operations among its
elements whenever these are viewed in \(\operatorname{Tor}(\mathcal Q)\).

Nullary operations need not agree: the ambient top and bottom are the two
trivial theories in (2.1), precisely the theories that need not lift.  Only
in the subquotient-closed regime is \(\Phi\) a bounded complete-lattice
isomorphism.

If \(\operatorname{Tor}(\mathcal Q)\) is known semidistributive, this
embedding gives a conditional stable-quotient proof of semidistributivity of
the fiber.  For example this works when \(\mathcal Q\) is an abelian length
category.  It is not a general proof: the DIRT argument uses the abelian
filtration formula for joins, which has no established analogue in an
arbitrary pointed or preabelian quotient.  The direct trace/reject proof in
the 10:27 and 10:35 notes bypasses this obstruction and proves complete
semidistributivity unconditionally.

## 5. An abelian quotient that strictly overcounts

Let

\[
 \mathcal C=\operatorname{mod}k(1\longrightarrow2),
 \qquad
 \mathcal Z=\operatorname{add}P_1.
\]

Killing maps through \(P_1\) leaves the two orthogonal simples \(S_1,S_2\).
Hence

\[
 \mathcal Q\simeq\operatorname{mod}(k\times k),
\]

and \(\operatorname{Tor}(\mathcal Q)\cong B_2\) has four elements.  On the
other hand the fixed-\(\mathcal Z\) fiber is the singleton

\[
 \left(
  \operatorname{add}(P_1,S_1),
  \operatorname{add}(P_1,S_2)
 \right).                                               \tag{5.1}
\]

The discrepancy is exactly predicted by Theorem 2.1: \(\mathcal Z\) is
neither submodule- nor quotient-closed.  Thus even an abelian stable quotient
does not intrinsically remember which torsion theories have ambient-compatible
inverse images.

## Literature boundary

- Campanini--Fedele's stable-quotient theorem is in
  `references/items/papers/campanini-fedele-building-pretorsion/source/main.tex`,
  lines 431--498.
- Their warning that the abelian closure descriptions fail outside the
  abelian setting is at lines 225--244 of the same source.
- FFG relative-orthogonal reconstruction is in
  `references/items/arxiv/1908.03546v2/source/main.tex`, lines 224--240.
- The DIRT filtration/join and complete-semidistributivity argument is in
  `references/items/papers/dirrt-lattice-theory-of-torsion-classes/source/main.tex`,
  lines 1373--1424.

The image characterization, onto criterion, preabelian formulas, and strict
\(A_2\) example are the new statements here.

## Proposed ledger changes

- Strengthen row 36 with the exact image of the stable embedding, the
  subquotient-closed surjectivity criterion, and the preabelian kernel/cokernel
  formulas.
- Record the \(A_2\), \(\mathcal Z=\operatorname{add}P_1\) witness showing
  that even an abelian quotient can have strictly more torsion theories than
  the fixed-middle fiber.
- Keep the guardrail that the stable quotient alone does not classify the
  fiber unless its torsion halves are checked against ambient quotient and
  submodule closure.
