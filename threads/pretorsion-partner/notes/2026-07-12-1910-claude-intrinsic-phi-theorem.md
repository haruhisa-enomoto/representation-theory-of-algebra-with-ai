Date: 2026-07-12 19:10 JST
Agent: claude
Type: proof

# Intrinsic minimal partners: phi(T) as a forcing fixpoint

## Outcome

This resolves the residue of Frontier 1c recorded in the fixed-half note
(2026-07-12-1044): "describe the base middle Z0(T) intrinsically without
first computing phi".  For every finite-dimensional algebra A over any
field and every T in L_Q(A):

THEOREM PHI.  phi(T) is the least G in L_S(A) satisfying the two forcing
rules
  (c) trace transfer:       t_T(X) in G  ==>  X in G;
  (d) relative criticality: if X not in T and X/N in T for every nonzero
      submodule N of r_G(X), then X in G.
Equivalently, phi(T) is the least fixpoint of the monotone operator
  Theta(G) = cl_S( G ∪ C(G) ∪ D(G) ),
  C(G) = {X : t_T(X) in G},
  D(G) = {X not in T : X/N in T for all 0 ≠ N ≤ r_G(X)},
on the complete lattice L_S(A), where cl_S is the L_S-closure
(= Cogen of the additive hull).

COROLLARY 1 (intrinsic base middle).  Z0(T) := T ∩ phi(T) = T ∩ lfp(Theta),
and phi(T) = {Y : t_T(Y) in Z0(T)}.  This makes the fixed-half convex
geometry of row 42 fully intrinsic.

COROLLARY 2 (special forced classes; the depth-1 approximation).
Every partner of T contains
  TF(T)   = {X : t_T(X) = 0}          (= C(0); reject compatibility), and
  Crit(T) = {X not in T : every proper quotient of X lies in T}
            (T-critical modules; the r_G(X) = X case of (d)).
The naive closure cl_S(TF ∪ Crit) is NOT phi(T) in general: for linear A3
and T = add(S2, S3), phi(T) = add(S3, M[2,3], S1, M[1,3]) while the naive
closure misses M[1,3]; the second forcing round catches it via
t_T(M[1,3]) = S3 and rule (c).

DUAL THEOREM.  psi(F) is the least H in L_Q(A) with
  (c*) X/r_F(X) in H  ==>  X in H;
  (d*) if X not in F and N in F for every submodule t_H(X) ≤ N < X,
       then X in H,
with dual corollaries (cocritical modules = X not in F with every proper
submodule in F).  This is Theorem PHI in mod A^op under the duality D.

COMPUTATIONAL SIMPLIFICATION (exact scope: all 14 stored censuses, every
T in L_Q, 2456 classes total).  The least fixpoint of the SIMPLER rule set
in which (d) is weakened to plain T-criticality (b) already equals phi(T)
in every stored case, and the iteration stabilizes after at most 2 rounds.
Whether (b)+(c) suffices for every finite-dimensional algebra is open; the
proved theorem is (c)+(d).  Script:
experiments/pretorsion-partner/pretorsion_intrinsic_phi_probe.py (paired
data/results; GAP recomputes traces and simple-socle quotients, iteration
is mask work against the stored phi tables).

Everything below is conditional on ledger row 1 (Theorem A) in the same
way rows 24/37/39/42 are; those rows are the only inputs.

## 1. Soundness: every partner satisfies the rules

Let (T, F) be a pretorsion theory, Z = T ∩ F, r = r_F.

(c): if t_T(X) in F, then Theorem A's reject identity (row 1)
r(X) = r(t_T(X)) = 0 gives X in Cogen F = F.

(d), in the form needed for fixpoints: let G ⊆ F be any class and suppose
X not in T with X/N in T for every 0 ≠ N ≤ r_G(X).  Reject antitonicity
(G ⊆ F gives r_F(X) ≤ r_G(X)) makes N = r_F(X) admissible when nonzero;
then X/r_F(X) lies in T and in F (reject quotients embed in finite sums of
F-objects), hence in Z, and reconstruction (row 24, Proposition R:
T = {W : W/r_F(W) in Z}) puts X in T -- contradiction.  So r_F(X) = 0 and
X in F.

In particular Theta(F) = F for every partner F: C(F) ⊆ F, D(F) ⊆ F, and
F is L_S-closed.  Theta is monotone: C is monotone in G, and growing G
shrinks r_G(X), weakening (d)'s hypothesis, so D is monotone too.  By
Knaster–Tarski on the complete lattice L_S(A) (CFY completeness), the
least fixpoint G* := lfp(Theta) exists and satisfies

  G* ⊆ F   for every partner F,   hence   G* ⊆ phi(T).       (1.1)

