# An atlas of features forced on an algebra with a simple of infinite grade

Date: 2026-12-08T19:22:54+09:00
Agent: Claude Fable 5.2 subagent (forced complexity) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: a counterexample gives a simple of infinite grade over its endomorphism algebra (136, 296), the corner picture at a quadratic point (384), infinite left finitistic dimension (75, 136, 199, 359), growth of syzygies of rigid modules (271; finite-stage-auslander-gorenstein-proof:5), the global equivalence of ARC and GNC (homological-implications:4). Added here and recorded as claim 434: the converse for every simple, and the statements on Gorenstein dimension, periodicity, syzygy summands, delooping level and the injective resolution. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Conventions. k a field, algebras finite-dimensional, modules finite-dimensional **right** modules unless
"left" is written. `(-)* = Hom_B(-,B)`. `findim_r(R)` / `findim_l(R)` = sup of the finite projective
dimensions of right / left R-modules (`findim_l(R) = findim_r(Rᵒᵖ)`). LL = Loewy length.
"Infinite grade": `Extⁱ_B(S,B)=0` for all i ≥ 0. Throughout **B** has a simple right module S of infinite
grade, `e_S` is a primitive idempotent with `top(e_S B)=S`, `e = 1−e_S`, and `P_• → S` is the minimal
projective resolution. **(A,M)** is an ARC counterexample: M nonprojective, `Ext^{>0}_A(M,M⊕A)=0`.

Literature labels: citations are **from memory, not source-checked**, except five that a quick web
search confirmed in substance (marked ✓web; theorem numbers and page numbers still unchecked):
Igusa–Todorov (rad³=0 and rep.dim ≤ 3 ⟹ findim < ∞), Pan–Xi 2009 (derived invariance of finiteness of
findim), Gélinas (Findim(Λᵒᵖ) ≤ dell Λ) with Kershaw–Rickard arXiv:2305.09109 (an algebra of infinite
delooping level), Erdmann–Holloway–Snashall–Solberg–Taillefer ((Fg) ⟹ Gorenstein), Müller
(dom.dim End(V) = inf{i ≥ 1 : Extⁱ(V,V) ≠ 0} + 1 for a generator-cogenerator V). Wang's rad^{2n+1}
theorem was searched and **not** confirmed. Every "proved" item has its proof in this file.

## 0. Overlap with the repository (5-minute grep)

Already recorded:
- ARC pair (A,M) ⟹ simple of infinite grade over `End_A(A⊕M)`:
  `notes/2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md`.
- Infinite grade ⟹ left modules of every finite projective dimension (dualized resolution):
  `notes/2026-12-08-093821-one-integral-algebra-with-modules-of-every-finite-projective-dimension.md`.
- "Least detection constant = opposite little finitistic dimension", Kasch algebras have grade 0,
  triangular gluings of r Kasch blocks have constant r−1:
  `notes/2026-12-08-060936-regular-grade-bounds-for-directed-gluings-of-kasch-algebras.md`.
- For an ARC witness over a finite field, `dim (rad A)² Ωⁱ M → ∞`; Zhang–Zhou for Igusa–Todorov algebras:
  `notes/2026-12-08-004219-second-radical-layers-of-syzygies-of-an-arc-witness.md`.

Not found recorded (new here, as far as the grep shows): the atlas as a whole; the converse
"infinite-grade simple ⟹ ARC pair on the corner eBe" as an exact per-algebra equivalence (Theorem A);
infinite Gorenstein dimension, no eventual periodicity and syzygy-infiniteness **on the S side**
(Props. C, D); infinite delooping level of S (Prop. E); the injective resolution of B_B and the link to
Gorenstein symmetry (Prop. H); derived-invariance remark; the Cartan remark (F).

## 1. The chain of conjectures, per algebra, with sides

