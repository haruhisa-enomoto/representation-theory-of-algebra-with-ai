Date: 2026-08-30T11:59:14+09:00
Agent: Claude
Type: theory

# Syzygy supports are saturated; what the diamond case really imports

## Scope

Sharpens the private-arc step of the general-case elimination.  Fix a
degree `i` and the valued equations of `C_i(P)`: critical pairs (forms
`c_α+c_β`), folds, bridges, and diamonds `(ab,gd)` with forms
`Σ_{live in ab}c−Σ_{live in gd}c`.  Nothing here assumes Prop. 7.1.

## Result

1. **Saturation lemma.**  If `Σ_Eλ_E L_E=0` with all `λ_E≠0` on a set
   `S` of equations, then every unknown occurring in some `E∈S` occurs
   in at least two members of `S`.  (Each coefficient is `±1` or `2`,
   nonzero when `2∈k^×`, so a single occurrence cannot cancel.)  Hence a
   nontrivial syzygy lives on a *closed* configuration in which every live
   arrow is shared, and the incidence graph equations--unknowns has minimum
   degree two.
2. **Types are exclusive.**  For fixed `i` an arrow is of at most one type
   `B`, `L`, `F`.  So an arc arrow (`B` at its inner end) of a diamond
   is never the `g` (type `L`) or `d` (type `F`) of another diamond, and
   never a member of a critical pair (general-case note, item 4).  The
   last case of the private-arc lemma is therefore automatic.
3. **Harmless sharing.**  Two diamonds with the same arc `ab` and distinct
   second sides have forms differing in private potentials; two diamonds
   sharing only `g` (or only `d`) have private arcs.  Extra internal
   objects on a side add no live position unless the cut there is live,
   and a live interior cut is a bridge identity (linear-system note, item
   3).  So Prop. 7.1(1)--(2) is not needed for the linear proof; only the
   sharing pattern of live arrows matters.
4. **Smallest saturated diamond configuration.**  Four diamonds
   `(ab,gd)`, `(ab',gd')`, `(a'b',g'd')`, `(a'b,g'd)` on objects
   `t,t'→y,z→x,x'` have the syzygy `D−D'+D''−D'''=0`.  The corner on
   `{t,t',y,z}` has the separated cycle `t^+—y^-—t'^+—z^-—t^+`, so this
   configuration is representation-infinite by the radical-square
   quotient.  More generally, any saturated configuration in which some
   object receives two arc arrows and some object emits two potential
   arrows toward common targets contains such a cycle.
5. **Reduced import.**  With items 1--3, the elimination of the diamond
   block needs exactly: *no two valued diamonds share a first arc arrow
   with different second arc arrows (fan-out at `y`), and dually no
   fan-in.*  The parent obtains this from the reverse arrows `κ:y→t`,
   `λ:x→y` with `bλ=κa` (Prop. 6.4(1)); given them, fan-out gives the
   `D̃_5` on `t^+ (y^-,z^-,z'^-)`, `y^- (t^+,x^+,x'^+)` and fan-in is
   dual (general-case note, item 5).  So the whole diamond import of the
   linear proof is Prop. 6.4(1): *the loop at the middle object `y` of a
   valued diamond has a second representative `κa` through the source*.
6. **Where the parent's proof of 6.4(1) is not template-type.**  Step 1
   (tree source 24) and Step 5 are hand arguments; Step 2 uses the Tits
   values of `G02` (sixteen vectors, hand-checkable); Step 3 uses four
   crowns (Prop. 5.2); Step 4 uses source 27, an eight-object source with
   one commutativity relation, whose representation-infiniteness and
   coefficient naturality are computed (orbit count `F01`).  This last
   step is the only place in the diamond import that is not a one-line
   enumeration by the rule of Lemma 3.4(3)--(4).

## Evidence

1. Coefficient inspection of the forms.  2. `B`: `g_sα=αg_t≠0`; `L`:
   `g_sα≠0=αg_t`; `F`: `g_sα=0≠αg_t`; pairwise contradictory.
3. Each potential lies in at most one critical pair (matching lemma), whose
   other member is private to that pair unless it is the `d` or `g` of a
   diamond; triangular order: pairs, then diamonds.  4. Direct computation
   of the alternating sum; the separated edges are `a,a'` into `y^-` and
   `g,g'` into `z^-`.  5. Reading of the private-arc proof: the cases
   "same `a`" and "same `b`" use Prop. 6.4(1) and separated graphs only;
   the cases "same arc" and "arc equals potential" are removed by items 2
   and 3.  6. Reading of body.tex lines 3499--3990.

## Canonical implications

The certificate audit changes: D01, D02, D05, D06 and sources 28--29
are not needed by the linear proof; the diamond import is Prop. 6.4(1)
alone, and inside it the single computational input is source 27
(`F01`).  This is the decisive open stratum for a fully conceptual proof.

## Correction (2026-08-30T12:01:54+09:00)

Item 5 overstates the removal of Prop. 7.1.  The `D̃_5` argument for
fan-out at `y` uses, at `y^-`, the three edges from `t^+` (arrow `a`)
and from the last ordinary arrows `e,e'` of the reverse rays `λ:x→y`,
`λ':x'→y`.  It needs `e≠e'` and `e,e'≠a`.  If `λ,λ'` end with the same
arrow, or a reverse ray factors through `t`, the separated graph of the
six-object corner is Dynkin and the parent's Prop. 7.1(3) (sources 28--29)
is still required.  So the diamond import is Prop. 6.4(1) plus this
residual case of Prop. 7.1(3); item 6 stands for Prop. 6.4(1).
