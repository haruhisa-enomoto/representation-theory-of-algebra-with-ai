# Small and large approximations of the same module

Date: 2026-12-24T00:23:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [quotient and counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md).
In particular A is finite-dimensional over an arbitrary field k, W is
thick among finite left modules and contains the projectives and the
injectives, and T=Dᵇ(A-mod)/thick(W). Put S=A/rad A and write q for
the quotient. The symbol D denotes the full k-linear dual, even on
infinite modules. The following orthogonals allow arbitrary modules.

    Y = W^{⊥₁}        in left modules,
    L = ^⊥₁Y         in left modules,
    Xᵣ = ^⊥₁(DW)     in right modules.

Here U^{⊥₁} means Ext¹(U,−)=0 and ^⊥₁U means Ext¹(−,U)=0.

## The size formula

Let M be a finite left module. There are minimal approximations

    p : V → M       right by L,
    e : M → B       left by Y,
    De : DB → DM    right by Xᵣ.

Each is finite exactly when M has a right W-approximation. In that
case p is the minimal right W-approximation. Otherwise, with a the
least number of generators of Hom_A(−,M)|_W,

    dim V = dim B = dim Hom_T(qS,qM[j]) = a      for every j,
    dim DB = |k|^a.                                                   (1)

All dimensions are over k. There are also exact equalities in finite
dimensions after passing to socles. The kernel of p has socle of
dimension d_{−1}(M), and B with its injective summands removed has
socle of dimension d₀(M), where d_j(M)=dim Hom_T(qS,qM[j]).

Thus restricting to finite modules and passing to the opposite side
by full linear duality have very different effects. We use no bound
on the cardinality of k.

## The two left module approximations

Use the monomorphism M→B_M from Section 1 of the counting theorem.
A module in L has the property that all its maps into any Y in Y
factor through injectives. Indeed lift along the surjection from an
injective with kernel in Y constructed there. A W-filtered module
belongs to L.

Take a maximal injective submodule of B_M disjoint from M. It exists
by Zorn since a chain union of injectives is injective over A, by
Baer's criterion. Split off this submodule with complement B containing
M, by extending the projection from its sum with M. The resulting
e:M→B is a left Y-approximation with cokernel C a summand of a
W-filtered module. Every map from an injective into B takes its socle
into M. Otherwise the restriction to the hull of some simple gives an
injective summand disjoint from M, contradicting maximality. If
h e=e then h−1 factors through C, hence through an injective. On soc B
it maps into M, where it vanishes. Thus (h−1)² kills soc B. The finite
Loewy length makes h−1 nilpotent, so h is invertible. This proves
minimality. The injective summands of B have finite total dimension
since their socles lie in M.

For p start instead with the special monomorphism ΩM→B_{ΩM} and push
out along ΩM→P_M from a finite projective presentation. The result
has exact sequences

    0 → B_{ΩM} → V' → M → 0,
    0 → P_M → V' → B_{ΩM}/ΩM → 0.

Thus V' is W-filtered. Split the injective part of B_{ΩM} out of V'
to obtain 0→K→V→M→0, with K the reduced part of B_{ΩM}. This gives
a right L-approximation p since V belongs to L and K belongs to Y.
If ph=p then h−1 maps V into K, so it factors through an injective.
Its restriction to K kills the socle of K, by reducedness. Hence h
is invertible on K and consequently on V. This proves minimality.
If V is finite its identity factors through W by the finite subset
argument of the counting theorem, so V belongs to W.

Now qΩM=qM[−1] up to isomorphism. Applying (1) of the counting
theorem to M and ΩM proves the socle assertions and the size statements
for B and V, since M is finite and injective hulls enlarge dimensions
by at most a fixed finite factor.

## The opposite side

First DB belongs to Xᵣ. For W in W one has

    Ext¹_{Aᵒᵖ}(DB,DW) ≅ D Tor₁^A(DB,W) ≅ DD Ext¹_A(W,B) = 0.

The second step uses a resolution of W by finite projectives. Conversely
DX belongs to Y for every X in Xᵣ, by the two tensor-Hom adjunctions
with D. Thus the bijection Hom(X,DM)≅Hom(M,DX) makes De a right
Xᵣ-approximation.

For right minimality let (De)g=De on DB. Then g−1 factors through
DC as DB→DC→DB. The first map corresponds to C→DDB. Since C belongs
to L and DDB belongs to Y, it factors through an injective J. By
transposing, DB→DC factors through DJ, which is projective. Indeed
the dual of a sum of finite injectives is a product of finite projectives,
and every power of A is free by A^I≅A⊗_k k^I. Thus Dg−1 factors through
an injective. Every map from an injective to DDB carries the socle into
the copy of M. To see this, for each finite injective I use the natural
isomorphism Hom(I,DDB)≅DD Hom(I,B) from a finite presentation. Apply
it also to soc I and the restriction map. The desired inclusion is
the double dual of the one for B, since DD M=M. It extends to sums.
But Dg fixes M. The same nilpotence argument used for e makes Dg
invertible, hence g is invertible.

