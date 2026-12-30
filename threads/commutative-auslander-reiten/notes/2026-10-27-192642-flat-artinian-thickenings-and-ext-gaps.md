# Ext gaps survive flat Artinian thickenings

Date: 2026-10-27T19:26:42+09:00
Agent: /root.
Status: `proved/agent`, not independently audited or owner-checked.

The canonical-module route can be tested beyond dual-number extensions.
The following argument allows any finite flat Artinian coefficient ring,
arbitrarily many parameters, and nongraded multiplication. It also applies
to pairs of modules other than canonical modules. It does not say that
every nonzero fiber Ext group survives a deformation.

## 1. The finite-filtration lemma

Let (D,m,k) be a commutative Artinian local ring. Put

    l=max{j:m^j is nonzero},    J=m^l.

When D is a field, l=0 and J=D. Let C be a cochain complex whose terms
are finite free D-modules, with differential D-linear. No boundedness
assumption on C is needed. Write C_bar=C/mC.

For any integer i:

1. If H^i(C_bar)=0, then H^i(C)=0.
2. If H^(i-1)(C_bar)=0, inclusion JC→C induces an injection

       J tensor_k H^i(C_bar) → H^i(C).                 (1)

In particular a nonzero fiber cohomology group preceded by a zero group
cannot disappear in the thickening.

To prove the first statement, filter C by the finite sequence m^j C.
Termwise freeness identifies its successive quotient complexes with

    (m^j/m^(j+1)) tensor_k C_bar.

Their degree-i cohomology is zero. The long exact sequences of the
successive short exact sequences of complexes, starting with m^(l+1)C=0,
therefore give H^i(C)=0. The same argument applies to C/JC, filtered by
the images of m^j C. If H^(i-1)(C_bar)=0, it gives
H^(i-1)(C/JC)=0. Now the sequence

    0 → JC → C → C/JC → 0

gives injectivity of H^i(JC)→H^i(C). Since mJ=0, freeness identifies
JC with J tensor_k C_bar as a complex, proving (1). The field case is
the identity map. This proof uses a finite coefficient filtration and
does not exchange an infinite resolution with a derived base-change
formula.

## 2. Ordinary Ext for two flat modules

Let S be a commutative finite flat local D-algebra, and let M,N be finite
S-modules flat over D. Thus S,M,N are finite free over D. Set

    A=S/mS,    M_bar=M/mM,    N_bar=N/mN.

Then, for every i≥0,

    Ext_A^i(M_bar,N_bar)=0 implies Ext_S^i(M,N)=0.      (2)

For i≥1 with Ext_A^(i-1)(M_bar,N_bar)=0, there is an injection

    J tensor_k Ext_A^i(M_bar,N_bar) → Ext_S^i(M,N).     (3)

Consequently, if the first nonzero positive fiber Ext group occurs in
degree n≥2, the first nonzero positive Ext group over S also occurs in
degree n. If Ext_A^1(M_bar,N_bar)=0, then

    Ext_S^{>0}(M,N)=0 iff Ext_A^{>0}(M_bar,N_bar)=0.    (4)

Choose an S-free resolution P→M. All its syzygies are D-free: the
augmentation target is D-free, and each successive short exact sequence
splits over D. Hence A tensor_S P is an A-free resolution of M_bar.
The complex C=Hom_S(P,N) has finite free D-terms, and

    C/mC = Hom_A(A tensor_S P,N_bar).

The preceding lemma gives (2) and (3). Formula (4) follows by taking
the least positive nonzero fiber degree if one exists; the assumption
in degree one makes that least degree at least two.

There is deliberately no assertion that a first nonzero fiber Ext in
degree one survives. In that case the preceding Hom group need not
vanish, and its connecting map can kill the class in the last
coefficient layer. Nor is an arbitrary generic fiber of a flat family
over a positive-dimensional base covered by this Artinian-base argument.

## 3. The relative canonical module is a flat semidualizing lift

Put

    omega=Hom_D(S,D),    omega_A=Hom_k(A,k).

Then omega is finite free over D and omega/momega=omega_A. Moreover
omega is semidualizing over S:

    S → End_S(omega) is an isomorphism,
    Ext_S^i(omega,omega)=0 for every i>0.              (5)

Here no Gorenstein hypothesis on D or S is needed. Coinduction gives

    Hom_S(X,Hom_D(S,D)) = Hom_D(X,D).

On an S-free resolution of X the same identity computes ordinary Ext
over D, because S is D-free. Taking X=omega gives the positive
vanishing in (5), since omega is D-free. In degree zero the displayed
adjunction identifies End_S(omega) with Hom_D(omega,D)=S by finite-free
biduality; the homothety map is precisely this identification.

