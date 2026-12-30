# Holonomic Weyl common orthogonals are excluded

Date: 2026-11-12T03:31:14+09:00
Agent: Pi, session `pi-asai-imperfect-20261112`
Status: proved/agent; not independently audited and not owner-checked

> Audit correction (2026-11-12): Lemma 1 is false for point-supported
> holonomic modules, and its k(t)-linear target is incorrectly specified.
> The main theorem is retained with a Fourier/ordinary-point repair in the
> [audit note](2026-11-12-033811-audit-and-repair-of-holonomic-weyl-exclusion.md). The general seven-dimensional
> hyperplane obstruction in Section 4 is not established; the displayed Airy
> candidate does fail. The original argument below is preserved as provenance.

## Result

Let `k` be algebraically closed of characteristic zero, and let `B` be the
15-dimensional Weyl-plane algebra of the
[chain-lemma note](2026-11-11-155655-chain-lemmas-and-the-weyl-plane-test.md).
Consider a bicompact pair `(T(M),F(N))` over `B` with

```text
S_0 in T,   S_1,S_2 in F,   and every point module Q_p in F.
```

These are the simple placement and infinite-cutoff hypotheses of the
point-detection theorem. For a module `L` over the first Weyl algebra `A_1`,
write `j(L)` for its standard realization as a `B`-module.

**Theorem.** If `L` is a nonzero holonomic `A_1`-module, then `j(L)` is not a
common orthogonal of `(M,N)`. Consequently, a non-functorially-finite pair with
these hypotheses can have only **non-holonomic** Weyl modules among its nonzero
common orthogonals.

This excludes the original `A_1/dA_1` candidate, Airy modules, and all their
holonomic extensions, not merely the full Weyl localization excluded in Claim
28. It does not settle Asai for `B`, because non-holonomic common orthogonals
remain possible.

We use left `A_1`-modules for the formal-solution calculation; transposition
gives the corresponding right-module statement. Put

```text
A_1 = k<t,d>/(dt-td-1).
```

On `k[[t]]`, let `d` act by differentiation and `t` by multiplication.

## 1. Formal solutions of holonomic modules

We first prove the standard formal-solution fact in the form needed here.

**Lemma 1.** For every nonzero holonomic `A_1`-module `L`, there is a point
`c in k` and a nonzero `A_1`-homomorphism

```text
L -> k[[t-c]].
```

Proof. For each `u in L`, the submodule `A_1u` is holonomic. Since `A_1`
itself is not holonomic, the natural surjection `A_1 -> A_1u` has nonzero
kernel. Choose a nonzero operator `P` with `Pu=0` and write it in canonical
form

```text
P = sum_(i=0)^r p_i(t)d^i,       p_r != 0.
```

After tensoring with `k(t)`, this relation expresses `d^r u` in terms of the
lower derivatives of `u`; induction expresses every higher derivative in the
same finite-dimensional `k(t)`-span. Since `L` is finitely generated, it
follows that

```text
V = k(t) tensor_(k[t]) L
```

is finite-dimensional over `k(t)`. The action of `d` gives a connection on
`V`.

Choose a `k(t)`-basis of `V`, and let `C(t)` be the transpose of the matrix of
the connection in that basis. Choose `c != 0` avoiding all poles of the
entries of `C`. The formal initial-value system

```text
y' = C(t)y
```

has a solution in `k[[t-c]]^r` for every prescribed initial vector: comparing
coefficients determines the higher coefficients recursively. Choose a nonzero
solution. It defines a nonzero `k(t)`-linear map `V -> k[[t-c]]` which is
horizontal, hence `A_1`-linear. Its composite with `L -> V` is the required
nonzero homomorphism. The point `c != 0` ensures that `t` is invertible in
`k[[t-c]]`, so rational functions with denominators nonvanishing at `c` have
their usual formal-series interpretation. QED

The finite-localization and connection facts are also part of the standard
holonomic-module formalism. For the local source see S. C. Coutinho, *A Primer
of Algebraic D-modules*, Chapter 10, especially Proposition 1.1 (submodules
and quotients of holonomic modules) and the fact that `A_1` itself is not
holonomic: prepared derivative
`references/derived/text/coutinho-primer-d-modules-ch9-10.ocr.txt`,
book pages 86--91. The argument above does not assume a principal annihilator.

## 2. Jet density and point kernels

**Lemma 2 (jet density).** Every nonzero `A_1`-submodule `L'` of `k[[t]]` maps
surjectively onto every finite jet space `k[[t]]/(t^n)`.

Proof. If `f in L'` has order `r`, then `d^r f` has nonzero constant term, so
the first jet map is nonzero. Suppose the `(n-1)`-jet map is surjective. To
lift any target jet to the `n`-jet level, first lift its truncation to order
`n-1`. It remains only to produce `t^(n-1)` modulo `t^n`. By the induction
hypothesis there is `h in L'` with

```text
h = t^(n-2) (mod t^(n-1)),
```

and then `t h = t^(n-1) (mod t^n)`. This proves surjectivity at level `n`.
QED

For `n>=2`, define a `B`-submodule of `j(k[[t]])` by

