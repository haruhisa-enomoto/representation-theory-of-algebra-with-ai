# Durable claims: image-closed

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. FOUNDATION (imported)

Status: proved/agent in pretorsion-partner (claims 11/12/28); row 44 independently reproved: claude 2026-07-12 (anti-exchange + idempotence + JI converse re-derived; A₃ verifier rerun; census C3)

Statement: FOUNDATION (imported): image-closed = Gen∩Cogen-fixed = pretorsion middles (every fin-dim A); L_I complete; rep-finite: h is a convex geometry, join-irreducibles = point closures icl(M), tight-pair embedding Δ: L_I → L_Q×L_S; L_I join-SD but not always meet-SD (A₃ witness); #middles for linear A_n = median Genocchi A005439(n+1)

Evidence:
- pretorsion-partner claims 11/12/28; notes there `2026-07-12-1310`, `2026-07-12-1330`; this thread `2026-07-12-1935-claude-foundations-deletable-boolean.md` §1

Dependencies: pretorsion-partner:11, pretorsion-partner:28, pretorsion-partner:12

### 2. LEMMA AE

Status: proved/agent (claude 2026-07-12)

Statement: LEMMA AE: the pointwise intersection of two anti-exchange closure operators is anti-exchange whenever it is idempotent; so the module content of the convex-geometry theorem is exactly the epi–mono absorption (idempotence)

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §1.2

Dependencies: none

### 3. LEMMA SP (+ dual)

Status: proved/agent (claude 2026-07-12); flagged likely known — literature task L2; census C5

Statement: LEMMA SP (+ dual): for additive C, X ∈ ind C: X ∉ Gen(C∖X) ⟺ X split projective in C; dually for Cogen/split injective. No image-closedness or rep-finiteness. Computational form (Remark SP-c): non-split epi onto X exists ⟺ radtrace(X) + tr_{C∖X}(X) = X; dual via radker ∩ rej = 0

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §2; `experiments/image-closed/li_small_census.py`

Dependencies: none

### 4. THEOREM D (deletability)

Status: proved/agent (claude 2026-07-12); census C6 (non-tautological: split proj/inj via radical-trace criteria)

Statement: THEOREM D (deletability): for image-closed Z and X ∈ ind Z (any fin-dim A): Z∖X image-closed ⟺ X ∈ sp(Z) ∪ si(Z). Rep-finite corollaries: ex(C) = sp(C) ∪ si(C); C = icl(sp ∪ si) with unique minimal spanning set; lower covers of C = C∖X for X ∈ ex(C); down-degree = #sp + #si − #(sp∩si). L_I symmetrizes the L_Q law ex = sp

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §3

Dependencies: none

### 5. Point closures = matrix subquotients

Status: proved/agent (claude 2026-07-12; JI part imported from row 44 + audit, re-verified)

Statement: Point closures = matrix subquotients: icl(M) = add{im f : f ∈ Hom(M^a, M^b)}; these are the completely join-irreducibles of L_I (rep-finite)

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §4

Dependencies: pretorsion-partner:12

### 6. SELF-DUALITY

Status: proved/agent (claude 2026-07-12; one-line from exactness of D)

Statement: SELF-DUALITY: D gives L_I(A) ≅ L_I(A^op) as graded lattices; R_I(A;q) = R_I(A^op;q) always. The OP-analogue for L_I is automatic; information sits in unimodality/palindromy/Sperner of R_I

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §5

Dependencies: none

### 7. THEOREM B (Boolean dichotomy)

Status: proved/agent (claude 2026-07-12); census C7 (proj/inj marked by construction)

