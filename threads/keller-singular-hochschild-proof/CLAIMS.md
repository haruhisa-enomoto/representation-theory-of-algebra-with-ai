# Claims: Keller singular-Hochschild proof

### 1. Split radical-square-zero case of Keller's singular-Hochschild conjecture

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field `k`, and
assume that `A/rad(A)` is split semisimple over `k` and that
`rad(A)^2=0`.  Keller's canonical graded-algebra comparison

```text
Phi: HH_sg^*(A,A) -> HH^*(S_dg(A),S_dg(A))
```

is induced by an isomorphism from Wang's singular Hochschild cochain complex
to the Hochschild cochain complex of the dg singularity category in
`Ho(B_infinity)`.  Here `S_dg(A)` follows Keller's right-module convention.
This is the strong canonical-map form; the existence form follows.

Evidence:

- Mathematical audit isolating the unresolved deformation step and proving
  Morita preservation of Keller's null subcategory
- [Split canonical-action calculation and nonsplit separability
  boundary](notes/2026-08-07-212655-split-action-and-separability-boundary.md)
- [Separable triangular normalization and completed
  proof](notes/2026-08-07-215444-separable-triangular-normalization-and-proof.md)

Dependencies: claims 3 and 5; Keller's canonical graded comparison and
smoothness theorem; the Chen--Li--Wang split radical-square-zero comparison;
the Chen--Keller--Yu Wang--Zhengfang Wang singular-Yoneda/dg-Leavitt model

### 2. Primitive twisting of a `B_infinity` morphism

Status: proved/agent

Statement: Let a `B_infinity` morphism be represented by a dg-bialgebra map
`F:T^c(sV)->T^c(sW)`.  If a tensor-length-one primitive `a in sV` satisfies
the Maurer--Cartan equation, then `F(a)=sF_1(s^-1a)`, and the same bialgebra
map intertwines the primitive twists by `a` and `F(a)`.  In particular, no
higher Taylor term `F_r(a,...,a)` occurs.  Applied to ordinary Hochschild braces, or to singular braces relative to a
split semisimple base, an associative binary multiplication perturbation
twists the differential and cup product to those of the deformed algebra.

Evidence:

- [Full operation-compatibility audit](notes/2026-09-16-091037-singular-operation-compatibility-audit.md); split-base reduction and manuscript integration
- [Relative-operation repair and downstream proof audit](notes/2026-09-07-214426-relative-operations-repair-and-proof-audit.md)
- [Primitive-twisting proof](notes/2026-08-07-011534-primitive-twisting-route.md)
- [Independent audit of the bialgebra calculation](notes/2026-08-07-074609-proof-audit.md)
- [Follow-up status analysis](notes/2026-08-07-075701-audit-response-and-status-correction.md)

Dependencies: none

### 3. Canonical action for split radical-square-zero algebras

Status: proved/agent

Statement: Let `Q` be a finite quiver without sinks,
`Lambda=kQ/(kQ_1)^2`, and use Keller's right-module convention by taking
`A=Lambda^op`.  Under the singular-Yoneda/Leavitt equivalence, the linear
coefficient of the Chen--Li--Wang `B_infinity` comparison induces Keller's
specified canonical map on cohomology.  For a radical-output parallel-path
cochain with Leavitt word `u`, the previously missing arity-one component of
Keller's restricted derived action is

```text
h_(f,1)(s alpha)=-alpha u
```

for every arrow `alpha`.  The formula follows from the explicit canonical
cone homotopy used to invert the noncommutative-form stabilization in the
singular Yoneda category, not by importing the Chen--Li--Wang cochain.

Evidence:

- [Cone-homotopy calculation and separability boundary](notes/2026-08-07-212655-split-action-and-separability-boundary.md)
- [Reduction of split canonicality to the arity-one component](notes/2026-08-07-082644-split-square-zero-canonicality.md)

Dependencies: the Chen--Li--Wang radical-square-zero `B_infinity`
comparison; the CKWW singular-Yoneda/Leavitt localization; Keller's derived
bimodule action

### 4. Primitive-twisted existence comparison for split basic algebras

Status: proved/agent

Statement: Let `Lambda` be a finite-dimensional split basic algebra over a
field whose radical quiver has no sinks, write `Lambda=E direct-sum J` with
`E=k^r`, and let `L_mu` be the CKWW dg Leavitt algebra determined by
`mu:J tensor_E J->J`.  There is a primitive-twisted `B_infinity`
quasi-isomorphism

```text
F^mu:C_sg,R,E(Lambda)^opp -> C_E(L_mu^op).
```

The grading change is the signed graded-algebra isomorphism from the
Chen--Li--Wang Leavitt algebra to `L_mu^op`.  In the opposite singular source
the twisting primitive is `-s mu`; its image is the differential of
`L_mu^op`.  The linear coefficient factors through the graded opposite of the
corrected finite relative semi-free resolution and is a quasi-isomorphism.

