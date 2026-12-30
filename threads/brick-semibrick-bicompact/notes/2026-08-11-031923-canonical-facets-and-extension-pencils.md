# Canonical tau-tilting facets and extension pencils

Date: 2026-08-11T03:19:23+09:00
Agent: codex

## Canonical completion of an indecomposable tau-rigid module

Let `A` be a basic finite-dimensional algebra over an algebraically closed
field and let `T` be an indecomposable faithful tau-rigid `A`-module.  Put

```text
B=T/(rad End_A(T))T,          M=P(Fac(T)).
```

Then `T` is a summand of `M`.  Since `T` is faithful, so is `M`; hence the
support tau-tilting module `M` is a classical tilting module.  Write

```text
M=T direct-sum U_2 direct-sum ... direct-sum U_n
```

and let `g_T,g_2,...,g_n` be the g-vectors of its summands.  If
`b=dimvec(B)`, then

```text
g_T dot b=1,             g_i dot b=0  for i=2,...,n.       (1)
```

In particular, `b` is the primitive positive integral normal to the facet
spanned by `g_2,...,g_n` in the unimodular g-cone of `M`.

To prove (1), apply Asai's semibrick construction first to `T` and then to
`M`.  The two tau-rigid modules generate the same torsion class, so Asai's
theorem gives the same left-finite semibrick.  For `T` it is the singleton
`{B}`.  Thus

```text
ind(M/(rad End_A(M))M)={B}.                                (2)
```

In Asai's summandwise notation, the nonzero quotient in (2) has to occur at
the summand `T`: if it occurred at `U_i`, Asai's Hom-vanishing lemma would
give `Hom_A(T,B)=0`, contrary to the canonical epimorphism `T -> B`.
Therefore the two-term simple-minded object paired with the projective
presentation of `T` is `B`, while those paired with every `U_i` are shifted
modules.  Asai's Grothendieck-group duality now gives (1).  The g-matrix of
`M` is unimodular, so (1) also proves primitivity.

When `A` has two simple modules, write `M=T direct-sum U`.  Then, up to the
orientation fixed by positivity,

```text
g_U = plus-or-minus (b_2,-b_1),
||g_U||_1=dim_k B.                                         (3)
```

Moreover `Fac(U)` is the unique lower cover of `Fac(T)`.  Indeed
`Fac(U)` is properly contained in `Fac(T)`: equality would make the
singleton Asai semibricks of the indecomposable tau-rigid modules `T` and
`U` equal, contradicting the injectivity of the DIJ correspondence.  The
two-complements theorem applied to the almost complete pair `(U,0)` says
that its two completion torsion classes are `Fac(U)` and `^perp(tau U)`.
Since `M` is the other completion, `Fac(T)=^perp(tau U)`, and mutation at
`T` gives `P(Fac(U))`.  Asai's no-intermediate-torsion lemma says that a
left mutation has no torsion class, functorially finite or otherwise,
strictly between its two `Fac` classes.  Hence `Fac(U)` is a lower cover of
`Fac(T)`; it is the unique one because `Fac(T)=T(B)` is completely
join-irreducible.

Consequently, if a two-simple minimal counterexample to Enomoto's
conjecture existed, its cofinite family of faithful projective-dimension-one
indecomposable tau-rigid modules would contain an infinite chain

```text
... > Fac(T_2) > Fac(T_1) > Fac(T_0),                       (4)
```

in which every displayed inclusion is the unique lower cover,
`P(Fac(T_i))=T_i direct-sum T_(i-1)`, and the cover brick `B_i` satisfies

```text
dim_k B_i=||g_(T_(i-1))||_1.
```

The complement operation has at most one predecessor, because its upper
completion is the unique Bongartz completion.  Since only finitely many
projective-dimension-one tau-rigid modules in the minimal-counterexample
reduction are unfaithful, the infinitely many modules cannot all terminate
in distinct exceptional endpoints; this gives an infinite chain (4).
Thus the possible vanishing of the normalized DIJ quotient in claim 34 is,
in rank two, exactly an extreme drop between consecutive primitive rays of
one descending tilting chain.