```text
U_n = (t^n k[[t]], t^(n-1)k[[t]], t^(n-2)k[[t]]),
```

and put `X^n=j(k[[t]])/U_n`. There are natural surjections
`X^(n+1) -> X^n`, with inverse limit `j(k[[t]])`. Each kernel has dimension
vector `(1,1,1)`: on it `x_0` and `x_2` vanish, while `x_1` acts by the same
nonzero scalar at the two steps. Thus the kernel is the point module
`Q_(1:0)`. In particular, after translating `t` to `t-c`, all these kernels
belong to `F` by hypothesis.

Now let `phi:L -> k[[t]]` be a nonzero map from Lemma 1 (after translating
`c` to `0`). Lemma 2 says that every nonzero `A_1`-submodule of `k[[t]]` is
jet-surjective. Hence the induced maps

```text
j(phi): j(L) -> X^n
```

are surjective for every `n`. Moreover, their kernels at successive stages
are exactly `Q_(1:0)`.

## 3. Contradiction with point-detection nilpotence

Suppose `W=j(L)` is a common orthogonal, with `L` holonomic. Each `X^n` is a
finite-dimensional quotient of `W`, and therefore lies in `T`. Indeed, its
torsion-free quotient lies in `F(N)`, and a nonzero composite from `W` to
that quotient would contradict `Hom(W,N)=0`.

The descending-chain lemma (Claim 28, Lemma 2) now applies to the surjections
`X^(n+1) -> X^n`: their kernels lie in `F`, and every `X^n` is nonzero in `T`
for sufficiently large `n`. It gives

```text
Hom(M, j(k[[t]])) != 0.                                      (1)
```

On the other hand, the point-detection cutoff theorem for the present simple
placement and `Q_p in F` says that every `B`-module `X` in `T` has
finite-dimensional homogenized induction `Z_X`, killed by a finite power of
the central variable. The induction adjunction therefore gives

```text
Hom(X, j(k[[t-c]])) = 0                                       (2)
```

for every `X in T` and every `c`: a map would induce a graded map from `Z_X`
to a graded module on which the central variable is invertible, but `Z_X` is
killed by a finite power of that variable. Equations (1) and (2) contradict
one another. This proves the theorem.

## 4. A seven-dimensional Airy hyperplane candidate fails

The earlier Weyl note proposed looking for `U` with `dim U>=3` and

```text
U'O_2 = UO_2 for every hyperplane U' of U,
```

where `O_2` is the span of `1,d,t,d^2,dt,t^2`. A natural candidate inside the
Airy module illustrates why coordinate-hyperplane checks are insufficient.
Take

```text
L = A_1/A_1(d^2-t)
```

with `d y_0=y_1`, `d y_1=t y_0`, and put

```text
U = <y_0, t y_0, (d+t)y_0>.
```

Direct exact elimination in the seven-element basis

```text
y_0, y_1, t y_0, t y_1, t^2 y_0, t y_0+t^2 y_1, t^3 y_0
```

gives `dim UO_2=7`, and the sum of the `O_2`-images of any two displayed
generators is the whole seven-dimensional space. However, the hyperplane

```text
H = <y_0,y_1> = <y_0, t y_0-(d+t)y_0>
```

has `dim HO_2=6`. Thus `U` does **not** pass the arbitrary-hyperplane test.

There is a general obstruction to repairing this while retaining
`dim UO_2=7`. Suppose `dim U=3` and every hyperplane generates
`V=UO_2`. For linearly independent `u,v in U`, surjectivity of

```text
(u,v): O_2 direct-sum O_2 -> V
```

is required. Fix nonzero `u` and write `W=O_2`, of dimension six. Every
nonzero element of the two-dimensional quotient `U/<u>` then induces a
surjection `W -> V/uW`. Since `u in uW`, the target has dimension at most
six when `dim V=7`. If it is smaller, no such surjection exists. If it has
dimension six, the maps are endomorphisms of a six-dimensional space, and a
basis gives a two-dimensional space of invertible endomorphisms. This is
impossible over an algebraically closed field: the determinant of a pencil
is a nonzero degree-six polynomial and has a root. Hence no three-dimensional
`U` with `dim UO_2=7` satisfies the hyperplane condition.

The main theorem is independent of this example. It excludes the entire
Airy module as a common orthogonal, regardless of whether a larger
`UO_2`-span permits some other hyperplane configuration.

## Canonical implications

- A new claim records the exclusion of every holonomic Weyl common orthogonal
  in the infinite-cutoff simple placement.
- The Weyl frontier is narrowed to non-holonomic common orthogonals. The
  original partial Weyl witnesses and all Airy-type holonomic candidates are
  excluded, not only the full localization. The displayed seven-dimensional
  Airy hyperplane candidate is also explicitly refuted; coordinate-hyperplane
  checks do not suffice.
- General Asai, including characteristic zero, remains open. This is a new
  special-algebra obstruction, not a proof for all nonhereditary algebras.

The Airy calculation was checked by exact symbolic linear algebra; no QPA
computation was used and no `data/` files were produced.
