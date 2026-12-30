# Claim-catalog curation: magnitude of module categories

Date: 2026-10-07T07:53:47+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

The owner asked to refactor oversized thread records. The catalog changes
from 135 chronological entries (about 4,980 lines) to 47 entries in four
groups: the main theorem and its proof components, exact surplus identities,
magnitude beyond Conjecture A, and the set-aside Dynkin direction. No
mathematical meaning, evidence status, or owner direction changes.

## Curation decisions

- Put Conjecture A (former 21) first, followed by the components used in its
  proofs.
- Keep exact general identities and reformulations even when their sign
  route stalled, since they hold for every representation-finite algebra.
- Remove proof-internal steps of the earlier directed-deletion route
  (former 4–6, 8), now superseded by the current proof of Claims 4–5.
- Remove the route steps of the paused cover-free campaign (former 23–25,
  27–29, 31–65, 67–93, 95–109): charge anchors, factor orders, Hall
  criteria, strips, forks, escape forests, leaks, censuses, and refuted
  route statements. They support only that paused route. Former 30
  (terminal mono–epi form), 22 and 26 (one-socle formula and thin
  monotonicity), 66 (Auslander-algebra Ext form) and 94 (nonstandard
  family) remain because they are exact general results.
- Former 92's consequence (special biseriality lifts through rejection) now
  follows from Claim 1, since rejection preserves magnitude and rank.
- Former 98 records classical quiver facts used only by the paused route.
- Compact six entries over 60 lines (former 18, 28, 76, 89, 92, 95) by
  removal or reformatting; former 18 is kept as Claim 16. Census counts,
  witnesses and verification detail were moved out of the statuses of former
  111 and 114 (now 22 and 25); they remain in the linked evidence.
- Dependencies now name current catalog claims only. Former 26's
  dependencies on former 23–25 became evidence links in Claim 19.
- The Lean formalization thread is added as an evidence pointer for Claim 1;
  the status is unchanged.

Historical notes, results and `ACTIVE.md`/`CAMPAIGN.md` keep the former
numbering; this table resolves it. The pre-curation catalog is also in Git.

## Old-to-current claim coordinates

| Former claim | Current claim or disposition |
|---|---|
| 1 | 2. Top--socle weighted mesh formulas |
| 2 | 3. Unit two-sided additive length equations |
| 3 | 4. Thin-peak tau-factor primitive-idempotent deletion formula |
| 4 | removed: proof-internal step of the earlier directed-deletion route; the current proof is Claims 4-5 |
| 5 | removed: subsumed by Claims 4 and 5 (the identity Delta = epsilon + c - r) |
| 6 | removed: proof-internal step of the earlier directed-deletion route; the current proof is Claims 4-5 |
| 7 | removed: cautionary certificate; recorded in the ledger's corrections with its note |
| 8 | removed: proof-internal step of the earlier directed-deletion route; the current proof is Claims 4-5 |
| 9 | 5. Representation-directed primitive-deletion monotonicity |
| 10 | 6. Directed zero surplus forces multiplicity-free modules |
| 11 | 10. General deletion and port-graph Euler formulas |
| 12 | 11. Normalized arrow-orbit decomposition |
| 13 | 9. Eta-ladder first-Betti reduction |
| 14 | 8. The representation-finite self-injective case |
| 15 | 12. Signed separated Gram form |
| 16 | 14. Primitive-deletion Schur pairing |
| 17 | 15. Rejective factor-category Euler pairing |
| 18 | 16. Fac-shelling Schur curvature and exchange |
| 19 | 17. Fac-cover right-approximation count and rank guard |
| 20 | 7. Covering reduction by averaging deletion orders |
| 21 | 1. Børve--Horiatakis--Kalck Conjecture A |
| 22 | 18. One-socle Schur correction, compensation, and boundary charges |
| 23 | removed: intermediate one-socle step; cited as evidence of Claim 19 |
| 24 | removed: intermediate one-socle step; cited as evidence of Claim 19 |
| 25 | removed: intermediate one-socle step; cited as evidence of Claim 19 |
| 26 | 19. Thin one-socle quotients are magnitude-monotone |
| 27 | removed: thick one-socle route step of the paused cover-free program |
| 28 | removed: thick one-socle route step of the paused cover-free program |
| 29 | removed: thick one-socle route step of the paused cover-free program |
| 30 | 20. Terminal mono--epi balance and finite degree strands |
| 31 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 32 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 33 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 34 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 35 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 36 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 37 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 38 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 39 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 40 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 41 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 42 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 43 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 44 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 45 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 46 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 47 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 48 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 49 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 50 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 51 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 52 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 53 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 54 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 55 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 56 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 57 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 58 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 59 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 60 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 61 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 62 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 63 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 64 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 65 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 66 | 13. Classical-Auslander Ext reformulation |
| 67 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 68 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 69 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 70 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 71 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 72 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 73 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 74 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 75 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 76 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 77 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 78 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 79 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 80 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 81 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 82 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 83 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 84 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 85 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 86 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 87 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 88 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 89 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 90 | removed: refuted route statement of the paused cover-free campaign |
| 91 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 92 | removed: cover-free equality lift through rejection; its consequence is subsumed by Claim 1 with rejection invariance of magnitude and rank |
| 93 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 94 | 29. Nonstandard algebras with excess requiring every vertex |
| 95 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 96 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 97 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 98 | removed: classical quiver facts used only by the paused cover-free route |
| 99 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 100 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 101 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 102 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 103 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 104 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 105 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 106 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 107 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 108 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 109 | removed: route step of the paused cover-free campaign (terminal inequality) |
| 110 | 21. Valued Auslander--Reiten count over an arbitrary field |
| 111 | 22. Magnitude of hereditary module categories over any field |
| 112 | 23. Local and colocal type give equality over any field |
| 113 | 24. Generalized Conjecture A over arbitrary fields |
| 114 | 25. Recollement superadditivity and local monotonicity |
| 115 | 26. Finite Galois coverings multiply magnitude |
| 116 | 27. `mod eAe` is a full subcategory of `mod A` |
| 117 | 28. Vertex-support invariance, positive coefficients, and node splitting |
| 118 | 30. Directed excess bounds vertex deletions and disjoint nonthin supports |
| 119 | 31. Nonnegative vertex-support coefficients in general |
| 120 | 32. Augmented magnitude homology and its vertex-support quotients |
| 121 | 33. Magnitude and Hom reconstruction for finite tau-categories |
| 122 | 34. Magnitude of finite triangulated categories and stabilization |
| 123 | 35. Monomial Auslander-regular magnitude detects Nakayama algebras |
| 124 | 36. Ambient-simple lower bound for finite hereditary torsionfree classes |
| 125 | 37. Nakayama torsionfree classes attain the ambient-simple bound |
| 126 | 38. The directed one-simple torsionfree bound |
| 127 | 39. Serre-localization defect and preservation of indecomposables |
| 128 | 40. Tau-sequences under Serre localization |
| 129 | 41. Serre subcategories, additive quotients, and almost split restriction |
| 130 | 42. AR statistics and almost split sequences in general graded intervals |
| 131 | 43. Magnitude of representation-finite poset subspace categories |
| 132 | 44. Compensation under separated extension supports |
| 133 | 45. Head and socle defects under Serre restriction |
| 134 | 46. Magnitude extremum in the D4 derived class |
| 135 | 47. Nonhereditary hereditary-value representatives in D5 and E6 |

## Removed entries, verbatim

Each entry below is the complete former text. Links are relative to the
thread root; from this note, prefix `../` to resolve them.

### 4. Primitive-factor boundary injections and Nakayama overlap

Status: proved/agent

Statement: Under the hypotheses and notation of Claim 3, split the crossing
arrows into `X_in={M->Y | M in B, Y in H_E}` and
`X_out={Y->M | Y in H_E, M in B}`. There are canonical injections

```text
X_in  -> Proj(H_E)-{P(E)},   (M->Y) |-> tau^-(M),
X_out -> Inj(H_E)-{Q(E)},    (Y->M) |-> tau(M).
```

Iyama's Nakayama map is a bijection from the second target to the first.
If `m_E` is the intersection size of the two images after this
identification, then

```text
x_E=|X_in|+|X_out| <= p_E-1+m_E,
delta_E=p_E-1+c_E-x_E >= c_E-m_E.
```

Thus the directed boundary lemma is reduced to `m_E<=c_E`.

Evidence:

[`2026-08-23-115324-iyama-incidence-hammock-free-repair.md`](notes/2026-08-23-115324-iyama-incidence-hammock-free-repair.md)

[`2026-08-23-135659-hammock-free-zero-end-boundary.md`](notes/2026-08-23-135659-hammock-free-zero-end-boundary.md)

[`2026-08-23-135809-independent-zero-end-boundary-audit.md`](notes/2026-08-23-135809-independent-zero-end-boundary-audit.md)

Dependencies: Claim 3.

### 5. Rejection arrow--mesh correction

Status: proved/agent

Statement: Under the hypotheses and notation of Claim 3, let `r_E` be the
number of meshes in the Auslander--Reiten quiver of `B=A/AeA` which are not
already meshes of `A` supported in the complement of `H_E`. Then

```text
r_E=x_E-(p_E-1),                 delta_E=c_E-r_E.
```

If `D` is the Hom-dimension matrix of `A-mod`, `K=D^(-1)`, and the
indecomposables are ordered as the complement followed by `H_E`, then the
mesh matrix of `B-mod` and its correction are

```text
K^B=K_BB-K_BH(K_HH)^(-1)K_HB,
C_E=K_BB-K^B=K_BH(K_HH)^(-1)K_HB,
```

and the sum of the entries of `C_E` is `c_E-r_E`. Thus the exact directed
boundary problem is that primitive rejection creates at least as many new
arrows as new meshes. Claim 4's overlap satisfies `r_E<=m_E`, so `m_E<=c_E`
is a sufficient strengthening, not the exact frontier without a slot-coverage
proof.

Evidence:

[`2026-08-21-052925-rejection-arrow-mesh-correction.md`](notes/2026-08-21-052925-rejection-arrow-mesh-correction.md)

Dependencies: Claims 3--4.

### 6. Rejection-adjoint boundary-gradient formulas

Status: proved/agent

Statement: Under the hypotheses and notation of Claims 3--5, work with left
modules and let
`L(X)=X/(AeA)X` and `R(X)={x in X | (AeA)x=0}` be the left and right
adjoints to the inclusion of `B=A/AeA` modules into `A` modules.  Put
`lambda(X)=|L(X)|_oplus` and `rho(X)=|R(X)|_oplus`, counting indecomposable
direct summands with multiplicity.  For the crossing-arrow sets

```text
X_in ={M->Y | M in B, Y in H_E},
X_out={Y->M | Y in H_E, M in B},
```

the exact rejection defect has the dual expressions

```text
c_E-r_E
 =sum_{M->Y in X_in}(lambda(Y)-lambda(tau_A^-(M)))
 =sum_{Y->M in X_out}(rho(Y)-rho(tau_A(M))).
```

Evidence:

[`2026-08-21-061441-rejection-adjoint-boundary-gradient.md`](notes/2026-08-21-061441-rejection-adjoint-boundary-gradient.md)

Dependencies: Claims 3--5.

### 7. Iyama XDE(3) terminal-rejection certificate

Status: verified-computationally

Statement: Over `GF(2)`, the complete AR quiver of Iyama IV, Example XDE(3),
has `(N,A,E,n,S,PI,beta)=(20,34,18,2,2,2,3)`.  Drozd--Kirichenko rejection
of its two nonsimple projective--injectives, in either order, gives the same
terminal translation quiver with
`(N,A,E,n,S,PI,beta)=(18,30,16,2,2,0,3)`.  This terminal quiver remains
cyclic.  Its stable part has tree class `A4`, four tau-orbits of length three,
and AR Euler characteristic six; its transient raw surplus is eight and its
twelve attachment arrows leave total surplus two.  Thus terminal absence of
projective--injectives does not imply directedness or special biseriality.

Evidence:

[`2026-08-21-083713-iyama-terminal-rejection-obstruction.md`](notes/2026-08-21-083713-iyama-terminal-rejection-obstruction.md)

Dependencies: none.

### 8. Relative source maps and correction-component obstruction

Status: proved/agent

Statement: Under the hypotheses and notation of Claims 3--6, the subcategory
`B-mod` is the torsion-free class for the idempotent torsion pair determined by
`J=AeA`.  Ringel--Vossieck's relative Auslander--Reiten theorem implies that
applying `L(X)=X/JX` to an ambient source map gives the minimal `B`-source map
without cancellation.  Hence, sourcewise along an entering arrow `M->Y`,
with `p=tau_A^-(M)`,

```text
c_M=lambda(Y),                 r_M=lambda(p) in {0,1},
```

where `c_M` is the number of new quotient irreducibles starting at `M` and
`r_M` is the indicator of a new quotient mesh starting there.  Consequently

```text
c_E=sum_(M->Y in X_in) lambda(Y),
r_E=sum_(M->Y in X_in) lambda(tau_A^-(M)),
```

with the dual formulas using `rho` on the leaving boundary.

Moreover, form the bipartite support graph of the Schur correction, with
positive edges the new quotient arrows and negative edges the new quotient
meshes.  The negative edges form a matching.  Any connected component with
strictly more negative than positive edges is necessarily a tree of defect
`-1`: its negative edges form a perfect matching and its positive edges are
the remaining unit-multiplicity tree edges.  Thus a component with a
nonperfect negative matching has nonnegative arrow--mesh defect.

Evidence:

[`2026-08-21-092424-relative-source-maps-and-correction-components.md`](notes/2026-08-21-092424-relative-source-maps-and-correction-components.md)

Dependencies: Claims 3--6.

### 23. One-socle factor hammock excess and boundary Hall differences

Status: proved/agent

Statement: Under Claim 22's hypotheses, let
`Q=(A-mod)/[B-mod]`, let `P_Q,I_Q` be its projective and injective
vertices, and put `d_X=dim_k Xw` and `z=d-1_D`.  If `B^+`, respectively
`B^-`, is the multiset of ambient AR arrows from `C=ind B` to `D`,
respectively from `D` to `C`, then

```text
sum_(R in P_Q)d_R=sum_(Y->X in B^+)d_X,
sum_(R in I_Q)d_R=sum_(X->Y in B^-)d_X.
```

Writing

```text
E_P=sum_(R in P_Q)(d_R-1),       E_+=sum_(Y->X in B^+)(d_X-1),
E_I=sum_(R in I_Q)(d_R-1),       E_-=sum_(X->Y in B^-)(d_X-1),
```

the factor terms in Claim 22 have the exact forms

```text
q-a=e^+(Q,d)+E_+,
e^+(Q,d)=q-1-E_P
        =sum_(X in D)(d_X-1)(indeg_D(X)-2),

q-b=e^-(Q,d)+E_-,
e^-(Q,d)=q-1-E_I
        =sum_(X in D)(d_X-1)(outdeg_D(X)-2).
```

Equivalently,

```text
q-a=2|D|-1-#{ambient AR arrows with target in D},
q-b=2|D|-1-#{ambient AR arrows with source in D}.
```

Let `E^+=P_Q\{P_i}` and `E^-=I_Q\{I_j}`.  The correction terms are the
exact weighted boundary differences

```text
sigma-b=sum_(X->Y in B^-)rho_X-sum_(X in E^-)rho_X,
sigma-a=sum_(Y->X in B^+)lambda_X-sum_(X in E^+)lambda_X.
```

Thus nonnegativity of `e^+` (or dually `e^-`) and the corresponding
boundary Hall difference is sufficient for one-socle quotient
monotonicity.  No sign assertion for these terms is included.

Evidence:

[`2026-08-22-070243-one-socle-factor-hammock-excess.md`](notes/2026-08-22-070243-one-socle-factor-hammock-excess.md)

Dependencies: Claim 22.

### 24. Rank-one frames and the incidence core of a one-socle factor

Status: proved/agent

Statement: Under Claim 22's hypotheses, put `F(X)=Xw`, `d_X=dim_k Xw`,
and let `D_1={R in D : d_R=1}`.  For every `X in D`, with `d=d_X`, there
are `R_1,...,R_d,S_1,...,S_d in D_1` and exact sequences in `A-mod`

```text
0 -> K_X -> direct_sum_r R_r -> X -> C_X -> 0,
0 -> K'_X -> X -> direct_sum_r S_r -> C'_X -> 0,
```

such that all four end terms are annihilated by `w`, and both middle maps
induce isomorphisms on `w`-images.  Every line in `Xw` can be realized by a
monomorphism from an object of `D_1`, and dually every hyperplane is realized
by an epimorphism to an object of `D_1`.

Moreover, the full subcategory of `Q=(A-mod)/[B-mod]` on `D_1` is the
`k`-linear incidence category of a finite bounded poset, with least element
`P_i` and greatest element `I_j`.  No splitting of the displayed five-term
sequences in `Q`, and no sign in Claim 23, is asserted.

Evidence:

[`2026-08-29-073820-one-socle-rank-one-frames.md`](notes/2026-08-29-073820-one-socle-rank-one-frames.md)

Dependencies: Claim 22.

### 25. Reduced projective--injective class and the thin-factor excess

Status: proved/agent

Statement: Under Claim 22's hypotheses, the faithful functor
`F=Q(P_i,-)=D Q(-,I_j)` is an indecomposable projective--injective module
over the factor category `Q`.  It has simple top `S_(P_i)`, simple socle
`S_(I_j)`, and composition multiplicities

```text
[F:S_X]=d_X=dim_k Xw.
```

For `T_D=direct_sum_(X in D)S_X` and `z=d-1_D`, one has

```text
[F]-[T_D]=sum_X z_X[S_X],
<F-T_D,F-T_D>_Q=z^T K_D z=q-1.
```

If `d_X=1` for every `X`, then Claim 24 identifies all of `Q` with the
incidence category of a bounded poset.  Its total Mobius sum is `q=1`, and
therefore

```text
e^+(Q,d)=e^-(Q,d)=0,             q-a=q-b=0.
```

Thus only the correction-side Hall-dominance sign remains in a thin
one-socle factor.  No sign is asserted in the thick case.

Evidence:

[`2026-08-29-082206-thin-factor-and-reduced-pi-class.md`](notes/2026-08-29-082206-thin-factor-and-reduced-pi-class.md)

Dependencies: Claims 22--24.

### 27. Canonical perfect quotient and grade--Coxeter recurrence

Status: proved/agent

Statement: Under Claim 22's hypotheses, let `Gamma` be the basic algebra of
covariant functors on the one-socle factor `Q`, with simple, projective, and
injective functors `S_X,P_X,I_X`.  Assume the sincere projective--injective
brick `F=P_P=I_I` is non-simple, as in every thick factor, and put

```text
C=F/S_I,                         c=[C]=d-e_I.
```

Then `C` is an exceptional 1-perfect brick and, for the campaign's Coxeter
convention,

```text
pd C=grade C=1,                  End(C)=k,
Ext^1(C,C)=0,                    c^T K c=1,
tau_1 C=rad F,                   Phi c=d-e_P.
```

The functor algebra is diagonal Auslander regular of global dimension at
most two, with grade blocks

```text
G_0={I},                         G_1=Inj(Q)\{I},
G_2=ind(Q)\Inj(Q).
```

Let `pi` be its grade permutation.  There are nonnegative integers `a_jr`
such that the minimal injective coresolutions are

```text
0 -> P_(pi(r)) -> F^(d_(pi(r))) -> I_r -> 0              (r in G_1),

0 -> P_(pi(j)) -> F^(d_(pi(j)))
  -> direct_sum_(r in G_1) I_r^(a_jr) -> I_j -> 0        (j in G_2),
```

and hence

```text
d_(pi(r))=d_r,
sum_(r in G_1) a_jr d_r=d_j+d_(pi(j)).
```

Equivalently, after ordering grades `2,1,0`, these coresolutions give the
upper factor in the Coxeter Bruhat decomposition.  No sign for the thick
generalized excess or boundary correction is included.

Evidence:

[`2026-08-29-122120-auslander-perfect-quotient-and-grade-recurrence.md`](notes/2026-08-29-122120-auslander-perfect-quotient-and-grade-recurrence.md)

Dependencies: Claims 22--25; Iyama's diagonal minimal realization; the
Auslander--Gorenstein endpoint multiplicity-one theorem.

### 28. Grade-dual filtration of the reduced one-socle module

Status: proved/agent

Statement: Under Claim 27's hypotheses, let `T_x` denote the simple right
`Gamma`-module at `x`.  For `r in G_1` and `j in G_2`, put

```text
L_r=Ext^1_Gamma(S_r,Gamma),       L_j=Ext^2_Gamma(S_j,Gamma).
```

Then `L_j=T_(pi(j))`, and there are exact sequences

```text
0 -> T_(pi(r)) -> L_r -> V_r -> 0,
[V_r]=sum_(j in G_2) a_jr[T_(pi(j))],
s.grade(V_r)>=2.
```

For the actual semisimple module `Z=direct_sum_x S_x^(z_x)`, define

```text
R_z=direct_sum_r T_(pi(r))^(z_r),
V_z=direct_sum_r V_r^(z_r),
J_z=direct_sum_j T_(pi(j))^(z_j).
```

There is an exact sequence

```text
0 -> R_z -> direct_sum_r L_r^(z_r) -> V_z -> 0,
length(R_z)=E_I.
```

Up to overall sign, the derived grade-dual class of `Z` is

```text
u=[R_z]+[V_z]-[J_z]=Phi z,
u_(pi(r))=z_r,
u_(pi(j))=sum_r a_jr z_r-z_j
         =z_(pi(j))+2-sum_r a_jr.
```

Consequently the open generalized-excess inequality is exactly

```text
q_(Gamma^op)([R_z]+[V_z]-[J_z])>=length(R_z).
```

The canonical exceptional 1-perfect brick `C=F/S_I` is pure of grade one,
and `Z` lies in its right perpendicular category:

```text
Hom_Gamma(C,Z)=Ext^1_Gamma(C,Z)=0.
```

No nonnegativity of the virtual class `[R_z]+[V_z]-[J_z]`, and no sign for
the displayed Euler form, is asserted.

Evidence:

[`2026-08-29-132601-grade-dual-filtration-and-cross-cycle-obstruction.md`](notes/2026-08-29-132601-grade-dual-filtration-and-cross-cycle-obstruction.md)

Dependencies: Claim 27; Iyama's grade-duality theorem and the exact
grade-one/grade-two coresolutions.

### 29. Grade-permutation cyclewise positivity is false

Status: verified-computationally

Statement: Over `GF(2)`, in the one-socle factor

```text
S5_11.12.32_rad3,                 w=c,
```

the 38 vertices form two cycles under Claim 27's grade permutation.  For a
cycle `Omega`, put

```text
q_Omega=sum_(x in Omega) z_x(Kz)_x,
E_Omega=sum_(r in Omega intersect G_1)z_r.
```

The two exact pairs `(E_Omega,q_Omega)` are

```text
(1,-1) on the cycle of length 22,
(3, 6) on the cycle of length 16.
```

Thus `q_Omega>=E_Omega` fails on one cycle although globally
`(E_I,q(z))=(4,5)`.  The symmetric factor `S5_11.21.23_rad3, w=c` has the
same profile.  Any proof of the generalized excess that treats grade cycles
independently is therefore invalid; the cross-cycle modules `V_r` of Claim 28
are load-bearing.

Evidence:

[`2026-08-29-132601-grade-dual-filtration-and-cross-cycle-obstruction.md`](notes/2026-08-29-132601-grade-dual-filtration-and-cross-cycle-obstruction.md)

Dependencies: Claim 27 and the exact QPA factor computation recorded in the
evidence note.

### 31. Kernel--cokernel charge anchors and factor order

Status: proved/agent

Statement: Let `f:M->N` be an irreducible map between indecomposable modules
over an Artin algebra.

If `f` is epi with kernel `K`, then `K` is indecomposable.  If `K` is
nonsimple, the almost-split sequence starting at `K` has one indecomposable
middle summand.  If that sequence has more than one indecomposable middle
summand, then `K` is simple and
torsionless, and the kernel inclusion `K->M` factors through a projective
module.  Dually, if `f` is mono with cokernel `C`, then `C` is indecomposable;
if `C` is nonsimple, the almost-split sequence ending at `C` has one
indecomposable middle summand; and otherwise `C` is simple and cotorsionless
and the quotient map
`N->C` factors through an injective module.

For a fixed indecomposable epi charge `K`, all kernel inclusions of
irreducible epis with kernel `K` are totally ordered, up to isomorphism, by
factorization.  Dually, for a fixed indecomposable mono charge `C`, all
quotient maps arising from irreducible monos with cokernel `C` are totally
ordered up to isomorphism.  Opposite fixed-charge occurrences at a two-arm
mesh are comparable in these orders.  No assertion is made that they are
consecutive, that a three-arm occurrence is order-extremal, or that simple
factorized charges are in bijection with boundary arrows.

Evidence:

[`2026-08-29-190009-charge-anchors-and-factor-order.md`](notes/2026-08-29-190009-charge-anchors-and-factor-order.md)

Dependencies: Krause's kernel theorem, its Proposition 1.1 and Corollary 3.4,
and their duals; the irreducible-map kernel/cokernel criterion.

### 32. Two-arm smoothings are factor-order covers

Status: proved/agent

Statement: In an almost-split sequence

```text
0 -> A -> B_1 direct_sum B_2 -> C -> 0
```

with indecomposable middle summands, suppose two opposite component maps are
epimorphisms.  Identify their kernels through the bicartesian mesh square.
The two resulting kernel inclusions are consecutive in the total
factorization order of Claim 31: no inequivalent exact sequence with an
irreducible epi between indecomposables and the same kernel lies strictly
between them.  Dually, opposite monomorphisms at a two-arm mesh are
consecutive in the factor order of quotient maps with their fixed cokernel.

Moreover, whenever the almost-split sequence starting at a charge `K`, or
ending at a charge `C`, has one indecomposable middle summand, its canonical
kernel inclusion, respectively cokernel quotient, is an extremum of the
corresponding factor order.

No assertion is made that every three-arm incidence is extremal.  At the
arbitrary-Artin level this is false without first removing the boundary
labels.

Evidence:

[`2026-08-29-193305-two-arm-factor-order-covers.md`](notes/2026-08-29-193305-two-arm-factor-order-covers.md)

Dependencies: Claim 31; the bicartesian two-arm mesh square; irreducibility
of the components of a minimal right or left almost-split map.

### 33. Charge support and separate boundary-label injections

Status: proved/agent

Statement: Continue in Claim 30's terminal representation-finite category.
If `f:M->N` is an irreducible mono with cokernel `C`, then every irreducible
map into `C` is epi. Hence `q_C=0`, and the mesh ending at `C` is either a
one-arm mesh or a monochromatic all-epi two-/three-arm mesh. In the latter
cases `C` is simple and cotorsionless and `N->C` factors through an
injective.

Dually, if `g:M->N` is an irreducible epi with kernel `K` and
`L=tau^(-1)K`, then every irreducible map starting at `K` is mono. Hence
`p_L=alpha(L)`, and the mesh ending at `L` is either a one-arm mesh or a
monochromatic all-mono two-/three-arm mesh. In the latter cases `K` is
simple and torsionless and `K->M` factors through a projective.

Moreover, the `ell` irreducible arrow occurrences ending at indecomposable
projectives have pairwise nonisomorphic cokernels. The irreducible arrows
starting at indecomposable injectives also number `ell`, and their normalized
labels `tau^(-1)ker(g)` are pairwise nonisomorphic. Thus, with `B_P` and
`B_I` denoting these two label sets,

```text
|B_P|=|B_I|=ell.
```

No equality `B_P=B_I` is asserted. Nor are the simple factor-through-
projective/injective alternatives identified with actual boundary arrows.

