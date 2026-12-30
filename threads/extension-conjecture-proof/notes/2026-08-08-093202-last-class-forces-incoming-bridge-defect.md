# The last self-extension forces an incoming-bridge defect

Date: 2026-08-08T09:32:02+09:00
Agent: codex
Type: proof and obstruction

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be a primitive
idempotent, put

```text
f=1-p,       Gamma=fAf,       B=A/AfA,       I=AfAp,
```

and let `S` be the simple left module at `p`. Suppose total self-Ext of `S`
is finite-dimensional and let

```text
N=max{n : Ext_A^n(S,S)!=0}.
```

If `Ext_A^1(S,S)!=0`, then `N>=2` and:

1. restriction along any simple submodule `S -> B` induces a surjection

   ```text
   Ext_A^N(B,S) -> Ext_A^N(S,S),
   ```

   so `Ext_A^N(B,S)!=0`;
2. dimension shifting along `0 -> I -> Ap -> B -> 0` gives

   ```text
   Ext_A^(N-1)(I,S) ~= Ext_A^N(B,S) != 0;
   ```

3. consequently the derived multiplication map

   ```text
   mu: Af tensor_Gamma^L fAp -> AfAp=I
   ```

   is not a quasi-isomorphism. Equivalently, at least one of

   ```text
   ker(Af tensor_Gamma fAp -> AfAp),
   Tor_i^Gamma(pAf,fAp)                         (i>0)
   ```

   is nonzero.

In the notation of claim 6, this sharply separates the final corner module
`X` from the bridge containing it: `X` is induced without derived error and
is Tor-orthogonal to `pAf`, whereas `fAp` itself necessarily has a derived
multiplication defect.

## Proof

The algebra `B` is a finite-dimensional local algebra with unique simple
left module `S`; hence every composition factor of `B` is `S`. Claim 4 gives
`Ext_A^2(S,S)!=0`, so `N>=2`.

Choose a simple submodule `S -> B` and write its cokernel as `C`. Every
composition factor of `C` is again `S`. Induction on the length of `C`, using
the long exact Ext sequence, gives

```text
Ext_A^j(C,S)=0                             for every j>N.
```

The relevant part of the long exact sequence for
`0 -> S -> B -> C -> 0` is therefore

```text
Ext_A^N(B,S) -> Ext_A^N(S,S) -> Ext_A^(N+1)(C,S)=0.
```

This proves the asserted surjection and nonvanishing.

The canonical projective cover of `B` as a left `A`-module is

```text
0 -> AfAp -> Ap -> B -> 0.
```

Since `N>=2` and `Ap` is projective, dimension shifting gives

```text
Ext_A^(N-1)(AfAp,S) ~= Ext_A^N(B,S),
```

which is nonzero.

Now suppose that `mu` were a quasi-isomorphism. Take a projective
`Gamma`-resolution of the left module `fAp`. For every primitive
`q<=f`, multiplication identifies

```text
Af tensor_Gamma Gamma q ~= Aq.
```

Thus derived induction would turn that resolution into an
`A`-projective resolution of `I=AfAp` all of whose terms belong to
`add(Af)`. Applying `Hom_A(-,S)` would give zero term by term, contrary to
`Ext_A^(N-1)(I,S)!=0`. Hence `mu` is not a quasi-isomorphism.

Ordinary multiplication `Af tensor_Gamma fAp -> AfAp` is surjective and
becomes the identity after applying `f(-)`. Its kernel is therefore
supported at `p`. Moreover

```text
Af=Gamma direct-sum pAf
```

as a right `Gamma`-module, so for `i>0`

```text
Tor_i^Gamma(Af,fAp)=Tor_i^Gamma(pAf,fAp).
```

The failure of `mu` is consequently exactly one of the displayed
degree-zero or higher bridge defects.

## What this changes

Claim 6 showed that a hypothetical final tail is unusually exact under
induction. The present theorem shows that this exactness cannot extend to
the whole incoming bridge in which the tail embeds. A proof must therefore
show that a submodule

```text
X -> (fAp)^m direct-sum F
```

cannot eliminate every multiplication and higher-Tor defect of `fAp` while
retaining infinite projective dimension. This is stronger than asking only
whether the complementary corner supports an infinite resolution.

It is still not a contradiction: exact-induction classes need not be closed
under submodules or cokernels. Any next lemma must use the fact that this
particular submodule is the final syzygy of the marked simple, not an
arbitrary Tor-orthogonal submodule of `fAp`.

## Canonical implications

- Every bounded-self-Ext counterexample forces the complementary idempotent
  column `Af tensor_Gamma^L fAp -> AfAp` to be non-stratifying.
- The last nonzero self-extension is already visible one degree earlier in
  the projective resolution of the bridge ideal `AfAp`.
- Together with claim 6, the live obstruction is the coexistence of a
  derived-defective incoming bridge and a derived-exact infinite-pd
  submodule selected by the last marked syzygy.
