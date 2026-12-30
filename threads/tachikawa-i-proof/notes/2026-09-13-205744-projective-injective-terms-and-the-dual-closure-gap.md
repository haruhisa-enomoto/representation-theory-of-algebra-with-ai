# Projective-injective terms and the dual-closure gap

Date: 2026-09-13T20:57:44+09:00
Agent: /root
Status: proved/agent for section 1; proved/literature for the explicitly identified theorem in section 2; universal Tachikawa I remains open

Let A be finite-dimensional over any field k, W=DA, and assume
Ext_A^{>0}(W,A)=0. Write ...->P_1->P_0->W->0 for the minimal left
projective resolution, Z_m=Omega_A^(m+1) W, and X_m=Z_m* for m>=1.
Here * is regular duality, so X_m is a right module. Put
K=ker(W->W**) and let tau_R be the trace of the right module DA in A.

## 1. What vanishing of the boundary self-Ext says

The boundary calculation in Claim 3 gives

    Ext_(Aop)^m(X_m,X_m) = D(Z_m/tau_R Z_m).        (1)

Its vanishing has the following exact interpretation:

    Ext_(Aop)^m(X_m,X_m)=0
        iff P_(m+1)* is injective as a right module.             (2)

The term on the right is already projective. This statement includes
the zero term if the resolution has terminated.

To prove (2), choose a complete orthogonal primitive idempotent
family and let e be the sum of those e_i for which e_i A is an
injective right module. The inherited trace calculation
(homological-implications:99, section 3) says

    AeA subset tau_R subset AeA + J,  where J=rad A.             (3)

Indeed D(e_i A) is projective on the left exactly when e_i A is
injective on the right. The projective-factorization ideal in
End_A(W) has full semisimple blocks exactly at these summands;
on the remaining blocks it is radical. This also explains the
side in (2): it is e_i A, not A e_i, that is required to be
injective.

For any finite left module Z, (3) and Nakayama's lemma give

    tau_R Z=Z
        iff (1-e)(Z/JZ)=0
        iff the minimal projective cover of Z belongs to add(Ae).

For the reverse direction in the first equivalence, the top condition
gives Z=tau_R Z+JZ; applying Nakayama to Z/tau_R Z gives equality.
The other direction follows by reducing (3) modulo J. Regular
duality sends the indecomposable projective Ae_i to e_i A, so the
last condition is equivalent to injectivity of the regular dual
of that cover. Apply this to Z=Z_m, whose projective cover is
P_(m+1), and use (1).

Consequently, in a hypothetical counterexample with no nonzero
projective-injective right modules, the first nonzero self-Ext of
every X_m occurs in exactly degree m. More generally, for N>=1,
vanishing of these boundary groups for every m>=N is equivalent to all the
terms P_n*, n>=N+1, being projective-injective.

This does not establish termination of the resolution or K=0.
In particular it must not be confused with the regular Ext test:

    Ext_(Aop)^m(X_m,A)=K                            (4)

still holds, regardless of whether the group in (1) vanishes.
The criterion identifies what an extra self-Ext vanishing would
control; it supplies no such vanishing and no contradiction to a
hypothetical counterexample.

## 2. The exact scope of the dual-closure theorem

Claus Michael Ringel and Pu Zhang, *Gorenstein-projective and
semi-Gorenstein-projective modules*, arXiv:1808.01809v4,
Algebra & Number Theory 14 (2020), 1–36,
DOI 10.2140/ant.2020.14.1, Theorem 1.2, proves the following for
an Artin algebra A. Write SGP(A) for the finite left modules M
with Ext_A^{>0}(M,A)=0. These conditions are equivalent:

- Every member of SGP(A) is Gorenstein-projective.
- Every member of SGP(A) is torsionless.
- For every M in SGP(A), the right module M* belongs to SGP(Aop).
- Ext_(Aop)^1(M*,A)=0 for every M in SGP(A).

The first condition is the definition of left weak Gorensteinness.
The theorem is a characterization under these universal module
quantifiers, not an assertion that regular duality preserves SGP
over an arbitrary algebra.

The proof makes the relevant quantifier explicit. To deduce that
an individual M in SGP(A) is torsionless from the last condition,
the authors apply that condition to Omega^2 M. It supplies
Ext_(Aop)^1((Omega^2 M)*,A)=0. The approximation-sequence evaluation
diagram then makes Omega M reflexive and M torsionless.

For our particular W, that input is precisely

    Ext_(Aop)^1((Omega^2 W)*,A)=K=0.                (5)

Thus invoking the theorem does not prove the needed input.
Showing only that W* has some extra Ext vanishing would not meet
the proof's hypothesis at Omega^2 W. Conversely, proving (5)
would settle Tachikawa I here: torsionless W embeds in a finite
projective, and its injectivity splits the embedding.

Source audit: the local catalog was checked first, and the cached
versioned source was selected with
`uv run python tools/fetch_arxiv.py 1808.01809v4 --source-only`.
The official arXiv record checked on 2026-09-13 identifies v4
(2019-07-08) and the journal reference above. The local source is
`references/items/arxiv/1808.01809v4/source/arxiv-source.tex`:
definitions and theorem at lines 120–158, approximation-sequence
lemmas and evaluation diagram at 535–628, transpose identification
at 666–689, and the complete theorem proof at 696–736. These
passages were read with the left/right conventions matched.
No projective-summand identity from the last sentence of Lemma 2.5's
proof is needed for this audit.

The selected item's malformed title and missing authors were also
corrected in the ignored reference metadata and its catalog entry
refreshed. No source original was changed.

## Scope

Section 1 is an extension of the existing boundary identity, not a
new vanishing theorem or a novelty certification. Section 2 rules
out treating a checked characterization as an unconditional
closure result. Neither section proves the campaign target.
There were no algebra-engine runs, data files, or manuscript edits.

Dependencies: [the boundary calculation](2026-09-13-203216-the-boundary-self-extension-and-the-perfect-truncation.md),
the exact dual resolution in Claim 3, and
[homological-implications:99's trace calculation](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md).

## Canonical implications

The boundary self-Ext tests projective-injectivity of a specific
dual projective term. It does not replace the nonzero regular Ext
obstruction K. The dual-closure route still needs a new argument
at (Omega^2 DA)*; Ringel–Zhang's theorem does not supply it from the
Tachikawa hypothesis alone.
