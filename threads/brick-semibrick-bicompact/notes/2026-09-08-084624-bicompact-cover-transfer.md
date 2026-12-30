# Bicompact cover transfer through a finite wide category

Date: 2026-09-08T08:46:24+09:00
Agent: codex
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field,
T a bicompact torsion class, and B the brick label of a lower cover T' of T.
If Filt_A(B) is functorially finite, then T' is bicompact. The dual statement
holds for upper covers. Consequently, if every wide subcategory of mod A
is functorially finite, bicompactness is preserved along every finite path
in the undirected Hasse diagram of torsion classes.

The proof constructs the simple objects in the neighboring HRS heart.
Their number is unchanged. It does not show that a given vertex can be
connected to 0 by a finite path, or that an infinite sequence terminates.

## A heart lemma

Let H be a k-linear abelian category with finite-dimensional Hom and Ext^1,
realized as a heart in a triangulated category. Assume H has finitely many
simple isomorphism classes, and every nonzero object has a simple subobject
and a simple quotient. Fix a simple S. Suppose the Serre subcategory
C=Filt_H(S) is equivalent, as a k-linear abelian category, to mod Gamma
for a finite-dimensional k-algebra Gamma.

Put A_0 = {X in H : Hom_H(X,C)=0}. Then (A_0,C) is a torsion pair.
The tilted heart H' = C[1]*A_0 has the same number of simple isomorphism
classes as H, and every nonzero object of H' has a simple subobject and a
simple quotient.

Here X*Y denotes objects in extensions with subobject in X and quotient
in Y. The lemma concerns the heart itself, and does not assume H is a
length category.

### The torsion pair and finite traces

Choose a projective generator P and an injective cogenerator I of C.
For X in H, the image of the evaluation map P^d -> X formed from a basis
of Hom(P,X) belongs to C, because C is Serre. Every C-subobject of X is
a quotient of a finite sum of P's and is contained in this image. Thus X
has a largest C-subobject rX.

Dually, evaluation on a basis of Hom(X,I), followed by passage to its
image, gives a quotient q:X ->> lX in C through which every morphism
from X to C factors. Let K=ker(q). For a map f:K -> C', with C' in C,
push out 0 -> K -> X -> lX -> 0 along f. The resulting extension of lX
by C' belongs to C. The induced map from X must factor through q, hence
vanishes on K. Its restriction to K is f followed by a monomorphism,
so f=0. Therefore K belongs to A_0 and (A_0,C) is a torsion pair.

### Universal extensions of the other simples

For an old simple L not isomorphic to S, Hom_H(L,C)=0. The functor

    C' |-> Ext^1_H(L,C')

on C is consequently left exact and finite-dimensional-valued. Such a
functor on mod Gamma is representable. One elementary justification is
to apply vector-space duality to both domain and codomain: the resulting
functor on finite right Gamma-modules is right exact. Finite projective
presentations identify it with tensoring by its value on Gamma; dualizing
back identifies the original functor with Hom_Gamma(W,-), for a finite
left Gamma-module W.

Let W_L in C represent this functor and take the extension epsilon_L
corresponding to id(W_L):

    0 -> W_L -> E_L -> L -> 0.

For every C' in C, pushout gives an isomorphism

    Hom(W_L,C') -> Ext^1_H(L,C').

