# The extension pencil after two quotients and singular maps on the first pullback

Date: 2026-11-18T19:24:44+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let X be a finite brick over an algebraically closed field. Factor
a quotient p:X→D into epimorphisms X→C→D, written z and h. Write
M=ker z, L=ker h and N=ker p, with all three kernels nonzero and
D nonzero. Thus N/M≅L. There is an exact description of the finite
extension-pencil test after removing all maps N→X factoring through
the fixed quotient L.

## Two successive pullbacks

The subspace of Ext¹(C,X) that must be tested is

    H = im(h*:Ext¹(D,X)→Ext¹(C,X)) ∩ ker(z*:Ext¹(C,X)→Ext¹(X,X)).

It is exactly the image of the restriction Hom(N,X)→Hom(M,X)
followed by the connecting map δ_z for the exact sequence of z.
Indeed H=h*(ker p*). The connecting map δ_p:Hom(N,X)→Ext¹(D,X)
has image ker p*, and pullback along h gives δ_z on restriction
to M. The kernel of this restriction is Hom(L,X). The kernel of
δ_z on its image of restriction is the line of the inclusion M→X:
End(X)=k, and the inclusion comes from N→X. Consequently

    dim H = dim Hom(N,X) − dim Hom(L,X) − 1.

If i:N→X is the inclusion, the [extension pencil](2026-11-18-191104-a-fixed-brick-as-source-of-the-equal-vector-test-for-an-extension-pencil.md)
for β∈Ext¹(D,N) gives the stated finite family whenever h*i_*β
is outside H. This condition is equivalent to i_*p*β≠0. Thus the
formula cancels the entire contribution from Hom(L,X), even when
this space already accounts for quadratically many maps in a
sequence of applications.

For the [proportional quotients](2026-11-18-192139-kernels-of-proportional-quotients-avoid-every-relative-simple-extension-of-the-fixed-target.md)
use the notation X→Cʳ→Dʳ with maps z,hʳ. Write L=ker h for the
single fixed module and keep M,N for the kernels at X. For one edge
ξ:0→F→T→D→0 let P=C×_D T and set

    d = dim Hom(F,N) − dim {v:P→X | v(F)⊆N}.

Here F is the kernel of P→C. The space defining the subtraction
injects into Hom(F,N) by restriction, since Hom(C,X)=0 for long X.
Pushing h*ξ out by w:F→N→X therefore gives a space in Ext¹(C,X)
of dimension d. The r coordinates give an r d-dimensional subspace
in Ext¹(Cʳ,X). Each class there is the pullback of a pushout from
Ext¹(Dʳ,N). It follows that

    r d > dim Hom(N,X) − r dim Hom(L,X) − 1

suffices for a semibrick at exactly [X], stable at the same weight
as X. All terms in this inequality are finite ordinary Hom spaces
or the kernel of an explicit map between them. In the prospective
counterexample the reverse weak inequality is necessary. In
particular the subspace of maps through the prescribed Wʳ quotient
of N drops out in full, since that quotient factors through Lʳ.

## The pullback at one fixed quotient

