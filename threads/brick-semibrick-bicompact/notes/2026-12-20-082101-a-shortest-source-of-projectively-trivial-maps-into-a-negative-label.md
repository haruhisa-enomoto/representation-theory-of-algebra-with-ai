# A shortest source of projectively trivial maps into a negative label

Date: 2026-12-20T08:21:01+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses Claims 95, 109 and 121, and the lifting ideal results
2026-12-13-024816, 2026-12-15-224401 and 2026-12-16-005006. No
independent audit.

Use the minimum model B at escape, h=f[1]*t, simple target F,
and the ideal 𝒫 in h of maps lifting through every epimorphism
onto their target. For each negative label U take X∈t of least
ordinary dimension with

    P = 𝒫(X,U[1]) ≠ 0.

There is such an X by nonvanishing in the escape case and the
source formula using ordinary degree zero.

## The common image

The sum N of all proper t-submodules of X is proper. With
T=X/N and q:X→T, one has

    T a positive label,     Hom_B(X,T)=k q,       𝒫(X,T)=0.

Every nonzero p∈P has **the same** epimorphism in its image
factorization in h. More precisely,

    p = ξ q,        ξ:T→U[1] monic in h.

Moreover every ordinary map U→F extends uniquely across the
middle term of ξ regarded as an element of Ext¹_B(T,U).

To prove this, fix an ordinary embedding U→F as in Claim 95.
Every p is a connecting class for

    0 → U → F → F/U → 0.

Indeed p lifts in 𝒫 across B[1]^m→U[1] for an ordinary free
cover, by the epimorphism property of the ideal. Every map
B→F is the given embedding followed by right multiplication. Maps in 𝒫 into B[1]
are killed on passage to F[1] by the trace in R/B and the map
R→F. This argument applies to **every** U→F. Thus the connecting
map yields the assertion for our embedding, with a unique map
c_p:X→F/U since Hom_B(t,F)=0.

For a proper t-submodule N' of X the restriction of p vanishes
by minimality. Therefore c_p vanishes on N', by the same
uniqueness there. Taking the ordinary sum proves that N is
proper, in t, and killed by every c_p. This use of ordinary maps
avoids assuming closure under intersections for t. The definition
of N implies that T is a positive label. In particular q is
epic also in h. The maps X→T which are ordinary epimorphisms
with kernel in t form a nonempty open subset of Hom(X,T).
For openness, use the morphism to the submodule Grassmannian
giving the kernel on the ordinary epimorphism locus. The
condition of a nonzero quotient of nonpositive θ-weight is closed
there by projectivity of the finite list of relevant flag varieties.
Each such kernel in t is contained in N, hence coincides with
N by dimension. As T is a brick, this open subset lies in k q.
Thus Hom(X,T)=k q. The map q does not belong to 𝒫. Otherwise
it would lift through itself by a map X→X in 𝒫, which is
nilpotent by the radical property. Iteration would give q=0.

Since p kills N, it factors uniquely as ξ q in h. For any U→F
the pushout of ξ is zero since the pullback by q is zero after
pushout, and Hom_B(N,F)=0. Hence the extension assertion, with
uniqueness by Hom_B(T,F)=0. In particular for nonzero ξ take the
given embedding U→F and extend it across its middle term E.
The torsion radical of E then misses U. It embeds into T, so
if nonzero would give a section of E→T by relative simplicity.
Thus E∈f and ξ is monic in h.

## Simultaneous consequences

Suppose U is sufficiently long and set r=dim P. For a basis
(pᵢ) of P let ξᵢ be the corresponding classes. There is an exact
sequence in B-modules

    0 → U → E → T^r → 0,               E∈f,                        (1)

with these components. In h one has

    0 → T^r → U[1] → E[1] → 0,          𝒫(X,E[1])=0.

Indeed p(T)<p(U) by the strict weight on the nonzero middle
term for a single component, with p the absolute separating
weight. Thus T is also sufficiently long. All nonzero maps
T→U[1] are monic for these relative simples and this weight
order. Claim 109 gives joint injectivity and the epimorphism
property of 𝒫 gives vanishing on E[1].

The restriction Hom(E,G)→Hom(U,G) is bijective for F and for
every simple left F-module G. For F this follows componentwise
from the extension assertion. In general F⊗_B U→F⊗_B E is
surjective since induction kills the quotient T^r. Its
kernel is killed by every map to F by the equality already
proved. This kernel lies in the radical of the finite presentation
F⊗_B U by Claim 121, so is killed by maps to simples as well.

Finally every map X→X in the endomorphism radical has image
contained in N, so it kills P by precomposition. The dual test

    D P ↪ Hom_B(U,fτX)

therefore has the following property. Each β in the displayed
image kills all the ξᵢ by pushout and hence extends to (1).
Indeed β pᵢ=0 by naturality of the dual test against
𝒫(X,X), and q is epic in h. Thus all extend to E although
none of the nonzero extensions to E can lift to τX by
𝒫(X,E[1])=0.
