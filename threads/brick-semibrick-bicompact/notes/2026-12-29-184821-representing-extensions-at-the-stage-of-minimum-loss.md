# First extensions represented at the very stage of a loss

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent, pending owner check. No independent audit.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over an algebraically closed field, a strict separator θ and
p(Z)=|θ[Z]| on either side of the torsion pair (t,f). Use finite
left modules and write D for vector-space duality.

Let S be a sufficiently late stage and N a negative label lost at S
with p(N)=r minimal among the labels of both signs lost at S. Thus
there are [unique labels at this minimum](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md)

    0 → N → X → P → 0,                                           (1)
              q

with X negative, P positive, and both admitting S. Here q fails to
be S-linear. Take S late enough that the deviation tests cited below
apply. Indeed all labels admitting S are necessarily long by
escape of the dimensions of its simples. The statements dualize
for a positive minimum.

There is a short exact sequence over B

    0 → N → L → K → 0,                                           (2)
              b

with S-modules L∈f and K∈t and with S-submodules X⊆L, P⊆K on
which it induces (1). The quotients L/X and K/P are isomorphic over
S. Then the following hold.

* Every nonzero B-submodule of K belonging to t contains P.
  Consequently K is indecomposable and restriction to P gives a
  surjection End_B K→k with kernel its radical.
* For **every** positive label V admitting S there is a natural
  isomorphism

      Hom_S(V,K) = Hom_B(V,K) → Ext¹_B(V,N)                       (3)

  by pullback of (2). More generally this holds for any S-module
  V∈t with D V embedding over B on the right into a finite power
  of F. Each nonzero element for a label comes from a unique
  map with image containing P.

This uses a specified S and the whole set of surviving positives.
[Claim 122](2026-12-20-060845-killing-all-opposite-first-extensions-by-one-enlargement-of-a-label.md)
allows an arbitrary sufficiently long negative and gives a negative
label as middle of the representing extension after a further
threshold. Here we do not assume that L is a label.

## Coinduction

Set C=Hom_B(S,P), with S acting by precomposition with right
multiplication. View P and X as S-submodules of C by

    j(u)(s)=su,           i(x)(s)=q(sx).

For the second embedding, any kernel is an S-submodule inside N.
It is zero by the [two deviation tests](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md).
The two images are disjoint by the same tests, since their
intersection would give an S-submodule of X on which q is
S-linear.

Evaluation ε at 1 splits j over B. Identify L₀=C/jP over B
with ker ε=Hom_B(S/B,P), which lies in f by the right sign
of S/B. With K₀=C/iX, the B-map b₀:L₀→K₀ given on ker ε
by **minus** the projection is onto by surjectivity of q, with
kernel iN. Embed X into L₀ by i mod jP and P into K₀ by j mod
iX. Then b₀ restricts to q on X, since i(x)−j(qx) lies in ker ε.
It induces minus the identity on the common quotient C/(jP⊕iX).

Let R be the ordinary torsion radical of C/(jP⊕iX). This is an
S-submodule by the stage tests. Take its inverse images L in
L₀ and K in K₀. This gives (2) with the stated signs. In particular
K is the torsion radical of K₀ since P∈t.

On L₀, the deviation of b₀ at a representative c∈ker ε is

    b₀(s·c) − s b₀(c) = j(c(s)) mod iX.

Indeed one subtracts j(ε(s·c))=j(c(s)) to take the representative
in ker ε. The deviations lie in P and their common kernel on L₀
is zero.

## Every nonzero submodule in t contains P

Let T be such a submodule of K, hence S-stable. Its inverse image Y
under b lies in f with p(Y)=r−p(T)<r. By an ordinary filtration
of Y by negative labels, Y contains one such label Z with
p(Z)≤p(Y). It admits S by minimality of r. Its inclusion into L
is S-linear by the target sign. The span of the deviations on
Z is nonzero by the formula above. It belongs to t as an image
of (S/B)⊗_B Z, and it lies in both T and P. Hence it is all
of P by the label property of P.

Two nonzero direct summands of K would both be in t, so K is
indecomposable. Every endomorphism preserves P since its
image on P is zero or contains P and has dimension at most
dim P. The assertion on the radical follows by locality and
End_B P=k.

## All first extensions

Take V as in the statement. The map in (3) is injective since
Hom_B(V,L)=0. For surjectivity push any extension

    0 → N → Y → V → 0

out along N→X to get

    0 → X → D′ → V → 0.

By the [extension comparison](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#other-coefficient-modules)
the latter is an S-extension. Here X embeds in F as a negative
label and D V embeds on the opposite side as required. There
is a B-map D′→P given on X by q and on Y by zero. Its S-adjoint
D′→C extends i and carries Y to ker ε. Its negative induces
V→K₀ with image in K by the source sign. Thus Y maps to L by
the adjoint itself on Y, inducing i on N. By the sign in b₀
this is a map of extensions, as required. All maps from V to K
are S-linear by the source sign.

## An obstruction on smaller negative sources

Suppose L is not a negative label. Choose a nonzero proper
S-submodule Y of L with Y and L/Y in f and with Y a negative
label. One obtains it from a filtration of L by negative labels since
all factors have weight at most p(L)<r, so the first inclusion
is S-linear by the target sign. Identify R=L/X=K/P by b.

The composite Y→L→K→R is S-linear. Pull back the S-extension

    0 → P → K → R → 0

to Y. The result splits over B by b restricted to Y. It does
**not** split over S. Otherwise subtract an S-linear lift from
that restriction. This gives a non-S-linear B-map Y→P, since
the deviations have zero common kernel. But

    p(Y)+p(P)< p(L)+p(P) ≤ p(X)+p(P)=r,

contrary to the [minimum formula](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md#a-formula-using-only-surviving-labels).
In the strict inequality we used L/Y∈f and in the weak one
L/X∈t. Thus restriction Ext¹_S(Y,P)→Ext¹_B(Y,P)
has a nonzero kernel on such a label pair of total weight below
the loss.