Evidence:

[`2026-08-29-202748-charge-support-and-boundary-injectivity.md`](notes/2026-08-29-202748-charge-support-and-boundary-injectivity.md)

Dependencies: Claims 30--31; Auslander--Reiten--Smalø, Corollary V.5.8;
uniqueness of projective covers and injective envelopes.

### 34. Boundary equality is transpose invariance of a multiplicity-one class

Status: proved/agent

Statement: Let `A` be an Artin algebra and let `C` be indecomposable and
nonprojective. In the minimal projective presentation

```text
0 -> Omega C -> P(C) -> C -> 0,
```

the module `C` is a projective-boundary label if and only if `P(C)` and
`Omega C` are indecomposable and the displayed inclusion is irreducible.
Equivalently, `C` is almost projective and its projective cover and first
syzygy are indecomposable.

For the two boundary sets of Claim 33, with transpose taken over the
opposite algebra,

```text
C in B_I(A) iff Tr C in B_P(A^op).
```

Consequently `B_P=B_I` in the terminal category is exactly transpose
invariance of this multiplicity-one almost-projective subclass. This does
not identify `B_P` with all almost-projective modules.

Evidence:

[`2026-08-29-213648-terminal-boundary-transpose-counterexample.md`](notes/2026-08-29-213648-terminal-boundary-transpose-counterexample.md)

Dependencies: Claim 33; standard duality and transpose; Martinez-Villa,
Proposition 2.

### 35. Terminal boundary-transpose equality is false

Status: proved/agent

Statement: Let `Pi` be the preprojective algebra of Dynkin type `A4` over
`C` and let `B=Pi/soc(Pi)`. Then `B` is representation-finite with 36
indecomposable modules and has no projective--injective indecomposable. In
the Geiss--Leclerc--Schroer labels for the AR quiver of `Pi`, the boundary
sets of `B` are

```text
B_P(B)={m_1,m_2,m_3,m_4},
B_I(B)={m_17,m_30,m_28,m_11}.
```

They are disjoint. Hence the assertion `B_P=B_I`, equivalently the transpose
invariance in Claim 34, is false even under the terminal and algebraically
closed hypotheses.
Exact uncapped QPA computations independently reproduce the corresponding
36-object, 60-arrow profile and disjoint label sets over `GF(2)`, `GF(4)`,
`GF(8)`, `GF(3)`, `GF(9)`, `GF(5)`, and `GF(25)`.

Evidence:

[`2026-08-29-213648-terminal-boundary-transpose-counterexample.md`](notes/2026-08-29-213648-terminal-boundary-transpose-counterexample.md)

[`boundary-transpose-obstruction.md`](../../results/magnitude-module-categories/boundary-transpose-obstruction.md)

Dependencies: Claim 34; Geiss--Leclerc--Schroer's complex AR quiver of
preprojective `A4`; Drozd--Kirichenko rejection; the linked QPA computation.

### 36. Boundary labels are canonically paired by finite arrow orbits

Status: proved/agent

Statement: Continue in Claim 30's terminal category and let `theta` denote
arrow translation. Every finite noncyclic `theta`-orbit starts at a unique
irreducible arrow whose source is injective and ends at a unique irreducible
arrow whose target is projective. There are exactly `ell` such orbits.

Sending an orbit to the normalized kernel label at its injective end and to
the cokernel label at its projective end gives bijections

```text
B_I <- {finite arrow orbits} -> B_P.
```

Thus the two boundary families have a canonical pairing even though Claim
35 shows that they need not be equal. The pairing is two-coloured: the
projective endpoint is the boundary datum for mono-cokernel charges, while
the injective endpoint is the boundary datum for normalized epi-kernel
charges.

Evidence:

[`2026-08-29-213648-terminal-boundary-transpose-counterexample.md`](notes/2026-08-29-213648-terminal-boundary-transpose-counterexample.md)

Dependencies: Claims 30 and 33; the definition of arrow translation.

### 37. Terminal boundary normalization is false

Status: proved/agent

Statement: Let `A` be the incidence algebra, over an algebraically closed
field, of the poset

```text
e<u1<t,  e<u2<t,  v<t.
```

Equivalently, `A` has arrows `a_i:e->u_i`, `b_i:u_i->t`, `c:v->t` and the
relation `a_1b_1=a_2b_2`.  The algebra is representation-finite and has no
projective--injective indecomposable.  The radical inclusion

```text
rad P_e -> P_e
```

is an irreducible projective-boundary arrow with cokernel `S_e`, so
`S_e in B_P`.  On the other hand, the almost-split sequence ending at `S_e`
has two nonisomorphic indecomposable middle summands, of dimension vectors

```text
(1,1,0,0,0),  (1,0,1,0,0)
```

in the vertex order `(e,u1,u2,v,t)`.  Hence `alpha(S_e)=2` and

```text
B_P is not contained in A_1.
```

Thus the boundary-normalization assertion proposed after Claim 36 is false
under the full terminal hypotheses.  Exact uncapped QPA computations over
`GF(2)`, `GF(4)`, `GF(8)`, `GF(3)`, `GF(9)`, `GF(5)`, and `GF(25)` give the
stable profile `(E_1,E_2,E_3,ell)=(8,2,3,4)`, so the conjectural terminal
surplus is one while the stronger signed inequality fails at each of those
finite-field scopes.

Evidence:

[`2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md`](notes/2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md)

[`boundary-normalization-counterexample.md`](../../results/magnitude-module-categories/boundary-normalization-counterexample.md)

Dependencies: Claim 33; the separated-radical and simply connected Tits-form
criteria; the explicit almost-split sequence in the evidence note.

### 38. Two-sided Hall condition is sufficient for the terminal inequality

Status: proved/agent

Statement: Continue in Claim 30's terminal category.  For an irreducible
arrow `a`, put `lambda(a)=coker(a)` when `a` is mono and
`lambda(a)=tau^(-1)ker(a)` when `a` is epi.  Form a bipartite graph with
right vertex set `A_1` and the following left vertices:

- one vertex for each finite arrow-translation orbit, adjacent to the
  normalized labels in `A_1` at its injective and projective ends;
- one vertex for each three-arm mesh, adjacent to the normalized labels in
  `A_1` of its three incoming arrows and their three translated outgoing
  partners.

If this graph has a matching saturating its left side, then

```text
ell+E_3<=E_1,
```

and hence the terminal magnitude inequality holds.  Equivalently, it is
sufficient to prove Hall's inequality `|N(S)|>=|S|` for every collection `S`
of finite arrow orbits and three-arm meshes.  The Hall condition itself is
open; this claim records only its exact sufficiency.

The graph has a left-saturating matching in Claim 37's counterexample and in
all 75 earlier terminal diagnostic states.  Those computations are bounded
evidence only.  Claim 39 subsequently refutes the universal endpoint-only
Hall condition: Claim 38 records the sufficient implication, not a theorem
that its hypothesis always holds.

Evidence:

[`2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md`](notes/2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md)

Dependencies: Claims 30 and 36; Hall's marriage theorem.

### 39. Endpoint-only Hall universality is false

Status: proved/agent

Statement: Let `A` be the incidence algebra, over any algebraically closed
field, of the six-point poset with Hasse arrows

```text
0->1, 0->2, 1->3, 1->5, 2->3, 2->4.
```

Then `A` is representation-directed and has no projective--injective
indecomposable.  Its terminal profile is

```text
(E_1,E_2,E_3,ell)=(13,12,4,5),
E_1-ell-E_3=4.
```

One of its five finite arrow-translation orbits has normalized endpoint
labels

```text
(0,1,1,1,1,1),  (1,0,0,0,0,0),
```

and both labels have `alpha=2`.  That orbit is therefore an isolated left
vertex in Claim 38's endpoint-only graph.  The graph has nine demands and
maximum matching size eight, so the proposed universal Hall condition is
false even though the terminal inequality has surplus four.

For a non-one-arm boundary label `L`, expand its orbit neighbours to the
one-arm normalized labels on the incoming and translated outgoing arms of
the support mesh ending at `L`.  This one-step exceptional-support expansion
restores a matching of size nine in the displayed algebra.  It also has a
left-saturating matching in all 75 earlier terminal corpus states, the two
previous boundary examples, and all 131 positive-definite incidence algebras
of connected unlabelled posets on five or six vertices.  These are bounded
diagnostics. In that 131-state incidence stratum, every exceptional endpoint
resolves entirely into one-arm support labels in one step, and every Hall
subset containing a three-arm demand has strict slack at least one. The
general one-step resolution and strict expanded Hall conditions remain open.

Evidence:

[`2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md`](notes/2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md)

[`exceptional-boundary-hall-obstruction.md`](../../results/magnitude-module-categories/exceptional-boundary-hall-obstruction.md)

Dependencies: Claims 33, 36, and 38; Kasjan--Kosakowska's integral
specialization theorem for representation-directed algebras; the linked
uncapped QPA computation.

### 40. Projective--injective successor labels and the augmented Hall criterion

Status: proved/agent

Statement: Let `S` be a simple module over an Artin algebra with a minimal
projective presentation

```text
0 -> P -> Q -> S -> 0
```

in which `P,Q` are indecomposable projectives. Then `alpha(S)=1`. Hence the
cokernel of every irreducible arrow between indecomposable projectives is a
one-arm label: use Claim 31 when the cokernel is nonsimple and the displayed
lemma when it is simple. Dually, for every irreducible arrow `J->I` between
indecomposable injectives, `tau^(-1)ker(J->I)` is a one-arm label.

Continue in Claim 30's terminal category. For each finite arrow-translation
orbit, retain a one-arm endpoint candidate from Claim 38. Replace only an
exceptional projective endpoint `P` by the labels `coker(P->Q)` of all
irreducible projective--projective successors, or by `tau^(-1)P` when there
is no such successor. Dually, replace only an exceptional injective endpoint
`I` by the labels `tau^(-1)ker(J->I)` of all irreducible
injective--injective predecessors, or by `I` when there is no such
predecessor. The standard almost-split sequences starting at `P` and ending
at `I` show that both replacement sets are nonempty. Leave each three-arm
neighborhood unchanged from Claim 38. If this successor-augmented graph has
a matching saturating all finite-orbit and three-arm demands, then

```text
ell+E_3<=E_1,
```

and the terminal magnitude inequality follows. Universal Hall for this graph
is not asserted.

Evidence:

[`2026-08-30-091657-boundary-successor-hall-repair.md`](notes/2026-08-30-091657-boundary-successor-hall-repair.md)

Dependencies: Claims 30--31 and 38; Martínez-Villa's Proposition 14 argument
on printed pages 1145--1146 and its dual.

### 41. Boundary-successor Hall census

Status: verified-computationally

Statement: Over `GF(2)`, with QPA right modules, left-to-right path
composition, and uncapped knitting, Claim 40's successor-augmented graph has
a left-saturating matching in every terminal state of all 131
positive-definite incidence algebras of connected unlabelled posets on five
or six points, and in the counterexamples of Claims 37 and 39. Every subset
containing a three-arm demand has Hall slack at least one in the 131-state
incidence census. In Claim 39's obstruction the matching size rises from
eight in the endpoint-only graph to nine in the successor graph.

The projective-only successor graph fails in seven census states, and the
injective-only graph fails in seven. Both one-sided graphs fail in
`incidence_6_90_0`, while their union succeeds there and everywhere else in
the stated scope. Thus neither boundary colour may be discarded. This is
exact only in the displayed finite scope.

Evidence:

[`2026-08-30-091657-boundary-successor-hall-repair.md`](notes/2026-08-30-091657-boundary-successor-hall-repair.md)

[`boundary-successor-hall-diagnostics.md`](../../results/magnitude-module-categories/boundary-successor-hall-diagnostics.md)

Dependencies: Claim 40 and the linked QPA computation.

### 42. Butler--Ringel boundary blocks and the mixed Hall criterion

Status: proved/agent

Statement: Continue in Claim 30's terminal category. For every
indecomposable summand `M_d` of the radical of an indecomposable projective,
choose a homogeneous basis of `top M_d`. The associated Gabriel-arrow
quotients `V(a)=P/Aa` form a nonempty block `B_d` of pairwise nonisomorphic
one-arm modules. The blocks are pairwise disjoint and

```text
|B_d|=length(top M_d),             sum_d |B_d|=|Q_1|.
```

Form a bipartite graph whose right vertices are the one-arm modules, whose
boundary demand for `M_d->P` has neighborhood `B_d`, and whose three-arm
demands have the normalized one-arm neighborhoods of Claim 38. A
left-saturating matching implies `ell+E_3<=E_1`.

For a set `T` of three-arm meshes, let `N(T)` be its union of one-arm
neighbors and let `b(T)` count the blocks contained in `N(T)`. Universal Hall
for this graph is equivalent to

```text
|N(T)|>=|T|+b(T)
```

for every `T`; strict Hall for every nonempty mixed subset is equivalent to
the same inequality with an additional `+1`. Neither universal inequality is
asserted.

Evidence:

[`2026-08-30-105636-butler-ringel-boundary-block-hall.md`](notes/2026-08-30-105636-butler-ringel-boundary-block-hall.md)

Dependencies: Claims 30--31 and 38; Butler--Ringel's non-supportive-arrow
theorem and projective-subcategory characterization.

### 43. Residual Butler--Ringel matching is false

Status: proved/agent

Statement: The stronger matching obtained by first removing all
Butler--Ringel Gabriel-arrow modules and then matching three-arm meshes into
the remaining one-arm modules is not universal, even for terminal
representation-directed incidence algebras over an algebraically closed
field.

For the incidence algebra of the six-point poset with Hasse arrows

```text
0->1, 0->2, 0->3, 1->4, 1->5, 2->5, 3->4,
```

the terminal counts are `(E_1,|Q_1|,E_3)=(11,7,4)`. After removing the seven
Butler--Ringel modules, the four three-arm neighborhoods are two copies of a
three-element set and two copies of a disjoint singleton. Hence their maximum
matching has size three, although `E_1-|Q_1|=E_3=4`. The residual numerical
inequality is not refuted.

Evidence:

[`2026-08-30-105636-butler-ringel-boundary-block-hall.md`](notes/2026-08-30-105636-butler-ringel-boundary-block-hall.md)

[`butler-ringel-boundary-block-hall.md`](../../results/magnitude-module-categories/butler-ringel-boundary-block-hall.md)

Dependencies: Claim 42; Kasjan--Kosakowska's integral-specialization theorem;
the linked exact QPA certificate.

### 44. Butler--Ringel boundary-block Hall census

Status: verified-computationally

Statement: Over `GF(2)`, with QPA right modules, left-to-right path
composition, and uncapped knitting, Claim 42's boundary-block graph has a
left-saturating matching in every terminal state of all 131
positive-definite incidence algebras of connected unlabelled posets on five
or six points and in the named counterexamples of Claims 37 and 39. Every
subset containing a three-arm demand has Hall slack at least one. The blocks
are disjoint one-arm sets of total size `|Q_1|` in all 133 runs. The stronger
numerical residual `E_1-|Q_1|-E_3` has no failure and minimum zero in this
scope. This is exact only in the displayed finite scope.

Evidence:

[`2026-08-30-105636-butler-ringel-boundary-block-hall.md`](notes/2026-08-30-105636-butler-ringel-boundary-block-hall.md)

[`butler-ringel-boundary-block-hall.md`](../../results/magnitude-module-categories/butler-ringel-boundary-block-hall.md)

Dependencies: Claim 42 and the linked QPA computation.

### 45. Tau-orbit branch-balance census

Status: verified-computationally

Statement: Over `GF(2)`, with QPA right modules, left-to-right path
composition, and uncapped knitting, every tau-orbit in 748 terminal states
from the 131-state positive-definite incidence corpus, the 75-state bound-path
corpus, the 70-state cyclic/monomial `S5` corpus, and all 472 orientations of
hereditary `D4,...,D8,E6,E7,E8` has nonnegative mono and epi type balance.  On
every finite orbit,
ordered from injective to projective, every prefix has nonnegative mono
balance and every suffix has nonnegative epi balance.  No orbit contains two
separated three-arm blocks, and every one of the 622 nonempty maximal blocks
has strictly positive total `sum(q_X-p_X-1)`.  If consecutive block types are
`(p_i,q_i)`, every transport gap `d_i=q_i-p_(i+1)` is nonnegative, and on a
linearly cut block every contiguous word satisfies
`sum_(i=a)^b d_i>=b-a`.  Such a block begins with `p_1<=1`, ends with
`q_L>=2`, and has `q_L-p_1>=2`; in the borderline case `q_L-p_1=2`, its
full gap word satisfies `sum_i d_i>=L-1`.  This is exact only in the displayed
finite scope.

Evidence:

[`2026-08-30-123833-tau-orbit-branch-balance.md`](notes/2026-08-30-123833-tau-orbit-branch-balance.md)

[`2026-08-30-131919-tau-transport-stress-test.md`](notes/2026-08-30-131919-tau-transport-stress-test.md)

[`2026-08-30-135631-interval-transport-and-endpoint-strictness.md`](notes/2026-08-30-135631-interval-transport-and-endpoint-strictness.md)

[`tau-orbit-branch-balance.md`](../../results/magnitude-module-categories/tau-orbit-branch-balance.md)

Dependencies: Claim 30 and the linked QPA computation.

### 46. Binary three-mesh potential criterion

Status: proved/agent

Statement: Let `T_1,...,T_L` be any finite sequence of pairs
`T_i=(p_i,q_i)` and put `d_i=q_i-p_(i+1)`.  For `1<=i<=L-2`, let
`phi_i` belong to `{0,1}`.  Assume

```text
d_i>=0,
d_i+d_(i+1)>=1+phi_i,
d_(i+2)>=1+phi_(i+1)-phi_i
```

whenever the displayed indices are defined.  Then every contiguous gap word
satisfies

```text
sum_(i=a)^b d_i>=b-a.
```

Thus Claim 45's unbounded interval transport inequality follows from a
one-gap condition, a condition on three consecutive mesh types, and a
condition on four consecutive mesh types.  This is a conditional
combinatorial reduction; it does not prove that terminal Auslander--Reiten
blocks satisfy the three hypotheses.

Evidence:

[`2026-08-30-142051-three-mesh-phase-potential.md`](notes/2026-08-30-142051-three-mesh-phase-potential.md)

Dependencies: none.

### 47. Fixed three-mesh phase census

Status: verified-computationally

Statement: In Claim 45's exact 748-state `GF(2)` scope, fix the binary
potential on triples of three-arm types to be one on the 25 triples listed in
the evidence note and zero otherwise.  The linearly cut blocks contain 66
distinct three-mesh states and 87 distinct four-mesh shifts.  On every such
state and shift,

```text
d_i+d_(i+1)>=1+phi_i,
d_(i+2)>=1+phi_(i+1)-phi_i.
```

There is no phase-initialization or phase-shift failure.  Together with the
adjacent-gap census in Claim 45, Claim 46 recovers every recorded interval
inequality.  This is exact only in the displayed finite scope and does not
establish the universal local phase inequalities.

Evidence:

[`2026-08-30-142051-three-mesh-phase-potential.md`](notes/2026-08-30-142051-three-mesh-phase-potential.md)

[`tau-orbit-branch-balance.md`](../../results/magnitude-module-categories/tau-orbit-branch-balance.md)

Dependencies: Claims 45--46 and the linked QPA computation.

### 48. Boundary-safe adjacent tau transport

Status: proved/agent

Statement: In Claim 30's terminal category, let `(p,q)` and `(p',q')` be the
types of two consecutive three-middle meshes, ordered so that the continuing
arms identify the noninjective middle occurrences of the second mesh with
the nonprojective middle occurrences of the first.  Then

```text
d=q-p'>=0.
```

More precisely, let `a` count continuing arms whose lower right arrow is
monic and upper left arrow is epic, let `b` count monic lower right arms on
projective middle occurrences, and let `c` count monic upper left arms on
injective middle occurrences.  Then

```text
d=a+b-c.
```

Here `c<=1`; if `c=1`, then `p'=1`.  These facts force `d>=0`, including at
projective/injective substitutions.  If `d=0`, then `a=b=c=0`: all monic
transport is continuing and persistent.  Moreover, neither mesh has a
projective or injective middle occurrence: all three arms continue under
translation and their mono/epi orientations persist.

Evidence:

[`2026-08-30-144721-boundary-safe-adjacent-transport.md`](notes/2026-08-30-144721-boundary-safe-adjacent-transport.md)

Dependencies: Claim 30; Liu's five-arrow lemma; Brenner's composition-length
no-hook propagation.

### 49. The fixed three-mesh phase table is not universal

Status: verified-computationally

Statement: Over `GF(2)`, let `A` be the radical-square-zero algebra of the
bidirected three-star.  Its separated quiver is `D4 disjoint union D4`, so
`A` is representation-finite.  Exact uncapped QPA knitting gives 20
indecomposable right modules and one terminal state with 20 vertices, 30
arrows, 16 meshes, magnitude 6, rank 4, surplus 2, and no
projective--injective.  Its unique linear three-arm block has

```text
types   (03,33,00,03),
gaps    (0,3,0),
surplus 2.
```

Every contiguous gap interval satisfies Claim 45's transport inequality,
but the fixed potential in Claim 47 assigns phase zero to both
`(03,33,00)` and `(33,00,03)`.  Its shift condition at the final gap is
therefore `0>=1`, which fails.  Thus Claim 47 remains correct in its stated
finite scope, but its particular 25-state phase table cannot be the
universal phase potential.  This is not a counterexample to the interval
transport target or to the magnitude conjecture.

Evidence:

[`2026-08-30-154339-fixed-phase-obstruction.md`](notes/2026-08-30-154339-fixed-phase-obstruction.md)

[`rsz-phase-obstruction.md`](../../results/magnitude-module-categories/rsz-phase-obstruction.md)

Dependencies: Claim 47; the radical-square-zero separated-quiver criterion;
the linked QPA computation.

### 50. Zero--one--zero form of interval transport

Status: proved/agent

Statement: Let `d_1,...,d_m` be nonnegative integers.  The inequalities

```text
sum_(i=a)^b d_i >= b-a
```

hold for every contiguous interval if and only if, between every two
consecutive zero entries of the word, at least one intervening entry is at
least two.  Equivalently, the word has no contiguous factor
`0,1,...,1,0`.  Hence, after Claim 48, the universal interior tau-transport
target is exactly the exclusion of this zero--one--zero pattern.  This is an
equivalent-strength combinatorial reduction, not a proof that terminal
Auslander--Reiten blocks exclude the pattern.

Evidence:

[`2026-08-30-154339-fixed-phase-obstruction.md`](notes/2026-08-30-154339-fixed-phase-obstruction.md)

Dependencies: Claim 48 only for the stated representation-theoretic
interpretation; the combinatorial equivalence has none.

### 51. Single-mesh length signatures do not determine the reserve phase

Status: verified-computationally

Statement: Over `GF(2)`, consider the two hereditary orientations of `D5`
with underlying edges `(0,2),(1,2),(2,3),(3,4)` given by

```text
0->2, 1->2, 2->3, 3->4,
2->0, 2->1, 2->3, 3->4.
```

Exact uncapped QPA knitting gives 20 indecomposable right modules for each.
Their respective unique three-arm blocks have types and gaps

```text
(02,02,23), (2,0),
(00,02,03), (0,2).
```

The middle mesh in both blocks has the identical signature

```text
((p,q),length(tau X),length(X),middle-length multiset)
  =((0,2),7,5,(3,3,6)).
```

Any binary phase satisfying `d_i>=1+h_i-h_(i+1)` is forced to be zero
immediately before a zero gap and one immediately after it.  The shared
signature is in those two opposite positions, so no phase determined only
by this complete unordered one-mesh composition-length signature can prove
the interval inequalities universally.  Both displayed blocks themselves
satisfy every interval inequality.

Evidence:

[`2026-08-30-162335-length-signature-phase-obstruction.md`](notes/2026-08-30-162335-length-signature-phase-obstruction.md)

[`length-signature-phase-obstruction.md`](../../results/magnitude-module-categories/length-signature-phase-obstruction.md)

Dependencies: Claim 50 for the reserve interpretation; the linked exact QPA
computation.

### 52. Multi-zero tau gaps have no intervening unit in the exact corpus

Status: verified-computationally

Statement: In Claim 45's exact 748-state `GF(2)` scope, exactly six linearly
cut three-arm blocks contain at least two zero transport gaps.  Their type
and gap words are

```text
(00,03,01,13)             (0,3,0)
(01,13,02,23)             (0,3,0)
(02,23,03,33)             (0,3,0)
(00,03,12,02,23)          (0,2,2,0)
(00,03,12,03,33)          (0,2,2,0)
(01,13,12,03,33)          (0,2,2,0).
```

Thus every intervening gap between consecutive zeros is at least two in
this scope.  Equivalently, after a zero gap, the occurrence of a unit gap
precludes any later zero in the same block.  This is a finite diagnostic,
not a universal no-hook theorem.

Evidence:

[`2026-08-30-164132-multi-zero-gap-rigidity.md`](notes/2026-08-30-164132-multi-zero-gap-rigidity.md)

[`tau-orbit-branch-balance.md`](../../results/magnitude-module-categories/tau-orbit-branch-balance.md)

Dependencies: Claim 45 and the linked QPA computation.

### 53. Bicoloured incidence Euler reduction

Status: proved/agent

Statement: Continue in Claim 30's terminal representation-finite category.
For each of the two map kinds, form a multiplicity-aware incidence multigraph
as follows.  Its arrow vertices are the irreducible-arrow occurrences of that
kind.  At a two-arm mesh, join each selected upper occurrence to its opposite
selected lower occurrence.  At a three-arm mesh having a selected occurrence,
add one mesh vertex and join it to every selected upper and lower occurrence.
Let `(C_m,h_m)` and `(C_e,h_e)` be the component counts and total cycle ranks
of the monic and epic graphs.  Let `n_00,n_33` count the all-epic and all-monic
three-arm meshes.  Then the two balances of Claim 45 and the terminal surplus
satisfy

```text
M=C_m-h_m-ell+n_33,
E=C_e-h_e-ell+n_00,
chi(A-mod)-rank(A)
 =C_m+C_e-h_m-h_e-2ell+n_00+n_33.
```

Consequently, acyclicity of both incidence graphs would reduce the terminal
inequality exactly to

```text
C_m+C_e+n_00+n_33 >= 2ell.
```

For an exact sufficient Hall form, take the monic and epic components and one
extra resource for every type `00` or `33` mesh.  Put two labelled demands for
each finite arrow-translation orbit, and make that orbit adjacent to every
component containing one of its arrow occurrences and every monochromatic
resource met by one of its arms.  A left-saturating matching proves the last
display, and hence proves the terminal inequality when both incidence graphs
are forests.

Neither universal acyclicity nor this boundary-capacity inequality is
included.  In the exact 748-state `GF(2)` scope of Claim 45, there are 6,347
monic and 6,326 epic components, and all 12,673 are trees; this last statement
is `verified-computationally` only in that finite scope.  The bidirected
three-star of Claim 49 likewise has six monic and six epic tree components.
The component--orbit Hall graph has no failure on 8,056 demands in the
748-state scope and matches all 12 demands in the three-star example.  These
matching statements are also `verified-computationally` only in their stated
finite scopes.

Evidence:

[`2026-08-30-173202-bicoloured-incidence-euler-reduction.md`](notes/2026-08-30-173202-bicoloured-incidence-euler-reduction.md)

[`tau-orbit-branch-balance.md`](../../results/magnitude-module-categories/tau-orbit-branch-balance.md)

Dependencies: Claims 30, 45, and 49; the Euler identities use only Claim 30.

### 54. Minimal two-fold Hall failure yields a coloured crown

