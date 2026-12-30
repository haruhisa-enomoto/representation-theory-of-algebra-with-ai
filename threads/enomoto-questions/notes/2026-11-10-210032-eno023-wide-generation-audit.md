# Audit of the wide generation characterization of functorial finiteness

Date: 2026-11-10T21:00:32+09:00
Agent: Codex /root
Status: proved/agent, independently audited; not owner-checked.

## Verdict and scope

**Theorems A and B and Corollary C pass the mathematical audit.** No
blocking gap was found in the proof for finite-dimensional algebras over
arbitrary fields. In particular, the argument does not require compactness,
cocompactness, or Asai's bicompact conjecture. ENO-023 retains its affirmative
answer at `proved/agent` level.

The audited text is Claude Fable 5.2's
[wide generation note](2026-11-10-205457-eno023-wide-generation-characterization.md),
as recorded in commit `6fdeb6f98`. Its SHA-256 is
`1620295e5ceca14fd202f57d697f755bc75f50b96713283dda3fa56a4315df4d`.
Line numbers below refer to that version. The audit covers the proof,
the applicability of its cited inputs, the alternative argument in Lemma 4,
and the illustrative checks. The wild-Kronecker illustration remains
unverified; the other qualifications below concern exposition and source
precision, not the main theorem. This is a correctness audit, not a novelty
or exhaustive literature audit.

The reader is assumed to know torsion pairs, wide subcategories, and bounded
derived categories with t-structures. Here mod A means finite-dimensional
left A-modules. A wide subcategory is full and closed under isomorphisms,
kernels, cokernels, and extensions. Perpendiculars denote Hom vanishing:
`⊥S = {X : Hom(X,S)=0}` and `S^⊥ = {X : Hom(S,X)=0}`. Write T(S) for the
smallest torsion class containing S, and Filt(S) for finite extensions of
objects of S. A brick has division endomorphism ring; a semibrick is a set
of pairwise Hom-orthogonal bricks, taken up to isomorphism.

For a torsion pair (T,F), let D(T) and U(T) denote the brick labels of the
lower and upper covers of T in tors A. The result under audit is

```text
T is functorially finite  ⇔  wide(D(T) ∪ U(T)) = mod A.
```

Theorem B expresses the right side solely through the order on tors A.
Consequently, an order isomorphism tors A → tors B preserves functorially
finite torsion classes, even when the ground fields differ.

## Cover labels and simple objects

Lemmas 1 and 2, lines 55–109, are correct. Set H = F[1] * T, the HRS heart
whose objects have ordinary cohomology only in degrees −1 and 0, with
H^−1 in F and H^0 in T. The pair (F[1],T) is a torsion pair in H.

For a lower cover L ⋖ T with label B, the equality
`T ∩ L^⊥ = Filt(B)` first gives `L = T ∩ ⊥B`. A nonzero map X → B with
X in T has image in Filt(B), and that image must be B: a nonzero
B-filtered proper submodule of B would have dimension at least dim B.

The kernel argument in Lemma 1(b) is also valid. If K is the kernel and
tK its T-torsion part, then E = X/tK is in T and K/tK is in F. The
L-torsion part of E maps trivially to B, hence embeds in K/tK; it is
therefore zero. Thus E lies in Filt(B). Its kernel over B belongs to
Filt(B), since this is wide, and also to F, so it vanishes. This proves
K in T without assuming that T is closed under arbitrary kernels.

In H, a subobject of B lies in T because T is the torsion-free class of
(F[1],T). Applying the preceding argument proves that B is simple in H.
Duality is legitimate with the shift included: the contravariant functor
`D(−)[1]`, where D = Hom_k(−,k), takes this heart to the HRS heart for
the torsion pair (D(F),D(T)) over A^op. It gives the assertion for upper
labels B′[1].

Conversely, a simple object of H lies in T or F[1]. For a simple t in T,
every nonzero map X → t with X in T is an epimorphism in H, and its
H-kernel lies in T. Ordinary cohomology then makes it an epimorphism of
modules with kernel in T. The dimension induction proving
`T = Filt((T ∩ ⊥t) ∪ {t})` is valid and proves that `T ∩ ⊥t` is a lower
cover. The final identification of its label with t follows from a
B-filtration of t. No finiteness of the set of covers is used.

## The finite-length argument

Lemma 3, lines 111–137, is the decisive step and is correct. Let H_fl be
the Serre subcategory of finite-length objects of H, and let 𝒟 consist of
complexes whose H-cohomologies lie in H_fl. The long exact H-cohomology
sequence and the Serre property make 𝒟 triangulated.

For a module M, its H-cohomologies are tM in degree 0 and
(M/tM)[1] in degree 1. Therefore the subcategory V in the note equals
`𝒟 ∩ mod A`. Such an intersection is not automatically wide for an
arbitrary triangulated subcategory; the additional argument in the note
is essential and supplies exactly what is needed.

