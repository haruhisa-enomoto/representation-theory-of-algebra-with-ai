Date: 2026-07-11 17:53 JST
Agent: codex
Type: correction

# Independent audit of Brauer-robust Galois orbit descent

## Verdict

Theorem 1 of `2026-07-11-1748-brauer-robust-galois-descent.md` is correct
under its literal hypothesis

```text
End_B(X)/rad End_B(X)=K for every X in ind B.          (0.1)
```

No perfectness assumption and no condition `char k` prime to `|G|` is
needed.  In particular, the proof that one G-orbit gives exactly one
downstairs indecomposable survives a nontrivial crossed-product Brauer class
and modular-degree Galois extensions.

There are two wording corrections, neither affecting the theorem.

1. In standard terminology over an imperfect field, “absolutely
   indecomposable” need not be equivalent to (0.1): a purely inseparable
   residue field can still remain local after algebraic scalar extension.
   The precise phrase for the stated hypothesis is “split endomorphism
   residue” (which implies absolute indecomposability).  Alternatively, add
   that `K` is perfect if the two phrases are to be identified.
2. Equation (4.1) must mean additive/Karoubi closure of the scalar extensions:

   ```text
   add{K tensor M : M in C}=add(C_K).                   (0.2)
   ```

   The literal essential image of `K tensor add(C)` need not contain the
   individual summands when the Schur index is greater than one.  For
   `R subset C` and `H`, for example, scalar extensions of sums of the unique
   quaternionic simple contain the complex simple only with even
   multiplicity.  The trace/reject proof uses (0.2), so it is unaffected.

The orbit theorem in fact appears to need less than (0.1): replacing the
matrix factors `M_h(K)` by `M_h(Delta_X)`, where `Delta_X` is the residue
division algebra of `X`, leaves the transitivity and isotypy arguments
unchanged.  This strengthening is not needed for the audit and is not
promoted here.

## 1. Radical base change over an imperfect field

Let `E` be any finite dimensional `k`-algebra, let `J=rad E`, and let `K/k`
be finite separable.  Then

```text
rad(K tensor_k E)=K tensor_k J.                         (1.1)
```

The ideal `K tensor J` is nilpotent, hence is contained in the radical.  For
the reverse inclusion, write the semisimple algebra

```text
E/J = product_j M_(n_j)(D_j),                           (1.2)
```

and let `Z_j` be the center of `D_j`.  No separability of `Z_j/k` is needed.
Because `K/k` is finite etale, its base change

```text
Z_j tensor_k K
```

is finite etale over the field `Z_j`, hence a finite product of fields.
Each `M_(n_j)(D_j)` is central simple over `Z_j`; base change to each of
those field factors remains central simple.  Therefore

```text
K tensor_k(E/J)
```

is semisimple.  The quotient of `K tensor E` by `K tensor J` is thus
semisimple, which forces the radical to be contained in `K tensor J`.  This
proves (1.1), including when `k` is imperfect.

## 2. Transitivity forces one block downstairs

Use the notation of the audited note.  For one orbit `O=GX`, stabilizer `H`,
and `R=Res_A X`, Hom base change and (1.1) give

```text
K tensor_k (End_A(R)/rad)
  = product_(Y in O) M_|H|(K).                          (2.1)
```

The canonical Galois action permutes the central primitive factors in (2.1)
transitively.  Suppose that `End_A(R)/rad` had at least two simple Artinian
factors.  The central idempotent selecting any one downstairs factor becomes
a nonzero proper G-fixed central idempotent in (2.1).  Equivalently, it
selects a nonempty proper G-stable union of the factors indexed by `O`, which
contradicts transitivity.  Hence

```text
End_A(R)/rad = M_r(D)                                   (2.2)
```

for one division algebra `D`.

For a Krull--Schmidt decomposition

```text
R=direct-sum_j M_j^(r_j)
```

with pairwise nonisomorphic indecomposables, the standard endomorphism
quotient is

```text
End_A(R)/rad = product_j M_(r_j)(End(M_j)/rad).         (2.3)
```

Thus the single factor in (2.2) implies that only one isomorphism class
occurs:

```text
R=M_O^r.                                                (2.4)
```

Comparing the Krull--Schmidt multiplicities in

```text
K tensor R=(direct sum_(Y in O)Y)^|H|
           =(K tensor M_O)^r                            (2.5)
```

shows that every `Y in O` occurs in `K tensor M_O` with the same positive
integer multiplicity `m=|H|/r`.  A Brauer class changes `r` and `m`, not the
number of downstairs isomorphism classes.

This argument uses central idempotents and separability, not an averaging
operator.  It remains valid when `char k` divides `|G|`.

## 3. Why a second downstairs indecomposable cannot occur

The descent-block addendum in the audited note is sufficient and does not
silently assume that an upstairs splitting idempotent is G-fixed.  Here is
the argument in a form that displays the modular robustness.

For finite dimensional `A`-modules `N,R`, let

```text
I_R(N)=span_k{N -> R -> N} subset End_A(N).             (3.1)
```

Hom base change and bilinearity of composition give exactly

```text
K tensor_k I_R(N)=I_(K tensor R)(K tensor N).           (3.2)
```

