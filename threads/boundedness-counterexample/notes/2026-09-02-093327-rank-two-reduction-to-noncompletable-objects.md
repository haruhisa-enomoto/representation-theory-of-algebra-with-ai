Date: 2026-09-02T09:33:27+09:00
Agent: claude
Type: proof

# An oversized presilting object has no almost-complete silting summand; in rank two every summand is non-completable

## Scope

`T` is a Hom-finite Krull--Schmidt triangulated category over a field that
has a silting object; the case of interest is `T=K^b(proj-A)` for a
finite-dimensional algebra `A` with `n=n(A)` simple modules.  A presilting
object is *partial silting* if it is a direct summand of a silting object
(Aihara--Mizuno, arXiv:1509.07387v3, TeX lines 592--594); otherwise it is
*non-completable*.  Liu--Zhou call the existence of a completion the
*Complement Question* and the question whether a presilting object with
`n` summands is silting the *Rank Question* (arXiv:2302.12502, TeX lines
281--290); the first has a negative answer by their example, the second by
Chang--Tang's full-rank non-silting presilting object.  The question behind
`boundedness-counterexample:41`, whether a presilting object can have more
than `n` summands, is a third one.  This note reduces it, in rank two, to
non-completable objects.

## Result

**Theorem 1.**  Let `P` be a basic presilting object of `T` and let `P'` be a
direct summand of `P` for which there is an indecomposable `W` with
`P' direct-sum W` silting.  Then for every indecomposable summand `Y` of `P`
not in `add P'`, the object `P' direct-sum Y` is silting.  Consequently
`P=P' direct-sum Y` for such a `Y`, so `|P|=|P'|+1`.

**Corollary 2.**  If `P` is a basic presilting object with `|P|>n`, then no
direct summand of `P` with `n-1` indecomposable summands is partial silting.
For `n=2`: no indecomposable summand of `P` is partial silting, so an
oversized presilting object in rank two consists of pairwise compatible
non-completable presilting objects, no two of which form a silting pair.

**Corollary 3 (rank two).**  Let `n(A)=2`.  If every presilting
indecomposable object of `K^b(proj-A)` is partial silting, then every basic
presilting object has at most two summands, and the Boundedness Conjecture
holds for all `A`-modules of finite projective dimension.  In particular it
holds for silting-discrete algebras of rank two.

**Corollary 4 (detectors, rank two).**  A rigid indecomposable object whose
class in `K_0(T)` is zero or not primitive is non-completable.  Two
compatible objects with linearly dependent classes are both non-completable.

## Evidence

### Proof of Theorem 1

Write `P_0=add P'`, `S=thick P_0`, `U=T/S`, and let `rho:T->U` be the
quotient functor.  Iyama--Yang's silting reduction (arXiv:1408.2678v3)
applies: condition (P1), functorial finiteness of `P_0`, holds because `T`
is Hom-finite and `P_0` is the additive closure of one object; condition
(P2), vanishing of `Hom(X,P_0[l])` and `Hom(P_0,X[l])` for `l>>0`, holds
because `T` has the silting subcategory `add(P' direct-sum W)` containing
`P_0` (TeX lines 1041--1046, citing their Lemma at line 384).  Let

```text
Z = {X : Hom(P_0, X[i]) = 0 = Hom(X, P_0[-i]) for all i>0}
```

(TeX lines 1053--1056).  Their Theorem `equivalence` (line 1059) and Lemma
`fully faithful` (lines 1152--1160) give an equivalence `Z/[P_0] -> U`
under which, for `M,N` in `Z`, `Hom_T(M,N[l])` maps bijectively onto
`Hom_U(rho M, rho N[l])` for `l>0`; their Theorem `t:triangle-equivalence`
(line 1259) makes it a triangle equivalence.  Since `Z` is closed under direct summands in the
Hom-finite Krull--Schmidt category `T`, the additive quotient `Z/[P_0]` and
hence `U` are Hom-finite and Krull--Schmidt (the argument of their Corollary
`cor:relative-singularity-cat`, TeX lines 1402--1410).  Their Theorem
`t:silting-reduction` (lines 1299--1301) states that `rho` induces
bijections from the silting, respectively presilting, subcategories of `T`
containing `P_0` onto the silting, respectively presilting, subcategories
of `U`.

Because `P' direct-sum W` is basic, `W` is not in `add P'`, so `rho(W)` is
nonzero; its endomorphism ring `End_T(W)/[P_0](W,W)` is a nonzero quotient
of a local ring, hence local, so `rho(W)` is indecomposable.  By the silting
bijection `rho(W)` is a silting object of `U`.  Aihara--Iyama's theorem on
categories with an indecomposable silting object (arXiv:1009.3370v2,
Theorem `indecomposable case`, TeX lines 770--773) gives

