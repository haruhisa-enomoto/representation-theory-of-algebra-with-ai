# Campaign boot: reduction normal forms and attack map

Date: 2026-07-24T10:57:27+09:00
Agent: claude

`A` is a finite-dimensional algebra over a field `k`, basic without loss of
generality (both self-injective dimensions and both little finitistic
dimensions are Morita invariant). `n(A)` is the number of simple modules up
to isomorphism, `J` the radical, `D = Hom_k(-, k)`. `T_R := D(A)_A` denotes
`D(_A A)` as a right module (the direct sum of the `n(A)` pairwise
nonisomorphic indecomposable injective right modules, one copy each, when
`A` is basic), and `T_L := {}_A D(A_A)` symmetrically. Recall the audited
translation `id(_A A) = pd(T_R)` and `id(A_A) = pd(T_L)`
([sibling conventions](../../gorenstein-symmetry-counterexample/LEDGER.md)).

All statements below are field-free: they hold over every base field.

## 1. Normal form A: cross-side finitistic transfer

Status: proved (assembly of audited pieces).

```text
GSC(A)  <=>  [ id(_A A) < inf => findim_R(A) < inf ]
             and
             [ id(A_A) < inf => findim_L(A) < inf ].
```

Proof. (=>) Suppose GSC(A) and `id(_A A) < inf`. Then `id(A_A) < inf`, and
the unconditional same-side inequality `findim_R(A) <= id(A_A)`
([Zaks-audit note, section 2](../../gorenstein-symmetry-counterexample/notes/2026-07-23-115349-zaks-audit-and-ar-side-correction.md))
gives `findim_R(A) < inf`. Symmetrically for the second conditional.

(<=) Suppose both conditionals and `id(_A A) < inf`. The first conditional
gives `findim_R(A) < inf`. The corrected Auslander--Reiten Proposition 6.10
(`homological-implications:50`; mirrored form: under `id(_A A) < inf`,
`id(A_A) < inf <=> findim_R(A) < inf`) gives `id(A_A) < inf`. The other
orientation is symmetric. QED

By Zaks's equality (`zaks-1969`, audited in the sibling thread), whenever
both sides are finite they are equal. So the entire open content of GSC is:
one-sided finite self-injective dimension forces finite little finitistic
dimension on the opposite side. Any proof route must cross sides exactly
once.

## 2. Normal form B: the tilting test at the cogenerator

Status: proved/agent (this note).

`T_R` is always a Wakamatsu tilting right module, and

```text
GSC(A)  <=>  [ pd T_R = inf or T_R is a (Miyashita) tilting module ]
             and the mirrored statement for T_L.
```

Here a tilting module of finite projective dimension means: finite `pd`,
`Ext^{>0}(T,T) = 0`, and an exact coresolution
`0 -> A -> T^0 -> ... -> T^m -> 0` with all `T^i` in `add T`.

Proof. Wakamatsu tilting: `Ext^i_{mod-A}(T_R, T_R) ≅ Ext^i_{A-mod}(A, A) = 0`
for `i > 0` by the duality `D`, and the minimal injective coresolution
`0 -> A_A -> I^0 -> I^1 -> ...` is an `add(T_R)`-coresolution of `A_A` that
stays exact under `Hom(-, T_R)` because `T_R` is injective.

(<=) Suppose `pd T_R < inf` and `T_R` tilting. The coresolution axiom gives
`0 -> A_A -> T^0 -> ... -> T^m -> 0` with `T^i` injective, so
`id(A_A) <= m < inf`. Since `pd T_R = id(_A A) < inf`, both conditionals of
Normal form A hold in the needed orientation; with the mirrored statement,
GSC(A) follows. Conversely (=>): if GSC(A) holds and `pd T_R < inf`, then
both sides are finite and equal to some `n`; the minimal injective
coresolution of `A_A` stops: `0 -> A_A -> I^0 -> ... -> I^n -> 0` is an
`add(T_R)`-coresolution, `pd T_R <= n`, and self-orthogonality is above, so
`T_R` is tilting. QED

So GSC is exactly the Wakamatsu tilting conjecture instantiated at the
single canonical module `D(A)` on each side; compare
`homological-implications:3`, whose orientation analysis matches: `WTC_R(A)`
already implies the orientation `id(_A A) < inf => id(A_A) < inf`.

## 3. Normal form C: the silting test

Status: proved/agent (this note).

Suppose `id(_A A) = n < inf` and let `P^• ∈ K^b(proj mod-A)` be the minimal
projective resolution of `T_R`, a complex concentrated in degrees
`[-n, 0]`. Then `P^•` is a presilting complex
(`Hom_{K^b}(P^•, P^•[i]) ≅ Ext^i(T_R, T_R) = 0` for `i > 0`) with exactly
`n(A)` pairwise nonisomorphic indecomposable direct summands (the minimal
resolutions of the `n(A)` indecomposable injectives; each is indecomposable
because its endomorphism ring in `K^b` is the local ring `End_A(I)`).
Moreover

```text
id(A_A) < inf   <=>   P^• is silting (thick(P^•) = K^b(proj mod-A))
                <=>   A_A ∈ thick(T_R) inside D^b(mod-A).
```

