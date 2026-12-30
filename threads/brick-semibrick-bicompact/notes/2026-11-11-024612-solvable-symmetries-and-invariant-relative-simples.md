# Solvable symmetries and invariant relative simples

Date: 2026-11-11T02:46:12+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional algebra over an algebraically closed field k
of arbitrary characteristic. Modules are finite-dimensional right modules.
Let (T,F) be bicompact, with finite lower and upper canonical semibricks
D,U, and H=F[1]*T. Let B be a smooth connected solvable affine algebraic
group acting rationally on A by algebra automorphisms.

We use Claims 97, 168 and 169 at their recorded evidence levels: canonical
labels have open orbits; proper heart-subquotients cannot cycle; and heart
length is constant in connected families lying in T or F[1].

## Theorem

There is a smooth connected solvable group Gamma mapping onto B, with
central torus kernel, which acts compatibly on all the canonical labels.
Compatibility means

    gamma(v a) = gamma(v) b_gamma(a).

For each label consider its projective varieties of A-submodules, with
the induced Gamma action. Then:

1. Every Gamma-equivariant module in T admits a filtration by
   Gamma-invariant submodules whose factors are relative T-simple in
   the ordinary module category. The dual assertion holds in F.
2. If T is not functorially finite, each relative-simple side has an
   infinite semibrick of one dimension vector and infinite H-length
   (shifted on the F side), consisting of Gamma-equivariant modules.
   Their members are, up to underlying A-isomorphism, quotients by
   Gamma-invariant submodules of lower labels, respectively invariant
   submodules of upper labels.
3. On each boundary, some label has a positive-dimensional connected
   component of a Gamma-fixed submodule variety all of whose quotients,
   respectively shifted submodules, have infinite H-length.

Consequently, T is functorially finite if the Gamma-invariant quotients
of the lower labels have only finitely many underlying isomorphism
types, or if the invariant submodules of the upper labels do. Finite
fixed-point sets on all submodule varieties on either boundary suffice.

Taking B to be a grading torus gives the symmetry underlying Claim 172.
Here unipotent automorphisms can impose further invariance conditions.
There is no assertion that these fixed loci are finite for arbitrary A.

## 1. A common group acting on the labels

For a label V, choose a representation rho_V on its underlying vector
space. Twisting by B preserves the isomorphism class of V. Indeed, B
fixes every irreducible component of the representation variety because
it is connected. By Claim 97 the orbit of V is open. Its component has
only one open change-of-basis orbit, so every twist of V is isomorphic
to V. This also shows that twisting preserves T=T(D) and F=F(U).

Inside B times the product of GL(V) over all labels define the closed
algebraic group of tuples (b,(h_V)) satisfying

    h_V(v a) = h_V(v) b(a)

for every V,v,a. Its projection onto B is surjective on k-points. Its
kernel is the product of Aut_A(V)=k^*, because the labels are bricks.
These independent scalar factors are central.

Take the reduced identity component and call it Gamma. Over the perfect
field k this is smooth. Its image is still B: that image is a closed
subgroup of finite index, and B is connected. The whole kernel torus
lies in Gamma because it is connected. Thus Gamma is a central extension
of B by a torus and is connected and solvable. Its tautological actions
give the promised simultaneous compatible actions on the labels.

For any Gamma-equivariant modules X,Y the vector space Hom_A(X,Y) is a
rational Gamma representation under conjugation. Invariant submodules
and their quotients inherit compatible actions. No splitting of the
central extension, and no choice of independent incompatible lifts on
different labels, is needed.

## 2. A minimum-rank semi-invariant map

For a nonzero f in Hom_A(X,Y), consider the orbit of its line [f] in the
projective space P Hom_A(X,Y). Its closure is nonempty and projective.
Borel's fixed-point theorem gives a Gamma-fixed line [f_0] in this
closure. The rank-at-most-r loci are closed, so

    0 < rank f_0 <= rank f.                              (1)

The line being fixed means that gamma f_0 gamma^{-1} is a scalar
multiple of f_0. Consequently its kernel and image are invariant.
We need a semi-invariant map, not an invariant vector in Hom_A(X,Y).

Let X be nonzero, equivariant and in T. Choose a nonzero T-submodule J
of X of least ordinary dimension. Some lower label D_i maps nontrivially
to J: T=Filt Fac D, so J has a nonzero bottom submodule in Fac D. The
image of a nonzero component map lies in T and hence equals J by its
minimality. Compose D_i->J with J->X and apply (1).

The resulting nonzero invariant image is in T and has dimension at most
dim J. It therefore has dimension dim J and is relative T-simple in the
ordinary module category. Quotient X by it and repeat. This terminates
by ordinary dimension and gives assertion 1. Dually, use a minimum-size
nonzero F-quotient, its embedding into an upper label, and (1).

