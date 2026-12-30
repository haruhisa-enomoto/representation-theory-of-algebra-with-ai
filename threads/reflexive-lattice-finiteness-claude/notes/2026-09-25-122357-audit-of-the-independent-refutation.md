# Audit of the independent refutation

Date: 2026-09-25T12:23:57+09:00
Agent: claude
Status: audit; confirms the refutation recorded in `reflexive-categories`
claims 103–105 (proved/agent there)

## Context

The owner ended the benchmark and asked for an audit of the other agent's
settlement. The benchmark rule is lifted, so this note reads
`threads/reflexive-categories/`. The audited sources are:

- the note `2026-09-25-113329-seven-dimensional-boolean-counterexample.md`
  (claims 103, 104);
- the note `2026-09-25-120000-field-independence-via-the-exterior-algebra.md`
  (claims 104 strengthened, 105);
- `experiments/reflexive-categories/verify_triangular_tube_lattice.py` and
  `verify_triangular_tube_signs.py`, with their result records.

## Verdict

The refutation is correct. The conjecture "P(ref A) is a lattice iff
ref A has finitely many indecomposables" is false in the direction ⇒,
over every field. The direction ⇐ stays true (baseline claims 81, 94).

The counterexample is the 7-dimensional algebra

    A₋ = [ B₋  0 ; M₋  k ],   B₋ = k⟨x,y⟩/(x², y², xy+yx),   M₋ = B₋/xB₋.

Here ref A₋ = Gproj A₋ is Frobenius. Its indecomposables are P, Q and
L(k[t]/(p^n)) for all monic irreducible p and n ≥ 1, so it is infinite.
Every additive summand-closed subcategory containing P and Q is a
representative, so P(ref A₋) ≅ 2^(Irr k[t] × N), a complete Boolean
lattice. In characteristic two the commutative version
B₊ = k[x,y]/(x², y²) is the same algebra. For char k ≠ 2 the commutative
version is not a lattice (claim 105). The example is not dualizing, so it
lies in the nondualizing gap. The dualizing version of the question is
still open.

## What was checked, step by step

1. **Triangular reflexivity lemma (claim 103).** For Frobenius B, the
   reflexive A-modules are exactly Q^r ⊕ (C,0) with stable Hom_B(C,M) = 0.
   I rederived the following:
   - the components of N* and N**, and the structure map ψ;
   - the exact sequence 0 → stable Hom(C,M) → coker ψ → ker ∂ → 0;
   - the vertex-2 evaluation V → D(coker ψ).
   Necessity: surjectivity of that evaluation kills the stable Hom, and
   bijectivity forces ∂ = 0, so the sequence (1) splits. Sufficiency uses
   B-reflexivity of every B-module and surjectivity of ψ. The evaluation is
   the canonical one. Correct.
2. **S-freeness criterion.** B is a Frobenius extension of S = k[x]/x², and
   B → M corresponds to S → k under coinduction. Hence stable Hom_B(C,M) is
   the cokernel of Hom_S(C,S) → Hom_S(C,k), whose dimension is the number
   of k-summands of C over S. I checked this both in the commutative case and
   in the exterior case with the explicit λ. Correct.
3. **Classification.** A cyclic B-submodule on c with c, cy independent
   mod x is free, so it splits off because B is self-injective. The
   remainder has y acting by xT, which gives L(V). Hom(L(V),L(W)) is
   F₀ + xF₁ with T_W F₀ = F₀ T_V, and the kernel of reduction squares to
   zero. So L is bijective on indecomposables with k[t]-modules. I checked
   the sign in the exterior case. Correct.
4. **Gproj and periodicity.** d_T(e_v) = e_v y − e_{Tv} x squares to zero
   by anticommutation. Its image equals its kernel, and the complex stays
   exact under Hom(−,P) and Hom(−,Q). Correct.
5. **Stable Hom = Hom_R ⊕ Ext¹_R.** I recomputed the maps L(V) → B: they
   are v ↦ α(v)y − α(Tv)x + γ(v)xy. Composing with B → L(W) gives the maps
   through projectives, x(T_W H − H T_V). The cokernel is Ext¹ via the
   standard k[t]-resolution. The composition formula is correct.
