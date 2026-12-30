# Top Tor over the source of a strict cut

Date: 2026-12-12T06:49:02+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum-rank model and module tests](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md)
B→R of Claim 71 over algebraically closed k. Suppose gl.dim B≤d with
d≥1. For arbitrary nonzero right and left R-modules X,Y there is a dichotomy
independent of the pair.

* If Extᵈ_B(f,t)=0, then Torᵈ_B(X,Y)=0.
* Otherwise dimₖ Torᵈ_B(X,Y)=(dimₖ X)(dimₖ Y), using cardinal dimensions.

Here Torᵈ denotes Tor in homological degree d. In the second case, for
F=R/rad R and X,Y ranging over F-modules there is a fixed positive
integer m such that X⊗ₖY is a direct summand of the sum of
m copies of Torᵈ_B(X,Y), naturally in both variables. More explicitly the split monomorphism is

    X⊗ₖY → Torᵈ_B(X,Y)^{⊕m}.

When d=2 and the Euler form of B is strictly positive on nonzero
nonnegative vectors, the second case always holds. In particular the
[epimorphism with vanishing first Tor](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md)
then fails to be homological. Positivity holds if B itself is E-finite
by [Claim 66](../CLAIMS.md#66-intrinsic-tits-positivity). Global E-finiteness
of the model does not follow from the general reduction.

## Proof of the dichotomy

Every finite B-submodule of Y is in f. Every finite right B-submodule
of X is dual to a member of t. For the latter, if the dual has a
nonzero quotient in f, the dual of that quotient embeds in X. But
Hom on the right from D_k U to X is zero for U∈f, since
D_k U⊗_B R=0 and X is an R-module. Thus vanishing follows by finite
duality and filtered colimits in both variables.

In the other case filtrations by relative simples and the long exact
sequences give E f-relative simple and D t-relative simple with
Extᵈ_B(E,D)≠0. Consequently Torᵈ_B(D_k D,E)≠0. By the module tests
Y contains dimₖ Y copies of E and X contains dimₖ X copies of D_k D,
as direct sums of B-modules. Top Tor preserves injections in either
variable by the global dimension bound. This proves the lower estimate.
The bar complex gives the upper bound since B is finite-dimensional
and both cardinals are infinite.

## A natural summand over the simple quotient

We give the detail because splitting of an arbitrary submodule after
changing rings would be unjustified here. Resolve B over Bᵉ by finite
projectives through degree d, terminating there. Indeed in a minimal
bimodule resolution the multiplicity for vertices i,j in degree l is
dim Extˡ_B(S_j,S_i). Apply Hom into the simple bimodule
Homₖ(S_j,S_i) and use that tensoring the resolution with S_j gives a
left projective resolution. These are all the simple bimodules.

Extend the terms on both outer sides to F and write P for the last
term. This is a finite projective over C=F⊗ₖFᵒᵖ. Its differential
has nonzero kernel Torᵈ_B(F,F). The ring C is simple. Indeed F has
center k by algebraicity and simplicity. Choose a nonzero tensor of
least length in a nonzero ideal of C and use two-sided multiplication
in the first factor and addition to turn its first coefficient into 1.
The second coefficients were independent, so this tensor is still
nonzero. Commutation with the first factor must now give zero by
minimality. All first coefficients are scalar, and simplicity of the
second factor gives the unit.

Choose a nonzero cycle u in P and a C-linear functional h:P→C with
h(u)≠0, available by projectivity. Choose a_i,b_i with
Σ a_i h(u)b_i=1 in C. The map C→P^{⊕m} taking 1 to (a_i u)_i lands in
the cycles. It has retraction (v_i)↦Σ h(v_i)b_i on the entire last
term. Tensor this pair over C with the right C-module X⊗ₖY. The maps
remain split and the image still consists of cycles. The resulting
complex computes Tor over B by the bimodule resolution, with no
boundaries into the last term. This proves naturality and splitting.

## The positive Euler case

Take an arbitrarily long f-relative simple E of length l, hence a
brick. Let S be a simple submodule. The quotient T=E/S is in t. With
q the Euler form and c>0 its minimum on the composition simplex,

    dim Ext²_B(E,E) ≥ q([E])−1 ≥ c l²−1.

By filtering E by ordinary simples, dim Ext²_B(E,S)≤Ml, where M is
the maximum second extension dimension between two ordinary simples.
The quotient map thus gives dim Ext²_B(E,T)≥c l²−1−Ml>0 for large l.
This is the needed direction Ext²_B(f,t). The passage from finite
witnesses to the full module pair uses the degree bound essentially.
