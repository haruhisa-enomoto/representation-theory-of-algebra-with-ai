Date: 2026-09-08T16:28:52+09:00
Agent: /root/fresh_char2_full_audit, with /root/fresh_char2_full_audit/iyama_source_branch; recorded by Codex
Status: independent mathematical and source audit passed; literal isolation was imperfect

# Characteristic-two correctness and source audit

The independent auditor found no mathematical gap in the
[assembled characteristic-two argument](../CHARACTERISTIC-TWO-PROOF.md), including its
[general integral partial-lifting proof](2026-09-08-154537-returning-arrow-rectangles-give-integral-partial-lifts.md).
The reviewed version uses the shorter final interface F_j=a_j t_j with
a_j nonzero. The two subsequent citation clarifications widen the fixed-integral
locator to Sections 2–7 and identify the separate dimension-growth proof of
single-arrow meshes. They change no mathematics.

The following is the auditor's detailed record, received with original report
date 2026-09-08T16:14:20+09:00. Its pass is evidence of agent proof checking,
not owner checking, formal verification, novelty, or comparative proof length.
The auditor received only the proposed argument and necessary proof citations,
but some cited-note reads incidentally displayed earlier review dispositions.
That limitation is disclosed below. The subsequent
[clean mathematical-packet review](2026-09-08-165705-isolated-characteristic-two-proof-and-source-audit.md)
also passed and supplies the owner's stricter isolation requirement.

## Argument coverage

The paths below are relative to
`threads/multiplicative-basis-conceptual-proof/notes/`, except where stated.
The indicated proofs were read as mathematical arguments, without treating
their status labels or another auditor's verdict as premises.

1. **The actual companion and its ray basis.** I checked
   `2026-09-07-151801-projective-ray-comparison-without-zero-detection.md`,
   §§1–6, and `COMPLETE-PROOF.md`, Part E. Endpoint chains follow from
   finitely many ideals and local truncated-polynomial corners. The finite
   layered almost split construction really permits independent choices for
   repeated arrow occurrences. It supplies the contradiction required for
   additivity of categorical degree on a nonzero ray product. Middle-radical
   ambiguity raises degree, so it is correctly distinguished from literal
   zero multiplication. The separate module realization identifies the
   projective corner with the specified A0. Part E applies to this already
   normalized category. Its walk cover, projective evaluation, fibre-sum
   density, directed thin homology calculation, cyclic-cover argument, and
   invariant scalar removal do not assume normalization of the original A.
   The substantive text of the separately cited scalar-removal note §§2–6
   agrees with Part E; I checked that comparison.

2. **Mesh geometry, correction spaces, and binary forms.** I checked
   Part A §§2–5,7 and Part B of `COMPLETE-PROOF.md`, the type-A, type-D,
   and type-E notes dated `131959`, `134233`, and `140953`, the
   `173938` deletion-brick refinement, and the `144241` integration proof
   in its used scope. The finite tree and its Dynkin restriction are
   reconstructed by sectional paths and a positive quadratic-form argument.
   Periodic localization handles literal rows and then contextual relations.
   The characteristic-two D/E trace calculations include lower bounds and
   nonzero functionals, not merely spanning lists. I followed their used
   arm reductions, integral word identities, dimension recurrences, and
   local integration argument. I also checked the `150607` intrinsic
   marking proof and `154130`, §§2–6. The global normal form is finite;
   independent component dilations extend through nonperiodic mate chains;
   the support classification concerns a fixed realized C. Neither
   classification of all abstract models that can occur nor an unproved
   general standard-form theorem is used.

3. **Ordinary Hochschild cohomology and integral characters.** I checked
   `163622`, §§2–4, `183653`, §§2–4,6, and `190740`, §§1–3. The extension
   vanishing includes degree zero, with the stated shift convention. The
   lifting argument applies to ordinary vertex-normalized bar cochains.
   Recovery of the lifted category from its projective corner proves both
   directions of the HH² restriction isomorphism. It is not a claim about
   a ray-preserving subcomplex. The finite cyclic grading argument proves
   compatible integer gradings. Relative mesh-walk homology identifies the
   residual characters with distinct primitive periodic-circle coordinates;
   their independence and primitivity are integral, not reductions modulo
   two or weights inferred solely from scalar dilations.

