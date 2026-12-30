# Brick-only finite completion: focused source-grounded check

Date: 2026-10-03T03:52:59+09:00
Agent: Codex; runtime model and reasoning settings unchanged
Status: proved/agent after the requested focused source-grounded check.
This is a constructing-agent verification, not a new independent review,
an owner check, a novelty clearance, or a paper draft.

## Precise conclusion

Let k be ANY field, A a finite-dimensional unital k-algebra, and M a
finite-dimensional right A-module. There is a finite direct sum G of bricks,
each of composition length at most length(M), such that N=M direct-sum G has:

    q_N : tors A -> Sol(N),   T |-> t_T(N),

a surjective homomorphism preserving arbitrary joins and meets, including
empty families. Here Sol(N) is the set of ACTUAL submodules V of N with
Hom_A(V,N/V)=0, ordered by actual inclusion. It is a finite lattice with
its intrinsic operations; ambient submodule sums/intersections are not
asserted to be its operations. A brick means End_A(B) is a division ring,
not necessarily k.

No algebraic closure, finite representation type, brick-finiteness,
functorial finiteness, or countability assumption is required. The case
M=0 uses G=0. No gap was found in the strengthening, but the original
abbreviated argument needed the cutoff step below made explicit.

## Exact primary inputs

Write b(X) for the SET of brick isomorphism classes occurring in the types
of all brick-chain filtrations of X, not the number of filtrations.
A type (B1,...,Br) has Hom(Bi,Bj)=0 for i<j and successive nonzero
factors in Filt(Bi).

- Enomoto, Finiteness and growth of brick chain filtrations,
  arXiv:2609.10217v2, local source/main.tex:
  conventions 264--278 are arbitrary-field/right-module conventions;
  Corollary 2.9, label cor:bcf-finite, 571--583 states finiteness of b(X).
  This is the owner's existing result, used for EVERY recursive input X.
- Ringel, Brick chain filtrations. A report, arXiv:2411.18427v4,
  local source/bricks5.tex: abstract 108 onward works over artin algebras
  and defines bricks by division endomorphism rings.
  Theorem 2.7, 380--395 gives a cover label
  B in U with L=U intersect left-perp(B), for L<U.
  Section 11.1(2), 1605--1609 identifies maximal torsion chains with
  complete brick chains, and Theorem 11.2, 1624--1655 gives the induced
  finite brick-chain filtration of each module.
- Ringel, same source, 10.4(a) and its proof, 1539--1565:
  restriction to direct summands preserves the type after deleting zero
  steps; the proof identifies the restricted factors as summands in Filt(Bi).
  Section 1.3(4), 243--249 gives duality and reversal of the type.

These statements were read in the versioned local TeX sources. The
finite-dimensional case is within Ringel's artin-algebra scope; switching
left/right modules is handled by A^op. No assertion about a tau-tilting-finite
maximal chain is being substituted for the arbitrary-chain statement.

## 1. Detection, including the chain-through-tors(V) step

For a solid V<=X, put C=tors(V). Then t_C(X)=V: C contains V and is
contained in left-perp(X/V). Choose a maximal chain of torsion classes
containing C, by Zorn in a fixed small skeleton. It is a complete chain
in Ringel's refinement sense. Its neighboring pairs are genuine covers
in tors A, since an intermediate torsion class could otherwise be inserted.

For each such cover L<U with label B, Theorem 2.7 gives
B in U and Hom(L,B)=0. Since C lies on this chain, exactly one of the
following holds:

    U<=C: B belongs to C;
    C<=L: B belongs to C-perp.

There is no cover straddling C. The labels of the first kind precede
those of the second kind in the associated complete brick chain.

Apply Theorem 11.2 to X. In its finite induced filtration, the initial
labels lying below the cutoff C build a term W in C, while all remaining
labels lie in C-perp and build X/W in C-perp. The torsion-pair
characterization therefore gives W=t_C(X)=V as an ACTUAL submodule.

Let c_V be those initial labels. They are a finite subset of b(X), lie
in tors(V), and build V by extensions. Hence

    tors(c_V)=tors(V),   V in T iff c_V is contained in T.        (1)

In particular, the two inclusions of torsion classes needed for this
equality do not follow from an arbitrary filtration of V; the cutoff
argument supplies the otherwise missing inclusion of its labels in tors(V).

The actual t_T(X) is the greatest solid submodule of X that belongs to T.
By (1), T intersect b(X) determines it monotonically:

    T intersect b(X) subset U intersect b(X)
       implies t_T(X) <= t_U(X).                               (2)

This is detection of actual submodules, not merely dimension vectors
or isomorphism classes.