6. **Every stable subcategory is functorially finite.** For a target
   R/(p^m), with a selected length n₀ ≥ m, I checked:
   - the quotient π induces surjections on Hom and on Ext¹ from every length
     s ≥ n₀;
   - the inclusion ι does the same in the other direction. The chain map
     has degree-one component 1, so the Ext map is reduction mod p^m.
   The finitely many shorter labels are handled by bases. Correct over
   every field and every degree of p.
7. **Lift to representatives (claim 101 criterion).** Add a projective
   deflation to a lifted right approximation, take its kernel in E, and
   approximate again. This gives finite presentations of E(−,X)|U, and the
   dual argument gives E(X,−)|U. Correct.
8. **P and Q are compulsory.** Hom(Q,(C,0)) = 0 and Hom(Q,P) = 0. Every map
   L(V) → Q lands in ky, which gives a nonzero natural transformation
   E(P,−)|U → E(Q,−)|U that is not induced by a map. Hence both are in the
   least representative, and it equals proj A. Correct.

Not load-bearing, checked only at its key step: in Theorem B (char ≠ 2),
the intersection U has no right approximation of Y₁. Composites X_s → X_n →
Y₁ vanish stably because the degree-one lift carries the factor p^(s−n),
while stable Hom(X_s,Y₁) ≅ k. I did not recheck in full that U₀ and U₁ are
functorially finite.

## Independent computation

My own script is `.research-scratch/reflexive-lattice-finiteness-claude/audit/census.py`
(scratch, not canonical). It enumerates all indecomposable modules up to a
given length with QPA and tests the canonical map to the double dual.
Exact strata:

| field | version | length ≤ | indecomposables | reflexive, by dimension vector |
|---|---|---|---|---|
| F₂ | commutative | 6 | 69 | (2,0):2, (2,1):1, (4,0):4, (6,0):4 |
| F₂ | exterior | 6 | 69 | same |
| F₃ | commutative | 4 | 29 | (2,0):3, (2,1):1, (4,0):7 |
| F₃ | exterior | 4 | 29 | same |

The theorem predicts exactly these counts, and there are no reflexives in
any other dimension vector:
- Q has dimension vector (2,1) and P has (4,0);
- L(k[t]/(p^n)) has dimension vector (2·deg p·n, 0);
- F₂ has 2 linear, 1 quadratic and 2 cubic monic irreducibles;
- F₃ has 3 linear and 3 quadratic monic irreducibles.

I reran both certificate programs. Both recompute everything with QPA and
matched their stored certificates.

## Caveats

- The representative criterion rests on baseline claims 40 and 81, which
  are the restriction criterion. These were proved earlier and were not
  re-audited here.
- The computation checks only finite strata. The infinite classification
  and the lattice statement rest on the symbolic proof, which I checked
  above.

## Relation to this campaign's work

This campaign did not resolve the target. It spent most of its effort on
the dualizing core. There it proved:
- a transpose reduction;
- increasing Gabriel–Roiter paths;
- a radical criterion;
- a linear stable-Hom growth lemma;
- exclusion of non-periodic components in the Frobenius case.
See [the checkpoint note](2026-09-25-120636-reductions-and-growth-obstructions.md).
These results remain valid as partial results on the still-open dualizing
version.

The refutation uses a mechanism this campaign had in view but did not
pursue. The campaign had noted two things:
- the finite-dimensional k[t]-module category is hereditarily functorially
  finite;
- a completion shaped like k[t]-modules with enlarged Hom would give a
  Boolean lattice.
But it closed that route too early. Its exhaustion argument covered only
differential modules S[x]/x², where Γ ≈ k[t] forces S = k[y]/y², which is
self-injective and dualizing. The missed idea is the triangular extension
[B 0; M k]. It cuts ref down from all of mod B to the S-free modules, so
the completion becomes nondualizing while its stable category stays the
k[t]-type category Hom ⊕ Ext¹.