The long exact sequence gives Hom(E_L,C')=0, so E_L belongs to A_0.
Moreover Ext^1_H(E_L,C')=0. To see the latter without assuming W_L
projective, take an extension 0 -> C' -> Z -> E_L -> 0. The preimage
W_tilde of W_L in Z belongs to C. Universality applied to
0 -> W_tilde -> Z -> L -> 0 gives a map E_L -> Z inducing id_L.
Its composite g:E_L -> Z -> E_L also induces id_L. The induced map
g_W on W_L satisfies (g_W)_*epsilon_L=epsilon_L. Injectivity of the
representing isomorphism for C'=W_L forces g_W=id. Thus g is an
automorphism, and the given extension of E_L splits.

### The new simple objects

The simple objects of H' are S[1] and the E_L for the other old simples L.

First S[1] is simple. For a subobject X of S[1] in H', the old-H
cohomology sequence shows that H^0_H(X) is a quotient of an object of C.
It also belongs to A_0, so is zero. What remains is a subobject of S in C,
shifted by one.

Next consider a nonzero subobject X -> E_L in H'. The old-H cohomology
sequence puts X in A_0 and has the form

    0 -> K -> X -> E_L -> Y -> 0,

where K is in C and Y in A_0. The composite X -> E_L -> L is nonzero:
otherwise X -> E_L factors through W_L in C and is zero. Hence it is
epic in H. It follows that Y is a quotient of W_L, so Y lies in
C intersect A_0 and is zero. The remaining extension of E_L by K
splits by the preceding vanishing. Since X is in A_0, its summand K
is zero. This proves E_L simple in H'.

The E_L are pairwise nonisomorphic. Indeed a map E_L -> L' for a
different old simple L' vanishes: its restriction to W_L vanishes and
it then factors through L. A map E_L -> E_L' therefore has image in
W_L', where it is zero since E_L is in A_0. Also no E_L is isomorphic
to S[1], by old-H cohomology.

### Simple subobjects occur everywhere

Every X in H' has an exact sequence

    0 -> C_X[1] -> X -> Y -> 0

with C_X in C and Y in A_0. If C_X is nonzero, it supplies a subobject
S[1]. Otherwise X=Y. For nonzero Y, the quotient Y/rY is nonzero and
has an old simple subobject L. This L is not S: its preimage in Y would
otherwise be a C-subobject strictly larger than rY. That preimage is an
extension of L by rY. The universal extension E_L maps to it over id_L,
giving a nonzero map E_L -> Y in H'. Since E_L is simple, this is monic.
This also proves that the displayed list exhausts the new simples.

### Simple quotients occur everywhere

In the same sequence, if Y=0 then X is a finite extension of S[1]'s.
Otherwise take an old simple quotient Y -> L. Here L is not S, since
Y belongs to A_0. The universal extension, rotated in the triangulated
category, is an exact sequence in H':

    0 -> E_L -> L -> W_L[1] -> 0.

Thus L has finite length in H'. The nonzero map Y -> L has nonzero
finite-length image in H', which has a simple quotient. Composing the
resulting quotient of Y with X ->> Y gives a simple quotient of X.
This finishes the heart lemma.

## Identification with a torsion-lattice cover

Take H = F*T[-1] for F=T^perp. Bicompactness gives precisely the
finite-simple and two-sided simple-occurrence hypotheses of the lemma
(Claim 2). The shifted lower label S=B[-1] is a simple of H, and

    C = Filt_H(B[-1]) = Filt_A(B)[-1].

Functorial finiteness of the wide category Filt_A(B) makes it equivalent
to the finite module category of a finite ring epimorphism. Therefore C
has the projective generator and injective cogenerator used above.

The tilted heart H'=C[1]*A_0 is still intermediate relative to mod A:
C[1] consists of modules and A_0 is contained in H, so its objects have
standard cohomology only in degrees 0 and 1. The corresponding torsion
class is T intersect {}^perp B. Indeed H and H' intersect in A_0; if
X[-1] belongs to H', standard degree-1 cohomology first gives X in T,
and then membership in A_0 is exactly Hom_A(X,B)=0. Conversely this
condition puts X[-1] in A_0 and hence H'.

The standard brick-label formula for the lower cover is
T' = T intersect {}^perp B. It can also be checked from the cover:
Hom(T',B)=0, B belongs to T, and the intermediate torsion class
T intersect {}^perp B contains T' and excludes B, so must equal T'.
Thus H' is the HRS heart of T'. The heart lemma and Claim 2 make T'
bicompact. Vector-space duality proves the upper-cover assertion.

## Audited ingredients and limits

- Parth Shimpi, *Torsion pairs and 3-fold flops*, arXiv:2502.05146v2,
  `source/mainv2.tex`, lines 3683–3763, proposition
  `prop:sbrickqAcorrespondence` and its stated dual: in a tilt of a length
  category, semibrick generation is equivalent to occurrence of simple
  subobjects, and dually for quotients. The same passage identifies
  shifted lower labels and unshifted upper labels with heart simples.
- Ringel, arXiv:2411.18427v4, `source/bricks5.tex`, lines 295–328 and
  784–804: finite semibrick generation characterizes compact torsion
  classes. These facts justify the precise portion of Claim 2 used here.
- Marks–Stovicek, *Torsion classes, wide subcategories and localisations*,
  arXiv:1503.04639v2, `source/arxiv-source.tex`, lines 347–355:
  functorially finite wide categories correspond to finite-dimensional
  ring epimorphisms with Tor_1 vanishing.

The argument does not require a finite torsion lattice or a length
assumption on the starting HRS heart. It does require that Filt_A(B)
be a finite module category. The existence of only finite sums of B
does not suffice to represent the universal-extension functor.

## Canonical implications

Under the all-wide-functorially-finite hypothesis, loss of canonical
generation at a single cover is no longer a gap for a bicompact starting
class. Finite reachability or termination remains unproved. In particular,
the older suggestion that a non-length bicompact heart must eventually
encounter a non-wide neighbor presupposes a terminating path and is not
used here. No campaign target has been resolved by this result.
