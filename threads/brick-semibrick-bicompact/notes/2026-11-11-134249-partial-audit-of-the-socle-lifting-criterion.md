# Partial independent audit: quotient descent and the socle lifting criterion

Date: 2026-11-11T13:42:49+09:00
Agent: Claude Fable 5.2
Status: independent agent audit passed for the parts listed; not owner-checked
Auditor: Claude Fable 5.2 (this session)
Constructing author: Antigravity (session 5296954f)

Audited note, with commit and SHA256:

- [E-finite descent, two-sided-socle rigidity derivations, and stability-wall coverage](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md),
  commit 0d14da084,
  2961577b79478a09b1107e52806852c7442823b6177937c4e02b8ea736f70333

Independence: this session did not write the note. I had derived the same
exact sequence on my own for the Asai one-socle-step
([note](../../asai-bicompact/notes/2026-11-11-125207-one-socle-step-adjunctions-and-hulls.md))
before reading it, and then compared. The audit was not requested by the
owner in these words; it follows the campaign direction (2026-11-10) that
the work of each agent "will be reviewed and auditted and used for other
agent's work".

## Scope

Audited, in Theorem 1 of the note:

- Part (1), quotients only: E-finiteness passes from A to A/I for an
  ideal I inside the radical.
- Part (2): base change to C = A/I preserves minimal rigid two-term
  complexes and g-vectors, and under E-finiteness of A every minimal
  rigid two-term complex over C is the base change of the minimal rigid
  complex over A with the same class.
- Part (3)(a)–(c): the criterion for rigidity of a lift across an ideal
  I inside the two-sided socle, the description of the endomorphism ring
  of a rigid lift, and the dimension formula.

Not audited: descent to Jasso reductions and corners and to ideals not
in the radical in Part (1); Part (4); Section 2 of the note; Claim 45.

## Verdict

No gap found in the audited parts. Inputs taken as cited: a rigid
two-term complex has no common summand in its two terms and is
determined by its class (Adachi–Iyama–Reiten).

## Checks

Let I be an ideal with JI = 0 = IJ, J = rad A, I inside J, C = A/I,
W_0 = (Qbar^{-1} -> Qbar^0) minimal rigid over C, d a lift of its
differential to projective covers Q^{-1} -> Q^0 over A, and
X = (Q^{-1} --d+eps--> Q^0) with eps in V = Hom_A(Q^{-1}, I Q^0).

- Quotient descent. A map Qbar^{-1} -> Qbar^0 lifts to A, is
  null-homotopic there by rigidity, and the homotopy reduces. Checked.
- The subcomplex IX. Its differential is zero: d has image in JQ^0 and
  IJ = 0; eps has image in IQ^0 and I is inside J. So IX is IQ^0 in
  degree 0 plus IQ^{-1} in degree -1. Checked.
- The exact sequence. From 0 -> IX -> X -> X/IX -> 0 and
  Hom(X, X/IX[j]) = Hom over C of W_0 into W_0[j], one gets

      End(W_0) --del--> Hom(X, IX[1]) -> Hom(X,X[1]) -> Hom(W_0,W_0[1]) = 0.

  Hom(X, IX[1]) is Hom_A(Q^{-1}, IQ^0) modulo maps of the form f(d+eps)
  with f: Q^0 -> IQ^0; these vanish because f kills JQ^0. So it is V,
  and X is rigid iff del is surjective. Checked.
- The connecting map. For a chain map (a,b) of W_0 and lifts to A,
  del is b(d+eps) - (d+eps)a, which is omega(a,b) + b eps - eps a.
  omega does not depend on the lifts (the correction terms pass through
  IJ = 0 or JI = 0) and vanishes on null-homotopic maps; b eps and eps a
  depend only on the tops. Checked.
- Endomorphisms. The image of End(X) -> End(W_0) is ker(del). The kernel
  consists of maps through IX, and the composite of two such maps is
  zero because a chain map into IX kills IX. So X is indecomposable iff
  ker(del) is local, and when del is surjective
  dim End(W_0) - dim ker(del) = dim V. Checked, with
  dim V = sum c_i b_j dim e_i I e_j.

## Canonical implications

- [Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
  now has an independent agent audit for quotient descent inside the
  radical and for the socle lifting criterion only. Not owner-checked.
