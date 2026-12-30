# Finite certificates for complete resolving pairs

Date: 2026-10-21T03:16:16+09:00
Agent: /root

Status: proved/agent; constructing-agent argument, not independently audited.

Throughout A is an Artin algebra and modules are finite left modules.
For a finite G, let Filt(add G) consist of modules with a finite filtration
whose factors lie in add G, and put C_G=add Filt(add G).
Membership in C_G can be witnessed by a finite filtration, a finite direct
sum of copies of G for each factor, and split inclusion/projection maps.

## Certificate theorem

Fix finite G,T. The following finite data certify that C_G is
contravariantly finite resolving and has injective cogenerator T.

1. A,T,ΩG belong to C_G, where ΩG is the kernel of a specified
   epimorphism from a finite projective module to G.
2. Ext_A^1(G,T)=0.
3. There is an exact sequence 0→G→T_0→G'→0 with T_0∈add T and G'∈C_G.
4. For one representative S_a of each simple A-module there is an exact
   sequence 0→V_a→C_a→S_a→0 with C_a∈C_G and Ext_A^1(G,V_a)=0.

Every contravariantly finite resolving C with injective cogenerator T
admits such a certificate with C=C_G. All memberships and additive
memberships in this statement are included as finite witnesses.
Only finitely many degree-one Ext vanishing tests are required.

### Resolving closure

The summand closure of a filtration category is extension closed:
if X⊕X' and Y⊕Y' are filtered, an extension of Y by X becomes an
extension of Y⊕Y' by X⊕X' after adding the split summands X'⊕Y'.
Thus C_G is extension closed.

The condition ΩG∈C_G gives Ω(add G)⊆C_G by Schanuel's lemma,
since C_G contains all projectives. Horseshoe sequences then give
Ω(Filt(add G))⊆C_G, and taking summands gives ΩC_G⊆C_G.
Here one may use projective covers throughout after the initial
Schanuel comparison.

If 0→K→X→Y→0 has X,Y∈C_G, pull back a projective cover P→Y.
The pullback is K⊕P and fits into 0→ΩY→K⊕P→X→0.
Therefore K∈C_G. This proves resolving closure.

### Relative injectives

Ext^1(G,T)=0 extends to Ext^1(C_G,T)=0 by filtrations and summands.
Condition 3 supplies enough add T-injectives first on add G:
for a summand X of G^m restrict G^m→T_0^m to X; its cokernel
is an extension of G'^m by the complementary summand of G^m.

The property of admitting 0→X→T_X→X'→0 with T_X∈add T,
X'∈C_G is extension closed. Indeed, for 0→L→M→N→0 push out
L→M along L→T_L. The resulting extension of N by T_L splits
since Ext^1(N,T_L)=0. Embedding its N summand into T_N gives
M→T_L⊕T_N; the cokernel is an extension of N' by L'.
It belongs to C_G. The property is also summand closed:
if X⊕Y→T has cokernel Z∈C_G, then T/X is an extension of Z by Y.
Consequently all C_G-objects admit such an inflation.
Since T∈C_G, the relative injectives are exactly add T.

### Approximation and finite completeness

Put V=C_G^{perp_1}. Filtrations and summands show V_a∈V.
Resolving closure implies V=C_G^{perp_{>0}}, by dimension shifting.
Each sequence in condition 4 is therefore a special right
C_G-approximation of S_a.

For completeness, the special approximation horseshoe uses only finite
modules. Suppose 0→L→M→N→0 and special approximations of L,N
have kernels V_L,V_N∈V and domains C_L,C_N∈C_G. Pulling back
along C_N→N gives an extension of C_N by L. The map
Ext^1(C_N,C_L)→Ext^1(C_N,L) is surjective because
Ext^2(C_N,V_L)=0. A lifted extension gives a finite special
approximation C_M→M whose kernel is an extension of V_N by V_L.
Induction on composition length gives special approximations of every
finite module. Hence C_G is contravariantly finite, and
{}^{perp_1}V=C_G since the approximation of an object of
{}^{perp_1}V splits.

