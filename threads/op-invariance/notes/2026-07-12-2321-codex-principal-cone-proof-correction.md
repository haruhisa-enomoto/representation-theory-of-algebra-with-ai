Date: 2026-07-12 23:21 JST
Agent: codex
Type: correction

# Correction and source-tight proof of the principal-cone criterion

This note corrects one step in
`2026-07-12-2317-codex-principal-cone-green-wall-criterion.md` while leaving
Theorem PC and the rest of that note intact.

## 1. The correction

Section 2 of the earlier note said that evaluating the factor tau-sequence at
`A` immediately gives the Euler equality

```text
Phi_bar_D^T y = alpha_D.
```

Before strictness is known, this is too quick: the representable complex is
exact at its last two terms, but the leftmost map can have a kernel.  Thus the
alternating dimension equality has a possible extra kernel term.  The proof
must first import strictness from right rejectivity, rather than derive
strictness from that premature equality.

## 2. Repaired forward implication of (PC-Q)

Assume `K=V minus D` is quotient-closed.

1. By Iyama's rejective dictionary, `add K` is right rejective.  The
   one-sided extraction from tau-Categories II gives that the finite factor
   `Cbar_D=(mod A)/[add K]` is right strict.  Since its radical is nilpotent,
   right strictness is strictness by tau-Categories I, 7.4.  The exact source
   passages and the side-separation proof are recorded in
   `2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md`, section 2:
   tau-Categories II lines 1230--1293 and 1478--1504, followed by
   tau-Categories I lines 1454--1479.
2. The zero-middle anomaly cannot occur: if `x,tau x in D` but the whole
   middle of the ambient mesh at `x` lies in `K`, then the factor ladder of
   `x` is `x,0,0,...` and never reaches an original deleted projective.
   The independently audited ladder coverage law contradicts
   quotient-closedness.  Hence the factor plus mesh matrix is the ambient
   principal block `M_D`.
3. In the now strict artinian factor, Iyama's Theorem XDC(1)
   (`TAU4new.tex`, lines 882--896) gives

   ```text
   M_D^(-T) alpha_D
     = sum_(p in P intersect D) alpha_p l_p,
   l_p(w)=length_(Cbar_D(p,p)) Cbar_D(p,w).                       (2.1)
   ```

   The factor-Hom/trace identity says quotient-closedness is exactly that
   every `w in D` is hit by one of these old projectives.  Therefore every
   coordinate of (2.1) is positive.  The same theorem makes `M_D`
   invertible.

This proves the forward implication without the unsupported Euler step.

## 3. Converse remains valid

Assume `M_D` is invertible and `y=M_D^(-T)alpha_D>0`.  Positivity excludes a
zero-middle internal tau-pair, since its coordinate equation would be
`y_x+y_(tau x)=0`.  Hence `M_D` is the actual factor mesh matrix and `y` is a
positive right additive function.  Theorem XBA (`TAU4new.tex`, lines
451--470) makes the factor strict.  Theorem XDC(1) then gives the exact
Hom-length expansion (2.1), so positivity forces old-projective Hom coverage;
the factor-Hom identity gives quotient-closedness.  The opposite-category
argument proves (PC-S).

Artinianness is automatic throughout: the factor has finitely many objects
and finite-dimensional Hom spaces, so the endomorphism ring of its additive
generator is finite-dimensional.

## 4. Determinant refinement of the abstract obstruction

In the abstract matrix (4.1) of the earlier note, **every** principal
determinant is `1`.  Consequently adjoining `det Phi[D,D]` as a statistic
does not repair the failure: the determinant-refined profiles are still

```text
Q: (1,2,2,2,1),               S: (1,2,3,1,1),
```

entirely in determinant degree `1`.

The first exact missing axiom is the AR mesh condition

```text
Phi = 1-Theta+Tau,
(Phi^(-T)Phi)e_x=e_(tau x) for every nonprojective x.             (4.1)
```

For a module category there is the additional boundary/Nakayama
realizability condition

```text
(Phi Phi^(-T))e_p=e_(nu p) for every projective p.                (4.2)
```

The abstract counterexample already violates (4.1): a would-be projective
column has a positive off-diagonal entry, and the would-be nonprojective
columns of `Phi^(-T)Phi` are not tau unit columns.  Therefore it separates
generic positive/principally-unimodular Green matrices from AR mesh matrices;
it does not decide whether (4.1) alone, or (4.1) plus (4.2), is the ultimate
minimal sufficient axiom.

## Proposed ledger changes

None.  If Theorem PC is later recorded, cite this correction together with
the original note and use sections 2--3 here as the certified proof.