4. **The fixed integral algebra, Bockstein, and coverage.** I checked
   `2026-09-08-021617-integral-lifts-over-the-fixed-ray-algebra.md`, §§2–7,
   `024021`, §§2–6, and `052404`, §§1–3. The integral construction starts
   from the fixed table Z_2 P and lifts its modules and morphisms. Its
   generic geometric fibre is proved representation-finite using the
   quadratic dimension comparison and the generator-cogenerator argument.
   No change-of-characteristic finite-type assumption occurs. The integral
   mesh calculation proves exponent two; one-dimensional reduction alone
   is not being used for that conclusion. I checked the characteristic-zero
   normalization branch needed for rational exactness and for the ray-ideal
   quotient scalar groups. In coverage, the torsion subgroup is the full
   2-primary subgroup of the presented coefficient group. The identification
   of the kernel of the Bockstein and the two directions identifying the
   indicator image give the stated exact sequence.

5. **Independent whole-output freeness.** I checked `115751`, §§1–6,
   `133610`, §§2–3, and `033956`, §2. The ray-ideal quotient in the
   square-zero argument has precisely the claimed scalar weight group;
   mixed rows have private effective one-sided variables. The integral
   scalar group, not just its torsion-insensitive dual, is proved free by
   the separately realized characteristic-zero quotient and Part E.
   Square truncation preserves the whole-output masks. Its fine characters
   are allowed to split and map to the original primitive character, which
   proves their own primitivity. Thus the proof of G_whole being free
   does not use the general G_chi conclusion.

6. **The local proofs needed for rectangles and cubic transport.** I
   recursively checked the used mathematical portions of the following
   notes: `2026-09-07-195534`, `2026-09-07-202807` §§2–5,7,
   `2026-09-08-044232` §§2–5, `055523` §§1–3, `062049` §§4–5,
   `063855` §§2–6, `070622` §2, `072754` §2 with the independent
   replacement in `090715` §2, `074847` §§2,4, `080150` §§1–3,
   `090715` §§1–5, `094105` §§2–5, `111005` §§2–6, `114006` §§2–9,
   `123852` §§1–5, `125807` §§2–6, and `131835` §§2–5. The necessary
   two-object reductions in `2026-09-07-232918` §§1–2,
   `2026-09-07-225448` §§1–3, and the two-loop quotient family in
   `2026-09-07-224217` §2 were also checked. These retain explicit finite
   diagrams and infinite module families. I checked the factorization
   exclusions in the selected full corners or retraction arguments; these
   are not appeals to an unstated shape catalogue. The stronger star
   argument gives the independent one-sided length bound, avoiding a
   dependency cycle through the later nondeep-return theorem.

7. **The new integral lemma.** I checked every section of
   `integral-partial-lifts.md`, using `133610` §§5–6, `140605` §§2–5,
   `144106` §§2–5,7, and `151514` §§2,4. The primitive reverse is
   permitted to be unshiftable in the returning-arrow argument. Applying
   the conditional contour theorem to the opposite category is
   noncircular. It produces the claimed rectangles and hence path/cycle
   graphs R and H. Unit eliminations leave only weighted incidence rows
   between disjoint returning-cycle sums. Positive degree gives rank one
   in each connected weighted component; the previously proved freeness
   supplies saturation. Mapping into the original lattice and using
   primitivity makes every marked high cycle its positive basis generator.
   This does not assume winding numbers equal one. The cubic equations
   identify repeated basis coordinates. The general transport is a split
   group decomposition, with private nondeep-return variables; the use
   of universal torsion-valued coefficients verifies all proper-input
   equations integrally.

8. **The family and the original algebra.** I checked `041036`,
   §§1–3,5, and `045217`, §§1–3,5. The unique zero stem is killed by
   the endpoint radicals, which suffices for all mixed insertions to
   vanish; annihilation by the entire radical is not assumed. The
   all-ones stem table and the four cocycle cases leave exactly coefficient
   equalities, so the complete associative family has an unrestricted
   polynomial coefficient ring. Coverage supplies an indicator with
   nonzero ordinary class for each residual character. In version 2,
   homogeneous normalization over k[t_i] gives F_j=a_j t_j. Independence
   rules out all other monomials, and HH² restriction makes a_j nonzero.
   Exact equality a_j=1 is unnecessary: at a binary parameter point the
   original displayed multiplication still has coefficients zero or one,
   and the marking is exactly its support. The object-fixing classification
   then gives B≅A. Transport preserves endpoint-unit orbits and primitive
   labels. The endpoint submodule chains imply adaptation to every
   two-sided ideal, including each ordinary radical power. The final
   rectangular block construction retains A's original split matrix sizes
   and has the claimed multiplication and radical powers.