For one algebra R (all statements for right modules; swap sides for Rᵒᵖ):

    findim_l(R) < ∞   ⟹   SNC_r(R): every nonzero right module X has Extⁿ_R(X,R) ≠ 0 for some n ≥ 0
                      ⟹   GNC_r(R): every simple right module S has Extⁿ_R(S,R) ≠ 0 for some n ≥ 0
                                     (⟺ every indecomposable injective occurs in the minimal injective
                                        resolution of R_R, because Extⁿ(S,R) = Hom(S,Iⁿ) for a minimal one)
    GNC_r(End_A(A⊕M)) for all self-orthogonal generators   ⟹   ARC for (A,M).

**Lemma 1 (proved; recorded).** If X ≠ 0 and `Extⁱ_B(X,B)=0` for 0 ≤ i < n (n ≥ 1), then the left module
`N_n := coker(P*_{n−1} → P*_n) = Tr Ω^{n−1}X` has `pd N_n = n` exactly. Hence grade X ≤ findim_l(B).
*Proof.* The hypothesis says `0 → P*_0 → P*_1 → ⋯ → P*_n` is exact. Duals of radical maps between
projectives are radical, so this is a minimal projective resolution of N_n with nonzero last term `P*_0`. ∎
For X = S of infinite grade: `pd N_n = n` for every n, `Extⁿ(N_n,B)=S`, `Extⁱ(N_n,B)=0` for 0<i<n,
`Hom(N_n,B)=Ω^{n+1}S`. So **findim_l(B) = findim_r(Bᵒᵖ) = ∞** (little, hence also big). The side is the
one opposite to S. Nothing is claimed about findim_r(B).

**Theorem A (per-algebra form of Auslander–Reiten 1975; proved here; one direction recorded).**
Let B be any algebra, e an idempotent, `A' = eBe`, `V = Be` (a B–A'-bimodule; as a right A'-module
`V = A' ⊕ (1−e)Be`). The following are equivalent:
 (a) every simple right B-module Z with Ze = 0 has infinite grade;
 (b) the canonical map `B → RHom_{A'}(V,V)` is an isomorphism, i.e. `B = End_{A'}(V)` and
     `Ext^{>0}_{A'}(V,V)=0`.
