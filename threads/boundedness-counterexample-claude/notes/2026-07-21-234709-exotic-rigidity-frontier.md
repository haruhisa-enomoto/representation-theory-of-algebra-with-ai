# Exotic rigidity frontier: point-module tangents and coupling design

Date: 2026-07-21T23:47:09+09:00
Agent: claude

Context: by the tensor-splitting reduction
(`boundedness-counterexample-claude:6`), the campaign target reduces to a
self-orthogonal module with exotic End-residue (a proper separable field
extension of the base field) over a split algebra — a single indecomposable
over a local algebra, or a member of a compatible pair over a 2-simple
algebra.  This note records what the first hunt established about where such
modules can and cannot live.  Everything is over `GF(2)` unless stated;
"exotic" means End-residue degree `>= 2`.

## 1. The sibling thread's 69 self-orthogonal modules are all non-exotic

The End-residue scan program re-enumerated all sixteen monomial
Kronecker-return masks of `boundedness-counterexample:6` through module
dimension 6 and computed `dim End`, `dim rad End` for every certified
self-orthogonal module.  Totals match the sibling thread's claim 6 exactly
(69 self-orthogonal occurrences, 38 compatible pairs across the masks) — an
independent cross-validation by a different program — and every End-residue
is trivial (`F_2`).  No witness pair exists in this scope.  Data:
`data/boundedness-counterexample-claude/end-residue-kronecker-return-masks-d6.json`.

## 2. Exotic indecomposables exist and are point modules with forced tangent

The same families do contain exotic indecomposables: on the quiver
`a,b: v1 -> v2`, `c: v2 -> v1`, the modules

```text
K_y:  M1 = M2 = F_2^d,  a = I,  b = companion(f_y),  c = 0,
```

for `y` a closed point of `P^1` of degree `d >= 2` with irreducible
polynomial `f_y`, are indecomposable with `End = F_{2^d}` (found by machine
as `(2,2)` with `End = F_4` and `(3,3)` with `End = F_8`).  Machine values
of `Ext^1(K_y, K_y)` over various ambient algebras: 6 over the c-degree
truncation `A_13` below, 4-6 over norm-form variants, 2 over the full-kill
masks — never 0, and never below `d`.

There is a structural reason for the floor.  Since every admissible
relation on this quiver is a combination of words each containing `c`,
**all** relations vanish on the entire family `{K_y}` (`c = 0`), so the
one-parameter family survives in `mod A` for every admissible quotient `A`;
its tangent contributes `deg(y)` to `Ext^1(K_y, K_y)` (the `F_2`-dimension
of the tangent line at a degree-`d` point).  Hence:

> On any admissible quotient of this quiver, the `c = 0` point modules
> `K_y` are never rigid; their self-extension space has dimension at least
> `deg(y)`.

The norm-form experiments (relation `aca + acb + bcb`, the `F_4/F_2` norm
evaluated on paths, in several truncations; data:
`data/boundedness-counterexample-claude/norm-form-variants-d5.json`)
confirmed this: they cut the rational points out of the family but reduced
`Ext^1(K_y, K_y)` only to the floor, never below.

A complementary nilpotence obstruction: a `(d,d)`-module carrying a full
`F_{2^d}`-linear structure with an invertible return map `c` has invertible
loop actions, contradicting nilpotency of the radical; so such
"ratio modules with invertible return" live over no admissible quotient at
all.  Exotic rigid modules must spread the field structure through a proper
radical filtration with all composites nilpotent.

## 3. Twisted self-extensions: the coupling design

The natural candidates are self-extensions of `K_y` with strictly
triangular `c`-action.  Over `A_13 = F_2 Q/(cac, cbc)` (dimension 13; the
ideal of words of `c`-degree `>= 2`), the extension

```text
M(gamma):  a = [[I,0],[0,I]],  b = [[Z,0],[0,Z]],  c = [[0,gamma],[0,0]],
```

(`Z` = companion of `t^2+t+1`, blocks 2x2, dimension vector `(4,4)`)
satisfies the relations for every `gamma` because a strictly triangular `c`
kills every word with two `c`'s.  Machine results over `A_13`: for
`gamma = I` and for each of the three Frobenius intertwiners `F`
(`FZ = Z^2 F`), the module is indecomposable with `dim End = 4` and residue
degree 2 — genuinely exotic, non-point modules — but `Ext^1(M,M) = 8`:
`A_13` leaves too many extension channels open.

Hand computation of the endomorphism ring in the twisted case shows the
mechanism worth engineering: for `c`-block `F` semilinear, endomorphisms
are `phi = [[P, Q],[0, P^sigma]]` with `P, Q in F_4`, so the residue is
`F_4` with the Frobenius twist realized inside the module.

The open engineering problem, recorded as the active route: choose a
relation subspace `R` in the span of the `c`-degree-`<= 1` words
(`ac, bc, ca, cb, aca, acb, bca, bcb`, plus `cac, cbc` and deeper words)
such that

- the twisted module `M(F)` still satisfies `R` (its `gamma`-channel
  survives), and
- `Ext^1(M(F), M(F)) = 0` over `F_2 Q/(R)`.

Every single-`c` word `w` with both Kronecker actions invertible imposes
`gamma`-linear conditions; relations must be chosen to kill the other
deformation directions while keeping one twisted channel.  This is a
finite, GL(2)-symmetric search over relation subspaces with a cheap
per-case test (build the algebra, construct `M(gamma)` directly by
matrices, test `Ext^1`), to be run as the next stratum.

## 4. Status of the other quantum strata

- Quantum necklace `A(mu,nu)` over `GF(101)` (funnel data:
  `data/boundedness-counterexample-claude/quantum-necklace-funnel-gf101.json`):
  at `(2,3)` five 2-rigid candidates and four `Ext^{1,2}`-pairs against
  three and two for the classical control `(1,1)` — the parameter does
  enrich orthogonality — but a degree-3 screen kills the advantage and no
  triangle appears in the structural zoo.  Parameter scans and a wider zoo
  remain open scope.
- The three-loop quantum local pilot was stopped: closures on
  radical-cube-zero three-loop syzygies grow too fast for the current
  bounds; needs a tighter dimension bound or a symbolic orbit argument.

## Canonical implications

- The exotic-End hunt over the recorded mask scope is closed negatively
  (Section 1); the reduction stays open and sharp everywhere else.
- Point modules can never satisfy the reduction's hypothesis; candidate
  exotic modules must be proper-filtration types such as twisted
  self-extensions (Sections 2-3).
- Next stratum: the relation-subspace engineering search of Section 3.