## 2. The fixpoint is a partner

Put Z* = T ∩ G*.

(a) G* = alpha_{Z*}(T).  From C(G*) ⊆ G* we get {X : t_T(X) in G*} ⊆ G*;
the converse holds because t_T(X) ≤ X and G* is submodule-closed.  Since
t_T(X) always lies in T, membership t_T(X) in G* is membership in Z*, so
G* = {Y : t_T(Y) in Z*} = alpha_{Z*}(T).

(b) Z* is image-closed, Gen Z* ⊆ T, and T ⊆ T+(Z*).  The image of a map
between Z*-objects is a quotient of a T-object and a submodule of a
G*-object, hence lies in T ∩ G* = Z*.  Gen Z* ⊆ T by quotient closure.
For u : X → Z0 with X in T, Z0 in Z*: im u is a quotient of X (in T) and
a submodule of Z0 (in G*), so im u in Z*.

(c) beta_{Z*}(G*) = T, i.e. c_{Z*}(T) = T.  The inclusion T ⊆ beta:
for X in T, the reject quotient X/r_{G*}(X) is a quotient of X (in T) and
lies in G* (finite length embeds it into a finite sum of G*-objects), so
it lies in Z*.  For the converse, suppose not, and take X of minimal
length with
  X not in T,   X/r_{G*}(X) in Z*.
Write R = r_{G*}(X).  If R = 0 then X in Z* ⊆ T, a contradiction; so
R ≠ 0.  For every 0 ≠ N ≤ R, maps X/N → G* are exactly maps X → G*
killing N (every such map kills R ⊇ N), so r_{G*}(X/N) = R/N and
(X/N)/(R/N) ≅ X/R in Z*.  Since ℓ(X/N) < ℓ(X), minimality says X/N is
not a counterexample, i.e. X/N in T.  Thus X satisfies (d)'s hypothesis
at G = G*, so X in D(G*) ⊆ G*.  But then R = r_{G*}(X) = 0 (X embeds in
its own class), contradicting R ≠ 0.

(d) Conclusion.  Conditions (a)-(c) are exactly the fixed-(T, Z)
realizability criterion of row 37, Corollary 2.3: Z* image-closed,
Gen Z* ⊆ T ⊆ T+(Z*), and c_{Z*}(T) = T.  Hence (T, alpha_{Z*}(T)) =
(T, G*) is a pretorsion theory, so phi(T) ⊆ G*; with (1.1), G* = phi(T).
∎

## 3. Remarks and data

1. Forcing depth.  In every stored case the (b)+(c) iteration reaches its
   fixpoint in at most TWO closure rounds (depth histogram in the probe
   output; 0 rounds only for T = mod A).  No conceptual reason for the
   bound 2 is known; recorded as an observation.
2. Rule (c) alone is insufficient even with the correct middle: for A2
   and T = add(S1, S2), G = add S1 is a (c)-fixpoint that is not a
   partner (it fails Theorem A's trace-quotient identity at P1); the
   critical module P1 excludes it.  Rule (b)/(d) alone is insufficient by
   Corollary 2's witness.  Both mechanisms are genuinely needed.
3. TF(T) = C(0) explains row 15's torsion case: for a torsion class T the
   trace t_T is a radical, every critical module lands in T-perp = TF(T),
   the iteration stops at depth 1, and phi(T) = T-perp.
4. In Theorem T1's linear-A coordinates the criticals are the uniserials
   M[a, d] with beta_a(T) = d - 1 "one short of column d", and the
   fixpoint reproduces the Z0-box formula of row 30; Theorem PHI is its
   algebra-free form.
5. For Frontier 1e (categorical meaning of im phi): im phi is now the set
   of least fixpoints of the operators Theta_T, T in L_Q -- still indexed
   by T; an intrinsic characterization inside L_S remains open.

## Proposed ledger changes

- New row: THEOREM PHI + dual (intrinsic phi/psi as least forcing
  fixpoints; rules (c)+(d)), status proved/agent (claude 2026-07-12;
  conditional on row 1; inputs rows 24, 37, 39, 42 only), with COROLLARY
  Z0(T) = T ∩ lfp intrinsic.  Evidence: this note; probe with paired
  artifacts (all 14 cases, 2456 classes, exact agreement).
- Record the computational simplification ((b)+(c) suffices in all stored
  cases; open in general) and the depth ≤ 2 observation.
- Mark the Frontier 1c residue ("intrinsic Z0 without computing phi")
  RESOLVED; narrow Frontier 1e to "characterize im phi inside L_S".
