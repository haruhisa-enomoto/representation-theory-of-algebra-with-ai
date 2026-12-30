# Open section orbits force finite graph algebras

Date: 2026-09-23T09:38:31+09:00
Agent: /root
Status: proved/agent

## Result and scope

The infinite homogeneous augmentation construction has no bicompact
completion retaining its augmentation brick, for any finitely presented
connected graded input generated in degree one. No noetherian, polynomial
identity, domain, or characteristic hypothesis on that input is needed.
The two localized singular elliptic encodings of dimensions 37 and 36
are excluded too, on both canonical boundaries and in every dimension.

The new argument also strengthens the complete-model obstruction of
Claim 130. It uses the embedding of the varying Hom functor in a fixed
finite-dimensional representation. An arbitrary action by matrices over
the completed ring, such as the square-zero matrix of Claim 131, does
not by itself have that extra structure.

This closes the augmentation construction family. Other labels and
other finite-dimensional algebras remain possible. None of the eight
full campaign nodes is settled.

## Setup and theorem

Let k be algebraically closed, of arbitrary characteristic, and let A
be a finite-dimensional basic algebra with a loopless source vertex 1.
Let B=P_1/K be a brick with dim B_1=1, put

    P=P_1, R=rad P, V=rad B,

and let C be the algebra deleting vertex 1. Suppose Filt_A(B) is
k-linearly and exactly equivalent to finite-length continuous right
modules over a separated, radical-adically complete local k-algebra
Lambda, with residue k and finite-dimensional radical quotients. Write
m=rad Lambda. Let U be a brick with an open A-orbit and

    Hom_A(B,U)=Ext_A^1(B,U)=0.                              (1)

Put

    L=U|_C, E=End_C(L), J=Hom_C(R,L),
    H=Hom_C(K,L), W=Hom_C(V,L), h=dim H, w=dim W.

For q:K->V let i_q:W->H be precomposition, f |-> f q.

**Theorem.** There is a matrix X in Mat_(h by w)(m) such that:

1. The k-span I of its entries satisfies I^2 subset I, dim I<=hw,
   and I^(hw+1)=0.
2. Under Ext_A^1(B,B)=(m/m^2)^*=Hom_C(K,V), its linear coefficient
   along q is i_q, after compatible choices of the fibre bases.
   In particular the map q |-> i_q is the dual of the span of its
   entry classes in m/m^2.
3. If q |-> i_q is injective, then Lambda=k+I is finite-dimensional,
   with dim Lambda<=1+hw and m^(hw+1)=0.
4. If every nilpotent element of Lambda has zero class in m/m^2,
   every i_q is zero. This holds in particular if Lambda has no
   nonzero nilpotents. It also recovers the noetherian finite-global-
   dimension case through the scalar form of Lenzing's theorem.

Consequently, if V is nonzero, every nonzero K->V is epic, and
Lambda is infinite-dimensional, B cannot be a canonical lower label
of a bicompact torsion class. There is a dual assertion for upper
labels. The theorem does not say that one epimorphism K->V alone
forces Lambda finite; injectivity in part 3 is an additional condition.

## The constant representation and its open section orbit

The source calculation in the
[section-space proof](2026-09-23-074148-upper-labels-as-sections-over-three-vertex-tails.md)
identifies U_1 with H and gives an exact sequence of E-modules

    0 -> W --j--> J --pi--> H -> 0,                       (2)

with a k-linear section sigma supplied by U. Relative to
J=W direct-sum sigma(H), the constant E-action has blocks

    a_J = [[A(a), D(a)], [0,Q(a)]],
    D(a)=a_J sigma-sigma a_H in Hom_k(H,W).                (3)

The sections of (2) form an affine space of dimension hw. Two sections
give isomorphic A-modules exactly when they are in one E^x-orbit.
The stabilizer at U is k^x, so an open orbit gives dim E=1+hw.
The kernel of the linear map D is End_A(U)=k. Therefore

    D:E -> Hom_k(H,W) is surjective.                     (4)

The argument uses an ordinary linear map; no reduced representation
scheme is being substituted for its tangent scheme.

## The varying submodule lies inside this fixed representation

Let Phi:fl Lambda -> Filt_A(B) be the equivalence. Choose a natural
identification (Phi N)_1=N. Such an identification exists: over each
finite local quotient, the exact source-fibre functor is tensoring
with a free module of rank one, and its bases lift compatibly through
the radical quotients. This was checked in the
[complete-model proof](2026-09-23-083202-regular-completions-exclude-localized-augmentation-labels.md).

