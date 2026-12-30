# Independent audit of the field-case proofs of resolving projective–injective counting

Date: 2026-12-27T16:05:18+09:00
Agent: Claude (Fable 5.2), independent audit requested by the owner
Status: audit record. It does not change any claim status. All audited
claims remain proved/agent and are not owner-checked.

Owner request, 2026-12-27: "Could you catch up with current proofs of
resolving PIC, and write audit report for cases where agent claims it
under some field assumptions?"

## Summary

I read the current proofs line by line and reconstructed each step myself.
**I found no error in the two main theorems.**

* **Split case, every characteristic** (claim 148). For a finite-dimensional
  algebra A over a field k and a complete hereditary cotorsion pair (C,V)
  in mod A with core add T, if A and End_A(T) are split then |T| = s(A).
  In particular resolving PIC holds over every algebraically closed field.
  Verdict: **pass**.
* **Intrinsic exact-category form** (claim 154, field part). For an
  idempotent complete exact category E over a field which is a dualizing
  variety with a finite projective generator P, a finite injective
  cogenerator I exists, and |P| = rank K₀(E) = |I| when End(P), End(I)
  are split. Verdict: **pass**.

The nonsplit statements (separable quotients, Galois characters) pass
with the dependencies named below. A few stronger side statements
were not audited and are not used by the counting theorems.

The proofs are short once the two key tools are isolated. An owner check
can follow the checkpoints in the section "Checkpoints for a reader".

## Starting point and notation

The reader is assumed to know cotorsion pairs, resolving subcategories,
exact categories and dualizing varieties. Everything else is defined here.

* k is a field. A is a finite-dimensional k-algebra and mod A its finite
  left modules. s(A) is the number of simple types.
* **Split** means that every simple module has endomorphism ring k.
* (C,V) is a complete hereditary cotorsion pair in mod A, with **core**
  C∩V = add T. For a contravariantly finite resolving C one takes
  V = C^⊥. Then the relative injectives of C are add T and the relative
  projectives are the ambient projectives.
* A **biprojective** bimodule is a finite R-bimodule that is projective
  as a left module and as a right module. Two bimodule maps are
  **stably equal** if their difference factors through a projective
  bimodule. Products of bimodules are tensor products over R.
* For a biprojective M, U_M is the integer matrix of M⊗_R− on the
  indecomposable projectives and V_M the integer matrix on simple
  composition classes.

## Verdicts

Verdict words: pass, pass with minor repair, not audited. "Pass" means
that I reconstructed the stated claim and the part of its dependency
closure that I list. It is an agent judgment.

| # | Statement (catalog claim) | Field scope | Verdict |
|---|---|---|---|
| 1 | Exact functorial special approximations (56) | any k, source algebra split | pass |
| 2 | Trace theorem, numerical part (147): U_M and V_M have the same characteristic polynomial if one contraction is stably invertible | split R, characteristic zero | pass |
| 3 | Same statement | split R, every characteristic | pass |
| 4 | Counting |T| = s(A) (148) | A, End_A(T) split; so every algebraically closed k | pass |
| 5 | Lifting exact functors by radical layers (152); presentations with exact kernel (153) | field, End(P) split for the functorial section | pass |
| 6 | Intrinsic count |P| = rank K₀(E) = |I| (154, field part) | End(P), End(I) split | pass |
| 7 | Equal numbers of geometric simple types of A and B = End_A(T)ᵒᵖ (148) | one of A/rad A, B/rad B separable | pass; the B-side case depends on claim 3 |
| 8 | Count over k when moreover all centers have separable degree one (148) | as in 7 | pass (arithmetic from 7) |
| 9 | Galois multiplicity bounds and the multiplicity-free criterion (151) | one of the two quotients separable | pass; when only B/rad B is separable it depends on claim 3 |
| 10 | Equal cycle types under a finite-order automorphism (149) | algebraically closed, order invertible | pass, including the skew group pair of claim 23 |
| 11 | Equal sums of center degrees over a perfect field (154), intrinsic form; ideal quotients and local Artin bases (155) | perfect field; local Artin base | read, not reconstructed. For resolving categories the perfect-field statement is row 7 |
| 12 | Positive Hochschild degrees in claim 147; perfect-cone theorem (150); Tate comparison; first characteristic-zero proof | — | not audited, not used below |

