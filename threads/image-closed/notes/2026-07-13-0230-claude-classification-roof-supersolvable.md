Date: 2026-07-13 02:30 JST
Agent: claude
Type: proof

# The classification theorem, the closure cube, and supersolvability

Owner questions (2026-07-13 conversation) drive this note: a
τ-tilting-style classification for image-closed subcategories; the
relation of L_I to IE-closed subcategories, torsion(-free) classes,
quotient/submodule-closed classes, and the pretorsion lattice; and
supersolvability. A is representation-finite for §1 (the convex-geometry
statements); §2 is general.

## 1. Theorem CL: the classification correspondence

For image-closed Z put E(Z) = sp(Z) ∪ si(Z) (its extreme points =
split projectives and split injectives, Theorem D) and
W_Z = ⊕_{X ∈ E(Z)} X, the **extremal module** of Z. Call a set
F ⊆ ind A (equivalently a basic module) **free** if
X ∉ Gen(add(F ∖ X)) ∩ Cogen(add(F ∖ X)) for every X ∈ F.

**Theorem CL.**
(1) Z ↦ E(Z) and F ↦ icl(add F) = Gen(add F) ∩ Cogen(add F) are
mutually inverse bijections between image-closed subcategories and free
basic modules. (For any free F, ex(icl(add F)) = F.)
(2) Z = Gen(add sp Z) ∩ Cogen(add si Z); moreover
Gen Z = Fac(⊕ sp Z) and Cogen Z = Sub(⊕ si Z). Hence Z is equivalently
classified by the PAIR (M, N) = (⊕ sp Z, ⊕ si Z): M is the minimal
Fac-generator of the Gen-side, N the minimal Sub-cogenerator of the
Cogen-side, and Z = Gen M ∩ Cogen N.

Proof. (1) Z = icl(add E(Z)) is Theorem CJR-I (Krein–Milman for the
convex geometry). E(Z) is free since its members are extreme. For F
free, Lemma FE gives F ⊆ ex(h(F)); conversely every extreme point of
h(F) lies in every spanning set, in particular in F: if x ∈ ex(h(F)) ∖ F
then F ⊆ h(F) ∖ x, which is closed, contradicting h(F) ∋ x. So
ex(h(F)) = F, and the two maps invert each other.
(2) ⊇ is clear from sp, si ⊆ Z = icl(Z). For ⊆ it suffices that
Z ⊆ Gen(add sp Z) (and dually). Let C = Gen Z ∈ L_Q and let sp_Q(C) be
its split projectives, so C = Fac(add sp_Q(C)) (the minimal-cover /
extreme-point theorem for L_Q, two-geometries rows 1/35, owner-checked
resp. audited). Each x ∈ sp_Q(C) lies in Z: an epi onto x from a sum of
Z-objects splits (they lie in C), so x is a summand of a Z-object.
And x is split projective in Z ⊆ C. Hence sp_Q(Gen Z) ⊆ sp(Z) and
Z ⊆ Gen Z = Fac(add sp_Q(Gen Z)) ⊆ Gen(add sp Z). The displayed
equalities follow: Gen Z ⊆ Gen(sp Z) ⊆ Gen Z. ∎

This is the L_I analogue of "quotient-closed ↔ basic Fac-minimal
module" and sits beside "functorially finite torsion classes ↔ support
τ-tilting" (Adachi–Iyama–Reiten) in the classification landscape: the
classifying object of an image-closed subcategory is its extremal
module, with intrinsic freeness as the defining condition; the number of
indecomposable summands of W_Z is the down-degree of Z, and the maximal
number over all Z is the independence number α(L_I) (Theorem α-I).

## 2. Theorem ROOF: the closure cube inside L_I

For any finite-dimensional A, consider on the elements of L_I(A) the
three further closure conditions: Q (quotients), S (submodules),
E (extensions). Every one of the 2³ combinations is a class of
image-closed subcategories closed under arbitrary intersections (hence a
complete meet-subsemilattice of L_I containing mod A, with an induced
closure/reflection), and the eight vertices are precisely the classical
lattice zoo:

