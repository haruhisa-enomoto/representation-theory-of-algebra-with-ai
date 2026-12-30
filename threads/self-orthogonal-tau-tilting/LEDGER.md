# Thread: proof of the self-orthogonal tau-tilting conjecture

Status: inactive after proof-campaign pivot; universal target refuted (proved/agent transfer)
Active mode: none
Last updated: 2026-10-07T08:56:15+09:00 by /root (OpenAI counterexample audit)
Claim catalog: CLAIMS.md
Active state: none

## Audited external resolution — 7 October 2026

The unrestricted conjecture is refuted at proved/agent level: apply the existing square-zero SNC transfer (homological-implications:74) to the audited simple SNC witness over k=F₂(q,H₁,H₂). See the [audit and field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). This transfer is not among the newly compiled OpenAI Lean targets. The previous campaign pivot remains in force.

## Paper attribution — 1 October 2026

For basic finite-dimensional algebras over algebraically closed fields, Gao–Liu–Zhang report the relative criterion of Claim 11 and an additional ambient criterion: finite 2-ddell of DT over End(T) suffices. The universal finiteness step remains unresolved. The [source-scope correction](notes/2026-10-01-232622-relative-delooping-paper-scope-correction.md) prevents extending this attribution to arbitrary Artin algebras. Chang–Tang’s completion counterexamples do not supply the tau-tilting hypothesis.

