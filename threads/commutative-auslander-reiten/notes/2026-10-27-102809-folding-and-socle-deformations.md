# Folding triangular witnesses and deforming square-zero actions

Date: 2026-10-27 10:28:09 JST
Agent: Codex, constructing agent

Status: `proved/agent` for the arguments below, using the identified
literature and existing agent inputs. Not independently audited or
owner-checked. No novelty claim is made. These results exclude particular
realization steps, not the commutative Artinian ARC target.

## Ext groups at the extreme degrees

Let S be a finite-dimensional nonnegatively graded k-algebra, A=S_0,
and N a graded finite module supported in degrees 0 through w. Put
X=N_0 and Y=N_w. Use N(d)_i=N_{i+d}. Then, for every n≥0,

    Ext^n_gr-S(N,N(w)) ≅ Ext_A^n(X,Y).                    (1)

In particular the latter vector space is a direct summand of ordinary
Ext_S^n(N,N). If c is the largest degree of S, then similarly

    Ext^n_gr-S(N,S(c)) ≅ Ext_A^n(X,S_c),                  (2)

which is a direct summand of Ext_S^n(N,S). Neither assertion requires
commutativity, flatness of S over A, or a Gorenstein assumption.

**Proof.** Choose a graded free resolution P→N whose homogeneous
generators all have nonnegative degree. This can be done at every step
because S and all successive kernels are supported in nonnegative
degrees. The degree-zero component P_0→N_0, with the subscript here
denoting internal degree, is a free A-resolution of X. The target N(w)
has no positive-degree component and has Y in degree zero. A graded
map from P to N(w) is therefore exactly an A-linear map from the
degree-zero part of P to Y. This identifies the Hom complexes and
proves (1). Replacing N(w) by S(c) proves (2). Finally ordinary Ext
decomposes as the direct sum over internal shifts of graded Ext.

For a square-zero extension S=A⋉F, graded by A in degree zero and F
in degree one, a two-layer module is specified by

    N_0=X,    N_1=Y,    θ:F⊗_A X→Y.

Its action kills Y. Thus two necessary conditions for an ARC witness are

    Ext_A^{>0}(X,Y)=0,    Ext_A^{>0}(X,F)=0.              (3)

These conditions are independent of θ. They are necessary, not sufficient.

## What happens to the recorded triangular counterexample

Write Λ=[[A,0],[F,A]] for the recorded rational example, with dim A=188
and dim F=5000. Its module is Z=(X,Y;θ), with dim X=1 and dim Y=111.
Restrict along the diagonal inclusion

    A⋉F → Λ,    (a,f) ↦ [[a,0],[f,a]].

The resulting N=X⊕Y is graded in degrees zero and one. This operation
identifies the two copies of each core vertex; it leaves four vertices,
so it is only an intermediate step toward a local realization.

The existing audited construction gives, with V=F⊗_A X,

    0 → X → V⊕P → Y → 0,

where P is projective, A is symmetric, and the V-component of the
first map is v. Set H_n=Ext_A^n(X,X). The established source profile is

    H_n = Q if 5 divides n, and 0 otherwise,        n>0,
    q_n:Ext_A^n(X,V) ≅ H_n⊕H_n,                   n>0,
    qv=(1,-1):X→X⊕X.

Consequently the map on Ext induced by v is injective for every n>0,
with coordinates h↦(h,-h). The long exact sequence, including this
injectivity in degree n+1, gives

    Ext_A^n(X,Y) ≅ coker(H_n→H_n⊕H_n) ≅ H_n,       n>0.

Equation (1) therefore shows that Ext_{A⋉F}^{5r}(N,N)≠0 for every
r≥1. The diagonal restriction does not transport this witness.
This is an all-degree deduction, not an inference from a finite Ext test.

The degree-zero part of the problem is unchanged by folding: for any
two-layer module, Ext_gr-(A⋉F)^n(N,N) agrees with Ext_Λ^n(Z,Z).
Indeed truncate a graded free resolution to degrees zero and one.
Free generators in degree zero give Λ-projectives (A,F), those in
degree one give (0,A), and higher-degree generators disappear. The
truncation is exact degreewise, and Hom into N is unchanged. The new
ordinary self-extensions occur in the other internal-degree summands.

Input provenance: the 5376 audit,
especially its Sections 1 and 3, and the
connecting-module construction.
These are existing agent proofs and certificates, not independently
reaudited here. The new assertion is the folding consequence above.

## A general obstruction when the added ideal acts into the socle

Let A be a finite-dimensional commutative local k-algebra with residue
field k, let F be a finite A-module, and set S=A⋉F. Let N be a nonzero
finite S-module. All tops and socles in the following statement are
taken over A. Write m=rad A and suppose

    FN ⊆ soc_A N ⊆ mN.

Set r=dim_k(F/mF), t=dim_k(N/mN), and s=dim_k soc_A N. Then

    dim_k Ext_S^1(N,N) ≥ max(0, rts − t² − s² + 1).     (4)

In particular N cannot be rigid if r≥2 and t=s.

**Proof.** Let ρ(f) denote the action of f∈F on N. Since A is
commutative and FN⊆soc_A N, each ρ(f) kills mN, and ρ(mF)=0.
Consider the vector space

    W=Hom_k((F/mF)⊗_k(N/mN),soc_A N),    dim W=rts.