For the dual statement set F=T-perp and D=Hom_k(-,k).
DF is a torsion class of right A^op-modules, and

    t_(DF)(DX) = D(X/t_T(X)),

viewed as the annihilator of t_T(X) inside DX. Ringel's duality gives
b(DX)={DB:B in b(X)}. Applying (2) over A^op proves that
F intersect b(X) determines t_T(X) antitonically. In particular equality
of either membership restriction gives equality of the actual parts.

## 2. Direct sums and the finite recursive brick closure

For X=X1 direct-sum ... direct-sum Xm, apply Ringel 10.4(a) to any
brick-chain filtration of X. Every nonzero factor of the original
filtration has a nonzero restriction to at least one summand. The proof
of 10.4(a) places that restricted factor in Filt(B) with the SAME label B.
After deleting zero factors, B occurs in that summand's filtration. Thus

    b(X) subset union_i b(Xi).                                 (3)

Only this direction is used. Filtrations of separate summands need not
combine to a filtration of their sum.

Starting from the finite set b(M), repeatedly adjoin b(B) for each brick
B already included, choosing one representative per isomorphism class.
If C in b(B) is not isomorphic to B, then length(C)<length(B).
Indeed a nonzero factor in Filt(C) has length at least length(C);
equality with length(B) forces that factor to be all of B and to have
exactly one C-factor, so B is isomorphic to C.

Each vertex has finitely many children by Enomoto's theorem. Induction
on composition length makes its descendant set finite. The finite union
of the descendant sets of the finitely many initial bricks is therefore
a finite set S, closed under B -> b(B). This is finite branching PLUS
strict descent, not the false assertion that bounded-length bricks are
finite in number. All B in S have length(B)<=length(M).

Set G=direct-sum_(B in S) B and N=M direct-sum G. By (3),

    b(N) subset b(M) union union_(B in S) b(B) subset S.         (4)

## 3. Complete congruence, order, and finiteness

Put R_T=T intersect S and F_T=T-perp intersect S.
The detection lemma for N and (4), followed by full and zero tests on
the distinguished B-summands, gives

    q_N(T)=q_N(U) iff R_T=R_U iff F_T=F_U,                      (5)
    q_N(T)<=q_N(U) iff R_T subset R_U.                         (6)

For clarity: q equality implies equality of both restrictions because
t_T(B)=B detects B in T and t_T(B)=0 detects B in T-perp.
Conversely each restriction determines q by detection. The reverse
implication in (6) uses monotone detection; the forward one uses full
summand tests.

For arbitrary families of torsion classes, including empty families,

    R_(meet_i T_i)=intersection_i R_Ti,
    F_(join_i T_i)=intersection_i F_Ti.

Thus (5) makes equality of q-values a COMPLETE lattice congruence.
By (6), the actual-submodule order agrees with the quotient order:
R_T subset R_U iff R_(T meet U)=R_T.
Every solid submodule of N equals t_(tors V)(N), so q is onto Sol(N).
There are at most 2^|S| values. This proves the statement, including
finiteness and both arbitrary operations. Projection to the original
M-summand retains t_T(M).

## Status and morning synthesis

- Reliable anchor: the existential finite-G core already received dot's
  reported bounded independent no-gap check. Its exact scope is recorded
  in the earlier core-proof note.
- Brick strengthening: the source-grounded check above finds no gap and
  supplies the missing explicit cutoff argument. It works over ANY field.
  Evidence remains proved/agent; this is not an additional independent
  external audit. No enumeration or new computation was used.
- The separate forcing consequences, general quotient cofinality arguments,
  canonical-quotient description, and nonrealizability examples were not
  re-audited here. Their recorded proved/agent status is unchanged.
- Still open: whether every canonical quotient preserving a given M has
  exact realization by M plus finitely many compatible summands. A finite
  completion may be a strictly finer quotient. The strengthening above
  does not close that gap.
- Discarded shortcuts: all-retained-brick canonical realization,
  one-sided replacement generators, and necessary two-sided generator
  tests have recorded counterexamples, without new independent review
  here. Ext iteration, waist, and the recent ideal-quotient direction
  supply known-theory explanations or obstructions, not a new headline.
- Novelty: finite adaptive completion is the candidate contribution;
  the owner's finiteness theorem and Ringel's filtration machinery are
  inputs. Publication priority remains unverified.

## Canonical implications

Clarify the arbitrary-field scope of Claim 26's finite brick completion
and separation/inverse-limit part. Keep its unreviewed cofinality/forcing
package within the previously stated algebraically closed scope.
Add this evidence and the precise review boundary; do not promote the
whole claim to independently audited or change any manuscript.
