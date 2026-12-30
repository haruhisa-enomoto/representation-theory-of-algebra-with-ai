# Audit of the completed proof (claims 3--6 route)

Date: 2026-08-10T12:44:34+09:00
Agent: claude

## Scope of this audit

Second full audit of claim 1.  The first audit
([2026-08-07-074609](2026-08-07-074609-proof-audit.md)) covered the
retracted conditional proof and its sources.  The completed route --
claims 3--6, recorded in the four notes of 2026-08-07 21:26--21:54 --
had no independent audit.  This audit checked every load-bearing
citation in those four notes against the local TeX sources at the
stated line ranges, independently re-derived the structural arguments
where feasible, and type-checked the final composition in claim 1.

## Result in one line

No error found.  All checked citations are accurate, and the two gaps
that invalidated the first proof are genuinely closed by new,
source-anchored mechanisms rather than reassertion.  Three steps remain
at sketch level; `proved/agent` stands at the recorded scope, with
owner checking to start at the canonical-action bridge in claims 3--4.

## Citation fidelity: clean

Every load-bearing citation checked says what the notes say it says.

- CKWW arXiv:2109.11278v3, Lemma `lem:theta` (TeX 1449--1465): the cone
  homotopy `h` with `delta(h) = pr - theta_X o (m_X,0)` and external
  component `-s a_1 tensor ax`, minus sign included.  This is the exact
  source of the claim-3 formulas (2.1)--(2.2).  Crucially, CKWW prove
  it for an **arbitrary** algebra extension `E -> Lambda`, which is
  what claim 4's mu-independence argument needs.
- CKWW `thm:SY-Leavitt` (1611--1711): `SY(E,E) ~= (L_E(M),partial)^op`
  as dg algebras, again for arbitrary `Lambda` under (Fin1)--(Fin2);
  the `psi~_p` formulas with the `(-1)^(pn)` signs (1621--1650) and the
  differential check on generators (1696--1710) match the notes.  The
  (Fin1)/(Fin2) hypotheses hold in the application (Wedderburn--Malcev
  section, `E` semisimple).
- CKWW `prop:iso-path` (643--673): the relation `1-c` kills exactly the
  iteratively deleted sink idempotents, by the height induction the
  notes describe.
- CLW arXiv:2007.06895v3, triangular section (2806--3060):
  `splitdecomposition1`, the differential matrix with entries
  `-s^-1 alpha~_p` and `s^-1 beta~_p`, the stagewise short exact
  sequence, the stabilization-compatibility diagram, `lem:computesgspace`,
  and `prop:HH-sg-long` (hypothesis: `M` projective on each side;
  connecting map `(-alpha_sg, beta_sg)` identified through the lifting
  lemmas and the derived-quotient diagram).  All match claim 6's
  (1.5)--(1.9).
- CLW proof of `thm:quasi-iso-bimod` (3049--3060): when `alpha_sg` and
  `beta_sg` are isomorphisms, the pullback/pushout square makes both
  restrictions quasi-isomorphisms, and CLW themselves assert they are
  strict `B_infinity` morphisms.  This is claim 6's entire argument
  shape, in print, for the absolute two-block case.
- CLW `lemma-CL1` (2031--2065): the left/right swap `B_infinity`
  isomorphism used in (3.2) of the final note.
- CLW `lemma7.3-split` (2131--2143): the strict relative-to-absolute
  inclusion, whose construction visibly uses that `E` is split (the
  relative form space embeds in the absolute one only for `E=k^n`).
  This corroborates the separability boundary found in
  [2026-08-07-212655](2026-08-07-212655-split-action-and-separability-boundary.md).
- CLW `remphi1alpha` (3879--3883): `Phi(s^-1 u)(s alpha-bar) = -alpha u`
  -- the published split value agreeing with the claim-3 derivation.
- CLW `proposition-Phi` (4047--4081) and the `B_infinity` verification
  (4085 onward), including the vanishing rule when an input lies in
  `direct-sum e_i L e_i` (4116--4117), matching claim 5's Taylor
  coefficient definition (3.1) and its vanishing convention.
- Keller arXiv:1809.05121v10 (785--817): `H` then `p^*` bijective, and
  the chain-level obstruction remark, as the ledger's theory map
  states.  (First audit had verified Keller's construction in detail;
  re-confirmed the endpoint.)
- Gerstenhaber--Schack derived text: present, Theorem 1.2 and the
  relative bar discussion at the cited pages.

## Independent checks that held up

- **Claim 6 block structure.**  I re-derived the triangular
  decomposition: `S`-bilinearity forces a cochain to preserve the
  diagonal idempotents `f_0, f_1`, so pure block-`i` inputs give pure
  block-`i` outputs.  This yields the three-column decomposition, makes
  the mixed column a subcomplex (the diagonal components leak into the
  mixed column, never conversely), gives the short exact sequence
  (1.7), and makes both restrictions strictly compatible with the
  differential, cup product, and all braces.  The strictness claim is
  sound, and matches CLW's own assertion in the absolute case.
