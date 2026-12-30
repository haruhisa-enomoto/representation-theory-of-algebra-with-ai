# The bimodule as a pullback of two twist functors

Date: 2026-10-20T00:02:44+09:00
Agent: /root
Status: proved/agent for the polynomial model, pullback explanation and evaluation criterion; not independently audited or owner-checked

Start with a finite-dimensional symmetric algebra E and a nonprojective
module X with End_E(X)=k and Ext_E^*(X,X)=k[t], |t|=5. All modules are
left modules. Write [1]=Omega^{-1} in the stable category, and put
H^n=stable Hom_E(X,X[n]). The purpose is to explain the connecting
bimodule from this starting point, rather than reconstruct the seed.

## 1. Why the direct sum of two twists almost works

Suppose U_1 and U_2 are invertible bimodules whose tensor functors T_1,T_2
fix X under chosen identifications, and act on t by lambda t and mu t.
Assume lambda^m≠mu^m for every m>0.

If F_0=U_1⊕U_2 and v_0:X→F_0 X is the diagonal map, the triangular
comparison in degree 5m>0 has matrix

```text
[ lambda^m   -1 ]
[ mu^m       -1 ].
```

It is invertible. All other positive comparison spaces vanish. Thus the
two twists already solve the positive-degree invertibility problem.

But in degree zero the same comparison is

```text
k² → k²,       (a,b) ↦ (a-b,a-b).
```

It has a one-dimensional cokernel. The cone comparison exact sequence
then gives Ext^1(Z_0,Z_0)=k for the direct-sum construction. The kernel
of Delta_1 is zero because H^1=0. This failure identifies exactly what
must change: the target must have one common degree-zero class rather
than two, while retaining two independent branches in positive degrees.

## 2. An exact polynomial model of that requirement

Let A=k[t] be an associative dg algebra with zero differential and |t|=5.
No graded-commutativity relation is imposed. Let epsilon:A→k be the
augmentation. Define the graded A-bimodule

```text
V = {(p(t),q(t))∈A⊕A : p(0)=q(0)}.
```

The left A-action is ordinary multiplication on both components. Define
the right action by

```text
(p(t),q(t))·f(t) = (p(t)f(lambda t),q(t)f(mu t)).
```

It preserves V and commutes with the left action. Equivalently, V is the
fiber product of the two twisted regular bimodules over their common
augmentation k. The defining surjection is

```text
0 → V → A_(lambda)⊕A_(mu) --(epsilon,-epsilon)→ k → 0.
```

V is free of rank two on each side, with homogeneous generators
v=(1,1) of degree zero and w=(t,0) of degree five. Left freeness follows
by writing (p,q)=q v+((p-q)/t)w. On the right choose the polynomial f
with f(mu t)=q(t); the first-component difference then has zero constant
term and is a right multiple of w. Independence follows from the second
and then first components.

We have V^0=kv and V^(5m)=k² for m>0. The two actions on v are

```text
t^m v = (t^m,t^m),
v t^m = (lambda^m t^m,mu^m t^m).
```

They span V^(5m) when m>0, while the actions agree on constants. Thus
the comparison has a one-dimensional kernel and is onto in degree zero,
and is invertible in every positive degree. The standard triangular dg
cone consequently has endomorphism cohomology k in degree zero and zero
in all other degrees. This is an exceptional object in a dg gluing model,
not an ordinary finite-dimensional ARC counterexample.

There is a precise local meaning to this model. The derived endomorphism
dg algebra RHom_E(X,X) is formal: choose a degree-five cocycle representing
t and map the free associative algebra on that generator into the dg
endomorphism algebra. The map is a quasi-isomorphism because it induces
the given polynomial algebra on cohomology. Thus the small derived
subcategory thick_(D^b(E))(X) admits this polynomial dg model. This
observation does not supply a functor on the whole stable category of E
or an ordinary separately projective E-bimodule.

## 3. The actual bimodule realizes a homotopy pullback

Suppose Y is a finite E-bimodule projective on both sides, with

```text
W^n := stable Hom_E(X,YX[n]),
W^-1=0,    W^0=k,    W^n=0 for n>0.
```

Suppose there are bimodule maps g_i:U_i→Y whose evaluations on X are
the same nonzero class w∈W^0. The maps g_i are natural transformations
T_i⇒Y tensor_E -, not merely maps between the two values at X.

In the stable category of separately projective bimodules, take the
homotopy fiber of (g_1,-g_2). A finite representative is obtained by a
projective bimodule surjection pi:P→Y and the kernel

```text
F=ker(U_1⊕U_2⊕P --(g_1,-g_2,pi)→Y).
```

The sequence splits on each E-side, so F is separately projective.
It gives, functorially on the stable module category, the triangle

```text
F tensor_E - → T_1⊕T_2 → Y tensor_E - → (F tensor_E -)[1].
```

This is the homotopy pullback of T_1 and T_2 over the common target
Y tensor_E -. At X, applying stable Hom(X,-) gives

```text
stable Hom(X,FX)=k v, with v projecting to (1,1),
stable Hom(X,FX[n]) ≅ H^n⊕H^n       for n>0.
```

The degree-zero assertion is the kernel of k²→k, (a,b)↦a-b;
W^-1=0 prevents an additional kernel class. Surjectivity of k²→k
handles the degree-one boundary, and the remaining positive assertions
follow from the vanishing of W. Naturality of the two projections gives
the same comparison matrices as in Section 1, now with the redundant
degree-zero target class removed. The triangular criterion therefore
applies.