Evidence:

- [Full operation-compatibility audit](notes/2026-09-16-091037-singular-operation-compatibility-audit.md); split-base reduction and manuscript integration
- [Relative-operation repair and downstream proof audit](notes/2026-09-07-214426-relative-operations-repair-and-proof-audit.md)
- [Opposite-target, sign, no-sink resolution, and one-point sink
  repair](notes/2026-09-01-095549-opposite-target-and-sink-repair.md)
- [Fresh independent proof audit and lead
  adjudication](notes/2026-09-01-102540-fresh-audit-of-opposite-target-and-sink-repair.md)
- Independent manuscript mathematical audit and lead
  adjudication
- [Independent audit separating the valid existence comparison from the unresolved
  strong canonicality step](notes/2026-08-31-110320-independent-strong-canonicality-audit.md)
- [Semi-free realization of the corrected resolution and existence of the
  reverse dg bar contraction](notes/2026-08-31-084137-semifree-dg-leavitt-resolution.md)
- [General corrected two-term dg Leavitt resolution and unchanged forward
  bar quasi-isomorphism](notes/2026-08-31-083206-general-corrected-dg-leavitt-resolution.md)
- [First perturbation test for `k[x]/(x^3)`: corrected small differential
  and unchanged bar projection](notes/2026-08-31-075211-kx3-first-perturbation-test.md)
- [Primitive-twisting proof](notes/2026-08-07-011534-primitive-twisting-route.md)

Dependencies: claim 2; the Chen--Li--Wang square-zero comparison; the CKWW
derived-localization dg-Leavitt model

### 5. Split normalization invariance of the singular brace complex

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field `k`, and
let `E_0,E_1` be split semisimple subalgebras of `A`.  The two
relative right singular Hochschild brace complexes are isomorphic in
`Ho(B_infinity)`.  More precisely, for

```text
Gamma = [ A  A ]               and S=E_0 direct-sum E_1,
        [ 0  A ]
```

restriction to the two diagonal blocks gives a zigzag of strict
`B_infinity` quasi-isomorphisms

```text
C_sg,R,E_0(A) <- C_sg,R,S(Gamma) -> C_sg,R,E_1(A).
```

Both legs induce the canonical identity on
`Hom_Dsg(A^e)(A,Sigma^*A)`.  Taking `E_1=k 1_A` gives the required
homotopy-coherent comparison between the `E_0`-relative complex and Wang's
absolute complex.  The mixed upper-right column in the triangular complex
records the coherence missing from a nonmonoidal separability section.

Evidence:

- [Full operation-compatibility audit](notes/2026-09-16-091037-singular-operation-compatibility-audit.md); split-base reduction and manuscript integration
- [Relative-operation repair and downstream proof audit](notes/2026-09-07-214426-relative-operations-repair-and-proof-audit.md)
- [Triangular normalization lemma and
  proof](notes/2026-08-07-215444-separable-triangular-normalization-and-proof.md)

Dependencies: the separable-relative bar theorem; Chen--Li--Wang's
triangular exact-sequence proof for singular cochain complexes

### 6. Strong split-basic theorem with arbitrary radical multiplication

Status: proved/agent

Statement: For every finite-dimensional split basic algebra `A` over an
arbitrary field, with Keller's right-module convention, there is an
isomorphism in `Ho(B_infinity)` from Wang's left singular Hochschild cochain
complex to the Hochschild cochain complex of `S_dg(A)` whose induced
cohomology map is Keller's specified canonical comparison `Phi_A`.
This includes arbitrary radical multiplication and quivers with sinks.

Evidence:

- [Xi–Zhang paper attribution and statement match](notes/2026-10-01-224835-xi-zhang-paper-attribution.md) (external proof not audited; original agent status retained).

- [Full operation-compatibility audit](notes/2026-09-16-091037-singular-operation-compatibility-audit.md); split-base reduction and manuscript integration
- [Relative-operation repair and downstream proof audit](notes/2026-09-07-214426-relative-operations-repair-and-proof-audit.md)
- [Dual-cobar proof candidate](notes/2026-09-05-143554-dual-cobar-kernel-strong-candidate.md)
- [Independent audit accepting the conclusion with an explicit finite-stage
  normalization correction](notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md)
- [Opposite-target and sink repair of the existence
  comparison](notes/2026-09-01-095549-opposite-target-and-sink-repair.md)
- [Fresh independent proof audit of the existence
  comparison](notes/2026-09-01-102540-fresh-audit-of-opposite-target-and-sink-repair.md)

Dependencies: claims 4 and 5; Keller's derived category-bimodule construction;
CKWW's selected Yoneda equivalence and derived localization; monoidal
Koszul--Moore duality; Chen--Li--Wang's one-point-coextension invariance;
ordinary target normalization and dg Morita invariance