- none: L_I(A) itself (= middles of pretorsion theories, row 34);
- Q: L_Q(A); S: L_S(A);
- E: the IE-closed subcategories L_IE(A) (image + extension closed) —
  by Enomoto–Sakai these are exactly the TORSION HEARTS T ∩ F of
  torsion pairs (owner literature; exact source check = new task L5);
- Q∩E: torsion classes tors A; S∩E: torsion-free classes torf A;
- Q∩S: the subcategories mod(A/I), I a two-sided ideal — the lattice
  Ideals(A)^op (two-geometries row 1); note Q∩S ⊄ E in general
  (mod(A/I) is not extension-closed unless I is idempotent);
- Q∩S∩E: Serre subcategories ≅ the Boolean lattice of sets of simples.

Slogan: **relaxing extension-closedness turns torsion theory into
pretorsion theory uniformly across the cube** — the E-face
(L_IE, tors, torf, Serre) is the torsion world, the E-free face
(L_I, L_Q, L_S, Ideals^op) its pretorsion shadow, and the middle maps
match: middles of torsion pairs fill L_IE (Enomoto–Sakai), middles of
pretorsion theories fill L_I (pretorsion-partner row 34). Wide and
ICE-closed subcategories sit inside the E-face between Serre and L_IE
(wide ⊆ ICE ⊆ ... ⊆ L_IE), not cut out by Q/S/E alone.

Lattice-theoretic relations inside L_I: all eight classes have meets =
intersections (restriction of the L_I-meet); L_Q and L_S are moreover
the images of the join-preserving reflectors Gen, Cogen (foundations
note §; pretorsion row 44), while tors is NOT the image of a reflector
on L_I compatible with joins in general (torsion joins are filtration
closures). The pretorsion lattice PT(A) itself maps onto L_I by the
middle map, non-monotonically, with concept-lattice fibers
(pretorsion-partner rows 37/40/44); the torsion pairs sit inside PT(A)
over the E-elements.

## 3. Conjecture SS-I: supersolvability

Exact computation (new probe, left-modular maximal chain test) on all
14 census cases with |L_I| ≤ 200: **every one is supersolvable**,
including all non-distributive cases (equioriented A₃, linear and
cyclic Nakayama, Λ₃, cyclic (3,3) with 178 elements). By contrast L_Q
is not always supersolvable (trace-top-peck: the lollipop family). 

**Conjecture SS-I: L_I(A) is supersolvable for every
representation-finite A.** If true, L_I is EL-shellable with all the
attendant topology, and the rigidity ladder of L_I collapses
differently from L_Q's: distributive ⊊ supersolvable = everything(?).
Left-modular counts are recorded in the probe data (e.g. 40 of 56 for
equioriented A₃). Artifacts:
`experiments/image-closed/li_supersolvable_probe.py` + paired
data/results.

## 4. Dynkin models (new frontier F5)

For type A with arbitrary orientation, indecomposables are interval
modules and L_I is a lattice of interval collections closed under an
orientation-dependent two-sided arc rule; the equioriented case is
Pilaud's intersection-closed subinterval families (median Genocchi,
pretorsion row 35). Working out the explicit arc rule per orientation —
and a D-type analogue — is frontier F5 (structural model here; counting
spectra belong to the enumeration thread).

## Proposed ledger changes

- Add THEOREM CL (classification: image-closed ↔ free basic modules /
  (M, N)-pairs; Z = Gen(sp) ∩ Cogen(si); Gen Z = Fac(⊕sp),
  Cogen Z = Sub(⊕si)) — proved/agent (uses owner-checked L_Q
  minimal-cover row).
- Add THEOREM ROOF (the Q/S/E closure cube: eight classical classes as
  meet-subsemilattices of L_I; E-face = torsion world via Enomoto–Sakai;
  new literature task L5 = exact ES source check).
- Add CONJECTURE SS-I (supersolvability; 14/14 exact, contrast with
  L_Q's lollipop) — open; probe artifacts.
- Add frontier F5 (type-A/D combinatorial models of L_I).
