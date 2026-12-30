# ENO-023 reduces to Asai's bicompact conjecture

Date: 2026-11-10T20:24:46+09:00
Agent: Claude Fable 5.2
Status: proved/agent for the reductions below; the general question stays open.
Not independently audited and not owner-checked.

## Question

[ENO-023](../QUESTIONS.md#eno-023) asks for a purely poset-theoretic
characterization of the functorially finite torsion classes inside tors A,
for a finite-dimensional algebra A over a field k.

A property of elements of tors A is called *order-theoretic* here if it is
preserved by every poset isomorphism tors A → tors B, for all A and B.
The weakest form of a positive answer is the invariance statement

(R) every poset isomorphism tors A → tors B maps ftors A onto ftors B,

where ftors denotes the functorially finite torsion classes.

## Inputs

All arXiv paths are relative to `references/items/arxiv/<version>/source/`.

1. tors A is a complete lattice, so a poset isomorphism preserves arbitrary
   joins and meets. Hence compactness and cocompactness of an element are
   order-theoretic.
2. Demonet–Iyama–Reading–Reiten–Thomas, arXiv:1711.01785v4,
   `arxiv-source.tex`, 1399–1402: T is compact in the lattice tors A if and
   only if T = T(X) for a module X, and cocompact if and only if T = ⊥X.
   Since ⊥X = ⊥F(X), this is Asai's definition: T is *bicompact* if
   T = T(M) and T^⊥ = F(N) for modules M, N.
3. Smalø's theorem, as stated in Asai, arXiv:2604.04505v1,
   `bicompact_tors1_arXiv1.tex`, 530–544: a functorially finite T equals
   Fac M and T^⊥ equals Sub N. In particular it is bicompact.
4. Asai's conjecture, same file, 260–263: every bicompact torsion class is
   functorially finite. Asai proves it for hereditary A over an
   algebraically closed field (1125–1130).
5. Demonet–Iyama–Jasso, arXiv:1503.00285v6, `content.tex`, 505–527:
   if T is functorially finite and S ⊊ T is any torsion class, there is a
   functorially finite T' with T ⊋ T' ⊇ S; dually for T ⊊ S.

Input 5 gives: **every lower or upper cover in tors A of a functorially
finite class is functorially finite.** Indeed, if L ⋖ T, apply it to S = L;
the resulting T' satisfies T ⊋ T' ⊇ L, so T' = L.

## Proposition 1: a conditional characterization

If Asai's conjecture holds for A, then

    T is functorially finite  ⟺  T is compact and cocompact in tors A.

The right side is order-theoretic by input 1. The forward implication is
input 3 and always holds.

This is unconditional in every class where the conjecture is known:

- brick-finite algebras (tors A is finite and every class is functorially
  finite);
- hereditary algebras over algebraically closed fields (Asai, input 4);
- gentle algebras over any field
  ([brick-semibrick-bicompact:116](../../brick-semibrick-bicompact/CLAIMS.md#116-asais-conjecture-holds-for-all-finite-dimensional-gentle-algebras));
- radical-square-zero algebras, k algebraically closed (same catalog, 117);
- forms of geometrically irreducible algebras, any field (118);
- piecewise-hereditary algebras, k algebraically closed (122);
- tame algebras, k algebraically closed (123).

By claim 88 of that catalog, the conjecture for A ⊗ L with L/k algebraic
implies it for A, so the algebraically closed hypotheses can be tested after
scalar extension. The thread claims are proved/agent.

## Proposition 2: transfer along poset isomorphisms

Let φ: tors A → tors B be a poset isomorphism.

1. φ(ftors A) consists of bicompact classes of B.
2. If Asai's conjecture holds for B, then φ(ftors A) ⊆ ftors B.
3. If it holds for A and B, then φ(ftors A) = ftors B.

Proof. A functorially finite class is bicompact, and φ preserves
bicompactness. This gives 1, and 2 follows. For 3 apply 2 to φ and φ⁻¹.

So (R) holds for all pairs of algebras in the classes listed above. A
failure of (R) needs a bicompact class that is not functorially finite,
that is, a counterexample to Asai's conjecture.

## Proposition 3: what a counterexample to (R) must look like

Call a *Hasse component* a connected component of the undirected cover
graph of tors A. By the consequence of input 5, each Hasse component
consists entirely of functorially finite classes or contains none.

Suppose φ: tors A → tors B is a poset isomorphism, T is functorially
finite, and φ(T) is not. Then the Hasse component of φ(T) in tors B

- consists of bicompact classes, none of them functorially finite;
- does not contain 0 or mod B.

Proof. The component C of T consists of functorially finite, hence
bicompact, classes. φ maps C onto the component of φ(T) and preserves
bicompactness. That component contains the non-functorially-finite φ(T), so
it contains no functorially finite class. Since 0 and mod B are
functorially finite, they are not in it.

Consequences.

1. **Unconditional recognition of the reachable part.** The classes joined
   to 0 or to mod A by a finite path of covers are functorially finite, and
   this set is order-theoretic. So (R) holds on these two components with
   no hypothesis. If the support τ-tilting exchange graph of A is connected
   to A or 0, this recognizes all of ftors A.
2. **A weaker sufficient statement.** Let (C') say: no Hasse component of
   tors A consists entirely of bicompact, non-functorially-finite classes.
   Asai's conjecture implies (C'). If (C') holds for A, then

       T is functorially finite  ⟺  every class in the Hasse component
                                     of T is bicompact,

   and the right side is order-theoretic. If (C') holds for all algebras,
   (R) holds. So ENO-023 needs only (C'), not the full conjecture.

Proof of 2. The forward implication is the first bullet above. Conversely,
if the component of T is all bicompact and T is not functorially finite,
the component has no functorially finite class, contradicting (C').

## Scope and what is not claimed

- No general answer to ENO-023 is proved. The open part is exactly the
  algebras for which neither Asai's conjecture nor (C') is known; all are
  wild over the algebraic closure.
- A counterexample to Asai's conjecture would not by itself answer ENO-023
  negatively: another order-theoretic property might still work, and
  Proposition 3 shows (R) needs a whole bicompact component matched with
  a functorially finite one.
- (C') was not proved in any new class here. A bicompact class whose lower
  covers end at a class with no lower cover reaches 0, since a bicompact
  class is generated by its lower labels
  ([brick-semibrick-bicompact:76](../../brick-semibrick-bicompact/CLAIMS.md#76-asais-conjecture-is-a-canonical-semibrick-pair-thick-generation-problem));
  so a counterexample component to (C') has infinite descending and
  ascending cover paths from each of its elements.
- By [brick-semibrick-bicompact:74](../../brick-semibrick-bicompact/CLAIMS.md#74-asais-conjecture-is-a-finite-simple-two-sided-hrs-heart-length-problem),
  the remaining problem is whether an HRS heart with finitely many simples,
  in which every nonzero object has a simple subobject and a simple
  quotient, is a length category. Proof work on it belongs to that thread.

## Literature check

One web search on 10 November 2026 for an order-theoretic characterization
of functorially finite torsion classes returned Asai's preprint as the only
direct proposal and no resolution of it. This is a bounded check, not a
novelty audit.

## Canonical implications

ENO-023 stays open in general. Its status entry now records the
characterization "functorially finite = bicompact" in the classes above,
the reduction to Asai's conjecture, and the weaker sufficient statement
(C'). New claim 34 in this thread's catalog.
