# A finite two-way mutation correction of the section return

Date: 2026-10-10T07:49:00+09:00
Agent: /root/regular_ext_construction; recorded by /root.
Status: proved/agent; constructing proof, not independently audited.

This gives an actual perfect-kernel correction which changes both the
complementary input and the output placement. Its actual eventual counit
still fails at every exponent. The proof concerns one exceptional crossing;
it does not settle larger nonhereditary intermediate categories.

## Inputs and conventions

Let A be the ordinary rational 25-dimensional Liu–Shen algebra and P its
nonzero admissible universal phantom, in the right-orthogonal convention
P=thick(E,F,G)^perp. Let

```
D=Perf(C44⊗A),     C=Perf(C44⊗P),     i:C→D,     r=i^R.
```

The notation C44⊗P denotes the tensor product of enhancements. The following
canonical inputs are used without an independent audit:

- `threads/gorenstein-symmetry-counterexample/notes/2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md`, §§3–4: the ordinary C44, its matrix homomorphism Θ, and its actual 88-dimensional section bimodule Q.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-023119-universal-phantom-and-zero-kernel-classes.md`: P is universal, so K0(C)=0.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-003459-finite-projective-model-of-the-whole-phantom.md`: finite projective models for the phantom projection and its compact generator.

C44 has vertices 0,1,2, six arrows a,u,v,t,w,z on each adjacent level, and
relations x0 a1=a0 x1 for x=u,v,t,w,z, together with u0 v1=a0 w1 and
v0 u1=a0 z1. It has dimension44 and global dimension at most2. Its section
homomorphism has Θ(e_j)=I2 e_j and

```
Θ(a)=I2 a,  Θ(u)=E12 a,  Θ(v)=E21 a,
Θ(w)=E11 a, Θ(z)=E22 a, Θ(t)=[[t,u],[v,w]].
```

Q is the row module C44^(1×2), left scalar action and right action q·c=qΘ(c).
Set f=Q⊗^L_(C44)− on C. All constructions below are finite perfect kernels
over the ordinary 1100-dimensional finite-global-dimension base C44⊗A.

## Actual correction and the changed admissible image

Choose exceptional objects E0∈{}^perp C and D0∈C^perp. Orthogonality means
all derived Hom groups vanish, and exceptional means RHom(T,T)=k. For
example, tensor a C44 vertex projective with G to obtain E0, and tensor a
C44 vertex projective with S_A E to obtain D0. These lie in the required
orthogonals by the exceptional collection and Serre duality. Finite complexes
for the latter are obtained from the original E resolution by Nakayama and
finite projective replacement.

For an exceptional T write the actual left-mutation kernel as

```
L_T(Z)=Cone(T⊗RHom(T,Z) --evaluation→ Z).
```

Define

```
F=L_D0 i f r L_E0.
```

This is a specified finite functor with specified maps, not merely a class
in a Grothendieck group. On i(C), L_E0 is the identity. Also rL_D0=r since
rD0=0. Thus rF i=f: its first localized step on every original phantom
witness is the original section step. An iterated intertwining is not
asserted.

Set i'=L_D0 i. This is fully faithful. Indeed, L_D0 iY is in D0^perp,
and the evaluation triangle, together with Hom(iX,D0[*])=0, identifies
Hom(L_D0 iX,L_D0 iY[*]) with Hom(iX,iY[*]). The perfect-kernel functor i'
has compact adjoints, hence its image is admissible. Although ri'=Id_C,
r need not be the right adjoint of i'.

Put A'=f r L_E0. Then F=i'A', and its compressed return is

```
A'i'=fB,     B=r L_E0 L_D0 i.
```

The transfer theorem in [admissible-image transfer](2026-10-10-074900-admissible-image-counit-transfer.md) uses the
actual right adjoint (i')^R. It implies that an eventual counit for F would
give one for fB.

## The actual rank-one correction map

Let M=RHom_D(E0,D0) and h(X)=RHom_D(D0,iX). The first mutation triangle is

```
D0⊗h(X) → iX → i'X → D0⊗h(X)[1].
```

Since RHom(E0,iX)=0, its connecting map gives the natural identification

```
RHom(E0,i'X)=M⊗h(X)[1].
```

Apply the E0 evaluation triangle and then r. Since ri'X=X, this yields

```
B(X)=Cone(rE0⊗M⊗h(X)[1] --γ_X→ X).                (1)
```

Here γ is exactly the composite induced by evaluation E0⊗RHom(E0,i'X)→i'X
and r, using the preceding connecting isomorphism. Formula (1) retains its
extension map; no splitting or nonzero assertion about γ is inferred from
dimensions. Let Y=i^L D0 and X1=rE0⊗M[1]. Adjunction identifies h with
RHom_C(Y,−), so the source of γ is the rank-one functor

```
K(Z)=X1⊗RHom_C(Y,Z).
```

## Why B is conservative

This argument works for every natural map K→Id_C. Since K0(C)=0,
χ RHom_C(Y,X1)=0. If B(Z)=0, (1) gives Z≅KZ. For nonzero Z put
V=RHom(Y,Z); it is nonzero, since otherwise KZ=0. Applying RHom(Y,−)
to this isomorphism gives

```
V≅RHom(Y,X1)⊗V.
```

All complexes have finite total cohomology. Künneth therefore forces
dim H*RHom(Y,X1)=1. This contradicts its zero Euler characteristic. Hence
Z=0. This proof needs neither formality nor a special grading of M.

## The section is conservative but not essentially surjective

Let J=rad(C44), R0=C44/J, and T=R0⊗^L_(C44)−, retaining the phantom
coefficient. Because Θ preserves J and is the scalar diagonal map on R0,
the actual quotient bimodule calculation gives

```
Tf ≅ (T−)⊕(T−).                                    (2)
```

There are no omitted Tor terms in this calculation: Q is left-free, and
R0⊗_(C44)Q=R0^(1×2) with the indicated right action. T is conservative.
Indeed R0 generates Perf(C44^op), since every simple is a summand of R0
and every finite-dimensional right C44-module has a finite composition
series; C44 itself therefore belongs to thick(R0). Tensoring the same
finite constructions with an object shows that T(X)=0 implies X=0.
Equation (2) now proves f conservative.

Choose a nonzero indecomposable Z in P and a vertex projective C44 e_j.
The object (C44 e_j)⊗Z has T-image Z at vertex j and zero elsewhere. It
cannot equal f(Y), since (2) would give Z≅U⊕U at that vertex, impossible
for a nonzero indecomposable in a proper idempotent-complete category.
Thus f is not essentially surjective. This uses actual direct summands,
not phantom Euler classes.

Consequently fB is conservative and is not essentially surjective: its
essential image is contained in that of f. A conservative functor with a
right adjoint and eventual counit is an equivalence. Conservativity first
removes the iterated functor from the counit; the triangle identity then
makes the image of the unit invertible, and conservativity makes the unit
itself invertible. This excludes an eventual counit for fB and hence for F.

## Exact remaining scope

The conclusion holds for every pair of exceptional objects in the stated
opposite orthogonals, and every concrete evaluation map they induce. It
allows complementary inputs and outputs to change and does not assume
that the correction is killed by the original localization. It covers only
the one-exceptional-crossing construction above. A correction factoring
through a nonhereditary category containing a phantom need not have the
rank-one form or the conservativity just proved. No computation or expanded
endomorphism algebra was allocated, and no ordinary GSC counterexample is
claimed.

## Canonical implications

The one-exceptional-crossing correction of the finite section return is closed. Its full output placement changes, but its actual compressed return remains conservative and not essentially surjective. Larger nonhereditary crossing categories remain outside this result.