Status: proved/agent

Statement: In the two-fold component--orbit Hall graph of Claim 53, suppose
there is no matching saturating the labelled orbit demands.  Then there is an
inclusion-minimal deficient set `U` of labelled demands such that

```text
|N(U)|=|U|-1,
N(U minus {u})=N(U)  for every u in U.
```

In particular, no resource is private to one demand.  Every demand has at
least two distinct resources, namely an epic component at its injective end
and a monic component at its projective end.  The graph induced by
`U union N(U)` is connected, has minimum degree at least two, and has cycle
rank at least two.  Deleting any one labelled demand leaves a perfect
matching of the remaining demands with `N(U)`.  Thus a Hall failure contains
a connected left-factor-critical, bicyclic alternating core, not merely an
arbitrary cycle.

Equivalently, before cloning, the matching condition is the two-expansion
inequality `|N(T)|>=2|T|` for every set `T` of unlabelled finite arrow
orbits.  An inclusion-minimal failure of this inequality has deficiency one
or two.  Restoring both clones gives a connected minimum-degree-two core of
cycle rank at least the deficiency plus one.

If the monic and epic incidence graphs are forests, choosing the unique path
inside every component resource lifts a cycle basis to a coupled family of
closed coloured crowns.  Their pieces alternate between finite
arrow-translation-orbit intervals and fixed-charge strand paths, with a type
`00` or `33` correction resource retained as a marked monochromatic mesh
passage.  The crowns are not asserted to be oriented or pre-sectional;
converting the matched bicyclic core to a Liu--Brenner obstruction remains
open.

Evidence:

[`2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md`](notes/2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md)

Dependencies: Claims 36 and 53; the minimal-deficiency lemma is elementary
finite bipartite graph theory.

### 55. Boundary collision--interior exit form of two-fold Hall

Status: proved/agent

Statement: Continue with Claim 53's component--orbit Hall graph.  For every
finite arrow-translation orbit `O`, let `e(O)` be the epic incidence
component containing its injective-start arrow and let `m(O)` be the monic
incidence component containing its projective-end arrow.  For a set `T` of
unlabelled finite orbits, put

```text
B(T)={e(O),m(O) | O in T},
X(T)=N(T) minus B(T).
```

If `mu_R(T)` counts the selected endpoint incidences in `R in B(T)`, define

```text
kappa(T)=sum_(R in B(T))(mu_R(T)-1)=2|T|-|B(T)|.
```

Then the two-fold Hall condition is equivalent to

```text
|X(T)|>=kappa(T)
```

for every `T`.  Thus every repeated injective- or projective-end component,
beyond its first selected endpoint, costs one collision unit, and the exact
open capacity theorem is that the additional incidence components and
monochromatic correction tokens met by `T` cover all such units.  If the
incidence graphs are forests, the contribution `mu_R(T)-1` is also the
number of component-joining operations needed to build the unique minimal
subtree spanning the selected endpoint arrows in `R`.

Evidence:

[`2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md`](notes/2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md)

Dependencies: Claims 36 and 53; the equivalence is an exact partition of the
Hall neighborhood into canonical endpoint and additional resources.

### 56. Opposite charge extensions at a three-arm mesh

Status: proved/agent

Statement: Let

```text
0 -> A -> B_1 direct_sum B_2 direct_sum B_3 -> X -> 0
```

be an almost-split sequence.  For distinct `i,j`, let `k` be the remaining
index.

If the upper arm `a_i:A->B_i` and the lower arm `b_j:B_j->X` are monic, put
`U_i=coker(a_i)` and `V_j=coker(b_j)`.  There is a canonical nonsplit exact
sequence

```text
0 -> B_k -> V_j -> U_i -> 0.
```

If `a_i` and `b_j` are epic, put `K_i=ker(a_i)` and `L_j=ker(b_j)`.  Dually,
there is a canonical nonsplit exact sequence

```text
0 -> L_j -> K_i -> B_k -> 0.
```

Consequently every opposite upper/lower turn at a three-arm incidence
vertex has a strict intrinsic direction by charge length.  Since two-arm
smoothings keep the charge fixed, a closed monochromatic incidence walk with
at least one three-mesh turn cannot follow this strict direction at every
such turn.  A pure two-arm cycle is already excluded by Claim 30's degree
descent.  This does not orient upper--upper, lower--lower, or same-index
upper--lower turns.

Evidence:

[`2026-08-30-185010-opposite-charge-extensions-at-three-meshes.md`](notes/2026-08-30-185010-opposite-charge-extensions-at-three-meshes.md)

Dependencies: Claims 30--31; exactness of the displayed almost-split
sequence and its dual.

### 57. Opposed-port path decomposition

Status: proved/agent

Statement: Continue in Claim 30's terminal category.  At a three-middle
almost-split sequence, let `P` be the indices of the upper monic arms and
`Q` the indices of the lower monic arms, with `p=|P|` and `q=|Q|`.  Form the
monic opposed-turn graph on `P disjoint_union Q` by joining distinct indices.
Its number of connected components is

```text
q-p+1  at type (3,3),
q-p    at every other type,
```

with zero components at type `(0,0)`.  It has a matching saturating all
upper monic ports and leaving exactly `q-p` lower monic ports unmatched.
Dually, the opposed-turn graph from the lower epic to the upper epic ports
has `q-p+1` components at type `(0,0)` and `q-p` otherwise, with zero at
type `(3,3)`; it has a matching saturating all lower epic ports and leaving
exactly `q-p` upper epic ports unmatched.

Choose these matchings independently at every three-arm mesh and splice
Claim 30's fixed-charge strands through the matched opposite-index ports.
The result is two path decompositions.  Every monic path starts at a
one-middle mesh and ends at either a projective-boundary arrow or an
unmatched lower monic port.  Every epic path starts at a one-middle mesh and
ends at either an injective-boundary arrow or an unmatched upper epic port.
There are exactly `q_X-p_X` unmatched ends of each colour at a
nonmonochromatic three-arm mesh and none at a monochromatic mesh.  No spliced
component is a cycle: charge length is constant along a two-arm strand and
strictly decreases at every three-arm splice by Claim 56; components with no
three-arm splice are finite paths by Claim 30's degree descent.  Both colours
therefore realize the identity

```text
E_1=ell+sum_(alpha(X)=3)(q_X-p_X).
```

The terminal surplus is still
`sum_(alpha(X)=3)(q_X-p_X-1)`: the first unmatched end at a
nonmonochromatic mesh is ordinary termination capacity, and only its further
unmatched ends are positive reserve.  Injecting the monochromatic meshes
into these extra ends remains open.

Evidence:

[`2026-08-30-185010-opposed-port-path-decomposition.md`](notes/2026-08-30-185010-opposed-port-path-decomposition.md)

Dependencies: Claims 30 and 56; the local matching is the complement of the
diagonal on the allowed mono/epi port sets.

### 58. Alternating-component reserve and Hall criterion

Status: proved/agent

Statement: Continue with Claim 57's chosen mono and epi path decompositions.
Join the two paths starting at each one-middle mesh.  Join the mono and epi
paths ending at the two boundaries of each finite arrow-translation orbit.
At every nonmonochromatic three-mesh `X`, put `d_X=q_X-p_X` and join one of
its `d_X` unmatched mono path ends to one of its `d_X` unmatched epi path
ends.  In the resulting multigraph every vertex has degree one or two, every
component is a path or cycle, and the number of open components is exactly

```text
R=sum_(X nonmonochromatic)(d_X-1).
```

For each type `33` or `00` mesh, join that demand to every open component
containing one of its three selected monic or epic passages.  If this
demand--open-component graph has a matching saturating all demands, then

```text
number of monochromatic three-meshes <= R,
```

and hence the terminal magnitude surplus is nonnegative.  The universal Hall
condition and the strict equality case are not included.  The stronger
sufficient shortcut requiring at least two open passages per demand and at
most two passage occurrences per open component is false for the corrected
deterministic decomposition in the linked finite diagnostic.

Evidence:

[`2026-08-30-203133-alternating-component-mark-reduction.md`](notes/2026-08-30-203133-alternating-component-mark-reduction.md)

[`2026-08-30-210914-alternating-mark-verifier-correction.md`](notes/2026-08-30-210914-alternating-mark-verifier-correction.md)

Dependencies: Claims 36 and 57; Hall's marriage theorem.

### 59. Squarefree sectional lift and two-colour Hall criterion

Status: proved/agent

Statement: Continue with Claims 57--58 in the terminal representation-finite
category.  Every almost-split middle term is squarefree, so an opposed upper
port `tau X->B_i` and lower port `B_j->X` with `i!=j` lift to the sectional
two-step centre path

```text
B_i -> X -> tau^(-1)B_j,
```

truncated at the boundary.  These local lifts concatenate, so every chosen
mono or epi path has an intrinsic sectional lift in the original finite
Auslander--Reiten quiver.  The mono and epi matchings at every
nonmonochromatic three-mesh can be coordinated so that the ordinary unmatched
colour switch also uses distinct indices and is sectional.  Only the
same-index turns at one-mesh sources and along finite arrow-translation
orbits remain nonsectional.

In Claim 58's demand--open-component graph, suppose that each open component
meets at most one distinct `33` demand and at most one distinct `00` demand,
and that the unique neighbor of every degree-one demand is private.  Then the
graph satisfies Hall's condition and the terminal magnitude surplus is
nonnegative.  These two separation hypotheses are not proved universally.

Evidence:

[`2026-08-30-215240-squarefree-sectional-two-colour-hall.md`](notes/2026-08-30-215240-squarefree-sectional-two-colour-hall.md)

Dependencies: Claims 57--58; Assem--Simson--Skowroński, Propositions IV.4.2
and IV.4.9; Hall's marriage theorem.

### 60. Monochromatic charge anchors and conditional path uniqueness

Status: proved/agent

Statement: Continue with Claims 31, 56--57.  At a type `33` three-middle
mesh, every lower monic cokernel charge `V_j` is nonsimple: for each opposed
upper index Claim 56 gives a nonsplit exact sequence

```text
0 -> B_k -> V_j -> U_i -> 0.
```

Consequently `alpha(V_j)=1`, and the unique almost-split sequence ending at
`V_j` supplies a canonical one-mesh occurrence with the same cokernel.
Dually, every upper epic kernel charge `K_i` at type `00` is nonsimple,
`alpha(tau^(-1)K_i)=1`, and it has a canonical one-mesh epic occurrence.

Suppose that each lower occurrence at type `33` lies in the same two-mesh
fixed-cokernel component as its canonical anchor, and dually at type `00`.
Then a selected monic path contains at most one type `33` mesh and a selected
epic path contains at most one type `00` mesh.  These anchor-incidence
hypotheses are not proved universally.

They hold for all 519 type `33` lower occurrences and all 546 type `00`
upper occurrences in the exact 749-state `GF(2)` diagnostic.  Global
fixed-charge connectedness is false there: mono and epi charge labels can
each split into as many as three two-mesh components.

Evidence:

[`2026-08-31-001631-monochromatic-anchor-incidence-target.md`](notes/2026-08-31-001631-monochromatic-anchor-incidence-target.md)

Dependencies: Claims 31, 56--57.

### 61. Fixed-charge strips and conditional no-second-fork absorption

Status: proved/agent

Statement: Continue in Claims 30 and 57.  A fixed-cokernel monic component
cut only at one- and three-middle meshes and at the AR boundary has a canonical
strip description

```text
f_r: tau X_r -> X_(r+1),                 0<=r<=n,
```

where all `f_r` are irreducible monomorphisms with the same cokernel and every
intervening mesh, for `1<=r<=n`, is

```text
0 -> tau X_r -> tau X_(r-1) direct_sum X_(r+1) -> X_r -> 0.
```

If the component does not start at its one-mesh anchor, `f_0` is an upper port
of a three-middle mesh; the other endpoint is the projective boundary or a
lower port of a three-middle mesh.  The dual statement holds for fixed-kernel
epic components.

Suppose every such non-anchor monic component has a projective-boundary
endpoint or a finite endpoint `X` with `p_X=0`, and dually every non-anchor
epic component has an injective-boundary endpoint or a finite endpoint `X`
with `q_X=3`.  Then a selected monic path contains at most one type `33` mesh
and a selected epic path contains at most one type `00` mesh.  These
no-second-fork hypotheses are not proved universally.

In the exact 749-state `GF(2)` diagnostic, 1,816 non-anchor monic components
reach the projective boundary and all ten finite ones end with `p=0`; 1,846
non-anchor epic components reach the injective boundary and all ten finite
ones end with `q=3`.  In particular the type `33` upper-source profile is
`513` boundary plus `6` lower type `(0,2)`, while the type `00` lower-source
profile is `540` boundary plus `6` upper type `(1,3)`.

Evidence:

[`2026-08-31-005559-fixed-charge-no-second-fork-target.md`](notes/2026-08-31-005559-fixed-charge-no-second-fork-target.md)

Dependencies: Claims 30, 57, and 59; bicartesian two-middle mesh squares.

### 62. Universal prescribed-port absorption

Status: proved/agent

Statement: At a three-middle mesh let `P` be the upper monic index set and
`Q` the lower monic index set, with `p=|P|<=q=|Q|`.  For a proposed unmatched
set `L` contained in `Q` with `|L|=q-p`, there is a matching which saturates
`P`, uses only distinct-index pairs, and leaves exactly `L` unmatched if and
only if

```text
p!=1  or  Q minus L!=P.
```

Exactness of the almost-split sequence forbids an upper monomorphism and a
lower epimorphism at distinct middle-summand indices.  Hence the combinatorial
exception `(p,q)=(1,2)` with `P` properly contained in `Q` is unrealizable:
every realizable type `(1,2)` mesh has `P=I minus Q`.  Consequently, at every
nonmonochromatic three-mesh, any specified lower monic port can be left
unmatched, and dually any specified upper epic port can be left unmatched.
Universal no-second-fork remains sufficient but is strictly stronger than
this one-port absorption theorem.

Evidence:

[`2026-08-31-020658-prescribed-port-absorption.md`](notes/2026-08-31-020658-prescribed-port-absorption.md)

[`2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md`](notes/2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md)

Dependencies: Claims 56--57; exactness of the almost-split sequence and
fixed-point-free matchings between subsets of a three-element index set.

### 63. Simultaneous positive-reserve absorption and the ordinary mixed bridge

Status: proved/agent

Statement: In Claim 62's notation put `d=q-p`.  If `d>=2`, then the type is
`(0,2)`, `(0,3)`, or `(1,3)`.  Given any specified lower monic port and any
specified upper epic port, the two opposed-port matchings can simultaneously
leave both specified ports as extra endpoints and leave a further lower
monic and upper epic pair of distinct indices for the ordinary stitch.

At any ordinary stitch, let `a_i:A->B_i` be its unmatched upper epic arm,
let `b_j:B_j->X` be its unmatched lower monic arm, and let `k` be the third
index, where `i!=j`.  There is a canonical nonsplit exact sequence

```text
0 -> ker(a_i) -> B_k -> coker(b_j) -> 0,
```

and hence `length(B_k)=length(ker(a_i))+length(coker(b_j))`.  Neither displayed
map is irreducible: they factor nontrivially through `A` and `X`, respectively.
Thus positive-reserve meshes have simultaneous one-per-colour local capacity,
while a reserve-zero ordinary switch carries an exact mixed bridge but no
automatic AR-arrow shortcut.

Evidence:

[`2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md`](notes/2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md)

Dependencies: Claims 31, 56--57, and 62; exactness of the almost-split
sequence and three-element matching combinatorics.

### 64. Middle-summand partition and exact network state sum

Status: proved/agent

Statement: The opposed matchings and ordinary stitch at every three-middle
mesh can be chosen so that the complementary third indices used by all
matched mono passages, matched epic passages, and the ordinary stitch are
distinct.  The unused middle summands are then exactly `q-p-1` reserve
summands at each nonmonochromatic mesh; all three summands are passage tokens
at a monochromatic mesh.

Let `partial` be the multiset of actual kernel and cokernel charges at the
injective and projective boundaries.  Let `E`, `O`, `R`, `S`, and `T` be the
multisets of extra unmatched endpoint charges, ordinary third summands,
reserve summands, one-mesh middle summands, and all three-mesh middle
summands.  Summing the short exact sequences on the colour paths, the
ordinary bridges, and the one-mesh sources gives

```text
sum_[C in partial] [C] + sum_[C in E] [C]
 + 2 sum_[B in O] [B] + sum_[B in R] [B]
 = sum_[B in S] [B] + sum_[B in T] [B]                 in K_0(A).
```

Here `|partial|=2ell`, `|E|=2|R|`, `|S|=E_1`, `|T|=3E_3`, and
`|R|=sum_X(q_X-p_X-1)` over nonmonochromatic meshes.  This exact state sum
does not imply the unweighted inequality without an additional filtration or
module-order argument.

Evidence:

[`2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md`](notes/2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md)

Dependencies: Claims 56--57 and 62--63; exactness of the displayed local
sequences and three-element matching combinatorics.

### 65. Finite-orbit boundary pairs need not carry morphisms

Status: proved/agent

Statement: Let `A` be the incidence algebra over an algebraically closed
field of the six-point poset with Hasse arrows

```text
0->1, 0->2, 0->5, 1->4, 2->4, 3->4.
```

It is representation-directed and terminal.  Two finite arrow-translation
orbits have normalized injective-end and projective-end labels, in opposite
orders,

```text
(0,0,0,1,0,0),                 (1,1,1,0,1,0).
```

The supports are disjoint, so Hom vanishes in both directions.  More strongly,
for the hereditary Dynkin `D5` quiver

```text
0->1->4<-2, 3->4,
```

two boundary orbits pair `S_2` and `S_3` in opposite orders.  These simples
have zero Hom and `Ext^1` in both directions, and all higher Ext vanishes by
heredity.  Consequently Claim 36's boundary pairing admits no universal Hom,
stable-Hom, or unoriented extension relation, even though Claim 63 gives a
stable direction at every ordinary stitch.

Evidence:

[`2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md`](notes/2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md)

[`boundary-pair-hom-obstruction.md`](../../results/magnitude-module-categories/boundary-pair-hom-obstruction.md)

Dependencies: Claims 36 and 39; Kasjan--Kosakowska's integral-specialization
theorem; the linked exact QPA computation and disjoint-support Hom vanishing.

### 67. Arrow-orbit mesh Hall reduction and subset curvature

Status: proved/agent; verified-computationally in the stated finite scope

Statement: Continue in Claim 30's terminal category.  For an
arrow-translation orbit `O`, let `M(O)` be the set of meshes traversed by its
successive upper/lower arm pairs.  Give every mesh two labelled copies and
join every arrow occurrence of `O` to both copies of every mesh in `M(O)`.
This graph has a matching saturating all arrow occurrences if and only if

```text
sum_(O in T)|O| <= 2 |union_(O in T) M(O)|
```

for every family `T` of complete arrow orbits.  Such a matching proves
`A<=2E`.

Let `r_X(T)` count the selected arms at `X`, and let `p_X(T),q_X(T)` count
the selected upper and lower monic arms.  Then the Hall slack has the exact
local form

```text
2 |union_(O in T) M(O)| - sum_(O in T)|O|
 =sum_(X met by T)(2-r_X(T)-p_X(T)+q_X(T)).
```

Every local summand is nonnegative except when all three arms of a type `00`
or type `33` mesh are selected, when it is `-1`.  For the family of all
orbits the sum is exactly Claim 30's terminal magnitude surplus.  Thus the
universal sufficient target is to exclude a connected family of complete
arrow orbits with negative total subset curvature.  This exclusion is not
included.

In the exact 748-state `GF(2)` terminal corpus, comprising 60,446 arrows,
32,708 meshes, 4,028 finite arrow orbits, and 23 cyclic arrow orbits, every
orbit-expanded graph has a left-saturating matching.  The local doubled graph
using only immediately adjacent meshes fails in 339 states.  Moreover, for
all 4,323 three-arm meshes in this corpus, every orbit family fully occupying
that mesh has strictly positive Hall slack; this is checked by a forced
maximum-closure minimum cut.  These finite assertions are
`verified-computationally` only in the displayed scope.  Universally, the
stronger strict statement would prove both Hall and strict terminal surplus
whenever a three-arm mesh exists, but it is not included.

Among the 4,323 forced closures, 182 are proper.  They have 719 partial
boundary-mesh occurrences, all with profile `(alpha,r,p,q,delta)=(2,1,1,0,0)`:
one selected arm at a mixed two-mesh, upper monic and lower epic.  No proper
optimal closure in this scope has a partial three-mesh boundary.  This is
`verified-computationally`, not a universal reduction.

Evidence:

[`2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md`](notes/2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md)

[`arrow-orbit-mesh-hall.md`](../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)

Dependencies: Claims 30, 36, and 62; Hall's marriage theorem; the linked
exact QPA computation for the finite census.

### 68. Hook-cut branching-block curvature

Status: proved/agent; verified-computationally in the stated finite scope

Statement: Continue with Claim 67.  Form equivalence classes of
arrow-translation orbits by identifying all orbits through each three-mesh
and the two orbits through every nonmixed two-mesh.  These are the hook-cut
branching blocks.  At a mixed two-mesh, direct an edge from the block of its
upper-monic/lower-epic arm to the block of the other arm, counting meshes
with multiplicity.  Put

```text
w(C)=sum_(three-mesh X in C)(q_X-p_X-1).
```

For any union `U` of complete branching blocks, its Claim 67 curvature is

```text
delta(U)=sum_(C in U)w(C)+2 e_in(U),
```

where `e_in(U)` counts directed mixed-hook edges from an unselected high
block into a selected low block.  Hence positivity of every block containing
a three-mesh implies strict positive curvature for every such block union.
Reduction of an arbitrary minimal nonpositive orbit family to a block union,
and universal block positivity, are not included.

In Claim 67's exact 748-state corpus there are 622 branching blocks
containing three-meshes and all have positive weight.  There are 66 directed
block-pairs represented by 200 mixed-hook mesh occurrences.  Their aggregate
length and weight profiles and their actual mesh partitions equal those of
Claim 45's 622 tau blocks in every state.  These assertions are
`verified-computationally` only in the stated scope.  Universal blockwise
identification would require excluding a nonmixed two-mesh strip joining two
separated three-mesh runs, which is not included.

The multiplicity-aware orbit--retained-mesh incidence multigraphs of these
622 blocks all have positive first Betti number, ranging from 2 to 29.  Thus
their verified positive weights are not consequences of ordinary tree or
forest Euler characteristic.  This is again finite diagnostic evidence only.

Evidence:

[`2026-08-31-042827-hook-cut-branching-block-reduction.md`](notes/2026-08-31-042827-hook-cut-branching-block-reduction.md)

[`arrow-orbit-mesh-hall.md`](../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)

Dependencies: Claims 30, 62, and 67; the linked exact QPA computation for
the finite census.

### 69. Degree-ranked strip continuations and aligned reserve exceptions

Status: proved/agent

Statement: Continue with Claim 61 in a representation-finite module
category.  For a fixed-cokernel monic strip

```text
f_r: tau X_r -> X_(r+1),                 0<=r<=n,
```

the right degrees are finite and satisfy

```text
d_r(f_0)<d_r(f_1)<...<d_r(f_n).
```

At a finite three-mesh endpoint, let `i` be the middle-summand index of the
lower monomorphism `f_n`.  Every upper monomorphism at an index distinct from
`i` has right degree strictly larger than `d_r(f_n)`.  If `p>0` but there is
no such distinct-index upper monomorphism, the endpoint necessarily has type
`(p,q)=(1,3)` and its unique upper monomorphism is aligned at `i`.

Dually, every distinct-index lower epic continuation of a fixed-kernel epic
strip has left degree strictly larger than the upper epic endpoint.  If
`q<3` but there is no such continuation, the endpoint necessarily has type
`(p,q)=(0,2)` and its unique lower epimorphism is aligned with that endpoint.
Both aligned exceptional types have positive branching weight
`q-p-1=1`.

The strict ranking excludes directed cycles made from distinct-index strip
continuations, but it does not prove Claim 61's no-second-fork assertions: a
finite ranked chain can cross more than one three-mesh before reaching the AR
boundary.

Evidence:

[`2026-08-31-050956-degree-ranked-continuations-and-block-topology.md`](notes/2026-08-31-050956-degree-ranked-continuations-and-block-topology.md)

Dependencies: Claims 61--62; radical nilpotence in a representation-finite
module category; Liu, *Degrees of irreducible maps and the shapes of
Auslander--Reiten quivers*, Lemma 1.3 and its corollary, and their left-degree
duals.

### 70. Mixed-hook carrier cycles and reduced isolation census

Status: verified-computationally in the stated finite scope

Statement: In Claim 67's exact 748-state corpus, the raw directed quotient of
hook-cut blocks has directed cycles in exactly two states,
`incidence_6_28_terminal_0` and `incidence_6_35_terminal_0`.  In each case
the cycle consists of a weight-two block containing four three-meshes and a
branching-empty carrier made from one type `00` and one type `22` two-mesh.
Thus raw mixed-hook acyclicity is false.

Suppress branching-empty internal blocks: join two distinct blocks
containing three-meshes when a directed mixed-hook path connects them with
only branching-empty internal vertices.  The resulting reduced graph has no
edges between distinct branching blocks in any of the 748 states.  There are
exactly two self-returns, namely the raw cyclic examples above.  Their
branching blocks have respective type profiles

```text
(33,12,02,03),                 (00,12,03,13),
```

and weight two.  The reduced isolation and aligned positive types are finite
diagnostics only; no universal carrier-isolation theorem is included.

Among the 92 branching-empty blocks incident with mixed hooks, there are 20
distinct topology/incidence profiles; their incidence first Betti number can
be three and their incoming and outgoing hook multiplicities can be six and
four.  Hence the empty carriers are not generally paths.  Exactly four
carrier occurrences have both incoming and outgoing hooks: the two displayed
self-returns, one empty-to-empty passage, and one passage from a weight-six
branching block to an empty block.  This richer profile is again
`verified-computationally` only in the stated scope.

Evidence:

[`2026-08-31-054611-mixed-hook-carriers-and-raw-cycle-obstruction.md`](notes/2026-08-31-054611-mixed-hook-carriers-and-raw-cycle-obstruction.md)

[`2026-08-31-060853-empty-carrier-topology-and-strategic-pivot.md`](notes/2026-08-31-060853-empty-carrier-topology-and-strategic-pivot.md)

[`arrow-orbit-mesh-hall.md`](../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)

Dependencies: Claims 68--69; the linked exact QPA computation for the finite
census.

### 71. Block-union boundary-leaf identity

Status: proved/agent; verified-computationally in the stated finite scope

Statement: Continue with Claims 67--68.  Let `U` be a union of complete
hook-cut branching blocks.  Let `u(U)` count the one-meshes met by `U`, let
`b(U)` count the mixed two-meshes with exactly one arm orbit in `U`, let
`f(U)` count the finite arrow-translation orbits in `U`, and let `t(U)`
count the three-meshes met by `U`.  Then Claim 67's curvature is exactly

```text
delta(U)=u(U)+b(U)-f(U)-t(U).
```

Hence strict curvature of such a nonempty union is equivalent to

```text
u(U)+b(U)>=f(U)+t(U)+1.
```

For one branching block `C`, write `h_in(C),h_out(C)` for the incoming and
outgoing crossing mixed-hook occurrences.  Its Claim 68 weight has the
oriented form

```text
w(C)=u(C)+h_out(C)-f(C)-t(C)-h_in(C).
```

Thus block positivity is equivalent to the same right side being at least
one.  These identities follow by counting mesh passages along each complete
arrow orbit; all internal two-mesh terms cancel.  They do not prove the
boundary-leaf inequality or reduction of an arbitrary orbit family to a
block union.

