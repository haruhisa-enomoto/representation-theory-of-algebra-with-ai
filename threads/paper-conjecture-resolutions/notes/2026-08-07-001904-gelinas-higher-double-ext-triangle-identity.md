Date: 2026-08-07T00:19:04+09:00
Agent: codex
Type: proof

# The higher double-Ext map satisfies the duality triangle identity

## Result and source

Let `Lambda` be a two-sided Noetherian semiperfect ring and let `M` be a
finitely presented right `Lambda`-module of grade `n`.  Put

```text
N = Ext_Lambda^n(M,Lambda)
```

as a left module, and assume

```text
grade_{Lambda^op}(N) >= n.
```

For the higher evaluation maps `sigma_n` used by Vincent Gélinas, one has

```text
Ext_Lambda^n(sigma_n(M),Lambda) sigma_n(N) = id_N.            (1)
```

Here `sigma_n(M)` has target
`Ext_{Lambda^op}^n(N,Lambda)`, while `sigma_n(N)` is formed on the
opposite side.  Formula (1) is precisely the unnumbered conjecture in Section 2.2 of
Gélinas, *The depth, the delooping level and the finitistic dimension*,
arXiv:2004.04828v1, TeX lines 1143--1150 (published in *Advances in
Mathematics* 394 (2022), 108052).  The proof below also covers `n=0`, where
it is the usual identity from dual evaluation.

Status: `proved/agent`.

## 1. The derived duality notation

Use the derived dual functors

```text
D  = RHom_Lambda(-,Lambda),
D' = RHom_{Lambda^op}(-,Lambda).
```

They form a contravariant adjunction between the derived categories of right
and left modules.  Denote its two unit maps by

```text
delta_X  : X -> D'DX,          X right-sided,
delta'_Y : Y -> DD'Y,          Y left-sided.
```

For a morphism `f:X->Y` of left-sided complexes, naturality and the triangle
identity give

```text
DD'(f) delta'_X = delta'_Y f,                              (2)
D(delta_M) delta'_{DM} = id_{DM}.                          (3)
```

These are the derived versions of the elementary dual-evaluation identities.
They can be obtained directly by choosing projective resolutions on both
sides and using the transposition adjunction for the two Hom complexes.

## 2. The paper's map is the bottom-cohomology edge map

Since `grade(M)=n`, the complex `DM` has no cohomology below degree `n`, and
its degree-`n` cohomology is `N`.  Hence the standard truncation supplies a
canonical bottom-cohomology morphism

```text
a: N[-n] -> DM                                                   (4)
```

which induces `id_N` on `H^n`.

The assumption `grade(N)>=n` says that

```text
Y = D'(N[-n]) = D'N[n]
```

has no negative cohomology.  Its degree-zero cohomology is

```text
E = Ext_{Lambda^op}^n(N,Lambda).
```

Let

```text
b:E -> Y                                                        (5)
```

be the bottom-cohomology morphism.  The composite

```text
M --delta_M--> D'DM --D'(a)--> D'(N[-n])
```

induces the module map

```text
sigma_n(M):M -> E,                                              (6)
```

and in the derived category it satisfies

```text
b sigma_n(M) = D'(a) delta_M.                                  (7)
```

This is exactly Gélinas's `sigma_n`, rather than a new choice of a higher
evaluation map.  To see this from the paper's construction, choose a
projective resolution

```text
... -> P_n -> ... -> P_0 -> M -> 0.
```

For `n>0`, represent

```text
X_M = Tr Omega^{n-1}M
```

by `coker(P_{n-1}^* -> P_n^*)`.  The grade assumption makes

```text
0 -> P_0^* -> ... -> P_n^* -> X_M -> 0                         (8)
```

exact, and `N` is the canonical submodule of `X_M` obtained from the next
dual differential.  Termwise projective biduality identifies

```text
Ext_{Lambda^op}^n(X_M,Lambda) = M.
```

The morphism induced by `N -> X_M`,

```text
M = Ext_{Lambda^op}^n(X_M,Lambda)
    -> Ext_{Lambda^op}^n(N,Lambda),                            (9)
```

is the map defined in the long exact sequence in the proof of Gélinas's
Proposition 2.19.  On the other hand, (9) is the projective-resolution
representative of `D'(a) delta_M`.  Thus (6) agrees with the source map.
The same observation applies when the construction is made from a module of
grade at least `n`, as in the footnote immediately preceding the conjecture.

## 3. Triangle-identity proof

Apply the same bottom-cohomology construction to the left module `N`.  In the
shifted notation above, its higher evaluation is induced by

```text
t = D(b) delta'_{N[-n]} : N[-n] -> DE.                         (10)
```

Consequently

```text
H^n(t) = sigma_n(N).                                          (11)
```

Now use (7), contravariance, naturality (2), and the triangle identity (3):

```text
D(sigma_n(M)) t
 = D(sigma_n(M)) D(b) delta'_{N[-n]}
 = D(b sigma_n(M)) delta'_{N[-n]}
 = D(delta_M) DD'(a) delta'_{N[-n]}
 = D(delta_M) delta'_{DM} a
 = a.                                                         (12)
```

Taking degree-`n` cohomology in (12), the first factor becomes
`Ext_Lambda^n(sigma_n(M),Lambda)`, the second becomes `sigma_n(N)` by
(11), and `H^n(a)=id_N` by (4).  This proves (1).

The conclusion is independent of the standard global sign convention used
for shifts and connecting morphisms: changing the normalization of the
higher evaluation changes the two occurrences compatibly, while their
section--retraction composite remains the identity.

## Consequences

- Gélinas's explicitly labelled conjecture is proved at its full stated
  Noetherian semiperfect scope.
- In particular, if `N=Ext_Lambda^n(M,Lambda)` is nonzero and has grade at
  least `n`, then its grade is exactly `n`; the retraction (1) forces
  `Ext_{Lambda^op}^n(N,Lambda)` to be nonzero.
- The proof explains why the proposed higher identity is formal: it is the
  degree-`n` shadow of the triangle identity for derived duality, after
  isolating the bottom nonzero cohomology on both sides.

## Canonical implications

- Add the Gélinas higher double-Ext conjecture to the umbrella resolution
  registry as `proved/agent`.
- Exclude it from future target selection unless the owner asks for a
  separate audit or publication treatment.
