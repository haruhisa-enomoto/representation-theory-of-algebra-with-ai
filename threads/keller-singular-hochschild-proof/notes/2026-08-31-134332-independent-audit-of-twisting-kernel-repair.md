# Independent audit of the twisting-kernel canonicality repair

Date: 2026-08-31T13:43:32+09:00
Agent: Codex (`/root/keller_repair_auditor`)

## Scope and method

This is a mathematical-correctness audit of commit
`a7695c2381ebb383ffa2821f04acd6c1978eea93`, especially
[`2026-08-31-132007-twisting-kernel-canonicality-repair.md`](2026-08-31-132007-twisting-kernel-canonicality-repair.md).
It audits only the approved theorem for finite-dimensional split basic
algebras over an arbitrary field, with arbitrary radical multiplication and
the requirement that the `B_infinity` lift induce Keller's specified
`Phi_A`.  It does not address split-nonbasic or nonsplit algebras and is not
an exposition or manuscript review.

I first checked the repair, its earlier proof inputs, and the cited primary
sources without reading the previous strong-canonicality audit or its lead
adjudication.  Only after reaching the verdict below did I read
[`2026-08-31-110320-independent-strong-canonicality-audit.md`](2026-08-31-110320-independent-strong-canonicality-audit.md)
and
[`2026-08-31-112028-lead-adjudication-strong-canonicality-audit.md`](2026-08-31-112028-lead-adjudication-strong-canonicality-audit.md)
to test whether the two former defects had been closed.

## Verdict

**NOT YET CERTIFIED.**

The finite Koszul--Moore diagonal and the explicit finite bar section are
valid, and the formerly missing suspended-cell sign is corrected.  The weak
`B_infinity` quasi-isomorphism and the split relative-to-absolute
normalization remain usable without circularity.  However, the repair does
not prove that the two-sided Koszul--Moore/localization transport is the
selected CKWW Morita transport at the required dg-kernel level, nor does it
construct the comparison between that transport and Keller's independently
defined `H=F^!G^*`.  The first elementwise manifestation is the asserted
strict equality

```text
psi_z = K_z iota_KM                                      (3.5)
```

at repair lines 208--227.  Neither the cited sources nor the preceding
argument supplies the dg-functor diagram or chain homotopy from which this
equality would follow.  The subsequent all-degree and all-higher-term
calculation therefore does not establish
`K_z iota_KM Theta^(-1)=rho_mu(z)`.

No counterexample to the theorem or to the desired equality was found.  The
issue is an unproved load-bearing comparison, not evidence that the theorem
is false.

## Findings by proof obligation

### 1. The relative two-sided diagonal: proved

The construction

```text
C=Lambda^vee=E direct-sum J^vee,
T=Omega_E C,
Q_T=T tensor_tau C tensor_tau T
```

is the correct relative two-sided twisting resolution.  CKWW explicitly
treat `Lambda` as an augmented algebra in `E`-bimodules, construct the
conilpotent coalgebra `C=E direct-sum J^vee`, and define the canonical
twisting cochain into `Omega_E C`; see
`references/items/arxiv/2109.11278v3/source/arxiv-source.tex`, lines
1998--2033 and 2053--2087.  Keller's acyclic-twisting-cochain criterion says
that `T tensor_tau C tensor_tau T -> T` resolves the diagonal; see
`references/items/arxiv/1911.00965v2/source/HochschildCohomologyAndKoszulDuality.tex`,
lines 468--498 and 510--555.  The relative extension is legitimate here
because `E=k^r`, hence `E^e` is semisimple, and `J` is nilpotent, hence the
coradical filtration is finite.

The identification with the totalized universal-one-form sequence and the
base change to

```text
Q_L=L tensor_T Q_T tensor_T L
```

are checked at
[`2026-08-31-084137-semifree-dg-leavitt-resolution.md`](2026-08-31-084137-semifree-dg-leavitt-resolution.md),
lines 31--78 and 80--131.  CKWW's derived localization is the needed
homological epimorphism; their construction is at source lines 2143--2228.
The dg identification `Theta:Q_L -> P_mu`, including
`Theta(s d_univ(f))=-uf`, is checked in the semi-free note at lines 133--216.
No completion is used.

At this scope the suspension signs are coherent: `C` is concentrated in
degree zero, `tau` has degree one, and `s tau` has degree zero in the CLW bar
convention.  This is also consistent with CLW's relative bar differential at
`references/items/arxiv/2007.06895v3/source/Chen-Li-Wang-2021.tex`, lines
1420--1459.

### 2. The finite bar section: proved