The schema-5 exact verifier checks the oriented identity on all 622
branching blocks in the 748-state corpus.  There are 33 boundary profiles;
588 blocks have no crossing hook, 34 have a crossing hook, and only the two
positive self-return blocks of Claim 70 have an incoming hook.  These profile
counts are `verified-computationally` only in that scope.

Evidence:

[`2026-08-31-062958-block-union-boundary-leaf-identity.md`](notes/2026-08-31-062958-block-union-boundary-leaf-identity.md)

[`arrow-orbit-mesh-hall.md`](../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)

Dependencies: Claims 67--68; the definition of finite and cyclic
arrow-translation orbits; the linked exact QPA computation for the finite
profile.

### 72. Monochromatic three-middle factor-order extremality

Status: proved/agent

Statement: Let

```text
0 -> A -> B_1 direct_sum B_2 direct_sum B_3 -> X -> 0
```

be an almost-split sequence whose six component maps are monomorphisms.  For
each lower component `b_j:B_j->X`, put `C=coker(b_j)` and let `q:X->C` be
the quotient.  In Claim 31's total factor order of quotient maps arising
from irreducible monomorphisms with cokernel `C`, `q` is the extremum
opposite the canonical one-middle anchor.  Equivalently, there is no
inequivalent irreducible-monomorphism quotient `q':X'->C` with `q'=qs`.

Dually, at an all-epic three-middle almost-split sequence, every upper
component's kernel inclusion is the extremum opposite its canonical
one-middle anchor in the total factor order for that kernel.

Consequently a fixed cokernel occurs on at most one lower monic arm among all
type `33` meshes, and a fixed kernel occurs on at most one upper epic arm
among all type `00` meshes, including different arms of the same mesh.  The
theorem concerns the complete factor order: it does not imply that the
critical occurrence and anchor are joined by two-middle mesh smoothings, and
it does not by itself prove Claim 71's boundary-leaf inequality.

Evidence:

[`2026-08-31-083807-three-middle-factor-order-extremality.md`](notes/2026-08-31-083807-three-middle-factor-order-extremality.md)

Dependencies: Claims 31, 56, and 60; the irreducible-monomorphism criterion
of Auslander--Reiten--Smalø, Proposition V.5.6; uniqueness and minimalization
of right almost-split maps in a Krull--Schmidt category; duality.

### 73. Fixed-charge factor-order cover dichotomy

Status: proved/agent

Statement: Let `q_0:N_0->C` and `q_1:N_1->C` be quotient maps arising from
irreducible monomorphisms between indecomposables with the same cokernel.
Suppose `q_0=q_1s` and their inequivalent classes are consecutive in Claim
31's factor order.  If `N_1` is nonprojective and `alpha(N_1)=2`, then the
two irreducible monomorphisms are exactly the opposite monic arms of the
almost-split sequence ending at `N_1`.

Dually, consecutive fixed-kernel inclusions are opposite epic arms of a
two-middle mesh whenever the source of the occurrence nearer the canonical
anchor is noninjective and the almost-split sequence starting there has two
middle summands.

Consequently, in Claim 30's terminal category, every factor-order cover is
one of the following: an opposite-arm two-middle smoothing, a cover whose
nearer occurrence is incident with a three-middle mesh, or a cover at the
projective/injective AR boundary.  At the two-middle alternative, a nonmixed
smoothing remains inside one hook-cut branching block and a mixed smoothing
crosses one of Claim 68's hook cuts.  No global Hall or block-positivity
assertion is included.

Evidence:

[`2026-08-31-085608-factor-order-cover-dichotomy.md`](notes/2026-08-31-085608-factor-order-cover-dichotomy.md)

Dependencies: Claims 31--32; factorization through a minimal right
almost-split map; exactness of the two-middle mesh; duality.

### 74. Three-middle factor-order escape through the mixed bridge

Status: proved/agent

Statement: Let

```text
0 -> A -> B_1 direct_sum B_2 direct_sum B_3 -> X -> 0
```

be almost split, let `b_j:B_j->X` be monic, put `C=coker(b_j)`, and let
`q:X->C` be the quotient.  If an inequivalent quotient `q':X'->C` arising
from an irreducible monomorphism satisfies `q'=qs`, then for some `i!=j`,
with `k` the remaining index,

```text
q'=(q b_i)r,
a_k is epic,
0 -> ker(a_k) -> B_i --q b_i-> C -> 0
```

is exact.  Thus every fixed-cokernel continuation away from the canonical
anchor past a lower monic port of a three-middle mesh escapes through an
upper epic port at that same mesh and factors through the canonical mixed
bridge.  Dually, every fixed-kernel continuation past an upper epic port
escapes through a lower monic port and the dual mixed bridge.

At type `33` and type `00` respectively, the required opposite-colour escape
port does not exist, recovering Claim 72's extremality.  Together with Claim
73, the only factor-order network transitions are two-middle smoothings,
mixed-hook crossings, three-middle colour switches, and one-middle or AR
boundary termination.  No global Hall-capacity conclusion is included.

Evidence:

[`2026-08-31-090104-three-middle-factor-order-escape.md`](notes/2026-08-31-090104-three-middle-factor-order-escape.md)

Dependencies: Claims 56, 63, and 72--73; Auslander--Reiten--Smalø,
Proposition V.5.6; exactness and duality.

### 75. Two complementary escapes and their radical sum

Status: proved/agent

Statement: In Claim 74's notation, let `i,k` be the two indices different
from `j`.  Every inequivalent farther quotient `q'=qs` factors through both
complementary mixed bridges:

```text
q'=(q b_i)r_i=(q b_k)r_k.
```

Consequently both `q b_i` and `q b_k` are epimorphisms, both opposite upper
components `a_k,a_i` are epic, and the two canonical bridge sequences are
nonsplit exact.  Thus every nonlocal monic factor-order continuation at a
three-middle mesh has exactly two upper epic escape ports.  Its mesh type has
`p<=1`, with the possible sole upper monic port aligned with `j`.  Dually,
every nonlocal fixed-kernel continuation has exactly two lower monic escapes,
has `q>=2`, and its possible sole lower epic port is aligned with the chosen
upper port.

If `W_q=Im Hom(-,q)`, and `H_i,H_k` are the image subfunctors generated by
`q b_i,q b_k`, then

```text
rad(W_q)=H_i+H_k,
Im Hom(-,q') contained in H_i intersection H_k.
```

The intersection containment need not be equality.  The theorem supplies
two coupled choices, but it does not prove the minimum-depth transfer `(DT)`.

Evidence:

[`2026-08-31-100147-two-escape-three-mesh-theorem-and-cut-correction.md`](notes/2026-08-31-100147-two-escape-three-mesh-theorem-and-cut-correction.md)

Dependencies: Claims 31, 63, and 72--74; Auslander--Reiten--Smalø,
Proposition V.5.6; minimality of almost-split maps; finite functor-category
radicals; duality.

### 76. Bridge-cut waists and the intrinsic two-branch ladder quotient

Status: proved/agent

Statement: Let `0->K--l->B--h->C->0` be nonsplit.  For every nonsplit
sequence

```text
0 -> K --kappa_s-> Y_s --g_s-> D_s -> 0
```

with `g_s` irreducible and `l=v_s kappa_s`, let `w_s:D_s->C` be induced and
put

```text
F_h=Hom(-,C)/Im Hom(-,h),
S_s=(Im Hom(-,h)+Im Hom(-,w_s))/Im Hom(-,h).
```

Then `S_s` is a nonzero cyclic waist of `F_h`, and the construction recovers
the fixed-kernel factor order exactly:

```text
kappa_t factors through kappa_s
  if and only if
S_s is contained in S_t.
```

The covariant fixed-cokernel statement holds dually.

In Claim 75's three-mesh notation, put `R=rad(W_q)=H_i+H_k` and
`I=H_i intersection H_k`.  Iyama's first essential right-ladder step of the
lower monic component `b_j` is the combined monomorphism
`(a_i,a_k)^T:A->B_i direct_sum B_k`, and

```text
R/I isomorphic to Coker Hom(-,a_i) direct_sum Coker Hom(-,a_k).
```

Since `Im Hom(-,q')` is contained in `I`, this gives an exact sequence

```text
0 -> I/Im Hom(-,q') -> R/Im Hom(-,q')
  -> Coker Hom(-,a_i) direct_sum Coker Hom(-,a_k) -> 0.
```

If the two escape depths are `e_i,e_k`, the waist embedding gives

```text
length Coker Hom(-,a_i) >= e_i+1,
length Coker Hom(-,a_k) >= e_k+1.
```

Equality holds, and the two defects are uniserial, when the corresponding
escape-to-anchor intervals contain only two-middle smoothings.  The claim
does not prove `(DT)`; it isolates the remaining problem as an upper bound on
the two-branch quotient, not a generic defect-length identity.

Evidence:

[`2026-08-31-112652-bridge-defect-waists-and-two-branch-ladder.md`](notes/2026-08-31-112652-bridge-defect-waists-and-two-branch-ladder.md)

Dependencies: Claims 31, 73, and 75; Krause, Proposition 1.1; Iyama's ladder
existence and minimal-projective-resolution theorems; strictness of the
finite module tau-category; exactness and duality.

### 77. Fork extension and two-branch defect-energy transfer

Status: proved/agent

Statement: In Claims 75--76's mixed three-mesh notation, put
`K_i=ker(a_i)` and `K_k=ker(a_k)`.  The two complementary bridge sequences
are the coordinate pushouts of one exact fork sequence

```text
0 -> K_i direct_sum K_k -> A --theta-> C -> 0,
theta=h_i a_i=-h_k a_k.
```

The farther quotient `q':X'->C` lifts through `theta`, so its pullback of the
fork sequence splits.

For an occurrence `v:Y->C` put
`D(v)=length(Hom(-,C)/Im Hom(-,v))`, and for an epic occurrence `a` put
`D(a)=length Coker Hom(-,a)`.  With

```text
W=Im Hom(-,q),          W'=Im Hom(-,q'),
R=rad W,                I=H_i intersection H_k,
```

the nonlocal cover has the exact defect-energy identity

```text
D(q')-D(q)
 =1+D(a_i)+D(a_k)+length(I/W').
```

Thus its intrinsic defect interval contains one simple top and both complete
escape defects as disjoint quotient summands, with the intersection excess as
the sole additional term.  The dual statement holds.  This does not prove
factor-depth transfer, since the defect jump can be larger than one.

Evidence:

[`2026-08-31-120202-fork-extension-and-defect-energy-transfer.md`](notes/2026-08-31-120202-fork-extension-and-defect-energy-transfer.md)

Dependencies: Claims 75--76; exactness, pullback--pushout calculus, and
finite functor-category composition length.

### 78. Defect-excess rank and switch acyclicity

Status: proved/agent

Statement: For a nonsplit short exact sequence `epsilon`, its contravariant
and covariant defect functors have the same composition length by Auslander's
defect formula.  Denote this common length by `D(epsilon)`.  Orient every
monic or epic fixed-charge order from its near factor-order extremum (the
canonical one-middle anchor when the charge is nonsimple).  For an occurrence
`v` let `d(v)` be its depth from that extremum and put

```text
g(v)=D(v)-d(v)-1.
```

Then `g(v)>=0`.  Across every ordinary two-middle fixed-charge smoothing,

```text
D(far)=D(near)+1,                  g(far)=g(near).
```

At a nonlocal three-middle cover with near occurrence `v`, farther
occurrence `v'`, complementary opposite-colour escapes `e_1,e_2`, and
Claim 77 intersection excess `xi>=0`,

```text
g(v')=g(v)+D(e_1)+D(e_2)+xi,
g(v')-g(e_1)=g(v)+D(e_2)+xi+d(e_1)+1>0,
```

and symmetrically for `e_2`.  The same identities hold for the dual
epic-to-monic switch.  Hence every directed occurrence walk made from
ordinary factor-order moves toward the anchor and farther-to-escape
three-middle switches has constant `g` on ordinary moves and strict descent
at every colour switch.  No directed closed alternating walk of Claims
73--75's internal transitions exists.  This excludes the closed-network
acyclicity obstruction but does not by itself prove Claim 71's distinct-leaf
capacity or strict spare-leaf inequality.

Evidence:

[`2026-08-31-121737-defect-excess-rank-and-switch-acyclicity.md`](notes/2026-08-31-121737-defect-excess-rank-and-switch-acyclicity.md)

Dependencies: Claims 31--32 and 73--77; Auslander's defect formula;
finite-length functor duality; exactness and duality.

### 79. Injective escape-strip selection and path decomposition

Status: proved/agent

Statement: Contract the ordinary two-middle covers in every fixed-cokernel
monic and fixed-kernel epic factor order into maximal ordinary strips.  Form
the bipartite incidence graph whose left vertices are all nonlocal
three-middle covers and whose right vertices are the opposite-colour ordinary
strips containing their actual Claim 75 escapes.

Every left vertex has degree two and every right vertex has degree at most
two.  The two escapes of one cover lie in different strips.  Consequently
the incidence graph satisfies Hall's condition, and one can choose one
actual escape strip for every nonlocal cover so that no strip is chosen
twice.

After making such a choice, contract each ordinary strip and direct the
chosen switch from the strip containing the farther occurrence to its escape
strip.  Every vertex has indegree and outdegree at most one.  Claim 78's
defect excess is constant on strips and strictly decreases on selected
switches, so there is no directed cycle.  The selected graph is therefore a
disjoint union of directed paths and isolated vertices.  The result remains
valid after cutting strips at the mixed-hook boundary of a hook-cut block
union.  It removes escape-interval reuse but does not include the final
endpoint pairing which would identify the `f+t` demands with distinct
`u+b` leaves and retain the strict spare leaf of Claim 71.

Evidence:

[`2026-08-31-124313-injective-escape-strip-selection.md`](notes/2026-08-31-124313-injective-escape-strip-selection.md)

Dependencies: Claims 31, 61, 73, 75, and 78; Hall's marriage theorem; finite
path combinatorics and duality.

### 80. Complementary escape forests and strict leaf-routing reduction

Status: proved/agent; verified-computationally in the stated finite scope

Statement: In Claim 79's escape incidence graph, every connected component
is a path or an even cycle.  Alternating the two edge colours on each
component gives two injective escape selections

```text
sigma_0, sigma_1 : nonlocal covers -> ordinary strips,
```

and the two selected strips at each cover are exactly its two complementary
Claim 75 escapes.  For either colour, the selected directed strip graph has
indegree and outdegree at most one and is acyclic by Claim 78.  Thus both
complementary escape choices simultaneously form directed path forests.

Fix either forest in the full terminal category.  Let `L` be the set of its
paths containing a canonical monic or epic occurrence at a one-middle mesh.
If `u` is the number of one-middle meshes, then `|L|=2u`.  Make two labelled
copies of each finite arrow-translation orbit and each three-middle mesh.  A
finite-orbit copy is adjacent to every path in `L` containing any occurrence
of the complete orbit, and a mesh copy to every path containing one of its
six ports.  If `t>0`, choose a three-mesh and add two further copies of that
demand.  A matching saturating these

```text
2f+2t+2
```

copies proves `u>=f+t+1`, hence strict terminal surplus.  This strict
leaf-routing matching is a conditional reduction, not a universal theorem.
Using only the two boundary occurrences of a finite orbit is insufficient;
complete-orbit support is required.

In the exact 748-state `GF(2)` terminal corpus, the verifier finds no failure
of the full-orbit two-copy matching, no failure after restricting resources
to `L`, and no strict-reserve failure.  Every three-mesh choice supports the
two extra copies.  Both complementary proper-edge-colour forests separately
pass the leaf and reserve tests.  A disjoint 328-state seven-point
positive-definite incidence stratum passes the same tests, and on both
corpora the exact minimum of `|N(T)|-2|T|` over demand subsets `T`,
computed by maximum-flow closure, is at least `2` for every
mesh-containing `T` and at least `0` for every flat `T`.  These
assertions are `verified-computationally` only in that scope.

Evidence:

[`2026-08-31-133157-two-colour-escape-forests-and-strict-leaf-routing.md`](notes/2026-08-31-133157-two-colour-escape-forests-and-strict-leaf-routing.md)

[`2026-08-31-200841-seven-point-incidence-stress-stratum.md`](notes/2026-08-31-200841-seven-point-incidence-stress-stratum.md)

[`factor-order-escape-leaf-routing.md`](../../results/magnitude-module-categories/factor-order-escape-leaf-routing.md)

Dependencies: Claims 31--32, 36, 39, 75, 78--79; proper two-edge-colouring
of a bipartite graph of maximum degree two; Hall's marriage theorem; the
linked exact QPA computation for the finite scope.

### 81. Complementary path pairs need not separate finite-orbit occurrences

Status: verified-computationally in the stated finite scope

Statement: Continue with Claim 80 and label every arrow occurrence `a` by
the ordered pair `(P_0(a),P_1(a))` of path components containing it in the
two complementary escape forests.  In the exact 748-state `GF(2)` terminal
corpus, this label is not injective on every finite arrow-translation orbit.
There are 60 failing finite orbits in 22 states, and a repeated pair can have
multiplicity three.

Every proper two-edge-colouring is obtained by flipping the two colours on
connected components of the escape incidence graph.  Each of the 22 failing
states has at most seven such components, and exhaustive component flipping
finds no colouring whose path-pair label is injective on every finite orbit.
Fourteen failures have no nonlocal cover at all, so the two forests coincide
and there is no edge-colour choice.  Nevertheless both forests pass every
strict leaf-routing matching test in the whole corpus.  Hence pointwise
finite-orbit separation is strictly stronger than the observed Hall
capacity; the open proof must permit repeated visits and control a deficient
set collectively.

Evidence:

[`2026-08-31-140835-pair-signature-separation-obstruction.md`](notes/2026-08-31-140835-pair-signature-separation-obstruction.md)

[`factor-order-escape-leaf-routing.md`](../../results/magnitude-module-categories/factor-order-escape-leaf-routing.md)

Dependencies: Claim 80; exhaustive proper two-edge-colouring of graphs of
maximum degree two; the linked exact QPA computation for the finite scope.

### 82. Polarized strict leaf-routing reduction

Status: proved/agent; verified-computationally in the stated finite scope

Statement: Fix either Claim 80 escape forest and partition its canonical-leaf
paths as `L_m disjoint-union L_e`, according to whether the unique canonical
one-mesh occurrence on the path is monic or epic.  Every one-middle mesh
contributes one path of each kind, and distinct canonical occurrences lie on
distinct paths.  Hence

```text
|L_m|=|L_e|=u.
```

Let `D` contain one demand for every complete finite arrow-translation orbit
and every three-middle mesh, with the same complete-occurrence neighborhoods
as in Claim 80, restricted to one polarity.  Thus `|D|=f+t`.  If, for some
three-mesh `X` and some polarity `epsilon`, the demands in `D` together with
one additional copy of `X` match into `L_epsilon`, then

```text
f+t+1 <= u,
```

so the full terminal surplus is strict.  This polarized strict leaf-routing
condition is a conditional reduction, not a universal theorem.

Equivalently, after base Hall holds in both polarities, it is enough to show
that no three-mesh `X` belongs to a tight Hall set in both polarized
networks.  In the exact 748-state `GF(2)` terminal corpus, both base matchings
always exist.  For each of the 4,323 three-meshes, at least one polarity
supports the extra copy.  Eleven meshes in nine states fail on exactly one
side, so neither fixed polarity suffices universally in this corpus.  These
assertions are `verified-computationally` only in that scope.

Evidence:

[`2026-08-31-144542-polarized-leaf-routing-reduction.md`](notes/2026-08-31-144542-polarized-leaf-routing-reduction.md)

[`factor-order-polarity-leaf-routing.md`](../../results/magnitude-module-categories/factor-order-polarity-leaf-routing.md)

Dependencies: Claims 31--32, 36, 71, and 80; Hall's marriage theorem; the
linked exact QPA computation for the finite scope.

### 83. Minimal polarized Hall-closure dichotomy

Status: proved/agent; verified-computationally in the stated finite scope

Statement: Let `G` be a finite bipartite demand--resource graph.  An
inclusion-minimal Hall-deficient demand set `T` has

```text
|N(T)|=|T|-1,
```

and its induced incidence graph is connected with every resource of degree
at least two.  Hence that graph either contains a cycle or is a tree in which
every resource has degree exactly two.

If `G` satisfies Hall, fix a demand `X` and choose an inclusion-minimal tight
set `T` containing `X`.  Its induced incidence graph is connected; no
resource is private to a demand other than `X`; and at most one resource is
private to `X`.  Therefore it either contains a cycle or is a tree whose
unique resource leaf is `X`-private and whose other resource vertices all
have degree two.

For Claim 82's exact 748-state corpus, the eleven one-sided reserve failures
give nine distinct minimized tight closures.  Seven are non-singleton and
cyclic, with at most three demands and cycle rank one or three.  The other
two are singleton rooted trees consisting of the reserve mesh and one path.
No nontrivial rooted-tree closure occurs.  This classification is
`verified-computationally` only in that scope.

Evidence:

[`2026-08-31-150229-polarized-hall-closure-dichotomy.md`](notes/2026-08-31-150229-polarized-hall-closure-dichotomy.md)

Dependencies: Claim 82; Hall's marriage theorem; finite bipartite graph
combinatorics; the linked exact QPA computation for the finite scope.

### 84. Polarized routing does not follow from joint two-colour Hall

Status: proved/agent

Statement: There is a finite two-polarity demand--resource system in which
one copy of every demand matches in each polarity and Claim 80's joint
two-copy matching with two reserve copies of a distinguished demand exists,
but neither polarity matches one copy of every demand plus one reserve copy.

Explicitly, for demands `X,A,B`, take monic neighborhoods

```text
X:{m0,m1}, A:{m0}, B:{m2,m3}
```

and epic neighborhoods

```text
X:{e0,e1}, A:{e2,e3}, B:{e0}.
```

The sets `{X,A}` and `{X,B}` obstruct the polarized reserve on the monic and
epic sides respectively.  Jointly, match the four copies of `X` to
`m0,m1,e0,e1`, the two copies of `A` to `e2,e3`, and the two copies of `B`
to `m2,m3`.  Thus Claim 82's polarized condition is not a formal consequence
of polarized base Hall plus Claim 80's strict leaf routing.  No realization
of this abstract graph by a module category is asserted.

Evidence:

[`2026-08-31-151308-polarized-routing-is-not-a-joint-hall-consequence.md`](notes/2026-08-31-151308-polarized-routing-is-not-a-joint-hall-consequence.md)

Dependencies: Claims 80 and 82; the displayed explicit matching and tight
sets.

### 85. Monochromatic one-mesh spawning

Status: proved/agent; the finite counts are verified-computationally in
the stated scope

Statement: In Claim 30's terminal category, the kernel of an irreducible
epimorphism between indecomposables is never injective, and the cokernel
of an irreducible monomorphism is never projective.  Let

```text
0 -> tau X -> B_1 + B_2 + B_3 -> X -> 0
```

be an all-epic (type `00`) three-middle mesh with upper arms
`a_i: tau X -> B_i`.  Each kernel `K_i = ker(a_i)` is indecomposable,
nonsimple, and noninjective, and the almost-split sequence starting at
`K_i` is a one-middle mesh.  The three one-meshes so spawned are pairwise
distinct, and one-meshes spawned by different type-`00` meshes are
distinct.  Dually every all-monic (type `33`) mesh spawns three distinct
one-middle meshes through the cokernels of its lower arms, with global
distinctness across type-`33` meshes.  A one-mesh `0 -> A -> E -> Z -> 0`
absorbs at most one `00`-spawn (through `A`) and at most one `33`-spawn
(through `Z`).  Hence

```text
u >= 3 t_00,    u >= 3 t_33,    u >= ceil(3 (t_00 + t_33) / 2),
```

where `u` counts one-middle meshes and `t_00, t_33` the monochromatic
three-meshes.  In the 748-state exact corpus and the 328-state
seven-point stratum, every monochromatic port spawns as stated, with no
privacy failure; 1,643 of 1,665 spawned one-meshes lie in the same
hook-cut branching block as the spawning mesh, and the spawn charges
never coincide with an orbit-end charge of the same colour in that
scope.

Evidence:

[`2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md`](notes/2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md)

Dependencies: Claims 30--31, 56, and 72; splitting of injective
submodules and projective quotients; the linked exact QPA computation
for the finite profile.

### 86. Arrow-orbit ownership, end anchors, and polarity flips

Status: proved/agent

Statement: Continue in Claim 30's terminal category with arrow
translation `theta`.  For every one-middle mesh `W: 0 -> A -> E -> Z -> 0`
the upper arm is `theta` of the lower arm, so both arms lie in one
arrow-translation orbit `O(W)`, and `W -> O(W)` partitions the one-middle
meshes among the orbits; both arms are the canonical Claim 31/32 anchors
of their charges.  Writing `m(O)` for the number of one-meshes owned by
`O`, the sum of `m(O)` over all orbits is `u`, and in Claim 80's strict
leaf-routing graph every finite orbit demand satisfies
`|N(O)| >= 2 m(O)` through its own anchor paths, which no other orbit
owns.

Every finite orbit starts with an epic arrow out of an injective and ends
with a monic arrow into a projective.  Its kernel at the start is
noninjective and its cokernel at the end is nonprojective; when nonsimple,
these charges spawn one-middle meshes (the meshes starting, respectively
ending, at them), pairwise distinct across orbits on each side by Claim
33.  When simple, the charge is torsionless (respectively cotorsionless)
and factors through the projective (respectively injective) boundary.

Classify polarity flips along an orbit at the column from a lower arm to
its translated upper arm: a one-middle passage is always an
epi-to-mono flip; a two-middle mesh flips exactly when it is mixed
(type `(1,1)`), once in each direction, by Claim 32's crossed pairing;
and at a three-middle mesh an epi-to-mono flip occurs only at type
`(1,2)` in the nonaligned configuration, all other three-middle flip
columns being mono-to-epi.  Each finite orbit has exactly one more
epi-to-mono flip than mono-to-epi flips; cyclic orbits balance.  Summing
recovers Claim 30's identity `E_1 = ell + sum (q_X - p_X)`.  In
particular a finite orbit owning no one-mesh crosses a mixed two-middle
mesh or a nonaligned type-`(1,2)` column.

Evidence:

[`2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md`](notes/2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md)

Dependencies: Claims 30--33, 36, and 80; the definition of arrow
translation; splitting of injective submodules and projective quotients.

### 87. Boundary occurrences are far extremal

Status: proved/agent

Statement: In Claim 31's total factor order of quotient occurrences with
a fixed indecomposable mono-charge `C`, an occurrence `q_P: P -> C` with
indecomposable projective source is the far extremum (the extremum
opposite the canonical anchor) and is the unique projective-source
occurrence up to equivalence.  Dually, in a fixed-kernel factor order,
an occurrence whose kernel inclusion lands in an indecomposable
injective is the unique far extremum.  The proof is Nakayama's lemma on
the local module `P` plus splitting of surjections onto projectives; no
irreducibility of the map producing `q_P` is needed.

Consequently no charge is simultaneously a projective-boundary cokernel
label and a lower-arm cokernel of a type-`33` mesh, and no charge is
simultaneously an injective-boundary kernel label and an upper-arm
kernel of a type-`00` mesh (both would be far extrema, forcing a
nonprojective mesh target isomorphic to a projective).  With Claims 33,
72, and 85 this makes the critical and boundary spawn charges pairwise
distinct, so

```text
u >= 3 t_33 + e_mono,          u >= 3 t_00 + e_epi,
```