Each d∈W defines an extension with A-module N⊕N, diagonal A-action,
and F-action

    f(u,v)=(ρ(f)u+d(f)v, ρ(f)v).

Both ρ(f) and d(f) kill mN and have image in soc_A N⊆mN.
Thus every composite between these maps is zero, and the square-zero
relations hold. A-linearity follows from the residue-field actions on
the source and target of d. These are valid S-extensions split over A.

Such an extension splits over S exactly when d is a commutator with
some h∈End_A(N). That commutator depends only on the two maps induced
by h on N/mN and soc_A N. These lie in a vector space of dimension
t²+s². The common scalar pair (λ id,λ id) always acts trivially on ρ,
so the commutator image has dimension at most t²+s²−1. Quotienting W
by the coboundaries proves (4).

The assumption soc_A N⊆mN is used in verifying the square-zero
relations; it is not silently dropped. No claim is made for arbitrary
actions whose image is not in the A-socle.

## A nonfree idealization that passes (3), but fails (4)

Use the Jørgensen–Şega ring A=A_α and modules M,V from the
[quotient-realization note](2026-10-27-100904-tor-independent-quotient-realization.md#application-to-a-literature-seed),
where α≠0, dim A=12, dim M=12 and dim V=4. Let D=Hom_k(-,k), and put

    Y=DV,    F=Y,    S=A⋉F.

For every A-linear θ:F⊗_A M→Y, form the two-layer S-module
N=M⊕Y, with F acting by θ from M to Y and killing Y. The literature
identity Tor_i^A(M,V)=0 gives Ext_A^i(M,Y)=0 for every i>0 by vector
space duality. Since F=Y, both conditions in (3) hold. The ideal F is
nonfree, so this construction goes beyond replacing F by a central
projective bimodule.

Nevertheless every such N has Ext_S^1(N,N)≠0. Here is a proof covering
all θ, over every field and every nonzero α in the source construction.

Choose generators u,v of Y and its socle basis a,b. Dualizing the
source's four-dimensional V gives actions

    x1 u=a,   x4 u=b,   x3 v=a,   x2 v=b,

with all other actions on u,v zero and all x_i killing a,b. In
particular top Y and soc Y each have dimension two, and soc Y=mY.
The presentation of M has relation matrix

    [ x1    α x3 ]
    [ x4      x2 ].

If a homomorphism M→Y sends its two generators to y1,y2, its
relations are x1 y1+x4 y2=0 and α x3 y1+x2 y2=0. Comparing
coefficients of a,b shows that both y1,y2 lie in soc Y. Therefore
every A-linear map M→Y has image in soc Y. Fixing any f∈F in θ
gives such a map, so FN⊆soc_A N for every θ.

The module M has two generators and two-dimensional socle. Indeed
M⊂mA², the socle of A² is two-dimensional, and the degree-three part
of M already has dimension two. Since M is generated in degree one,
its socle is contained in mM. Thus N has t=s=4, its socle lies in
mN, and F has r=2. Formula (4) gives dim Ext_S^1(N,N)≥1.

This excludes the whole eight-parameter action family, not just a
list of chosen matrices. The dimensions 16 for S and N describe
this intermediate experiment, not a campaign size bound.

## A different added module fails the regular-target condition

For comparison, take F'=A/m² and the same endpoints M,Y. For every
action F'⊗M→Y, equation (2) includes Ext_A^n(M,F') in
Ext_{A⋉F'}^n(N,A⋉F'). These groups have dimension eight for every
n>0. To see this, use the source's rank-two linear resolution of M.
The dual differentials on (F')² have rank two: they kill its
ten-dimensional radical, and the two images of its top basis are
independent. Consecutive differentials therefore have kernel dimension
ten and image dimension two, giving cohomology dimension eight.
Thus this family fails regular-target vanishing for all choices of
its action. Increasing or varying the action alone cannot repair it.

## Computation and source scope

Small exact QPA probes over Q, α=2, suggested the two obstructions.
They are disposable discovery work in
`.research-scratch/commutative-auslander-reiten/2026-10-27/nonfree_square_zero.py`;
no sampled output is used as proof or as a canonical computation claim.
The source-faithful qpa-rust 0.2.1 preflight passed. All module images,
duals, Hom spaces and Ext dimensions in those probes used QPA. The
proofs above replace finite sampling with the stated full-family results.
No `data/` artifacts were produced.

The literature seed, complete resolution and V actions are from David
A. Jørgensen and Liana M. Şega, *Nonvanishing cohomology and classes of
Gorenstein rings*, [arXiv:math/0306001v2](https://arxiv.org/abs/math/0306001v2).
Local TeX: `references/items/arxiv/math-0306001v2/source/arxiv-source.tex`,
lines 477–578 (ring, M and complete resolution), 630–636 (Hilbert
series), 963–1078 (V, actions and all-degree Tor vanishing). Their
provenance remains `proved/literature`; the folded-module and
idealization deductions above are the agent arguments.

## Canonical implications

Folding a triangular witness requires control of every internal-degree
Ext summand, not just the summand inherited from the triangular category.
The extreme pieces provide the necessary conditions (3). A nonfree
idealization built from the literature's orthogonal pair satisfies
those conditions but still has unavoidable first self-extensions by
(4). To continue this construction, one must alter the module or its
action beyond the socle-valued family, or change the endpoint pair.
The argument does not exclude arbitrary nonfree idealizations or
more elaborate dg and endomorphism constructions.
