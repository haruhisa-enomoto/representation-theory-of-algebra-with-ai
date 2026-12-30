# Global fiber endpoints: automatic local realizations and the remaining gap

Date: 2026-10-03T04:38:44+09:00
Agent: Codex; runtime model and reasoning settings unchanged
Status: proved/agent for the deductions below from the specified standard
sources and the finite-completion theorem. No independent review or novelty
claim. Existing counterexamples are used at their recorded agent-only status.

## Outcome

Endpoint principality supplies no obstruction to realizing Q(M):
EVERY finite complete quotient of tors A has the required finite endpoint
generators, and EACH of its fibers separately is a torsion-part fiber of
a finite module. Its bottom and top fibers are simultaneously realized
by the sum of its retained simple modules.

For Q(M), these extreme fibers depend only on the simple composition
factors of M. Appending those simples is compatible and matches both
extreme fibers. The difficulty is entirely in making the interior
fiber cuts coexist in one compatible module.

The endpoint construction also gives a short arbitrary-field proof of
finite-quotient cofinality, without the forcing-label argument. It does
not give an exact realization of the original quotient.

## Setup and source comparison

Let k be any field, A a finite-dimensional unital k-algebra, and
L=tors A for finite-dimensional RIGHT A-modules.
Let q:L -> Q be a surjective complete lattice homomorphism with Q finite,
preserving empty as well as nonempty joins and meets. Write

    q^(-1)(c)=[a_c,b_c],   a_c=meet q^(-1)(c), b_c=join q^(-1)(c).

Completeness puts both endpoints in their fiber. They satisfy

    a_c <= T iff c <= q(T),     T <= b_c iff q(T) <= c.         (1)

For example, if c<=q(T), then q(a_c meet T)=c, so minimality of a_c
forces a_c<=T. The dual argument proves the second equivalence.

Primary sources checked in the existing versioned TeX:
- Demonet--Iyama--Reading--Reiten--Thomas, Lattice theory of torsion
  classes, arXiv:1711.01785v4, source/arxiv-source.tex.
  The arbitrary-field/left-module convention is at line 391; use A^op.
  Proposition labelled compacttors, 1398--1415, identifies compact
  elements with tors(X) and cocompact elements with left-perp(Y).
  The simple-labelled bottom/top covers and their common contraction
  behavior are in Proposition feq and Proposition topbottomlatsimpleforce,
  1600--1653.
- Adachi--Iyama--Reiten, tau-tilting theory, arXiv:1210.1036v4,
  source/TAUTILTING5.tex, Proposition basics, 388--403:
  in its stated setting, functorial finiteness is equivalent to T=Fac X
  and, dually, F=Sub Y. This is stronger than torsion/extension generation.
- Ringel, Brick chain filtrations. A report, arXiv:2411.18427v4,
  source/bricks5.tex, Section 2.11, especially 527--560:
  tors(R) for a simple regular Kronecker module is finitely torsion-generated
  but not functorially finite. It has infinitely many upper neighbors,
  unlike the functorially finite classes in that example.
- Enomoto, arXiv:2609.10217v2, source/main.tex 340--395:
  the actual torsion-part fiber for R<=N is
  [tors(R),left-perp(N/R)] when R is solid.

None of these standard results is claimed as a new contribution.

## 1. Every fiber has finite endpoint generators

Every a_c is compact. Indeed, if a_c<=join_i T_i, (1) gives
c<=join_i q(T_i). Since Q is finite, finitely many of these values
already have a join above c. Applying (1) back gives a_c<=join over
that finite subfamily. The dual argument makes b_c cocompact.

The DIRRT compactness characterization therefore gives finite modules
U_c,V_c with

    a_c=tors(U_c),        b_c=left-perp(V_c).                  (2)

No functorial-finiteness hypothesis has entered. This is automatic for
ANY finite complete quotient, not special to a module evaluation or
a canonical syntactic quotient.

Since a_c<=b_c, Hom(U_c,V_c)=0. Set

    H_c=U_c direct-sum V_c,    R_c=U_c <= H_c.