where `e_mono` counts finite arrow orbits with nonsimple projective-end
cokernel and `e_epi` those with nonsimple injective-start kernel.  In
the 748-state corpus and the 328-state seven-point stratum, every
boundary occurrence is uniquely far extremal in its order and the
cross-collision profile is empty.

Evidence:

[`2026-08-31-201716-boundary-occurrences-are-far-extremal.md`](notes/2026-08-31-201716-boundary-occurrences-are-far-extremal.md)

Dependencies: Claims 31, 33, 56, 72, and 85--86; Nakayama's lemma;
splitting of surjections onto projectives; duality.

### 88. Cover dichotomy, forest sinks, and leak classification

Status: proved/agent; census verified-computationally in the stated scope

Statement: In Claim 30's terminal category, the projective/injective
AR-boundary alternative of Claim 73's cover trichotomy is vacuous: no
occurring mono-charge is projective, no occurring epi charge is
injective, and by Claim 87 no factor-order cover has a
projective-source (dually injective-kernel) nearer occurrence.  Every
cover is therefore an opposite-arm two-middle smoothing or is
registered at a three-middle mesh with the two actual escapes of
Claims 74--75.

Consequently, in either of Claim 80's complementary escape forests,
the sinks are exactly the strips containing the near extrema of the
fixed-charge factor orders, and the forest components are in bijection
with the occurring charges of both polarities.  Canonical one-middle
anchor occurrences are near extrema for every charge, simple or not,
so they lie only in sink strips, and a component is a leaf path if and
only if the mesh attached to its sink charge is one-middle.  Every
nonleaf component sinks at a simple charge whose attached mesh is
monochromatic with two or three middles: all-epic of type `(0,0)` on
the mono side, all-monic on the epi side (Claim 33).  Mixed meshes
absorb no leaks, and the number of nonleaf components equals the
number of occurring simple ends of monochromatic meshes.

In the full 748-state corpus and the 328-state seven-point stratum the
`--leak-probe` census finds zero violations; nonleaf components occur
only in the incidence families (five-point: 3+3 at `alpha=2`;
six-point: 24+24 at `alpha=2` and 1+1 at `alpha=3`; seven-point:
106+106 and 6+6), while the `s5` layer, relation corpus, and all
Dynkin orientations have every component leaf and component count
exactly `2u`.  The census is `verified-computationally` in that scope
only.

Evidence:

[`2026-08-31-211138-forest-sink-leak-classification.md`](notes/2026-08-31-211138-forest-sink-leak-classification.md)

Dependencies: Claims 30--31, 33, 56, 72--75, 80, and 87; splitting of
surjections onto projectives and inclusions of injectives; minimal
right/left almost-split factorization; duality.

### 89. Leak-bound reduction to arm-charge anchoredness

Status: reduction proved/agent; hypothesis (NS) open;
verified-computationally in the stated scope

Statement: Call arm-charge anchoredness `(NS)` the assertion that the
cokernel of a monic lower arm of a three-middle mesh always has a
one-middle attached mesh, and dually for kernels of epic upper arms.
For nonsimple charges this is Claim 31; the open content is the simple
case, where Claim 31 allows the monochromatic alternative.

Granting `(NS)`: in either Claim 80 forest the minimum strip of every
monochromatic-simple charge contains no monic lower arm and no epic
upper arm of any three-middle mesh; every nonleaf component is a
single isolated strip carrying at most one three-middle arm incidence,
located at its extremal occurrence, at an upper monic arm (mono side)
or lower epic arm (epi side); and a three-middle mesh of type `(p,q)`
loses at most

```text
p + (3-q) = 2 - s,        s = q - p - 1,
```

ports to nonleaf components.  A mesh of nonnegative surplus keeps at
least four of six ports on leaf components, minus collisions.  The
proof uses the smoothing direction rule (nearer occurrence at the
lower arm) and the uniqueness of each arrow's two arm roles.

Unconditionally: the lower-arm quotient of any mesh never factors
through a projective (pull the almost-split class back from the
cokernel charge and pair with the identity), and dually upper-arm
kernel inclusions never factor through an injective.

WITHDRAWN (2026-08-31, late evening; audit resolved 2026-09-01): the
case collapse and single-stack reduction previously recorded here
rested on a false kernel-side "dichotomy" for maps out of the source
of an irreducible monomorphism (both branches drop an irreducible
map into `rad^2`).  The into-cokernel dichotomy IS a theorem
(pullback proof in
[`2026-09-01-004429-dichotomy-audit-resolution.md`](notes/2026-09-01-004429-dichotomy-audit-resolution.md)),
so the lift/factor case enumeration stands, and an `(NS)` failure
satisfies exactly one of: `q` irreducible with `X` a middle of `C`'s
mesh, or `q` factoring through every arm individually with nonsplit
pushout data (the observed case, 280 of 280).  The COLLAPSE of the
second case is what was unsound.  `(NS)` is open at every
configuration again.  The doubly monochromatic length-two stack
remains the only computationally surviving candidate failure mode,
and the stack-description lemmas survive as conditional statements,
but there is no proof that it is the only one.  See
[`2026-08-31-235613-false-dichotomy-withdrawal.md`](notes/2026-08-31-235613-false-dichotomy-withdrawal.md).
Empirical anchor from the same probe: leaking quotients are NEVER
irreducible in scope (0 of 224 in the seven-point stratum).

In the 29 + 102 + 328 incidence algebras the exact anatomy holds with
zero failures (isolated single-port nonleaf components, extremal ports,
upper-monic/lower-epic roles only, at most two criterion ports per
mesh); the remaining corpus families have no monochromatic-simple
charges at all, so `(NS)` holds across the full evidence base.

Evidence:

[`2026-08-31-222539-per-mesh-leak-bound-reduction.md`](notes/2026-08-31-222539-per-mesh-leak-bound-reduction.md)

[`2026-08-31-223858-arm-anchoredness-case-collapse.md`](notes/2026-08-31-223858-arm-anchoredness-case-collapse.md)

[`2026-08-31-230526-ns-single-stack-reduction.md`](notes/2026-08-31-230526-ns-single-stack-reduction.md)

Dependencies: Claims 30--33, 56, 72--75, 80, 87--88;
Auslander--Reiten--Smalø V.5.6; the Auslander--Reiten formula and the
almost-split socle pairing; Krull--Schmidt cancellation; duality.

### 90. Single leak per polarity and the universal four-port bound

Status: REFUTED in full (2026-08-31, same day, in two waves).  First,
four meshes in the evidence base carry two same-polarity leaks with
non-isomorphic simple charges, which live in different factor orders
and are not comparable, so Theorem 3's totality step fails.  Second,
Lemma 2 itself (leaking quotients are irreducible) is refuted
directly: no leaking quotient in the seven-point stratum is an AR
arrow (0 of 224), and its proof used a false dichotomy on
non-almost-split sequences.  The previously announced
isomorphic-charge fragment relied on Lemma 2 and is not proved by
this claim's method; it does hold under `(NS)`, trivially, as two
minima of one total order cannot differ (see
[`2026-09-01-001106-same-charge-exclusion-trivial.md`](notes/2026-09-01-001106-same-charge-exclusion-trivial.md)).  See
[`2026-08-31-234141-two-leak-refutation-sibling-rigidity.md`](notes/2026-08-31-234141-two-leak-refutation-sibling-rigidity.md)
and
[`2026-08-31-235613-false-dichotomy-withdrawal.md`](notes/2026-08-31-235613-false-dichotomy-withdrawal.md);
the degree audit is rebuilt by Claim 91.

Statement: Assume `(NS)`.  If the port at a monic upper arm `a_i` of
a three-middle mesh leaks, then its quotient `q_i: B_i -> coker(a_i)`
is irreducible (via the V.5.6 dichotomy against the arms of the
monochromatic attached mesh, with the self-pushout vanishing killing
the non-lifting branch), and its kernel inclusion is `a_i` itself.
Two leaking upper monic arms of one mesh would give two inequivalent
occurrences of the same epi charge `tau X`, comparable by Claim 31's
totality, which irreducibility and squarefreeness of the middle term
forbid.  Hence at most one upper monic and, dually, at most one lower
epic port of any three-middle mesh leaks: every three-middle mesh of
every type keeps at least

```text
4 - c_M
```

ports on distinct leaf components, `c_M` its collision count, and
type `(0,0)` and `(3,3)` meshes keep at least `5 - c_M`.  This
supersedes Claim 89's type-dependent bound `2 - s` and matches the
observed per-mesh maximum of two leaks and the observed minimum joint
mesh slack of two.  Sub-lemma `(L2)` of the endgame map is closed
under `(NS)`.

Evidence:

[`2026-08-31-232031-single-leak-per-role.md`](notes/2026-08-31-232031-single-leak-per-role.md)

Dependencies: Claims 31, 33, 56, 88--89; Auslander--Reiten--Smalø
V.5.6; squarefreeness of almost-split middle terms; duality.

### 91. Cross-column monicity, sibling rigidity, and the rebuilt degree audit

