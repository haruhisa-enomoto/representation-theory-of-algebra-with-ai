# The coefficient module has no nonzero maps from finite projective coefficients

Date: 2026-12-20T09:50:00+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign. Uses
Claim 95, the sequence in 2026-12-16-162934 and the matrix subagent's
2026-12-20-084200, 085630 and 090000. No independent audit.

Let B⊂F be the minimum model, C the matrix rank ultraproduct,
M the coefficient presentation of 084200 and N=F⊗_B M.
Write S=F⊗ₖCᵒᵖ. For every F–C bimodule Y finitely presented
over B⊗ₖCᵒᵖ one has

    Hom_S(Y,N)=0.

In particular this holds for every Y∈E, the F–C bimodules finite
projective over C, and N has no nonzero F–C submodule in E.
Thus with K=sing_C N and P=N/K there are injections

    Hom_S(Y,P) → Ext¹_S(Y,K)

for all such Y. This applies also with Y=P and positive regular
limiting weight b. No extremality assumption is needed.

First consider any A-module Z, where A is a finite stage. Every
B-map Y→Z is A-linear. Indeed (A/B)⊗_B Y=0 by the negative sign
of D(A/B) for the right action and the core test Hom_B(Y,f)=0.
Therefore the action A⊗_B Y→Y is invertible using its unit.

Let u:Y→N be an S-map. Since N is the filtered colimit of the
M_A=A⊗_B M, there exists a lift Y→M_A for some A as B–C bimodules.
It is also A-linear by the observation above. Finitely generated
projectives over C suffice for this finite presentation condition
on Y since Y has the presentation with first terms

    B⊗ₖB⊗ₖY → B⊗ₖY → Y → 0,

using the module relation and action. The two preterminal objects
are finite projective over B⊗ₖCᵒᵖ.

Apply the opposite of the sequence (2) in 2026-12-16-162934 to
obtain a sequence of finite A-modules

    0 → T → Z → V → 0,

positive over B, with V a positive label and every map from an
F-module into Z zero after composition with the quotient onto V.
Here we take the stage in that construction above A and restrict
back to A. Every map M_A→V of left A-modules lifts to Z.
Indeed Ext¹_A(M_A,T)=0 by adjunction on the induced projective
resolution of 084200 and the positive test over B.

Consequently every A-map N→V kills the image of u, by composing
the lift Y→M_A with a lift to Z. But D V embeds into the right
regular F-module by the label test of Claim 95. If im u≠0, it is
a faithful F-module by simplicity, so the composite

    D V⊗_A im u → D V⊗_A N → N

is nonzero using this embedding and multiplication. A linear
functional separating a nonzero value gives a map N→V detecting
im u by tensor-duality. This contradiction proves the assertion.
