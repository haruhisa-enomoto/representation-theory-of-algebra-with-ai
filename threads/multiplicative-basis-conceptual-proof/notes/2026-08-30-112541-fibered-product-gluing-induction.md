Date: 2026-08-30T11:25:41+09:00
Agent: Claude
Type: theory

# Gluing two standard quotients: an induction that never sees the deformation cocycle

## Scope

New proof architecture, complementary to Theorem H.  `A` basic
representation-finite, `P=ray(A)`, all proper ray quotients standard.  A
*minimal ray* is a ray killed by every nonidentity ray on both sides (a
one-element ray ideal).  A minimal ray `μ` is a *value* if some zero pair
`(r,s)` has insertion `rg_ys=μ` or some ray `q` with an essential contour
has `q⟨j⟩=μ` (some degree `j`).  Notation of the general-case note for
the degree-`i` forms `F_μ` (the equations valued at `μ`).

## Result

1. **Fibered product.**  For distinct minimal rays `μ≠μ'`, `J_μ∩J_{μ'}=0`,
   so `A≅A/J_μ ×_{A/(J_μ+J_{μ'})} A/J_{μ'}` and
   `kP≅k(P/μ)×_{kP''}k(P/μ')` with `P''=P/(μ,μ')`.  Given ray-preserving
   isomorphisms `f:A/J_μ→k(P/μ)`, `f':A/J_{μ'}→k(P/μ')` (induction on
   `dim A`), put `θ=\bar f'\bar f^{-1}∈Aut_{ray}(kP'')`.  If `θ=\bar g'^{-1}\bar g`
   for automorphisms `g` of `k(P/μ)`, `g'` of `k(P/μ')`, then `gf` and
   `g'f'` glue to `A≅kP`.
2. **Lifting criterion.**  A ray-preserving derivation `D` of `kP''` lifts
   to `k(P/μ')` iff `D` satisfies the homogeneous `μ`-equations
   (`F_μ(D)=0` in every degree).  Proof: `D(b_μ)=0` is forced; pairs with
   `rs=μ` are automatic (deeper terms vanish); zero pairs with insertion
   `μ` give `c_r+c_s=0`; stable pairs `(r,s)` with `(rs)⟨j⟩=μ` require a
   consistent new coefficient `φ_{rs,j}`, i.e. the homogeneous contour
   equations over `rs`.  The degree-zero (scalar) part lifts by the same
   contour condition in degree zero.
3. **Gluing lemma.**  `A≅kP` whenever some pair of distinct minimal rays
   satisfies `im(F_μ,F_{μ'})=im F_μ ⊕ im F_{μ'}` on `Der(kP'')`
   (equivalently `ker F_μ+ker F_{μ'}=Der`), degree by degree.  Proof:
   split `θ` by degree; at each degree write the derivation of `θ` as
   `D_1+D_2` with `F_{μ'}(D_1)=0`, `F_μ(D_2)=0`; lift `D_1` to `P/μ` and
   `D_2` to `P/μ'`; the correction pushes the mismatch to higher degree.
   Sufficient conditions: (a) `μ'` is not a value (`F_{μ'}=0`); (b) every
   `μ'`-equation has an unknown absent from all other equations; (c) the
   `μ`- and `μ'`-forms are independent on `Der(kP'')`.
4. **Checks.**  Riedtmann's `P`: minimal rays `αγβ` (critical value,
   form `c_α+c_β`) and `γ^3` (fold value, form `c_α+c_β−2c_γ`); `P''` has
   no equations, so (c) holds iff `2≠0`.  Correct in both directions.
   The single diamond (`t⇄y⇄x`, `z`; `ab=gd`, `bλ=κa`, `λκ=0`) has the
   unique minimal ray `abλb`; gluing does not apply, but the base case is
   trivial there (`P/μ` has no equations, the diamond form is nonzero).
5. **What the induction now needs.**  (T1) For mild `P` with two or more
   minimal rays: a pair satisfying (a), (b) or (c).  (T2) The base case
   of a unique minimal ray: the `μ`-forms independent on `Der(P/μ)`.
   Local forms that are far apart never interact (disjoint supports and
   no chain of difference equations between them), so the induction peels
   local forms one at a time; the parent's classification is needed only
   for *tight* `P`: a unique minimal ray, or every pair of minimal rays
   interacting.  Tightness is a strong global condition (every socle of
   `P` is a loop insertion carrying a contour or a critical pair) and may
   be classifiable with much less than Sections 6--7.
6. **Why this is different from Theorem H.**  Theorem H asks that the
   `μ`-forms be independent of all other forms for every `μ` (every
   cocycle integrates).  Gluing asks only for one pair with no
   cross-interaction, and never looks at the cocycle of `A`: the two
   quotients are standard by induction, and only their overlap must be
   reconciled.  This is exactly where the parent's simultaneity and
   overlap arguments were spent.

## Evidence

**1.**  For ideals `I,I'` of any ring with `I∩I'=0`, `R→R/I×_{R/(I+I')}R/I'`
is an isomorphism.  `J_μ=kb_μ`, `J_{μ'}=kb_{μ'}` are ideals by the
ray-ideal lifting note, and distinct.

**2.**  In `k(P/μ')` the only new ray is `μ`; all products involving
`b_μ` with nonidentity rays vanish.  The derivation identity is checked on
the three kinds of pairs listed; for a stable pair the `μ`-component of
`D(b_r)b_s+b_rD(b_s)` is the cut formula total, cut-independent along one
path, and consistency over the paths of `rs` is the contour system.

**3.**  Unipotent filtered group argument: `Aut_{ray}` is filtered by
degree with associated graded the derivations in each degree; the scalar
part is handled by the degree-zero contour condition at `μ` and `μ'`.

**4.**  Riedtmann: `P''=P/(αγβ,γ^3)` has `αβ=0`, `γ^2=βα`, and no
valued equation.  Diamond minimal rays computed by hand: every other socle
is not killed by some adjacent arrow (`aκa·b=γ_tG≠0`, `gdλb·` etc.).

## Canonical implications

New ledger item: tightness stratum (T1) and base case (T2).  If tight
`P` are exactly the parent's local forms up to interaction, the
classification shrinks to the tight case.