```text
silt U = { rho(W)[i] : i in Z }.
```

Hence for every silting object `Q` of `U` and every `l>0` the interval
`{Q' : Q >= Q' >= Q[l]}` in `silt U` has at most `l+1` elements, so `U` is
silting-discrete in the sense of Aihara--Mizuno (Definition at TeX lines
338--344).  `U` also satisfies their standing hypothesis that `add X` is
functorially finite for every object `X` (TeX lines 298--303), because `U`
is Hom-finite: a basis of `Hom_U(X,Y)` assembles into a right
`add X`-approximation of `Y`, and dually.  Their Theorem
`Bongartz: silting-discrete` (TeX lines 634--635) then says that every
presilting object of `U` is partial silting.

Now let `Y` be an indecomposable summand of `P` outside `add P'`.  The
object `P' direct-sum Y` is presilting, being a summand of `P`, and its
additive closure contains `P_0`; by the presilting bijection its image
`add rho(Y)` is a presilting subcategory of `U`, and `rho(Y)` is nonzero and
indecomposable by the argument used for `W`.  Being partial silting,
`rho(Y)` is a direct summand of a silting object of `U`, which is some
`rho(W)[i]`; both are indecomposable, so `rho(Y)` is isomorphic to
`rho(W)[i]` and `add rho(Y)` is a silting subcategory of `U`.  By the
silting bijection there is a silting subcategory `M` of `T` containing `P_0`
with `rho(M)=add rho(Y)`; by injectivity of the presilting bijection,
`M=add(P' direct-sum Y)`.  So `P' direct-sum Y` is silting.  Finally,
Proposition 1 of
[2026-09-02-070642-oversized-presilting-admissibility-gate.md](2026-09-02-070642-oversized-presilting-admissibility-gate.md)
(claim 47) says that a silting direct summand of a basic presilting object
is the whole object, so `P=P' direct-sum Y`.

### Proof of Corollary 2

If a summand `P'` of `P` with `n-1` summands were partial silting, it would
have a silting completion `P' direct-sum W` with `W` indecomposable, since
basic silting objects have exactly `n` summands (Aihara--Iyama, TeX lines
803--813).  Theorem 1 then gives `|P|=n`.  For `n=2` a partial silting
indecomposable is such a `P'`.  The last clause is claim 47.

### Proof of Corollary 3

Let `P` be basic presilting with `|P|>=3` and `X` any summand; `X` is
partial silting by hypothesis, so Corollary 2 is contradicted.  A basic
self-orthogonal module of finite projective dimension with more than two
summands would give, through its minimal projective resolutions, a basic
presilting object with the same number of summands (the converse half of
claim 41, valid over any field); hence none exists.  Silting-discrete
algebras satisfy the hypothesis by Aihara--Mizuno's theorem.

### Proof of Corollary 4

If `X` is partial silting, its class belongs to a basis of `K_0(T)`
(Aihara--Iyama, Theorem `grothendieck`, TeX lines 803--806), hence is
primitive and nonzero.  If `X,Y` are compatible with dependent classes and
`X` were partial silting, Theorem 1 with `P'=X` would make
`X direct-sum Y` silting, whose classes form a basis, a contradiction; by
symmetry the same holds for `Y`.

### Where the argument stops

In rank two the remaining case is a presilting object all of whose summands
are non-completable.  Reducing at such a summand `X` gives a Hom-finite
Krull--Schmidt triangulated category `T/thick X` with no silting object at
all, in which the other summands become presilting objects, and no known
result bounds their number.  The only known non-completable presilting
objects (Liu--Zhou) live over gentle algebras of global dimension two, where
the count bound holds by the surface model; none is known over a non-gentle
rank-two algebra.  So the rank-two problem is now exactly:

- proof side: show that every presilting indecomposable over the algebra
  is partial silting, that is, answer the Complement Question positively
  for it; Corollary 3 then gives finite-pd Boundedness;
- counterexample side: find non-completable presilting indecomposables,
  for which Corollary 4 gives a cheap sufficient test, and then three of
  them pairwise compatible with all pairs non-silting.

## Canonical implications

- No summand of size `n-1` of an oversized presilting object is partial
  silting; in rank two every summand is non-completable.  All previously
  recorded rigid objects over the rank-two hosts are partial silting, since
  they are two-term or mutation-generated, so none can be a summand of a
  counterexample.
- Finite-pd Boundedness holds over every rank-two algebra whose presilting
  indecomposables are all partial silting, in particular over
  silting-discrete ones; proving that property for the rank-two hosts is
  now the proof route, and non-completable rigid objects are the only
  counterexample material.
