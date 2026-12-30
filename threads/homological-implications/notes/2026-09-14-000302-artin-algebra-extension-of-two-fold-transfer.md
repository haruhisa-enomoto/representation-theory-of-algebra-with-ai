# Artin-algebra extension of the two-fold transfer

Date: 2026-09-14T00:03:02+09:00
Agent: Claude Opus 5

## Statement

Fix a commutative artinian ring R, let E be an injective envelope of R/rad R,
and put D = Hom_R(-, E). Use finitely generated right modules. For an artin
R-algebra Λ, let T_2(Λ) be the R-module of matrices

    [ Λ   DΛ ]
    [ DΛ  Λ  ]

with the matrix product in which both products of off-diagonal entries are
zero, and let e = diag(1,0), F = - ⊗_Λ eT_2(Λ).

1. T_2(Λ) is a self-injective artin R-algebra and eT_2(Λ)e = Λ.
2. F is fully faithful, and Y is projective iff FY is projective.
3. If Ext_Λ^i(X, Λ) = 0 for all i > 0, then
   Ext^n_{T_2(Λ)}(FX, FY) ≅ Ext^n_Λ(X, Y) for every Y and n ≥ 0.
4. Hence TC2 for T_2(Λ) implies ARC for Λ, and
   "TC2 for all self-injective artin R-algebras" implies
   "ARC for all artin R-algebras", with R unchanged.
5. With the classical implications below, over artin R-algebras for fixed R:
   TC2_all ⇔ ARC_all ⇔ GNC_all ⇔ AGC_all ⇔ NC_all, and TC2_all ⇒ TC1_all.

Status: proved/agent. Not independently audited beyond the manuscript review
of `paper/tachikawa-auslander-reiten/main.tex` (revision E7), which is an
exposition review, not a proof audit.

## Proof: changes from the field case

The field-case proof in the
[September 10 note](2026-09-10-163013-two-fold-trivial-extension-and-universal-nakayama-equivalences.md)
carries over with these changes.

- Idempotent induction (item 2 and the Ext comparison under Tor vanishing) is
  a statement about arbitrary rings; nothing changes.
- T_2(Λ) is the trivial extension of Λ×Λ by the (Λ×Λ)-bimodule of
  off-diagonal matrices, so it is an associative R-algebra; it is finitely
  generated over R because Λ and DΛ are.
- Self-injectivity: define the R-linear map ℓ: T_2(Λ) → E by
  ℓ(a, φ, ψ, b) = φ(1) + ψ(1). For x = (a, φ, ψ, b) and y = (a', φ', ψ', b'),
  ℓ(xy) = φ'(a) + φ(b') + ψ(a') + ψ'(b). If ℓ(xy) = 0 for all y, then
  φ = ψ = 0, and φ'(a) = 0 = ψ'(b) for all φ', ψ' in DΛ, so a = b = 0 because
  E is an injective cogenerator of R-modules. Thus x ↦ ℓ(x·-) is an injective
  right module map T_2(Λ) → D(T_2(Λ)). Both sides have the same R-length
  (D preserves length), so it is an isomorphism, and D of a projective left
  module is injective.
- Ext transport: for a resolution P by finitely generated projectives,
  D(P ⊗_Λ DΛ) ≅ Hom_Λ(P, DDΛ) ≅ Hom_Λ(P, Λ) by tensor–Hom adjunction with E
  injective; D is exact, so D Tor_i(X, DΛ) ≅ Ext^i(X, Λ). Since
  eT_2(Λ) ≅ Λ ⊕ DΛ as left Λ-modules, Tor_i(X, eT_2(Λ)) = 0 for i > 0.
- ARC ⇒ TC1 for each Λ: if Ext^i(DΛ, Λ) = 0 for i > 0, then X = DΛ satisfies
  the ARC hypothesis, so DΛ is projective; indecomposable injectives and
  indecomposable projectives are equinumerous, hence Λ is self-injective.

## Source audit for the classical implications (artin algebras)

- ARC_all ⇔ GNC_all: Auslander–Reiten, *On a generalized version of the
  Nakayama conjecture*, Proc. AMS 52 (1975), 69–74, Introduction p. 70 and
  Theorem 1.1 (pp. 71–72), stated for artin algebras in the generator form.
  Derivative `references/derived/text/auslander-reiten-generalized-nakayama-1975.txt`
  lines 60–160. Auslander–Ding–Solberg, *Liftings and weak liftings of
  modules*, J. Algebra 156 (1993), pp. 283–284 (derivative
  `references/derived/text/benson-auslander-ding-solberg-liftings-and-weak-liftings-of-modules.ocr.txt`
  lines 1205–1260), note that the generator form is equivalent to the
  Ext(M ⊕ Λ, M ⊕ Λ) = 0 form.
- GNC ⇒ AGC ⇒ NC for each algebra: Tang–Huang, arXiv:1912.10409v1,
  `source/arxiv-source.tex` lines 949–987 (§3.3), whose "Artinian algebra"
  is their Artin algebra of lines 780–782 (Corollary 3.8(5), line 1003);
  input Auslander–Reiten 1994, Corollary 5.5(b), stated for artin algebras.
- NC_all ⇒ TC2_all: Auslander–Reiten 1975, Corollary 1.2 (p. 72) and the
  following remark (derivative lines 158–179): NC holds for all artin
  algebras iff every generator-cogenerator M with Ext^i(M, M) = 0 (i ≥ 1) is
  projective. For self-injective Λ and Ext^i(X, X) = 0, M = Λ ⊕ X is such a
  generator-cogenerator. Müller 1968 (the source Auslander–Reiten cite) works
  only over fields and is not used; Tachikawa's LNM 351, §8, pp. 115–116, and
  Yamagata's handbook chapter (Theorem 3.4.3, p. 874) give the field case.

Base-ring scope: Auslander and Reiten state their results for artin algebras.
Their constructions pass between an algebra and the endomorphism algebra of a
finitely generated module, which is an artin algebra over the same R. Read
with R fixed (the owner's reading, 2026-09-14), the statements hold for all
artin R-algebras, which is what item 5 uses.

## Canonical implications

Claim 27's statement that its equivalences do not extend to arbitrary Artin
base rings is superseded: the same equivalence class holds over artin
R-algebras for each fixed commutative artinian ring R, with evidence status
proved/agent. The field statement is the case R = k.