## External source independence

The fresh delegated source branch inspected the actual proofs, not only
the theorem statements, in the supplied Iyama and FGR sources. I checked
its application against the source of realization §§3.2–3.3 and Iyama I
5.2. Its conclusion is limited to the external realization/mesh inputs;
the internal arguments above were checked separately.

- Iyama I, *τ-Categories I: Ladders*, Theorem 5.2 uses the radical-layer
  theorem 4.2 and ladder arguments in §§2–4. Theorem 9.2 and 9.2.1 use
  the actual AR pairing, Proposition 8.4, and Lemma 5.3. These proofs
  produce the graded modulated mesh category without normalizing A.
  Locators: `references/derived/text/iyama-tau-categories-i.txt`,
  lines 445–913, 1017–1059, 1107ff., and 1597–1803.
- Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*,
  arXiv:math/0307392v1, Theorem 3.3(5)⇒(3),(6), uses §§2.1,3.1,3.2.
  The application has an artin additive-generator algebra, nilpotent
  categorical radical, and the original length function with full positive
  projective/injective boundaries. Section 3.2 identifies the realizing
  projectives, giving exactly the stated projective corner.
  Locators: `references/items/arxiv/math0307392v1/source/TAU4new.tex`,
  lines 385–407 and 641–699, together with its preceding §§2–3 proofs.
- The used deeper branches were Iyama III 6.1–6.3 (n-simple conditions,
  Tor–Ext duality, and projective resolutions), Iyama II 2.2 (via Iyama I
  6.2), Iyama I 6.2.1,6.3.1,6.4 (Nakayama pairs and reversed ladders),
  and FGR, *Trivial Extensions of Abelian Categories*, §3, especially
  3.7–3.9 (left/right Gorenstein symmetry through transpose and
  pseudoduality). Source text locators are respectively III line 831ff.,
  II line 539ff., I line 1107ff., and FGR line 4011ff. The source
  branch visually verified the load-bearing statements and formulas in
  the prepared page images.

I found no unresolved source dependency on multiplicative bases,
standardness, or equivalent normalization of the unknown algebra A in
this used chain. Iyama alone gives a modulated mesh presentation. The
separate elementary no-multiple-arrows argument in `COMPLETE-PROOF.md`,
Part A.7, supplies the scalar specialization and distinct middle summands:
a repeated irreducible propagates through AR sequences to unbounded
indecomposable dimensions. I checked that argument separately.

## Precision and limits

I requested that the citation table list §§2–7, rather than only
§§2–5, for the fixed-integral note: §§6–7 prove the positive-class
lifting and rational exactness used by the Bockstein branch. Those
proofs are present and were inspected. The supervisor reports that
this locator correction and an explicit citation for the separate
no-multiple-arrows argument have been applied to the assembly.

The characteristic-two application is the audit target. I did not audit
the separate away-from-two theorem in characteristics three and five
in full; the present proof uses its characteristic-zero branch for the
fixed generic fibre and its quotients. Claims about detecting corners
unneeded for coverage, or about which abstract periodic models occur,
are not certified by this report. No computer algebra or search
certificate was used.

The lead began with only the isolated proof packet and necessary proof
citations. No ledger, claim catalogue, program file, old manuscript, or
prior audit report was opened. A few cited-note reads inadvertently
displayed terminal prose reporting earlier audit dispositions. This was
reported to the supervisor; those dispositions were not used as premises.
The delegated source auditor received only its bounded source task and
was separately fresh. The incidental status-prose exposure is disclosed
rather than represented as perfect literal isolation.

No canonical file or candidate was edited. Besides this scratch report,
the source branch generated eight ignored PNG page images under
`references/derived/pages/iyama-tau-categories-II/`,
`references/derived/pages/iyama-tau-categories-iii/`, and
`references/derived/pages/fossum-griffith-reiten-trivial-extensions-abelian-categories/`.
They are II pages 7–8, III pages 14–15, and FGR pages 50,55–57 in
the source-PDF numbering. The supervisor reports successful completion of
the serialized external-catalog metadata refresh for those images, with
no unresolved titles or extraction failures. No `data/` file was produced.
