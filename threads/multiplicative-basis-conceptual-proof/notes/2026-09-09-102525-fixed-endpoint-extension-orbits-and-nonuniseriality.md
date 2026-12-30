Date: 2026-09-09T10:25:25+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# Extension orbits for Hom-separated indecomposable endpoints

All modules are nonzero finite-dimensional right modules
unless a zero module is explicitly allowed. Let A be a finite-dimensional
algebra over an algebraically closed field k of arbitrary characteristic.
Let U,V be indecomposable with Hom_A(U,V)=0, and put R=End(U), S=End(V),
E=Ext_A^1(V,U), Lambda=R tensor S^op. The residue fields of R,S are k.
Write J_R,J_S,J_Lambda for their radicals. The equality
J_Lambda E=J_R E+E J_S follows because the sum of the endpoint radical
ideals in Lambda is nilpotent with quotient k.

## Statement

Every nonzero extension class in E has indecomposable middle term. Two
classes have isomorphic middle terms exactly when they are in the same
orbit for the endpoint unit actions R^times and S^times (using the inverse
on one endpoint in whichever orbit-action convention is chosen).

If E is uniserial as a Lambda-module, it is uniserial on at least one of
its two sides. There are exactly dim_k E+1 isomorphism classes of middle
terms of extensions 0->U->M->V->0, one split and dim_k E nonsplit.

If E is not uniserial, there is an affine k-family of pairwise nonisomorphic
indecomposable such middle terms. Thus nonuniseriality is equivalent to
infinitely many isomorphism classes of middle terms for these fixed endpoints.

## Canonical preservation and indecomposability

For a map h:M->M' between two displayed extensions, its composite from U
to V is zero, so it preserves the designated submodule. If h is an
isomorphism, the same holds for h^(-1); hence its restriction to U and its
quotient map on V are units of R and S. Yoneda compatibility says exactly
that the two extension classes differ by those endpoint units. Conversely
an equality after pushout and pullback by endpoint units supplies an
isomorphism of middle terms. This proves the orbit assertion.

Let h be an idempotent endomorphism of a nonsplit middle term M. Its
restriction and quotient maps are idempotents in R and S. Indecomposability
of U,V makes each either zero or the identity. If they differ, Yoneda
compatibility forces the extension class to be zero, contrary to the
hypothesis. If both are zero, h factors from the quotient V to the
submodule U, and h^2=0; idempotence gives h=0. If both are identities,
apply the same argument to 1-h to get h=1. Thus End(M) has no nontrivial
idempotent, so M is indecomposable.

## A uniserial bimodule is uniserial on one side

Suppose E is nonzero and uniserial as a Lambda-module. The two submodules
J_R E and E J_S are comparable. Their sum is J_Lambda E, so at least one
of them equals J_Lambda E. Assume first J_R E=J_Lambda E; the other case
is symmetric. Then E J_S is contained in J_R E, and multiplication on
the left gives

(J_R^j E) J_S subset J_R^(j+1) E.

Consequently J_Lambda^j E=J_R^j E for every j. Each successive nonzero
quotient has dimension one. This implies uniseriality as a left R-module:
for a nonzero left submodule N, choose j with N subset J_R^j E but
N not subset J_R^(j+1) E. The one-dimensional layer gives
N+J_R^(j+1) E=J_R^j E. Nakayama on J_R^j E/N gives N=J_R^j E.
The zero submodule is also a radical power. Hence all left submodules
form the same chain.

Take any x,y in J_R^j E minus J_R^(j+1) E. Both generate J_R^j E, so
y=r x for some r in R. That r cannot lie in J_R, since then y would lie
in J_R^(j+1) E. As R is local, r is a unit. Thus the left unit group is
transitive on every nonzero layer stratum. Endpoint units preserve all
Lambda radical powers, so different strata cannot merge under their
combined action. There are dim_k E nonzero strata, plus the zero orbit.
The orbit assertion proves the exact middle-term count. E=0 gives just
the split middle term and is covered by the same formula.

There is also a useful numerical sufficient test. A nonzero uniserial E
is cyclic on its uniserial side, so

dim_k E <= max(dim_k R,dim_k S).

Consequently dim Ext_A^1(V,U)>max(dim End(U),dim End(V)) implies
nonuniseriality and gives the extension families. This is a sufficient
test, not an equivalent replacement for the subbimodule condition.

## The infinite alternative and its scope

The [elementary subbimodule extension construction](2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md)
shows that a nonuniserial E has a stable radical power with at least two
independent generators. Choosing two representatives e_1,e_2 gives
middle terms for e_1+lambda e_2, lambda in k, which are pairwise
nonisomorphic and indecomposable. This proves the other half of the dichotomy.

The assertion is about one fixed pair with one-sided Hom vanishing. It
neither provides that pair for an arbitrary representation-infinite algebra
nor proves an infinite family exists in bounded dimension before a pair is
found. Applied to the finite-quotient reduction in claim 52, it identifies
the remaining task: replace the decomposable quotient-module and semisimple
kernel endpoints by one indecomposable pair with Hom(U,V)=0 while retaining
infinitely many middle terms. Such compression has not been proved here.
No no-gap, BT, normalization, or covering theorem is an input.

## Canonical implications

This supplies a bounded positive result for the active detection program.
The universal nonuniserial-extension detection assertion remains open.
The [independent audit](2026-09-09-102525-independent-audit-of-extension-orbit-dichotomy.md) checks this result in all
characteristics. Parameter families are not a consecutive-length theorem.