Indeed, for f: M → N in V, put K = ker f, Q = coker f, and C = cone f.
The ordinary truncation triangle K[1] → C → Q → K[2] yields

```text
H_H^−1(C) = tK,
0 → (K/tK)[1] → H_H^0(C) → tQ → 0,
H_H^1(C) = (Q/tQ)[1].
```

These degrees and the short exact sequence are correct. Since C lies in
𝒟, all four torsion and torsion-free pieces of K and Q have finite length
in H. Hence K,Q lie in V. Extension closure follows from 𝒟 being
triangulated. Lemma 1 places all cover labels in V, and V = mod A forces
every object of H to have finite length through its (F[1],T) decomposition.

Lemma 4, lines 139–157, is valid in both directions. For a functorially
finite T, an integral point of its open silting cone gives an integer
weight strictly positive on T\{0} and strictly negative on F\{0}.
The induced weight on H is additive and positive. Every strict chain of
subobjects of h therefore has length at most its weight. This bounds both
ascending and descending chains and proves finite length.

The converse is the length-heart correspondence recorded in Asai's
*Semibricks*. The alternative argument in parentheses is also valid. Two
compressed steps can be made explicit:

- Boundedness gives `K_0(H) ≅ K_0(D^b(mod A)) ≅ K_0(mod A)`. A length
  category has Grothendieck group freely generated by its simple objects,
  so H has only finitely many simple isomorphism classes. Its length
  function gives the stated integral weight on K_0(mod A).
- If 0 → h′ → t → B′[1] → 0 is exact in H with t in T, then h′ is in T
  and ordinary cohomology gives 0 → B′ → h′ → t → 0 in mod A. Thus t is
  a module quotient of h′, whose H-length is smaller. This justifies the
  less immediate branch of the induction proving T = T(D(T)).

For a nonsplit algebra, weights in the cited semistability theorem live
in K_0(proj A)_R. This causes no field restriction: its Euler pairing with
K_0(mod A)_R is nondegenerate, with diagonal entries dim_k End(S_i) on
indecomposable projective covers and simple modules. Thus the real
extension of the length functional is an allowed weight. Finite D(T)
makes T compact, so the cited semistability theorem applies.

The proof of Theorem A, lines 159–177, consequently works. In its reverse
direction, the six-term ordinary cohomology sequence also suffices as
written: take the kernel and cokernel of the middle map
H^−1(s) → H^0(h′), whose endpoints are already in W, and then the two
resulting extensions. This uses closure under kernels of maps *between
objects of W*, not closure under all ambient submodules. Finally every
simple A-module lies in T or F, by its torsion decomposition.

## Recovery from the unlabelled order

The four parts of the dictionary, lines 197–234, are correct, including
the assertion that every proper wide subcategory occurs.

For a cover y ⋖ x with brick B, the least z satisfying y ∨ z = x is
T(B). If y ∨ z = x, choose X in z outside y. Its quotient by its
y-torsion part is nonzero and B-filtered, hence has B as a quotient.
Therefore B lies in z. This proves the claimed leastness, not merely
minimality.

For the canonical map κ, the proof correctly establishes
`κ(T(B)) = ⊥B`. In particular, if B_1 is the nonzero image of a map to B,
then Hom(B/B_1,B)=0: any nonzero such map composed with B → B/B_1 would
be a nonzero, noninvertible endomorphism of the brick B. This verifies the
step used before applying meet semidistributivity.

Set y_↓ to the meet of the lower covers of y, with the explicit convention
y_↓ = y when there are none. The argument proving

```text
W_y = y ∩ (y_↓)^⊥ = Filt(D(y))
```

is valid even with infinitely many or no lower covers. In the latter case
W_y = 0, as required. For nonzero X in W_y, some map X → B with B in D(y)
must be nonzero; Lemma 1 gives a quotient with kernel again in W_y, and
induction on dimension terminates.

The converse construction from a wide W deserves the following expansion
of “passes to extensions” in line 223. Put S = sim W and y = T(S).
For X in Fac W and a map X → W′ with W′ in W, precompose with an
epimorphism W_0 → X from W_0 in W. The resulting image is an image of a
map in W, so belongs to W. If 0 → X_1 → X → X_2 → 0 has the image
property for X_1 and X_2, let I_1 be the image of X_1 → W′. The induced
map X_2 → W′/I_1 has image I_2 in W, and
0 → I_1 → im(X → W′) → I_2 → 0 proves the property for X. Since
y = Filt(Fac W), this covers every X in y.