Statement and version comparisons: [selftau](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#selftau); [tilting](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#tilting). Proofs were not audited in this update.

## Owner direction

Seek a proof of the universal Self-orthogonal tau-tilting Conjecture (`SτC`):
every self-orthogonal tau-tilting module over an Artin algebra is 1-tilting.

This is the project's first proof target and is independent of the
counterexample target in `ar-map-counterexample`.

On 2026-08-07 the owner also selected this existing thread as the next live
target of the independent
[`homological-conjecture-proof-campaign`](../homological-conjecture-proof-campaign/LEDGER.md),
after directing a pivot away from the machinery-heavy Keller
singular-Hochschild route. The exact target and resolution standard below
are unchanged.

The umbrella campaign pivoted again on 2026-08-07 after claim 11 made the
remaining boundary precise.  Automatic relative derived delooping would
require FDC-strength control, while the square-zero annihilator stratum in
claims 5 and 9 already contains a Strong-Nakayama witness.  The universal conjecture now has the refutation recorded above. This thread
preserves the earlier module-theoretic progress and is no longer the live
umbrella target.

## Campaign mandate

- Exact target: prove `SτC_all` for finitely generated left modules over all
  Artin algebras, with self-orthogonality in every positive Ext degree and
  `1`-tilting in the convention below.
- Scope: a full-resolution proof campaign.  Literature search, ordinary
  scratch work, and discriminating computations are permitted; there are no
  owner exclusions beyond the repository contract.
- Resolution standard: a complete audited proof of the universal statement.
  A narrower positive result, finite verification, equivalent reformulation,
  or proof with a compatibility gap is progress but not completion.  If the
  statement is false, only a certified counterexample settles the target.
- Resource limits: preserve module-side and fixed-versus-universal scope;
  source claims require exact hypotheses and checkable locators, and durable
  computations require the repository computation protocol.
- Return conditions: resolution, a genuine owner dependency, a precise
  obstruction after credible in-scope routes are exhausted, or clearly
  diminishing expected value.

## Conventions

- `A` is an Artin algebra and all modules are finitely generated left
  `A`-modules.
- A module `T` is self-orthogonal when
  `Ext_A^i(T,T)=0` for every `i>0`.
- The target is

  ```text
  T self-orthogonal and tau-tilting => T is 1-tilting.
  ```

## Current theory map

Over artin algebras over each fixed commutative artinian base R, the
implication investigation has established FDC=>S-tau=>SNC; see
[homological-implications:74](../homological-implications/CLAIMS.md#74-strong-nakayama-witnesses-give-square-zero-self-orthogonal-tau-tilting-witnesses).
Every Strong Nakayama counterexample can be transported to a
self-orthogonal tau-tilting counterexample with square-zero annihilator.
Together with claim 5 below this identifies the square-zero restriction
with universal SNC, but does not prove the unrestricted reverse arrow.
The [artin-base proof](../homological-implications/notes/2026-09-16-185647-artin-base-strong-nakayama-tau-tilting-transfer.md)
extends the smaller construction beyond fields, without an independent
audit of the extension. It strengthens the scope of the existing arrow,
not the conjecture list. This cross-thread update does not resume the
inactive proof campaign.

For `I=Ann_A(T)` and `Abar=A/I`, a tau-tilting module `T` is already
1-tilting over `Abar`, and `I` is nilpotent.  The following conditions are
equivalent:

```text
T is 1-tilting over A
    <=> Ext_A^2(T,D(Abar))=0
    <=> Tor_1^A(I,T)=0.
```

Thus the central proof obligation is to derive either displayed vanishing
from the self-orthogonality of `T`; it then forces `I=I^2`, hence `I=0` by
nilpotence.  The conjecture is known for local, representation-finite,
minimal representation-infinite, finite-global-dimension, and syzygy-finite
Gorenstein algebras.  The parent implication-map record is
[`homological-implications:54`](../homological-implications/CLAIMS.md#54-self-orthogonal-wakamatsu-faithful-and-tau-tilting-chain).

A counterexample now has a much sharper necessary form.  If `T` is not
`1`-tilting and `R=A/I`, a minimal `A`-projective resolution of `T`, reduced
modulo `I` and dualized over `R`, yields an exact tail of right
`R`-projectives.  Its successive cokernels have projective dimensions
`1,2,3,...`; the first is an actual infinite syzygy of projective dimension
one.  Therefore

```text
T counterexample => findim(mod-R)=infinity,
T counterexample => R is not right Co-Gorenstein,
FDC_L(R^op)       => T is 1-tilting,
FDC_all           => SτC_all.
```

The same argument shows that `R` is self-orthogonal as an `A`-module and
that `Ext_A^{>0}(R,T)=0`.  The exact statement and proof are claim 1.

The ladder has substantially more structure than arbitrary FDC witnesses.
Writing `N=Tor_2^A(R,T)=Tor_1^A(I,T)`, claim 2 gives

```text
Ext_{R^op}^n(L_j,R) = Tor_{j+3-n}^A(R,T),
Tor_n^R(L_j,T)       = Ext_A^{j+3-n}(T,T)=0
```

in every degree supported by the finite projective resolution of `L_j`.
Moreover, `N` has `R`-grade at least two,

```text
Hom_R(N,T)=Ext_R^1(N,T)=0,
Hom_R(N,R)=Ext_R^1(N,R)=0,
```

and `L_0=Tr_R(N)`.  Thus a counterexample requires a special
grade-two/transpose obstruction whose entire unbounded finite-projective-
dimension ladder is `T`-acyclic.  If `T` is also `1`-cotilting over `R`,
these orthogonalities force `N=0` and close the conjecture for that module.

The `T`-acyclicity also transfers the ladder through the classical tilting
derived equivalence.  For `B=End_A(T)^op`, claim 3 constructs nonzero right
`B`-modules `L_j tensor_R T` of finite, unbounded projective dimensions.
Thus

```text
T counterexample       => findim(mod-B)=infinity,
FDC_L(End_A(T))        => T is 1-tilting.
```

A counterexample therefore violates FDC simultaneously on the relevant
right-module sides of both its faithful quotient and its tilting
endomorphism algebra.  These two failures are equivalent-strength under
the derived equivalence, rather than independent obstructions; claim 3's
additional value is the endomorphism-side formulation and explicit
witness family.

Claim 4 ties the defect directly to the first radical layer of the
annihilator.  With `W_q=Tor_q^A(R,R)` and `H_q=Tor_q^A(R,T)`, one has

```text
0 -> W_n tensor_R T -> H_n -> Tor_1^R(W_{n-1},T) -> 0.
```

Since `W_1=I/I^2`, a counterexample has

```text
0 -> Tor_2^A(R,R) tensor_R T
  -> N
  -> Tor_1^R(I/I^2,T)
  -> 0,
```

with nonzero final term.  The same associativity argument produces the
explicit module `Y=D(L_0)` in `fac(T)`, with `id_R(Y)=1` and

```text
D End_R(N) -> Ext_A^3(T,Y)
```

injective.  Hence the restriction from `R` to `A` must create a nonzero
third Ext on this finite-injective-dimension object; eliminating that
specific compatibility failure would prove the conjecture.

The square-zero-annihilator stratum has an ordinary module-level hardness
description.  If `I^2=0`, claim 5 turns `I` into an `R`-bimodule and gives

```text
RHom_R(I,R)=RHom_R(I,T)=0,
I tensor_R T=0,
Tor_1^R(I,T)!=0.
```

Thus a square-zero counterexample explicitly violates `SNC_L(R)`, and

```text
SNC_L(R) => T is 1-tilting                                  (I^2=0).
```

For a higher nilpotent annihilator, extending this argument requires the
mixed Ext-perpendicularity of `I` to descend to a nonzero power or graded
layer.  Resolving classes are not generally closed under the ideal images
needed for that descent.

Claim 9 sharpens the square-zero obstruction.  The nonzero module
`K=Tor_1^R(I,T)` has the same complete left perpendicularity as `I`, and
there are exact sequences

```text
0 -> K   -> I_1 -> I_0 -> 0,       I_0,I_1 in add(I),
0 -> K_0 -> K_1 -> I   -> 0,       K_0,K_1 in add(K).
```

Both `I` and `K` are non-torsionless semi-Gorenstein-projective modules.
Ringel--Zhang's finite-type theorem therefore shows that a square-zero
counterexample forces `R` to be non-left-weakly-Gorenstein and to have
infinitely many indecomposable torsionless semi-Gorenstein-projective
modules.  In particular, left weak Gorensteinness, finite torsionless
semi-Gorenstein-projective type, or torsionless-finiteness of `R` closes
the square-zero stratum.  The exact self-replication does not automatically
iterate because `K` lacks a natural second right `R`-action.

Claim 6 determines what does propagate through the whole annihilator
filtration.  For `Q_m=I^m/I^{m+1}` and `X=R,T`,

```text
Hom_R(Q_m,X)=0,
Q_m tensor_R T=0,
Tor_1^R(Q_m,T)!=0                                             (Q_m!=0).
```

Moreover `Ext_R^1(Q_1,R)=Ext_R^1(Q_1,T)=0`.  Thus the first layer has
left grade at least two against both targets, and every nonzero layer has
a nonzero degree-one image under the tilting derived equivalence.  The
unresolved filtration step is now isolated to propagation of positive
Ext; degree-zero and right-derived behavior are already rigid.

Claim 7 combines the finitistic-dimension obstructions with exact
representation-finiteness criteria.  Over any Artin algebra,

```text
A/Ann_A(T) representation-finite => T is 1-tilting.
```

Hence SτC holds for representation-finite and minimal
representation-infinite Artin algebras.  Over a finite-dimensional basic
algebra over an algebraically closed field, Xu--Zhang
(arXiv:2606.11684v1, Theorem 5.3) and claim 3 also give

```text
fac_A(T) intersect sub_A(T) representation-finite
  => T is 1-tilting.
```

Thus a counterexample must have a representation-infinite quotient and,
under the latter field hypotheses, a representation-infinite
generation--cogeneration intersection attached to `T`.

Claim 8 gives a finite-order reduction which preserves more of the
annihilator geometry.  Every counterexample has a square-zero shadow

```text
C=A/I^2,       J=I/I^2=Ann_C(T),       R=A/I,
```

in which `T` remains tau-tilting and

```text
Ext_C^1(T,T)=Ext_C^2(T,T)=0.
```

The bimodule `J` retains claim 6's grade-two and derived-tensor
conditions.  If `I^2!=0`, multiplication adds the essential constraint

```text
J tensor_R J -> I^2/I^3 -> 0,       I^2/I^3!=0.
```

Thus the higher-nilpotence branch requires a square-zero shadow with
`J tensor_R J!=0`; the `I^2=0` branch is already the Strong-Nakayama
obstruction of claim 5.  An explicit radical-square-zero Nakayama family
shows that nonfaithful tau-tilting modules can have arbitrarily long
finite initial self-Ext and first-layer grade vanishing while
`J tensor_R J=0`.  Consequently a fixed finite vanishing window cannot
replace self-orthogonality, and arbitrary square-zero shadows are too
broad: the multiplication/lift datum must be used.

Claim 10 establishes the boundary of that reduction.  For every `n>=4`
and every annihilator nilpotence index `m>=2`, an explicit tau-tilting
module has

```text
I^m=0,       I^(m-1)!=0,
Ext_A^q(T,T)=0       (1<=q<=n-1),
Ext_A^n(T,T)!=0.
```

Its first layer satisfies the claim-8 grade-two and derived-tensor
conditions and has `J tensor_R J!=0`.  When `m>=3`, the example lies
in the actual `I^2!=0` branch and multiplication
`J tensor_R J -> I^2/I^3` is an isomorphism.  Thus arbitrarily deep
finite self-Ext vanishing is compatible not only with a multiplicative
square-zero shadow but with a genuine higher-nilpotent lift. This earlier
calculation excludes a positive argument using only bounded truncations
of the self-Ext and annihilator-filtration data. The unrestricted
all-degree assertion is now refuted as recorded above.

Claim 11 strengthens the exact-category delooping route.  In any
extension-closed exact category with ambient-self-orthogonal relative
projectives, finite relative Guo--Igusa derived delooping of `X` forces
`Ext^2(T,X)=0`.  Applied here,

```text
ddell_fac(T)(D(R))<infinity  =>  T is 1-tilting over A.
```

Under `fac(T) ~= sub(DT)`, this is relative derived delooping of the
`1`-cotilting module `DT`.  Cotiltingness alone controls relative injective
coresolutions, not the projective syzygies in this invariant, so its
universal finiteness is now refuted by the self-orthogonal tau-tilting
counterexample and this implication. Ambient derived-delooping resolutions also cannot
be imported unless their terms remain in `sub(DT)`.  Thus this is a stronger
conditional criterion than ordinary relative delooping, not a universal
proof and not an escape from the finitistic-dimension boundary.

## Durable claims

See [`CLAIMS.md`](CLAIMS.md).

## Current opportunities

- Exclude the claim-2 obstruction: force the grade-two module
  `N=Tor_2^A(R,T)` to vanish, or force its `T`-acyclic transpose `L_0` to
  become projective.  Either conclusion closes the conjecture without
  assuming FDC.
- Determine whether the simultaneous tilting and self-orthogonality over
  `A` impose enough cotilting or cogeneration over `R` to turn
  `Hom_R(N,T)=Ext_R^1(N,T)=0` into `N=0`.
- Seek a direct proof that the special quotient `R=A/Ann_A(T)` is right
  Co-Gorenstein, or at least that its particular module `L_0` is
  Gorenstein-projective; either conclusion would close the conjecture.
- Determine whether the bimodule origin of
  `Tor_2^A(A/I,T)` prevents the unbounded finitistic-dimension ladder over
  `R^op`; this is stronger than applying FDC as a black box.
- Analyze the radical filtration of `I=Ann_A(T)` beyond claim 6: determine
  whether the nonzero quotient `N -> Tor_1^R(I/I^2,T)` can coexist with
  the left grade-two conditions on both `N` and `I/I^2` and with every
  nonzero graded layer having a shifted nonzero tilting-derived image.
- Exploit the claim-8 dichotomy only through all-degree structure.  Claim 10
  realizes the `I^2!=0` multiplication and all bounded shadow constraints to
  arbitrary finite Ext depth, so focus on why a single Artin algebra cannot
  sustain the resulting syzygy pattern indefinitely.  In the `I^2=0`
  branch, test whether claim 9's exact `add(I)`/`add(K)` configurations impose
  an all-degree finiteness or periodicity contradiction beyond
  Ringel--Zhang's finite-type theorem.
- Attempt to propagate the positive-degree part of
  `RHom_A(I,R)=RHom_A(I,T)=0` to a nonzero graded layer.  Claim 6 propagates
  the `Hom` and right-derived parts through every layer, so positive Ext
  is the precise remaining higher-nilpotence obstruction.
- Seek a direct bridge from `Ext_A^{>0}(T,T)=0` to
  `Ext_A^2(T,D(A/I))=0` through the exact category `fac(T)`.
- Test whether the explicit `Y=D(L_0)` from claim 4 must retain its
  `R`-side Ext vanishing after restriction to `A`; the only required
  contradiction is `Ext_A^3(T,Y)=0`.
- Test whether the module-specific delooping level of `DT` over
  `End_A(T)^op` must be finite, without assuming a global delooping
  conjecture.
- Determine whether the **relative derived** delooping level of `DT` in
  `sub(DT)` is finite.  Claim 11 shows this is sufficient, but
  `1`-cotiltingness alone does not supply the needed projective-syzygy
  resolution; any ambient-to-relative transport must be proved explicitly.
- Analyze whether the explicit derived-equivalent witness families
  `L_j` and `L_j tensor_R T` satisfy constraints beyond ordinary
  preservation of FDC failure; derived equivalence alone supplies no
  independent contradiction.
- Test whether the special category `fac_A(T) intersect sub_A(T)` is
  forced to be representation-finite, or whether its relative syzygies
  inherit a stronger restriction from self-orthogonality.  Claim 7 and
  Xu--Zhang's relative-delooping theorem would then close the conjecture.
- Use finite computations only to discriminate mechanisms and minimal
  obstructions; a bounded Ext calculation is not a proof of
  self-orthogonality.
- Do not seek a fixed finite replacement for self-orthogonality, even after
  imposing the multiplicative higher-nilpotent lift: claim 10 realizes all
  of that data to arbitrary finite depth.