## What the proofs use

Characteristic zero needs only items A, B, C below. Positive
characteristic replaces C by D. The intrinsic proof replaces A by E.
No higher Hochschild or cyclic homology, no topological Hochschild
homology and, in characteristic zero, no reduction to finite fields
is used.

    A  exact approximation functors      note 112618
    B  counting from two trace equalities note 112842
    C  trace theorem by characters        note 122412   (char 0)
    D  trace theorem by powered traces    notes 113845, 113838, 114214
    E  presentations and lifting          notes 115259, 122537
       intrinsic count                    notes 115431, 122644

## Checkpoints for a reader

Each checkpoint states what is proved and what I verified. Note
references are to `threads/resolving-pic/notes/2026-12-27-<id>-…`.

### A. Exact approximation functors (112618)

Statement. Let R be split. Exact k-linear functors mod R → mod A are
the A-R-bimodules projective over R. Those with values in C and those
with values in V form a complete hereditary cotorsion pair. The two
approximation sequences can be prescribed on the simples of R. A functor
Y with values in C∩V is ⊕_S Y(S)⊗ₖHom_R(P_S,−).

Checked.

1. Ext vanishing. Ext over A⊗Rᵒᵖ from X into U⊗ₖDS equals
   Ext_A(X⊗_R S,U). Radical layers of the target are sums of such
   bimodules because R is split.
2. One lifting step along R/Jⁿ⁺¹ → R/Jⁿ. I rechecked the four-term
   sequence, the map u, the splitting by Ext² = 0, the pushout F′,
   and right projectivity of F′ from F′⊗I ≅ F′I.
3. The core description, by lifting an isomorphism of tops.
4. For R = A split and the identity functor this gives exact functors
   and natural exact sequences

       0 → G → F → Id → 0,      0 → Id → E → H → 0,

   with F,H valued in C and G,E in V. Then G(C), H(V), EF(mod A) lie
   in the core, and the core is add of the finitely many EF(S).

### B. Counting from two trace equalities (112842)

Write tr₀ for the trace on K₀(mod A) and tr_𝓣 for the trace on the
split Grothendieck group of the core 𝓣 = add T.

1. On both groups EF − HG = Id + G + H. On K₀(mod A) this is
   exactness. On 𝓣 the sequences split.
2. EF and HG are exact with values in 𝓣, so each has the same trace on
   the two groups (factor through K₀(mod A) → K₀^split(𝓣) and commute).
3. Hence s(A) + tr₀G + tr₀H = |T| + tr_𝓣G + tr_𝓣H.
4. It remains to prove tr₀G = tr_𝓣G, and dually for H. Put 𝓝 = add(A⊕T).
   F preserves 𝓝 and FX ≅ X⊕GX there. It has a left adjoint W on 𝓝 with
   WX ≅ X⊕QX, QX projective, and the matrix of Q on projectives is the
   transpose of the composition matrix of G. So tr F = n + tr_𝓣G and
   tr W = n + tr₀G.
5. Both maps F² → F induced by F → Id are naturally split epimorphisms
   whose kernels GF and FG take values in the core. By A they are sums
   of T′⊗ₖHom(P′,−).
6. With R = End(A⊕T) and M = Hom(N,FN), the functors W and F become
   M⊗_R− on left projectives and −⊗_R M on right projectives. The
   second matrix is the transpose of V_M. Item 5 says that both
   contractions M² → M are stably invertible. The trace theorem gives
   tr W = tr F.

I checked each item, including that End(A⊕T) is split when A and
End_A(T) are, and that the kernels in item 5 lie in the functor class
to which the core description applies.

### C. Trace theorem in characteristic zero (122412)

Statement. R split over a field of characteristic zero, M biprojective,
ε:M→R a bimodule map. If a = ε⊗M and b = M⊗ε are stably equal and
stably invertible, then

    tr V_M = 2 dim C(M) − tr(swap on C(M²)).