Consequently every nonzero map X → B with X in y and B simple in W is
surjective. It follows that y ∩ ⊥B is a lower cover. Its label is B:
B lies in its cover interval, and a filtration by the interval's brick
label embeds that label into B; the image property makes this embedding
surjective. Conversely, a lower cover L of y misses some B in S. It has
Hom(L,B)=0, since a nonzero map would put B in L by quotient closure.
Thus L = y ∩ ⊥B. This proves D(y)=S and W_y=W. Since W_top=mod A, a
proper W gives y different from the top.

Finally, a brick B belongs to W_y precisely when
`T(B) ≤ y` and `y_↓ ≤ κ(T(B))`. All objects and operations in Theorem B
are therefore recoverable from the order. There is no hidden choice of
module labels or ground field in Corollary C. The criterion can quantify
over an infinite lattice; it is an intrinsic characterization, not a
claim of a finite recognition algorithm.

## Source checks and minor qualifications

The following locators refer to the local versioned TeX files under
`references/items/arxiv/<version>/source/`. Unless specified otherwise,
the filename is `arxiv-source.tex`.

| Input | Checked source and scope |
|---|---|
| Complete semidistributivity and brick labels | DIRRT, [1711.01785v4](https://arxiv.org/abs/1711.01785v4), lines 1363–1453. Arbitrary field, left modules; the interval theorem supplies the stated unique lower cover of T(B). |
| Semibricks and wide subcategories | Asai, [1610.05860v5](https://arxiv.org/abs/1610.05860v5), lines 1978–1995, Proposition `sbrick_wide`, citing Ringel §1.2. The arbitrary-field convention is at lines 620–625. |
| HRS heart and its torsion pair | Brüstle–Yang, [1302.6045v6](https://arxiv.org/abs/1302.6045v6), lines 818–824, explicitly citing HRS Proposition 2.1. The construction is for a torsion pair in a heart and has no splitting requirement. |
| Silting chamber weights and compact semistable classes | Asai, [2604.04505v1](https://arxiv.org/abs/2604.04505v1), `bicompact_tors1_arXiv1.tex`, lines 630–693 and 711–729; arbitrary-field convention at lines 447–451. |
| Intermediate length hearts and functorially finite torsion classes | Asai, [1610.05860v5](https://arxiv.org/abs/1610.05860v5), lines 2700–2750, especially Proposition `silt_ftors`. This states the exact required correspondence. |

Asai's *Semibricks* uses right modules. Applying its statements to A^op
gives precisely the left-module statements used here. Brüstle–Yang's
global convention is algebraically closed at line 343; citing that paper
alone would not document the arbitrary-field scope. The note instead
cites Asai's arbitrary-field formulation, which is adequate. For further
support, Koenig–Yang [1203.5657v4](https://arxiv.org/abs/1203.5657v4),
lines 358–359 and 1368–1392, establishes the bounded length-heart/silting
correspondence over a general field; lines 1060–1069 explain the finite
number of simples via K_0.

There are two nonblocking qualifications in the illustrative checks:

1. **Kronecker conventions, lines 246–252.** Specify an algebraically
   closed field, I_n of dimension (n+1,n), and R_μ the quasi-simple
   regular modules indexed by μ in P^1(k). With these conventions the
   stated labels and the two regular-module checks are correct. The
   exact sequences used are I_2 → I_1 with kernel R_μ,
   0 → R_μ → I_1 → I_0 → 0, and
   0 → P_0 → R_μ → I_0 → 0, with P_0 the simple projective.
   DIRRT's Kronecker example, lines 1463–1484, gives the labelled lattice
   and explicitly assumes an algebraically closed field. Over a general
   field, degree-one parameters alone do not enumerate all regular
   quasi-simples. This qualification concerns the illustrations only.
2. **Wild-Kronecker example, lines 253–254.** The implication “no covers
   gives wide(∅)=0” is immediate. The particular assertion about an
   irrational weight in an imaginary cone is not proved or sourced in
   the note and was not established by this audit. It should carry a
   precise slope convention and a supporting argument or citation, or
   the parenthetical example should be omitted. Its status here is
   `unverified`, not `refuted`; no step of the theorem depends on it.

The endpoint checks T=0 and T=mod A are correct. The comparison with
brick-semibrick-bicompact claims 76 and 79 is compatible with their
statements; claim 79 uses the heart shifted by −1, which does not change
the finite-length condition or the relevant thick subcategory. Their
proofs are not dependencies of the audited argument.

## Canonical implications

Claim 34 remains `proved/agent` and can now be described as independently
audited, not owner-checked. The audit supports its entire arbitrary-field
statement and the affirmative answer to ENO-023. The existing answer
counts need no change. Asai's bicompact conjecture remains unresolved by
this result. The unsupported illustrative wild-Kronecker assertion is
excluded from the positive audit verdict.
