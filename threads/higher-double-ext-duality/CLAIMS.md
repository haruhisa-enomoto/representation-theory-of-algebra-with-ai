# Durable claims: higher-double-ext-duality

### 1. Higher transposition and delooping of submodules

Status: proved/agent

Statement: Over a two-sided Noetherian semiperfect ring, write E_j and
E′_j for Ext into the regular bimodule from the right and left respectively.
For finite modules M on the right and L on the left, both of grade ≥ n ≥ 1,
Hom(L,E_n M) ≅ Hom(M,E′_n L) naturally by sending h to E′_n(h) σ_n(M),
with inverse f ↦ E_n(f) σ_n(L). Thus if 0 ≠ L embeds in E_n M, then
σ_n(L) is monic and grade L = n. If E_{n−1} E′_n L = 0 also, then
ΣⁿΩⁿL is torsionfree and dell(L) ≤ n. Over an n-Gorenstein ring every
nonzero submodule of E_n M has grade n and delooping level ≤ n.

Evidence:

- [Transposition](notes/2026-12-31-183159-higher-transposition-and-triangle-defect.md)
- [Ordinary delooping consequences](notes/2026-08-07-085757-ext-host-delooping-purity.md)

Dependencies: [paper-conjecture-resolutions:2](../paper-conjecture-resolutions/CLAIMS.md)

### 2. Hosted simples compute finitistic dimension from depth

Status: proved/agent

Statement: In Claim 1's ordinary setting assume all simple left modules S
have finite grade. For each S of positive grade n assume E_{n−1} E′_n S = 0
and Hom(M,E′_n S) ≠ 0 for some finite right module M of grade ≥ n. Then
depth(Λᵒᵖ) = findim(Λ) = dell(Λᵒᵖ). For Artinian Λ these also equal Findim(Λ).

Evidence:

- [The Hom test](notes/2026-12-31-183159-higher-transposition-and-triangle-defect.md)
- [Ring equalities](notes/2026-08-07-085757-ext-host-delooping-purity.md)

Dependencies: higher-double-ext-duality:1

### 3. Quasi-Auslander-Gorenstein first Ext need not be pure

Status: refuted (proved/agent counterexample)

Statement: The unnumbered question following Proposition 3.8 of Huang--Qin,
*Homological Behavior of Auslander's k-Gorenstein Rings*, has a negative
answer.  Let `Lambda=kQ` for the quiver with arrows `1 -> 2` and `1 -> 3`.
This hereditary algebra is left and right quasi Auslander-Gorenstein.  For
the right simple `S_1`, one has `grade S_1=1`, but
`N=Ext_Lambda^1(S_1,Lambda)` has grade one and contains the grade-zero left
simple at vertex `1`.  Hence the first nonzero Ext module is not pure.  The
opposite algebra gives the left-module form of the counterexample.

Evidence:

- [`2026-08-07-090544-quasi-auslander-ext-purity-counterexample.md`](notes/2026-08-07-090544-quasi-auslander-ext-purity-counterexample.md)

Dependencies: none

### 4. Relative higher transposition and endpoint purity

Status: proved/agent

Statement: Let `_Λ U_Γ` be faithfully balanced selforthogonal over Artin
algebras. Use E_j and E′_j for Ext into U on finite left Λ-modules and
right Γ-modules respectively. For M on the first side and L on the second,
both of U-grade ≥ n ≥ 1, the transposition in Claim 1 holds with the
relative evaluations. If 0 ≠ L embeds in E_n M, its relative evaluation
is monic and its U-grade is n. Thus for n-Gorenstein U every first nonzero
degree-n Ext image is U-pure of grade n. The sides can be exchanged.

Evidence:

- [Transposition](notes/2026-12-31-183159-higher-transposition-and-triangle-defect.md)
- [Relative purity](notes/2026-08-07-091115-relative-gorenstein-bimodule-purity.md)

Dependencies: [paper-conjecture-resolutions:2](../paper-conjecture-resolutions/CLAIMS.md)

### 5. Functorial control of the impurity layer

Status: proved/agent

