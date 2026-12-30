# Graded modules over skew-commutative Gorenstein corners

Date: 2026-12-05T11:10:26+09:00
Agent: Codex subagent stable_embedding
Status: proved/agent

Let C be a finite-dimensional connected graded Frobenius algebra over a
field k, Koszul with Hilbert polynomial (1+t)(1+(e−1)t+t²), e≥4. It is
local with one-dimensional socle J³. The positive root λ>1 of
λ+λ⁻¹=e−1 gives β_n(k)=O(λ^n) on both sides. All self-Ext statements below
concern ordinary ungraded modules.

## Ordinary internal gradings

For any finite Z-graded W with eventual vanishing of self-Ext, one has

    H_C(t) divides H_W(t) in Z[t,t⁻¹].

Indeed D Tor_i^C(DW,W)=Ext_C^i(W,W) by field duality. Let P_• be a
minimal graded left projective resolution of W. Its generator degrees
increase by at least one at each step from a fixed lower bound, so its
graded Euler series is legitimate coefficient by coefficient. In the
complex DW⊗_C P_•, whose term for C(−a) is DW(−a), it gives

    Σ_i(−1)^i H_{Tor_i^C(DW,W)}(t) = H_{DW}(t) H_W(t)/H_C(t).

The left side is a Laurent polynomial under eventual vanishing and
H_{DW}(t)=H_W(t⁻¹) under the usual dual grading. The factors 1+t and
1+(e−1)t+t² of H_C are distinct, irreducible and self-reciprocal for
e≥4. For the quadratic, the discriminant n²−4 lies strictly between
(n−1)² and n² for n=e−1≥3. Each factor of the denominator must therefore
divide H_W itself. This proof does not require commutativity or the
Koszul assumption once the Hilbert polynomial has been given.

Every graded syzygy or cosyzygy of W, and every graded direct summand of
it, has eventual self-Ext vanishing in the Frobenius stable category.
A projective-free nonzero module V generated in one internal degree has
J³V=0: if s spans the socle of C and sv≠0, the map C→V taking 1 to v
has zero kernel by essentiality of the socle and splits since C is injective.
The argument works graded when v is homogeneous. Such a V has support in
at most three consecutive degrees and its Hilbert polynomial cannot be
divisible by H_C, which has degree three. This excludes any graded module
with an equigenerated nonprojective summand anywhere in its stable
syzygies, including any module with a projective-free linear syzygy.
Length divisibility by H_C(1)=2+2e holds even for unrestricted finite
graded W. Neither part requires that the positive grading be a color
commutativity grading.

## Color-commutative algebras

Let C also be graded by an abelian group G, and suppose there is a
bicharacter ε:G×G→kˣ such that c_h c_b=ε(h,b)c_b c_h for all homogeneous
elements. Assume the radical is homogeneous (automatic for a compatible
grading by graded automorphisms of a connected positively graded C).
If W admits a compatible G-grading, then eventual self-Ext vanishing
implies W is projective. The finite group, characteristic and parameter
orders are unrestricted. W needs no compatible ordinary Z-grading.

Take a minimal G-graded free RIGHT resolution Q_• of DW and a minimal
G-graded free LEFT resolution P_• of W. Identify Q_i as a true bimodule
by setting c_h·q_u=ε(h,u)q_u c_h. The bicharacter relation gives
c_h·(q_u c_b)=(c_h·q_u)c_b. The left action is associative:
c_h·(c_b·q_u)=ε(b,u)ε(h,u+b)q_u c_b c_h
=ε(h+b,u)q_u c_h c_b after using c_h c_b=ε(h,b)c_b c_h.
Graded degree-zero right-module maps are left-linear. A homogeneous
right free generator also gives a free left generator of its summand
because c_h·q_u is a nonzero scalar times q_u c_h.

Now Q_•⊗_C P_• has a well-defined outer left C-action. Its total complex
is minimal and termwise left free, with term ranks

    Σ_{p+q=n} β_p^C(DW) β_q^C(W),

interpreting DW as a right module. Indeed the differential from Q is
radical for its commuting left action, and right multiplication in Q
by the radical entries in the P differential lies in J times Q on the
left by the displayed formula. Homology is Tor_i^C(DW,W), which vanishes
eventually if W has eventual self-Ext vanishing. The radical matrix
and recurrence arguments in the [growth calculation](2026-12-05-110001-eventual-self-extensions-over-short-gorenstein-corners.md) apply to W over C and to DW
over Cᵒᵖ, since neither part uses commutativity. They bound both Betti
sequences below by a constant times λ^i when W is nonprojective.
The same bounded-homology argument for the new genuine left-module
complex contradicts the resulting n λ^n lower bound. This proves the
color-gradable assertion.

