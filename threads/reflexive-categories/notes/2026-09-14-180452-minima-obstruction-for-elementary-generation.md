# Minimum representatives for elementary generation rules

Date: 2026-09-14T18:04:52+09:00
Agent: /root
Status: proved/agent

## Scope

The owner authorizes proceeding from the common composition mechanism to
the additional intersection question for minimum reconstruction. This note
classifies existence of least algebra representatives for the finite family
of elementary generation prescriptions introduced in the preceding work.
The prescriptions are uniform on the entire Hom-finite category domain.
This is not a classification of every uniform homological operation.

No computational evidence is used. All sequences below have explicit
symbolic descriptions valid over every field.

## Uniform rules

For an essentially small Hom-finite additive idempotent-complete k-category
C, put E=ref_fp C and start with its representables. Always close under
finite sums, isomorphisms and direct summands. For a categorical
kernel–cokernel pair X→Y→Z in E, consider the three rules

    ext: X,Z selected ⇒ Y selected,
    ker: Y,Z selected ⇒ X selected,
    cok: X,Y selected ⇒ Z selected.

For a fixed subset J⊆{ext,ker,cok}, let κ_J(C) be the smallest subcategory
closed under the selected rules. The preceding [uniform completion theorem](2026-09-14-171638-uniform-kernel-cokernel-completion.md)
proves that every κ_J satisfies the restriction condition (R), is
idempotent, and has common finite algebra enlargements. The empty choice
is proj, and κ_{ext,ker,cok}=κ.

**Theorem 1.** For every nonempty J⊆{ext,ker,cok}, there is a κ_J-equivalence
class with exactly three Morita classes of finite-dimensional algebras,
two of which are incomparable minimal representatives. In particular none
of these seven prescriptions has a least algebra representative in every
algebra equivalence class. The empty prescription does, since its
equivalence is Morita equivalence.

## One witness for all seven rules

Work over any field k. Put

    R=k[t]/(t³),    S=R/(t),    L=R/(t²),
    A_S=End_R(R⊕S),
    A_L=End_R(R⊕L),
    Γ=End_R(R⊕S⊕L).

The algebra R is self-injective, so every finite R-module is reflexive.
Its indecomposables are R,S,L. The reflexive enlargement theorem identifies
the reflexive categories of R,A_S,A_L,Γ with mod R; their projective
images are respectively add R, add(R⊕S), add(R⊕L), mod R.
Categorical kernel–cokernel pairs in this common category are exactly the
ordinary short exact sequences.

We claim that each individual rule allows S and L to generate each other
once R is present.

For the kernel rule ker, use

    0→L→R→S→0,
    0→S→R→L→0.                                      (1)

The first identifies L with tR and the second identifies S with t²R.
Thus R,S give L and R,L give S.

For the cokernel rule cok, use the same two sequences in the other order.
Again R,S give L and R,L give S.

For the extension rule ext, use

    0→S→L→S→0,
    0→L→R⊕S→L→0.                                    (2)

The first sequence is given by the socle inclusion and top quotient.
For the second, define the surjection

    φ:R⊕S→L,        φ(r,s)=r mod t² + st.

Its kernel has basis (t,−1),(t²,0). Multiplication by t sends the first
basis vector to the second and the second to zero, identifying the kernel
with L. More explicitly, the injection sends

    a+bt mod t² ↦ (at+bt²,−a).

This works in every characteristic. Hence two copies of S as end terms
generate L; two copies of L as end terms generate R⊕S, whose summand S
is then selected. Closure under summands is essential to this second
extension-generation step.

Consequently every nonempty J gives

    κ_J(A_S)≃κ_J(A_L)≃κ_J(Γ)≃mod R.                 (3)

In contrast,

    κ_J(R)=proj R                                   (4)

for every J. Indeed proj R is closed under all three implications for
short exact sequences: extensions of projectives split, kernels of
surjections between projectives split off, and cokernels of injections
between projectives split off because R is self-injective.

## Completeness of the class and the minimum obstruction

Equation (3) alone would only exhibit two generating choices, not rule out
a smaller abstract representative. The previously proved reflexive minimum
theorem provides the required completeness argument.

R is the minimum of its reflexive class. Since its only indecomposables are
R,S,L, that class has exactly four basic algebra representatives:

    R, A_S, A_L, Γ.