The precise source inputs are:

- Adachi--Iyama--Reiten, *tau-tilting theory*,
  arXiv:1210.1036v4, source lines 479--490, 637--661, 800--817,
  1018--1042, and 1408--1435;
- Asai, *Semibricks*, arXiv:1610.05860v5, source lines 801--821,
  838--889, 1158--1210, 3125--3212, and 3380--3486;
- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and
  g-vectors*, arXiv:1503.00285v6, source lines 1010--1139.

## Extension pencils from a semibrick pair

Let `S,T` be bricks over an infinite field with
`End_A(S)=k=End_A(T)` (in particular, arbitrary bricks over an
algebraically closed field), and suppose

```text
Hom_A(S,T)=0=Hom_A(T,S),        dim_k Ext^1_A(S,T)>=2.       (5)
```

Choose one nonsplit extension `E_[xi]` for every point `[xi]` of a
projective line in `P Ext^1_A(S,T)`:

```text
0 -> T -> E_[xi] -> S -> 0.                                 (6)
```

Then the `E_[xi]` form an infinite semibrick.  Indeed, a morphism
`E_[xi] -> E_[eta]` preserves the copy of `T` and induces maps on `T` and
`S`, by the two Hom-vanishings in (5).  These induced maps are scalars
`a,b`, and compatibility of extension classes is

```text
a xi = b eta.
```

There is no ambiguity in the lift because `Hom_A(S,T)=0`.  If `[xi]` and
`[eta]` are distinct, this forces `a=b=0`, hence the original morphism is
zero.  If they are equal, it forces `a=b`, so the middle term is a brick.

Thus, in a counterexample to Enomoto's conjecture over an algebraically
closed field, every ordered pair of distinct bricks in a semibrick satisfies

```text
dim_k Ext^1_A(S,T)<=1.                                      (7)
```

Equivalently, the Ext-quiver of every finite semibrick has no multiple
arrows.  This is the extension analogue of the morphism-pencil exit in
claim 35.  It does not exclude single-arrow oriented cycles: relations or
higher-extension obstructions can prevent such a cycle from producing a
band family.

## Failed double-centralizer shortcut

For `E=End_A(T)`, the module `_E T` is faithfully balanced, but this means
that `E` is the bicommutant of its action.  It does **not** identify the
other commutant `End_E(T)` with the original algebra `A` unless `T` itself
has the double-centralizer property as an `A`-module.  Hence maps from the
`E`-top to the `E`-socle do not give a uniform `dim A` bound on `dim B`.

Passing to the tilting completion `M` restores the double-centralizer
property, but only matching simple supports in
`top_End(M)(M)` and `soc_End(M)(M)` contribute endomorphisms.  The top is
supported at the vertex corresponding to `T`, while the socle multiplicity
at that vertex may be zero.  Kronecker tilting chains already show that
their positive c-vectors can be unbounded.  Thus balancedness alone does not
close the size gap in claim 33.

The source for this audit is Ma--Sauter, *On faithfully balanced modules*,
arXiv:1901.07855v2, source lines 343--409 and 740--766.

## Canonical implications

- Every faithful indecomposable tau-rigid ray is paired with the primitive
  positive c-vector normal to the complementary facet of its canonical
  tilting completion.
- In rank two, a minimal Enomoto counterexample forces an infinite chain of
  unique lower covers, and DIJ-brick size is exactly the norm of the next
  ray down the chain.
- A two-dimensional extension space between Hom-orthogonal bricks already
  gives the required infinite semibrick; any residual counterexample has
  multiplicity-free Ext-quivers on all finite semibricks.
- The tempting double-centralizer dimension bound is unavailable without a
  matching-socle statement; this is a precise additional target rather than
  a usable bound.