- **Claim 6 quasi-isomorphism argument.**  With `M = A` the regular
  bimodule, `- tensor_A A` and `A tensor_A -` are canonically the
  identity of `D_sg(A^e)`, so both connecting maps are the canonical
  identification; the long exact sequence then exhibits
  `H(C_sg,R,S(Gamma))` as the graph of the canonical identity, and both
  restrictions are quasi-isomorphisms inducing the same identification
  on singular Ext.  Mixed-column projectivity follows from
  `E_0 tensor_k E_1^op` semisimple, as the note argues.
- **No hidden split hypothesis in claim 6.**  For `E_1 = k 1_A` no
  splitting `A -> k` is needed: only the subalgebra enters the relative
  bar; CLW's split surjection `epsilon` is used for their strict
  inclusion (not used here) and CKWW's `pi` only for the Yoneda
  generator (claims 3--5, where `pi` is `A -> A/rad`).
- **Step (3.3) of the final note.**  The strict relative-to-absolute
  map for the ordinary Hochschild complex of `L_mu` exists for
  arbitrary separable `E` because there is no output-form
  stabilization: precomposition with the bar quotient needs no section.
  The obstruction of note 212655 section 4 genuinely does not apply.
- **Small identities.**  The Cuntz--Krieger substitution
  `sum alpha^* alpha u = u`; the `M_2(k)` counterexample to a monoidal
  separability section; the sign conventions of the CKWW structure maps
  (carried by CKWW's own verified diagram `align:commutativediagramLR`);
  the type-check of the full composite (5.1), which reproduces CLW's own
  main-theorem architecture (their TeX 3159) with `lemma7.3-split`
  replaced by the claim-6 zigzag.

A reliability observation: claim 6, the newest and least-reviewed
piece, is materially closer to the literature than the ledger
suggests.  It is a two-relative-bases adaptation of CLW's own
`thm:quasi-iso-bimod` machinery with the regular bimodule in the
corner, not a from-scratch construction.  Its residual risk is
correspondingly low.

## Sketch-level steps (the audit's substantive findings)

1. **The canonical-action bridge (claims 3--4) -- the heart, still the
   thinnest.**  What is now solid: at the square-zero point the
   restricted action is a morphism off the two-term resolution `P`, so
   its class is determined by the object values and the arity-one
   value; the arity-one value `-alpha u` is forced by CKWW's own
   localization homotopy and independently cross-checked against the
   universal derivation and against CLW's published formula.  What
   remains prose: the assertion that Keller's `p^* o H`, computed in
   the CKWW cone model, is represented by exactly this assembled
   cochain -- i.e. model-independence of the dg-quotient computation --
   and, for nonzero radical multiplication, that the same graded
   composite (claim 4's `K^gr_Lambda`) is still a valid representative
   of Keller's action, with primitive twisting supplying only the
   cochain-map property.  No comparison functor or component-level
   verification beyond arity one is displayed.  This is far better
   anchored than the rejected Lemma 4.1, but it is the step to check
   first.
2. **Descent of canonicality (claim 5, section 4).**  Naturality of
   Keller's map under finite separable scalar extension and under the
   full-idempotent Morita equivalence is asserted in three sentences
   ("both `H=F^!G^*` and `p^*` are formed from derived tensor, derived
   Hom, and restriction").  This single step carries canonicality from
   split basic algebras to the arbitrary separable scope, and nothing
   in the sources states it.  The `B_infinity`-identity descent in
   claim 5 sections 1--3, by contrast, is now architecturally correct:
   the Taylor coefficients are defined basis-freely first and the
   identities reflected through faithful functors.
3. **Displayed-sign debt.**  Claim 6's relative re-derivation of CLW's
   lemmas is asserted with "changes no step" (my re-derivation above
   supports the structure, but the signs of (1.5)--(1.9) are not
   displayed); claim 3's sign cancellation in section 3 is one line;
   and (3.3)'s dg extension of Gerstenhaber--Schack is standard but
   uncited for dg algebras.  A uniform sign slip would perturb "induces
   the identity" claims by a sign; since all induced maps are graded
   algebra maps this would likely be self-correcting, but it has not
   been checked line by line.

## Verdict

`proved/agent` is retained at the recorded finite-dimensional
separable-quotient scope.  No error found; no false canonical state
identified; the ledger's description of the route is accurate,
including its corrections section.  The proof is substantially stronger
than at the 2026-08-07 audit: both previously fatal gaps are closed by
mechanisms anchored in the sources.  Owner checking should start at
the claim-4 bridge (note
[2026-08-07-213018](2026-08-07-213018-split-deformation-canonicality.md),
sections 2--3), then claim 5 section 4, then the sign bookkeeping in
claim 6.

The scope caveat from the first audit is unchanged: this is the
finite-dimensional-over-a-field case with separable semisimple
quotient, in the strong canonical-map form; Keller's broader smooth
noetherian setting is not covered.  Literature status was not
re-searched (last checked 2026-08-07: open, strong form untreated even
in the split square-zero case).

## Canonical implications

- Claim 1 keeps `proved/agent`; this audit joins its evidence.
- The recommended owner-check order is recorded above.
