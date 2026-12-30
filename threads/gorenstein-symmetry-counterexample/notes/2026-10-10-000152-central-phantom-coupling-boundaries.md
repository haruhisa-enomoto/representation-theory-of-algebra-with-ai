# Central couplings on a phantom category

Date: 2026-10-10T00:01:52+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let E be a smooth proper dg algebra over a field and let P=Perf(E). Write
S=DE tensor_E^L - for its Serre autoequivalence. Assume HH_*(E)=0 and
P is nonzero. All transformations below are enhanced transformations,
represented by derived bimodule maps; no assertion about arbitrary
non-enhanced transformations of triangulated functors is needed.

## Consecutive Serre powers do not couple

Tensor-Hom duality gives

    RHom_(E^e)(E,DE) = D(E tensor_(E^e)^L E).

The right side is acyclic by HH_*(E)=0. Consequently
Hom_(D(E^e))(E,DE[n])=0 for every integer n. Since the Serre bimodule
is invertible for convolution, cancellation gives

    Hom(S^a,S^(a+1)[n])=0

for all integers a,n. Thus a cone formed from an enhanced map between
these consecutive powers is split. This does not exclude maps between
more distant powers, maps in the reverse direction, or maps involving
other kernels.

## Positive central cones are conservative

Smoothness and properness imply that the graded vector space HH^*(E)
is finite-dimensional: E is perfect over E^e and E has finite total
cohomology. For eta in HH^d(E), d>0, sufficiently large powers eta^r
therefore vanish. Let C_eta be the endofunctor represented by the cone
of eta:E -> E[d]. If C_eta(X)=0, then eta_X:X -> X[d] is an
isomorphism. Its r-fold composite is both an isomorphism and the zero
map, so X=0. Hence C_eta is conservative. The same reasoning applies
to any nonzero degree d, but positive degree is the intended application.
Taking right adjoints gives a triangle C_eta^R -> [-d] -> Id. The
last map is the adjoint mate of eta; its iterated shifted composition
is zero because it is the mate of eta^r. The identical argument shows
that C_eta^R is conservative as well.

For the rational Liu-Shen phantom, HH^p(E)=0 outside 0<=p<=5, so
eta^r=0 whenever rd>5. This source-specific bound is read from
arXiv:2609.27191v1, source/draft5.tex lines1082-1088 and1160-1164.

## Consequence for the actual adjunction test

For any exact conservative functor F with right adjoint G, suppose
F^a epsilon:F^(a+1)G -> F^a is an isomorphism, where epsilon:FG->Id
is the actual counit. Since F^a is conservative, epsilon is an
isomorphism. The triangle identity then makes F eta an isomorphism,
where eta:Id->GF is the actual unit. Conservativity of F makes eta
an isomorphism too. Thus F is an equivalence, and both adjunction tests
hold already with exponent0. Dually, the eventual unit condition has
the same conclusion when G is conservative.

In particular a central cone C_eta cannot supply one finite adjunction
test and failure of the other. This conclusion does not claim that every
C_eta is an equivalence: if it is not, its eventual counit fails.

These are boundaries for elementary couplings. They impose no
restriction on general nonsplit perfect kernels acting inside P.

## Canonical implications

Elementary central cones and consecutive-Serre maps do not supply the
missing asymmetric phantom return. General coupled kernels remain open.