If `K tensor N` belongs to `add(K tensor R)`, then its identity factors
through finitely many copies of `K tensor R`, so

```text
1_(K tensor N) in K tensor I_R(N).                      (3.3)
```

Passing to the vector-space quotient
`End_A(N)/I_R(N)` and using faithfulness of scalar extension yields
`1_N in I_R(N)`.  Hence `N` is a direct summand of a finite sum of copies of
`R`.

Now suppose that an indecomposable `N` has scalar extension supported on the
orbit `O`.  A sufficiently large finite sum of (2.5) contains `K tensor N`
as a direct summand, so (3.1)--(3.3) put `N` in `add R=add M_O`.  Therefore

```text
N isomorphic to M_O.                                    (3.4)
```

This proves uniqueness even for a nontrivial Schur index and does not use
Maschke's theorem, division by `|G|`, or a fixed splitting projection.

The converse part, that every indecomposable `M` extends over a single
G-orbit, is equally robust.  The central factors of

```text
K tensor(End_A(M)/rad)
```

are the matrix factors belonging to the distinct indecomposable summands of
`K tensor M`.  A proper G-stable union would descend to a nontrivial central
idempotent of the division algebra `End_A(M)/rad`, which is impossible.

## 4. Trace and reject commute with scalar extension

Let `C` be a finite set of indecomposable `A`-modules.  The trace is the image
of the finite evaluation map

```text
direct sum_(M in C) M tensor_k Hom_A(M,N) -> N.          (4.1)
```

Scalar extension is flat, Hom base change is an isomorphism for finite
dimensional modules, and images commute with flat base change.  Therefore

```text
K tensor Tr_C(N)=Tr_(add{K tensor M:M in C})(K tensor N)
                =Tr_(C_K)(K tensor N).                  (4.2)
```

The last equality uses (0.2): a module and any positive finite multiple have
the same additive trace, and taking direct summands separates the orbit
members.

Dually, choose finite bases of all `Hom_A(N,M)`, `M in C`, and collect the
maps in one joint evaluation

```text
N -> direct sum_(M in C) M^(dim Hom_A(N,M)).             (4.3)
```

Its kernel is `Rej_C(N)`.  Base change turns the chosen bases into bases of
the scalar-extended Hom spaces, and flatness preserves the kernel.  Hence

```text
K tensor Rej_C(N)=Rej_(C_K)(K tensor N).                (4.4)
```

Maps to or from arbitrary finite direct sums add no new condition: their
components are precisely the maps already assembled in (4.1)/(4.3).

For an indecomposable `N`, its scalar extension is a positive multiple of
one orbit.  Equations (4.2)/(4.4), faithful flatness, and G-stability of
`Fac_B(add C_K)` and `Sub_B(add C_K)` therefore give both implications:

```text
C quotient-closed over A <=> C_K quotient-closed over B,
C submodule-closed over A <=> C_K submodule-closed over B. (4.5)
```

Every G-stable subset of `ind B` is a union of orbits and hence comes from a
unique subset of `ind A`.  This proves the invariant lattice identification,
including the full direct-sum closure convention.

## 5. Stress tests

### Real, complex, and quaternionic

For

```text
A=H,     K=C,     B=C tensor_R H=M_2(C),
```

the unique simple right `H`-module `M=H` satisfies

```text
C tensor_R M = X^2,
```

where `X` is the unique complex simple.  Here `r=1,m=2`.  For the split real
form `A=M_2(R)` of the same `B`, restriction of `X` is two copies of the
unique real simple, so `r=2,m=1`.  In both cases `r m=|G|=2`, and there is
one downstairs indecomposable for the fixed complex orbit.

For `A=C` as an `R`-algebra,

```text
C tensor_R C=C times C,
```

and the two complex simples form one conjugate orbit.  The unique real simple
extends to their direct sum, giving orbit size two and multiplicity one.

### Galois degree divisible by the characteristic

Let `k` have characteristic `p` and let `K/k` be an Artin--Schreier Galois
extension of degree `p`.  Taking `A=K` as a `k`-algebra gives

```text
B=K tensor_k K=product_(g in G) K.                      (5.1)
```

The unique simple `A`-module extends to the orbit of all `p` simple
`B`-modules, with multiplicity one.  Both invariant closure lattices have
two elements, exactly as downstairs.

For a fixed orbit, the relevant semilinear crossed product remains central
simple in characteristic `p`; in the untwisted case

```text
K # G isomorphic to End_k(K)=M_p(k)                     (5.2)
```

by the normal-basis theorem.  Thus the fact that the ordinary group algebra
`kG` is not semisimple is irrelevant: the Galois action is semilinear, and
no averaging by `1/p` occurs in Sections 1--4.

## Proposed ledger changes

None from this audit.  The theorem is correct under the displayed split
residue hypothesis.  Before consolidation, clarify “absolutely
indecomposable” over imperfect `K` and replace the literal scalar-extension
category equality (4.1) by the additive-closure equality (0.2).

## Coordinator disposition

Both corrections were appended to the audited theorem note before commit.
The split-residue theorem, including modular-degree Galois extensions and
nontrivial Schur index, is accepted as `proved/agent`; no broader imperfect
residue hypothesis is inferred.