In particular, an equivariant relative T-simple X is the image of a
semi-invariant epimorphism D_i->X: apply the fixed-line theorem in the
projective Hom space, where every nonzero map is surjective. Its kernel
is invariant. Dually, an equivariant relative F-simple embeds into an
upper label by a semi-invariant map. Character twists of the actions
can occur; all isomorphism counts in the theorem forget those actions.

## 3. An infinite-length obstruction can be made invariant

Suppose H is not a length category. Then some relative T-simple has
infinite H-length and is a quotient D_i/K, by Claims 81 and 168. Fix
the ordinary dimension of K and take its connected component Z in the
projective A-submodule variety of D_i. Every quotient parametrized by
Z is in T, and Claim 169 makes every one of them infinite in H-length.

The connected group Gamma preserves Z. The reduced variety Z is
projective and nonempty, so Borel's theorem gives an invariant submodule
K_0 in Z. The quotient D_i/K_0 is equivariant and still has infinite
H-length. Its invariant relative-simple filtration from Section 2 has
an infinite-length equivariant factor X.

The claim that the obstruction remains infinite uses constancy on the
whole connected family. Upper semicontinuity of matrix rank alone
would not justify this step.

## 4. Invariant dependency rays

For such an equivariant relative T-simple X choose a semi-invariant
epimorphism D_i->X. Its kernel K is in F and is invariant. In H there
is an exact sequence

    0 -> D_i -> X -> K[1] -> 0.

Thus K[1] has infinite H-length. Its invariant relative F-simple
filtration gives an equivariant factor Y with Y[1] of infinite length.
Embed Y semi-invariantly into an upper label U_j. The quotient U_j/Y
is equivariant and belongs to T, and in H

    0 -> U_j/Y -> Y[1] -> U_j[1] -> 0

is exact. An invariant relative T-simple factor of U_j/Y has infinite
H-length. Repeating gives an alternating dependency ray, entirely in
equivariant modules. Each successor is a proper heart-subquotient, so
Claim 168 rules out repetitions of underlying isomorphism classes.

All T-side vertices are invariant quotients of the fixed finite lower
boundary and all F-side vertices are invariant submodules of the fixed
upper boundary. Their ordinary dimensions are bounded. On each side,
infinitely many have one dimension vector. Nonzero maps between relative
T-simples are surjective, and nonzero maps between relative F-simples
are injective; equal dimensions make them isomorphisms. Thus each
selected set is an infinite semibrick, proving assertion 2.

Choose one label and one submodule dimension occurring infinitely often.
The corresponding invariant submodules give infinitely many points of
the Gamma-fixed locus in its projective submodule variety. This fixed
locus is closed and has finitely many connected components. One has
positive dimension and contains an infinite-length point. Claim 169
makes all its quotients, respectively shifted submodules, infinite in
heart length. This proves assertion 3 and the finite-type criterion.

## Source and scope checks

The group-theoretic input is J.S. Milne, *Algebraic Groups: The Theory
of Group Schemes of Finite Type over a Field*, corrected 2022 printing,
[Corollary 17.3, printed page 353](https://www.jmilne.org/math/Books/iAG2022.pdf#page=364).
The immediately preceding convention requires the acting group to be
smooth and connected; Corollary 17.3 adds solvability and a nonempty
complete scheme. These hypotheses hold for Gamma and for each
projective orbit closure or connected submodule-variety component used
above. In positive characteristic we explicitly took the reduced
identity component; the fixed-point assertion is not being applied to
an arbitrary nonsmooth group scheme. The theorem and the warning about
smoothness were checked in the author's public PDF.

The scalar kernel of Gamma acts trivially on every label submodule
variety. No finiteness of its fixed points follows from solvability:
the theorem guarantees existence, not isolation. The trivial group
recovers the original obstruction and supplies no new finiteness.
Inner automorphisms also give no additional restriction on submodules:
for b(a)=u^{-1}au, multiplication v->vu is a compatible lift on a right
module and preserves every A-submodule. On a brick every other lift
differs by a scalar, so it has exactly the same invariant submodules.
The useful extra symmetries must act nontrivially on the label submodule
varieties.

## Canonical implications

The grading test can be strengthened by unipotent symmetries of the
algebra. A bicompact counterexample must retain positive-dimensional
fixed submodule loci even after imposing any such connected solvable
action. This provides a further test for the Weyl and other symmetric
models, without claiming that their fixed loci have been classified.

Claim 172 retains its separate, precise integer-grading and graded
dimension-vector conclusions used in the finite-window theorem. The
present result supplies the general compatible-action and semi-invariant
map mechanism. It does not settle Asai or any full network target.