To obtain the other special approximation, embed M in a finite injective
J, and specially approximate N=J/M. The pullback gives
0→M→V^M→C^M→0, with C^M∈C_G and V^M an extension of J by
an object of V. Thus V^M∈V. This proves completeness in finite modules.

### Necessity

For a contravariantly finite resolving C, take G to be the direct sum
of minimal right C-approximations of the ambient simples. The
approximation horseshoe applied to a composition series shows
C=add Filt(add G): the approximation of an object already in C splits.
The same horseshoe with radical layers bounds the filtration length by
the Loewy length of A, but no bound is needed in the certificate.
All required memberships now hold, and enough relative injectives
give condition 3. Special simple approximations give condition 4.
This uses the established finite cogenerator and finite approximation
results in this thread; see the [finite cogenerator construction](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md#finite-injective-cogenerators)
and [extension generation](2026-10-08-195746-good-wakamatsu-equivalences.md#bounded-extension-generation-and-transport).

## Field extension with semisimple simple fibers

Let A be finite dimensional over a field k, let K/k be a field extension,
and assume (A/rad A)⊗_k K is semisimple. If (C,V) is a finite complete
hereditary pair with core add T, choose a certificate as above and set

    A_K=A⊗_k K,  C_K=add Filt(add G_K).

Then C_K is contravariantly finite resolving, its injectives are add T_K,
and T_K is good Wakamatsu over A_K.

All data except simple approximations transfer immediately. Flat tensor
preserves exact sequences, projectivity, filtrations and split summands;
finite projective resolutions give
Ext^1_{A_K}(X_K,Y_K)=Ext^1_A(X,Y)⊗_k K.
Thus C_K is resolving and has the indicated injectives already.
The base changes of the simple approximations are special
C_K-approximations of the modules (S_a)_K.

The semisimplicity assumption makes each (S_a)_K semisimple, and every
simple A_K-module is a summand of one of them: rad A_K=(rad A)_K,
as the latter is nilpotent and the quotient is semisimple.
Composing its right approximation with a split projection supplies a
right C_K-approximation of any such summand. This is an epimorphism,
since C_K contains projectives. Right-minimalize it. The resulting
kernel belongs to C_K^{perp_1} by the usual Wakamatsu argument:
for a kernel extension by an object of C_K, its pushout along the
kernel inclusion yields an extension of the approximation domain;
the induced map to the target factors through the approximation,
and right minimality makes the resulting domain endomorphism invertible.
The kernel extension therefore splits.
These special simple approximations complete a certificate over K.

The same argument gives a useful variant of condition 4: it suffices
to specify special approximations of finitely many semisimple modules
whose sum contains every simple as a summand. Equivalently, their sum
is an additive generator of mod(A/rad A). Composition with split
projections and right minimalization recover the original condition.

The assumption holds for arbitrary K when A/rad A is separable over k,
in particular when A is split or k is perfect. More generally it is
the displayed semisimplicity hypothesis, not a claimed unrestricted
base-change theorem, that is used.

## Scope

This certificate makes finite completeness portable when the ambient
simple modules remain semisimple after extension. It does not prove
ascent under the rank-four Frobenius algebra used for periodic complexes:
there, induced simple modules need not be semisimple and their new simple
quotients need not be direct summands.

Split-field count preservation under specialization needs a separate
argument controlling the semisimple quotients of both A and End_A(T).
Even a field-splitting theorem alone would not give the original count:
one indecomposable can split into several geometric indecomposables.

## Canonical implications

This proves the finite-certificate and field-extension assertions of
claim 29. The [split specialization](2026-10-21-031851-split-finite-field-specialization.md)
and [separable-quotient reduction](2026-10-21-032103-separable-finite-field-reduction.md)
use this finite certificate; neither supplies the counting theorem itself.
