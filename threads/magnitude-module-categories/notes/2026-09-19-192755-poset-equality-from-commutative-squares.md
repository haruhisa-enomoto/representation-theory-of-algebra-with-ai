# Equality in the poset estimate from commutative squares

Date: 2026-09-19T19:27:55+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

## Replacement and retained inputs

The equality implication in the intrinsic poset estimate has a shorter
proof. Two commutative squares force two distinct objects to have the same
AR translate, which is impossible. This replaces the explicit
two-dimensional representation with three distinguished lines in Step 2 of
manuscript Proposition `prop:intrinsic`.

Retain the established setting D=(mod A)/[mod B], with A directed and
representation-finite over an algebraically closed field k, e primitive,
and B=A/AeA. The inputs are:

* the equivalence D ~= T-Sp for a finite poset T;
* the pure grading gr on indecomposables: arrows raise grade by one,
  nonzero maps between distinct indecomposables have positive degree equal
  to the grade difference, and gr(tau Y)=gr(Y)-2 when tau Y is nonzero;
* the right tau-sequences and injectivity of the partial translation tau;
* the slice count epsilon(D)=L-|T|, where L=gr(I), the source P has
  grade zero, and P=K_empty, I=K_T.

Here K_U is the one-dimensional T-space supported on an upward-closed
subset U. A nonzero map K_U -> K_V exists exactly when U is contained in V;
it is the identity on the total space k after normalization.

These are precisely the inputs established before the manuscript's
intrinsic inequality. No further realization or literature theorem is used
in the replacement of Step 2.

## 1. Equality fixes the grades of all one-dimensional objects

Put m=|T|. For any upward-closed U, extend it in both directions to a chain
of upward-closed subsets from the empty set to T, adding one element at a
time. The corresponding maps between K-objects are nonzero and radical.
Their grade increases are positive integers, so

    gr(K_U) >= |U|,       L-gr(K_U) >= m-|U|.               (1.1)

This proves L>=m and hence epsilon(D)>=0. If epsilon(D)=0, both
inequalities in (1.1) are equalities:

    gr(K_U)=|U| for every upward-closed U.                 (1.2)

In particular, every inclusion K_U -> K_(U union {t}) between distinct
upward-closed supports is irreducible. It has degree one by (1.2), whereas
every radical-square map has degree at least two.

This formulation does not require introducing radical depth or retaining
the stronger formula expressing epsilon as a sum of depths along a chain.
That formula and its precise per-step antichain criterion remain valid in
the earlier [intrinsic-term note](2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md).

## 2. A commutative square identifies the translate of its top

Consider a commutative square in D whose four maps are irreducible:

    X --a--> V
    |        |
    c        b
    v        v
    W --d--> Y,       ba=dc,       V not isomorphic to W.

Then tau Y is isomorphic to X.

To prove this, choose the minimal right almost split map g:theta Y -> Y
with b and d among its components. This is possible because these
irreducibles belong to distinct indecomposable summands; extend their
classes to the incoming irreducible bases. In the application below the
two Hom spaces are already one-dimensional, so only rescaling the
components is needed.

The tuple z:X -> theta Y with components a and -c in these two occurrences
and zero in the others is nonzero and satisfies gz=0. The weak kernel in
the right tau-sequence makes z factor through tau Y. Thus tau Y is
nonzero and Hom_D(X,tau Y) is nonzero. Both objects have grade gr(Y)-2.
Distinct indecomposables of the same grade have no nonzero maps between
them, so X is isomorphic to tau Y.

Equivalently, in the quadratic mesh presentation the two distinct paths
give a nonzero degree-two relation from X to Y, which can occur only in
the mesh beginning at X=tau Y. The weak-kernel proof above does not require
a separate calculation in the path ideal. Both proofs work in every
characteristic.

## 3. Two squares exclude a three-element antichain

Assume epsilon(D)=0. Suppose that a,b,c are pairwise incomparable in T,
and put

    U = {s in T : a<s or b<s or c<s}.

This is upward-closed and contains none of a,b,c. Moreover U union S is
upward-closed for every subset S of {a,b,c}. Consequently the K-objects
for these supports contain the following two squares:

    K_U -> K_(U+a) -> K_(U+a+b),
    K_U -> K_(U+b) -> K_(U+a+b);

    K_U -> K_(U+a) -> K_(U+a+c),
    K_U -> K_(U+c) -> K_(U+a+c).

Here U+a abbreviates U union {a}, and similarly for the other labels.
All arrows are irreducible by (1.2). Both squares commute, since each
map is the identity on the total space k. Section 2 gives

    tau K_(U+a+b) = K_U = tau K_(U+a+c).

The two upper objects are distinct. This contradicts injectivity of tau
on the non-tau-projectives. Therefore T has no three-element antichain.

Finish with the existing Step 3 of the manuscript: by Dilworth's theorem,
T is the union of at most two chains. The corresponding two filtrations of
any T-space admit a common adapted basis, so the T-space is a direct sum
of one-dimensional objects. Every indecomposable of D therefore has total
dimension one, which is [X:E] for the corresponding surviving A-module X.

The desired implication epsilon(D)=0 => [X:E]=1 follows without
constructing any higher-dimensional T-space or checking a piecewise
assignment of its subspaces.

## Canonical implications

This is a proof-internal replacement for the equality implication used in
Claims 3, 9, and 21. It keeps the poset realization, grading, slice count,
and final two-filtration decomposition. It does not prove the stronger
per-step radical-depth criterion recorded in Claim 3; that statement keeps
its earlier proof. It also makes no change to the relative almost split
sequence comparison used in Ext compensation.

The comparison manuscript is `paper/magnitude-conjecture/main.tex`, source
blob `b8bae236f92b9bdf02568ed76c01cfe2dbef4bf8`. The live manuscript,
frozen F1, and Lean source are not edited. Status remains proved/agent,
independent mathematical audit is pending, and no data output is produced.
