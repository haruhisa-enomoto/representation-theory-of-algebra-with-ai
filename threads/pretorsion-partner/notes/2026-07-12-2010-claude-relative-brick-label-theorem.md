Date: 2026-07-12 20:10 JST
Agent: claude
Type: proof

# The relative brick label theorem

## Outcome

This completes the 19:30 note (relative brick labels): the labeling
direction is now PROVED IN FULL.  Setting and notation as in the 19:30
note and ledger row 43: image-closed middle Z in mod A, A any
finite-dimensional algebra over any field; fiber PT_Z with polarity
alpha/beta; a surviving class is a completely join-irreducible concept j
with unique lower cover K_M = (K, F_K); its members are the
indecomposables N in T+ \ Z with j_N = j (nonempty by row 43,
Corollary 1.2); minlen = minimal length of a member; a member B is a
LABEL CANDIDATE when t_K(B) in Z, equivalently B in F_K.  A Z-brick is an
indecomposable M not in Z with [Z](M,M) = rad End(M), i.e. a brick of the
stable quotient mod A/[Z].

RELATIVE BRICK LABEL THEOREM.  Let j be a completely join-irreducible
element of the fiber PT_Z(A) and M0 a member of its class of minimal
length.  Then:
 0. (*) M0 is a label candidate: M0 in F_K, i.e. t_K(M0) in Z;
 1. any two minimal-length members are isomorphic (T2');
 2. M0 is a Z-brick (T3);
 3. every label candidate that is a Z-brick is isomorphic to M0; so M0 is
    THE relative brick label of the cover j > K_M, and
    label = minimal-length member (T6' uniqueness + T8).
No representation-finiteness is assumed; all modules have finite length.

At Z = 0 the fiber is tors A and the theorem recovers the brick labeling
of the covers below completely join-irreducible torsion classes -- with a
proof that never uses extension closure, which is why it survives in the
relative setting where the fiber halves are only c_Z-closed.

Computational corroboration: tests T7 ((*) itself) and T8
(label = minimal-length member) pass in every fiber and every surviving
class of all stored censuses processed by the promoted probe
(experiments/pretorsion-partner/pretorsion_relative_brick_probe.py with
paired artifacts), alongside T1/T2'/T3/T6'.

## Two lemmas

Throughout, P = first half of j, F* = alpha(P) its partner (so
P ∩ F* = Z), A_N = Gen(Z ∪ {N}) for a member N, and the safe-interval
identity U ∩ Cogen Z = Z holds for every U in [Gen Z, T+] ⊆ L_Q (row 37,
formula (1.3)).

LEMMA 4 (escape maps).  Let B1 be a member and B2 a label candidate.
Then some map g: B1 -> B2 has image NOT lying in K.

Proof.  Suppose every image lies in K.  The trace t_{A_{B1}}(B2) is the
sum of the images of maps from Z-objects and from B1 (every A_{B1}-object
is a quotient of some Z0 + B1^k, and images only drop along quotients).
Images of Z-objects lie in Gen Z ⊆ K.  So every contributing image is a
K-object inside B2, hence contained in t_K(B2), which lies in Z by
candidacy.  Therefore t_{A_{B1}}(B2) is a submodule of a Z-object, i.e.
lies in Cogen Z; it also lies in the class A_{B1} ⊆ P (traces of an
L_Q-class belong to the class).  The safe-interval identity forces
t_{A_{B1}}(B2) in Z, i.e. B2 in alpha(A_{B1}) = F*.  But B2 in P as well,
so B2 in P ∩ F* = Z -- contradicting that members avoid Z.  ∎

LEMMA 5 (pinch).  Let g: B1 -> B2 be an escape map (im g not in K), B1 a
member.  Then im g has an indecomposable summand W with j_W = j; every
such W is again a member, so
   minlen ≤ ℓ(W) ≤ ℓ(im g) ≤ min(ℓ(B1), ℓ(B2)).

Proof.  im g is a quotient of B1, hence lies in Gen B1 ⊆ A_{B1} ⊆ P; its
summands W lie in P ⊆ T+ and satisfy A_W ⊆ A_{B1}, so j_W ≤ j.  If every
summand had j_W < j then each would lie below the unique lower cover K_M,
putting im g in K -- contradiction.  A summand with j_W = j is not in Z
(objects of Z lift to the fiber bottom, and a completely join-irreducible
j is not the bottom), so it is a member and ℓ(W) ≥ minlen.  The other
inequalities are clear (im g is a quotient of B1 and a submodule of B2).
∎

## Proof of the Theorem, parts 1-3

Part 0, claim (*), is proved in the section after this one; the proofs
below use it freely.

(1)  Let B1 ≇ B2 be minimal-length members; by (*) every minimal-length
member is a candidate, so Lemma 4 gives an escape map g: B1 -> B2.
Lemma 5 pinches: minlen ≤ ℓ(W) ≤ ℓ(im g) ≤ min(ℓ(B1), ℓ(B2)) = minlen,
so ℓ(im g) = ℓ(B2) with im g ⊆ B2, giving im g = B2; thus g is epic
between modules of equal length, hence an isomorphism -- contradiction.

(2)  Lemma 3 of the 19:30 note shows every non-isomorphism in End(M0)
factors through the submodule t_K(M0), which lies in Z by (*).  So
rad End(M0) ⊆ [Z](M0, M0); and 1_{M0} does not factor through add Z
(else M0 would be a summand of a Z-object and Z is summand-closed).
Hence [Z](M0, M0) = rad End(M0): M0 is a Z-brick.

(3)  Let B be a candidate Z-brick with B ≇ M0.  If ℓ(B) = minlen, then B
is a minimal-length member and (1) gives B ≅ M0; so ℓ(B) > minlen.

(3a)  Escape g: M0 -> B (B is a candidate).  The pinch gives a member
summand W of im g with minlen ≤ ℓ(W) ≤ ℓ(im g) ≤ ℓ(M0) = minlen, so
im g = W and ℓ(im g) = ℓ(M0): g is injective and M0 embeds in B.

(3b)  Escape g': B -> M0 (M0 is a candidate by (*)).  The pinch gives
ℓ(im g') = minlen = ℓ(M0) with im g' ⊆ M0, so g' is surjective.

(3c)  Put f = g ∘ g' in End(B).  Its image is g(M0) ≅ M0 of length
minlen < ℓ(B), so f is not an isomorphism; since B is a Z-brick, f
factors through some Z0 in add Z.  Then M0 ≅ im f ⊆ im(Z0 -> B) ⊆
t_Z(B) ⊆ t_K(B), and t_K(B) in Z by candidacy; so M0 lies in Cogen Z.
As M0 also lies in P, the safe-interval identity puts M0 in Z --
contradicting that members avoid Z.  Hence B ≅ M0.  ∎

## Proof of (*): the minimal-length member is a candidate

Let r = r_{F_K}(M0) and M-bar = M0/r.  Finite length realizes r as a
finite intersection of kernels of maps M0 -> F_K, so M-bar embeds into a
finite direct sum of F_K-objects and lies in F_K.

Suppose r ≠ 0, so ℓ(M-bar) < ℓ(M0) = minlen.  Every indecomposable
summand X of M-bar is a quotient of M0 (project the quotient M0 ->> M-bar
onto the summand), hence lies in P, and A_X = Gen(Z ∪ X) ⊆
Gen(Z ∪ M0) = A_{M0} gives j_X ≤ j.  If j_X = j then X is not in Z
(Z-objects lift to the fiber bottom, and a completely join-irreducible j
is not the bottom), so X is a member of length ≤ ℓ(M-bar) < minlen --
impossible.  So every summand has j_X < j, hence j_X ≤ K_M (K_M is the
join of everything strictly below the completely join-irreducible j), so
X in K.  Therefore M-bar in K ∩ F_K = Z.

But K = beta(F_K) = {X : X/r_{F_K}(X) in Z} (row 37 reconstruction), so
M-bar = M0/r_{F_K}(M0) in Z forces M0 in K -- contradicting survival
(members avoid K).  Hence r = 0 and M0 in Cogen F_K = F_K, i.e.
t_K(M0) in Z.  ∎

Note the proof uses no extension closure and no maps INTO M0 at all:
the reject quotient does the work.  In particular, specializing to
Z = 0, this gives an extension-free proof that the shortest generator of
a completely join-irreducible torsion class is Hom-orthogonal to the
covered torsion class.

## Remarks

1. The proofs use only: the row-37 polarity formulas and safe identity,
   row 43's single-module lift calculus (unique lower cover; everything
   strictly below j lies below K_M), and finite length.  No extension
   closure, no abelian-quotient argument: this is why the classical
   (Z = 0) brick-label uniqueness generalizes even though the stable
   quotient mod A/[Z] is only pointed.
2. Together with the 19:30 note's F3 counterexample, the final picture
   is asymmetric: covers below completely join-irreducible fiber elements
   carry unique relative brick labels, but not every Z-brick labels such
   a cover -- the classical brick <-> CJI bijection of tors A does not
   survive in general fibers.
3. (*) is sharp as stated: general members need not be candidates (the
   lollipop witnesses in the 19:30 note), so minimal length is doing real
   work.
4. By the congruence-uniformity of fibers in representation-finite type
   (row 43), every cover of a fiber is congruence-equivalent to a unique
   CJI cover, so the labeling extends to all covers of every fixed-middle
   fiber by lattice theory alone.

## Proposed ledger changes

- Upgrade the proposed relative-brick row of the 19:30 note to a THEOREM,
  proved/agent (claude 2026-07-12; conditional on row 1 through rows
  37/39/43 only): the RELATIVE BRICK LABEL THEOREM above -- unique
  minimal-length member, a stable brick, the unique candidate Z-brick of
  its cover -- for every finite-dimensional algebra and every image-closed
  middle.  Evidence: this note (Lemmas 4-5, Theorem, proof of (*)); the
  promoted probe verifies T1/T2'/T3/T6'/T7/T8 exactly in all stored
  censuses.
- Frontier 7: the labeling direction is RESOLVED.  Remaining: which
  Z-bricks occur as labels (the F3 witnesses kill the naive bijection),
  and the infinite-type algebraicity questions.