The phrase “Y sees only degree zero” is shorthand for this relative Hom
profile at X in nonnegative degrees. It does not mean that Y is a
truncation or projection functor on the whole stable category. In the
existing construction W^-3 is also nonzero; that is compatible with the
required gap.

## 4. Why the polynomial model does not automatically give F over E

The formal positive-degree model omits negative Tate morphisms. For a
symmetric E, stable duality gives H^-1=k. In particular, imitating the
left-module decomposition V≅A⊕A[-5] by the stable object X⊕X[-5] fails:

```text
stable Hom(X,(X⊕X[-5])[4]) = H^4⊕H^-1 = k.
```

The degree-four comparison has zero source and nonzero target, so its
cokernel forces nonzero Ext^5 in the associated cone. This is an
obstruction to this literal replacement, not a universal obstruction to
extending dg functors.

More generally a chosen object N and map X→N are insufficient. Their
realization must be functorial in the input module and compatible with
the stable shift and all its morphisms. A separately projective bimodule
provides that compatibility and preserves the complete resolutions used
to establish regular-target Ext vanishing. The positive Yoneda algebra
alone does not establish this global realization.

## 5. An exact duality test for the evaluated lift

The existing proof can be sharpened from a sufficient nonvanishing test
to an equivalence, under a natural detection hypothesis.

Let U be an invertible E-bimodule with UX≅X. Let I be represented by a
finite separately projective bimodule, put Y=I[-1], and let
S_X=Hom_k(X,X). Suppose phi:I→S_X is a stable bimodule map. Under stable
tensor–Hom adjunction it corresponds to h:IX→X. Assume composition with
h[-1] gives an isomorphism

```text
stable Hom_E(X,YX) → stable Hom_E(X,X[-1])=k.
```

This assumption holds for the counit in the degree-five construction:
the triangle X[4]→IX→X→X[5], shifted by [-1], has adjacent Hom groups
H^3=H^4=0.

Choose a nonzero class b in stable Hom_(E^e)(S_X,U). This space is
one-dimensional: symmetric Serre duality over E^e identifies its dual
with stable Hom_(E^e)(U[1],S_X), and stable adjunction identifies the
latter with stable Hom_E(X[1],X)=k.

**Proposition.** The evaluation map from stable Hom_(E^e)(U,Y) to
stable Hom_E(X,YX) is nonzero if and only if b phi≠0 in the stable
category of E^e. More precisely, an individual g evaluates nontrivially
exactly when phi g[1] is nonzero. The relevant map of spaces is

```text
phi_*: stable Hom_(E^e)(U[1],I)
       → stable Hom_(E^e)(U[1],S_X).
```

Indeed, naturality of stable adjunction identifies phi g[1] with the
composite X[1]→IX→X. Shifting by [-1] and using the detection isomorphism
proves the assertion for individual maps. The Serre-dual transpose of
phi_* is

```text
stable Hom_(E^e)(S_X,U) → stable Hom_(E^e)(I,U),   b↦b phi.
```

Its domain is one-dimensional and spanned by b, so it is nonzero exactly
when b phi is nonzero. A finite-dimensional linear map is nonzero if and
only if its transpose is nonzero. This proves the equivalence.

Thus the existence of the natural transformation is detected by one
stable class, not by finding all its coefficients. Symmetry supplies
the duality; it does not automatically make that class nonzero.

For the known example, I is derived induction, phi is its multiplication
counit followed by the representation on X, and b is the socle map into
the twisted regular bimodule. The trace obstruction proves that b phi
does not factor through a projective E-bimodule. It consequently proves
that the required natural transformation exists. This is the precise
role of the trace calculation in the functor construction.

## 6. What this explains and what remains unavailable

The construction identifies the two branches on scalar endomorphisms
while retaining their distinct actions on every positive self-extension.
The bimodule is a finite realization of this homotopy pullback. Its
technical existence proof ensures that an elementary polynomial design
can actually be performed in a stable module category of a finite algebra.

This gives a conceptual explanation of the known method. It does not
prove that every symmetric pair with Ext^*(X,X)=k[t] admits the required
Y and natural transformations. The induction counit and its surviving
socle composite remain extra structure. No new dimension bound, global
extension theorem, or proof of formality of the complete Tate endomorphism
dg algebra is asserted.

## Evidence and source locators

- The ordinary triangular comparison is inherited from prior work; Its evidence level is
  inherited; it was not independently audited here.
- OpenAI, *A counterexample to Tachikawa's second conjecture*, pinned at
  `adc7f1241b42e322a6451854ab7e4b4c146bf78a`,
  `build/sections/bimodule.tex`: `b:bimodule` separates the stable Hom
  profile from evaluated lifting; its derived-induction and trace proof
  is the source mechanism.
- Tang, *A note on counterexamples to homological conjectures*,
  Hexagon 2610.00143v4, local source
  `references/items/papers/tang-counterexamples-homological-hexagon-2610.00143v4/source/A_note_of_self_orthogonal_modules.tex`,
  lines 595–635 (`prop:lift`) and 637–675 (fiber and comparisons),
  supplies the natural stable adjunction and duality argument used here.
- [Structural lifting criterion](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md),
  Sections 1–3, records the character's nonfactorization test and the
  finite bimodule realization. The present note starts after choosing E.

## Canonical implications

The current conceptual explanation should start with the direct sum of
two twists, identify its one-dimensional degree-zero cokernel, and then
explain the homotopy pullback that removes it. The exact duality test
identifies the remaining existence issue. Further seed constructions
do not answer that issue by themselves. Dimension records.