Statement: THEOREM B (Boolean dichotomy): every additive subcategory image-closed ⟺ every X ∈ ind A projective or injective; forces rep-finiteness (#ind ≤ 2·#simples); rep-finite: ⟺ L_I = 2^{ind A}. Contrast: L_Q Boolean ⟺ semisimple. Hereditary line examples: exactly A₁, A₂, A₃ sink/source

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §6

Dependencies: none

### 8. LEMMA CG

Status: proved/agent (claude 2026-07-12); census C8 consistency

Statement: LEMMA CG: finite convex geometry distributive ⟺ closure pointwise-decomposable ⟺ downset geometry of x ⪯ y ⟺ x ∈ h(y). LEMMA N: L_I distributive ⟹ every npi X lies in icl(M) for a single M ≇ X

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §7

Dependencies: none

### 9. INDEPENDENCE PACKAGE

Status: proved/agent (claude 2026-07-12) + verified-computationally (census, exact scope row 10)

Statement: INDEPENDENCE PACKAGE: distributivity of L_I is independent of CFY's L_Q condition in both directions. E1: equioriented A₃ (all tops/socles simple, L_Q & L_S distributive) has L_I non-distributive, not even meet-SD; E2: A₃ sink 1→2←3 has L_Q non-distributive but L_I Boolean (2⁶); E3: k[x]/xⁿ has L_I = (n+1)-chain — distributive non-Boolean. CFY's condition is provably not the L_I answer

Evidence:
- `2026-07-12-1935-claude-foundations-deletable-boolean.md` §7

Dependencies: image-closed:10

### 10. CENSUS v4

Status: verified-computationally — exact scope: these 22 algebras over GF(2), with C5/C6 run on the 20 full-mode cases

Statement: CENSUS v4: first-principles GF(2) verification (machinery promoted to `lib/python/subcat/gf2rep.py` with tests; relations check C0, checks C1–C11) on 22 algebras: 20 full-mode cases and A₅ linear/A₅ zigzag in light mode (heavy C5/C6 skipped only there). The 22 values of `#L_I` are 2, 8, 56, 64, 64, 608, 784, 880, 3, 4, 28, 100, 304, 13, 45, 178, 20, 40, 2816, 736, 9440, 18752. Reproduces median Genocchi 2, 8, 56, 608, 9440 (n ≤ 5) independently of QPA; emits rank/μ profiles, copoint types, and closed-set masks.

Evidence:
- `experiments/image-closed/li_small_census.py`; `lib/python/subcat/gf2rep.py` + `test_gf2rep.py`; paired `data/image-closed/li_small_census.json` and `results/image-closed/li_small_census.md`

Dependencies: none

### 11. PROPOSITION AX

Status: proved/agent (claude 2026-07-12)

Statement: PROPOSITION AX: q, s, h satisfy anti-exchange on ind A for EVERY finite-dimensional A (two-module radical-trace iteration; h via Lemma AE + idempotence). Corollary AX.1 (self-extremality): icl(X)∖[X] is image-closed for every X. Corollary AX.2: row 44's convex-geometry clause holds without rep-finiteness as a finitary anti-exchange closure (finite convex geometry / grading / JI statements still need rep-finiteness)

Evidence:
- `2026-07-12-2015-claude-theorem-f1-distributivity.md` §1

Dependencies: image-closed:2, pretorsion-partner:12

### 12. THEOREM F1 (distributivity characterization, CFY analogue, NO rep-finiteness)

Status: proved/agent (claude 2026-07-12); census C10 validates the F1 predicate on all 22 GF(2) cases

Statement: THEOREM F1 (distributivity characterization, CFY analogue, NO rep-finiteness): L_I(A) distributive ⟺ every npi X ∈ ind A satisfies (G(X) ⊆ C(X) and X gen-prime) or (C(X) ⊆ G(X) and X cogen-prime), where G(X)/C(X) = single generators/cogenerators and gen-prime = the non-generators do not jointly generate (Lemma P: ⟺ X ∉ Gen(ind∖G(X)); simple top ⟹ gen-prime). Both clauses necessary in data (A₄ sink3 M[2,4]: nested but not gen-prime; A₄ zigzag M[1,4]: G = C = {X}, neither prime). Proof via Lemma PW (distributive ⟺ h pointwise-decomposable, using AX.1) + four-case construction.

Evidence:
- `2026-07-12-2015-claude-theorem-f1-distributivity.md` §§2–3, 5; row 10 artifacts

Dependencies: none

### 13. COROLLARIES OF F1

Status: proved/agent (claude 2026-07-12); F1.3's CFY half proved/literature: exact statement matched 2026-07-12 in Campanini–Fedele–Yıldırım, Lattices of pretorsion classes, `references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex` lines ≈155–165, 659, 1249–1258 (fin-dim, no rep-finiteness; their L_t = L_Q)

Statement: COROLLARIES OF F1: (F1.1) all indecs simple top+socle (e.g. Nakayama) ⟹ distributive ⟺ nested cones at every npi. (F1.2) connected Nakayama: L_I distributive ⟺ simple, or hereditary 2-simples (A₂, Boolean), or local uniserial (chain). (F1.3) L_Q version: L_Q(A) distributive ⟺ every non-projective indec gen-prime; with CFY this reformulates CFY's theorem as [all non-proj gen-prime ⟺ all tops simple]

Evidence:
- `2026-07-12-2015-claude-theorem-f1-distributivity.md` §4; `2026-07-12-2310-claude-con-dichotomy-cfy-check-sperner-bh.md` §2

Dependencies: none

### 14. THEOREM SD-I

Status: proved/agent (claude 2026-07-12)

Statement: THEOREM SD-I: L_I(A) meet-SD ⟺ SD ⟺ distributive (rep-finite), so Theorem F1 characterizes all three; THEOREM CJR-I: canonical joinands of image-closed C = matrix-subquotient cones icl(x), x ∈ sp(C) ∪ si(C); canonical join complex = independence complex of icl. Via the general-CG theorems `pretorsion-partner:85,86` (archive note 2026-07-05-0600, Q10-audited; proofs re-verified by claude 2026-07-12, fully general) + Theorems D, F1

Evidence:
- `2026-07-12-2110-claude-sd-dichotomy-cjr-circuits.md` §§1–2

Dependencies: image-closed:12, pretorsion-partner:85, pretorsion-partner:86

### 15. PROPOSITION CA (circuit anatomy)

Status: proved/agent (claude 2026-07-12)

Statement: PROPOSITION CA (circuit anatomy): rooted circuits (S,X) of icl have npi roots, split S = S_g ∪ S_c with `#S_g ≤ ℓ(top X)` and `#S_c ≤ ℓ(soc X)`; Carathéodory(L_I) ≤ max_npi(ℓ(top)+ℓ(soc)); simple-top-socle algebras: Carathéodory ≤ 2, circuits fully described (singleton stems = dominances, 2-stems = crossings)

Evidence:
- `2026-07-12-2110-claude-sd-dichotomy-cjr-circuits.md` §3

Dependencies: none

### 16. THEOREM LT — CONJECTURE C2 REFUTED

Status: proved/agent + verified-computationally (claude 2026-07-12; census case looptrap_r2, count 20, direct distributivity true)

Statement: THEOREM LT — CONJECTURE C2 REFUTED: the loop-trap Λ₂ = k(u→v, loop ρ)/(ρ², ρa) is connected, 2 simples, string, with L_I(Λ₂) DISTRIBUTIVE, 20 elements (downsets of a V-poset + 2 isolated), not Boolean, not local uniserial. Sole npi S_v: G = {S_v,M_ρ,N₁} ⊆ C = G ∪ {M_a}, simple top

Evidence:
- `2026-07-12-2130-claude-looptrap-c2-refuted-hereditary.md` §§1–2; census artifacts row 10

Dependencies: none

### 17. THEOREM LT3 (primeness indispensable)

Status: proved/agent + verified-computationally (claude 2026-07-12; census looptrap_r3)

Statement: THEOREM LT3 (primeness indispensable): Λ₃ = same quiver with (ρ³, ρa) has ALL npi cones nested (S_v, M_ρ¹, N₁) yet L_I(Λ₃) NOT distributive (40 elements): gen-primeness fails at N₁ (top S_u ⊕ S_v covered jointly by non-generators M_a, P_v). Nested-cones alone does not characterize distributivity. Also Lemma S (npi simple of type g ⟹ out-arrows are loops, S ⊆ soc P(S)); Lemma M (in distributive L_I every ⪯-maximal indec is proj or inj)

Evidence:
- `2026-07-12-2130-claude-looptrap-c2-refuted-hereditary.md` §§3–4

Dependencies: none

### 18. TRANSFER LEMMA + original rep-finite THEOREM H

Status: proved/agent (its rep-finite classification is the representation-finite case of claim 31)

Statement: TRANSFER LEMMA + original rep-finite THEOREM H: for hereditary kQ, F1-violations transfer from any full subquiver; connected hereditary rep-finite: L_I distributive ⟺ Boolean ⟺ Q ∈ {A₁, A₂, A₃ sink, A₃ source}. D₄-subspace violation is census-certified. This scope is superseded by row 31, which proves the classification in arbitrary representation type; ID 18 is retained for the original proof package and certificates.

Evidence:
- `2026-07-12-2130-claude-looptrap-c2-refuted-hereditary.md` §5

Dependencies: none

### 19. PROPOSITION R1

Status: R1 proved/agent; U open, verified-computationally on all 22 GF(2) census algebras (all unimodal)

Statement: PROPOSITION R1: the q^{n−1}-coefficient of R_I(A;q) is #proj + #inj − #(proj∩inj); the q¹-coefficient is #{x : add x image-closed}. CONJECTURE U: R_I(A;q) is unimodal for every rep-finite A.

Evidence:
- `2026-07-12-2200-claude-rank-profiles-local-copoint-theorem.md` §§1–2; row 10 artifacts

Dependencies: none

### 20. LEMMA CP (general finite convex geometries; likely known, literature task L4)

Status: proved/agent (claude 2026-07-12); census C11

Statement: LEMMA CP (general finite convex geometries; likely known, literature task L4): copoints at x = meet-irreducibles attached to x; #MI = Σ_x μ(x) ≥ #JI; distributive ⟺ μ ≡ 1 ⟺ #MI = #JI

Evidence:
- `2026-07-12-2200-claude-rank-profiles-local-copoint-theorem.md` §3

Dependencies: none

### 21. THEOREM LOC (local copoint theorem)

Status: proved/agent (claude 2026-07-12); census C11 + μ-profiles on all 22 GF(2) cases

Statement: THEOREM LOC (local copoint theorem): for rep-finite A and x ∈ ind A: μ_I(x) = 1 ⟺ x projective, injective, or (G⊆C ∧ gen-prime) or (C⊆G ∧ cogen-prime) at x. Theorem F1 = "μ_I ≡ 1". Unique copoint (when it exists) = icl(union of all avoiders). Per-point census data matches exactly (e.g. Λ₃: healthy npi's μ=1, ¬gen-prime N₁ μ=2; D₄: X_ij μ=3, H μ=6).

Evidence:
- `2026-07-12-2200-claude-rank-profiles-local-copoint-theorem.md` §4; row 10 artifacts

Dependencies: image-closed:12

### 22. THEOREM CON-I

Status: proved/agent (claude 2026-07-12; general-CG Boolean dichotomy import: statement/frame/Lemma 2 fully re-verified, Lemma 1 structural + Q10 audit)

Statement: THEOREM CON-I: Con(L_I(A)) Boolean ⟺ L_I distributive ⟺ F1 condition (rep-finite); every crossing/primeness junction leaves a congruence trace. Plus per-label edge balance (C ↔ C∪M bijection; updeg(∅) = #isolated, downdeg(ind A) = #(proj∪inj)) and the κ-reading of LOC (κ(icl x) defined ⟺ F1 at x)

Evidence:
- `2026-07-12-2310-claude-con-dichotomy-cfy-check-sperner-bh.md` §1

Dependencies: none

### 23. Distributive image closure and finite representation type

Status: proved/agent

Statement: Let A be an artin algebra, with finitely generated right modules.
If `L_I(A)` is distributive, then A is representation-finite. More generally,
if C is image-closed and `[0,C]` is distributive, every indecomposable M in C
satisfies `#ind icl(M) <= 2^(length M)-1`, and every indecomposable
`X in icl(M)` not isomorphic to M has `length X < length M`. The compact
elements of `[0,C]` are exactly its subcategories with finitely many
indecomposable isomorphism classes. If
`C=icl(M_1 direct-sum ... direct-sum M_t)` with each M_i indecomposable, then

```text
#ind C <= sum_i (2^(length M_i)-1),
length X <= max_i length M_i                 for every X in ind C.
```

In particular, when `L_I(A)` is distributive these bounds apply to
`C=mod A` with the M_i running through the distinct indecomposable
projectives and injectives. No assumption on the ground field or splitting
is needed in the finite-dimensional case.

Evidence:
- [Radical reduction and finite descent](notes/2026-09-13-133048-distributivity-forces-finite-representation-type.md)

Dependencies: none; the proof rederives the matrix-image and point-closure
facts used in the argument.

### 24. Bottom-heaviness fails even in directed type

Status: refuted (proved/agent counterexample, Codex 2026-12-31)

Statement: BH-I, the assertion a_i ≥ a_(n−i) for every i ≤ n/2,
fails even for representation-directed radical-square-zero algebras
over every field. The hereditary version BH-I′ remains open.

Evidence:
- [Directed failure](notes/2026-12-31-190629-loopless-palindromy-and-sperner-products.md)
- [Earlier loop-trap refutations](notes/2026-07-12-2310-claude-con-dichotomy-cfy-check-sperner-bh.md) §3

Dependencies: none

### 25. Failure of Sperner and strong Sperner

Status: refuted (proved/agent counterexamples, Codex 2026-12-31)

Statement: Over every field some representation-finite finite-dimensional
algebras have image lattices of width strictly exceeding their largest
rank size. This refutes universal S-I and universal strong Sperner.
The construction uses direct products. The positive exact-width census
remains valid on its recorded 18 cases over GF(2).

Evidence:
- [Sperner failure via products](notes/2026-12-31-192044-sperner-failure-for-image-closure.md)
- [Census](../../results/image-closed/li_sperner_bh_probe.md)

Dependencies: type-a-pretorsion-combinatorics:1, image-closed:49

### 26. LEMMA FE (free = extreme, general finite convex geometries; independent anti-exchange proof, re-proving the

Status: proved/agent (claude 2026-07-12)

Statement: LEMMA FE (free = extreme, general finite convex geometries; independent anti-exchange proof, re-proving the outside-audit CJC clause) + THEOREM α-I: independence number α(L_I) = max canonical-joinand count = max over image-closed C of #sp(C) + #si(C) − #(sp∩si)(C) = maximal down-degree

Evidence:
- `2026-07-12-2340-claude-independence-number.md`

Dependencies: none

### 27. LEMMA R2 (rad²-zero dictionary)

Status: proved/agent (claude 2026-07-13); census case two_socket_trap has `#L_I = 736`, with F1-failure set {W₁₂,N₁,N₂,Z} exactly as predicted

Statement: LEMMA R2 (rad²-zero dictionary): for rad²A = 0, non-simple indec A-modules ↔ non-simple indec reps of the separated quiver via (top, rad, structure maps); ind A certifiably computable when the separated quiver is Dynkin. THEOREM TS: the two-socket trap B₂ (u₁,u₂ → v, loop; rad²-zero, separated quiver = D₄ subspace) is NOT distributive — crossing Z ∈ G(W₁₂)∖C(W₁₂), Y ∈ C(W₁₂)∖G(W₁₂). Sockets at looped vertices are unique in the distributive class (Λ₂ one-socket works; B₂ two-socket and Λ₃ deep-loop fail)

Evidence:
- `2026-07-13-0010-claude-rad2zero-dictionary-two-socket.md` §§1–2

Dependencies: none

### 28. Copoints from the top and socle and exact transport

Status: proved/agent

Statement: For any representation-finite Artin algebra and indecomposable
X, the image copoints at X are the distinct maximal sets among
{Y : p Hom(Y,X)=0} and {Y : Hom(X,Y)i=0}, for simple quotients p and
simple submodules i of X. For split basic radical-square-zero algebras,
all quotient, submodule and image copoints at nonsimples correspond under
separation, replacing the set of all simples by that of the other side.
In particular every such μ is preserved.

Evidence:

- [The formula and transport](notes/2026-12-31-175709-copoints-from-top-and-socle-and-exact-transport.md)

Dependencies: image-closed:29

### 29. THEOREM T (transport) + LEMMA T.1

Status: proved/agent (claude 2026-07-13)

Statement: THEOREM T (transport) + LEMMA T.1: for rad²A = 0, Φ: Hom_A(M,N) ↠ Hom_Γ(X_M,X_N) is surjective with radical-hom kernel; epis ↔ epis, monos ↔ monos; hence Gen/Cogen cones, gen/cogen-primeness, proj/inj/npi status, and μ = 1 (via LOC) transport at non-simple indecomposables along the separated-quiver dictionary. Simples are inert on both sides

Evidence:
- `2026-07-13-0100-claude-transport-theorem-rad2zero-classification.md` §1

Dependencies: none

### 30. Distributive image closure over Artin algebras

Status: proved/agent

Statement: For a connected basic Artin algebra, L_I is distributive
exactly for local uniserial rings, two vertices with one edge of
dimensions (1,1) or (1,2), plain three-vertex source stars, and
a plain arrow into a vertex with a plain loop and radical square
zero, allowing opposites. Dimensions are left and right dimensions
of the first radical bimodule and plain means (1,1). The respective
dominance posets are a chain of the regular length, antichains on
three or four points, an antichain on six points, and x<y,z with
two isolated points. Take disjoint unions for products. All resulting
ideal lattices are normal and strongly Sperner with log-concave
profiles. Lower ranks are no larger than their reflected ranks, with
symmetry exactly when there is no looped-arrow factor.

Evidence:

- [Artin classification and ranks](notes/2026-12-31-175853-distributive-image-closure-over-artin-algebras.md)
- [Split presentations](notes/2026-09-13-135016-split-basic-distributivity-classification.md)

Dependencies: image-closed:23

### 31. Hereditary distributivity is Booleanity

Status: proved/agent

Statement: For every finite-dimensional path algebra kQ over a field,
`L_I(kQ)` is distributive if and only if it is Boolean, equivalently if
and only if every indecomposable kQ-module is projective or injective.
No representation-finiteness assumption is required.

Evidence:
- [Hereditary classification](notes/2026-07-13-0100-claude-transport-theorem-rad2zero-classification.md), Section 2

Dependencies: image-closed:7, image-closed:12, image-closed:18.

### 32. THEOREM F1-U (one-line criterion)

Status: proved/agent (claude 2026-07-13)

Statement: THEOREM F1-U (one-line criterion): L_I(A) distributive ⟺ for every x ∈ ind A the non-dominating locus U_x = {y : x ∉ icl(y)} is image-closed (every fin-dim A; three-line proof from Lemma PW). Rep-finite refinement: μ_I(x) = #maximal image-closed subclasses of U_x; μ = 1 ⟺ U_x closed (= the unique copoint). F1a's conceptual half RESOLVED; Theorem F1's nested+primeness form remains the practical test

Evidence:
- `2026-07-13-0140-claude-ux-form-boolean-classification.md` §1

Dependencies: image-closed:12

### 33. THEOREM B-C (Boolean classification, L1 resolved)

Status: proved/agent (claude 2026-07-13)

Statement: THEOREM B-C (Boolean classification, L1 resolved): for elementary A, every indec proj-or-inj ⟺ A ≅ product of kA₁, kA₂, kA₃-zigzag (simples proj-or-inj ⟹ bipartite ⟹ no relations ⟹ hereditary; root count). No literature name found in three targeted searches — likely folklore; recorded as our theorem

Evidence:
- `2026-07-13-0140-claude-ux-form-boolean-classification.md` §2

Dependencies: none

### 34. THEOREM CL (classification)

Status: proved/agent (claude 2026-07-13; CL(2) uses the owner-checked L_Q minimal-cover row)

Statement: For representation-finite `A`, THEOREM CL (classification): image-closed Z ↔ free basic modules W_Z = ⊕(sp(Z) ∪ si(Z)) (freeness: X ∉ icl(add(W∖X))); refined pair form Z = Gen(⊕sp Z) ∩ Cogen(⊕si Z) with Gen Z = Fac(⊕sp), Cogen Z = Sub(⊕si) — the τ-tilting-style dictionary; #summands of W_Z = down-degree, max = α(L_I)

Evidence:
- `2026-07-13-0230-claude-classification-roof-supersolvable.md` §1

Dependencies: none

### 35. THEOREM ROOF (closure cube)

Status: proved/agent (claude 2026-07-13); ES clause proved/literature (exact source checked)

Statement: THEOREM ROOF (closure cube): inside L_I (any fin-dim A), the 2³ combinations of Q/S/E-closure give exactly: L_I (none); L_Q, L_S, L_IE = IE-closed (single); tors, torf, Ideals(A)^op = {mod A/I} (pairs; Q∩S ⊄ E); Serre ≅ 2^simples (triple). All are complete meet-subsemilattices. E-face = torsion world, E-free face = its pretorsion shadow; wide/ICE sit inside the E-face. L5 RESOLVED: Enomoto–Sakai, arXiv:2208.13937 (IE-closed.tex ≈ line 446): IE-closed ⟺ C = T ∩ F for a torsion class T and torsion-free class F (independent pair) — exactly parallel to image-closed ⟺ pretorsion middle (row 34 of pretorsion-partner); torsion hearts (interval version, Eno2) are IE-closed, converse relation per their §; "IE = torsion hearts" in the committed note is imprecise, this row is canonical

Evidence:
- `2026-07-13-0230-claude-classification-roof-supersolvable.md` §2; `references/items/arxiv/2208.13937v1/source/IE-closed.tex`

Dependencies: pretorsion-partner:11

### 36. CONJECTURE SS-I

Status: refuted (claude 2026-07-16): `L_I(Λ₄)` (looptrap r=4, 9 indecomposables, 70 elements) has no left-modular maximal chain — exact computation, certificate W1 of claim 44; the original 14-case positive scope (`#L_I ≤ 200`) remains correct boundary data

Statement: CONJECTURE SS-I: L_I(A) is supersolvable for every rep-finite A. Exact left-modular-chain tests pass on all 14 census cases with `#L_I ≤ 200`, including every non-distributive case in that scope. Row 39 refines this to a Loewy-adapted chain conjecture and is the active formulation; ID 36 is retained for the original conjecture and probe package.

Evidence:
- `2026-07-13-0230-claude-classification-roof-supersolvable.md` §3; paired supersolvability probe artifacts

Dependencies: image-closed:44

### 37. LEMMA LL

Status: proved/agent (claude 2026-07-13)

Statement: LEMMA LL: the radical filtration Z_k = mod(A/rad^k) = {LL ≤ k} is image-closed for every A, k (Loewy length is monotone under quotients and submodules); the plain LENGTH filtration is not (D₄: H ∈ icl({ℓ≤4}))

Evidence:
- `2026-07-13-0350-claude-loewy-flag-left-modularity.md` §1

Dependencies: none

### 38. REFUTED: "bi-closed ⟹ left-modular in LI"

Status: refuted + data (claude 2026-07-13); probe artifacts

Statement: REFUTED: "bi-closed ⟹ left-modular in L_I". Certificate: L_I(Λ₃), m = mod(Λ₃/⟨ρ⟩) with pentagon x = {S_v,M_ρ¹,N₂} ⊂ y = x∪{N₁}; mechanism = N₁'s gen-primeness failure. Also: non-LM elements of L_I(A₃ linear) = exactly the 16 sets containing a crossing half of S₂ without S₂ — LM failure is governed by the F1 violation calculus

Evidence:
- `2026-07-13-0350-claude-loewy-flag-left-modularity.md` §2; paired Loewy/left-modularity probe artifacts

Dependencies: none

### 39. CONJECTURE LM-R (radical powers are left-modular in LI) + CONJECTURE SS-I′ (a left-modular maximal chain

Status: LM-R and SS-I′ refuted (claude 2026-07-16): `Z₂ = mod(Λ₄/rad²)` is not left-modular in `L_I(Λ₄)` (pentagon certificate W2 of claim 44, instantiating the recorded pentagon reduction), and SS-I′ fails with SS-I (claim 36); Proposition ED and identities (i)–(ii) remain proved/agent; the 16-case positive scope (≤ 620, incl. A₄ linear) remains correct boundary data

Statement: CONJECTURE LM-R (radical powers are left-modular in L_I) + CONJECTURE SS-I′ (a left-modular maximal chain exists through the Loewy flag — Loewy-adapted supersolvability). Pentagon reduction recorded: LM-R ⟺ no closed x ⊊ y with x∩Z_k = y∩Z_k and icl(x∪Z_k) = icl(y∪Z_k); partial identities (i) z = tr_x(z) + soc_k(z), (ii) rej_x(z) ∩ rad^k z = 0. PROPOSITION ED (proved): for z ∈ icl(x∪Z_k)∖icl(x): z/rej_x(z) ∈ x with Loewy-small rejected part (Gen-side case), dually tr_x(z) ∈ x with Loewy-small quotient (Cogen-side case); remaining gap = small-part capture in add(x ∪ (Z_k∩y))

Evidence:
- `2026-07-13-0350-claude-loewy-flag-left-modularity.md` §§2–3; `2026-07-13-0420-claude-lmr-extension-dichotomy.md`; `2026-07-13-0440-claude-program-status-handoff.md`; refutation: `2026-07-16-234420-claude-three-geometry-interaction-package.md` §6 + claim 44 artifacts

Dependencies: image-closed:36, image-closed:44

### 40. THEOREM TP + LEMMA T (tight-pair image)

Status: proved/agent (claude 2026-07-16); verified-computationally — exact scope: check K2 on the 17 GF(2) algebras of the interaction probe

Statement: THEOREM TP + LEMMA T (tight-pair image): rep-finite A. Lemma T: for X ∈ L_I, X ⊆ Q ∈ L_Q: q(X) = Q ⟺ sp(Q) ⊆ X. Theorem TP: Δ = (q,s) is an order-isomorphism of L_I onto {(Q,S) ∈ L_Q × L_S : sp(Q) ⊆ S, si(S) ⊆ Q} with the componentwise order — an extreme-point criterion replacing the tautological image description of pretorsion-partner claim 12. Also Lemma KM recorded with a self-contained fringe-property proof (classical, Edelman–Jamison; exact-source check pending)

Evidence:
- `2026-07-16-234420-claude-three-geometry-interaction-package.md` §§2–3; `experiments/image-closed/li_three_geometry_interaction.py` (K2) + paired `data/image-closed/li_three_geometry_interaction.json`, `results/image-closed/li_three_geometry_interaction.md`

Dependencies: pretorsion-partner:12

### 41. THEOREM FIB (fiber-interval decomposition)

Status: proved/agent (claude 2026-07-16); verified-computationally — exact scope: check K3 on the same 17 algebras

Statement: THEOREM FIB (fiber-interval decomposition): rep-finite A. The fiber of q: L_I ↠ L_Q over Q is the nonempty interval [icl(sp Q), Q] of L_I; L_I is partitioned into #L_Q such intervals (dually [icl(si S), S] over L_S). q and s are surjective, join-preserving, left adjoint to the inclusions L_Q, L_S ↪ L_I. The minimal section Q ↦ icl(sp Q) is not order-preserving — already over A₂: {S₁} ⊆ {S₁,P₁} but bottoms {S₁} ⊄ {P₁}. Rank identity R_I(A;t) = Σ_{Q∈L_Q} Σ_{X∈[icl(spQ),Q]} t^{#X} (systematic exploitation belongs to enumeration)

Evidence:
- `2026-07-16-234420-claude-three-geometry-interaction-package.md` §3; probe K3 artifacts (row 40)

Dependencies: none

### 42. THEOREM CT (copoint transfer) + corollaries + REMARK AE′

Status: proved/agent (claude 2026-07-16; abstract sandwich + survival criterion fully general); CT-mod conditional on `pretorsion-partner:88` (Q11-audited); cdim reading cites Edelman–Saks (deferred literature sweep); verified-computationally — exact scope: K4 + K8 on the 17 algebras

Statement: THEOREM CT (copoint transfer): for closures u,v on a finite set, w = u∧v pointwise: Cop_u(x) ∩ Cop_v(x) ⊆ Cop_w(x) ⊆ Cop_u(x) ∪ Cop_v(x); K ∈ Cop_u(x) survives into Cop_w(x) ⟺ x ∈ v(K∪y) for every y ∉ K∪{x}. Module corollaries: μ_I(x) ≤ μ_Q(x) + μ_S(x) (sharp: equioriented A₃ has μ_I(M[2,2]) = 2 with μ_Q ≡ μ_S ≡ 1; D₄ attains μ_I(H) = 6 = 3+3); no lower bound μ_I ≥ max(μ_Q,μ_S) (A₃ sink M[1,3]: 2/1/1; D₄ I_c: 3/1/1); L_Q, L_S distributive ⟹ μ_I ≤ 2; MI(L_I) ⊆ MI(L_Q) ∪ MI(L_S) as posets, so copoint-poset width is subadditive and (via Edelman–Saks) cdim L_I ≤ cdim L_Q + cdim L_S; CT-mod: every meet-irreducible image-closed class is a trace-bounded class K(x,H) or a dual reject-bounded class. REMARK AE′: the idempotence hypothesis of Lemma AE (claim 2) is automatic, and anti-exchange passes to pointwise meets unconditionally

Evidence:
- `2026-07-16-234420-claude-three-geometry-interaction-package.md` §§2,4; probe K4/K8 artifacts (row 40)

Dependencies: image-closed:2, pretorsion-partner:88

### 43. THEOREM CU (circuit union) + subadditivity package

Status: proved/agent (claude 2026-07-16; abstract); verified-computationally — exact scope: K5/K6/K8 on the 17 algebras

Statement: THEOREM CU (circuit union): for w = u∧v, the rooted-circuit stems of w at r are exactly the minimal members of {C ∪ D : C a u-stem at r, D a v-stem at r}. Corollaries: h-circuit roots = npi (recovers claim 15's root clause); Γ_h ⊆ Γ_q ∪ Γ_s, strictly load-bearing (Λ₃: Γ_q cyclic, Γ_h acyclic); Car(L_I) ≤ Car(L_Q) + Car(L_S) (equality at D₄ and B₂: 3/2/5); Lemma FR: a w-free set splits as a union of a u-free and a v-free set, so α(L_I) ≤ α(L_Q) + α(L_S); Γ_q ∪ Γ_s acyclic ⟹ all three lattices supersolvable (`pretorsion-partner:72`). CORRECTION: the K8 data satisfy the α inequality strictly in all 17 cases, rather than with equality; claim 46 gives the exact law

Evidence:
- `2026-07-16-234420-claude-three-geometry-interaction-package.md` §5; probe K5/K6/K8 artifacts (row 40)
- Correction and exact replacement: `2026-07-20-173743-extreme-transfer-looptrap-acyclicity.md` §1

Dependencies: image-closed:15, pretorsion-partner:72

### 44. REFUTATION PACKAGE: SS-I, SS-I′, LM-R at Λ₄; supersolvability non-transfer

Status: refuted-with-certificates (claude 2026-07-16); direct exact computations; D₄/B₂ L_I-non-SS clause conditional on `pretorsion-partner:72` (Q10-audited; criterion additionally cross-validated computationally in both truth values on all cases with #L ≤ 300)

Statement: REFUTATION PACKAGE at Λ₄ = k(u→v, loop ρ)/(ρ⁴, ρa): (R1) L_I(Λ₄) (70 elements) has 30 left-modular elements and no LM maximal chain — SS-I and SS-I′ false; mechanism: Γ_h 2-cycle N₁ ⇄ N₂ (h-stems {N₁,N₃} at N₂, {M_a,N₂} at N₁). (R2) Z₂ = mod(Λ₄/rad²) is image-closed but not left-modular: pentagon x = {S_v,M_ρ¹,M_ρ²,N₃} ⊂ y = x∪{N₂} with (x∨Z₂)∧y = y, x∨(Z₂∧y) = x — LM-R false; Z₁, Z₃ remain LM there; instantiates claim 39's pentagon reduction. (R3) supersolvability does not transfer: D₄ subspace has L_Q, L_S supersolvable (direct LM chains, 192 elements each) yet Γ_h 2-cycle X_02 ⇄ H (stems {P₀,P₁,P₂,X_01,X_02} at H, {I_c,H} at X_02), so L_I non-SS; conversely Λ₃ has L_I supersolvable, L_Q not. Λ₄ is the smallest known SS-I/LM-R counterexample

Evidence:
- `2026-07-16-234420-claude-three-geometry-interaction-package.md` §6; `experiments/image-closed/li_ssi_lmr_shuffle_refutation.py` (W1, W2, W3a, W3b) + paired `data/image-closed/li_ssi_lmr_shuffle_refutation.json`, `results/image-closed/li_ssi_lmr_shuffle_refutation.md`

Dependencies: image-closed:39, pretorsion-partner:72

### 45. The shuffle property for split representation-finite algebras

Status: proved/agent (general shuffle assertion refuted)

Statement: A split basic connected representation-finite algebra over
any field has every full image deletion word a shuffle of a quotient
and a submodule deletion word exactly for truncated polynomial rings,
hereditary A₂, any hereditary A₃, alternating A₄, source or sink D₄,
and the three-vertex line with its length-two path killed. Take products
and Morita equivalences. The minimum number of indecomposables for
failure is four, attained by the radical-square-zero two-cycle.

Evidence:

- [Classification and four-object obstruction](notes/2026-12-31-175709-shuffle-classification-for-split-algebras.md)
- [Original shuffle obstructions](notes/2026-07-16-234420-claude-three-geometry-interaction-package.md) §7

Dependencies: image-closed:29, image-closed:50

### 46. THEOREM EP-T + exact α tight-pair law

Status: proved/agent (codex 2026-07-20); stored K8 values re-audited on the 17-case GF(2) interaction scope

Statement: For finite convex geometries u,v, w=u∧v, and every w-closed X, ex_w(X) = ex_u(uX) ∪ ex_v(vX). Hence for rep-finite A, α(L_I(A)) = max{|sp(Q) ∪ si(S)| : (Q,S) tight}, where tight means sp(Q) ⊆ S and si(S) ⊆ Q. If a_q=α(L_Q), a_s=α(L_S), then α(L_I)=a_q+a_s−min_tight[(a_q−|sp Q|)+(a_s−|si S|)+|sp Q∩si S|]. Additivity holds iff one tight pair realizes both side maxima with disjoint extreme sets. The literal-additivity reading of claim 43 is refuted already by A₂: 2+2−3=1; among the 17 stored cases the defect is 1 in 15 and 2 in the two three-simple rad²-zero Nakayama cases

Evidence:
- `2026-07-20-173743-extreme-transfer-looptrap-acyclicity.md` §1; numerical scope in the claim 43 K8 artifacts

Dependencies: image-closed:26, image-closed:40, image-closed:43

### 47. THEOREM SE + LT-ACY (side-essential survival and loop-trap boundary)

Status: proved/agent (codex 2026-07-20); Λ₄ instance agrees with claim 44's exact certificate

Statement: For a u-stem C and v-stem D at x, U=C∪D is a stem for w=u∧v iff for every z∈U, x∉u(U∖z) or x∉v(U∖z) (the pair is side-essential). A surviving u-edge need not be witnessed on the u-side: an explicit four-point pair of convex geometries re-sources it through v. For the loop-traps Λ_r=k(u→v, loop ρ)/(ρ^r,ρa), r≥2, write M_i=(0,k[t]/t^{i+1}) and N_i=(k,k[t]/t^{i+1};a(1)=t^i), with M₀=S_v, N₀=M_a. The h-stems are exactly {M_j},{N_j} at M_i for 0≤i<j≤r−1, and {N_p,N_j} at N_i for 0≤p<i<j≤r−1; there are no others. Thus Γ_h(Λ_r) is acyclic, equivalently L_I(Λ_r) supersolvable, iff r≤3. For r≥4, {N₀,N₂} at N₁ and {N₁,N₃} at N₂ give a 2-cycle; this proves and explains the exact Λ₃→Λ₄ transition

Evidence:
- `2026-07-20-173743-extreme-transfer-looptrap-acyclicity.md` §§2–3; original indecomposable classification in `2026-07-12-2130-claude-looptrap-c2-refuted-hereditary.md` §1; Λ₄ cross-check in claim 44 artifacts

Dependencies: image-closed:43, image-closed:44, pretorsion-partner:50

### 48. LEMMA STL + hereditary shuffle orientation census

Status: Lemma STL proved/agent (codex 2026-07-20); census verified-computationally over GF(2) — exact scope: all 8 labeled A₄ orientations, all 8 labeled D₄ orientations, all 16 labeled A₅ orientations; positive cases by complete frontier-state exhaustion, every negative case with shortest-prefix BFS, all colorings checked, and a full h-word extension

Statement: LEMMA STL (stem-transversal leakage): for an h-feasible prefix w with support P and Q-frontier F(w), a next letter r is a certified non-shuffle step if P meets every q-stem at r, each A∈F(w) is disjoint from some q-stem at r, and some s-stem at r is disjoint from P. Equioriented A₄ has shortest bad prefix M[1,3],M[2,3],M[2,4],M[2,2], with frontier S→SS→SSQ→∅. Exact hereditary census: A₄ passes exactly for alternating orientations; D₄ exactly for source/sink stars; every A₅ orientation fails (12 first at length 4; >><<, ><><, <><>, <<>> first at length 5). Thus source--sink orientation is the rank-four criterion but not a general hereditary criterion

Evidence:
- `2026-07-20-173856-stem-leakage-hereditary-shuffle.md`
- `experiments/image-closed/li_shuffle_orientation_frontier.py`; `data/image-closed/li_shuffle_orientation_frontier.json`; `results/image-closed/li_shuffle_orientation_frontier.md`

Dependencies: image-closed:43

### 49. THEOREM A-OC (oriented type-A cover model)

Status: proved/agent (codex 2026-07-20); field-independent

Statement: For an arbitrarily oriented type-A path and intervals I=[c,d], J=[a,b], define I=>J by nonempty overlap plus the four non-forcing arrow conditions at the left/right boundaries. Then Hom(M_I,M_J) is one-dimensional with image M_(I∩J) iff I=>J, and is zero otherwise. For every interval J and collection C: J∈Gen C iff the admissible overlaps I∩J, I∈C with I=>J, cover every source of J; J∈Cogen C iff the reverse admissible overlaps cover every sink of J; J∈icl(C) iff both. Hence q/s stems are minimal source/sink covers and h-stems are minimal unions of one of each. In the equioriented case this reduces exactly to closure under nonempty interval intersections; a single arrow flip changes only boundary tests at that edge and source/sink status at its endpoints.

Evidence:
- `2026-07-20-181325-oriented-type-a-cover-model.md`

Dependencies: image-closed:43

### 50. Shuffle descent and invariance under AR graph isomorphism

Status: proved/agent (Dynkin boundary computations verified-computationally over GF(2))

Statement: SH descends to quotient algebras in finite type. The three
deletion languages, colorings and shortest obstruction lengths are
determined by the marked valued AR graph. The GF(2) Dynkin tests
therefore hold over every field. In particular all D₅ orientations
fail, with first failure at length eight for the two source–sink
orientations escaping rank-four obstructions.

Evidence:

- [Quotient descent and Dynkin reduction](notes/2026-07-20-181407-quotient-descent-dynkin-shuffle.md)
- [AR graph transfer](notes/2026-12-31-175709-shuffle-classification-for-split-algebras.md)
- [D₅ certificate summary](../../results/image-closed/li_shuffle_d5_frontier.md)

Dependencies: image-closed:48, op-invariance:32

### 51. LEMMA OS + THEOREM RAD2-ACY

Status: proved/agent (subagent `/root/d4_cycle_mechanism` 2026-07-20; audited and synthesized by codex); field-independent within the stated split-basic scope

Statement: LEMMA OS: a q-stem C and s-stem D at Y form an h-stem when Hom(D,Y)=0=Hom(Y,C). In hereditary inward D4, actual maps give orthogonal splices with h-stems {P0,P1,P2,X01,X02} at H and {Ic,H} at X02, hence X02↔H; H↠X02 is simultaneously a component of the irredundant subdirect embedding H→X01⊕X02. Claim 29 formally upgrades to a bijection of every non-simple q/s/h stem under the radical-square-zero separated-quiver dictionary (literal Hom-orthogonality is replaced by orthogonality in the separated shadow). Alternating A5 supplies a second valency-two splice cycle. THEOREM RAD2-ACY: for a finite-dimensional split basic representation-finite algebra A with rad²A=0, Γ_h(A) is acyclic, equivalently L_I(A) is supersolvable, iff every connected separated-quiver component is A_m with m≤4.

Evidence:
- `2026-07-20-181510-rad2-acyclicity-orthogonal-splice.md`

Dependencies: image-closed:27, image-closed:29, image-closed:43, image-closed:47, image-closed:49, pretorsion-partner:50

### 52. THEOREM NAK-alpha (homogeneous Nakayama defect)

Status: proved/agent (subagent `/root/alpha_probe` 2026-07-20; audited and synthesized by codex); field-independent

Statement: For every n,r≥1, both the homogeneous linear Nakayama algebra kA_n/J^r and homogeneous cyclic Nakayama algebra kC_n/J^r satisfy α_Q=α_S=n, α_I=2n−ceil(n/r), and tight-pair defect δ=α_Q+α_S−α_I=ceil(n/r). The proof identifies q-/s-active indecomposables with row/column maxima in the top--socle array and bounds h-independent sets by a corner cover; consecutive hooks attain equality. The cyclic proof covers r>n and does not assume thin modules. Thus the α-defect is unbounded for fixed r and growing n.

Evidence:
- `2026-07-20-181627-nakayama-alpha-defect.md`

Dependencies: image-closed:26, image-closed:46

### 53. THEOREM A-SORT (equioriented type-A Coxeter sorting model)

Status: proved/agent (codex 2026-07-20; exact-source-matched synthesis of Pilaud's plumbing/greedy-facet construction and Armstrong's sorting order; independently audited by subagent `/root/loewy_splice`); field-independent

Statement: Let `A=k(1->...->n)`, `N=n(n+1)/2`, and order intervals `[a,b]` by increasing `b` and then decreasing `a`, labeling `[a,b]` by `s_(a+b-1)`. This gives the reduced word `Q_n=(s_1)(s_3s_2)...(s_(2n-1)...s_n)` in `S_(2n)`, with product `tau_n=(2,4,...,2n,1,3,...,2n-1)`. Put `omega_n=rev(Q_n)`, a reduced word for `tau_n^(-1)=(n+1,1,n+2,2,...,2n,n)`. For `C in L_I(A)`, the complement of `C` is the lexicographically last reduced `Q_n`-subword for a unique Yoshi permutation `w_C <=_B tau_n`, and `sort_(omega_n)(w_C^(-1))=rev(I_n minus C)`. Consequently `C |-> w_C^(-1)` is a rank-complementing lattice anti-isomorphism, equivalently a graded isomorphism `L_I(A)^op ~= Sort_(omega_n)([e,tau_n^(-1)]_B)`. Thus `L_I(A)` is supersolvable meet-distributive, `Gamma_h(A)` is acyclic for every `n`, and `R_I(A;q)=sum_(u<=_B tau_n^(-1)) q^(N-ell(u))`. The Coxeter group is the auxiliary `S_(2n)` (type `A_(2n-1)`), not the Weyl group `S_(n+1)` of the quiver; the Bruhat ideal is the underlying set, not the lattice order.

Evidence:
- `2026-07-20-191627-equioriented-a-coxeter-sorting-and-dynkin-boundary.md` §§1--3,6

Dependencies: image-closed:49, pretorsion-partner:50

### 54. THEOREM D/E-CYCLE (uniform Dynkin single-sorting obstruction)

Status: proved/agent (subagent `/root/loewy3_probe` 2026-07-20; audited and synthesized by codex); field-independent

Statement: Every orientation of the hereditary `D4` corolla has a two-cycle in `Gamma_h`: source/sink orientations use the claim 51 cycle, while for `1->0<-2, 0->3` the highest-root module `H` and the thin arm module `M_1` satisfy `H <-> M_1`, witnessed by h-stems `{H,M_12}` at `M_1` and `{M_13,M_23,M_1,M_123}` at `H`; the remaining mixed class is dual. Every oriented connected `D_n` or `E_n` contains this corolla as a full vertex-deletion quotient, and quotient stems persist by claim 50. Hence `Gamma_h(kQ)` is cyclic and `L_I(kQ)` is not supersolvable for every orientation of every connected Dynkin quiver of type D or E. In particular neither `L_I(kQ)` nor its dual can be an Armstrong sorting lattice. Likewise there is no all-orientation type-A single-sorting theorem: alternating `A5` is already non-supersolvable by claim 51.

Evidence:
- `2026-07-20-191627-equioriented-a-coxeter-sorting-and-dynkin-boundary.md` §§4--5

Dependencies: image-closed:44, image-closed:50, image-closed:51, pretorsion-partner:50

### 55. THEOREM AJ (antimatroid join and unique tight coordinates)

Status: proved/agent (codex 2026-07-20; proof independently audited by subagent `/root/coxeter_li_a`)

Statement: Let `c,d` be finite convex geometries, `h=c∧d` pointwise, and let `F_c,F_d,F_h` be their complement antimatroids. Then `F_h=F_c∨F_d={D∪E:D∈F_c,E∈F_d}`. Every `U∈F_h` has the unique tight decomposition `(D,E)=(κ_c(U),κ_d(U))`, characterized by `front_c(D)∩E=∅=front_d(E)∩D`; union is an order isomorphism from tight pairs under componentwise inclusion to `F_h`. For tight pairs with unions `U,V`, join is `(κ_c(U∪V),κ_d(U∪V))`, while meet is `(κ_c(U∩V),κ_d(U∩V))=(κ_c(D∩D'),κ_d(E∩E'))`, so meets are componentwise side-lattice meets but joins require normalization. Moreover `front_h(U)=front_c(D)∪front_d(E)`; a cover adding `x` updates to `(κ_c(U+x),κ_d(U+x))`, an inactive side stays fixed, and an active side may absorb old cross-elements. The antimatroid hypothesis is essential.

Evidence:
- `2026-07-20-195957-two-sorting-antimatroid-join-and-frontier.md` §§1–2

Dependencies: none

### 56. THEOREM ORT-I (image closure is the join of two sorting antimatroids)

Status: proved/agent (codex 2026-07-20); hereditary Dynkin side identifications proved/literature over algebraically closed fields and finite fields (ORT + Armstrong, exact scopes matched); representation-directed extension proved/agent via independently reproved `op-invariance:14`

Statement: Let `R=r_1...r_N` be a reduced AR word whose quotient-closed and submodule-closed missing sets are respectively the left- and right-sorted supports `F_L(R),F_R(R)`. Then the image-closed missing sets are exactly the antimatroid join `F_I(R)=F_L(R)∨F_R(R)={D∪E:D left-sorted, E right-sorted}`. Equivalently, with `λ_R(A),ρ_R(A)` the largest left-/right-sorted subsets of `A`, a position set is image-feasible iff `A=λ_R(A)∪ρ_R(A)`; its unique tight pair is `(λ_R(A),ρ_R(A))`, and tight pairs with componentwise inclusion model `L_I^op`. Theorem AJ gives reconstruction, normalized lattice operations, and covers. The sorting frontiers are Coxeter-only: `j∈front_L(D)` iff every bridge `r_a R_(D∩(a,j)) r_j` (`a<j`) is reduced, and dually `j∈front_R(E)` iff every `r_j R_(E∩(j,a)) r_a` (`a>j`) is reduced. Hence tightness is the corresponding two-sided nonreduced-bridge blocker condition. Adjacent commuting changes of the AR linear extension transport the entire model after positions are identified by module labels. This applies to every orientation and type of ordinary Dynkin path algebra over an algebraically closed or finite field, and to every basic representation-directed algebra over an algebraically closed field via `op-invariance:14`. For equioriented A, union of the tight pair followed by staircase reversal recovers the auxiliary `S_(2n)` single-sorting model of claim 53; no Coxeter-group homomorphism is asserted.

Evidence:
- `2026-07-20-195957-two-sorting-antimatroid-join-and-frontier.md` §§3–8
- Drew Armstrong, *The sorting order on a Coxeter group*: `references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex` lines 312–455, 576–675
- Oppermann–Reiten–Thomas, *Quotient closed subcategories of quiver representations*: `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex` lines 454–520, 2260–2599, 3341–3403
- representation-directed input: `op-invariance:14`; `threads/op-invariance/representation-directed-graded-op-categorical-proof.tex` lines 1696–1715, 2116–2189, 2240–2270

Dependencies: image-closed:40, image-closed:53, image-closed:55, op-invariance:14

### 57. LEMMA PR + THEOREM A-SS (private requirements and type-A supersolvability)

Status: proved/agent (codex 2026-07-20; independently derived and audited by subagent `/root/a_supersolvable_census`); field-independent; finite boundary additionally verified-computationally by exact cover, GF(2) closure, and trace/reject certificates

Statement: LEMMA PR: if stems at a root are the minimal covers of a finite requirement set `Omega` by candidate supports `B(t)`, then `t` occurs in a stem iff some `p in B(t)` satisfies `Omega minus B(t) subseteq union_{p notin B(u)} B(u)`. For an arbitrarily oriented type-A path and root interval `J`, take `Omega_J=({q} x src J) disjoint_union ({s} x snk J)` and let `B_J(I)` record the sources hit by admissible maps `I->J` and sinks hit by admissible maps `J->I`; this gives the entire field-independent dependency digraph `Gamma_h` without enumerating closed sets or stems. THEOREM A-SS: for every field and every orientation `Q` of `A_n`, `Gamma_h(kQ)` is acyclic, equivalently `L_I(kQ)` is supersolvable, iff `n<=4` or `Q` is equioriented. All A4 orientations are positive; modulo opposition and path reflection, the five minimal bad A5 words are `LLLR, LLRL, LLRR, LRLR, LRRL`, each with an explicit two-cycle. Quotient-stem persistence propagates these obstructions to every non-equioriented `A_n`, `n>=5`. Together with claim 54, a connected ordinary Dynkin path algebra has supersolvable `L_I` exactly in these type-A cases. Thus any non-equioriented connected-Dynkin single-sorting model not already Boolean is forced into the two A4 classes `LLR` and `LRL`, which claim 59 decides.

Evidence:
- `2026-07-20-210150-private-requirements-and-type-a-supersolvability.md`
- `experiments/image-closed/li_type_a_supersolvable_classification.py`
- `data/image-closed/li_type_a_supersolvable_classification.json`
- `results/image-closed/li_type_a_supersolvable_classification.md`
- reusable implementation/tests: `lib/python/subcat/type_a_image_closure.py`, `lib/python/subcat/test_type_a_image_closure.py`

Dependencies: image-closed:49, image-closed:50, image-closed:53, image-closed:54, pretorsion-partner:50

### 58. THEOREM FA (frontier activation and supersolvable joins)

Status: proved/agent (subagent `/root/sorting_join_criterion` 2026-07-20; audited and synthesized by codex)

Statement: For a finite antimatroid `F`, put an activation edge `y->x` when some feasible `U` has `y` legal and `x` illegal, but `x` becomes legal after adjoining `y`. A total order is an Armstrong minimum-augmentation order iff every activation edge points forward; hence `F` is supersolvable iff its activation digraph is acyclic, and the topological orders are exactly all minimum-augmentation orders. Every activation edge is a rooted-circuit dependency edge, although the activation graph can be strictly smaller. For the join `F_h=F_c join F_d` with tight coordinates `(D,E)=(kappa_c(U),kappa_d(U))`, normalize a legal step by `(D_y,E_y)=(kappa_c(U+y),kappa_d(U+y))`; the new activation edges are exactly from `y` to the points newly appearing in `front_c(D_y) union front_d(E_y)`. Equivalently, a candidate order is valid iff `x in kappa_c(U union Tail(x)) union kappa_d(U union Tail(x))` implies `x in front_c(D) union front_d(E)` at every tight state. If both side antimatroids are supersolvable for one common order, their join is supersolvable for that order, even with normalized cross-coordinate absorption. Under ORT-I these are Coxeter-only criteria via `lambda_R,rho_R` and the reduced-bridge frontiers.

Evidence:
- `2026-07-20-220315-frontier-activation-and-supersolvable-joins.md`

Dependencies: image-closed:55, image-closed:56, pretorsion-partner:50

### 59. THEOREM A4-SORT (single-sorting boundary and connected-Dynkin classification)

Status: proved/agent (subagent `/root/a4_sorting_search` 2026-07-20; independently audited by `/root/a4_racg_llr` and codex); field-independent; positive language equality additionally verified-computationally by all 1,024 exact Tits-representation subwords

Statement: For the two non-equioriented `A4` symmetry classes, the alternating word `LRL` has an exact Armstrong sorting model in the infinite rank-eight right-angled Coxeter system with word `x y p q r y s x a b` and noncommuting pairs `xp,xq,xr,xs,yq,yr`, under the position labeling `[1,1],[2,2],[1,2],[1,3],[2,4],[2,3],[3,4],[1,4],[3,3],[4,4]`; it has no model in a finite Coxeter system because its four feasible root-singleton pairs force a Coxeter-diagram vertex of degree at least four. The one-turn word `LLR` has complete circuit clauses `A=>(p or q) and (p or B)`, `B=>(u or q or v)` for `A=[2,2], B=[2,4], p=[1,2], q=[2,3], u=[1,4], v=[3,4]`, and Armstrong recognition plus Coxeter gluing exclude both possible generator-multiplicity patterns, so it is not a sorting antimatroid for any finite or infinite Coxeter system. Abstract lattice isomorphisms are also excluded because an antimatroid is reconstructed from the meet-irreducibles of its feasible-set lattice. Consequently, over every field, `L_I(kQ)^op` for a connected ordinary Dynkin quiver is an Armstrong sorting order in an arbitrary Coxeter system iff `Q` is equioriented type A, or is alternating type `A_n` with `n<=4`; with a finite ambient Coxeter system, only equioriented type A and the Boolean zigzag `A3` remain.

Evidence:
- `2026-07-20-220417-a4-single-sorting-boundary.md`
- `experiments/image-closed/li_a4_single_sorting_boundary.py`
- `data/image-closed/li_a4_single_sorting_boundary.json`
- `results/image-closed/li_a4_single_sorting_boundary.md`
- reusable exact implementation/tests: `lib/python/subcat/coxeter_sorting.py`, `lib/python/subcat/test_coxeter_sorting.py`
- Armstrong recognition and gluing: `references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex` lines 450–455, 576–586

Dependencies: image-closed:13, image-closed:53, image-closed:54, image-closed:57

### 60. THEOREM EN (extremal normalization and compatible normal--conormal classification)

Status: proved/agent (codex 2026-07-20; the compact-basis input is `pretorsion-partner:43`, whose abstract theorem and module translation were independently audited; the new module-theoretic translation was independently audited by subagents `/root/audit_free_classification`, `/root/module_order_dictionary`, and `/root/scope_extension`)

Statement: For every finite-dimensional algebra `A` and finite basic module `M`, let `nu_q(M)` (respectively `nu_s(M)`) be the sum of the indecomposable summands `X` such that `X notin Fac(M/X)` (respectively `X notin Sub(M/X)`), and put `en_I(M)=basic(nu_q(M) direct-sum nu_s(M))`. Then `en_I(M)=direct-sum(sp(icl M) union si(icl M))`, `icl en_I(M)=icl M`, and `en_I` is idempotent on isomorphism classes. Its fixed basic modules are exactly those for which every summand is indispensable on at least one side, equivalently is split projective or split injective in `add M`. They are in bijection with the compact elements of `L_I(A)`; this classifies all image-closed subcategories when `A` is representation-finite.

Equivalently, compact image-closed subcategories are in bijection with admissible pairs `(P,I)` in which `P` is basic normal, `I` is basic conormal, `I in Fac P`, and `P in Sub I`; the inverse is `Z=Fac P intersect Sub I`, with canonical pair `(P,I)=(direct-sum sp Z,direct-sum si Z)`. The key unrestricted equalities are `sp(Z)=sp(Gen Z)` and `si(Z)=si(Cogen Z)`. The order is componentwise one-sided generation: `(P,I)<=(P',I')` iff `P in Fac P'` and `I in Sub I'`; joins are `(nu_q(P direct-sum P'),nu_s(I direct-sum I'))`, while finite-type meets are obtained by intersecting the two image-closed categories and taking its split-projective/injective pair. Moreover `Z` is compact in `L_I` iff `Gen Z` and `Cogen Z` are compact on their respective sides. Compactness is sharp: a homogeneous Kronecker tube is nonzero and image-closed but has no split projectives or split injectives.

Evidence:
- `2026-07-20-224939-extremal-normal-conormal-classification.md`

Dependencies: image-closed:3, image-closed:4, image-closed:11, image-closed:34, pretorsion-partner:16

### 61. THEOREM HC-MUT (half-cancellation mutation and unbounded exchange)

Status: proved/agent (codex 2026-07-20; the formula and approximation interpretation were independently derived/audited by subagents `/root/mutation_formula` and `/root/mutation_approximations`, the examples by `/root/mutation_examples`, and the complete package by `/root/mutation_final_audit`); Iyama's terminology and image-closure preservation are proved/literature in arXiv:math/0311281v1, Proposition 2.3.2(2)

Statement: Let `A` be an artin algebra, `Z` image-closed, `X in sp(Z) union si(Z)`, and `D=Z-X`.  For `Y in ind D`, let `F_D(Y)` be the sum of the images of all radical maps from `D` to `Y`, and let `K_D(Y)` be the intersection of the kernels of all radical maps from `Y` to `D`.  Then `D` is image-closed and

```text
sp(D)=(sp(Z) minus {X}) disjoint-union
      {Y:F_D(Y)!=Y=F_D(Y)+t_X(Y)},
si(D)=(si(Z) minus {X}) disjoint-union
      {Y:0!=K_D(Y), K_D(Y) intersect r_X(Y)=0}.
```

Equivalently, the radical terms may be omitted by Nakayama after replacing `F_D(Y)` by `t_(D-Y)(Y)` and `K_D(Y)` by `r_(D-Y)(Y)`.  Every old extreme except `X` persists.  The inactive-side laws are `Gen D=Gen Z` iff `X notin sp(Z)` and `Cogen D=Cogen Z` iff `X notin si(Z)`.  When `D` is compact, these formulas give its compatible pair by deleting `X` from the relevant coordinate and adjoining the displayed recruits.  Recruits are relative-AR-local: new q-extremes `Y` satisfy `Irr_(add Z)(X,Y)!=0`, and new s-extremes satisfy `Irr_(add Z)(Y,X)!=0`; under functorial finiteness they occur among the summands of the minimal left/right `add D`-approximations of `X`.

The exchange is not one-for-one.  For `1->2<-3->4`, deleting the s-only extreme `M[1,3]` from the recorded six-interval class replaces it by the two conormal summands `M[1,4]` and `M[2,3]`.  More strongly, for the hereditary r-arm star `i->c`, `r>=3`, deleting `I_c` from `mod kQ` replaces it by exactly `X_i=ker(I_c->S_i)`, `1<=i<=r`, on the conormal side.  Both endpoints are compact, since the lower endpoint is `Sub((direct-sum_i S_i) direct-sum (direct-sum_i X_i))`.  Hence compact half cancellations have no uniform exchange-size bound, even for hereditary algebras.

Evidence:
- `2026-07-20-234116-half-cancellation-mutation.md`
- literature locator: `references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex` lines 771--821 (Definition 2.3, Proposition 2.3.2, Theorem 2.3.3); Definition 2.3(2) has a checked missing `not` in its splitting-projective equivalence

Dependencies: image-closed:3, image-closed:4, image-closed:49, image-closed:60

### 62. THEOREM A-MUT (nested type-A recruits and unbounded genuine exchange)

Status: proved/agent (codex 2026-07-21; the nesting argument and dense family were independently derived/audited by subagents `/root/type_a_mutation_proof` and `/root/mutation_formula`); the exact rank boundary through `A9` is separately verified-computationally

Statement: Every irreducible morphism between indecomposables in an image-closed subcategory of an abelian category is monic or epic.  Consequently, for every field and every orientation of `A_n`, every q- or s-recruit exposed by a half cancellation `Z -> Z-X` is support-nested with `X`.  This does not bound their number.  For `m>=2`, orient `A_(2m+1)` by the word `LRRLLRRL...`, put `X=[1,2m+1]`, and at every even turn `2j` take the length-three interval `Y_j=[2j-1,2j+1]`, its two arms, and the bridge simples `[2j+1,2j+1]` between consecutive turns.  The additive family `D` of these modules and `Z=add(D,X)` are image-closed, `X` is both split projective and split injective in `Z`, and

```text
sp(D)={Y_j:j odd} union {the two arms at j:j even},
si(D)={the two arms at j:j odd} union {Y_j:j even},
sp(Z)={X} union {the two arms at j:j even},
si(Z)={X} union {the two arms at j:j odd}.
```

Thus deleting `X` produces exactly the `m=(n-1)/2` intervals `Y_j` as genuinely new uncoloured extremes, alternating between the normal and conormal sides.  In even rank, endpoint quotient embedding preserves the two supported endpoints and their relative sp/si sets, giving at least `floor((n-1)/2)` genuine recruits in every rank `n>=5`; hence genuine exchange is unbounded already for oriented type-A path algebras.  Exhaustive field-independent source/sink-cover enumeration of all 63 labelled orientations through `A6` (13,715,522 closed states and 112,549,745 half cancellations), followed by solver-optimal binary-MILP optimization over every orientation orbit and deleted interval in `A7,A8,A9`, gives the verified-computational maximum sequence `0,0,1,2,2,2,3,3,4`.  Claim 64 proves that the attained value `floor((n-1)/2)` is the exact maximum for every `n>=5`; the `A4` maximum is the exceptional value 2.

Evidence:
- `2026-07-21-004844-type-a-nested-unbounded-half-cancellation.md`
- `experiments/image-closed/type_a_half_cancellation_census.py`
- `experiments/image-closed/type_a_half_cancellation_milp.py`
- `experiments/image-closed/type_a_half_cancellation_dense_family.py`
- `data/image-closed/type_a_half_cancellation_a1_a6.json`
- `data/image-closed/type_a_half_cancellation_milp_a7_a9.json`
- `data/image-closed/type_a_half_cancellation_dense_family_m2_m15.json`
- `results/image-closed/type_a_half_cancellation_profiles.md`

Dependencies: image-closed:49, image-closed:50, image-closed:61

### 63. THEOREM CHC (compact equals functorially finite; finite-deletion stability)

Status: proved/agent (codex 2026-07-21; the approximation criterion was independently derived by subagents `/root/compactness_abstract` and `/root/compactness_module`; the global preservation theorem was independently proved by `/root/compactness_counterexample` and independently audited by `/root/compactness_abstract` and `/root/compactness_audit`; the Kronecker profile was derived by `/root/compactness_kronecker` and included in the final audit); the finite-cover/preprojective-partition inputs are proved/literature in Auslander--Smal\o, *Preprojective modules over artin algebras*, J. Algebra 66 (1980), Definition and Theorems 3.3 and 4.5, pp. 75--76 and 86--87, with exact hypotheses and conclusions visually checked

Statement: Let `A` be an artin algebra.  For every additive summand-closed `C subset mod A`, `Gen C` is compact iff a projective generator `G_A` has a left `add C`-approximation, and `Cogen C` is compact iff an injective cogenerator `J_A` has a right `add C`-approximation.  Consequently,

```text
C image-closed and compact in L_I(A)
iff C image-closed and functorially finite in mod A.
```

More strongly, let compact image-closed `Z` have relative preprojective and preinjective layers `P_i(Z),I_i(Z)`, where `P_0(Z)=sp(Z)` and `I_0(Z)=si(Z)`.  For every finite `F subset ind Z`, put `D_F=add(ind Z minus F)`.  Choose `m,n` with `F intersect P_m(Z)=empty=F intersect I_n(Z)` beyond every finite layer met by `F`, and set

```text
A_F=(union_(i<m)(P_i(Z) minus F)) union P_m(Z),
B_F=(union_(i<n)(I_i(Z) minus F)) union I_n(Z).
```

Then `A_F` is a finite cover and `B_F` a finite cocover of `D_F`.  Hence every finite deletion from compact `Z` which remains image-closed is compact, with `Gen D_F=Fac A_F`, `Cogen D_F=Sub B_F`, and `D_F=Fac A_F intersect Sub B_F`.  In particular, Claim 61 implies that **every compact half cancellation has a compact lower endpoint**, and compactness persists along every finite legal half-cancellation sequence.

For a single deletion `D=Z-X`, one may take `A_X=P_0` if `X notin P_0`, and `A_X=(P_0 minus {X}) union P_1` otherwise; dually take `B_X=I_0` or `(I_0 minus {X}) union I_1`.  Its canonical pair is

```text
direct-sum sp(D)=nu_q(direct-sum A_X),
direct-sum si(D)=nu_s(direct-sum B_X).
```

Thus every active q-recruit lies in the finite layer `P_1(Z)`, and every active s-recruit lies in `I_1(Z)`.  If `X` is doubly extreme, the sharper canonical approximations give `Gen D=Fac((P/X) direct-sum X/r_D(X))` and `Cogen D=Sub((I/X) direct-sum t_D(X))`.

For the algebraically closed Kronecker algebra, every infinite compact middle is the strip

```text
Z(a,b;epsilon,eta)
=add(R_all,P[>=a],I[>=b],epsilon P_0,eta I_0).
```

Deleting `P_a` or `I_b` increments its boundary and recruits exactly `P_(a+1)` or `I_(b+1)`; deleting Boolean `P_0` or `I_0` only toggles that coordinate.  Abstract finitary anti-exchange alone cannot prove the general theorem: the downset geometry on `0<1<...<infinity` has compact top and a noncompact unique lower cover with no extremes.

Evidence:
- `2026-07-21-015004-compact-half-cancellation-preservation.md`
- literature OCR/scan locator: `references/derived/text/auslander-smalo-preprojective-modules-over-artin-algebras.txt` lines 1990--2122, 2292--2318, 3619--3634

Dependencies: image-closed:60, image-closed:61, pretorsion-partner:16, pretorsion-partner:34

### 64. THEOREM A-EX (exact type-A half-cancellation exchange bound)

Status: proved/agent (codex 2026-07-21; the one-sided endpoint theorem was derived by subagent `/root/type_a_bound_combinatorial` and independently audited by `/root/type_a_bound_layers` and `/root/type_a_one_sided_audit`; the doubly-extreme span theorem was derived by `/root/type_a_bound_layers` and independently audited by codex, `/root/type_a_bound_combinatorial`, and `/root/type_a_double_audit`; the equality boundary was independently checked by the exact `A4` census)

Statement: Let `Q` be any orientation of `A_n`, let `Z subset mod kQ` be image-closed, let `X in sp(Z) union si(Z)`, put `D=Z-X`, and define the genuinely new uncoloured recruit set

```text
G_X(Z)=(sp(D) union si(D))-((sp(Z) union si(Z)) minus {X}).
```

If `X` is q-only, every member of `G_X(Z)` is a q-recruit whose interval support shares exactly one endpoint with `supp X`, and at most one recruit shares each endpoint; hence `|G_X(Z)|<=2`.  The dual statement holds for s-only deletion.

If `X` is both split projective and split injective, every genuine q-recruit is a proper quotient subinterval of `X`, every genuine s-recruit is a proper submodule subinterval, same-colour supports are separated by at least one vertex, and opposite-colour supports do not contain one another.  Ordering their supports `J_i=[l_i,r_i]` gives simultaneous strict endpoint order and `l_(i+2)>=r_i+2`.  Every internal recruit has length at least three; accounting for the forced exterior vertex at each short endpoint gives `n>=2|G_X(Z)|`.  Equality is possible only for the equioriented `A4` configuration (or its dual) with two adjacent singleton recruits.  Therefore, for every field and every orientation,

```text
|G_X(Z)|<=floor((n-1)/2)                         for n>=5.
```

Claim 62 attains this bound in every rank `n>=5`.  Consequently

```text
max_(orientation Q, half cancellation Z->Z-X) |G_X(Z)|
=floor((n-1)/2)                                  for n>=5.
```

The earlier exhaustive/MILP maxima through `A9` are independent checks, not dependencies of the proof.

Evidence:
- `2026-07-21-030059-exact-type-a-half-cancellation-bound.md`
- independent computational checks already recorded under image-closed:62

Dependencies: image-closed:3, image-closed:49, image-closed:61, image-closed:62

### 65. THEOREM A-COL (coloured type-A rank rigidity and maximal words)

Status: proved/agent (codex 2026-07-21; the coloured span identity and equality exclusion were derived by subagent `/root/type_a_equality_templates` and independently audited by codex and `/root/type_a_colour_bound_audit`; the all-rank internal-repeat obstruction and terminal construction were independently audited by `/root/type_a_equality_realization`, `/root/type_a_terminal_repeat_audit`, and `/root/type_a_coloured_integrated_audit`)

Statement: In the setting of claim 64, put `m=|G_X(Z)|`.  If `X` is doubly extreme, order the genuine recruit supports by their simultaneous strict endpoint order and let `c_1...c_m in {q,s}^m` be their normal/conormal colour word.  If `X` is one-sided, all genuine recruits have the active-side colour.  In either case put `E=#{i:c_i=c_(i+1)}` (and `E=0` for `m<=1`).  Then, over every field and for every orientation,

```text
n>=2m+E                                      for n>=5,
n>=2m+E+1                                    for n>=6.
```

For a doubly extreme deletion, write `J_i=[l_i,r_i]`, `L_i=|J_i|`, `x_i=l_(i+1)-l_i`, `delta=1_(L_1<=2)+1_(L_m<=2)`,

```text
b=x_1-1,
g_i=x_i+x_(i+1)-L_i-1,
h=x_(m-1)+L_m-L_(m-1)-1,
p_1=phi(L_1), p_m=phi(L_m), p_i=L_i-3 internally,
phi(t)=t+2*1_(t<=2)-3.
```

With `H=r_m-l_1+1`, all defects are nonnegative and satisfy the exact identity

```text
b+h+sum g_i+sum p_i=2(H+delta-2m).
```

Each equal-colour transition contributes two disjoint defect units, giving `H+delta>=2m+E`; for `m>=3,E>0`, equality forces a local quotient/submodule cut contradiction, so one more unit is necessary.  The remaining cases use claim 64's one-sided bound and its exclusion of `n=2m` outside `A4`.  Rank five is sharp: for `RRLL`,

```text
Z=add{[1,2],[2,2],[2,4],[4,4],[4,5]}, X=[2,4]
```

has the two genuine q-recruits `[2,2],[4,4]`.

The q/s words of maximum exchanges are completely classified in ranks at least seven.  If `m=floor((n-1)/2)`, then for odd `n>=7` the word is one of the two strictly alternating words.  For even `n>=8`, it is one of those two words or one of the four words with a unique repetition at position `1` or `m-1`; all six occur.  An internal repetition would exhaust the four-unit even-rank defect budget, forcing a local length pattern `(3,3,3,3)` with start increments `(2,4,2)`, while the zero-defect tail has increments alternating in `{1,3}`, a contradiction.

For terminal sufficiency, on `A_(2m+2)` orient `e_j=R` for `j=1,2 mod 4` and `L` for `j=0,3 mod 4`, put `X=[2,2m+2]`, `J_1=[2,2]`, `J_i=[2i,2i+2]`, and

```text
D_L={[2,2],[1,2]},
D_R={J_i,[2i,2i+1],[2i+1,2i+2]:2<=i<=m}
    union {[2i,2i]:3<=i<=m}.
```

Then `D=add(D_L union D_R)` and `Z=add(D,X)` are image-closed, `X` is doubly extreme, and the genuine word is `qqsqs...`; duality and reflection give the other three terminal words.  The exact census through `A6`, the solver-optimal rows through `A10`, and direct checks of this family for `3<=m<=15` are independent regression checks, not proof dependencies.

Evidence:
- `2026-07-21-043445-coloured-type-a-exchange-rigidity.md`
- `experiments/image-closed/type_a_half_cancellation_terminal_words.py`
- `data/image-closed/type_a_half_cancellation_terminal_words_m3_m15.json`
- exact data already recorded under image-closed:62

Dependencies: image-closed:49, image-closed:61, image-closed:62, image-closed:64

### 66. Palindromy for loopless Artin algebras

Status: proved/agent (Codex 2026-12-31)

Statement: For a representation-finite Artin algebra the coefficient
a_1 of R_I counts bricks. If no simple has a self-extension then
a_1 ≥ a_(n−1) for n indecomposable classes, with equality precisely
for Boolean L_I, equivalently precisely for palindromic R_I. In
particular this decides palindromy for every representation-finite
hereditary algebra.

Evidence:
- [The extreme rank gap](notes/2026-12-31-190629-loopless-palindromy-and-sperner-products.md)

Dependencies: image-closed:30

### 67. The chain test for S-I

Status: proved/agent (Codex 2026-12-31)

Statement: For a representation-finite Artin algebra A with n
indecomposable classes, L_I(A) is strongly Sperner with unimodal
profile iff L_I(A) × C_m is Sperner for 1 ≤ m ≤ n+1, where C_m has
m elements. In particular universal S-I implies universal U and is
equivalent to universal strong Sperner when products are allowed.

Evidence:
- [Products with a local factor](notes/2026-12-31-190629-loopless-palindromy-and-sperner-products.md)

Dependencies: none

### 68. Nested chains for all loop traps

Status: proved/agent (Codex 2026-12-31)

Statement: Over any field and for all r ≥ 2 the loop trap Λ_r of
Claim 47 has a partition of its image lattice into saturated chains
with nested rank intervals. In particular L_I(Λ_r) is strongly
Sperner with unimodal profile, and a_i < a_(2r+1−i) for every
1 ≤ i ≤ r.

Evidence:
- [Nested chains](notes/2026-12-31-191339-nested-chains-for-loop-traps.md)

Dependencies: image-closed:47