Bar--cobar adjunction gives the dg coalgebra map

```text
j(c)=sum_(n>=1) (s tau)^tensor n barDelta^(n)(c).
```

Since `J^N=0` for some `N`, `barDelta^(n)(c)=0` for sufficiently large
`n`; thus every value of `j` lies in the ordinary direct-sum bar construction.
The induced two-sided map, followed by base change `T->L`, is a finite dg
`L`-bimodule map `iota_KM:Q_L->Bar_E(L)`.  In the `Theta` coordinates its
formula is exactly repair lines 122--127.

The section calculation is complete: `pi_mu` retains only the arity-one
term, sends `[f]` to `-uf`, and kills every higher summand of `j(f)`.  Hence

```text
pi_mu iota_KM(u)=sum_i u f_i m_i=u,
pi_mu iota_KM(v)=v.
```

This proves `pi_mu iota_KM=1`, including all higher coproduct terms rather
than assuming that they vanish.  The direct `k[x]/(x^3)` calculation at
[`2026-08-31-130413-kx3-deformed-section-and-euler-test.md`](2026-08-31-130413-kx3-deformed-section-and-euler-test.md),
lines 48--116, is a consistent nontrivial sign check, though the general
result comes from bar--cobar adjunction, not from that example.

### 3. Identification with the selected CKWW Morita kernel: unsupported

CKWW prove two relevant constructions:

- the main singular-Yoneda route, with the explicit nested tensor--Hom map
  `Y(E,E)=T^op` and after stabilization `SY(E,E)=L^op`; see CKWW source
  lines 1329--1372 and 1604--1711;
- the appendix Koszul--Moore and derived-localization route; see lines
  1998--2228.

The repair asserts at lines 189--205 that these are the same dg Morita
functor because they send `E` to the regular module and have the same
endomorphism map.  The conclusion would be valid after a checked
generator-level dg comparison, but that comparison is not provided.  In
particular, the main endomorphism map has explicit suspension signs (CKWW
lines 1338--1372), while the appendix gives the twisting functor and the
structural localization map without proving the commutative square that
identifies it with the main map.  The cited sources establish two
equivalences with the same endpoint; they do not literally state their
equality as quasi-functors.

This is plausibly a fixable omitted comparison.  A sufficient repair would
write the square from the twisting-cochain endomorphism model
`T^op` to `L^op`, show that its upper map is CKWW's explicit `phi` (including
the `(-1)^n` suspension and opposite conventions), and then invoke the
generator theorem for dg Morita functors with that square as input.

### 4. The equality `psi_z=K_z iota_KM`: unsupported and genuinely load-bearing

Repair equation (3.2) is the standard compatibility of tensor action with a
Morita bimodule.  It gives a natural derived isomorphism once the kernels and
cofibrant replacements are fixed; by itself it is not a literal equality of
chain maps.  More importantly, Keller's canonical morphism is not introduced
through that CKWW kernel.  Keller defines

```text
H=F^!G^*
```

using a right adjoint, the canonical transformation `F^*->F^!`, and the dg
quotient; see
`references/items/arxiv/1809.05121v10/source/arxiv-source.tex`, lines
563--625 and 627--664.  Keller explicitly notes that the intermediate
complexes are not automatically explicit or cofibrant because `H` contains a
right adjoint; see lines 797--817.

The repair defines `K_z` to be a bar representative of the result of
Keller's action and defines `psi_z` independently as the finite-stage action
on the transported diagonal.  It then declares (3.5) from tensor
associativity.  What is missing is a natural comparison between Keller's
`p^*H` and the two-sided twisting/localization kernel, followed by the chosen
CKWW Morita functor.  The fact that `F^*->F^!` is invertible on sums of
enveloping-algebra cells does not automatically give this comparison for a
singular class represented through Keller's truncation/quotient construction.

This is the surviving form of the former full-bar/Morita transfer gap.  The
new explicit section solves the old uncertainty about the lift of `u`, but a
section alone does not identify the cochain evaluated on it with Keller's
class.

### 5. The signed coordinate formula: correct as a small-model formula, unsupported as a Keller-action calculation

The sign repaired in Section 4 is correct.  CLW identify a degree-`d`
bimodule map with its suspended coordinate by

```text
phi |-> (-1)^d s^(-1) phi(u),
```

so coordinate `s^(-1)w` means `phi(u)=(-1)^d w`; see CLW source lines
3771--3778.  With `Theta(s d_univ(f))=-uf`, graded bimodule linearity then
gives

```text
phi Theta(s d_univ(f))=-(-1)^d w f.
```