Their dimensions are 3,6,9,14, using
dim Hom_R(R/(t^a),R/(t^b))=min(a,b). They are basic because the displayed
modules are sums of pairwise nonisomorphic indecomposables with residue
endomorphism field k.

An equivalence κ_J(B)≃mod R extends to a reflexive equivalence, by the
established extension theorem for categories intermediate between proj and
ref. Hence B must be Morita equivalent to one of these four algebras.
Equations (3)–(4) select exactly A_S,A_L,Γ.

A_S and A_L have two simple modules and are not Morita equivalent; their
basic dimensions differ. The remaining representative Γ has three simples.
No one-simple representative passes. Thus both A_S and A_L attain the
least number of simples, and neither has a proper passing corner. They
are incomparable minima and Γ is maximum. This proves Theorem 1 for all
seven nonempty uniform prescriptions. ∎

This strengthens the previous κ counterexample: symmetry and the use of
all three rules are not responsible for the failure. Already each single
rule admits alternative starting objects.

## A broader obstruction

The calculation yields a useful sufficient condition for failure, beyond
the generation prescriptions themselves.

**Proposition 2.** Let T be any equivalence-invariant full additive
summand-closed intermediate assignment proj A⊆T(A)⊆ref A on all
finite-dimensional algebras. Suppose T pointwise contains one of
κ_{ext}, κ_{ker}, κ_{cok}, and T(k[t]/(t³))=proj(k[t]/(t³)). Then its class
with value mod(k[t]/(t³)) has exactly the same three Morita representatives
and two minima. Idempotence of T is not needed for this obstruction.

**Proof.** The pointwise containment and (3) force T(A_S)=ref A_S and
T(A_L)=ref A_L. Also ref Γ=proj Γ forces T(Γ)=proj Γ. The hypothesis
at R excludes the fourth reflexive representative. The preceding completeness
argument applies unchanged. ∎

Thus a rule that leaves only projectives at this self-injective algebra
cannot both contain one whole elementary generation rule uniformly and
retain a least representative in every class. This is not a claim about
all rules that merely happen to select one of the displayed modules.

## Adding unrestricted kernels or cokernels

Enlarge the permitted language by two more rules:

    ker_all: include the kernel in E of every map between selected objects,
           whenever that kernel exists in E;
    cok_all: include the cokernel in E of every map between selected objects,
           whenever that cokernel exists in E.

Either rule forces the operation to be ref_fp on every input C. For
F∈ref_fp C, a finite presentation of F gives a categorical cokernel
diagram between old representables. A finite presentation of F* dualizes
to a kernel diagram

    0→F→P_c→P_d

between old representables. Thus every reflexive F is added in one step
by cok_all or by ker_all, respectively.

**Corollary 3.** Among the uniform operations obtained by choosing any
subset of these five rules, the operations with a least algebra
representative in every finite-dimensional algebra equivalence class are
exactly the endpoint operations proj and ref_fp.

Indeed a choice containing ker_all or cok_all equals ref_fp and has the
established reflexive minimum. An empty choice equals proj. Every remaining
choice is one of the seven prescriptions excluded by Theorem 1. This
classifies the minimum property within this precise finite language; it
does not establish an endpoint theorem for arbitrary natural operations.

## Relation to the original degree-zero-one mechanism

For a basic algebra B, the reflexive corner theorem characterizes passing
supports by K(B)⊆S, where K(B) consists of vertices whose right or left
simple has nonzero Hom or Ext¹ into the appropriate regular module.
The exclusion of a mandatory vertex cannot be compensated for by another
vertex. Passing supports therefore remain passing under intersection.

For Γ above and any nonempty J, the passing supports are instead

    {R,S}, {R,L}, {R,S,L}.

Their condition is to retain R and at least one of S,L. The common support
{R} fails. The short exact sequences (1)–(2) explain this alternative
homologically, and the complete class calculation shows that additive
equivalences cannot remove it.

This gives a concrete mechanism separating composition from minimum
reconstruction: generation admits interchangeable starting objects, while
the original reflexive corner criterion detects individually compulsory
ones. Finding another uniform intermediate operation with a minimum
theorem remains open; the present result closes the elementary pair-rule
route to such an example.

## Canonical implications

The minimum-property classification is recorded as claim 73. Its three-class
calculation subsumes the κ part of claim 70; that entry retains the distinct
derived-construction result and its comparison with Θ. The uniform
idempotence and common-enlargement theorems in claims 71–72 are unchanged.
