Date: 2026-07-16T13:08:52+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-pivots
Related strands: tau-mesh-calculus, complementary-basis-geometry

# A sink removes freely on one shore and leaves a marked Hom hammock on the other

## Outcome

Let `z` be a sink of the AR quiver of a representation-directed algebra.  Then
`z` is a simple injective.  Removing or adjoining `z` is completely free for
submodule closure.  It is not free for quotient closure: if `z` is omitted,
every indecomposable admitting a nonzero map to `z` must also be omitted.

This gives an exact, indecomposable-number-free sink recurrence.  In mesh
coordinates it says that deleting `z` from the recursion leaves not an ordinary
smaller valid translation quiver, but a smaller matrix carrying the marked Hom
hammock

```text
R_z={X != z : Hom_A(X,z) != 0}.
```

The same fact explains the obstruction in complementary-basis geometry.  The
doubled configurations `[I|K]` and `[I|-K^T]` are Gale dual, but OP uses
`[I|K^T]`, a fixed reorientation of the dual.  Translation incidence pairs all
nonprojective mesh columns with noninjective transposed rows; the projective and
injective boundary rays remain unmatched.  Thus ordinary oriented-matroid
duality or an unmarked one-vertex deletion cannot prove the reciprocity.  A
viable induction must transport the marked hammock through a complete
tau-characteristic (or an equivalent coupled ladder state).

This is a structural recurrence and route audit, not a proof of the remaining
principal-pivot reciprocity.

## 1. A categorical sink recurrence

Let `Omega=ind(mod A)`, let `z` be a simple injective, and put
`Omega_0=Omega-{z}`.  Define three families of subsets of `Omega_0`:

```text
Q_+(z)={E_0 : add(E_0 union {z}) is quotient-closed},
B_z   ={E_0 in Q_+(z) : Hom_A(E_0,z)=0},
S_0(z)={E_0 : add E_0 is submodule-closed}.
```

Here `Hom_A(E_0,z)=0` means `Hom_A(X,z)=0` for every `X in E_0`.
Then

```text
R_Q(A;q)=q sum_(E_0 in Q_+(z)) q^|E_0|
             +sum_(E_0 in B_z) q^|E_0|,                 (1.1)

R_S(A;q)=(1+q) sum_(E_0 in S_0(z)) q^|E_0|.             (1.2)
```

### Proof of the submodule factor

Suppose `add E_0` is submodule-closed and take a submodule

```text
Y -> X direct_sum z^m,             X in add E_0.
```

The intersection `Y cap z^m` is a direct sum of copies of the simple `z`.
It is injective, so its inclusion in `Y` splits.  After removing this direct
summand, projection to `X` is monic.  Every indecomposable summand of `Y` is
therefore either `z` or an object of `E_0`.  Hence `add(E_0 union {z})` is
submodule-closed.  The converse follows by restriction.  This proves (1.2).

### Proof of the quotient branch

Assume `Hom_A(E_0,z)=0`.  Then

```text
add E_0 is quotient-closed
iff add(E_0 union {z}) is quotient-closed.               (1.3)
```

For the forward implication, let an indecomposable `Y` be a quotient of
`X direct_sum z^m`, with `X in add E_0`.  A nonzero map `z->Y` is monic because
`z` is simple and splits because `z` is injective.  Since `Y` is
indecomposable, either `Y isomorphic to z` or the whole `z^m`-part maps to
zero; in the latter case `Y` is a quotient of `X` and lies in `E_0`.

Conversely, a quotient of an object of `add E_0` belongs to
`add(E_0 union {z})`; it cannot have `z` as an indecomposable summand, since
that would give a nonzero map from `E_0` to `z`.  Thus it belongs to
`add E_0`.  This proves (1.3), hence the two branches in (1.1).

In a representation-directed category, an AR-quiver sink is a simple
injective.  Indeed, a nonsimple indecomposable has a nonzero proper quotient
and hence an outgoing radical path, while the injective-envelope embedding of
a simple noninjective gives an outgoing radical path.  Conversely a simple
injective has no nonzero radical map to another indecomposable.

Finally, put

```text
R_z={X in Omega_0 : Hom_A(X,z) != 0}.
```

Then `E_0 in B_z` is equivalent to

```text
E_0 in Q_+(z) and E_0 cap R_z=empty.                     (1.4)
```

Thus the absent-`z` quotient branch is exactly the branch carrying the marked
deleted hammock `R_z`.

## 2. The same recurrence in mesh principal-pivot coordinates

Let `K=H^(-1)` be the AR mesh matrix and order `z` last.  Since `z` is an
AR sink, its row is a unit row, so

```text
K=[ K_0  c ],             H=K^(-1)=[ H_0  v ],
  [  0   1 ]                         [  0   1 ]

v=-K_0^(-1)c>=0,          supp(v)=R_z.                  (2.1)
```

For a deleted set `D`, use the Hom--Schur characterization from
`2026-07-16-123700-codex-hom-order-closes-knitting-converse.md`.  Equivalently,
form the complementary basis

```text
M_D=[e_i : i notin D | K e_j : j in D]
```

in coordinate order.  Quotient closure is exactly `M_D^(-1)>=0`; submodule
closure is the same condition with `K^T`.