Every Phi N is generated at vertex 1. Indeed this property is preserved
by extensions, using projectivity of P to lift generators. Thus there
is a natural projective-cover evaluation and its kernel:

    0 -> K(N) -> N tensor_k P -> Phi N -> 0.               (5)

Because vertex 1 is a loopless source, the map at that vertex is the
chosen identity. Hence K(N) is supported on C and is contained in
N tensor R. Restriction gives

    0 -> K(N) -> N tensor R -> F(N) -> 0,
    F(N)=(Phi N)|_C.                                      (6)

Condition (1) propagates along B-filtrations, so Hom(Phi N,U) and
Ext^1(Phi N,U) are zero. Applying Hom(-,U) to (5) identifies

    Hom_C(K(N),L)=Hom_k(N,U_1)                            (7)

naturally. Restriction of maps N tensor P->U to N tensor R supplies
a section of the following sequence of functors:

    0 -> Hom_C(F(N),L) -> Hom_k(N,J)
      -> Hom_C(K(N),L) -> 0.                              (8)

The middle functor has the constant E-action on J. The left functor
is naturally Hom_k(N,W), by the source-fibre calculation in the
complete-model proof. Both its action and its inclusion in the middle
functor may vary over Lambda. Importantly, (8) is an embedding in a
fixed E-representation, not merely an abstract E-action on a free
Lambda-module.

Natural maps between the dual-fibre functors are matrices over Lambda:
on a finite quotient this follows by evaluating the dual underlying-
vector-space functor on its regular module; pass compatibly to the
inverse limit. The inclusion in (8) is therefore a matrix

    Gamma: Lambda^w -> Lambda^(w+h)

with constant term column(I_w,0). Its projection onto the first w
coordinates is invertible over Lambda. Change the basis of the domain
by that inverse. The inclusion now has the graph form

    Gamma=column(I_w,X),       X in Mat_(h by w)(m).       (9)

Matrix notation here is for natural operations on the dual-fibre
functors; coefficients need not commute with one another.

## Invariance makes the coefficient span an algebra

E-invariance of the graph (9), together with (3), gives

    Q(a)X=X A(a)+X D(a)X                   for every a in E. (10)

Indeed its induced action on the graph is A(a)+D(a)X. By (4), for
any indices 1<=v<=w and 1<=beta<=h choose a with D(a) the matrix
unit at (v,beta). The (alpha,j) entry of (10) then says

    X_(alpha,v) X_(beta,j)
      = (Q(a)X-X A(a))_(alpha,j).                          (11)

The right side is a k-linear combination of entries of X. This covers
every product of two entries, in the indicated order. Thus their span
I is closed under multiplication and has dimension at most hw.

Since I is contained in m, its powers satisfy I^n subset m^n. The
descending sequence I,I^2,... stabilizes in the finite-dimensional
space I. If its stable term were nonzero, that term would lie in
every m^n, contradicting separatedness. Hence I is nilpotent. Each
nonzero step strictly decreases dimension, giving I^(hw+1)=0.
This proves part 1 without a noetherian hypothesis or a theorem about
arbitrary matrix traces.

## The first-order coefficients and tangent detection

The induced action in (9) is

    beta(a)=A(a)+D(a)X.                                   (12)

For q in Ext_A^1(B,B)=Hom_C(K,V), its length-two extension has tail

    (V direct-sum R)/{(-qz,z):z in K}.