Statement: On a two-sided Noetherian semiperfect two-sided quasi
`n`-Gorenstein ring, set `r=n-1>=0`, let `M` be a right module of grade
`n` and write `E_j=Ext^j(-,Lambda)` alternating sides.
Every `L <= E_n M` has a functorial filtration `S <= T <= L`. Here `S` is
the largest submodule of strong grade at least `n` and `T=ker sigma_r(L)`
the largest submodule of ordinary grade at least `n`. Nonzero `T` has
grade `n` and delooping level at most `n`. Nonzero `T/S` has grade `n`
but each nonzero submodule contains a submodule of grade `r`.
Both `L/T` and `E_r L`, if nonzero, are pure of grade `r` with
delooping level at most `r`.

Evidence:

- [Proof](notes/2026-12-31-182035-functorial-control-of-grade-impurity.md)

Dependencies: higher-double-ext-duality:1

### 6. First Ext purity detects the Auslander bound

Status: proved/agent

Statement: Under the ring hypotheses of claim 5, let `I` be term `n−1`
of the minimal injective resolution of the left regular module.
For a right module `M` of grade `n`, purity of `E_n M` is equivalent
to `Tor_n(M,I)=0`. Purity for every such `M` is equivalent to
`fd I <= n−1`, or to strong grade at least `n` of `E_n Z` for all
finitely presented right modules `Z`. The sides can be reversed.

Evidence:

- [Proof](notes/2026-12-31-182035-functorial-control-of-grade-impurity.md)

Dependencies: higher-double-ext-duality:1

### 7. Strict hosted simples in every lower degree

Status: proved/agent

Statement: For any field, `n >= 2` and `0 <= i <= n−2`, there is a
finite-dimensional algebra with a simple right module `S` of grade
`n` embedded in `E_n M` for a simple left module `M` of grade `n`
with `grade E_n M=n`, such that `E_a E_n S` is nonzero exactly for
`a=i,n`. Thus the adjacent vanishing for this simple can hold while
any single prescribed lower group survives.

Evidence:

- [Proof](notes/2026-12-31-182332-strict-hosted-simples-in-every-lower-degree.md)

Dependencies: none

### 8. Defect of the higher triangle with lower Ext present

Status: proved/agent

Statement: In the settings of Claims 1 and 4 let M have grade ≥ n and
N = E_n M. Put H = τ_{≤0}(D′N[n]), A = τ_{<0}H, for derived duals D,D′.
The map g = E_n(σ_n M) factors as the natural map i from E_n E′_n N
to Hⁿ D H followed by a natural split epimorphism π onto N. For
q : Hⁿ D H → Hⁿ D A one has coker g ≅ im q / q(ker π). Vanishing of
E_r E′_r N for all 0 ≤ r < n makes g epic, and additionally vanishing
of E_{r−1} E′_r N for 1 ≤ r < n gives a natural section. Over every field,
any single r < n can be the sole nonzero opposite Ext degree of N with
M simple of grade n and g zero with nonzero target.

Evidence:

- [Defect, lifting criterion and sharp family](notes/2026-12-31-183159-higher-transposition-and-triangle-defect.md)

Dependencies: higher-double-ext-duality:1,4

### 9. Relative torsionfreeness and ordinary delooping

Status: proved/agent

Statement: In Claim 4 let M be a left Λ-module of U-grade n ≥ 1 embedded
in E′_n V with U-grade V ≥ n. Starting from ΩⁿM take n successive
cokernels of left add U approximations. The result is U-torsionless
iff E′_{n−1} E_n M = 0. If U-grade E_n M ≥ n then ΩⁿM admits n+1
successive monic such approximations, and for p = pd_Λ U finite one
has dell_Λ M ≤ n+p. These sufficient grade conditions hold for all
nonzero submodules of E′_n V when U is n-Gorenstein. The sides can be
exchanged.

Evidence:

- [Relative exact sequence and stable isomorphism](notes/2026-12-31-183159-relative-torsionfreeness-and-delooping.md)

Dependencies: higher-double-ext-duality:4
