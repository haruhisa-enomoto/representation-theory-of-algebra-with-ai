# The final return leaves a Tor-orthogonal induced corner tail

Date: 2026-08-08T09:14:56+09:00
Agent: codex
Type: proof and obstruction

## Statement

Let `A` be a finite-dimensional basic algebra, let `p` be a primitive
idempotent, put `f=1-p` and `Gamma=fAf`, and let `S` be the simple left
`A`-module at `p`. Suppose

```text
Ext_A^1(S,S) != 0
```

but total self-Ext is finite-dimensional. Let

```text
N=max{i : Ap is a summand of P_i}
```

in the minimal projective resolution `P_bullet -> S`, put
`K=Omega_A^(N+1)(S)`, and put `X=fK`. Then:

1. `fP_i`, for `i>N`, is the minimal `Gamma`-projective resolution of
   `X`, and `pd_Gamma(X)=infinity`.
2. Multiplication induces an isomorphism

   ```text
   Af tensor_Gamma X  ~=  K,
   ```

   and `Tor_i^Gamma(Af,X)=0` for every `i>0`.
3. The right `Gamma`-module decomposition

   ```text
   Af = Gamma direct-sum pAf
   ```

   therefore gives `Tor_i^Gamma(pAf,X)=0` for every `i>0`.
4. If the multiplicity of `Ap` in `P_N` is `m>0`, then restriction of
   the syzygy embedding `K -> P_N` gives a `Gamma`-module embedding

   ```text
   X -> (fAp)^m direct-sum F,
   ```

   where `F` is projective over `Gamma`.

Thus any bounded-self-Ext counterexample has a final complementary-corner
tail which is simultaneously induced back to the ambient algebra without
derived error, Tor-orthogonal to the outgoing bridge `pAf`, and embedded in
copies of the incoming bridge `fAp` up to a projective summand.

## Proof

For every primitive idempotent `q<=f`,

```text
f(Aq)=fAq=Gamma q.
```

The terms `P_i` with `i>N` contain no copy of `Ap`, so they belong to
`add(Af)`. Multiplication by `f` is exact on left `A`-modules. Applying it
to the exact tail

```text
... -> P_(N+2) -> P_(N+1) -> K -> 0
```

therefore gives a `Gamma`-projective resolution

```text
... -> fP_(N+2) -> fP_(N+1) -> X -> 0.
```

It is minimal: the original differentials have image in the radical of
the next projective, and

```text
rad(Gamma)=f rad(A) f.
```

If this minimal resolution terminated, then `fP_i=0` for all sufficiently
large `i`. Since `P_i` belongs to `add(Af)`, this would force `P_i=0`, so
`S` would have finite projective dimension over `A`. The Strong No Loop
Theorem would then contradict `Ext_A^1(S,S)!=0`. Hence
`pd_Gamma(X)=infinity`.

For `q<=f`, multiplication gives

```text
Af tensor_Gamma Gamma q ~= Aq.
```

Consequently applying `Af tensor_Gamma -` to the displayed minimal
`Gamma`-resolution recovers term by term the original `A`-projective tail,
with its original differentials. That tail is exact and has cokernel `K`.
It follows that the multiplication counit is an isomorphism

```text
Af tensor_Gamma X ~= K
```

and that all higher `Tor_i^Gamma(Af,X)` vanish.

As a right `Gamma`-module,

```text
Af=fAf direct-sum pAf=Gamma direct-sum pAf.
```

The `Gamma` summand has no higher Tor, so the preceding vanishing is
equivalent to `Tor_i^Gamma(pAf,X)=0` for `i>0`.

Finally write

```text
P_N=(Ap)^m direct-sum P_N',       P_N' in add(Af).
```

The defining exact sequence for `K` embeds it in `P_N`. Applying the exact
functor `f(-)` gives

```text
X=fK -> (fAp)^m direct-sum fP_N'.
```

Here `fP_N'` is a projective `Gamma`-module, proving the last assertion.

## What this does and does not close

This is stronger than the bare observation that a hypothetical resolution
eventually uses only complementary vertices. The tail is not an arbitrary
infinite `Gamma`-resolution: it lies in an exact induction class controlled
by `pAf`, and its initial syzygy is constrained by the opposite bridge
`fAp`.

It is not yet a contradiction. Infinite-projective-dimension modules can be
Tor-orthogonal to a fixed right module, and a nonconvex corner can support a
tail invisible at `p`. A successful continuation must use the interaction
between the two bridge bimodules, for example the Morita-context pairing

```text
pAf tensor_Gamma fAp -> pAfAp,
```

rather than only the support of the tail.

## Canonical implications

- The final-return problem has an exact corner formulation involving both
  bridge directions, not just a support-closed complementary subquiver.
- In the one-loop characteristic-zero case, claim 5 guarantees that this
  handoff can occur only after a later odd marked return; the theorem
  describes the permanent tail after that last return.
- Any proposed corner induction must preserve the Tor-orthogonality and
  induced-counit conditions above; forgetting them discards the remaining
  ambient finite-dimensional information.