This is a solid direct summand, and the torsion-part characterization gives

    t_T(H_c)=R_c iff U_c in T and V_c in T-perp
                 iff a_c<=T<=b_c
                 iff q(T)=c.                                (3)

Thus every individual fiber is exactly one ordinary module-observation
fiber, with a SPLIT short exact sequence. There is not even a local
extension-existence obstruction.

Taking H=direct-sum_c H_c makes E_H contained in ker(q):
equal H-parts imply equality at the H_c-coordinate corresponding to
q(T), hence (3) puts the other input in the same q-fiber.
However H_c can vary on the OTHER fibers, so H need not be compatible.
This is the precise place where individual endpoint realization fails
to assemble into exact global realization.

Completing H by the verified finite-brick completion theorem produces
a finite complete module-evaluation quotient finer than q. Consequently:

    Every finite complete quotient of tors A factors through a finite
    module-evaluation quotient, over ANY field.

This recovers the already recorded cofinality conclusion with a short
proof independent of retained-brick forcing and extends its retained
catalog scope beyond algebraically closed fields. It is still a
refinement theorem, not exact realization.

## 2. Bottom and top fibers depend only on retained simples

Let S1,...,Sn be the simple modules. Put

    A_i=tors(S_i)=Filt(S_i),    C_i=left-perp(S_i).

DIRRT identifies A_i>0 and 1>C_i as covers labelled by the same simple.
They are contracted together by any lattice congruence. Let I be the
indices of the uncontracted simple labels, and set S_I=direct-sum_(i in I) S_i.
The case I empty means the one-element quotient and S_I=0.

Since 1=join_i A_i and killed A_i have q-value zero,
q(join_(i in I) A_i)=1. If q(T)=1, then for each i in I,

    q(A_i meet T)=q(A_i)>0.

As A_i is an atom, A_i<=T. Therefore the bottom of the top fiber is

    a_1=join_(i in I) A_i=Serre(S_I).                         (4)

Dually, 0=meet_i C_i, and the killed C_i have q-value one.
For q(T)=0 and i in I, q(T join C_i)=q(C_i)<1; since C_i is a
coatom, T<=C_i. Thus

    b_0=meet_(i in I) C_i=left-perp(S_I).                     (5)

Here Serre(S_I) consists of the modules whose composition factors
belong to I. In particular b_0-perp is that same Serre subcategory.

Each S_i with i in I is compatible with q: membership S_i in T is
equivalent to q(A_i)<=q(T), by the same atom argument. Hence S_I
is compatible. Moreover

    t_T(S_I)=0   iff T<=b_0,
    t_T(S_I)=S_I iff a_1<=T.                                 (6)

So a single semisimple module ALWAYS matches both extreme fibers,
even for a nonrealizable finite complete quotient.

For any exact realizing module N, (4)--(6) require its composition
factors to lie in I and every S_i in I to occur in BOTH top(N) and
soc(N). Conversely those conditions give exactly the required extreme
fibers: tors(N)=F(N)=Serre(S_I). They do not control interior fibers.

## 3. The canonical quotient has no extra extreme-fiber obstruction

For Q(M), the set I is exactly the simple composition-factor support of M.

One inclusion follows from (4): a_1 has q-value one, so its M-part is M.
Thus M belongs to Serre(S_I), and support(M) is contained in I.

For the reverse inclusion, let C=Serre(support(M)). Restriction
T -> T intersect C is a complete lattice quotient preserving e_M.
This can be seen without a new classification: C is closed under
submodules, quotients and extensions; a filtration of an object in C
has all its factors in C, so the restriction commutes with joins as
well as intersections. Torsion classes of C are also torsion classes
of mod A, giving surjectivity. Submodules of M all lie in C, so the
restriction determines its actual torsion part.

By the universal property of sigma_M, this restriction's congruence
is contained in sigma_M. It kills every simple outside support(M);
hence so does sigma_M. This proves the reverse inclusion.

It follows that M+S_I is compatible and already matches Q(M)'s
bottom and top fibers. If M has full simple support, those fibers
are the singleton classes {0} and {mod A}. They impose no further
restriction on the interior geometry.