Assume `e_SB` occurs once as a summand of B (e.g. B basic; the statement is Morita invariant) and
`e = 1−e_S`. Then S is the only simple with Se = 0, so (a) says exactly "S has infinite grade", and in that case
`M := e_S B e` is an **indecomposable nonprojective** A'-module with `Ext^{>0}_{A'}(M, M⊕A')=0`,
`End_{A'}(M) = e_S B e_S`, `B = End_{A'}(A'⊕M)`.
*Proof.* `j* : Y ↦ Ye` is exact with right adjoint `j_* = RHom_{A'}(V,−)`, and `j*j_* = id`. So every Y has
a triangle `ΓY → Y → j_*j*Y` with `j*ΓY = 0`, and `RHom_B(Z,Y) = RHom_B(Z,ΓY)` when `j*Z = 0`.
(b)⟹(a): ΓB = 0. (a)⟹(b): if ΓB ≠ 0, it is bounded below with finite-dimensional cohomology killed by e;
a simple submodule Z of its lowest cohomology `Hⁱ` gives `Extⁱ_B(Z,B) ⊇ Hom(Z,Hⁱ) ≠ 0`.
Last part: `End_{A'}(M)=e_SBe_S` is local, so M is indecomposable; M ≠ 0 since otherwise
`B = End(A') = eBe`. If M ≅ fA' for a primitive idempotent f of A', the idempotents e_S and f of
`B = End(V)` are equivalent, so `S ≅ top(fB)`, but `top(fB)e ≠ 0 = Se`. ∎

Consequences (proved):
- **Infinite grade is the same thing as an ARC pair with one simple fewer.** B has ≥ 2 simples, and the
  corner `eBe` already carries an ARC counterexample. "Minimal number of simples for infinite grade"
  = 1 + "minimal number for ARC".
- Conversely for an ARC pair (A,M) with M basic without projective summands, `C = End_A(A⊕M)`,
  `e = id_A`: the infinite-grade simples of C are **all** simples of `C/CeC = \underline{End}_A(M)`;
  `findim_l(C) = ∞`. The algebra A itself is not constrained by the findim atlas: A can be symmetric
  (recorded item 4), where findim = 0 on both sides. All findim-type rows below constrain C (or B), not A.

**Classical Nakayama conjecture (Müller 1968, ✓web).** For a generator-cogenerator V,
`dom.dim End_A(V) ≥ n+2 ⟺ Extⁱ_A(V,V)=0 for 1 ≤ i ≤ n`. An infinite-grade S only says `I(S)` never occurs
in the minimal injective resolution `I^•` of `B_B`; dominant dimension ∞ says every `Iʲ` is projective.
These are different: `dom.dim B ≥ 2` needs `V = Be` to be a cogenerator over eBe (see Prop. H(ii) for
the exact formula `dom.dim B = sup{n : J⁰,…,J^{n−1} ∈ add V}`, J^• the minimal injective resolution of V). So the recorded B
violates GNC (and SNC, FDC on the left), **not necessarily NC**. NC is violated when the corner is
selfinjective: for the symmetric witness (A_sym, M), `End(A_sym⊕M)` has dominant dimension ∞ and is not
selfinjective (it is not Kasch). (Recorded in the Tachikawa notes, not rechecked.)

## 2. Atlas of forced features

"Side" column: which module category the hypothesis must fail on. "sym" = the condition is left-right
symmetric, so it fails for B and Bᵒᵖ. All implications "condition ⟹ findim < ∞" are from the
literature (from memory); the forced feature then follows from Lemma 1.

| # | Sufficient condition (literature, from memory) | Chain | Forced feature of B | Side | Seen in the recorded example |
|---|---|---|---|---|---|
| 1 | local, or right Kasch, or selfinjective, or commutative | every simple embeds in B_B ⟹ grade 0 (proved, trivial) | `soc(B_B)e_S = 0`; ≥ 2 simples; B noncommutative, not QF | right | `B = End(module ⊕ regular)`, S = vertex of the module |
| 2 | triangular gluing of Kasch (e.g. local) blocks | recorded note 060936; Fossum–Griffith–Reiten bound | no ordering of the vertices makes B triangular with right Kasch diagonal blocks; `e_SBe ≠ 0` (Thm A) | right | End-algebra of a non-directed generator |
| 3 | rad³ = 0 (Green–Zimmermann-Huisgen 1991; Igusa–Todorov 2005 ✓web) | findim < ∞ | **LL(B) ≥ 4** | sym | not evaluated in the recorded summary |
| 4 | rad^{2n+1} = 0 and B/radⁿ rep-finite (Wang 1994; **uncertain**, not confirmed) | findim < ∞ | if LL(B) ≤ 2n+1 then B/radⁿ is rep-infinite; e.g. LL ≤ 5 ⟹ B/rad² rep-infinite | sym | — |
| 5 | monomial (Green–Kirkman–Kulkarni 1991; second syzygies are sums of pB) | findim < ∞ | **B is not monomial**; some minimal relation is a genuine linear combination | sym | q-commutation `yx = qxy` / character law `H(zt)=H(z)H(t)` are binomial, non-monomial relations |
| 6 | rep.dim ≤ 3 (Igusa–Todorov 2005 ✓web) | findim < ∞ | **rep.dim B ≥ 4** (rep.dim is symmetric) | sym | — |
| 7 | special biserial (rep.dim ≤ 3, Erdmann–Holm–Iyama–Schröer 2004); gentle (Gorenstein, Geiß–Reiten 2005) | findim < ∞ | not special biserial, not gentle | sym | — |
| 8 | n-syzygy-finite for some n | findim < ∞ | `Ωⁿ(mod)` rep-infinite for every n: left side by Lemma 1, **right side by Prop. D** | both | successor functor without periodic points; infinitely many orthogonal marks |
| 9 | n-Igusa–Todorov algebra (Wei 2009) | findim < ∞ | Bᵒᵖ is not n-IT for any n | left | — |
| 10 | `P^{<∞}` contravariantly finite (Auslander–Reiten 1991) | findim = max pd of approximations of simples | `P^{<∞}(mod Bᵒᵖ)` is not contravariantly finite: some simple left module has no right approximation; the N_n are the witnesses | left | N_n of note 093821 |
| 11 | Gorenstein; `id(_BB) < ∞` | findim_l ≤ id(_BB) (proved: pd N = d ⟹ Ext^d(N,B) ≠ 0) | **id(_BB) = ∞**, i.e. `pd (DB)_B = ∞`; B not Gorenstein; G-dim S = ∞ (Prop. C) | left regular module | — |
| 12 | (Fg) (Erdmann–Holloway–Snashall–Solberg–Taillefer 2004: (Fg) ⟹ Gorenstein, ✓web) | row 11 | `Ext*(B/rad,B/rad)` is not a finitely generated module over a noetherian image of HH*(B) | sym | notable: `Ext*(S,S)=k[t]` **is** noetherian; the failure must sit at the other simples or in mixed Ext |
| 13 | finite representation type | row 8 | B rep-infinite; also eBe rep-infinite (§4) | sym | — |
| 14 | gl.dim < ∞; quasi-hereditary; standardly stratified (Ágoston–Happel–Lukács–Unger 2000) | findim < ∞ | none of these, on the left | left | — |
| 15 | recollement of `Dᵇ(mod)` with both ends of finite findim (Happel 1993; Chen–Xi 2017 with hypotheses) | findim < ∞ | Bᵒᵖ is not glued by such recollements from good pieces | left | the idempotent ideal `I = BeB` is **not** stratifying: `ker(I⊗_B I → I) = Tor₂^B(S,S) = k·h` is the kernel of A → B (not forced, see §3) |
| 16 | derived equivalence (Pan–Xi 2009: finiteness of findim is derived invariant, ✓web) | rows 3–15 | **B is not derived equivalent to any algebra in rows 3–15** (e.g. to no monomial or rad³=0 algebra) | sym | — |
| 17 | finite delooping level (Gélinas: Findim(Λᵒᵖ) ≤ dell Λ, ✓web) | findim < ∞ | **dell(S) = ∞** (Prop. E, proved directly) | right | compare Kershaw–Rickard arXiv:2305.09109 (infinite delooping level is known to occur) |
| 18 | τ-tilting finite | **no implication known to me** to FDC or ARC | nothing forced; unknown | — | — |
| 19 | Cartan determinant | no known implication to FDC; only Remark F (conditional) | `id(B_B)=∞` or `det C_B = 0` | right | — |
| 20 | `id(B_B) < ∞` (right regular module) | Prop. H (proved) | `id(B_B) = ∞`, unless eBe is a Gorenstein-symmetry counterexample | right | — |

ARC-side rows (constrain A itself; M on the right):

| # | Condition on A (literature, from memory) | Forced feature of (A,M) | Proof here |
|---|---|---|---|
| a | rep-finite, syzygy-finite, torsionless-finite (Auslander–Reiten 1975) | `Ωⁿ(mod A)` rep-infinite for all n; the ΩⁿM are pairwise non-isomorphic | Prop. G |
| b | (Fg) (EHSST: trivial variety ⟺ finite pd) | A fails (Fg) | from memory |
| c | selfinjective of finite type; CM-finite Gorenstein | not these | Prop. G |
| d | selfinjective with rad³ = 0 (Hoshino 1984); local rad³=0 (repository note 2026-12-06-183023) | LL(A) ≥ 4 in these classes | literature / repository |
| e | Igusa–Todorov algebras (Zhang–Zhou, as cited in note 004219) | A is not IT | not source-checked |
| f | commutative complete intersection (Auslander–Ding–Solberg) | not such | from memory |
| g | Gorenstein, local, symmetric | **not excluded**: the recorded symmetric witness is symmetric | — |

## 3. Quantitative lemmas for an infinite-grade simple S (all proved here unless marked)

**Prop. B (first layers).** (i) `soc(B_B)e_S = 0`. (ii) pd S = ∞. (iii) `Ext¹_B(S,T) ≠ 0` for some simple
T ≇ S, i.e. `P_1 ∉ add(e_SB)`. (iv) `e_SBe ≠ 0`.
*Proof.* (i) `Hom(S,B) = soc(B_B)e_S`. (ii) pd S = d < ∞ gives `Ext^d(S,B) ≠ 0`. (iii) If
`P_1 ∈ add(e_SB)`, apply `e_S·` to the injective radical map `P*_0 → P*_1`: an injective map
`L → L^a` of free left modules over the local algebra `L = e_SBe_S` given by a matrix over rad L; it kills
`soc(L_L)`. Contradiction. (iv) Theorem A. ∎

**Prop. C (infinite Gorenstein dimension).** If X ≠ 0 and `RHom_B(X,B)=0`, then no syzygy ΩⁿX (n ≥ 0) is
Gorenstein projective.
*Proof.* Let ΩⁿX be Gorenstein projective, with complete resolution T agreeing with `P_•` in degrees ≥ n.
Then T* is exact and totally acyclic. For m ≥ n+1, `N_m = coker(P*_{m−1} → P*_m)` is a cocycle of T*, so
`Ext^{>0}(N_m,B)=0`. But `Ext^m(N_m,B) = X ≠ 0` (Lemma 1). ∎
(Also from Auslander–Bridger: finite G-dimension g gives `Ext^g(X,B) ≠ 0`.)

**Cor. C′ (no eventual periodicity).** The minimal resolution of S is never eventually periodic.
*Proof.* If `Y = ΩⁿS ≅ Ω^{n+p}S`, splice `0 → Y → P_{n+p−1} → ⋯ → P_n → Y → 0` into a doubly infinite
exact complex. Its dual is exact because `Ext^{>0}(Y,B)=0`. So Y is Gorenstein projective; Prop. C. ∎

**Cor. C″ (unbounded Betti numbers over finite fields).** If k is finite, or B and S are defined over a
finite subfield, then `dim ΩⁿS → ∞` and the total Betti numbers `β_n = #summands of P_n → ∞`; so the
complexity of S is ≥ 2.
*Proof.* By C′ the ΩⁿS are pairwise non-isomorphic; a finite field has finitely many modules of each
dimension; `β_n ≥ dim ΩⁿS / max dim e_iB`. Betti numbers do not change under field extension. ∎
The recorded B is defined over every prime field (integral form, note 093821), so in characteristic p its
S has unbounded Betti numbers although `Ext*(S,S)=k[t]` has S-Betti numbers 1,0,1,0,…: **the growth is
entirely at the other vertices.** In characteristic 0 this argument gives nothing (semicontinuity goes
the wrong way): open.

**Prop. D (syzygy-infinite on the S side).** For every m, the modules ΩⁿS (n ≥ m) have infinitely many
pairwise non-isomorphic indecomposable summands. So `Ωᵐ(mod B)` is rep-infinite for every m.
*Proof.* Let 𝒢 be the set of nonprojective indecomposable summands of ΩⁿS, n ≥ m, and suppose it is
finite. Each X ∈ 𝒢 has `Ext^{>0}(X,B)=0`, so pd X = ∞. On modules with `Ext¹(−,B)=0` the functor Ω is fully
faithful on stable categories and ΩX has no projective summand (a projective summand Q of ΩX would
split off P(X) because `Ext¹(X,Q)=0`, but ΩX ⊂ rad P(X)). So Ω maps 𝒢 injectively to 𝒢, hence
bijectively, and every X ∈ 𝒢 is Ω-periodic, hence Gorenstein projective (proof of C′). Then ΩᵐS is
Gorenstein projective, against Prop. C. ∎

**Prop. E (infinite delooping level; n-torsionfree but not (n+1)-st syzygy).** For every n, ΩⁿS is
n-torsionfree in the Auslander–Bridger sense, but is not a direct summand of `Ω^{n+1}N ⊕ projective` for
any module N.
*Proof.* `Tr ΩⁿS = N_{n+1}` and `Extⁱ(N_{n+1},B)=0` for 0<i ≤ n: n-torsionfree. For the left module N_m,
`Tor_m^B(T,N_m) = T ⊗_B P*_0 = Te_S` for a simple T (minimality), so `Tor_m^B(S,N_m) ≠ 0` for all m ≥ 1.
If ΩⁿS were a stable summand of `Ω^{n+1}N`, then for m > n,
`Tor_m(S,N_m) = Tor_{m−n}(ΩⁿS,N_m) ⊂ Tor_{m−n}(Ω^{n+1}N,N_m) = Tor_{m+1}(N,N_m) = 0`. ∎

**Prop. H (the injective resolution of B_B; proved).** Let `A' = eBe`, `V = Be = A'⊕M` as in Theorem A,
and let `J^•` be the minimal injective resolution of `V_{A'}`. Then `Hom_{A'}(V,J^•)` is the minimal
injective resolution of `B_B`. Hence
 (i) `id(B_B) = id(V_{A'}) = max(id A'_{A'}, id M_{A'})`;
 (ii) `dom.dim B = sup{n : J⁰,…,J^{n−1} ∈ add V}` (consistent with Müller: if V is a cogenerator, all J^j lie in add V; it shows directly
      why I(S) never occurs);
 (iii) if `id(B_B) < ∞`, then `id(A'_{A'}) < ∞`, `gl.dim A' = ∞`, `id M < ∞`, and A' is **not** Gorenstein:
      `id(_{A'}A') = ∞`. So **id(B_B) = ∞ unless the corner eBe violates the Gorenstein symmetry
      conjecture.**
*Proof.* `Hom_{A'}(V,D(A'f)) = D(V⊗_{A'}A'f) = D(Bf)` is injective over B. The complex `Hom(V,J^•)` has
cohomology `Extⁱ_{A'}(V,V)`, i.e. B in degree 0. `Hom_{A'}(V,−)` is fully faithful on modules (V is a
generator), so it sends radical maps between injectives to radical maps; a resolution by injectives with
radical differentials is minimal. (i) follows. (ii): `Hom(V,J)` is projective iff `J ∈ add V`.
(iii): pd M = ∞ because `Ext^{>0}(M,A')=0` and M is not projective. If A' were Gorenstein, M would be
Gorenstein projective of finite injective, hence finite projective, dimension, hence projective. ∎

**Remark F (Cartan, conditional).** If `id(B_B) < ∞`, the classes `[e_iB]` (rows of the Cartan matrix)
lie in the span of the classes `[D(Be_j)]`, j ≠ S (n−1 columns), so `det C_B = 0`. Whether `id(B_B) < ∞`
can happen with an infinite-grade simple is **open here**: by row 11 it would make B, and by Prop. H(iii)
also the corner eBe, a counterexample to the Gorenstein symmetry conjecture.

Not forced (no lemma; honest negatives):
- `Ext¹(S,S) = 0` is **not** forced. It holds in the recorded example because `Ext*(S,S)=k[t]`, |t|=2;
  for one-dimensional S it is equivalent to `I = I²`, i.e. `I = BeB` (then Theorem A's ideal is the
  augmentation ideal).
- Non-stratifying BeB is not forced: an infinite-grade simple Δ has `RHom(S,S)=k`, which for
  `B/BeB = k` is exactly the stratifying case (by the Tor formula of note 093821).
- Bounded Betti numbers over infinite fields are not excluded by anything proved here.
- No serious lower bound on dim B is proved. Only: ≥ 2 simples, LL ≥ 4, non-monomial, rep.dim ≥ 4.
- Infinite dominant dimension is not forced (§1).

## 4. The ARC side (A,M)

**Prop. G (proved; classical).** Let `Ext^{>0}_A(M,M⊕A)=0`, M nonprojective, `X_n = ΩⁿM`. Then
 (i) `Extⁱ(M,X_n) ≅ \underline{Hom}(M,X_{n−i})` for 0<i<n, `Extⁿ(M,X_n) ≅ \underline{End}(M) ≠ 0`,
     `Extⁱ(M,X_n)=0` for i>n;
 (ii) `\underline{Hom}(ΩᵖM,M) ≅ Extᵖ(M,M) = 0` for p ≥ 1, and `\underline{End}(X_n) ≅ \underline{End}(M)`;
 (iii) `X_n ∉ add(A⊕X_0⊕⋯⊕X_{n−1})`; the resolution of M is not eventually periodic; for every n,
     `Ωⁿ(mod A)` is rep-infinite;
 (iv) over a finite field `dim X_n → ∞`, Betti numbers → ∞, complexity ≥ 2 (recorded in note 004219 in a
     stronger form).
*Proof.* (i) dimension shifting along `0 → X_j → P → X_{j−1} → 0` using `Ext^{>0}(M,A)=0`. (ii) same, plus
full faithfulness of Ω. (iii) `Extⁿ(M,−)` vanishes on `A⊕X_0⊕⋯⊕X_{n−1}` and not on X_n; if
`X_{a+p} ≅ X_a` then `0 ≠ \underline{End}(X_a) ≅ \underline{Hom}(X_{a+p},X_a) ≅ \underline{Hom}(ΩᵖM,M) = 0`.
(iv) as in C″. ∎

Infinite complexity is **not** forced by any theorem I know; over infinite fields even bounded Betti
numbers are not excluded (the quantum-plane modules `H_q/(x+ay)` have constant Betti number 1 and
`Extⁱ = 0` for i ≥ 2 when −q is not a root of unity; they fail only at `Ext¹ ≠ 0`. Direct check:
`Ω(H_q/(x+ay)) ≅ H_q/(x−qay)`, and `\underline{Hom}(M_b,M_a) ≠ 0` iff b = a or b = −qa).

The recorded scalar witness `Ext^{>0}_A(k,k⊕A)=0`: `Extⁿ_A(k,k)=0` for n>0 means the Betti numbers of k at
its own vertex are 1,0,0,0,…: `P_n ∈ add((1−e_k)A)` for all n ≥ 1. In particular `Ext¹(k,k)=0`, so the
augmentation ideal is idempotent (not nilpotent) and A is not local. The whole infinite, never
eventually periodic resolution (unbounded over finite fields) lives on the other vertices.

## 5. Which ingredient of the recorded construction pays for which forced feature

(Interpretation from the recorded summary; not checked against the construction notes.)
B must be an endomorphism algebra `End_{A'}(A'⊕M)` of an ARC pair with one simple fewer (Theorem A): this
is the last step "B = End(module ⊕ regular)". The syzygies of S must run through infinitely many
indecomposables and never return (Props. C′, D): this is paid by the successor/insertion functor and the
infinite family of mutually orthogonal marks (odd cycles 3,5,7,…), or in the older examples by the
q-orbit with q of infinite order; the weight grading of G_m is what makes "never returns" hold over
every field, where a q of infinite order does not exist. B cannot be monomial, of Loewy length ≤ 3 or of
representation dimension ≤ 3 (rows 3–6): the relations are of commutation type (character law), not
monomial. `Ext*(S,S)=k[t]` forces `Ext¹(S,S)=0`, hence the idempotent augmentation ideal I, and the
non-stratifying defect `Tor₂^B(S,S)=k·h` is exactly the central socle line used to build A. Since
`Ext*(S,S)` is noetherian while (Fg) must fail, and since the S-Betti numbers are bounded while the
total Betti numbers are unbounded in characteristic p, the complexity of the example is necessarily
located at the non-scalar vertices, i.e. inside the bar-construction corner, not at S.

Remark (two ARC pairs on one B). By Theorem A the recorded B carries the ARC pair `(eBe, e_SBe)` on its
corner, and by recorded item 2 also the pair `(B,Y)` on B itself. Theorem A needs no hypothesis on
`Ext*(S,S)`; the passage to Y and to the scalar witness A uses `Ext*(S,S)=k[t]`.

## 6. Open after this attack

1. Is `id(B_B) = ∞` forced (right regular module)? By Prop. H it fails only if eBe has
   `id(eBe_{eBe}) < ∞ = id(_{eBe}eBe)` and the witness M has finite injective dimension.
2. Are unbounded Betti numbers of S (or of an ARC witness) forced over infinite fields?
3. A real lower bound for LL(B), the number of simples (is 2 possible? it needs a local ARC algebra), or
   dim B.
4. Does findim_r(B) (the S side) have to be infinite as well? Not implied by anything above.
5. Literature items are mostly from memory; rows 4, 9, 14, 15 and ARC rows a, d, e, f most need a source check.
