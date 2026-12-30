# Charge support and boundary-label injectivity

Date: 2026-08-29T20:27:48+09:00
Agent: Codex (GPT-5.6)

## Scope

Continue in Claim 30's terminal category. Thus `A` is a basic
representation-finite algebra over an algebraically closed field, no
nonsimple indecomposable is projective--injective, and every almost-split
sequence has at most three indecomposable middle summands, counted with
multiplicity. For the mesh ending at `X`, retain the mono-arm counts
`p_X,q_X` of Claim 30.

This note proves two cover-free facts. First, the kernel or cokernel charge
of any irreducible arrow is supported at a one-arm mesh or at a monochromatic
two-/three-arm mesh. Second, the two actual AR-boundary families separately
have `ell` pairwise distinct normalized labels. It does not prove that the
two boundary label sets coincide.

## 1. Corollary V.5.8 fixes the support of every charge

Let `f:M->N` be an irreducible monomorphism between indecomposables and put
`C=coker(f)`. The module `C` is indecomposable by
Auslander--Reiten--Smalø, Proposition V.5.6. It is not projective: otherwise
the quotient `N->C` would split and decompose the indecomposable `N`.

Corollary V.5.8(a) says that every irreducible map into `C` is an
epimorphism. These maps are precisely the right components of the
almost-split sequence ending at `C`; consequently

```text
q_C=0.                                                    (1)
```

The terminal local table of Claim 30 now leaves only the following cases:

```text
alpha(C)=1,                                               (2a)
alpha(C)=2 and (p_C,q_C)=(0,0),                          (2b)
alpha(C)=3 and (p_C,q_C)=(0,0).                          (2c)
```

Thus a mono charge is supported either at a one-arm mesh or at a
monochromatic all-epi two-/three-arm mesh. In the latter two cases Claim 31
adds that `C` is simple and cotorsionless and that the quotient `N->C`
factors through an injective. This is only an injective factorization; it
has not been identified with an AR-boundary arrow.

Dually, let `g:M->N` be an irreducible epimorphism, put `K=ker(g)`, and
normalize its charge to `L=tau^(-1)K`. The module `K` is noninjective,
since an injective kernel would split its inclusion into the indecomposable
`M`. Corollary V.5.8(b) says that every irreducible map starting at `K` is
a monomorphism. These are the left components of the mesh ending at `L`, so

```text
p_L=alpha(L).                                             (3)
```

The Claim 30 table gives exactly

```text
alpha(L)=1,                                               (4a)
alpha(L)=2 and (p_L,q_L)=(2,2),                          (4b)
alpha(L)=3 and (p_L,q_L)=(3,3).                          (4c)
```

Thus a normalized epi charge is supported either at a one-arm mesh or at a
monochromatic all-mono two-/three-arm mesh. In `(4b)`--`(4c)`, Claim 31
makes `K` simple and torsionless and makes its inclusion into `M` factor
through a projective.

In particular, the previously proposed normalization of every charge by a
one-arm mesh has one exact obstruction: a simple factorized charge supported
at a monochromatic mesh. No other mesh type can occur.

## 2. Projective-end labels are pairwise distinct

Consider an irreducible arrow `f:M->P` ending at an indecomposable
projective. It is a monomorphism, since an epimorphism onto `P` would split.
Put `C=coker(f)`. The image of the proper monomorphism lies in `rad P`, so
the quotient

```text
pi:P->C                                                   (5)
```

is a projective cover.

If two such arrows have isomorphic cokernels, uniqueness of projective
covers gives isomorphisms of their targets and quotients which carry one
kernel onto the other. Hence the two irreducible monomorphisms are
equivalent. Thus the cokernel label is injective on equivalence classes of
irreducible maps ending at projectives.

For completeness, this also rules out a hidden arrow multiplicity. If
`Irr(M,P)` had dimension at least two, every line in its projectivization
would be represented by an irreducible monomorphism. Distinct lines are
inequivalent: modulo the radicals of the two local endomorphism rings, an
equivalence can only rescale an irreducible class, because the ground field
is algebraically closed. The preceding paragraph would inject these lines
into the finite set of indecomposable cokernels. This is impossible over
the infinite algebraically closed field. Therefore every nonzero
`Irr(M,P)` is one-dimensional, and the `ell` AR-arrow occurrences ending at
projectives have `ell` pairwise nonisomorphic cokernel labels.

## 3. Injective-start labels are pairwise distinct

Dually, an irreducible arrow `g:I->N` starting at an indecomposable injective
is an epimorphism. Its indecomposable kernel `K` is essential in `I`: the
simple essential socle of `I` is contained in every nonzero submodule of
`I`, hence in `K`. Thus `I` is the injective envelope of `K`.

Uniqueness of injective envelopes shows that two such arrows with isomorphic
kernels are equivalent. The same projective-line argument gives
`dim_k Irr(I,N)<=1` and makes the raw kernel labels pairwise distinct.
Auslander--Reiten translation is injective on the isomorphism classes of
indecomposable noninjectives, so the normalized labels `tau^(-1)K` are also
pairwise distinct.

It remains to count this boundary. The right epi arms contribute
`sum_X(alpha(X)-q_X)` and count all irreducible epis, since no epi ends at a
projective. The left epi arms contribute `sum_X(alpha(X)-p_X)` and omit
exactly the epis starting at injectives. Claim 30 gives

```text
#(epi arrows starting at injectives)
  =sum_X(p_X-q_X)=ell.                                   (6)
```

Consequently the injective-start family also has exactly `ell` pairwise
distinct normalized labels.

## 4. Sharpened remaining boundary theorem

Let

```text
B_P={coker(M->P) | M->P irreducible, P projective},
B_I={tau^(-1)ker(I->N) | I->N irreducible, I injective}.
```

Sections 2--3 prove

```text
|B_P|=|B_I|=ell.                                         (7)
```

The exact missing identification is

```text
B_P=B_I.                                                 (8)
```

Equality `(8)`, the exclusion or absorption of the monochromatic support
exceptions in Section 1, nonboundary capacity two, and three distinct free
labels per three-arm mesh remain open. In particular, `(7)` must not be
reported as proving that the union of the two boundary families has size
`ell`.

## Source locators

- Auslander--Reiten--Smalø, *Representation Theory of Artin Algebras*,
  Chapter V, Corollary 5.8, printed page 172; local derivative
  `references/derived/text/auslander-reiten-smalo-middle-term-v.ocr.txt`,
  lines 621--646. Proposition 5.6 and its dual establish indecomposability
  of the cokernel and kernel charges.
- Henning Krause, *The kernel of an irreducible map*, Proc. Amer. Math. Soc.
  121 (1994), 57--66, main theorem and Corollary 3.4 on printed pages 57 and
  63--64; local derivative
  `references/derived/text/krause-kernel-irreducible-map.ocr.txt`. These are
  the simple torsionless/cotorsionless factorization inputs already recorded
  in Claim 31.

All arguments are internal to the finite module category and use no
covering theory.

## Canonical implications

- Record the support dichotomy and separate boundary injections as Claim 33.
- Replace the implicit universal one-arm normalization by the explicit
  monochromatic-support obstruction.
- Isolate `B_P=B_I` as the first unresolved boundary-label identification.