Keep one edge ξ and choose the arbitrarily late finite stage
h:C→D in the proof of the [quotient theorem](2026-11-18-192139-kernels-of-proportional-quotients-avoid-every-relative-simple-extension-of-the-fixed-target.md#finding-one-finite-quotient-that-avoids-every-extension-on-the-list).
Here C is t-relative, F is f-relative, L∈K∩f and the pullback
0→F→P→C→0 is nonsplit. By choosing C sufficiently late one has
θ[C]<−θ[F]. Hence P∈f by strict separation and the [nonsplit
extension dichotomy](2026-11-18-165624-the-side-of-an-extension-between-relative-simples.md#nonsplit-extensions-belong-to-one-side).
The ordinary inclusion F→P is denoted by j and the projection P→C
by ρ. Write U=Hom(F,L). Its dimension grows at least proportionally
to ℓ(C) as the stage grows, since dim Hom(F,D)≤1.

There are exact identifications

    Hom(F,P) ≅ U ⊕ kj,
    0 → kρ → Hom(P,C) → U → 0,          v ↦ vj.

For the first, a map to the pullback consists of a map to C and a
map to T compatible over D. Every F→T is a scalar multiple of its
kernel inclusion, so the C-component lies in L.

For the second, every w:F→L extends to a map P→C with restriction
the composite F→L→C. Indeed apply the fixed-brick pencil test to
0→L→C→D→0 and the extension w_*ξ. If the pushout of h*ξ by the
composite F→C were nonzero, the pencil would give a family at [C].
The equal-vector property in K excludes that family. The kernel of
restriction from Hom(P,C) is kρ. To see that there are no further
restrictions, every epimorphism P→C has kernel in f of vector [F].
Such a kernel receives a monomorphism from F by the equal-vector
test, hence is isomorphic to F. On the nonempty open set of
projectivized epimorphisms, the line of maps F→P spanning the
kernel varies algebraically: it is the one-dimensional kernel of
composition Hom(F,P)→Hom(F,C). The resulting map is injective on
points since End(C)=k. In particular dim Hom(P,C)≤dim Hom(F,P),
which proves the asserted equality. One can also recover the
epimorphism line from its kernel by composition Hom(P,C)→Hom(F,C).
The resulting isomorphism identifies open subsets of the two
projective spaces. On the embedding side the condition of having
quotient isomorphic to C is open: C is stable, and all stable objects
at its vector are isomorphic to it by the equal-vector property.

For every nonzero w∈U there is a lift v:P→C with vj=w whose
image V is a proper submodule of C. In fact the projective line of
a given lift and ρ contains a non-epimorphism. Otherwise it would
be a line of epimorphisms with all kernels isomorphic to F. The
[degree calculation](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#a-projective-line-of-embeddings-with-a-single-brick-quotient)
would give [C]=m[F], contrary to the weight signs. The bad point
differs from ρ, so its representative can be rescaled to restrict
to exactly w. Indeed the closed locus of non-epimorphisms in
ℙHom(P,C) has a codimension-one component when U≠0. A closed set
of codimension at least two misses a general projective line,
whereas every line consisting entirely of epimorphisms is excluded
by the same degree calculation.

The proper image V lies in f by t-relative simplicity of C.
It properly contains wF: equality would give a retraction of
j via v and split P. The induced map C=P/jF→V/wF is epic.
Its kernel is ρ(ker v), isomorphic to the nonzero f-module ker v
because v is monic on jF. Thus for each prescribed w one obtains
an actual torsion quotient of C sitting as a submodule of C/wF, with

    θ[C] < θ[V/wF] < −θ[F].

The first inequality follows from strict negativity on ker v and
the second from strict negativity on V. These finite restrictions
on every lift still permit the residual space H to absorb all
pullbacks at later stages. A direction outside H, or a different
finite witness, is needed for the unrestricted conjecture.

## A composition that vanishes through every long relative simple

Fix the first h:C→D above, with P∈f, and any f-relative quotient
P→E. It lies in K. Its restriction u:F→E is nonzero since
Hom(C,E)=0, hence monic. It is proper since otherwise this
quotient would retract j and split P. Then for every sufficiently
long relative simple X in K, on either side, one has

    h z a u = 0       for all a:E→X and z:X→C.

Indeed each nonzero z is epic and has kernel in f. The pullback
Pₓ of T→D along hz maps epimorphically to P with kernel ker z,
so Pₓ∈f. The two Hom identifications above apply with X and hz
in place of C and h. For the second identification only the
equal-vector test at F and X, the pullback description of Hom(F,Pₓ)
and brickness of X were needed. Thus every map Pₓ→X sends its
distinguished F into ker(hz). Apply this to Pₓ→P→E→X.
The conclusion includes all z simultaneously.

The common intersection of ker(hz) over z:X→C contains a number
of copies of F proportional to ℓ(X), obtained by taking disjoint
copies of E in X and restricting each to uF. This uses one fixed
monomorphism and one fixed epimorphism, independently of X. The
composition identity imposes a scalar condition when Hom(F,D)=k;
it holds automatically when Hom(F,D)=0.

## Equations for the two exceptional loci

The single quotient h can be taken with F and C sufficiently long
that the weights θ−(θ[F]/ℓ(F))ℓ and θ−(θ[C]/ℓ(C))ℓ are in the
open neighborhood of rational coverage. For F this follows already
from 0<−θ[F]<θ[D] and the arbitrarily small choice of θ[D].
Choose covered rational weights at the same stable objects,
preserving the strict componentwise inequalities with θ before
scaling. This is possible within the rational hyperplanes [F]^⊥
and [C]^⊥ by the finitely many submodule inequalities of F and C.
Scale to integral weights α,γ represented by actual two-term
presilting differentials, with positive integral multiplicities.
Here F is α-stable and α is strictly positive on nonzero t-objects.
The module C is γ-stable and γ is strictly negative on nonzero
f-objects.

For a differential of class λ let Kλ(A), Jλ(A) denote the kernel
and cokernel of its map on applying Hom(−,A). Their dimensions
differ by λ[A]. The map is invertible exactly for semistable A.
If all nonzero submodules of A have negative weight then Kλ(A)=0
by the presilting trace argument. By duality Jλ(A)=0 if all its
nonzero quotients have positive weight. [Presilting differentials
and semistability](2026-11-18-082135-stability-over-division-rings-and-presilting-localization.md#semistability-inside-a-presilting-cone).

Every nonzero a:F→P is monic. For γ both F and P have zero
kernel, and C has zero kernel and cokernel. Hence Jγ(F) and
Jγ(P) both have dimension −γ[F]. The snake lemma shows that

    P/aF ≅ C   ⇔   det(Jγ(a):Jγ(F)→Jγ(P)) ≠ 0.

Indeed invertibility on this cokernel space is equivalent to
semistability of P/aF. At [C] that implies isomorphism to C,
since the equal-vector test gives a nonzero map from the simple
object C of the semistable category.

Dually Jα(C)=Jα(P)=0, the latter by the exact sequence with F.
Both Kα(P) and Kα(C) have dimension α[C]. One has

    v:P→C is epic   ⇔   det(Kα(v):Kα(P)→Kα(C)) ≠ 0.

For an epimorphism this follows from its kernel F. Conversely, if
Kα(v) is onto, both the image and the cokernel of v have vanishing
Jα, since Jα is right exact. Applying the snake lemma to the
inclusion of the image in C now gives Kα(coker v)=0: all kernel
vectors at C already come from P. Thus α[coker v]=0. Strict
positivity on the nonzero quotients of C forces v to be epic.

These are homogeneous determinants of degrees −γ[F] and α[C],
respectively, nonzero at j and ρ. In particular they describe the
whole two exceptional loci set-theoretically, in every characteristic.
For any lift of a prescribed w, the singular representatives on its
line with ρ can be found by the characteristic polynomial on the
fixed finite space Kα(C), after identifying Kα(P) by Kα(ρ).