Finally a vector space of infinite dimension a has dual dimension
|k|^a. If |k|^a>|k| this follows by counting finite linear combinations
in a basis. In the remaining case k is infinite, and the sequences
(1,t,t²,…) on countably many coordinates, one for each t in k, are
independent by Vandermonde. This proves (1).

## Virtual Gorensteinness

Take W₀ to be the smallest W, generated by A and DA. Then Y is the
class of all Gorenstein-injectives and Xᵣ the class of all right
Gorenstein-projectives. Here a complete resolution is an acyclic
complex of injectives (respectively projectives) remaining acyclic
under Hom from any injective (respectively to any projective).
One uses its cycles.

For Y the construction in Section 1 of the counting theorem gives
such resolutions. For X in Xᵣ every map X→DW with W in W₀ lifts to
a finite projective by vanishing against Ω(DW). The evaluation
X→A^{Hom(X,A)} is therefore injective since finite injectives
cogenerate, and is a left approximation by all projectives since
a sum of copies of A splits inside the product (split the corresponding
inclusion of k-vector spaces). Its cokernel again belongs to Xᵣ by
the lifting property. Iterating and adjoining an ordinary projective
resolution gives the required complete resolution. Here Ext¹(X,P)=0
for every projective P by the same summand argument and products,
and Xᵣ is closed under syzygies by dimension shifting against
cosyzygies in DW₀. Both converses follow since exactness after
applying Hom to a complete resolution holds for finite projectives
and injectives and is closed under summands and two out of three.
Compare Dey–Liu–Lu,
[arXiv:2603.01424v2](https://arxiv.org/abs/2603.01424v2),
V2.tex lines 739–754, 795–805 and 1023–1069 for the finite module
orthogonals and the projective approximation argument.

Write

    Δ_A = Dᵇ(A-mod) / thick(A⊕DA).

By Beligiannis–Krause,
[arXiv:math/0608710v1](https://arxiv.org/abs/math/0608710v1),
source lines 244–264, 345–353 and 583–590, W₀ is contravariantly
finite exactly for virtually Gorenstein algebras. Here virtual
Gorensteinness means equality of the positive Ext right orthogonal
of all Gorenstein-projectives and the positive Ext left orthogonal
of all Gorenstein-injectives in arbitrary modules. The source uses
right modules and records opposite invariance. Consequently

    A is virtually Gorenstein
        ⇔  Δ_A is Hom-finite
        ⇔  dim Hom_{Δ_A}(qS,qS[j]) is finite for one integer j.

If this fails every one of those dimensions is ℵ₀, by Section 5 of
the counting theorem. For **each** finite right module N the minimal
right Gorenstein-projective approximation by arbitrary modules is
either finite or has dimension exactly |k|^{ℵ₀}. The latter occurs
precisely when N has no left approximation by DW₀. It occurs for
at least one simple whenever A is not virtually Gorenstein, by
additivity and the semisimple test. The minimal left approximation
of DN by arbitrary Gorenstein-injectives then has dimension ℵ₀.

This sharpens the [earlier lower bound for the semisimple module](../../gorenstein-symmetry-proof/notes/2026-12-04-183003-the-size-of-a-gorenstein-projective-approximation-of-the-semisimple-module.md).
For example the sizes are exactly ℵ₀ and |k|^{ℵ₀} at the unique
simple of k[x,y,z]/(x²,yz,y²−xz,z²−xy) by the non-virtual
Gorensteinness in Beligiannis–Krause, lines 757–780.

If id(_A A) is finite then W₀ consists of the finite modules of
finite injective dimension. Indeed those form a thick subcategory
containing A and DA, and are generated by injectives. Dually DW₀
consists of the finite right modules of finite projective dimension.
Thus Δ_A is opposite to the right singularity category. Virtual
Gorensteinness in this case is equivalent to id(A_A)<∞ by the same
source, lines 345–353. In every asymmetry example the above size
jump therefore occurs. More precisely for a finite right N it occurs
exactly when Extⁱ_{Aᵒᵖ}(N,A) is nonzero for arbitrarily large i, by
the [one-sided singular Hom theorem](../../gorenstein-symmetry-proof/notes/2026-12-04-183003-a-single-morphism-space-in-the-right-singularity-category.md).
This last identification uses that earlier proved/agent argument.
For existence of examples over every field see
[Enomoto, Theorem A, hexagon:2612.01488v1](https://hexagonmath.org/2612.01488v1).