## 4. Tests against the existing examples

The previously recorded eight-dimensional example has a realizable
nine-element source quotient and a nonrealizable eight-element further
quotient. BOTH retain Sa and Sb, so (4)--(6) give identical extreme
fibers {0} and {mod A} for the two maps on the SAME torsion lattice.
Sa+Sb realizes both extreme fibers in either case. Every interior
fiber of either quotient also admits (3).
Reference: 2026-10-02-212458-nonrealizable-finite-torsion-quotient.md.
The nine-/eight-element constructions and the all-module impossibility
argument retain their recorded agent-only status; this is a deduction
from them, not a new independent audit or computation.

The eleven-dimensional canonical example retains an incompatible brick B.
At the retained join-irreducible's fiber the lower endpoint is tors(B),
so B is a perfectly valid choice of U_c in (2). The resulting split
H_c=B+V_c is nonetheless incompatible on another fiber, since its
B-summand changes there. Thus the natural pointwise construction fails
even in an example whose canonical quotient DOES have an exact realization.
Reference: 2026-10-03-005256-canonical-quotients-can-require-nonbrick-tests.md.

Requiring the endpoint generators themselves to be compatible would not
be a necessary repair. In the recorded symmetric fifteen-dimensional
canonical example, a retained B has no compatible generator of tors(B)
or F(B), yet an exact realizing module exists. Its intermediate cuts
need not themselves be compatible modules.
Reference: 2026-10-03-015236-two-sided-compatible-generators-can-fail.md.
That result is used only at its existing proved/agent status. The failed
one-/two-sided generator routes are not being reopened.

## 5. Why standard approximation theory does not finish the construction

A torsion class always has the right approximation t_T(X)->X, and its
torsion-free class the dual left approximation. Those maps are precisely
the standard torsion sequence; their existence does not imply that their
terms stay compatible with q.

Functorial finiteness would require stronger finite quotient-generation,
T=Fac X, not merely T=tors(X). It cannot be imposed as a necessary
property of the endpoints of a module-evaluation quotient.

For a direct check of that scope, work over the complex Kronecker algebra
and take a simple regular R. Use any finite completion N containing R as
a direct summand. Let c=q_N(tors R). If a_c is the least class in that
fiber, then a_c<=tors R. Its R-summand has full torsion part, so R belongs
to a_c and hence tors R<=a_c. Thus

    a_c=tors R.

Ringel's Section 2.11 shows this endpoint is not functorially finite.
It occurs in a genuine finite module-evaluation quotient. Therefore
support-tau-tilting or approximation results assuming functorial finiteness
cannot be applied universally here. No new Kronecker enumeration is needed.

## What remains genuinely unresolved

The global realization problem asks for the endpoint pairs (a_c,b_c)
to come from submodules of ONE finite compatible N:
the submodule at c must torsion-generate a_c and its complementary
quotient must have left Hom-perpendicular b_c. Such cuts must coexist
and give the same module value throughout each entire fiber.

Sections 1--3 solve all pointwise endpoint-existence and extreme-fiber
questions automatically, even for known nonrealizable quotients.
Neither principality nor finite approximation rhetoric addresses the
simultaneous compatibility. Canonicality gives a maximal lattice
congruence preserving M; it does not, by itself, supply the required
common module or preserve compatibility under taking the needed cuts.

The present evidence therefore does not decide whether every Q(M) is
exactly module-realizable. Further useful insight would have to control
relations between several INTERIOR fiber cuts in a common module, or
produce a canonicality-specific obstruction to that common realization.
Repeating individual endpoint or generator calculations will not decide
the question. No new sufficient-condition campaign is proposed.

## Canonical implications and verification

Retain the global endpoint conclusions as a boundary and supporting
proof, not a new headline theorem. Update Claim 26's cofinality part to
the arbitrary-field scope justified here; leave the forcing statement's
retained field scope and evidence unchanged. No manuscript is edited.

Verification: the displayed abstract proofs, exact primary-source
comparisons, and deductions from already recorded examples with their
provenance preserved. There was no new algebra enumeration, computation
worker, dataset, external audit, or runtime-setting change.
