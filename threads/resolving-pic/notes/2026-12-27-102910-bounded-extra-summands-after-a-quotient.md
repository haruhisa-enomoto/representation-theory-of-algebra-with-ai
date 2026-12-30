# Bounded extra summands for the first perpendicular after taking a quotient

Date: 2026-12-27T10:29:10+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Use a complete hereditary pair (C,V) over an Artin algebra A, with
basic core T. Write Q for the first left perpendicular of C. Use
minimal right approximations as in
[the first perpendicular argument](2026-12-23-022100-left-relations-from-the-first-perpendicular.md),

    0 → C_X → Q_X → X → 0,           C_X ∈ C, Q_X ∈ Q.

Let G be the sum of the kernels of the minimal C-precovers of the
simple modules, with their multiplicities in A/rad A. Take an epimorphism T₀→G with T₀∈add T and kernel
G′∈V, by a special C-precover of G. Write h for length of Hom over
the base ring. Let P be a basic projective generator.

## A uniform bound

For a submodule S⊆X put K=ker(Q_X→X/S), so

    0 → C_X → K → S → 0.

Take a minimal left C-approximation λ:K→L, put R=coker λ and
E=Q_X ⊔_K L for the pushout. Then

    E∈Q,            0 → L → E → X/S → 0,         R∈Q,
    h(R,A/rad A) ≤ length Ext¹(R,G) ≤ length Ext¹(S,G′).       (1)

Consequently a bound on the length of S bounds the length of R,
independently of X. For the last statement one can work in a basic
algebra or take an ordinary projective cover to convert the top
bound to a length bound.

The following are equivalent.

1. K→X, the map through S, factors through C.
2. K→Q_X factors through C.
3. Q_X→E is a split monomorphism.

Under these conditions

    E ≅ Q_X ⊕ R,            Q_{X/S} ∈ add(Q_X ⊕ R).             (2)

In particular they hold for every inclusion S→X factoring through C.
The bound (1) itself does
not require any of these factorization hypotheses.

### Proof

For E, the usual pushout argument for right Q-approximations
applies with Q_X as the presenting object. Here are the details.
The pushout gives the displayed short exact sequence, since K→Q_X
is monic. For any Y∈C, every extension of X/S by Y is a pushout
of the sequence along some L→Y. Indeed Ext¹(Q_X,Y)=0 and every
K→Y factors across λ. The map Ext¹(L,Y)→Ext¹(K,Y) is injective,
since an extension split over K yields a lift of λ to its middle
term, in C, and minimality gives a section. Composing with
Ext¹(K,Y)→Ext²(X/S,Y) gives an injection by Ext¹(Q_X,Y)=0.
This composite agrees up to sign with the connecting map from the
pushout. The two assertions give Ext¹(E,Y)=0.

For R, restriction to the image I of λ still gives a left
C-approximation I→L, minimal since λ is minimal. The same
surjectivity on Hom and injectivity on Ext¹ give R∈Q. This quotient
has no nonzero projective summand by minimality of λ. Therefore
every map from R to a member of C factors through its projective
cover by resolving closure. In particular every map R→F_i→S_i
using a minimal C-precover of a simple is zero, since maps to
projectives from R have image in the radical. Thus Hom(R,S_i)
embeds in Ext¹(R,G_i). For a basic algebra this gives the first
inequality of (1) directly. In the nonbasic case take G with the
multiplicities of the simples in A/rad A throughout.

The cokernel of Hom(L,G)→Hom(K,G) contains Ext¹(R,G), by first
restricting to I and using L∈C and G∈V. Every K→G lifting to T₀
extends along λ. Therefore this cokernel is a quotient of a submodule
of Ext¹(K,G′). This last group is a quotient of Ext¹(S,G′) by
C_X∈C and G′∈V, proving (1).

Condition 1 gives a map L→X whose composite with λ is K→X.
Together with Q_X→X this defines a map E→X. It lifts across Q_X→X
since E∈Q. The resulting map E→Q_X restricts to an automorphism of
Q_X, by minimality of the right approximation. This proves 3. If 3
holds then K→Q_X factors through L by the retraction, giving 2 and
then 1. As the cokernel of Q_X→E is R, (2) follows. In the split
case λ must itself be monic, because K→Q_X is.

## A stronger support condition

Now assume A is finite as a set and p=s(A)>i=|T|. The conclusion of
[the right Hom relations](2026-12-27-102910-right-relations-from-the-first-perpendicular.md) holds with

    r(X) = sum of all images S→C′→X,      S simple, C′∈C,

omitting the intermediate Q-object entirely. In particular all support
objects satisfy r(X)=0. If F_X→X is a minimal special C-precover
with kernel G_X, this means exactly

    soc F_X = soc G_X.

Indeed images from simple modules via C lift through F_X. Equivalently
one may use only S→L_S→X, with the fixed left C-approximations of
the simples. The operation r is functorial and semisimple.

To prove this, in the right-relation construction include from the
start every indecomposable Q-object up to the uniform bound on R for
simple S in (1). This is a finite list. Close under taking summands
of Q_X and under quotients by simple submodules of r(X). Every such
simple inclusion into X factors through C by semisimplicity. Thus
(2) shows that no further Q-label is required, and ordinary length
decrease gives finiteness of the closure as before. The rank count
and radical argument now apply verbatim. The same bound applies to
Q-approximations of the universal quotient πX with r(πX)=0.

The argument works unchanged with any fixed bound on the lengths
of submodules S→X factoring through C in the quotient closure step.
The estimate only bounds the additional type R. When condition 1
fails, E need not be a direct sum of the old object and R, and the
argument does not give finite closure with that step included.
