# The complete resolution of the semisimple module

Date: 2026-09-14T00:04:05+09:00
Agent: /root
Status: proved/agent, with the categorical inputs source-checked below

Let A be finite-dimensional over any field k, W=DA, and assume
Ext_A^{>0}(W,A)=0. All modules are left modules. Put R=A/rad A,
H=K(Inj A), S=K_ac(Inj A), and U=K_tac(Inj A). These categories
allow arbitrary injective modules, not only finite ones.

Write j_lambda:H->S for the left adjoint of inclusion, iM for
an injective resolution of a finite module M, and

    C=j_lambda(W),       Z_M=j_lambda(iM).

The [Brown-duality note](2026-09-13-234929-the-brown-dual-and-the-compactness-gap.md)
establishes compactness of C and Z_M in S. Let L:S->U be the
left adjoint of inclusion U->S, and define

    G_M=L(Z_M).

Equivalently G_M is the complete injective resolution obtained
by applying the left adjoint H->U to iM. In contrast to the
earlier canonical acyclic complex T, G_M really is totally
acyclic. Its terms have not been shown finite-dimensional.

The result is that G_R is a compact generator of U, but under
the Tachikawa hypothesis it is compact in the larger category S
if and only if A is self-injective. In particular a hypothetical
counterexample forces a nonzero compact object of U whose
inclusion in S is not compact. This is an equivalent-strength
criterion and a necessary condition, not a proof of Tachikawa I.

## 1. Ordinary Ext is retained for arbitrary finite targets

If a finite module M satisfies Ext_A^{>0}(M,A)=0, then for every
finite N and every r>0,

    Hom_Dsg(A)(M,N[r]) ~= Ext_A^r(M,N).                       (1)

No regular Ext hypothesis on N is needed. Here is the map audit.
For projective covers P_M->M and P_N->N, a map
Omega M->Omega N, composed into P_N, extends over P_M because
Ext_A^1(M,P_N)=0. It therefore descends to a map M->N. If an
induced syzygy map factors through a projective B, extend its
first factor Omega M->B over P_M by the same vanishing and
subtract that extension. The adjusted lift vanishes on Omega M,
so M->N factors through P_N. Consequently

    stable Hom_A(M,N) -> stable Hom_A(Omega M,Omega N)

is an isomorphism. Its iteration is valid because every syzygy
of M remains in the regular Ext perpendicular.

The stabilization formula identifies the left side of (1) with
the direct limit, for m>=r, of

    stable Hom_A(Omega^m M,Omega^(m-r) N).

The preceding isomorphisms cancel all common syzygies, leaving
stable Hom_A(Omega^r M,N). Ordinary dimension shifting identifies
this with Ext_A^r(M,N): every map from Omega^r M through a
projective extends over P_(r-1), since Ext_A^r(M,A)=0.
This proves (1).

Krause's fully faithful embedding D_sg(A)->S now gives

    Hom_S(C,Z_M[r]) ~= Ext_A^r(W,M)       for r>0,             (2)
    Hom_S(C,C[r])=0                      for r>0.             (3)

Equation (3) uses the injectivity of W. Thus C is presilting.
In particular every object V of thick(C) satisfies

    Hom_S(C,V[r])=0 for all sufficiently large r.             (4)

The bound in (4) can depend on V. This assertion follows by
finite cones, shifts and summands; it does not claim a uniform
bound on the whole thick subcategory.

## 2. Localization into totally acyclic complexes

For X in S, adjunction and the injective-resolution comparison
give Hom_S(C,X[r])=H^r Hom_A(W,X). Every injective A-module is
a direct sum of finite indecomposable injectives in add(W).
Products of exact complexes of modules are exact. It follows that

    U=C^perp={X in S : Hom_S(C,X[r])=0 for every r}.           (5)

Localization at the localizing subcategory Loc(C) provides a
triangle

    V_M -> Z_M -> G_M -> V_M[1],
    V_M in Loc(C),  G_M in U.                               (6)

Since C is compact, U is closed under coproducts in S. By
adjunction G_M=L(Z_M) is compact in U. Moreover the Z_M for the
simple modules M compactly generate S: simple modules generate
D^b(mod A) by finite extensions, and their images generate the
stable derived category. If X in U is orthogonal to every
G_M[r], adjunction makes it orthogonal to every Z_M[r], whence
X=0. Thus the G_M for simple M compactly generate U, and G_R is
a single compact generator, since R contains all simple types.
These assertions about (5)--(6) and generation hold for every
finite-dimensional A, without the Tachikawa hypothesis.