Here C(X) is the space of functions x ↦ tr_V(u(x⊗−)) on a bimodule X,
for modules V and module maps u:X⊗V→V. The right side does not change
on passing to the opposite algebra, where it computes tr U_M.

Checked.

1. C(R) has the simple characters as a basis. Characters are cyclic.
   Rotation identifies C(XY) with C(YX).
2. The operations T(f) and R(f) for f:XM→MY are well defined and
   linear in f. Formula (1) of the note for T(f).
3. Closing lemma: if f factors through a projective bimodule then
   tr T(f) = tr R(f). Both operators factor through the dual of R, and
   the two reversed composites are t ↦ Σ h_j(t r_j m) and
   t ↦ Σ h_j(t m) r_j, which have equal traces. I checked that the
   second factors really land in the character spaces.
4. The chain λ(R,1_M) = λ(R,bΔ) = λ(M,Δa) = λ(M,1_{M²}) and the four
   evaluations at the ends.
5. One contraction suffices: e = b a⁻¹ is a stable idempotent, M splits
   stably as N⊕L with LM projective, N satisfies the two-sided
   hypothesis and L contributes zero. This reduction is not needed for
   counting, since B.5 gives both contractions.
6. Equal traces give equal characteristic polynomials because both
   matrices are idempotent on ker and coker of the Cartan matrix.

### D. Trace theorem in every characteristic (113845, 113838, 114214)

Statement. Same conclusion for split R over any field.

For a finite field k of characteristic p and n = pʳ, tₙ(u) is the trace
of the n-th power of any lift of u to a ring O with O/pO = k and
characteristic pʳ⁺¹. Write [X] = X/[R,X].

Checked.

1. The replacement rule: a cyclically equivariant family of matrix
   products may be changed modulo p without changing the sum of traces
   in O. The count v_p(n/h) + l ≥ r+1 is right, also for p = 2. So tₙ
   is independent of lifts, cyclic, and additive on invariant flags.
   It is not additive in u; the proof respects this.
2. Composition rule (1) for partial traces T_M and for τₙ.
3. Powered closing lemma: tₙ(T_M(f)) = tₙ(τₙ(f)) if f factors through
   a projective bimodule. I rechecked the block matrix of τₙ(f) in left
   coordinates, the recursion c_{s,j}, each regrouping step
   Z_s = Z_{s+1}, and the last step. The sum over summands of the
   projective is carried inside the argument, as it must be.
4. Stable invariance of λₙ by expansion into words and rotation orbits,
   using item 3 for M^d with n/d repetitions. The exponents add up to
   r+1.
5. The formula tₙ(L) = dim[M] + tₙ(ρₙ) − tₙ(ρₙ₊₁). The opposite transfer
   gives the inverse rotations. ρₙ is unipotent. ρₙ₊₁ is semisimple and
   similar to its inverse when [k:𝔽_p] divides r. Hence tₙ(L) = tₙ(L′).
6. Radical part (113838). The classes killed by some map
   [x] ↦ [x⊗…⊗x] in the cyclic coinvariants form a subspace N(X),
   preserved by bimodule maps and rotation, zero on U⊗ₖR, and equal to
   the image of rad R for X = R split. Both transfers are projections
   of N(R) onto ε_*N(M). So their tₙ on the radical part agree.
7. On [R] modulo the radical part the transfers are U_M and the
   transpose of V_M modulo p. Hence tr U_Mⁿ ≡ tr V_Mⁿ modulo pʳ⁺¹, the
   left difference equals tr U_M − tr V_M, and r is arbitrary.
8. Reduction of an arbitrary field to a finite field by spreading out
   finitely many matrix identities. The radical, splitness, the two
   integer matrices and the stable identities all survive.

Two small steps are used but not written in the notes. Both are true.

* The transfers preserve the image of rad R in [R]. The simple
  characters of L[x] are traces of x on Hom_R(M,S), where x acts
  nilpotently.
* The naturality identities for τₙ with respect to ε, used for the
  middle equality of λₙ.

### E. Intrinsic exact-category proof (115259, 122537, 115431, 122644)

Setting. E as in the summary, 𝓟 = add P, 𝒜 = mod 𝓟, JX = E(−,X)|𝓟,
L_M(X) = 𝒜(JX,M).

