# A uniserial extension for every incompatible switch

Date: 2026-12-16T15:54:41+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use a switch in the [three-chain situation](2026-12-16-154702-unimodular-switches-and-the-two-boundary-weights-at-each-run.md)
over ℂ. We recall just the data needed here. Three consecutive
negatives R,U,L in the tail of the embedding chain have sequences

    0 → R → U → A → 0,            0 → U → L → P → 0.

The negative U is orthogonal to its longest positive neighbor D.
The positive labels D,A are orthogonal too. In the weight basis
h,g,x dual to D,A,−U, both h,g are nonnegative throughout t,
and the g-semistable category is W=Filt(U,D). The classes satisfy
P=D+aU for a nonnegative integer a and L=D+(a+1)U.
The three labels D,A,U[1] satisfy the signed basis test. In
particular Hom(U,A) has dimension one.

## Result

Suppose the two presiltings for h and g are incompatible.
Then there is a brick S orthogonal to U at the weight h+g, and
an integer c≥a+2, with

    [S] = [D]+c[U]−[A].

In W there is a uniserial module X of class D+cU with top D
and remaining factors U. There are exact sequences

    0 → S → X → A → 0,          0 → R → S → X/soc_W X → 0.

The map to A is already onto from the simple W-socle U.
Write M_j for the uniserial quotient of X in W of class D+jU,
0≤j≤c. Thus M₀=D, M_a=P and M_(a+1)=L. For 0≤j<c,

    dim Ext¹(M_j,U)=1.

Write T(Y) for the space of infinitesimal trace forms of
self-extensions of a brick Y. Then

    T(U) ∩ T(M_j) ≠ 0         for 1≤j<c,
    T(U) ∩ T(R) ∩ T(M_(c−1)) ≠ 0.

In particular, if any of R,U,L is rigid, h,g are compatible.
If dim Ext¹(U,U)=1, incompatibility requires a common nonzero
trace on R,U and every M_j with 1≤j<c. No equality between
the trace lines of different successive layers is assumed
when that dimension is larger.

## The mediant

Put u=h+g. It is strictly positive on nonzero t-objects, since
a class in their joint kernel would be proportional to U,
contrary to the two signs and ordinary length. Hence every
u-semistable object belongs to f, by taking its torsion radical.
The negative label U is stable by its proper quotient test.

We detail the argument with units from the
[three-column calculation](2026-12-12-080216-repeated-three-object-chains-with-a-nonzero-outer-shifted-hom.md#the-directions-on-a-two-generator-face).
Incompatibility makes u an indecomposable ray. In fact any compatible
decomposition has nonnegative integral coordinates in the signed
basis, by the vanishings at u, so a proper decomposition would
give compatibility of h,g. The u-semistable category has two
simples, U and another S. The two positive bricks D,A have
u-value one and strictly positive u-value on all nonzero quotients.
By the [unit correspondence](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md#the-bricks-of-weight-one)
they correspond to incomparable subobjects Z_D,Z_A of the
semistable middle. Their intersection Z gives nonzero factors

    E = Z_D/Z,              H = Z_A/Z,            [H]−[E] = [D]−[A].

These two factors have disjoint composition supports since their
direct sum is a subquotient of a module with finite subobject
lattice. Otherwise there would be a subquotient containing the
direct sum of two copies of a simple. Also E,H are uniserial in
this category, since each has just one type of simple factor and
no subquotient with two simple summands. Exactly one has factors
U. It has to be E. Indeed a subobject U of H would give a nonzero
map U→D by the inclusion into the largest semistable subobject
of D in the larger completion heart. Such a map is forbidden by
orthogonality. This uses only nonvanishing of the ordinary map,
not that this inclusion in the heart would give an ordinary
injection. Now h[H]=1 forces H=S and E has c≥1 factors U,
proving the class formula.

## The two ordinary quotients

The unit for Z is ordinary since Z⊂Z_A. Denote it X.
The unit presentations [Z→B₀] using the complementary brick B₀
give surjections X→D,A with ordinary kernels E,S respectively.
In particular X belongs to W by extension closure there, as does
E. On E its uniserial filtration by U is still the unique
composition series in W: every W-subobject has factors U and so
is also an object and subobject in the u-semistable category.
There is no nonzero map X→U since Hom(S,U)=Hom(A,U)=0. Thus
every proper W-subobject of X lies in E, proving uniseriality
and the top assertion in W.

The restriction to soc_W X=U of the map to A cannot vanish
because Hom(U,S)=0. It gives the stated projection up to scalar,
so the second sequence follows. A shortest nonzero f-quotient of
S is a negative label. It cannot be a label embedding in U since
Hom(S,U)=0. Thus it is at least as long as L, by the chain test
including the fact that all earlier exceptions embed in U on
this tail. Now

    ℓ(D)+cℓ(U)−ℓ(A) = ℓ(S) ≥ ℓ(L) = ℓ(D)+(a+1)ℓ(U),

so c≥a+2.

## Extensions and traces

Each M_j is a brick. A proper image of an endomorphism has only
U-factors, impossible for any nonzero quotient of M_j.
Any nonzero map to M_j from an object of W of the same class
with no quotient U must also be surjective. This gives the
identifications with P,L by the equal-class test. They have no
such quotient since P lies in t and every proper quotient of L
does too.

For j<c the extension given by M_(j+1) stays nonsplit on
pullback to the simple W-socle of M_j. This is an open condition
on classes in Ext¹(M_j,U), computed inside W by extension closure.
For any such class, the kernel meets every nonzero subobject of
the middle in W, since otherwise the restriction to the socle
would split. Thus the middle is uniserial. All such middles are
isomorphic by the same equal-class argument. An isomorphism
preserves the socle and induces scalars after identification of
the brick quotients. This proves the one-dimensional assertion.

For 1≤j<c pull back the extension along the socle U→M_j and
push out along the same map. The resulting self-extensions have
the same trace by cyclicity of matrix trace applied to the
off-diagonal derivations. This trace is nonzero by nonsplitting
on pullback and [trace injectivity](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#simultaneous-self-extension-traces).
For j=c−1 the pullback is the bottom two U-factors of X.
The projection U→A extends over them. Thus the self-extension
class on U is pushed out from Ext¹(U,R) by the inclusion R→U.
Pulling this last class back along that inclusion gives a
self-extension of R with the same nonzero trace. This finishes
the proof.

These tests restrict the upper wall at every switch in an
eventual triangle tail. They do not give compatibility of all
upper boundary pairs.