## 3. The obstruction to ambient compactness

Suppose G_M is compact in S, not merely in U. The triangle (6)
then makes V_M compact in S. A compact object of S lying in
Loc(C) belongs to thick(C), by the compact-generator lemma.
Thus (4) applies to V_M. On the other hand (5)--(6) give

    Hom_S(C,V_M[r]) ~= Hom_S(C,Z_M[r]) for every r.

Together with (2), this proves

    G_M compact in S
        implies Ext_A^r(W,M)=0 for all sufficiently large r. (7)

Apply (7) to M=R. In a minimal projective resolution P of W,
all differentials of Hom_A(P,R) are zero, and P_r!=0 implies
Hom_A(P_r,R)!=0. Therefore eventual vanishing in (7) implies
pd_A W<infinity. If that dimension were d>0, minimality of the
last differential would make

    Ext_A^d(W,A)=coker(P_(d-1)* -> P_d*)

nonzero: its image lies in the radical of the nonzero finite
projective P_d*. This contradicts the hypothesis. Hence W is
projective, and A is self-injective.

Conversely, when A is self-injective, every injective is
projective, so every acyclic complex of injectives is totally
acyclic. Thus U=S, L is the identity, and G_R=Z_R is compact
in S. We have proved, under the Tachikawa hypothesis,

    A is self-injective
      iff G_R is compact in S
      iff inclusion U->S preserves compact objects.          (8)

The last implication towards the middle uses compactness of
G_R in U; the converse follows from U=S in the self-injective
case. No assertion that this inclusion always preserves
compact objects is made.

More precisely, in a hypothetical counterexample pd_A W is
infinite. If a simple M occurs in the top of P_r for infinitely
many r, then Ext_A^r(W,M) is nonzero for those r. By (7), G_M
is not compact in S, although it is compact in U. In particular
G_M is nonzero, and such a simple exists because A has only
finitely many simple types. Its nonzero totally acyclic complex
has a noninjective Gorenstein-injective cycle: if all cycles
were injective, its exact sequences would split and the complex
would be contractible.

This gives a genuinely totally acyclic object to study without
incorrectly treating T as one. It does not prove the cycle
finite-dimensional or identify G_M with a compact object of S.
Those would be additional claims requiring independent evidence.

## Sources and scope checks

Henning Krause, *The stable derived category of a noetherian
scheme*, [arXiv:math/0403526v3](https://arxiv.org/abs/math/0403526v3),
was read in references/items/arxiv/math-0403526v3/source/arxiv-source.tex.
The relevant statements apply to Mod A: it is locally noetherian
and D(Mod A) is compactly generated.

- Lines 495--571: the injective-resolution Hom comparison,
  compact generation, and the identification of compact objects.
- Lines 694--778: localization triangles, orthogonal
  localization, and adjoints preserving compactness.
- Lines 1116--1233: compact stabilization and the fully faithful
  singularity-category embedding, dense up to direct summands.
  The compact-localization theorem used there also gives
  Loc(C) intersect S^c=thick(C) for the compact object C.
- Lines 1790--1868: total acyclicity, Gorenstein-injective cycles,
  and the left adjoint defining complete injective resolutions.

These are the proved/literature inputs; (1)--(4) and (7)--(8),
including the use of the Tachikawa hypothesis, are the agent
argument above. The stabilization formula in section 1 is also
checked in Sondre Kvamme, *dZ-cluster tilting subcategories of
singularity categories*,
[arXiv:1808.03511v3](https://arxiv.org/abs/1808.03511v3), local source
references/items/arxiv/1808.03511v3/source/The_singularity_category_for_dZ-cluster_tilting_subcategories.tex,
lines 434--476. No novelty assertion is made.

The attempted direct deletion of projective-injective vertices
has not acquired the missing higher Tor vanishing identified
in Claim 4. The construction here is a different localization
of complexes; it is not a proof that the ordinary trace quotient
is homological or inherits the Tachikawa hypothesis.

## Canonical implications

Claim 8 records the complete-resolution obstruction. It does
not subsume Claim 7: T is a Brown dual outside U in any
counterexample, whereas G_R is a compact generator inside U
whose inclusion in S must lose compactness. The new condition
restricts the structure of a hypothetical counterexample, but
does not rule one out. Universal Tachikawa I remains open and
the proof goal remains active. No computation engine, data
files, manuscript edits, or additional thread were involved.
