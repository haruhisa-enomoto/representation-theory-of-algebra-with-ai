# Full-rank stable framings and exceptional branches

Date: 2026-10-17T13:13:57+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Work in a cyclic sum model from Claim 143:

    Lambda=[[B,0],[C,R]],       C=R+B,       R intersection B=k,

where R,B,C are commutative local finite-dimensional algebras over an
algebraically closed field, of arbitrary characteristic. Put b=dim B,
r=dim R. Representation-finiteness of the corners is not assumed.

An object is determined by its corner modules V,N and the arrow map
F:V->N, namely f(1 tensor v), subject to the bimodule relations. We distinguish
this ordinary linear map F from the full framing f:C tensor_B V->N.

## 1. A canonical surjective/injective decomposition

Let K=ker F, let V_-=BK, and let N_-=F(BK). The latter is R-stable.
Indeed, for r_0 in R, b_0 in B, and k_0 in K, write the product in C as
r_0 b_0=a_R+a_B with a_R in R, a_B in B. The bimodule relation gives

    r_0 F(b_0 k_0)=a_R F(k_0)+F(a_B k_0)=F(a_B k_0).

Thus X_-=(BK,F(BK)) is a submodule whose arrow is surjective. The arrow of
X/X_- is injective: if F(v) lies in F(BK), then v differs from an element
of BK by an element of K, and hence v lies in BK.

This construction concerns actual submodules and quotients. It does not
replace the corner actions by a semisimple-source quotient.

## 2. Stable mixed objects have full-rank arrows

Let u=dim V>0, v=dim N>0, k_0=dim ker F, c_0=dim coker F, and a=dim BK.
A mixed stable object's weight is a positive multiple of theta=(v,-u),
because an old simple submodule forces the old coefficient to be negative.
The submodule above has dimension (a,a-k_0), and its weight is

    theta(X_-)=a c_0+(u-a)k_0.                             (1)

If both kernel and cokernel are nonzero, X_- is nonzero and proper and
(1) is positive. This contradicts stability. If F is surjective with
nonzero kernel, stability similarly forces a=u. Consequently every mixed
stable object is of one of the following types:

- F surjective, u>v, and B ker F=V;
- F injective, u<v, and F(V) contains no nonzero R-submodule of N;
- F invertible and u=v=1.

For the injective case, apply the preceding surjective assertion to the
ordinary opposite-dual object. Its kernel is the annihilator of F(V) in
DN. That annihilator generates DN exactly when the largest R-submodule
contained in F(V) is zero. Since R is local, this also says
F(V) intersection soc_R N=0.

For the invertible case use the finite local arrow-inversion algebra proved
in [the wild-layer note, Section 3](2026-10-17-130455-wild-layer-tree-with-a-finite-brick-cover.md#3-a-general-invertible-framing-exclusion).
An invertible framing of common dimension greater than one cannot be a
brick. The remaining object is the unique dimension-(1,1) module with
nonzero arrow and trivial corner radicals.

Under U every mixed brick is stable by Claim 65. Therefore this trichotomy
applies to every mixed brick under U, not merely to a selected family.

## 3. Two fixed exceptional generators control the branches

Let

    H=(B,C/R),       H^+=(D(C/B),DR),

where H has arrow B->C/R given by inclusion followed by projection, and
H^+ is obtained by ordinary duality from the opposite construction.
Their dimensions are (b,b-1) and (r-1,r), respectively. Claim 143 proves
that they are stable bricks; H has projective resolution Q->P with entry 1,
and its two-term resolution is presilting.

There is an exact description of the lower branch:

    Fac H={X : F is surjective and B ker F=V}.              (2)

A quotient of a sum of H has both properties. Conversely, set K=ker F.
Every vector of K gives a unique map H->X, so Hom(H,X)=K. The canonical
evaluation map

    H tensor_k K -> X

is surjective if B K=V and F is surjective. Its source map sends the
standard generator of each B summand to the corresponding vector of K;
its old map is well-defined because R tensor K maps to zero. This proves
(2) without choosing a noncanonical presentation.

More precisely, writing k_0=dim K=u-v, the evaluation sequence is

    0 -> Y -> H^k_0 -> X -> 0,                             (3)

and Y has an invertible arrow. Its two corner dimensions are equal:

    b k_0-u=(b-1)k_0-v.

The arrow on Y is injective because the evaluation's source kernel has
zero intersection with the kernel of the arrow on H^k_0: that latter
kernel is the standard copy of K, which evaluation maps injectively to V.
Equality of dimensions then gives invertibility.

Thus Y belongs to the module category of the finite local arrow-inversion
algebra. Moreover

    Hom(H,Y)=Ext^1(H,Y)=0,

as follows by applying Hom(-,Y) to Q->P->H: the resulting map is the
invertible arrow of Y. Hence maps between two objects in (2) lift uniquely
to their canonical evaluations and restrict uniquely to their kernels.
This is an ordinary-Hom description by monomorphisms Y->H^k with Y in the
invertible-arrow category. It is not an unrestricted kernel reflection:
monicity in the ambient Lambda-module category remains a genuine condition.

Dually, the upper branch is controlled by Sub H^+, and its canonical
presentation is dual to (3). Under U, all mixed bricks other than the
single dimension-(1,1) object lie in these two branches.

## 4. Slope and boundary consequences

In the surjective branch, K generates V, so

    u<=b(u-v),       v/u<=(b-1)/b.

In the injective branch, F(V) is disjoint from soc N, so v-u>=dim soc N.
The injective envelope of N has dimension r dim soc N, whence

    v<=r(v-u),       v/u>=r/(r-1)

when r>1. These recover the anchor-cone exclusion by direct module
arguments, without inserting numerical fan rays.

If equality holds in the lower bound, the evaluation in (3) has zero
kernel, so X=H^k_0. A brick then has k_0=1 and is H itself. Dually H^+ is
the unique brick on the upper boundary. When b=1 the lower branch contains
only the ordinary source simple; when r=1 the upper branch contains only
the ordinary old simple.

## Remaining gap

The reduction controls stable arrows and puts their excess into modules
over a finite local algebra, but those kernel modules can have arbitrarily
large multiplicities. The monomorphisms in (3) have not been replaced by an
unrestricted local-framing category. No projectivity, derived invariance of
U, or automatic scalar stabilizer has been assumed. This is a new structural
attack after the failure of positivity necessity, not a resolution of the
full goal. No computation or data output is involved.