Checked.

1. J is exact and fully faithful, and L_M is finitely presented.
2. A right minimal epimorphism E(−,U) → L_M has exact kernel. The
   pushout argument is correct.
3. Presentations form an exact category D. The functor q:D→𝒜 is full,
   dense and bijective on Ext¹. The comparison
   Ext¹_E(X,V) ≅ Ext¹_𝒜(JX,N) is correct.
4. Lifting theorem (122537). An exact functor from mod R, R split,
   lifts through a full exact functor that is bijective on Ext¹. I
   checked the definition on projectives, functoriality, the extension
   by presentations and exactness.
5. This gives an exact C:𝒜→E and natural exact sequences
   0 → K_M(X) → E(X,CM) → 𝒜(JX,M) → 0 with K exact in both variables.
6. F = CJ has a split epimorphism to the identity with kernel G valued
   in injectives. I = C(injective cogenerator of 𝒜) is an injective
   cogenerator of E.
7. Both maps F² → F are naturally split with kernels of the form
   ⊕ U_j⊗ₖE(P_j,−), U_j injective. So the trace theorem applies on
   add(P⊕I) and gives tr_𝓟Q = tr_𝓘G.
8. Trace cyclicity for CJ on K₀(E) and JC on K₀(𝒜) gives
   rank K₀(E) = |P|. The same on Eᵒᵖ gives |I|.

### F. Nonsplit statements

1. Scalar extension (certificate note 2026-10-21-031616). If
   (A/rad A)⊗K is semisimple, a complete pair extends to A⊗K with core
   add(T⊗K). I checked the certificate theorem and the transfer of the
   four conditions. With K an algebraic closure and the split theorem,
   A and B have equally many geometric simple types.
2. If only B/rad B is separable, the note uses the counterpart pair
   over B. This relies on claim 3 (good Wakamatsu symmetry), which I
   did not audit.
3. Galois characters (114238). Let X, Y be the rational exact
   Grothendieck groups of the pair over an algebraic closure, with the
   Galois action by twists. The action factors through a finite group.
   X ≅ Y by the invariant perfect Hom pairing. U_A⊕U_B ≅ X⊕Y by the
   two presentations. The Cartan matrix is Jᵗ P. The bounds and the
   multiplicity-free criterion follow, and equal permutation characters
   give equal orbit counts, also for inseparable centers on the B side.
   I rechecked the two presentations in their intrinsic form (115849).
   In particular counting holds over k when the geometric Cartan matrix
   of A or of B is nonsingular and one semisimple quotient is separable.
4. Cycle types (110111). The orbit count for skew group algebras and
   the induction over cyclic subgroups are correct. I also checked the
   skew group pair (note 2026-10-21-004119): approximations by
   induction, the right class, and the core add(Ind T).

## Findings

No mathematical error was found in rows 1–10 of the table.

Minor repairs, all presentational.

1. Note 112842 still states its theorem with the old scope (integers
   in characteristic zero, equality in k otherwise) and ends with the
   congruence i ≡ s (mod 2p). Both are superseded by 114214. Its proof
   also cites the cyclic sequence and Tate comparison notes. The
   audited chain does not use them.
2. Claim 147 bundles three things of different standing: the numerical
   trace theorem (audited), the radical statement (audited), and the
   positive-degree Hochschild projections (not audited). Its evidence
   list mixes needed and unneeded notes. Splitting it would make the
   dependency of claim 148 clear: notes 122412, 113845, 113838, 114214.
3. Conventions differ between notes. 122412 uses f:XM→MY and right
   coordinates. 113845 and 112442 use f:MX→YM and left coordinates.
   This is harmless but should be stated where they are combined.
4. The two unwritten steps listed at the end of checkpoint D.
5. The phrase "all the counts in claim 4 hold" in claim 148 inherits
   claim 4, which predates the proof and was not audited here. The
   resolving, cotorsion-pair and exact-category counts are proved
   directly.

## Not audited