Write `D=D_0` or `D=D_0 union {z}`.  Block inversion gives the deleted-grade
recurrences

```text
F_Q(K;q)=F_Q(K_0;q)
          +q F_Q(K_0;q; R_z contained in D_0),           (2.2)

F_S(K;q)=(1+q) F_S(K_0,c;q).                             (2.3)
```

The marked S-family in (2.3) consists of those `D_0` for which the
`K_0^T` complementary inverse is nonnegative together with its extra boundary
row coming from `c`.  Formula (2.3) is the matrix form of the free simple-
injective factor (1.2).  Formula (2.2) is (1.1) after changing from kept to
deleted grading; the extra inverse column is `v` precisely when
`supp(v)=R_z` is contained in `D_0`.

For example, on the hereditary inward `A_3` control and either AR sink, the
marked hammock has two vertices.  The exact polynomials are

```text
F_Q(K_0)=1+3q+5q^2+5q^3+3q^4+q^5,

F_Q(K_0;R_z subset D_0)=q^2+2q^3+2q^4+q^5,

F_S(K_0,c)=1+2q+3q^2+3q^3+2q^4+q^5,
```

and (2.2)--(2.3) give the common full polynomial.  The three residual
families are visibly different.  This is why replacing the marked residual by
an ordinary smaller OP instance is circular and false.

The scratch verifier used only to check the block formulas on the fixed real
controls is

```text
.research-scratch/op-invariance/
  codex-interior-knitting-20260716/sink_recurrence_probe.py.
```

No durable computation claim depends on that scratch file; (1.1)--(2.3) are
proved directly above.

## 3. Why a one-vertex induction leaves the valid-mesh class

If `z` is nonprojective and `p=tau z`, translation incidence gives

```text
K e_z=K^T e_p.                                             (3.1)
```

Deleting `z` removes the arrows entering `z`, but leaves their translated
partners leaving `p`.  Thus `p` would have the outgoing half of the old mesh
without its inverse translate.  The restricted matrix `K_0` need not be the
mesh matrix of a valid translation quiver, even though it remains triangular
and invertible.  This exactly matches the computational fact that the residual
Q and S polynomials in the `A_3` display differ.

Restoring translation incidence forces the deletion/reflection to propagate
from `z` through the whole `tau`-characteristic and its middle terms.  This is
the same coupled-ladder requirement already isolated in
`2026-07-13-0108-codex-zdelta-nakayama-support-reflection.md`; the present
recurrence identifies the precise mark that must be carried during that
propagation.  It does not revive the refuted unmarked full-support reflection.

## 4. Gale duality gives the correct sign obstruction, not the theorem

Put

```text
mathcal A_K=[I|K].
```

Its kernel is spanned by the columns of `[-K;I]`, so, after swapping the two
`n`-element blocks, a Gale dual configuration is

```text
mathcal A_K^*=[I|-K^T].                                    (4.1)
```

The submodule configuration is instead

```text
mathcal A_(K^T)=[I|K^T],                                   (4.2)
```

obtained from (4.1) by reorienting the entire second block.  A Q-accepted
`D` is exactly a complementary basis of (4.1)'s primal whose inverse sends
every identity ray into the nonnegative basis cone.  An S-accepted `D` is the
analogous condition in the fixed reorientation (4.2).

Therefore ordinary Gale duality, linear-programming duality, and the usual
active-basis correspondence do not by themselves identify the two accepted
families.  The generic inverse-positive counterexample in
`2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md` already
shows that no theorem at this level can be true.  On hereditary `A_3`, the
accepted complementary-basis balls even have different ordinary `h`-vectors,
as proved in
`2026-07-13-0044-codex-complementary-basis-balls-and-packet-obstruction.md`;
hence there is no rigid isomorphism of the accepted basis complexes.

The extra AR datum is (3.1): it pairs every nonprojective mesh column with a
noninjective transposed row.  The unmatched rays are exactly the two ambient
walls.  A useful oriented-matroid implementation would therefore have to be a
marked active correspondence transported along complete tau-characteristics,
not an application of unmarked Gale duality.

## 5. Exact remaining target

The Hom-order theorem has removed module realizability from the knitting gate.
For the representation-directed campaign, the remaining statement is now the
pure mesh reciprocity

```text
sum_(D : M_D^(-1)>=0) q^|D|
=
sum_(D : M_D(K^T)^(-1)>=0) q^|D|.                          (5.1)
```

The sink recurrence shows what a noncircular induction must prove: a graded
identity for framed partial meshes carrying the Hom-hammock mark `R_z`, closed
under propagation through the complete tau-characteristic.  Proving merely
the unmarked residual equality would discard the data and is false already in
`A_3`; retaining every principal inverse would merely restate (5.1).

## Proposed ledger changes

1. Record the simple-injective sink recurrence (1.1)--(2.3) as a reusable
   `proved/agent` structural theorem under the mesh-pivot claim package.
2. In O14/ACTIVE M1, replace one-vertex deletion by the exact marked target:
   transport the Hom-hammock mark through a complete tau-characteristic and
   prove the framed graded recurrence.
3. Record the Gale-dual sign audit as an active-route caution: `[I|K]` and
   `[I|-K^T]` are dual, while OP uses the fixed reorientation `[I|K^T]`;
   ordinary oriented-matroid duality is insufficient.