For finite G, |G| invertible and k containing its character values
with exactly |G| distinct characters, a useful extension covers W if
all its character twists W^χ are isomorphic, or more generally have
pairwise eventually vanishing Ext. Lift W to a graded module V with
underlying vector space ⊕_{g∈G}W, with c_h acting by the ordinary
action into the summand of degree g+h. Fourier decomposition identifies
its ungraded underlying module with ⊕_χW^χ. Apply the preceding result
to V and take its ordinary summand W. In particular this applies to a
restricted regular syzygy if all color character automorphisms of C
are induced by ambient automorphisms fixing e, since the regular dual
and all its syzygies are fixed up to module isomorphism. A compatible
grading on the entire ambient algebra, with e homogeneous of degree
zero and homogeneous radical, directly supplies graded syzygies.

## Central cohomology and the Hopf case

The standard Hochschild finite-generation support theory already forces
finite projective dimension of a Frobenius module with eventually zero
self-Ext. See Erdmann–Holloway–Snashall–Solberg–Taillefer, *Support
varieties for selfinjective algebras*, arXiv:math/0311311v1, arxiv-source.tex
239–246 and 374–398, and the application in Erdmann, arXiv:1511.01418v1,
arxiv-source.tex 86–104. Here (Fg) cannot hold at all: Ext_C^*(k,k) is exponential,
whereas a graded module finite over a finitely generated graded-commutative
k-algebra grows at most polynomially. The same growth rules out any
quadratic dual finite over a graded central polynomial algebra. The
finite-dimensional C itself cannot contain an ordinary positive-degree
polynomial ring.

For a different monoidal setting, a finite-dimensional local Hopf algebra
has no nonprojective module W with eventual self-Ext vanishing:
Ext(W,W)=Ext(k,W⊗W*) by exact rigid tensor adjunction. Since k is the unique
simple, the right side eventually vanishes only if W⊗W* has finite injective
dimension, hence is projective by Frobenius. W is a retract of
(W⊗W*)⊗W by the duality identities, and tensor preserves projectives.
However a Koszul C of the stated Hilbert series cannot itself carry an
ordinary Hopf structure. The graded ring of self-extensions of its
monoidal unit k would be graded-commutative. It is generated in cohomological
degree one by Koszulity, in contradiction with exponential growth.

A color grading of the algebra alone need not grade a specified ordinary
module. Outside the hypotheses above the original double complex only has
its k-vector space structure on homology, and its reduction with the
residue fails to give Betti numbers on either side.

## A symmetric positively graded counterexample at three generators

Let q∈kˣ have infinite order and put

    B=k⟨x,y⟩/(x²,y²,xy−qyx),    ν(x)=qx,  ν(y)=q⁻¹y,
    C=B[z;ν]/(z²).

Here zb=ν(b)z. The functional λ_B extracting the coefficient of xy
has Nakayama automorphism ν, by evaluating on x,y. The functional on C
extracting λ_B on the z coefficient is symmetric and nondegenerate.
Indeed λ_C(abz)=λ_B(ab)=λ_B(bν(a))=λ_C(bza), while λ_Bν=λ_B.
The two copies B+Bz pair perfectly in opposite positions. The usual
ordered square-free monomials give the PBW basis, with a quadratic
rewriting system since all swaps use scalars. Thus C is Koszul,
connected graded and symmetric with Hilbert polynomial (1+t)³.

For a∈kˣ take L(a) with basis v,w and xv=w, yv=aw, xw=yw=0. The
projective cover B→L(a), 1↦v, has kernel B(y−ax). On the basis
y−ax,xy its action has parameter −q⁻¹a. Hence Ω_B L(a)≅L(−q⁻¹a),
and maps of a minimal rank-one resolution from the i-th step have
the linear coefficient y−(−q⁻¹)^i a x, up to indexing. For every fixed
b, these rank-one matrices on L(b) have image equal to kernel, the
line kw, for all large i since −q⁻¹ has infinite order. In particular
Ext_B^i(L(a),L(b))=0 in high degrees.

The four-dimensional starting modules are Schulz's q-exterior examples;
the same rank-one resolution is recorded in Erdmann, *Ext-finite modules
for weakly symmetric algebras with radical cube zero*, arXiv:1511.01418v1,
arxiv-source.tex 759–810, with the sign of q adjusted to the convention used here. [Erdmann, §4](https://arxiv.org/abs/1511.01418v1)

The positively graded left C-module W=C⊗_B L(1) is nonprojective:
restriction of C-projectives is B-projective and W restricts to
L(1)⊕{}_{ν⁻¹}L(1), both nonprojective. Its self-Ext vanishes eventually
by induction–restriction adjunction and the preceding calculation.
This is a counterexample to extending the *commutative* Ext criterion
to all symmetric forms at e=3. The main cubic result assumes e≥4 and
does not admit this bounded-resolution mechanism. The example makes
no assertion of unequal regular dimensions for any host.