A map from this tail to L is a pair (f,g) with f in W, g in J,
and pi(g)=i_q(f). Writing g=sigma(i_q(f))+j(w') gives the
self-extension cocycle D(a)i_q for the E-module W. On the Lambda
side let eta_q:m/m^2->k denote this extension direction. Specializing
(12) along Lambda->k[epsilon]/epsilon^2 gives the cocycle
D(a)X_q, where X_q is obtained by applying eta_q to the entry
classes of X. The two identifications can differ by a splitting,
which adds an inner cocycle. Their traces therefore agree:

    trace(D(a)X_q)=trace(D(a)i_q)             for all a.    (13)

Surjectivity (4) and the nondegenerate pairing
Hom(H,W) x Hom(W,H)->k, (F,T) |-> trace(FT), now give

    X_q=i_q.                                              (14)

This proves part 2; it also makes the possible splitting ambiguity
irrelevant. The argument works in every characteristic.

If q |-> i_q is injective, the entry classes of X span m/m^2.
They then generate Lambda topologically: successively express an
element modulo m^n by words in those entries. All positive words
belong to the finite-dimensional space I. That space is closed in
the m-adic topology: choose n with I intersect m^n=0, so any
compatible approximation by elements of I is already uniquely
determined modulo m^n. Completeness and separatedness therefore give
Lambda=k+I. This proves part 3, including the dimension and radical
bounds. Part 4 follows because every entry of X belongs to the
nilpotent algebra I, and (14) detects all its linear coefficients.

## Canonical consequence

If B is a canonical lower label of a bicompact pair, its nonzero
proper submodule V lies in the torsion-free class. Indeed, any map
from another lower label to V would give a forbidden map to B,
and a map from B to V would give a nonscalar endomorphism of B.
Since the torsion-free class is generated under submodules and
extensions by its finite upper labels, at least one such upper label
U receives a nonzero map from V. It is open and satisfies (1).

Assume every nonzero q:K->V is epic. Then precomposition W->H is
injective for every such q. Since W!=0, the linear map q |-> i_q
has zero kernel. Part 3 forces Lambda finite-dimensional. This
proves the canonical exclusion for infinite Lambda. Under the weaker
hypothesis of part 4, one epimorphism K->V suffices instead.

## All homogeneous augmentation inputs are excluded

Let S be any connected graded algebra generated by its finite-dimensional
degree-one part, with a finite homogeneous presentation whose relation
degrees are bounded by m>=2. Let A_m be the Beilinson truncation of
S[e], e central, on vertices 1,...,m+1. Let B be the thin augmentation
brick, with identity e-arrows and zero other arrows.

Its B-filtered category is the finite-dimensional augmentation-nilpotent
S-module category, hence has complete model the degree completion of S.
This statement only concerns the augmentation-filtration subcategory;
arbitrary finite-dimensional S-modules need not be nilpotent.

The module K is generated at vertex 2 by the first S_1-arrows, and
V=rad B is generated at that vertex with V_2=k. Commuting the e's
past a positive generator proves the first assertion. Therefore every
nonzero map K->V is nonzero at vertex 2 and is epic. The complete
model is infinite-dimensional exactly when S is infinite-dimensional.
The canonical consequence excludes B as a lower label in that case.
Applying the same proof to S^op excludes the upper-label case.

The endpoint-corner and quotient transports in
[the canonical-label transport proof](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md)
apply without any new hypothesis. Thus the same exclusion holds for
restriction of B to any corner retaining both endpoints, and for its
inflation along a surjection onto such a corner.

The earlier matrix nilpotence bounds remain valid, but an infinite
nonnoetherian or finitely presented nil input no longer leaves a
surviving canonical augmentation case.

## The localized elliptic input is excluded as well

For each of the two [singular elliptic encodings](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md),
K is generated at vertex 2 and V is generated there with dimension
one. The earlier proof explicitly identifies Hom_C(K,V)=k^4 and
shows that every nonzero map is epic. Its complete model is the
infinite augmentation completion of the quadratic elliptic ring R.
The theorem therefore excludes every lower completion of B.

For the opposite algebra reverse the three vertices. The same thin
brick is generated at the new source. The commutation relations still
make the projective-cover kernel generated at the next vertex. The
inverse relation is now (z-s)e-zs=0; in the completion it again has
the unique solution z=s/(1-s). The complete model is the completion
of R^op, which is infinite. Every nonzero map from the kernel to the
proper radical is again epic. This excludes every upper completion.
The same reasoning also applies to the preceding localized cubic
encodings, independently of their regularity.

The singular matrix N^2=0 with nonzero trace u-t remains a valid
example. It cannot be the required natural boundary action with an
open section orbit: (11) would make all graph coefficients lie in a
finite-dimensional nilpotent subalgebra of the domain, forcing them
to be zero. Nonzero matrix nilpotents alone do not supply such graphs.

## Canonical implications

Claim 130 records the finite graph-coefficient theorem and its tangent
detection consequence. Claim 115 now excludes all infinite homogeneous
augmentation inputs, retaining its independently stronger explicit
matrix nilpotence bounds. Claim 131's singular ring and open wide
categories remain valid, but their augmentation bricks have no
bicompact completion on either side. Previous tail-dimension and
endomorphism strata are no longer live construction cases for these
inputs. The hereditary Euler trace identity remains useful independently
when the complete model contains nilpotents.

No new computation or literature theorem is needed for (10)--(14).
The proof audits and uses the source-section, finite-fibre and canonical
label facts identified above. The full Asai conjecture and the other
seven campaign nodes remain open.