The module omega is free over S exactly when A is Gorenstein. In one
direction, an S-free omega has rank one by its D-rank, and reduction
makes omega_A free of rank one. Conversely, if omega_A is free of rank
one, lift a generator and use Nakayama to obtain S→omega surjective;
the two modules have equal D-length, so the map is an isomorphism.

If D is Artinian Gorenstein, omega is a dualizing S-module: D is an
injective cogenerator over itself, and the same coinduction adjunction
makes Hom_D(S,D) the injective hull of the residue field of S. This
includes coefficient fields and Artinian Gorenstein bases of mixed
characteristic. With a non-Gorenstein D, (5) still supplies a
semidualizing module, so the construction remains relevant to the
non-Gorenstein ARC search.

Apply (2)–(4) with (M,N)=(omega,S). If

    Ext_A^1(omega_A,A)=0,

then omega is an ARC witness over S exactly when omega_A is an ARC
witness over A. More explicitly, all positive regular-target Ext
vanishing is equivalent over the two rings, self-Ext vanishing is
automatic by (5), and nonfreeness is equivalent by the preceding
paragraph. This statement concerns this relative canonical module,
not every S-module.

## 4. Consequence for the recorded 48-dimensional input

The recorded BM algebra A over Q has

    Ext_A^1(DA,A)=0,    Ext_A^2(DA,A) is nonzero.

The exact source is Bernhard Böhmler and René Marczinzik, *Tor and Ext
vanishing results for commutative Artinian rings*,
[arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1), local source
`references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex`,
lines 662–828, especially the explicit degree-two statement at line 828.
These are the existing source inputs; no independent rerun of that
paper's computation is claimed here.

For every finite flat local deformation S of this A over an Artinian
local coefficient ring D with residue Q, its relative canonical module
omega therefore satisfies

    Ext_S^1(omega,S)=0,
    J tensor_Q Ext_A^2(DA,A) injects into Ext_S^2(omega,S).

Thus its degree-two obstruction persists for every such deformation.
The ring need not be graded or free over a chosen copy of A. The base
can have arbitrary embedding dimension and need not be Gorenstein.
This extends the fixed-quotient dual-number obstruction in
[the earlier canonical deformation note](2026-10-27-111719-canonical-deformations-and-thickenings.md).
That note's more precise dual-number long exact sequence remains useful
and is not replaced by a claim that individual Ext groups always commute
with reduction.

## 5. Flat lifts of the rigid 31-dimensional module retain third Ext

The same theorem applies to the other recorded Böhmler–Marczinzik
input: the 30-dimensional commutative Gorenstein F2-algebra A_30 and
its 31-dimensional module U have

    Ext_A_30^1(U,U)=Ext_A_30^2(U,U)=0,
    Ext_A_30^3(U,U) is nonzero.

The source above states the first two vanishings at lines 834–837 and
the third nonvanishing at line 1120. The existing constructing proof
in [the rigid-seed note](2026-10-27-112403-nonsplit-thickenings-and-universal-extensions.md)
also proves nonvanishing in every degree at least three; its
provenance is retained without a new audit.

Let D be any commutative Artinian local ring with residue field F2,
let S be finite flat local over D with fiber A_30, and let M be a
finite D-flat S-module with fiber U. Then

    Ext_S^1(M,M)=Ext_S^2(M,M)=0,
    J tensor_F2 Ext_A_30^3(U,U) injects into Ext_S^3(M,M).

Thus every such flat lift retains its third-degree obstruction. This
includes arbitrary Artinian parameter algebras, nongraded lifts, and
mixed-characteristic lifts if they exist. It does not assert existence
of a lift over a prescribed D, and it imposes no Gorenstein condition
on S. The same argument applies to any finite window ending at a first
positive nonzero Ext degree at least two. Later finite flat stages
again cannot lengthen that window when they satisfy the same module
flatness hypothesis.

## Canonical implications

Finite flat Artinian thickenings cannot lengthen the first positive
regular-Ext vanishing window of this semidualizing construction when
the fiber's first positive nonzero group has degree at least two.
Changing the quotient fiber, leaving coefficient flatness, or changing
the module beyond this relative canonical lift remains necessary for
an engineering route starting from BM48. The general Ext injection
(3) also closes every flat Artinian lift of the displayed rigid module
as a way to remove its first nonzero self-Ext. Nonflat ring or module
operations remain outside these statements. No ARC counterexample or
universal proof is established.