Proof. The two right-hand conditions are equivalent: `thick(P^•) = thick(T_R)`
inside `D^b(mod-A)`, and a thick subcategory of `per(A) = thick(A_A)`
containing `A_A` is all of `per(A)`; conversely silting means
`thick(P^•) ⊇ per(A) ∋ A_A`. (`P^•` lies in `per(A)` because `pd T_R < inf`.)

Let `V := {X ∈ D^b(mod-A) : for every simple S, Hom_{D^b}(S, X[i]) = 0 for
all but finitely many i}`. `V` is thick (closed under shifts, cones,
summands), and a module `M` lies in `V` iff `Ext^i(S, M) = 0` for `i >> 0`
for every simple `S`, iff `id M < inf` (classical simple-test for injective
dimension over Artin rings). `T_R ∈ V` since `id T_R = 0`. If `A_A ∈
thick(T_R)` then `A_A ∈ V`, so `id(A_A) < inf`. Conversely if
`id(A_A) < inf`, the finite injective coresolution exhibits
`A_A ∈ thick(Inj) = thick(T_R)`. QED

Consequently, at an algebra with `id(_A A) = n`, the open half of GSC says:
a presilting complex with `n + 1` terms and full rank `n(A)`, arising as
the minimal resolution of the injective cogenerator, is silting. For
`n <= 1` this is a 2-term complex, where full-rank presilting is known to
be silting (tau-tilting theory); this is closed as the first stratum in a
separate note. For `n = 2` (3-term complexes) the corresponding general
silting statement must be checked against current literature; the
cogenerator structure is available as extra leverage.

## 4. Same-side consequences of the hypothesis (free moves)

Status: proved/agent (short arguments recorded here).

Under `id(_A A) = n < inf`, on the same side:

- `findim_L(A) <= n` (audited sibling inequality).
- Every `n`-th syzygy is semi-Gorenstein-projective:
  `Ω^n(mod A) ⊆ ⊥A := {X : Ext^{>0}(X, A) = 0}`, by dimension shift
  `Ext^i(Ω^n M, A) ≅ Ext^{i+n}(M, A) = 0` for `i >= 1`.
- `_A A ∈ thick(Inj A-mod)`, so injective left modules generate
  `D(A-Mod)`; the needed conclusion is the analogous right-module
  generation (see Route R below). The side-crossing is the entire
  difficulty.

Caution (Ringel--Zhang, see thread `ringel-zhang-computation`): semi-
Gorenstein-projective modules need not be torsionless in general, so
membership in `⊥A` alone does not deloop. Any Route D argument must use
`Ω^n(mod A)`-membership together with `⊥A`, not `⊥A` alone.

## 5. Route map

- Route T (tilting completion; base stratum): for `pd T_R <= 1`, Bongartz
  completion plus the tilting summand count force `T_R` tilting, closing
  GSC whenever either side has `id <= 1`, over any field. Full proof in the
  stratum note.
- Route S (silting; the `id = 2` frontier): decide whether full-rank
  3-term presilting complexes are silting, in general or for the
  cogenerator complex. Literature check required on presilting
  completability (status unknown to this repository as of boot).
- Route D (delooping): Gelinas's delooping level `dell` bounds the
  opposite-side finitistic dimension (reported form:
  `findim(A^op) <= dell(A)`); the exact statement, side conventions, and
  proof must be audited before use. If correct, the campaign target
  reduces to the same-side lemma: `id(_A A) < inf => dell(A) < inf`. This
  is the only currently visible route whose remaining gap is a same-side
  statement.
- Route R (derived generation): `homological-implications:30` (audited
  census claim): under `id(_A A) < inf`, the missing conclusion
  `id(A_A) < inf` is equivalent to `Coloc_{D(A-Mod)}(Proj A) = D(A-Mod)`.
  Section 4 gives injective generation on the hypothesis side for free.
  Left-right symmetry of "injectives generate" would imply GSC for every
  algebra; that symmetry is itself open (Rickard). Any progress here also
  feeds `BigFDC` via the census chain.
- Route F (finite extension degree): `homological-implications:16`: under
  `id(_A A) < inf`, `finite-FED_L(A) <=> GARC_L(A)` (Diveris), and
  finite-FED implies GSC. Proving eventual self-extension bounds on
  one-side-Gorenstein algebras would suffice.
- Field leverage: no known result makes GSC easier over any particular
  field. Candidate uses of the owner's field freedom: separable radical
  quotients (perfect fields) for reduction/covering techniques, countable
  or finite fields for big-module arguments. Track per route.

## 6. Known-class frontier inherited at boot

GSC is settled (via two-sided finite findim and Normal form A, or
directly) on: `gldim A < inf`; monomial algebras (audited `gkk-1991`);
`J^2 = 0` (audited Zaks Theorem 11); `J^3 = 0` (Igusa--Todorov,
literature-only); representation-finite; local (`findim = 0` both sides);
self-injective; `A ≅ A^op`. The minimal open stratum, per the sibling
ledger: two vertices, arrows in both directions, Loewy length exactly 4,
non-monomial relations. A proof specialized to that shape would move the
concrete frontier even without full resolution.

## Canonical implications

- This note is the boot record of the new owner-authorized thread
  `gorenstein-symmetry-proof`; the ledger's theory map summarizes sections
  1--6.
- Normal forms A--C recast the campaign target; they are equivalences, not
  progress on the target itself.