This is compatible with the primal-generator formula at CLW lines
3843--3882.  Thus the former unsigned formula is genuinely repaired.

What is not proved is that the independently defined `psi_z` coming from
Keller's action has this value.  Repair lines 266--286 cite CKWW's cone
homotopy, whose external component is indeed source lines 1453--1464, but
the statement that the remaining contractions give `w f` with exactly one
`(-1)^d` crossing is not derived for an arbitrary finite stage.  No displayed
calculation tracks the left-module/right-`A` conversion, the `L^op`
endomorphism algebra, the degree of `z`, the tensor order, and the CKWW
stabilization signs simultaneously.  Therefore obligation 5 is unsupported
as a statement about Keller's representative, although its proposed final
sign is internally consistent.

### 6. All higher terms and stabilization: unsupported

Equation (3.6),

```text
<barDelta^(n)(f),x_1 tensor ... tensor x_n>=f(x_1...x_n),
```

correctly says that the iterated reduced coproduct is dual to iterated
radical multiplication.  It does not by itself calculate `K_z` on the bar
summand `(s tau)^tensor n barDelta^(n)(f)`.  The repair gives no formula for
the arity-`n` component of `K_z`, no termwise Koszul sign or opposite-order
calculation, and no proof that the Casimir insertions used by singular
stabilization match those components.  Consequently repair lines 229--243
and 306--315 do not imply equation (4.6) for every singular cochain.

The basis-spanning assertion is insufficient until the calculation is made
on every `E`-output and `J`-output basis cochain at an arbitrary form stage.
The `k[x]/(x^3)` Euler calculation checks one odd class only and explicitly
labels itself bounded at its lines 35--46 and 148--202.

A sufficient repair of obligations 4--6 would do one of the following:

1. construct a natural dg-kernel comparison

   ```text
   G^e p^*H  ==>  (two-sided Koszul--Moore/localization transport)
   ```

   with the selected CKWW quasi-equivalence `G`, and show on chosen
   cofibrant diagonal models that its component at `z` is (3.5); or
2. work only in `D(L^e)` but give a commutative derived diagram proving
   `[K_z iota_KM]=[psi_z]`.

In either form, the proof must then write the arbitrary-stage components of
`K_z`, evaluate them on the full finite sum `j(f)`, and check the suspension,
opposite, Koszul, Casimir, and stabilization signs term by term.  Obtaining
`-(-1)^d w f` for every basis cochain would prove (4.6) by linearity and
would be enough; literal strict equality is stronger than necessary.

### 7. Weak quasi-isomorphism and normalization: proved and noncircular

The weak linear comparison does not use Keller's invertibility.  The
factorization

```text
F_1^mu=pi_mu^* rho_mu
```

uses the unchanged graded CLW map.  The map `pi_mu^*` is a homotopy
equivalence because `P_mu` is finite relative semi-free and `pi_mu` has a dg
section and bar contraction; see the semi-free note, lines 218--249.  Since
`rho_mu` is a graded isomorphism and the chain property follows from the
injectivity of `pi_mu^*`, the quasi-isomorphism proof in
[`2026-08-31-084520-canonical-action-on-corrected-resolution.md`](2026-08-31-084520-canonical-action-on-corrected-resolution.md),
lines 29--72, is independent of canonicality.

The triangular normalization is also independent of the strong comparison.
Its two restriction maps and the mixed column identify both diagonal
cohomologies with the same singular Ext group; see
[`2026-08-07-215444-separable-triangular-normalization-and-proof.md`](2026-08-07-215444-separable-triangular-normalization-and-proof.md),
lines 28--173, and the underlying CLW triangular exact sequence at CLW source
lines 2806--2995.  The two legs preserve braces strictly and induce the
identity on singular Ext.  Hence normalization preserves Keller's specified
class **if** the relative comparison has first been identified with that
class.  It cannot supply the missing identification itself.

## Relation to the former two gaps

After the independent assessment above, comparison with the earlier audit
and adjudication gives the following regression result.

- The former suspended-cell sign gap is closed: equations (4.2)--(4.4) use
  the correct `(-1)^d` convention.
- The former full-bar/Morita transfer gap is not closed.  The explicit
  `iota_KM` is valuable and removes the existential-section obstruction, but
  the proof now places the unsupported step at the identification of the
  CKWW kernels and at equation (3.5).  Equations (3.6) and the Casimir
  relation do not replace the missing Keller/CKWW kernel comparison or the
  arbitrary-stage cochain calculation.

Accordingly, the repaired evidence supports the weak theorem and a corrected
candidate for the strong map, but it does not yet support status
`proved/agent` for the strong canonical-map theorem.