Status: proved/agent (Propositions unconditional; audit conditional
on Claim 89's `(NS)` for the leak classification);
verified-computationally in the stated scope

Statement: Let `0 -> A -> B_1+B_2+B_3 -> X -> 0` be almost split with
upper arms `a_k` and lower arms `b_k`.

(i) Cross-column monicity: if `a_i` is monic then both `b_j`, `j!=i`,
are monic; dually if `b_l` is epic then both `a_j`, `j!=l`, are epic.
Structural form (column identities): `a_j` and `b_j` induce canonical
isomorphisms `ker(b_j) ~ ker(a_i) cap ker(a_l)` and `coker(a_j) ~
X/(im b_i + im b_l)`.  Flip corollary: a three-middle column with
epic lower arm and monic upper arm forces type `(1,2)` with exactly
that shared column, so Claim 86's three-middle epi-to-mono flip
columns are precisely the distinguished columns of type-`(1,2)`
meshes, one per mesh.
Hence the type `(p,q)` lies in `{(0,0),(0,1),(0,2),(0,3),(1,2),(1,3),
(2,3),(3,3)}`, at `(1,2)` the monic upper and epic lower share a
column, and the surplus `q-p-1` is at least `-1`, with `-1` exactly
at `(0,0)` and `(3,3)`.  Claim 56's sequence holds assuming only
`a_i` monic.

(ii) Sibling rigidity: two lower monic arms with isomorphic cokernels
force all three upper arms epic (type `(0,2)` or `(0,3)`); dually two
upper epic arms with isomorphic kernels force all three lower arms
monic (type `(0,3)` or `(1,3)`).

(iii) Degree audit: leaks occupy only monic upper and epic lower
arms (at most `2-s` per mesh), consecutive collisions are exactly
adjacent sibling covers, and (i)-(ii) give every three-middle mesh at
least four ports on distinct leaf components except three residues:
`(A)` three same-polarity leaks at a type `(3,3)` or `(0,0)` mesh
with pairwise non-isomorphic simple charges (under `(NS)` a charge
leaks at most once per polarity globally: a leaking port is the
minimum of its total order, and one order has one minimum — see
[`2026-09-01-001106-same-charge-exclusion-trivial.md`](notes/2026-09-01-001106-same-charge-exclusion-trivial.md));
`(B)` three or four
adjacent sibling covers at a type `(0,3)` mesh; `(C)` long-range
collisions.  All three residues are unobserved in the evidence base
(no mesh has three leaks or two collisions).  The full sibling census
over all 9,978 three-middle meshes (the collision census's 6,234
plus 3,744 Dynkin meshes it had missed) finds exactly two sibling meshes
— the two collision meshes, both type `(0,3)`, one pair each of
opposite polarities, leak-free — and only the eight allowed types,
with counts symmetric under duality.

Evidence:

[`2026-08-31-234141-two-leak-refutation-sibling-rigidity.md`](notes/2026-08-31-234141-two-leak-refutation-sibling-rigidity.md)

[`2026-09-01-000326-mesh-column-identities.md`](notes/2026-09-01-000326-mesh-column-identities.md)

Dependencies: Claims 30--31, 56, 74--75, 88--89; length additivity;
properness of irreducible maps; duality.

### 92. Tower exclusion and the equality one-step lift

Status: proved/agent (cover-free; UNCONDITIONAL — any bound path
algebra, any field, cycles allowed; see the strengthening note);
model anchors verified-computationally (26/26)

Statement: Let `A = kQ/I` with `Q` acyclic, `U` an indecomposable
projective-injective with socle `ke` (simple, essential), `B = A/ke`
the Drozd–Kirichenko rejection, `P = U/ke`.  If `P` is injective over
`B` and `rad_B P / soc_B P` has at least two nonzero direct summands,
then `A` is representation-infinite or `B` is not special biserial.
Proof mechanism: the two branch summands give distinct uniserial
length-3 submodules `V_1, V_2` of `U` over `T_2 = soc_2 U = kt + ke`
with vertex-pure tops `xi_j` at `y_j /= w` and arrows
`eps_j: y_j -> vp` carrying `xi_j eps_j = c_j t`.  If `y_1 = y_2`,
then `dim e_w A e_y >= 2` with scalar side-algebras (acyclicity):
non-distributive, so representation-infinite by Jans.  If
`y_1 /= y_2`, both compositions `eps_j alpha` (with `alpha: vp -> v`
the socle arrow, `t alpha /= 0`) survive in `B` by vertex purity of
the rejected ideal `ke`, violating the special biserial predecessor
bound at `alpha`.

Strengthening (same night): acyclicity is unnecessary.  Lemma A
(socle shift: `rad End U = {phi : phi(soc U) = 0}`, and such phi
lower the socle series) makes End U act by scalars on
`soc_3 U/soc_2 U`, so for shared tops the quotients by
`X_lambda = T_2 + k(xi_1 + lambda xi_2)` form a projective-line
family of pairwise non-isomorphic same-dimension modules —
representation-infinite for infinite `k`, and for finite `k` by
scalar extension (split basic; rep-finiteness is
extension-invariant).  For distinct tops, `eps_j alpha = mu e` would
give `0 /= c_j c_0 e = mu (xi_j · e) = 0` (composability when
`y_j /= w`, Lemma A when `y_j = w`), so both compositions survive in
`B` and the predecessor bound at `alpha` fails.  Jans and the
vertex-purity computation are no longer needed.

Consequence (equality one-step, unconditional): in the equality
induction
(`B` special biserial by induction, rejection preserving magnitude
and rank), no almost split sequence of `B` violates the BHK one-step
criterion (6) — by Butler–Ringel the only candidate is the V.5.5 mesh
of `P` in exactly the excluded configuration — hence `A` is special
biserial.  No gaps remain on the one-step lift; the equality half
of Conjecture A reduces to the terminal algebra of the rejection
chain (terminal equality forces a string algebra — Section 4 of the
localization note, inside the (L1)-(L5) terminal program).  The
earlier shared-arrow hole (note 2026-09-01-011345) lived in the
now-excluded `y_1 = y_2` case.

Evidence:

[`2026-09-01-015426-tower-exclusion-unconditional.md`](notes/2026-09-01-015426-tower-exclusion-unconditional.md)

[`2026-09-01-014458-tower-exclusion-acyclic.md`](notes/2026-09-01-014458-tower-exclusion-acyclic.md)

[`2026-09-01-011345-equality-lift-injective-tower.md`](notes/2026-09-01-011345-equality-lift-injective-tower.md)

`experiments/magnitude-module-categories/verify_tower_exclusion_models.py`

Dependencies: Drozd–Kirichenko rejection lemma (BHK magnitude.tex
526–578, verified); Butler–Ringel middle bound (cover-free);
Jans non-distributivity theorem; one-step criterion (6).

### 93. Radical-equality dichotomy and the residue (A) reduction

Status: census verified-computationally (exact, all strata);
structure proved/agent; Lemma L open

Statement: Call a column of a `(3,3)` mesh `0 -> R -> B_1+B_2+B_3 ->
X -> 0` radical-equality (radeq) when its middle is projective with
simple cokernel charge, i.e. the upper arm is the radical inclusion
`R = rad B_i` (dually at `(0,0)`).  Census over the GF(2) corpus,
incidence-5, incidence-6 with Dynkin `D4..E8`, `s5`, and poset-7:
every mesh with at least two radeq columns (435 meshes, 1016 radeq
columns) has all radeq tops anchored by a ONE-mesh with monic upper
arm — whose cokernel is the top itself, an automatic second
occurrence — and order at least 2; every leak mesh (all 10) has
exactly one radeq column, the leak, flanked by non-projective
non-injective anchored siblings.  Hence residue (A) reduces to
Lemma L: two radeq columns force each radeq charge to occur at
least twice.  Lemma L gives AT MOST ONE leak per negative-surplus
mesh (stronger than the residue needs).

Proved platform: at any `(3,3)` mesh the middle images intersect
pairwise trivially and `X/(B_a + B_b) ~ coker(a_c)`; for a radeq
pair with tops `gamma, gamma'` the quotient `Y = X/B_3` is
indecomposable with nonsplit sequences `0 -> P -> Y -> gamma' -> 0`
and `0 -> P' -> Y -> gamma -> 0`, so `Ext^1(gamma, P') /= 0` and a
nonzero non-injectively-factoring map `P' -> tau(gamma)` exists.
Refuted shortcut: `tau(gamma) ~ X/P` holds only in `D4`-like short
orbits (18 of 130 in the `D`-series).

Evidence:

[`2026-09-01-022601-radeq-dichotomy-residue-A.md`](notes/2026-09-01-022601-radeq-dichotomy-residue-A.md)

`experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py`
(`radeq_leak_mesh_profile`, `anchor_middle_profile`,
`tau_shift_profile`)

Dependencies: Claims 30–31, 87, 91; boundary-leak unification and
leak-singleton pincer (notes 2026-09-01-002454, 2026-09-01-005348);
column identities; Auslander–Reiten formula.

### 95. Direct-sum quotient identities at (0,3) meshes

Status: proved/agent (verified computationally on 6 hereditary
Dynkin meshes, 90 checks, and on all twist-3 crown (0,3) meshes)

Statement: Let `0 -> T -> M_1+M_2+M_3 -> X -> 0` be an almost
split sequence of type `(0,3)` (all upper arms `a_i` epic with
kernels `K_i`, all lower arms `b_i` monic with images `B_i` and
cokernels `C_i`).  Then for `{i,j,l} = {1,2,3}`:

```text
(P4)  X/(B_i n B_j)  ~  C_i + C_j   (direct sum),
(P5)  T/(K_i + K_j)  ~  C_l         (K_i n K_j = 0, sum direct).
```

In particular every arm cokernel of a `(0,3)` mesh is canonically a
quotient of `tau X`.  Under the triple-sibling hypothesis (all
`C_i ~ C`) the map `Phi = (q_1,q_2,q_3) : X -> C^3` yields a
dichotomy: either `D = ker Phi` is strictly smaller than the
pairwise intersections (`q_l(B_i n B_j) != 0` for every labeling),
or `D` equals every pairwise intersection, and then
`q_3 = phi q_1 + psi q_2` with `phi, psi` automorphisms of `C`, the
three (P5)-quotients `p_i : T ->> C` are `Aut(C)`-proportional with
one common kernel `N = K_i + K_j` (all pairs), and the almost split
sequence is a layered extension of `0 -> C -> C^3 -> C^2 -> 0` by
`0 -> N -> D^3 -> D -> 0`.

Evidence:

[`2026-09-01-030240-residue-B-triple-sibling-reduction.md`](notes/2026-09-01-030240-residue-B-triple-sibling-reduction.md)

`experiments/magnitude-module-categories/verify_mesh_quotient_identities.py`

Addendum (second pass): Claim 31's indecomposability of charges
collapses Case II to a self-dual two-letter shape —
`0 -> D -> X -> C+C -> 0`, `0 -> D+D -> T -> C -> 0`, all middles
indecomposable extensions of `C` by `D` with classes `f_1`, `f_2`,
`f_1 phi + f_2 psi` all nonzero — which also violates the DUAL
lemma at the same mesh (upper kernels an isomorphic triple).  The
anchor fork applies to both shared charges (one-mesh anchor, or
simple with injective/projective factoring), tying residue (B) to
Claim 93's machinery.  The 3-Kronecker meshes
`0 -> P_0 -> P_1^3 -> P_2 -> 0` show `(3,3)` triples exist over
rep-infinite algebras, so the mixed `(0,3)` polarity is essential.
Case II sub-case IIa (isomorphic middles) reduces to AR
multiplicity-freeness (Bautista; import audit pending; 0 repeated
middles in 482 cyclic-family meshes).  Third-to-fifth passes: both
in-scope sibling pairs have SIMPLE extremal charges (simple
injective mono-side, simple projective epi-side); Case II forces
`dim_k Ext^1(C, D) >= 2` (else `X` splits off a copy of `C`); a
rep-finite bound path algebra has neither parallel non-loop arrows
(Kronecker embedding) nor double loops (local quotient to
`k<x,y>/(x,y)^2`), so `dim Ext^1` between simples is at most 1 and
**Case II with both charges simple is impossible**.  Open kernel:
Case I, the nonsimple-charge branch of Case II (which requires a
branching tau-corridor between `D` and `tau C` — the `(L4)`
object), and pair-charge simplicity.

Dependencies: Claim 93 platform items 1-2; mesh exactness only (no
almost-split property is used beyond the sequence itself); addendum
uses Claim 31 (Krause).

### 96. The twist-3 crown stratum is sibling-free with chi = 6s

Status: verified-computationally (types `(D_4, s, 3)`, s = 1..4,
over GF(2)); presentation derived from the twisted repetitive
quotient

Statement: The standard representation-finite self-injective
algebras of type `(D_4, s, 3)` are presented by the 3-crown quiver
(`4s` vertices, arrows `a_{j,i} : o_{j,i} -> c_i`,
`b_{j,i} : c_i -> o_{j,i+1}` with an order-3 seam twist; relations
`a b = 0` off the uniserial route and equal socle paths), have
`dim = 14s`, `24s` indecomposables, `chi = 6s` against rank
`n = 4s` (surplus `2s`, strictly positive, DK-invariant — the
family never enters the equality induction), terminal census
`E_1 = 12s`, `E_3 = 4s`, `ell = 6s` after `4s` rejections with
three-mesh types `{(0,0): s, (0,3): 2s, (3,3): s}` and exact
Claim 30 compensation, and NO sibling pair or triple at any
3-middle mesh at either the self-injective or the terminal level:
the admissible order-3 twist acts at tau-distance `5s` and cannot
identify same-mesh charges.  Residue (B)'s danger stratum is clean.

Evidence:

[`2026-09-01-043038-twist3-crown-stratum.md`](notes/2026-09-01-043038-twist3-crown-stratum.md)

`experiments/magnitude-module-categories/verify_twist3_crown.py`

Dependencies: Claim 30 (surplus formula); Claim 91 (type law); DK
rejection comparison; Riedtmann/Asashiba type classification
(`n f` = simple count); AR knitting engine.

### 97. (0,3) charge anchoring

Status: verified-computationally (417/417 charges over six closed
strata); nonsimple half proved (Claim 31); simple half open

Statement: Every lower charge (cokernel of a monic lower arm) of a
type-(0,3) mesh over the scanned strata has a one-middle almost
split sequence (`alpha(C) = 1`) and is non-projective.  For
nonsimple charges this is Claim 31's anchor theorem; for simple
charges it is a strictly (0,3)-phenomenon — at monochromatic
meshes unanchored simple charges occur (boundary leaks).  Scope:
hereditary D4-E8, twist-3 crowns s = 1,2, nonstandard m = 3,4,
and ALL Tits-positive connected incidence posets on 4, 5, 6
points (9 + 29 + 102 algebras): 150 algebras, 139 meshes, 417
charges, zero violations.  Consequences: common-W factoring of
every sibling order chain (`q_i = w r_i` through the charge's
single arm), the Aut-lifting lemma along minimal right almost
split epis (proved), and leak localization to monochromatic
meshes.

Evidence:

[`2026-09-01-051011-mesh03-charge-anchoring.md`](notes/2026-09-01-051011-mesh03-charge-anchoring.md)

`experiments/magnitude-module-categories/verify_mesh03_charge_anchoring.py`

Addendum (same morning): the law is exactly `(NS)` (Claim 89's
arm-charge anchoredness) restricted to `(0,3)` lower arms, and the
census extends to the FULL `(NS)` scope: all 2,313 monic-lower and
epic-upper arm charges of all three-middle meshes over 151
algebras (adding D4-source) are anchored, including all 525
simple ones — the first `(NS)` evidence on the crown, nonstandard,
and complete incidence-4/5/6 strata.  Simple `(NS)`-arm charges
never occur at lower `(1,2)`/`(2,3)`/`(3,3)` or upper
`(0,0)`/`(0,1)`/`(1,2)` arms in scope (`--full-ns` probe).

Dependencies: Claim 31 (anchor fork); Claim 30 (one-mesh (1,0)
typing); AR knitting engine.

### 98. Quiver rigidity of representation-finite algebras

Status: proved/agent (elementary, cover-free)

Statement: The Gabriel quiver of a representation-finite bound path
algebra `kQ/I` (`I` admissible, split basic) has no two parallel
arrows between distinct vertices and no two loops at one vertex;
hence `dim Ext^1(S, S') <= 1` for every pair of simple modules.
Proofs: (parallel arrows `u -> v`, `u != v`) on a representation
supported on `{u, v}` with all other arrows acting as zero, every
path of length two or more acts as zero — two consecutive arrows
from the parallel pair would need `v = u` — so all relations
vanish and the Kronecker module category embeds; (double loops
`x, y` at `u`) the quotient `Lambda / <e_v : v != u>` is local with
`x, y` independent radical generators, and its further quotient
`k<x,y>/(x,y)^2` carries the pairwise non-isomorphic family
`M_lambda` (`x = [[0,1],[0,0]]`, `y = [[0,lambda],[0,0]]`).  Module
categories of quotient algebras embed fully in both cases.
Consequence used by the residue-B campaign: triple-sibling Case II
forces `dim Ext^1(C, D) >= 2` (Claim 95 addendum), so Case II with
both charges simple is impossible.  Cautionary scope note: single
loops with nonzero square occur in rep-finite algebras
(`k[x]/(x^n)` layers), and the tame dihedral algebra
`k<x,y>/(xy, yx, x^2, y^2)` shows the double-loop bound is sharp
at the finite/infinite border.

Evidence:

[`2026-09-01-030240-residue-B-triple-sibling-reduction.md`](notes/2026-09-01-030240-residue-B-triple-sibling-reduction.md)
(third and fifth passes)

Dependencies: none beyond admissibility and Krull-Schmidt; the
Kronecker and 2-loop rad-square-zero infinite families are
classical.

### 99. Dimension pincers: simple charges avoid monochromatic-adjacent arms

Status: proved/agent (elementary; census-confirmed 0/584 simple
arms at the covered types)

Statement: At a three-middle mesh `0 -> T -> M_1+M_2+M_3 -> X -> 0`
over any Artin algebra, the following arm charges are NEVER simple.
Lower cokernels: ALL slots at types `(3,3)` and `(2,3)`; both
monic-lower slots at `(1,2)`; at `(1,3)`, the two slots sharing
their index with the epic uppers (only the monic-upper-index slot
can carry a simple charge).  Upper kernels (dually): ALL slots at
`(0,0)` and `(0,1)`; both epic-upper slots at `(1,2)`; at `(0,2)`,
the two slots sharing their index with the monic lowers (only the
epic-lower-index slot can carry a simple charge).  No pincer
exists at type `(0,3)` on either side, at `(2,3)`/`(1,3)` epic
uppers, or at their duals — exactly where the census finds simple
charges.  Proof shape (type `(3,3)`, lower `b_1`): a simple
cokernel gives `dim T = dim M_2 + dim M_3 - 1`, and the monic
uppers embed `T` into `M_2` and `M_3`, forcing
`dim M_2 = dim M_3 = 1`, `dim T = 1`, and the monic upper
`T -> M_2` becomes an isomorphism — impossible for an irreducible
map.  Every other case is the same pincer: exactness plus one
monic upper (embedding `T`) or one epic lower (bounding
`dim M_i >= dim X`) squeezes a middle to dimension one and turns
an irreducible arm into an isomorphism.  Duality covers the upper
statements.  Consequence: with Claim 31, the anchoredness
hypothesis `(NS)` is a THEOREM at every arm of types `(3,3)`,
`(0,0)`, `(2,3)`, `(0,1)`, `(1,2)`, and at the pincered slots of
`(1,3)`/`(0,2)`; its open simple case lives only at type `(0,3)`
(both sides), the index-slot of `(1,3)` lowers and `(0,2)`
uppers, and `(2,3)`/`(1,3)` epic uppers with duals — matching the
census zero-cells exactly (0 simple arms among 584 at the
pincered types).

Evidence:

[`2026-09-01-051011-mesh03-charge-anchoring.md`](notes/2026-09-01-051011-mesh03-charge-anchoring.md)
(full-(NS) census table)

Dependencies: mesh exactness and additivity of length; the
mono-or-epi alternative for irreducible maps (Claim 30 item 1);
duality.

### 100. slot-free double-radeq exclusion (residue (A) without Lemma L)

Status: proved/agent (cases (alpha)/(beta) and all lemmas);
audited computationally on 151 algebras (a forbidden configuration
would have refuted the proof; none exists — 0 of 67 radeq pairs)

Statement: At a `(3,3)` mesh `0 -> R -> P+P'+B -> X -> 0` with two
radical-equality columns (projective middles `P !~ P'`, simple
upper cokernels; the non-isomorphy is automatic since the arrow
`R -> P` has multiplicity 1), write `slots(M)` for the number of
projectives having `M` as a radical summand.  Then:

1. `alpha(tau^- P) = out(P) = 1 + slots(P)` (mesh symmetry; the
   unique in-arrow of `P` comes from `rad P ~ R = tau X`, never
   injective).  Audited 84/84.
2. If `slots(P) = 0`, then `0 -> P -> X -> tau^- P -> 0` is almost
   split, so `tau^- P ~ X/P` contains `B` with codimension 1 and
   `soc(tau^- P) = soc B`.  Audited 66/66.
3. EXCLUSION: `slots(P) = slots(P') = 0` with `tau^- P` or
   `tau^- P'` injective is impossible.  (Both injective: `B`
   embeds in both, so both equal `I(soc B)` and `P ~ P'`.  One
   injective: the other has envelope `I(soc B)` of its own
   dimension, hence is injective too.)  Audited: 0 forbidden
   pairs.
4. Hence, under (H1) — leak projectives are radical-slot-free,
   which is corridor condition 1 at the leak end, verified 8/8 —
   a DOUBLE LEAK forces case (gamma): both translates
   noninjective, sharing `soc(tau^- P) = soc B = soc(tau^- P')`
   and, one level up, the same thin-mesh middle `tau^- X`.  Case
   (gamma) is realized by anchored configurations (the D4 core
   mesh; 37 audited pairs), so its leak instance is the exact
   residual of residue `(A)`; Lemma L's open content shrinks to
   that instance.

Dually at `(0,0)` meshes.  Also proved: the level-1 pincer killing
`B` injective inside case (gamma) when `X` is noninjective and
`slots(X) = slots(tau^- P) = 0`; and the correction that interior
rung meshes of leak orbits have `alpha = out(X) >= 3` (Law B), so
only the I-orbit half of the corridor law is sound.

Evidence:

[`2026-09-01-060948-double-radeq-slotfree-exclusion.md`](notes/2026-09-01-060948-double-radeq-slotfree-exclusion.md)
(`verify_double_radeq_slotfree_audit.py`: 151 algebras, 38
`(3,3)` meshes, 31 multi-radeq, 84 columns)

Dependencies: mesh symmetry of the AR quiver; radeq note item 1
(trivial intersections) and the column identity; simple socles of
indecomposable injectives; injective envelopes; Claim 93's census
vocabulary.  No covering theory.

### 101. incomparability of monic lower images

Status: proved/agent (elementary; spot-checked 144/144 pairs)

Statement: At any almost split mesh over an Artin algebra, the
images of two distinct monic lower arms are incomparable
submodules of the mesh end.  Proof: a containment factors one
irreducible arm through the other, forcing the connecting map to
be an isomorphism, which lets an automorphism of the middle zero
out a summand column — contradicting right minimality of the
minimal right almost split map.  Consequences: at a `(0,3)` mesh
with a simple lower charge `C = X/M_1`, the compositions
`q_1 b_i` (`i != 1`) are epic and `q_1 b_2 a_2 = -q_1 b_3 a_3`
is an epi `T ->> C` — the pairwise hyperplane property needs no
sibling hypothesis; dually for epic upper kernels.

Evidence:

[`2026-09-01-060948-double-radeq-slotfree-exclusion.md`](notes/2026-09-01-060948-double-radeq-slotfree-exclusion.md)
(addendum)

Dependencies: right minimality of sink maps; indecomposability of
mesh middles.  No covering theory.

### 102. the K0 ladder identity and top capture

Status: proved/agent (identity and capture theorem); ladder census
verified-computationally (37 pairs, 151 algebras)

Statement: At a `(3,3)` mesh with radeq columns `P !~ P'` whose
co-corridors are thin (slot-free levels, Claim 100 Lemma 3), the
lines `tau^-k P`, `tau^-k P'` climb shared rungs `tau^-k X` and
satisfy `[tau^-k P] - [tau^-k P'] = (-1)^k ([gamma] - [gamma'])`
in K0, where `gamma, gamma'` are the (automatically distinct)
tops.  TOP CAPTURE: at any shared thin level with
`dim tau^-k P = 1`, the pair `{tau^-k P, tau^-k P'}` equals
`{gamma, gamma'}` (simples are a K0 basis), so the level-(k-1)
one-mesh cokernels are second occurrences of BOTH tops — both are
anchored, and a double leak is impossible through any such level.
Census: all 26 both-thin pairs die at equal levels with identical
dimension sequences and are captured exactly at their unique
dimension-1 level, where socle synchrony breaks; branched pairs
(radical slots on a line) escape the window.  Residue `(A)`
reduces to (H1) slot-freeness plus the never-dim-1 exclusion
(open; the socle-synchrony propagation would close it via
`soc I = soc I' => P ~ P'`).

Evidence:

[`2026-09-01-062629-gamma-ladder-k0-identity.md`](notes/2026-09-01-062629-gamma-ladder-k0-identity.md)
(`verify_gamma_pair_ladder.py`)

ADDENDUM (06:32, proved): the CROSS-SES theorem — the B-line
interleaves the two P-lines: `0 -> U'_{k-1} -> B_k -> U_{k+1} -> 0`
and its mirror are exact at every slot-free level (snake argument
on the rung mesh, quotienting one monic line column; verified 4/4
fixtures, reverse orientations impossible).  Socle-sync
propagation reduces to essentiality of the embedded copies.

Dependencies: Claim 100 (thin meshes, sandwiches); exactness of
almost split sequences in K0; uniqueness of projective covers.
No covering theory.

### 103. ladder death structure (sync, typing, co-top capture)

Status: proved/agent (three theorems); death anatomy
verified-computationally (17/17 thin pairs)

Statement: A case-(gamma) radeq pair's thin ladder dies
SYNCHRONIZED (`m = m'`): an asymmetric death makes the injective
middle's lower arm epic (a mono out of an injective splits),
forcing `dim W_m < dim U'_m` against the survivor's monic upper —
or, if the rung dies first, kills the survivor by `out = 0`.  The
death is (D1) — the rung `W_{m-1}` injective, whose simple socle
forces submodule-level socle synchrony at level `m-1` and makes
`I, I'` injective quotients of one `I(sigma)` — or (D2) — a death
mesh of type `(0,0)`/`(0,1)` whose epic-lower kernels, when
simple, are the SOCLES of the boundary injectives and satisfy
`{delta, delta'} = {gamma, gamma'}` by the K0 simples-basis
argument (no dim-1 needed): the boundary injectives are
`I(gamma), I(gamma')` and Claim 88 forces the tops noninjective.
Census: 14 (D1) + 3 (D2), all (D2) kernels simple.  The
never-dim-1 exclusion (residue `(A)`'s last gap) reduces to
closing these two rigid ends.  ADDENDUM (06:54, proved): at a
(D2) death the socles embed in the last rung and avoid their own
kernels (effective-cone argument), `0 -> delta -> W_{m-1} -> I'
-> 0` is the structural sequence (6/6 verified), the boundary
injectives share their socle-quotient `I/soc I ~ I'/soc I' ~
W_m`, and dually `D(I), D(I')` form a two-middle double-radeq
configuration over the opposite algebra — the never-dim-1
exclusion is SELF-DUAL; also `W_m` is injective or slotted.

Evidence:

[`2026-09-01-063915-ladder-death-structure.md`](notes/2026-09-01-063915-ladder-death-structure.md)

Dependencies: Claims 100/102 (ladder), Claim 88 (epi charges
noninjective), splitting of monos out of injectives, K0 basis of
simples.  No covering theory.

### 104. cover descent through sibling translates

Status: proved/agent (dichotomy); census verified-computationally
(84/84 columns, branch (a) empty)

Statement: For a radeq column `(P, gamma)` at a `(3,3)` mesh `X`
with `X` noninjective: either `X` is a middle of `gamma`'s mesh
(the stack shape), or `gamma in top(tau^- S)` for some noninjective
sibling middle `S`.  The proof factors the cover `q_P` through the
left almost split maps of `P` and `X`; ALL slot components vanish
by uniqueness of projective covers (`Hom(Z, gamma) = 0` for
projective `Z !~ P`), and the `tau^- P`-component dies against the
mesh relation of `mesh(tau^- P)` — so the statement needs no
slot-freeness.  `tau(gamma) ~ P` is impossible, so the stack shape
requires `tau(gamma)` to be a sibling.  Census: 84/84 radeq columns
satisfy the sibling-translate branch; the stack branch never
occurs.  At a leak column this yields a nonzero epi
`tau^- S ->> gamma` from an anchored sibling translate — the
starting point for closing `(L1)`'s second branch at `(3,3)`.

Evidence:

[`2026-09-01-064736-cover-descent-sibling-translates.md`](notes/2026-09-01-064736-cover-descent-sibling-translates.md)

Dependencies: left almost split factorings; uniqueness of
projective covers; mesh relations.  No covering theory.

### 105. radeq top capture (Lemma L under (H1))

Status: proved/agent (Lemma A, Theorems B and C); SUPERSEDED in
strength by Claim 106, which removes hypothesis (H1); audited
computationally on 153 algebras (a failure would have refuted a
proof; none: 173/173, 152/152, 26/26, 52/52, 0 degenerate hits)

Statement: Let `P !~ P'` be radeq columns of a `(3,3)` mesh
`0 -> R -> P + P' + B -> X -> 0` with tops `gamma`, `gamma'`, and
assume (H1): every noninjective module on the lines
`U_k = tau^{-k} P`, `U'_k = tau^{-k} P'` is radical-slot-free.
Then, with `m` the common death level and `I = U_m`, `I' = U'_m`:

- **Lemma A.**  An almost split sequence with an indecomposable
  injective middle term has simple end term (dually for a
  projective middle).  Hence every (D1) ladder death has `dim I = 1`.
- **Theorem B (death-socle rule).**  `soc I = gamma` and
  `soc I' = gamma'` for `m` even, swapped for `m` odd; and
  `m_gamma(R) = m_gamma'(R)`.  (K0 ladder identity at level `m`
  plus Cartan symmetry `m_S(I(T)) = m_T(P_S)`.)
- **Theorem C (capture).**  `gamma ~ U_j` or `gamma ~ U'_j` for some
  `1 <= j <= m`, and likewise `gamma'`.  Consequently
  `alpha(gamma) = alpha(gamma') = 1`: both tops are anchored by the
  one-mesh below them on the ladder, a second mono-occurrence.
  (The function `s = dim Hom(gamma, -)` is additive on line meshes
  not ending at `gamma`, `s(P) = s(P')` since `soc P = soc R`, and
  `s(I) - s(I') = +-1` by Theorem B.)

Hence, under (H1), a `(3,3)` mesh has at most one leaking column
(Claim 93's Lemma L holds), and the never-dim-1 exclusion of
Claims 102/103 is closed.  Residue `(A)` reduces to (H1) plus two
scope questions: that a leak column has a projective middle, and
the terminal/ambient meaning of "projective".  Census beyond (H1):
all 86 radeq columns at multi-radeq meshes, including the 29 with a
branched line, have `alpha(top) = 1` and at least two occurrences.

Evidence:

[`2026-09-02-083356-radeq-top-capture-theorem.md`](notes/2026-09-02-083356-radeq-top-capture-theorem.md)
(`verify_radeq_capture_theorem.py`, `verify_radeq_top_anchoring_census.py`)

Dependencies: Claims 100, 102, 103 (ladder structure, reproved in
the note); exactness of almost split sequences under `Hom(S, -)`;
Cartan symmetry; simple essential socles of indecomposable
injectives.  No covering theory.

### 106. shared-radical anchoring (Lemma L, unconditional)

Status: proved/agent (Theorems 1 and 2); audited computationally
on 481 algebras (153 audit strata + 328 seven-point incidence):
1585/1585, 2229/2229, 682/682 — a failure would have refuted a proof

Statement: Let `A` be a basic representation-finite bound path
algebra over an algebraically closed field.

- **Theorem 1 (one-arrow anchoring).**  For a simple nonprojective
  `gamma = S_x` with `R = rad P_x`, the middle term `E` of the
  almost split sequence ending at `gamma` embeds in `I(top R)`.
  Hence `alpha(gamma) <= #{arrows starting at x}`, and
  `alpha(gamma) = 1` when exactly one arrow starts at `x`.
  (The inclusion `tau gamma -> nu P(R)` is not split, so it factors
  through the left almost split map; a length count makes the
  factoring map an isomorphism onto its image.)
- **Theorem 2 (shared radicals).**  If `P !~ P'` are indecomposable
  projectives with `rad P ~ rad P' != 0`, then `top(rad P)` is
  simple and `alpha(top P) = alpha(top P') = 1`.  (Two arrows out
  of `x` with the same targets as two arrows out of `x'` give a
  Kronecker or four-cycle path algebra as a quotient of `A`,
  contradicting representation-finiteness by Gabriel's theorem;
  then Theorem 1.)

Corollary: at a `(3,3)` mesh with two radeq columns both tops are
anchored — Claim 93's Lemma L holds with no hypothesis, and Claim
105's (H1) is removed.  Residue `(A)` reduces to Lemma Y: at a
`(3,3)` mesh an upper monic arm with simple unanchored cokernel has
projective middle (census: 5/5 across 481 algebras; false at types
`(1,2)`, `(1,3)`, `(2,3)`).

Evidence:

[`2026-09-02-092335-shared-radical-anchoring-theorem.md`](notes/2026-09-02-092335-shared-radical-anchoring-theorem.md)
(`verify_one_arrow_anchoring.py`, `verify_shared_radical_anchoring.py`,
`verify_unanchored_charge_occurrences.py`,
`verify_three_mesh_unanchored_columns.py`)

Dependencies: the Nakayama-functor description of `tau`; left
almost split factorization; Gabriel's theorem for path algebras;
`rad P_x / rad^2 P_x` as the arrow space at `x`.  No covering
theory.

### 107. occurrence-chain top transfer and radeq leak isolation

Status: proved/agent (Propositions 1--4, Theorem 5 under its chain
hypothesis); chain hypothesis and identities verified-computationally
on 556 algebras (153 audit strata, 75 corpus, 328 seven-point):
transfer exact at all 118 unanchored columns, simple rungs only at
out-degree one

Statement: Let `(a: A -> B)` be a monic upper arm of an almost split
sequence with simple cokernel `S_x`.

- **Two-mesh transfer.**  In an almost split `0 -> M' -> M (+) N' ->
  N -> 0` with `M -> N` mono, the arm `M' -> N'` is mono with the same
  cokernel, and `h_c(M) - h_c(N) = h_c(M') - h_c(N')` for every simple
  `S_c !~ M'` (minus one when `M' ~ S_c`), where `h_c` is the top
  multiplicity of `S_c`.
- **Chain transfer.**  If `B` is nonprojective, the chain `N_0 = B`,
  `M_{k+1} = tau N_k`, `N_{k+1}` = complementary middle (through
  two-middle meshes) reaching a projective ends at `N_m = P_x`,
  `M_m = rad P_x`, and `h_c(A) - h_c(B) = #arrows(x -> c) - #{k >= 1 :
  M_k ~ S_c}`.  With no simple rung in `T_x`, `top A` contains
  `top rad P_x` with multiplicities.
- **(3,3) structure.**  At a `(3,3)` mesh, `soc B_j ~ soc A`,
  `soc X ~ soc A (+) soc A`, `A -> B_j` is essential, `B_j =
  pi^{-1}(coker a_j)` inside `I(A)` for `pi: I(A) -> Omega^{-1}A`,
  and the mesh is the pullback of the cosyzygy sequence along
  `X -> Omega^{-1}A`.  For a simple-cokernel column,
  `dim Ext^1(S_x, A) = h_x(X)`, and if `h_x(X) = 1` then
  `Ext^1(S_x, B_1) = 0` and `S_x` is not in `top(tau^- B_1)`.
- **Radeq leak isolation (Theorem 5).**  A `(3,3)` mesh cannot carry
  a radeq leak column `B_1 = P_{x_1}` together with a second leak
  column `S_{x_2}` whose chain has no simple rung in `T_{x_2}`:
  `T_{x_2}` would lie in `T_{x_1} = top A`, two vertices would share two
  arrow targets, and the separated quiver would contain a four-cycle
  (representation-infinite by the radical-square-zero theorem).

Consequence: residue `(A)` (three leaks at one `(3,3)` mesh) reduces,
via Claim 106 and Theorem 5, to the case of three nonprojective
middles, which Lemma Y' would exclude: at a `(3,3)` mesh a column
with simple cokernel and nonprojective middle has out-degree one
(76/76 in scope; out-degree at least two forces a projective middle,
6/6; the law fails at the other three-middle types).

Evidence:

[`2026-09-02-102241-three-mesh-chain-transfer-and-radeq-isolation.md`](notes/2026-09-02-102241-three-mesh-chain-transfer-and-radeq-isolation.md)
(`verify_occurrence_chain_transfer.py`,
`verify_three_mesh_middle_outdegree.py`,
`verify_three_mesh_column_invariants.py`)

Dependencies: Claims 31, 93, 98, 106; left/right almost split
factorization; exactness of `Hom(-, S_c)`; the stable equivalence
`tau`; the separated-quiver criterion for radical-square-zero
algebras (Auslander--Reiten--Smalo, Chapter X, locator unverified).
No covering theory.

### 108. three-leak exclusion under the local-top law

Status: proved/agent (Lemmas 1--2, Theorem 3 under hypotheses
(H-thin) and (H-local)); both hypotheses verified-computationally as
exact laws on 481 algebras (thin chains 118/118 at out-degree at
least two; `|top A| <= n_x + 1` at all 436 `(3,3)` simple-cokernel
columns)

Statement: At a `(3,3)` mesh with a thin simple-cokernel column
`(A -> B_i, S_{x_i})`, `psi_i: rad P_{x_i} -> A` is surjective iff
`|top A| = n_{x_i}` (Lemma 1); if it is surjective but not injective
with chain length one and `S_{x_i}` absent from `rad P_{x_i}`, its
kernel is simple (Lemma 2).  **Theorem 3.**  Three columns with
pairwise distinct simple unanchored cokernels, all thin, with
`|top A| <= n_{x_i} + 1` for each `i`, force a four-cycle or a hexagon
in the separated quiver of `Lambda`, so `Lambda` is
representation-infinite.  Hence a representation-finite algebra has
at most two such columns at any `(3,3)` mesh: residue `(A)` holds
under (H-thin) and (H-local).  Case A (some `|top A| = n_i`) contains
Claim 107's Theorem 5; Case B (all `|top A| = n_i + 1`) forces
`n_1 = n_2 = n_3 = 2` and the hexagon `x_1 -> q_2, q_3`,
`x_2 -> q_1, q_3`, `x_3 -> q_1, q_2`.

Addendum: residue `(A)` equally follows from `top X = (+) S_{x_i}` at
the three-leak mesh or from overlap at least three among the target
sets; a radical slot at `A` is impossible there; exact laws over 143
`(3,3)` meshes: `|top A| = 1` unless a radeq leak is present, `|top X|
= |soc A| + 2`, `n_x <= 2` (see
[`2026-09-02-104806-three-leak-overlap-forms-and-start-term-laws.md`](notes/2026-09-02-104806-three-leak-overlap-forms-and-start-term-laws.md)).

Evidence:

[`2026-09-02-103833-three-leak-exclusion-under-local-top.md`](notes/2026-09-02-103833-three-leak-exclusion-under-local-top.md)
(`verify_three_mesh_middle_outdegree.py`,
`verify_occurrence_chain_transfer.py`)

Dependencies: Claims 98, 106, 107; Nakayama's lemma; the left almost
split property; the separated-quiver criterion for
radical-square-zero algebras.  No covering theory.

### 109. three-leak exclusion, ladder form

Status: proved/agent (Theorem 1 under its hypotheses); hypotheses
verified-computationally in scope (no injective co-slot at `A` or at
any `tau B_j` over 139 `(3,3)` meshes of 481 algebras; `tau A` maps
onto every one-middle `tau B_j`, 9/9)

Statement: Let a `(3,3)` mesh have three columns with pairwise
distinct simple unanchored cokernels `S_{x_j}`, all with occurrence
chains of length one (so `tau B_j = rad P_{x_j}`), and suppose neither
`A = tau X` nor any `rad P_{x_j}` is a direct summand of `I/soc I` for
an indecomposable injective `I`.  Then `Lambda` is
representation-infinite.  Mechanism: `A` is nonprojective, its mesh
has middles exactly the three radicals, so
`|top A| = n_1 + n_2 + n_3 - |top tau A| + [tau A simple]`; each
radical's mesh is one-middle with middle `tau A`, so `tau A` maps
onto every radical and `top(tau A)` covers all three target sets;
hence the arrow graph from `x_1, x_2, x_3` to the union `U` of their
targets has at least `2|U|` edges on `3 + |U|` vertices, a cycle for
`|U| >= 3`, while `|U| = 2` makes two vertices share two targets.
Together with Claim 108 this gives residue `(A)` two independent
sufficient conditions; the common open content is the case of
occurrence chains of length at least two at a three-leak mesh.

Evidence:

[`2026-09-02-110601-three-leak-exclusion-ladder-form.md`](notes/2026-09-02-110601-three-leak-exclusion-ladder-form.md)
(`verify_three_mesh_coslot_census.py`)

Dependencies: Claims 98, 106, 107; mesh symmetry of the
Auslander--Reiten quiver; the separated-quiver criterion.  No
covering theory.

## Former section header

The former catalog placed this header before former Claim 110:

> ## Theory-development program (from 2026-09-04)
>
> The claims below belong to the theory exploration authorized on 2026-09-04
> (cover-free proof campaign paused).  They concern magnitude itself, not the
> cover-free proof.

## Former text of retained entries

Retained entries were renumbered and lightly compacted. Their complete former
text is preserved here so that no wording is lost.

<!-- former 1, now 2 -->

### 1. Top--socle weighted mesh formulas

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a representation-finite bound path
algebra of rank `n`, using the unvalued Auslander--Reiten-quiver conventions of
Børve--Horiatakis--Kalck.  For every nonprojective indecomposable `X`, let
`alpha(X)` be the number of indecomposable middle summands, with multiplicity,
in the almost-split sequence ending at `X`, let `t(X)` be the composition
length of `top X`, and let `u(X)` be the composition length of `soc(tau X)`.
If `ell` is the number of Auslander--Reiten arrows ending at projectives, then

```text
sum_X t(X)(2-alpha(X)) = ell
sum_X u(X)(2-alpha(X)) = ell,
```

and consequently

```text
chi(Lambda-mod)-n
  = sum_X (t(X)-1)(alpha(X)-2)
  = sum_X (u(X)-1)(alpha(X)-2).
```

All four sums are over nonprojective indecomposable modules.

Evidence:

[`2026-08-21-003534-magnitude-weighted-mesh-identities.md`](notes/2026-08-21-003534-magnitude-weighted-mesh-identities.md)

[`2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md`](notes/2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md)

Dependencies: none.

<!-- former 2, now 3 -->

### 2. Unit two-sided additive length equations

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a basic representation-finite bound path
algebra over an algebraically closed field.  Let `K` be its Auslander--Reiten
mesh matrix, let `d` be the vector of composition lengths of the indecomposable
modules, and let `p` and `i` be the indicator vectors of the indecomposable
projective and injective modules.  Then

```text
K^T d = p,                    K d = i.
```

In particular, the magnitude surplus is `1^T K 1-n=2E-A`, and the conjectural
inequality is a combinatorial inequality for a finite translation quiver
carrying one positive integral function with unit left and right boundary
defects.

Evidence:

[`2026-08-21-021444-two-sided-length-and-pi-reduction.md`](notes/2026-08-21-021444-two-sided-length-and-pi-reduction.md)

Dependencies: none.

<!-- former 3, now 4 -->

### 3. Thin-peak tau-factor primitive-idempotent deletion formula

Status: proved/agent

Statement: Let `A` be basic, representation-finite, and
representation-directed over an algebraically closed field. Fix a simple
`E`, its primitive idempotent `e`, and `B=A/AeA`. Put
`Q=(mod A)/[mod B]`, `phi=1-theta+tau`, and
`d_X=[X:E]=dim Q(P(E),X)`. Let `N_E,A_E,p_E` count the nonzero
indecomposables of Q, its arrows with multiplicity, and its tau-projectives;
let `x_E` count ambient arrows between these objects and `ind B`, and
`c_E` count new B-irreducibles.
The Hom-dimension matrix of Q is `phi^(-1)`, and

```text
e_E=1^T phi 1-1=(d-1)^T phi(d-1)
   =2N_E-A_E-p_E-1=L-(p_E-1)>=0,

(chi(mod A)-rank(A))-(chi(mod B)-rank(B))
  =e_E+p_E-1+c_E-x_E.
```

Here `L` is the grade of the unique sink when the unique source has grade
zero. The concrete equivalence `Q ~= T-Sp`, for the opposite projective
Hom poset T with `|T|=p_E-1`, identifies `Q(P(E),-)` with total space.
For every saturated chain of upward-closed supports from empty to T, let
`delta_i` be the radical depth of the nonzero inclusion between the
successive one-dimensional objects. Then

```text
e_E=sum_i(delta_i-1).
```

For the step `U -> U union {t}`, one has `delta_i>1` exactly when there
are pairwise incomparable `u,t,v` with `u in U` and `v outside U union {t}`.
Moreover, `e_E=0` exactly when T has width at most two, equivalently when
every surviving indecomposable has `[X:E]=1`.

Evidence:

- [Intrinsic term and support inclusions](notes/2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md)
- [Realization through a faithful quotient](notes/2026-09-10-095630-faithful-quotient-and-concrete-realization.md)
- [Direct mesh grading](notes/2026-09-10-173409-direct-mesh-grading-of-the-primitive-factor.md)
- [Boundary proof through Schur images](notes/2026-09-10-113511-zero-end-boundary-from-schur-images.md)
- [Consolidated simplified proof](SIMPLIFIED-PROOF.md), Sections 2--6 and 9 for the parts used in the conjecture; independent audit pending.
- [Direct count and local deletion](notes/2026-08-26-104221-direct-count-and-local-directed-deletion.md)
- [Independent audit of the earlier deletion proof](notes/2026-08-27-224753-independent-cycle11-mathematical-audit.md)

Dependencies: none.

<!-- former 9, now 5 -->

### 9. Representation-directed primitive-deletion monotonicity

Status: proved/agent

Statement: Let `C` be a locally bounded category over an algebraically closed
field which is locally representation-finite and whose finite-dimensional
module category has no cycle of nonzero nonisomorphisms. For an object `x`,
put `B=C/(x)` and define

```text
rho_C(X)=2 [X is nonprojective]-indeg_C(X).
```

Extending `rho_B` by zero on modules nonzero at `x`, the finite local change
satisfies

```text
Delta_x(C)=sum_X(rho_C(X)-rho_B(X))
          =epsilon(Q_x)+c_x-r_x>=0,
```

where `Q_x=(mod C)/[mod B]`, `epsilon` is Claim 3's intrinsic term, and
`c_x,r_x` count new arrows and meshes. Equality forces `dim_k X(x)=1` for
every indecomposable `C`-module nonzero at `x`. In particular,
`chi(mod A)>=rank(A)` for every basic representation-finite
representation-directed algebra `A`.

Evidence:

[`2026-09-10-113511-zero-end-boundary-from-schur-images.md`](notes/2026-09-10-113511-zero-end-boundary-from-schur-images.md)

[`2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md`](notes/2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md)

[Consolidated simplified proof](SIMPLIFIED-PROOF.md), Sections 2--9 for the finite-dimensional case; independent audit pending.

[AR comparison by separated extension supports](notes/2026-09-22-190818-ar-comparison-by-separated-extension-supports.md), parts 4–5, replaces the finite-dimensional compensation argument without zero-or-one Ext bounds.

[`2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md`](notes/2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md)

[`2026-08-26-104221-direct-count-and-local-directed-deletion.md`](notes/2026-08-26-104221-direct-count-and-local-directed-deletion.md)

[`2026-08-26-111029-minimal-local-curvature-package.md`](notes/2026-08-26-111029-minimal-local-curvature-package.md)

[`2026-09-10-085127-deletion-order-average-without-finite-covers.md`](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md)

Dependencies: Claim 3.

<!-- former 10, now 6 -->

### 10. Directed zero surplus forces multiplicity-free modules

Status: proved/agent

Statement: Let `A` be a basic representation-finite,
representation-directed bound path algebra over an algebraically closed
field.  If `chi(A-mod)=rank(A)`, then every indecomposable `A`-module is
composition-multiplicity-free.  Consequently `A` is special biserial.

Evidence:

[`2026-08-21-111643-representation-directed-equality.md`](notes/2026-08-21-111643-representation-directed-equality.md)

Dependencies: Claims 3 and 9.

<!-- former 11, now 10 -->

### 11. General deletion and port-graph Euler formulas

Status: proved/agent

Statement: Let A be basic and representation-finite over an algebraically
closed field, e any idempotent, B=A/AeA, D=(mod A)/[mod B], and
q=n(A)−n(B). Let c be the total increase of irreducible dimensions between
B-modules on restriction to mod B, r the number of almost split B-sequences
not almost split over A, z the number of ambient crossing arrows, and t the
number of ambient almost split sequences with exactly one B-endpoint.
With delta=z−t, one has delta≥0 and

```text
sigma(A)−sigma(B)=chi(D)−q+c−r−delta.
```

For primitive e this is equivalently sigma(A)−sigma(B)=R_E+c−r, where
R_E=|I_E|−a_E+t_E−1, I_E is the surviving indecomposable set, and a_E,t_E
count ambient arrows and meshes with at least one endpoint in that set.
Directed primitive deletion has delta=0 and R_E=chi(D)−1.

Moreover, form the port graph of the AR quiver with one left port for each
noninjective indecomposable, one right port for each nonprojective
indecomposable, internal edges for arrows having both ports, and boundary
half-edges for arrows having one port.  If `C`, `b`, and `h` are its number
of internal connected components, boundary half-edges, and total cycle rank,
then

```text
sigma(A)=C-b-h.
```

Evidence:

[`2026-08-21-130355-cyclic-deletion-and-port-sections.md`](notes/2026-08-21-130355-cyclic-deletion-and-port-sections.md);
[general theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), part 6, for arbitrary idempotents and the quotient-magnitude formulation.

Dependencies: Claims 121 and 129 for the quotient-magnitude formulation;
the port-graph identity is independent of these.

<!-- former 12, now 11 -->

### 12. Normalized arrow-orbit decomposition

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `d_X` be the composition length of an
indecomposable `X`, and let `E` be the number of nonprojective
indecomposables.  For an AR arrow `a:X->Y`, put

```text
lambda_L(a)=d_Y/(d_X+d_(tau^-X))   if X is noninjective,
lambda_R(a)=d_X/(d_Y+d_(tau Y))    if Y is nonprojective.
```

If `O` runs over the arrow-translation orbits, then

```text
sum_a(lambda_L(a)+lambda_R(a))=2E,
S(A)=sum_O(q(O)-|O|),
q(O)=sum_(a in O)(lambda_L(a)+lambda_R(a)).
```

For a cyclic orbit written `a_j:X_j->X_(j-1)`, with `z_j=d_(X_j)`,

```text
q(O)=2 sum_j z_j/(z_(j-1)+z_(j+1)).
```

Positivity of the `z_j` alone does not make the last orbit defect
nonnegative; hence the decomposition is exact but its sign requires global
translation-quiver constraints.

Evidence:

[`2026-08-21-140838-sections-and-orbit-charge-obstruction.md`](notes/2026-08-21-140838-sections-and-orbit-charge-obstruction.md)

Dependencies: Claim 2.

<!-- former 13, now 9 -->

### 13. Eta-ladder first-Betti reduction

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `V=A/rad A`, and, for a nonprojective
indecomposable `X`, put

```text
b_1(X)=dim_k Ext^1_A(X,V).
```

For every simple `S` with nonsimple injective envelope `I(S)`, form Iyama's
eta ladder for the Nakayama pair `(I(S),tau^-(S))`, and let `W_X` be the total
multiplicity of `X` in all layers of all these ladders.  Then

```text
W_X=b_1(X)=length(top(Omega X))>=1,
sum_X (2-alpha(X))b_1(X)=ell,
chi(A-mod)-rank(A)=sum_X (alpha(X)-2)(b_1(X)-1).
```

Moreover, for every almost-split sequence

```text
0 -> tau X -> E -> X -> 0,
```

one has the local mesh inequality

```text
b_1(X)+b_1(tau X)-b_1(E)>=0.
```

Evidence:

[`2026-08-21-163652-eta-ladder-first-betti-reduction.md`](notes/2026-08-21-163652-eta-ladder-first-betti-reduction.md)

Dependencies: none.

<!-- former 14, now 8 -->

### 14. The representation-finite self-injective case

Status: proved/agent

Statement: Let `A` be a basic representation-finite self-injective bound path
algebra over an algebraically closed field.  Then

```text
chi(A-mod)>=rank(A),
```

with equality if and only if `A` is special biserial.  More precisely, for a
connected nonsemisimple component with stable Auslander--Reiten quiver

```text
ZQ/<zeta tau^(-r)>,
```

where `Q` has `d` vertices and Coxeter number `h_Q`, one has

```text
rank(A)=dr/(h_Q-1),
chi(A-mod)-rank(A)=2(r-rank(A))
                  =2r(h_Q-1-d)/(h_Q-1).
```

The surplus vanishes exactly for tree class `A`; equivalently, exactly when
the stable meshes have at most two nonprojective middle summands, which is
the special-biserial condition in finite representation type.

Evidence:

[`2026-08-21-172004-self-injective-case.md`](notes/2026-08-21-172004-self-injective-case.md)

Dependencies: Claim 2.

<!-- former 15, now 12 -->

### 15. Signed separated Gram form

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `K` be its mesh matrix, let `d` be the
composition-length vector, and let `i,p` be the injective and projective
indicator vectors.  Define

```text
             [ I       K-I   ]
L_big =      [               ],       D=(d,d),       u=(1,1),
             [ K^T-I    I    ]

b=(i,p).
```

Then `L_big` is the signed Gram matrix of the full separated AR graph (solid
incidences) together with the translation matching (dotted incidences), and

```text
L_big D=b,
<u,D>=2 rank(A),
q(u)=2 chi(A-mod),
chi(A-mod)-rank(A)=-1/2 <u,D-u>.
```

Hence the magnitude inequality is equivalent to the mixed signed-form
inequality `<u,D-u><=0`.  No positivity of this mixed pairing is asserted.
For `q(v)=v^T L_big v`, each incidence has cross coefficient `+/-2`; hence it
corresponds to two parallel lines in the standard unit-form bigraph
normalization, not one.

Evidence:

[`2026-08-21-185141-signed-bigraph-unit-form.md`](notes/2026-08-21-185141-signed-bigraph-unit-form.md)

Dependencies: Claim 2.

<!-- former 16, now 14 -->

### 16. Primitive-deletion Schur pairing

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `S` be a simple belonging to a primitive
idempotent `e`, and put `B=A/AeA`.  Split `ind A=C disjoint_union D`, where
`C=ind B`, let `H` be the Hom matrix, `K=H^(-1)`, and define

```text
h=(K_DD)^(-1),
a=(K^T 1)|_D,                  b=(K 1)|_D.
```

Let `d_X=[X:S]` on `D`, let `p,i` be the unit vectors at `P(S),I(S)`, put
`m=d_(P(S))=d_(I(S))`, and set `x=a-p`, `y=b-i`.  Then

```text
S(A)-S(B)=a^T h b-1=x^T h y-(m-1),
```

where `S(A)=chi(A-mod)-rank(A)`.  Thus primitive deletion at `S` is
surplus-monotone exactly when `x^T h y>=m-1`.  No sign assertion for this
pairing is included.

Evidence:

[`2026-08-21-193328-primitive-deletion-schur-pairing.md`](notes/2026-08-21-193328-primitive-deletion-schur-pairing.md)

Dependencies: Claim 2.

<!-- former 17, now 15 -->

### 17. Rejective factor-category Euler pairing

Status: proved/agent

Statement: Under Claim 16's hypotheses, the inclusion
`B-mod -> A-mod` is rejective, with left adjoint `L(X)=X/(AeA)X` and right
adjoint `R(X)={x | (AeA)x=0}`.  Claim 16's matrix
`h=(K_DD)^(-1)` is the Hom matrix of the factor category
`Q=(A-mod)/[B-mod]`.  If

```text
lambda_X=|L(X)|_oplus,             rho_X=|R(X)|_oplus,
ell=d-1_D+rho,                     r=d-1_D+lambda,
```

then `ell,r` are nonnegative integral vectors and

```text
x=-K_DD^T ell,                     y=-K_DD r,
x^T h y=ell^T K_DD r.
```

For the factor and reverse-factor ladders in `Q`, `d_X` is respectively the
total multiplicity of `P(S)` and `I(S)` through all radical layers.  In
particular `m-1=dim rad_Q(P(S),P(S))` counts the nonidentity return layers.

Writing `a=(K^T1)|_D`, `b=(K1)|_D`, `P=P(S)`, and `I=I(S)`, the surplus drop
also has the dual exact forms

```text
lambda(P)=rho(I)=0,
S(A)-S(B)=-ell^T b=-a^T r.
```

Equivalently, with componentwise vectors `u=1_D-rho` and
`v=1_D-lambda`,

```text
S(A)-S(B)+1=u^T K_DD v.
```

No sign of these equivalent Euler/curvature expressions is asserted.

Evidence:

[`2026-08-21-195826-factor-category-euler-pairing.md`](notes/2026-08-21-195826-factor-category-euler-pairing.md)

[`2026-08-21-215209-convex-shelling-curvature.md`](notes/2026-08-21-215209-convex-shelling-curvature.md)

Dependencies: Claim 16.

<!-- former 18, now 16 -->

### 18. Fac-shelling Schur curvature and exchange

Status: proved/agent

Statement: Let `C` be a finite quotient-closed additive subcategory of the
module category of a representation-finite algebra over an algebraically
closed field.  Let `X` be a splitting projective of `C`, put
`R=C\{X}`, and block the Hom matrix accordingly.  Then

```text
h_XX-h_XR H_R^(-1)h_RX=1.
```

If

```text
q_X=1-1_R^T H_R^(-1)h_RX,
p_X=1-h_XR H_R^(-1)1_R,
```

then the magnitude curvature of this cover is

```text
chi(C)-chi(R)=q_X p_X.
```

Consequently every complete Fac-shelling telescopes magnitude into these
local products.  In the shelling-induced unitriangular factorization `H=UL`,
their coordinate vectors are `q=L^(-T)1` and `p=U^(-1)1`.

If `X,Y` are simultaneously extreme in `C` and
`R=C\{X,Y}`, then, after possibly exchanging their names, the Schur
complement of `H_R` is

```text
S=[[1,a],[0,1]],                 a>=0.
```

Writing

```text
u^T=1_{X,Y}^T-1_R^T H_R^(-1)H_(R,{X,Y}),
v=1_{X,Y}-H_({X,Y},R)H_R^(-1)1_R,
```

the two legal orders have successive curvatures

```text
X then Y: u_X(v_X-a v_Y),        u_Y v_Y,
Y then X: (u_Y-a u_X)v_Y,        u_X v_X.
```

Thus an adjacent extreme-point exchange transfers exactly `a u_X v_Y`
between the two local terms while preserving their sum.

Evidence:

[`2026-08-21-215209-convex-shelling-curvature.md`](notes/2026-08-21-215209-convex-shelling-curvature.md)

Dependencies: none.

<!-- former 19, now 17 -->

### 19. Fac-cover right-approximation count and rank guard

Status: proved/agent

Statement: In Claim 18's setting, let `f_X:Y_X->X` be the minimal right
`R`-approximation and let `|Y_X|_oplus` be the total number of indecomposable
summands with multiplicity.  Then `f_X` is monic and

```text
q_X=1-|Y_X|_oplus<=1.
```

If `q_X<=0`, the exact sequence

```text
0 -> Y_X -> X -> Z_X -> 0
```

has `Y_X,Z_X` in `R`.  Hence `[X]=[Y_X]+[Z_X]` in `K_0(A)`, so deleting
`X` does not lower the span of the composition vectors.  A Fac-cover can
lower that span only when `q_X=1`.  No corresponding one-step rank assertion
for `p_X=0` is included.

Evidence:

[`2026-08-21-224749-shelling-rank-and-capacity.md`](notes/2026-08-21-224749-shelling-rank-and-capacity.md)

Dependencies: Claim 18.

<!-- former 20, now 7 -->

### 20. Covering reduction by averaging deletion orders

Status: proved/agent

Statement: Let `A` be a basic connected standard representation-finite algebra
over an algebraically closed field, `C -> A` its directed universal cover with group
`G`, and `x` a lift of a primitive vertex `e`. Write
`sigma(A)=chi(mod A)-rank(A)`. There is a finite set
`T subset Gx minus {x}`, of size `m`, such that Claim 9's local changes satisfy

```text
sigma(A)-sigma(A/AeA)
  = sum_{S subset T} |S|!(m-|S|)!/(m+1)! Delta_x(C/(S)).
```

The weights are positive and sum to one. Each summand is nonnegative.
Equality forces `Delta_x(C)=0`, hence every indecomposable `C`-module nonzero
at `x` has dimension one at `x`. The identity uses no residual finiteness or
intermediate finite covers. For every basic representation-finite algebra A
over an algebraically closed field, including nonstandard A, one also has
sigma(A)>=sigma(A/AeA) at every
primitive e, and sigma(A_S)<=sigma(A_T) for vertex subsets S subset T.

Evidence:

[`2026-09-10-085127-deletion-order-average-without-finite-covers.md`](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md)

[2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md](notes/2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md), Sections 1–3, for the general conclusion.

Dependencies: Claim 9 for nonnegativity and equality; the standard universal
cover and its AR orbit identifications for the identity; Claim 117's
support-function invariance for transfer to nonstandard algebras.

<!-- former 21, now 1 -->

### 21. Børve--Horiatakis--Kalck Conjecture A

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a representation-finite bound path algebra
of rank `n` over an algebraically closed field `k`. Then
`chi(Lambda-mod) >= n`, with equality if and only if `Lambda` is special
biserial.

Evidence:

[Consolidated full proof with explicit literature inputs](SIMPLIFIED-PROOF.md); independent audit pending.

[Frozen research proof, F1](notes/2026-09-10-211227-frozen-research-proof.md)

[Independent audit of F1](notes/2026-09-10-222631-independent-audit-of-frozen-proof-f1.md)

[All-orbit averaging alternative and exact hammock imports](notes/2026-09-19-182152-all-orbit-average-and-hammock-import.md)

Dependencies: Claims 3 and 9 for directed deletion; Claims 1 and 20 for the
separate F1 proof. Literature inputs and the component simplification notes
are specified in the consolidated proof.

<!-- former 22, now 18 -->

### 22. One-socle Schur correction, compensation, and boundary charges

Status: proved/agent

Statement: Let `A` be a basic representation-finite bound path algebra over
an algebraically closed field, let `0!=w in rad A` span a one-dimensional
two-sided ideal, put `B=A/(w)`, and split `ind A=ind B disjoint_union D`.
Let `K=H_A^(-1)`, `K_D=K|_(D x D)`, and for `X in D` let

```text
u_X=|X_w|_oplus,                 v_X=|X/Xw|_oplus,
rho=u-1_D,                       lambda=v-1_D.
```

If `U` and `V` are the decomposition matrices of `X_w` and `X/Xw` in
`ind B`, then

```text
H_(B,D)=H_B U,                   H_(D,B)=V^T H_B,
(K_A)_(B,B)=K_B+U K_D V^T.
```

Put `M_w=U K_D V^T` and `sigma_w=1^T M_w 1`.  Let `c_w` count new
irreducible arrows of `B-mod`, let `ell_w` count ambient meshes with both
translation endpoints in `ind B` which are not inherited by `B-mod`, and let
`r_w` count `B`-meshes not inherited from `A-mod`.  If `N_D=|D|`, `a_D` is
the number of ambient arrows internal to `D`, and `x_D` is the number crossing
its boundary, then

```text
sigma_w=u^T K_D v=c_w+ell_w-r_w,
Delta_w:=chi(A-mod)-chi(B-mod)=rho^T K_D lambda=T_w+sigma_w,
T_w=2N_D-a_D-x_D-ell_w+r_w
   =1^T K_D 1-u^T K_D 1-1^T K_D v.
```

Moreover, if `x_(C,D)` and `x_(D,C)` count ambient boundary arrows and
`t_(C,D)`, respectively `t_(D,C)`, count ambient meshes whose translation
crosses from `C=ind B` to `D`, respectively from `D` to `C`, then

```text
a:=u^T K_D1=x_(C,D)-t_(C,D)>=0,
b:=1^T K_Dv=x_(D,C)-t_(D,C)>=0,
Delta_w=(q-a)+(sigma_w-b),       q=1^T K_D1.
```

Moreover the faithful factor hammock `F_w(X)=Xw` has dimension vector `d`
with `K_D^T d=e_(P_i)` and `K_D d=e_(I_j)`.  No sign assertion for `T_w` or
`sigma_w`, `q-a`, or `sigma_w-b` is included.

Evidence:

[`2026-08-22-031851-one-socle-factor-correction.md`](notes/2026-08-22-031851-one-socle-factor-correction.md)

[`2026-08-22-051652-one-socle-schur-boundary.md`](notes/2026-08-22-051652-one-socle-schur-boundary.md)

Dependencies: none.

<!-- former 26, now 19 -->

### 26. Thin one-socle lattice correction

Status: proved/agent

Statement: Under Claim 22's hypotheses, assume `d_X=dim_k Xw=1` for every
`X in D`.  Then there is a finite poset `T` for which the factor category
`Q=(A-mod)/[B-mod]` is the incidence category of the distributive lattice
`L=Up(T)`.  Its projectives are `P=empty` and `p_t=up(t)`, and its injectives
are `I=T` and `q_t=T\down(t)`.

Put

```text
m_t={u:t<u},                     j_t=T\{u:u<t}.
```

There is an upset `s in L` such that, after indexing the active boundary
rows by `T union {star}`, the Schur correction matrix has the exact entries

```text
M(*,*)=1,
M(*,t)=1  iff t is minimal in s,
M(t,*)=1  iff t is maximal in T\s,
M(t,u)=-1 iff t=u,
M(t,u)= 1 iff u covers t,
M(t,u)= 0 otherwise.
```

Equivalently, its negative edges are the matching between the two copies of
`T`, while its positive edges are the Hasse edges, two boundary fans, and one
star edge.  This bipartite graph `G_s` is connected and

```text
sigma_w=1+beta_1(G_s),           Delta_w=beta_1(G_s)>=0.
```

In particular, every thin one-socle quotient is magnitude-monotone, with
equality exactly when `G_s` is a tree.

Evidence:

[`2026-08-29-093546-thin-one-socle-lattice-correction.md`](notes/2026-08-29-093546-thin-one-socle-lattice-correction.md)

Dependencies: Claims 22--25 and the audited Iyama minimal realization.

<!-- former 30, now 20 -->

### 30. Terminal mono--epi balance and finite degree strands

Status: proved/agent

Statement: Let `A` be a basic representation-finite algebra over an
algebraically closed field with no nonsimple projective--injective
indecomposable, and hence with at most three middle summands in every
almost-split sequence.  For the mesh

```text
0 -> tau X -> direct_sum_(i=1)^alpha(X) B_i -> X -> 0,
```

let `p_X` be the number of mono arms `tau X->B_i` and `q_X` the number of
mono arms `B_i->X`, counted with multiplicity.  If `ell` counts AR arrows
ending at projectives, then

```text
sum_X(p_X-q_X)=ell.
```

Locally, `(p_X,q_X)=(1,0)` for `alpha(X)=1`, `p_X=q_X` for
`alpha(X)=2`, and for `alpha(X)=3` every possible pair belongs to

```text
(0,0),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(3,3).
```

In particular `q_X>=p_X` at every three-arm mesh, with equality only when
all six arms are epi or all six are mono.  If `E_j` counts the `j`-middle
meshes, the terminal magnitude surplus has the exact cover-free form

```text
E_1-ell-E_3=sum_(alpha(X)=3)(q_X-p_X-1).
```

Moreover, smooth opposite arms of the same mono--epi type through every
two-arm mesh, and cut at one-arm and three-arm meshes and at the projective
and injective boundaries.  Each resulting component is a finite path.  On
epi paths Liu's left degree strictly decreases in one orientation; on mono
paths his right degree strictly decreases.  The kernel is constant up to
isomorphism along an epi path, and the cokernel is constant up to isomorphism
along a mono path.  Consequently the remaining terminal inequality is
precisely that the positive units `q_X-p_X-1` at nonmonochromatic three-arm
meshes compensate the `-1` units at monochromatic three-arm meshes.  No such
compensation or equality-lifting theorem is included.

Evidence:

[`2026-08-29-183918-terminal-mono-epi-degree-strands.md`](notes/2026-08-29-183918-terminal-mono-epi-degree-strands.md)

Dependencies: Claim 2; Krause's four-terms theorem; Liu's cover-free strict
degree comparison for opposite arms of an almost-split sequence.

<!-- former 66, now 13 -->

### 66. Classical-Auslander Ext reformulation and the regular boundary

Status: proved/agent

Statement: Let `Lambda` be representation-finite over an algebraically
closed field, let `M` be its additive generator, put
`Gamma=End_Lambda(M)`, and let `S` be the sum of the simple `Gamma`-modules.
If `N`, `A`, and `E=N-n` count the indecomposables, AR arrows, and
nonprojective indecomposables of `Lambda`, then

```text
dim Hom_Gamma(S,S)=N,
dim Ext^1_Gamma(S,S)=A,
dim Ext^2_Gamma(S,S)=E,
```

and Conjecture A is exactly

```text
dim Ext^1_Gamma(S,S) <= 2 dim Ext^2_Gamma(S,S).
```

This inequality does not follow from Auslander-regularity or even right
diagonal Auslander-regularity.  The four-vertex commutative-diamond algebra
with four arrows and relation `ab-cd` is right diagonal Auslander-regular of
global dimension at most two, but for the sum `T` of its simples it has

```text
dim Ext^1(T,T)=4,                 dim Ext^2(T,T)=1.
```

Thus the recent grade permutation, endpoint multiplicity-one, perfect-simple,
and Coxeter--Bruhat results cannot supply the magnitude sign without the
additional classical-Auslander structure, such as `domdim Gamma>=2`.

Evidence:

[`2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md`](notes/2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md)

Dependencies: the standard simple-functor resolutions for a classical
Auslander algebra; Klász--Marczinzik, arXiv:2508.19079v1, source lines
628--673; Claim 2 for the magnitude count.

<!-- former 94, now 29 -->

### 94. Nonstandard algebras with excess requiring every vertex

Status: proved/agent

Statement: Let k be algebraically closed of characteristic two, m>=2, and
let A_m be the opposite of Dugas's nonstandard representative of type (D_(3m),1/3,1): the
oriented m-cycle a_i:i->i+1 (indices modulo m), with a loop b at 0 and,
in traversal order, relations a_0...a_(m-1)=b^2, all length-(m+1) cyclic
words zero, and a_(m-1) b a_0=a_(m-1) a_0. Then A_m is representation-finite
and self-injective, chi(mod A_m)=3m-2, and sigma(A_m)=2(m-1).
Every proper vertex quotient is a string algebra up to a change of arrow
generators. In Claim 117's support notation, mu_(A_m)(V)=2(m-1) and all
other coefficients vanish. In particular, the rank and excess of an algebra
whose every proper vertex quotient is special biserial can be arbitrarily large.

Evidence:
[2026-09-12-181432-global-excess-nonstandard-family.md](notes/2026-09-12-181432-global-excess-nonstandard-family.md).
The earlier finite checks and terminal-rejection census remain in
[the September 1 note](notes/2026-09-01-034232-nonstandard-strict-surplus.md).

Dependencies: Dugas's exact presentation and type (arXiv:0808.1311v2,
Section 6, source lines 395–397); BHK's self-injective and special biserial
magnitude formulas, with locators in the proof note.

<!-- former 110, now 21 -->

### 110. valued Auslander--Reiten count over an arbitrary field

Status: proved/agent

Statement: Let `Lambda` be a representation-finite algebra over any field
`k`.  For an indecomposable `X` put `d_X = dim_k End(X)/rad End(X)`, and for
indecomposables `X, Y` let `m(X,Y)` be the multiplicity of `X` in the minimal
right almost split map into `Y` and `ell(P)` the number of indecomposable
summands of `rad P` with multiplicity.  Then

```text
chi(mod Lambda) = sum_X 1/d_X - sum_{X,Y} dim_k irr(X,Y)/(d_X d_Y) + sum_{X nonprojective} 1/d_X
               = sum_{Y nonprojective} (2 - alpha(Y))/d_Y + sum_{P projective} (1 - ell(P))/d_P,
```

with `alpha(Y) = sum_X m(X,Y)`.  Consequently the surplus
`sigma(Lambda) = chi(mod Lambda) - chi(Lambda/rad Lambda)` equals
`sum_{Y nonproj} (2 - alpha(Y))/d_Y - sum_P ell(P)/d_P`, where
`chi(Lambda/rad Lambda) = sum_S 1/d_S`.  For bound path algebras this is
Børve--Horiatakis--Kalck Lemma 1.9.

Evidence:
[`2026-09-04-113000-magnitude-over-arbitrary-fields.md`](notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md)
(Theorem 1, Corollary 2).

Dependencies: Chuang--King--Leinster's arbitrary-field formula
`Z^{-1}_{ij} = <S_j,S_i>/(d_i d_j)`; BHK's projective resolutions of the
simple Auslander-algebra modules; Igusa's no-loop theorem.

<!-- former 111, now 22 -->

### 111. magnitude of hereditary module categories over any field

Status: proved/agent for symmetric types and for uniform-orbit types
(`w_0 = -1`), which together cover every Dynkin valued graph;
verified-computationally by direct Hom-matrix inversion on 218 oriented
species (`A_3, A_4, D_4, D_5, E_6` split; `A_3` over a quadratic extension;
`B_n, C_n` for `2 <= n <= 6`; `F_4` and its dual; `G_2` and its dual; a
`(G,H)` scaling).

Statement: For a connected representation-finite hereditary algebra
`Lambda` over any field, with Coxeter number `h` of its Dynkin valued graph,

```text
chi(mod Lambda) = (h - 1) * chi(Lambda),      chi(Lambda) = sum_i 1/d_i - sum_{edges} dim_k M_ij/(d_i d_j).
```

In particular `sigma(Lambda) = (h-1) chi(Lambda) - sum_i 1/d_i >= 0`, with
equality exactly for the valued graphs `A_n` (any realization) and `C_n`
(Bourbaki labelling, the species `(F,...,F,G)` with `[G:F] = 2`), and these
are exactly the hereditary species whose almost split sequences have at most
two middle summands with multiplicity.  `B_n` (`n >= 3`), `D_n`, `E_n`,
`F_4`, `G_2` have `sigma > 0`.

Evidence: same note, Theorem 4 and table;
`experiments/magnitude-module-categories/valued_dynkin_species_magnitude.py`.

Dependencies: Claim 110; Dlab--Ringel structure of representation-finite
hereditary algebras; BHK Theorem 4.4 in the split case.

<!-- former 112, now 23 -->

### 112. local and colocal type give equality over any field

Status: proved/agent

Statement: For representation-finite `Lambda` over any field, the weighting
of the Hom matrix of `ind Lambda` is supported on the simple modules iff
every indecomposable has simple top, and the coweighting is supported on the
simples iff every indecomposable has simple socle; in either case the
support values are `1/d_S` and `chi(mod Lambda) = sum_S 1/d_S`.

Evidence: same note, Proposition 5.

Dependencies: none.

<!-- former 113, now 24 -->

### 113. generalized Conjecture A over arbitrary fields

Status: open (conjecture); consistent with Claims 111 and 112 and with
scalar restriction

Statement: For every representation-finite algebra `Lambda` over a field,
`chi(mod Lambda) >= chi(Lambda/rad Lambda) = sum_S 1/dim_k End(S)`, with
equality iff every almost split sequence has at most two nonprojective
indecomposable middle summands counted with multiplicity.

Evidence: same note, Conjecture 3.

Dependencies: Claim 21 for the split
case.

<!-- former 114, now 25 -->

### 114. recollement superadditivity and local monotonicity

Status: open (two conjectures).  Proved/agent territory of (RS): primitive
`e` for every `A` (Claim 20, with the Hom-reconstruction transfer);
Dynkin path algebras for every `e` (highest
root dominance); string algebras for every `e` (idempotent subalgebras of
string algebras are string algebras), where (LM) also holds.
Verified-computationally on 822 tree monomial algebras (47,892 idempotents
for (RS), 142,236 triples for (LM)) and on the trivial extensions
`T(kA_3), T(kA_4), T(kD_4), T(kD_5), T(kE_6)` (126 idempotents, 326 triples)
and on the 242 certified representation-finite incidence algebras of posets
with at most six points (12,286 idempotents, 35,875 triples)

Statement: For representation-finite `A` over an algebraically closed field
and idempotents `x <= f`, `x` primitive, `e` arbitrary,

```text
(RS)  chi(mod A) >= chi(mod eAe) + chi(mod A/AeA),   i.e.  sigma(A) >= sigma(eAe) + sigma(A/AeA);
(LM)  Delta_x(A) >= Delta_x(fAf),                   Delta_x(B) = sigma(B) - sigma(B/BxB).
```

(LM) implies (RS) by telescoping along a primitive decomposition of `e`,
and (RS) implies Conjecture A's inequality by induction on the rank.  For
`A = kQ` Dynkin and `e` a set of vertices, (RS) is the Coxeter-number
inequality `h_Q - 1 >= sum_C (h_C - 1) + sum_D (h_D - 1)` over the
components `C` of the valued graph of `eAe` and `D` of the complement.

Evidence:
[`2026-09-04-121500-recollement-superadditivity.md`](notes/2026-09-04-121500-recollement-superadditivity.md);
[`2026-09-04-134500-hereditary-superadditivity-highest-root.md`](notes/2026-09-04-134500-hereditary-superadditivity-highest-root.md);
[`results/magnitude-module-categories/recollement-superadditivity-census.md`](../../results/magnitude-module-categories/recollement-superadditivity-census.md).

Dependencies: Claim 20 (the general primitive case); Auslander's recollement
`mod A/AeA -> mod A -> mod eAe`.

<!-- former 115, now 26 -->

### 115. finite Galois coverings multiply magnitude

Status: proved/agent (from Gabriel's covering theorem)

Statement: If a finite group `G` acts freely on a representation-finite
finite-dimensional algebra (or finite locally bounded category) `Lambda~`
with Galois covering `Lambda~ -> Lambda = Lambda~/G`, then
`chi(mod Lambda~) = |G| chi(mod Lambda)` and `sigma(Lambda~) = |G| sigma(Lambda)`.

Evidence:
[`2026-09-04-150000-magnitude-under-standard-constructions.md`](notes/2026-09-04-150000-magnitude-under-standard-constructions.md),
Proposition 5.1.

Dependencies: Gabriel's covering theorem (density of
push-down, free action on `ind`, preservation of almost split sequences).

<!-- former 116, now 27 -->

### 116. `mod eAe` is a full subcategory of `mod A`

Status: proved/agent (standard adjunction argument)

Statement: For any algebra `A` and idempotent `e`, `Ae (x)_{eAe} -` is
fully faithful with essential image `U` disjoint from `T = mod A/AeA` and
`Hom_A(U, T) = 0`.  Hence `chi(mod eAe)` is the magnitude of the full
subcategory `U` of `ind A`, and `eAe` is representation-directed whenever
`A` is.  Conjecture RS reads `chi(ind A) >= chi(U) + chi(T)`.

Evidence: same note, Lemma 7.1 and Remark 7.2.

Dependencies: none.

<!-- former 117, now 28 -->

### 117. Vertex-support invariance, positive coefficients, and node splitting

Status: proved/agent

Statement: Let A be basic and representation-finite over an algebraically
closed field, with primitive vertex set V. Put A_S=A/A(sum_(v notin S)e_v)A,
f_A(S)=chi(mod A_S)-|S|, and
mu_A(T)=sum_(S subset T)(-1)^(|T|-|S|) f_A(S). Then
f_A(S)=sum_(T subset S)mu_A(T). For hereditary Dynkin A=kQ, mu_A(T) is zero
unless Q[T] is connected of type D_j, E_6, E_7, E_8; its respective values
are 1,2,4,10. If B is obtained from A by node splitting and p:ob B->V is
the identification of split vertices, then
mu_A(T)=sum_(U subset ob B, p(U)=T)mu_B(U). Consequently all coefficients
are nonnegative for representation-finite radical-square-zero algebras,
and more generally for algebras that become hereditary Dynkin after node
splitting. In the radical-square-zero case each coefficient is the sum of
these weights over connected induced D/E subdiagrams of the separated quiver
whose projection to V is exactly T. Any isomorphism of full AR translation
quivers identifies the complete vertex-quotient excess functions and their
coefficients under the induced correspondence between indecomposable
projectives. In particular, A and its standard form have identical f and mu.

Evidence:
[2026-09-12-181432-positive-excess-support-and-stability.md](notes/2026-09-12-181432-positive-excess-support-and-stability.md), Sections 1–3.
[2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md](notes/2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md), Sections 1–2, for AR invariance.

Dependencies: BHK's hereditary and separated-quiver formulas; the
[September 5 node-splitting comparison](notes/2026-09-05-091058-node-splitting-magnitude-surplus.md);
Hom exactness of AR sequences and projective radical inclusions; the
standard-form theorem for its stated application.

<!-- former 118, now 30 -->

### 118. Directed excess bounds vertex deletions and disjoint nonthin supports

Status: proved/agent

Statement: Let A be basic, representation-finite, and representation-directed
over an algebraically closed field, and let s=chi(mod A)-n(A).
At most s primitive vertices can be deleted so that every indecomposable
module of the resulting quotient is thin; that quotient is special biserial.
Every family of nonthin indecomposable A-modules with pairwise disjoint
supports has size at most s. Both constants are sharp on products of kD_4.
If s=1, every nonthin indecomposable contains in its support every vertex
at which any indecomposable has dimension at least two. At each such vertex,
Claim 3's realization poset has exactly one three-element antichain, its
intrinsic excess is one, and c-r=0 in the directed deletion formula.

Evidence:
[2026-09-12-181432-positive-excess-support-and-stability.md](notes/2026-09-12-181432-positive-excess-support-and-stability.md), Sections 5–6.

Dependencies: Claims 3, 9, 10; the imported thin-module biseriality criterion
and the finite-type biserial/special-biserial equivalence used in F1.

<!-- former 119, now 31 -->

### 119. Nonnegative vertex-support coefficients in general

Status: open (conjecture)

Statement: For every basic representation-finite algebra over an algebraically
closed field and every subset T of its primitive vertices, the coefficient
mu_A(T) of Claim 117 is nonnegative. Equivalently, the unique multiaffine
polynomial with values chi(mod A_S)-|S| at the Boolean vertex subsets S has
nonnegative coefficients. This predicts nonnegative mixed differences of
all orders for the excess of vertex quotients, including supermodularity.
By Claim 117 it suffices to prove this for standard representation-finite
algebras. First-order monotonicity is already established in Claim 20.

Evidence:
[2026-09-12-181432-positive-excess-support-and-stability.md](notes/2026-09-12-181432-positive-excess-support-and-stability.md), Section 7;
[finite-scope computation](../../results/magnitude-module-categories/support-excess.md).

Dependencies: Claims 94 and 117 supply proved cases. No general proof is known
in this thread; Claim 21 alone does not establish coefficient positivity.

<!-- former 120, now 32 -->

### 120. Augmented magnitude homology and its vertex-support quotients

Status: proved/agent

Statement: Let A be basic and representation-finite over an algebraically
closed field k, G a basic additive generator, Gamma=End_A(G), and
E=Gamma/rad Gamma. Augment ind A by the residue End(X)->k on each diagonal
and zero off the diagonal. Its magnitude homology is Tor_*^Gamma(E,E), and
its magnitude cohomology is Ext^*_Gamma(E,E), with the Yoneda product.
Writing N=|ind A|, n=n(A), and a for the number of AR arrows with
multiplicity, the homology dimensions in degrees 0,1,2 are N,a,N-n and
all higher groups vanish.
The normalized complex C has C_0=direct sum_X k[X] and, in degree r>=1,
the direct sum over X_0,...,X_r of tensor products of the consecutive
radical Hom spaces, with differential the alternating internal compositions.
Let R(A) be C modulo the simple A-module classes in degree zero; then its
homological Euler characteristic is sigma(A). Vertex quotients give
compatible inclusions R(A_U)->R(A_T) for U subset T. For nonempty T put
D(T)=R(A_T)/sum_(U proper subset T) R(A_U). Then H_i(D(T)) is finite-dimensional,
vanishes for i>|T|+1, and its Euler characteristic equals mu_A(T) of Claim 117.
The finite support filtration of R(A) has associated graded pieces
direct sum_(|T|=p) D(T). These statements do not imply positivity of mu.

Evidence:
[2026-09-12-184739-magnitude-homology-and-support-filtration.md](notes/2026-09-12-184739-magnitude-homology-and-support-filtration.md), Sections 2–4.

Dependencies: Asao--Ivanov's augmented magnitude-homology construction;
normalized relative bar resolutions; the CKL Euler-form formula and simple
Auslander-algebra resolutions; finite inclusion-exclusion for support
subcomplexes. Exact source locators and the specialization proof are in the note.

<!-- former 121, now 33 -->

### 121. Magnitude and Hom reconstruction for finite tau-categories

Status: proved/agent

Statement: Let C be a Hom-finite k-linear Krull--Schmidt tau-category over
an algebraically closed field, with N indecomposable isomorphism classes.
Its full AR tau-quiver determines H_(Y,X)=dim_k C(Y,X), hence determines
existence and value of magnitude over Q. For the right mesh matrix Phi
with column X equal to [X]-[theta X]+[tau X], one has H Phi=I+K, where
K_(Y,X)=dim_k ker(C(Y,tau X)->C(Y,theta X)). If C is strict, H^(-1)=Phi
and chi(C)=2N-a-p, where a counts irreducible arrows with multiplicity
and p counts tau-projective indecomposables. Strict categories, including
finite torsionfree classes and their opposite torsion classes, can have
arbitrarily negative magnitude even with N=2.

Evidence:
[2026-09-12-190320-magnitude-of-finite-tau-categories.md](notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md), Sections 1–3.

Dependencies: Iyama's radical-layer recurrence, strict tau-category
characterization, and exactness of the representable tau-sequence complexes.
Exact literature locators are in the note.

<!-- former 122, now 34 -->

### 122. Magnitude of finite triangulated categories and stabilization

Status: proved/agent

Statement: Let T be a Hom-finite k-linear Krull--Schmidt triangulated
category over an algebraically closed field with N indecomposable
isomorphism classes and Auslander--Reiten triangles. If a counts its
irreducible arrows with multiplicity, magnitude exists over Q and equals
N-a/2, including when the Hom matrix is singular. If all suspension
orbits on indecomposables have odd length, that matrix is invertible.
For a connected Dynkin cluster category C_Q,
chi(C_Q)=(chi(mod kQ)+3)/2. For a basic representation-finite self-injective
algebra A with n simples and no simple projectives,
chi(stmod A)=(chi(mod A)+n)/2.

Evidence:
[2026-09-12-190320-magnitude-of-finite-tau-categories.md](notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md), Sections 4–5.

Dependencies: AR triangles and their Hom exact sequences; Claim 121 for
the strict module formula; Børve--Horiatakis--Kalck's cluster-quiver count.

<!-- former 123, now 35 -->

### 123. Monomial Auslander-regular magnitude detects Nakayama algebras

Status: proved/agent

Statement: Let Gamma be a basic finite-dimensional Auslander-regular algebra
of global dimension at most two over an algebraically closed field. Let
p(Gamma) count its indecomposable projective-injective modules, and let
chi(Gamma) be the magnitude of proj Gamma. The boundary count of tau-projectives
whose sink is not an epimorphism equals p(Gamma), equivalently the number
of grade-zero simples. If Gamma is monomial, then chi(Gamma)=p(Gamma)+d(Gamma),
where d counts quiver vertices with two incoming and two outgoing arrows.
Consequently chi(Gamma)=p(Gamma) if and only if Gamma is Nakayama, allowing
disconnected products. Thinness of all projective Hom spaces does not imply
equality, even for a monomial algebra whose underlying quiver is a tree.
For a finite faithful hereditary torsionfree realization F=add G in mod Lambda
with Serre complement generated by a set S of simples,
p(End_Lambda G)=n(Lambda)-|S|.

Evidence:
[2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md](notes/2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md), Sections 2–4.

Dependencies: Claim 121; Iyama's strict tau-category and radical-layer
theorems; Klász's monomial 2-Gorenstein classification. The note gives exact
source locators and an all-field proof of the thin counterexample.

<!-- former 124, now 36 -->

### 124. Ambient-simple lower bound for finite hereditary torsionfree classes

Status: open

Statement: Conjecturally, if (T,F) is a faithful hereditary torsion pair over
a finite-dimensional algebra over an algebraically closed field and F has
finitely many indecomposables, then chi(F) is at least the number of ambient
simple modules belonging to F. Dually, the same bound holds for a finite
cofaithful torsion class with Serre torsionfree complement. Equivalently,
every basic finite-dimensional Auslander-regular Gamma of global dimension
at most two satisfies chi(proj Gamma)>=|ind(proj Gamma intersect inj Gamma)|.
No general equality characterization is asserted; the analogous algebraic
inequality without the global-dimension bound is false.

Evidence:
[2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md](notes/2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md), Sections 2 and 5;
[2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md);
[2026-09-12-205030-serre-localization-adjunction-and-splitting.md](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md), Section 4, for the sharper open localization criterion;
[finite GF(2) comparisons](../../results/magnitude-module-categories/torsionfree-localization.md).

Dependencies: Claim 123 proves the monomial case and identifies the count;
Claim 21 proves the module-category case; Claims 125–127 give further cases.
The finite computations do not prove the general conjecture or extend their
field scope.

<!-- former 125, now 37 -->

### 125. Nakayama torsionfree classes attain the ambient-simple bound

Status: proved/agent

Statement: Let Lambda be a finite-dimensional Nakayama algebra over an
algebraically closed field, and let (T,F) be a faithful hereditary torsion
pair. Then chi(F) equals the number of simple Lambda-modules belonging to F.
The statement includes connected cyclic algebras and disconnected products,
and holds dually for cofaithful torsion classes with Serre complement.

Evidence:
[2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md), Section 3.

Dependencies: Claim 121; the uniserial structure of Nakayama modules.

<!-- former 126, now 38 -->

### 126. The directed one-simple torsionfree bound

Status: proved/agent

Statement: Let (T,F) be a faithful hereditary torsion pair over a basic
finite-dimensional algebra over an algebraically closed field. Suppose F
is finite and directed and exactly one ambient simple, with idempotent e,
belongs to F. Then chi(F)>=1. Equality implies dim_k Me=1 for every
indecomposable M in F.

Evidence:
[2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md), Section 4;
[frozen proof F1](notes/2026-09-10-211227-frozen-research-proof.md), Sections 3–6.

Dependencies: Claim 121; Iyama's projective-socle recognition and the
intrinsic poset argument of F1, with the categorical interfaces checked in
the new note.

<!-- former 127, now 39 -->

### 127. Serre-localization defect and preservation of indecomposables

Status: proved/agent

Statement: Let (T,F) be a faithful hereditary torsion pair over a basic
finite-dimensional algebra Lambda over an algebraically closed field, with
F finite. Let e select its ambient simples, B=e Lambda e, and q(M)=Me.
Then mod B is representation-finite and is the localization of F at its
bimorphisms. If r(M) counts the indecomposable summands of qM and
c(M)=1-m^+(M)+[tau^+M nonzero], where m^+ counts middle occurrences in the
right tau-sequence, then chi(F)-chi(mod B)=sum_M(1-r(M))c(M).
If q preserves indecomposability, chi(F)=chi(mod B)>=n(B), with equality
to n(B) exactly when B is special biserial.

Evidence:
[2026-09-12-205030-serre-localization-adjunction-and-splitting.md](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md), Sections 1–2.

Dependencies: Claims 21 and 121; the fully faithful coinduction realization
proved in the preceding localization note.

<!-- former 128, now 40 -->

### 128. Tau-sequences under Serre localization

Status: proved/agent

Statement: In the setting of Claim 127, call X local when the adjunction unit
X->j_*qX is invertible. The image under q of the left tau-sequence at a
nonlocal indecomposable is split short exact. At a local indecomposable X,
it is the left tau-sequence of qX in mod B plus a complex 0->W->W with
identity differential. If qX is decomposable, the image of the right
tau-sequence ending at X is split short exact as well.

Evidence:
[2026-09-12-205030-serre-localization-adjunction-and-splitting.md](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md), Section 3.

Dependencies: Claim 127's localization and adjunction; strict tau-sequences
in finite faithful hereditary torsionfree classes.

<!-- former 129, now 41 -->

### 129. Serre subcategories, additive quotients, and almost split restriction

Status: proved/agent

Statement: In any abelian recollement with Serre subcategory S⊂C and
quotient Q=C/S, the induced functor F:C/[S]→Q is faithful and essentially
surjective, with fully faithful left and right adjoints induced by j_!
and j_*. It preserves and reflects monomorphisms and epimorphisms, and
identifies Q with the localization of C/[S] at its bimorphisms.
For C=mod A, with A any finite-dimensional algebra over any field and S
any Serre subcategory, this recollement exists and C/[S] is a strict
tau-category retaining the surviving indecomposable classes and their
irreducible spaces. Applying i^! (largest S-subobject) to the ambient
almost split sequence ending at a nonprojective indecomposable Y in S
gives its almost split S-sequence; dually i^* (largest S-quotient) does
so for sequences starting at noninjective X in S. Thus
tau_S Y≅i^!tau_C Y and tau_S^−X≅i^*tau_C^−X. No directedness or
representation-finiteness is required.

Evidence:
[general theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), parts 2–3;
[Serre quotients and recollement](notes/2026-09-22-184134-serre-quotients-and-recollement-picture.md), parts 1–3;
[literature replacements](notes/2026-09-29-204935-literature-replacements-in-magnitude-proof.md),
Hoshino §1, Lemmas 2–3 for the classical almost split restriction component.

Dependencies: Iyama's quotient tau-category theorem and classical AR duality;
the abelian recollement adjunctions; Hoshino, *On splitting torsion theories
induced by tilting modules*, §1, Lemmas 2–3, for almost split restriction.
The remaining package retains its agent proof in the notes.

<!-- former 130, now 42 -->

### 130. AR statistics and almost split sequences in general graded intervals

Status: proved/agent

Statement: Let A be a finite-dimensional representation-finite algebra over
an algebraically closed field, with any nonnegative integer grading.
Let A_m have (r,s)-block A^(s−r) for 0≤r≤s≤m. Every A_m is
representation-finite. If w_X is the support width of a graded lift of
X in ind A, then for m≥max_X w_X,

```text
n(A_m)=(m+1)n(A),       N(A_m)=sum_X(m+1−w_X),
a(A_m)=(m+1)a(A)+O(1), sigma(A_m)=(m+1)sigma(A)+O(1).
```

The errors are bounded independently of m. For every sufficiently large m,
beta_R(A)≤beta_R(A_m), where beta_R counts nonprojective indecomposable
middle summands of almost split sequences with multiplicity. Neither
standardness, semisimple degree zero, nor directedness is assumed.

Evidence:
[general theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), parts 7–8;
[literature replacements](notes/2026-09-29-204935-literature-replacements-in-magnitude-proof.md),
graded almost split sequence inputs and the retained finite-interval deduction.

Dependencies: Gordon–Green's graded indecomposability, shift uniqueness,
finite-type gradability and finite-interval theorems, and their
*Representation theory of graded Artin algebras*, Theorem 3.5 and Lemma 3.6;
classical AR counting.

<!-- former 131, now 43 -->

### 131. Magnitude of representation-finite poset subspace categories

Status: proved/agent

Statement: Over any field, let T be a finite poset whose category T-sp of
finite-dimensional representations by subspaces has finite representation
type. Its Hom matrix on indecomposables is invertible, and
chi(T-sp)=1+L−|T|≥1, where L is the common source-to-sink path length in
its AR quiver. Equality holds precisely when width(T)≤2, equivalently
when every indecomposable has one-dimensional total space.

Evidence:
[general theory inside the proof](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md), parts 4–5.

Dependencies: Ringel–Vossieck's hammock/poset equivalence and length theorem;
the strict tau-category count, valid here over any field because the
indecomposable endomorphism rings are k.

<!-- former 132, now 44 -->

### 132. Compensation under separated extension supports

Status: proved/agent

Statement: Let C=mod A for a finite-dimensional algebra over an algebraically
closed field, S⊂C a representation-finite Serre subcategory, and E the sum
of one representative of each simple outside S. Suppose every indecomposable
W in S satisfies Ext_C¹(E,W)=0 or Ext_C¹(W,E)=0. Put
c_VW=dim Irr_S(V,W)−dim Irr_C(V,W), c=sum c_VW, and let r count almost
split S-sequences not almost split in C. There is an injection from these
sequences into the ordered pairs (V,W) with c_VW>0, so
r≤#{(V,W):c_VW>0}≤c. No directedness or representation-finiteness of A,
one-simple restriction, or bound on nonzero Ext dimensions is required.
The support condition holds when C is directed and E is simple, and also
when either extension functor vanishes on all of S.

Evidence:
[AR comparison by separated extension supports](notes/2026-09-22-190818-ar-comparison-by-separated-extension-supports.md), parts 1–5.

Dependencies: Claim 129's almost split restriction; classical AR duality.

<!-- former 133, now 45 -->

### 133. Head and socle defects under Serre restriction

Status: proved/agent

Statement: Let C=mod A for a finite-dimensional algebra over an algebraically
closed field, S⊂C a representation-finite Serre subcategory, F(C),F(S) the
finitely presented contravariant functor categories, and res their restriction.
Let M be the sum of the indecomposables in S, a=rad_C(−,M), and
e=Ext_C¹(−,M). The kernel K of top_(F(S))(res a)→res(top_(F(C)) a)
and the cokernel R of res(soc_(F(C)) e)→soc_(F(S))(res e) are canonical
semisimple functors. Their lengths are respectively the number c of new
irreducible arrows with multiplicities and the number r of almost split
S-sequences not almost split in C. Let T be the sum of the simple functors
of F(C) indexed by ind S. Restriction induces injections on Ext^i(T,T)
for i=1,2, with cokernel dimensions c,r respectively. Consequently
c−r=<T,T>_(F(C))−<res T,res T>_(F(S)) for the Ext Euler forms.
No directedness or finite representation type of A is required.

Evidence:
[Functorial heads, socles, and AR comparison](notes/2026-09-22-193550-functorial-heads-socles-and-ar-comparison.md), parts 1–4.

Dependencies: Claim 129's Serre adjunctions; classical simple-functor,
AR socle, and projective-resolution descriptions.

<!-- former 134, now 46 -->

### 134. Magnitude extremum in the D4 derived class

Status: proved/agent (finite exhaustive certificate; not owner-checked)

Statement: Let k be algebraically closed of arbitrary characteristic and
let B be a connected finite-dimensional k-algebra with
D^b(mod B) equivalent to D^b(mod kQ), where Q has Dynkin type D4.
Then chi(mod B) belongs to {4,5}, and chi(mod B)=5 if and only if B is
hereditary. Every such B has global dimension at most two.

Evidence:
[Finite covering proof and certificate](notes/2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md);
[execution manifest](../../results/magnitude-module-categories/dynkin_magnitude_extrema.md);
[focused coverage clarification and old-scan correction](notes/2026-10-02-194042-focused-d4-coverage-and-old-scan-correction.md).

Dependencies: Gabriel's Dynkin classification; hereditary Euler identity
and AR duality; directedness; Rickard's tilting equivalence; BHK's
hereditary magnitude formula.

<!-- former 135, now 47 -->

### 135. Nonhereditary hereditary-value representatives in D5 and E6

Status: proved/agent (not owner-checked)

Statement: Over every algebraically closed field there are connected
finite-dimensional algebras of global dimension two, derived equivalent
to Dynkin path algebras of types D5 and E6, whose module-category
magnitudes are respectively 7 and 11, equal to the hereditary values.
Thus equality chi(mod B)=h_Delta-1 does not force B to be hereditary
in either of these types. No upper bound for the full classes is asserted.

Evidence:
[Explicit bound quivers and tilting modules](notes/2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md);
[execution manifest](../../results/magnitude-module-categories/dynkin_magnitude_extrema.md).

Dependencies: hereditary tilting equivalence; Gabriel's classification;
hereditary Euler identity and AR duality; BHK's magnitude definition.