* Positive-degree Hochschild statements in claim 147 and note 112442.
* The perfect-cone theorem (claim 150) and its topological Hochschild
  argument (note 120159); the Tate comparison (112958); the cyclic
  sequence (104501); the first characteristic-zero proof (104752).
* Claim 155 and the perfect-field statement of claim 154 (note 120140)
  beyond a reading.
* Older dependencies: claims 3 and 4, and the parts of claim 23 other
  than the skew group pair.
* All Artin-base and length-category statements from claim 156 on.

## Numerical cross-check

A helper agent wrote an exact test from the bare definitions, without
reading the proof notes. It is a cross-check of checkpoint D, items 3–5,
on small cases. It is not a proof and says nothing about counting itself.
It does not use QPA: the quantity tₙ lives modulo pʳ⁺¹, outside QPA's
field coefficients, and the tensor powers and rotations are hand-built
matrices. Engine: plain Python integers with Gaussian elimination mod p.

Scope. k = 𝔽_p for p = 2, 3, 5 and (p,n) in {(2,1), (2,2), (2,4), (3,1),
(3,3), (5,1), (5,5)}. Algebras: 𝔽_p[x]/(x²); the quiver 1⇄2 with
radical square zero; upper triangular 2×2 matrices. Bimodules M: A⊗ₖA,
A⊕A⊗ₖA, A⊕Ae⊗ₖe′A, and twisted regular bimodules as controls.
X is A or M.

| Test | Cases | Result |
|---|---|---|
| Powered closing lemma tₙ(T(f)) ≡ tₙ(τₙ(f)) mod pʳ⁺¹, random f through a projective bimodule | 204 cases, 7357 trials; 10 cases skipped for size | 0 failures |
| Transfer formula tₙ(L) ≡ dim[M] + tₙ(ρₙ) − tₙ(ρₙ₊₁) for M = A⊕P | 62 cases; 1 skipped for size | 0 failures |
| Control: closing congruence for maps not through a projective, twisted M | — | fails in most cells, so the test discriminates |
| Control: transfer formula for twisted M | 20 cases | fails in all 15 with p = 3, 5; holds in the 5 with p = 2 |

All well-definedness and lift-independence checks had no violation.

Limits. The transfer formula is tested only for M = A⊕P, where the
hypotheses hold trivially. Some cells are vacuous (both sides zero), and
the largest cells have only 5 trials. Skipped cases all need spaces of
dimension above 12000.

Files: `experiments/resolving-pic/audit-powered-traces/` (script,
README with rerun commands, `results/`). Fixed seed 20261227. Each
prime runs in about two minutes.

## Records audited

* [Cotorsion pairs in categories of exact functors](2026-12-27-112618-cotorsion-pairs-in-categories-of-exact-functors.md)
* [Adjoint traces and counting by two approximations](2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md)
* [Trace symmetry by ordinary module characters](2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md)
* [Powered traces of two transfers by cyclic repetition](2026-12-27-113845-powered-traces-by-cyclic-repetition.md)
* [The radical by cyclic words](2026-12-27-113838-the-radical-by-cyclic-words.md)
* [A characteristic-free adjoint trace theorem and resolving counting](2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md)
* [Projective presentations of left exact functors on an exact category](2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
* [Lifting by the radicals of projectives](2026-12-27-122537-lifting-by-the-radicals-of-projectives.md)
* [An intrinsic count by the rank of the exact category](2026-12-27-115431-an-intrinsic-count-by-the-rank-of-the-exact-category.md)
* [Exact-category counting from the character formula](2026-12-27-122644-exact-category-counting-from-the-character-formula.md)
* [Artin presentations and the evaluation pairing](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md)
* [A multiplicity bound on the difference of Galois characters](2026-12-27-114238-multiplicity-bounds-on-galois-characters.md)
* [Consequences of the characteristic-zero count](2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md)
* [Finite certificates for complete resolving pairs](2026-10-21-031616-finite-completeness-certificates.md)
* [Equivariant parity and the wreath-square obstruction](2026-10-21-004119-equivariant-ascent-and-parity.md)

## Canonical implications

None for claim statuses. The ledger sentences "No independent audit"
for claims 147, 148, 152–154 can now point to this record. The
statuses stay proved/agent until an owner check.
