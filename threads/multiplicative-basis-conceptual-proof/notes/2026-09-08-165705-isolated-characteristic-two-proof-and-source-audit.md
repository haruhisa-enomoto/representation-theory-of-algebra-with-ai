Date: 2026-09-08T16:57:05+09:00
Agent: /root/isolated_char2_audit, with /root/isolated_char2_audit/iyama_external_branch; recorded by Codex
Status: independent isolated correctness and source-dependency audit passed

# Isolated audit of the characteristic-two normed-basis proof

The fresh isolated auditor found no mathematical gap or circular proof
dependency in the [assembled characteristic-two argument](../CHARACTERISTIC-TWO-PROOF.md).
The checked conclusion is the full normed multiplicative-basis theorem for
finite-dimensional representation-finite algebras over an algebraically closed field
of characteristic two, including designated primitive identities, one representative
of every nonzero ray, adaptation to every ordinary radical power, and the
original nonbasic matrix sizes. Its evidence level is proved/agent.

The following detailed record was returned by the auditor with original
report date 2026-09-08T16:49:11+09:00. The starting material is elementary
finite-dimensional algebra, ordinary Auslander–Reiten theory, homological algebra,
and Morita theory. Products are left to right and modules are right modules.
The review is neither owner checking nor formal verification.

Record by Codex: this clean-packet review was arranged after the
[earlier independent pass](2026-09-08-162852-characteristic-two-correctness-and-source-audit.md)
disclosed incidental exposure to review metadata in cited notes. This reviewer
received only mathematical copies and actual literature sources; it received no
earlier review result. The lead also checked the elementary transpose sequence
recorded below and incorporated it into the assembly's source boundary. The
last audit covered that exact argument. No mathematical issue remains for the
characteristic-two basis goal.

## Scope and independence

My mathematical input was the candidate and its proof copies in `2026-09-08-mathematical-proof-packet-v2/`, together with the authorized external-source branch described below. I read the candidate completely and followed the proof dependencies actually used for the characteristic-two theorem. I did not treat a cited theorem assertion as its proof. Several packet notes contain additional results that the final route does not use; those are distinguished below.

I delegated one bounded source audit, with fresh context, to `/root/isolated_char2_audit/iyama_external_branch`. It inspected the Iyama I/II/III, realization, and Fossum–Griffith–Reiten proof branches and returned source locators and the elementary arguments needed at omitted-proof citations. The local mathematical chain and its interfaces were checked by me. I checked the returned finite-projective transpose argument itself. I have not read the subagent's standalone report or any other audit report.

No computer algebra, mathematical search, or computational certificate was used. File reads, text location, and comparison of duplicate proof text were the only computational aids. This audit does not claim a formal verification, a classification of realizable abstract stable models, or an audit of the separate characteristic-three/five theorem. Its characteristic-zero input was checked because it is used in the integral and scalar-group arguments.

## Why the assembled implication is complete

The companion is constructed from the actual category of indecomposable modules of the given algebra. Its realization and projective-ray comparison precede scalar removal. The scalar-removal argument is applied to an already normalized module category. It is not applied to the original unknown characteristic-two algebra in order to obtain that normalization.

The mesh calculation concerns the fixed, realized associated category. It gives ordinary positive Hochschild cohomology and independent primitive integral characters, not merely a restricted complex of ray-preserving cochains. Finite positive deformation lifting identifies projective restriction with the ordinary Hochschild classes. The classification by support fixes the objects and hence retains the original projective labels.

The integral comparison is over the fixed ray table. The characteristic-zero fibre is independently realized and proved representation-finite; representation-finiteness is not inferred from reduction or from a change-of-characteristic heuristic. The obstruction module is proved to have exponent exactly two in each residual weight. The Bockstein and coverage argument uses this integral result, including the image of the full 2-primary torsion subgroup of the coefficient group.

The freeness input is independent of the desired general freeness conclusion. Scalar weight groups of actual ray-ideal quotients are free by the projective walk-cover argument and the independently realized characteristic-zero fibre. Private mixed-contour elimination gives square-zero freeness. Square truncation then gives whole-output freeness. This supplies freeness of the group on ordinary two-sided arrows before the returning-arrow argument starts.

The returning-arrow relations reduce to weighted incidence rows between disjoint cycle sums. Positive categorical degree makes each connected quotient have rational rank one; the already proved integral freeness makes it a copy of the integers. Primitivity of the image of each relevant cycle in the original weight lattice forces its positive coefficient in that copy to be one. Thus the required cycle differences identify basis coordinates. This does not assume that winding numbers are one, nor that differences of arbitrary primitive vectors generate a saturated subgroup.

The cubic coefficient presentation accounts for proper products as well as whole products. The general group is obtained from the sum of the fine-character cubic groups by the proved split return-coefficient quotient. Splitting of characters under truncation is explicitly allowed. The private unit pivots establish the split free kernel, so freeness transports to the original group without a saturation assumption.

Coverage supplies an indicator with nonzero ordinary Hochschild class in each residual weight. The indicators form an associative polynomial family: linear associativity identifies coefficients inside each class, and all mixed quadratic insertions vanish by the endpoint-socle and first-insertion lemmas. Choosing one indicator per residual weight therefore leaves independent parameters.

The marking polynomials are constructed over the polynomial ring using fixed homogeneous linear splittings; no parameter polynomial is inverted. Independence of the integral characters makes the only monomial of the required marking weight the corresponding parameter itself. The nonzero Hochschild class makes its coefficient nonzero. Consequently each marking polynomial is `F_j=a_j t_j`, with `a_j` a nonzero field element. Binary parameter values cover every marking while preserving the coefficient-one multiplication rule; no assertion that `a_j=1` is needed.

Finally the object-fixing classification gives an isomorphism with the original algebra on its original projective corner. This transports rays and primitive identities. The endpoint subbimodule-chain argument makes every ray transversal adapted to all two-sided ideals, hence to the ordinary radical powers independently of the categorical projective filtration. The rectangular matrix-unit construction then preserves multiplication, primitive-endpoint rays, and radical powers with the original split multiplicities.

## Local proof coverage

In the tables, a coordinate such as `09-07 151801` denotes the uniquely named packet file beginning `2026-09-07-151801-`. The reader inspected mathematical-only copies. Their numbered mathematical sections and source filenames agree with the corresponding notes in this thread; the two restored sections are identified below.

| Proof coordinate | Checked argument and exact used scope |
| --- | --- |
| `candidate-proof.md`, §§1–8 | Full assembled implication, source boundary, original-algebra passage, rays, radical powers, and original nonbasic sizes. |
| `09-07 151801`, §§1–6 | Finite ideal and corner arguments; endpoint uniseriality; homogeneous ray comparison; representative-independent ray statement for stable irreducible paths; finite layered lifting of a zero mesh path; grade additivity of nonzero ray products; actual companion realization and projective evaluation. |
| `COMPLETE-PROOF.md`, Part A §§1–7 | Sectional-path tree, dimension inequality and Dynkin reduction, deck action, elementary action list, the characteristic-zero vanishing route, and the square-free AR-species argument. The associated-grading/realization applications were matched to the external audit. |
| `09-07 111310`, §6 | Restored vanishing section checked, including the corrected E6 word multiplication. The used proof is also present in `COMPLETE-PROOF.md`, Part A §6. |
| `09-07 095230`, §§1–4; `COMPLETE-PROOF.md`, Part C §§2–8 | Literal defect incidence, periodic localization on actual quotient path spaces, contextual relations, finite corrections, scalar gauges without division by a period, twisted trace reduction, A/D reductions, E6 words, odd folds, and the D4 return. |
| `09-07 113234`, §§1–5; corresponding Part D arguments | Integral exceptional identities, cyclic-word reduction, the quadratic-presentation lower bound, and E7 integer recurrence. The required characteristic-zero and integral-exponent consequences were checked; the separate characteristic-three/five theorem is outside the verdict. |
| `COMPLETE-PROOF.md`, Part E §§1–6; `09-07 120830` | Complete characteristic-free conditional scalar-removal proof: augmented mesh walk complex, free deck group, actual lifted module category, directed thin cover, integral homology, cyclic-grading contradiction, free resolution, and invariant scalar descent. The mathematical text of the separate scalar-removal note was compared with Part E. |
| `09-07 131959` | Type A characteristic-two path bases, folded cases, deletion restrictions, and absence of positive residual correction classes. |
| `09-07 134233` | Exact type D correction cokernel, trace and coinvariant identifications in both directions, integral path elimination, surviving trace functionals, period/parity cases, triality, and deletion bounds. |
| `09-07 140953` | Complete characteristic-two exceptional calculation: finite spanning lists with dimension lower bounds, ordinary and twisted traces, period cases, and the necessary deletion bounds. These are explicit mathematical calculations, not imported tables. |
| `09-07 173938`, used §3 | The deletion-brick refinement needed to exclude the residual E7/E8 period-three cases. Its unrelated leaf-presentation sufficiency statement is not an input to the final theorem. |
| `09-07 144241` | Integration proof: finite quotient bound, hereditary/tensor realization of the preprojective algebra, socle and homogeneous Frobenius argument, minimal relation and third-syzygy degrees, and positive obstruction vanishing. |
| `09-07 150607`, §§1–6; `09-07 154130`, §§2–6 | Intrinsic residual support, finite normal forms, independent component dilations, dimension-matrix flatness, realization of all supports on the given category, and split prime-field models. No abstract realizability classification is required. |
| `09-07 163622`, §§2–4 | Positive Ext vanishing, finite module and morphism lifts, projective/injective lifts, filtration comparison, and the generator-cogenerator argument ensuring that all modules occur. |
| `09-07 183653`, §§2–4,6 | Integral compatible weight lifting and uniqueness, projective-relative weights, descent of correction characters, and polynomial module/morphism/mesh normalization with fixed linear splittings. |
| `09-07 190740`, §§1–3; intrinsic span argument in §4 | Ordinary Hochschild restriction, relative integral homology description of the weight lattice, primitive independent periodic characters, and the actual span-product interpretation. |
| `09-08 021617`, §§2–7 | Fixed integral ray algebra, 2-adic module and morphism lifts, actual integral projectives/injectives, quadratic-presentation dimension argument, characteristic-zero realization, and homogeneous integral cocycle comparison. |
| `09-08 024021`, §§2–6 | Integral positive restriction, unit-mesh localization, residual modules of exponent two, reduction comparison, and surjectivity of the Bockstein. |
| `09-08 052404`, §§1–3 | Exact torsion/active-zero-pair coverage sequence in ordinary Hochschild cohomology; the integral derivation and `dD=2μ` identifications. |
| `09-08 033956`, §2 | Scalar weight freeness for arbitrary ray-ideal quotients, using the same ray table in the independently realized characteristic-zero fibre. Its later relative-normalization and quotient-rigidity results are not needed. |

The finite-type local exclusions are substantial proof inputs. I checked their stated full-corner or quotient constructions, path/factorization exclusions, and explicit infinite families; I did not accept a named crown, star, or tree shape without its comparison to the actual category.

| Proof coordinate | Checked local argument and used scope |
| --- | --- |
| `09-07 195534`, §§1–5 | Finite graded-cover transfer, thin projective quotient, unequal endpoint-action exponent, the seven-point configuration, and its explicit brick family. The resulting weaker action lands in the endpoint socle. |
| `09-07 202807`, §§1–9, especially §§3–5,7 | Primitive-return and reverse-length arguments, return-partner chains, full cyclic Nakayama corners, and the unique whole primitive cyclic path used later. |
| `09-08 041036` | One-dimensional zero-product spans and mixed-insertion vanishing. The proof uses endpoint socles, not an unsupported assertion of global radical annihilation. |
| `09-08 044232` | Both explicit local diagram families, labelled-corner transfer, all factorization cases, the bound on opposite controls, and whole first middle insertions. |
| `09-07 224217`, §2 | The radical-square-zero two-loop/two-cross family needed for the local finite-type exclusion. Its Hochschild detector is not used. |
| `09-07 232918`, static §§1–2 and the §4 interface | Two-object corner generation and the reduction used by the later static nondeep-return proof. The characteristic-two endpoint normalization at the start of that note is not an input to this static argument. |
| `09-07 225448`, §§2–3 | The static return argument: cyclic cross spaces, exclusion of a higher power of the other local generator, the six-object corner, and the order-two conclusion. Its later local Hochschild detector is not used. |
| `09-07 231728`, §§1–2 | Supplied higher-insertion extension without primitivity: least insertion, cyclicity at the second endpoint, two-loop quotient exclusion, six-object full corner, and the deductions `a=2`, cross lengths two, and first insertion. |
| `09-08 055523`, §§1–3 | Sharpened star exclusion and the static nondeep-return reduction to the preceding two-object result. Later detector conclusions are not needed. |
| `09-08 062049`, especially §4 | Simple ordinary paths and whole proper segments for whole rays; this argument is explicitly independent of square-zero local generators and is used at that larger scope. |
| `09-08 063855` | Width two, divisor/interlacing components, exactly two internally disjoint ordinary branches for an essential whole contour, and source/target uniqueness. |
| `09-08 070622`, §2 | Exact nonzero-product masks for left, right, and two-sided endpoint actions. The separately cited one-sided integral-lifting theorem is unnecessary for these masks. |
| `09-08 074847`, §§2,4; `09-08 080150` | External Hom chains, preservation of depth, and exclusion of external two-sided Homs at a nondeep-return base. |
| `09-08 090715` | Whole cyclic-corner restrictions at a nondeep return. Its §2 proof supplies the independent one-sided bound, avoiding use of a later nondeep-return conclusion in the older argument. |
| `09-08 072754`, §2 configuration | The six-projective configuration and explicit family used by the preceding bound, with the independent reverse-comparison argument from `090715`. The rest of its conditional lifting theorem is not required. |
| `09-08 094105`, §§3,5 | One-sided essential-contour alternatives and the absence of a primitive return for a whole essential two-sided common ray. |
| `09-08 111005`; `09-08 114006`; `09-08 115751`, §§1–3 | Essential-contour endpoint and terminal types, required returns, the six/eight/nine-lift trees and crown/star exclusions, explicit flag families and reflections, and completion of the all-two-sided and mixed alternatives. Unshiftable reverse rays are permitted where needed. |
| `09-08 115751`, §§4–6 | Private one-sided-variable elimination and identification of the remaining scalar group with that of an actual ray-ideal quotient. This proves square-zero integral lifting independently of general coefficient-group freeness. |
| `09-08 123852`; `09-08 125807` | Proper whole products, cyclic-return corners, endpoint depth restrictions, outside-loop exclusions, six-object families, and the classification of proper-input products needed by cubic truncation. |
| `09-08 131835` | Complementary paths and the full six-object tree for every insertion exponent, including the first; an endpoint must support a nondeep return. |
| `09-08 133610`, §§2–5 | Exact loop-ideal truncation, survival of whole rays and their masks, primitive fine-character decomposition, independent whole-output freeness, and transport of the remaining local-return equations. |
| `09-08 140605` | Cubic truncation and the full coefficient-group presentation, including arbitrary coefficient groups, proper inputs, and all lost equations. |
| `09-08 144106`, §§2–5,7 | General ordinary-path occurrence presentation, private first/last return coefficients, split free kernel, and exact cubic presentation. It does not require all ordinary paths of proper rays to be simple. |
| `09-08 151514`, §§2,4 | Unique primitive cyclic paths and elimination to the scalar group on ordinary two-sided arrows with the extra cycle differences. Its alternative quotient description and the extra intermediate-vertex assertion in §3 are not needed. |
| `09-08 154537`, §§2–7 | Independent freeness input, returning-arrow graph, rectangle relations, relation-graph elimination, weighted incidence and integral primitivity, cubic freeness, and general split transport. |
| `09-08 045217`, §§1–3,5 | Associative stem product, all-ones cocycle, exact coefficient-identification equations, integral indicator basis, polynomial family, and normed binary fibres. Its additional detector in §4 is unnecessary. |

The finite layered and path-rotation proofs cited as earlier provenance were checked through the complete reconstructed arguments in `151801`, `095230`, and `COMPLETE-PROOF.md`. I did not count their earlier duplicate notes as additional independent evidence. Likewise, the later global endpoint-normalization, cyclic-action, and independent-middle-family branches are not substituted for the affine indicator construction used here. This is coverage of the theorem's used chain, not a verdict on every theorem appearing anywhere in the packet.

## External proof-dependency inspection

The following is the precise coverage returned by the fresh external-source auditor. Its mathematical conclusion was that the required branches use projective presentations, radicals, ladders, duality, and homological realization, with no dependence on a multiplicative basis, standardness, a ray-category covering classification, or an equivalent normalization of the unknown algebra.

| Source | Inspected proof branches |
| --- | --- |
| Iyama, *τ-Categories I: Ladders*, `references/derived/text/iyama-tau-categories-i.txt` | Definitions and strictness 225–426; ladder proofs 442–777; projective resolutions 783–848; radical-layer theorem 849–914; completion 971–1016; Theorem 5.2 and Lemma 5.3 proofs 1017–1105; invertible ladders 1107–1187; Proposition 6.2 through Theorem 6.4 and their lemmas 1188–1360; tensor category/species and Proposition 8.4 proof 1498–1721; actual AR species, Theorem 9.2, pairing 9.2.1, and proof 1722–1804. |
| Iyama, *τ-Categories II: Nakayama Pairs and Rejective Subcategories*, `references/derived/text/iyama-tau-categories-II.txt` | Transpose preliminaries 195–307; finite-length category/module identification 395–425 and proof at 441; Nakayama pairs 500–538; Proposition 2.2 and simple-socle proof 539–582. |
| Iyama, *τ-Categories III: Auslander Orders and Auslander–Reiten Quivers*, `references/derived/text/iyama-tau-categories-iii.txt` | n-simple condition and strictness 35–51; Tor–Ext identity and `(l,n)` equivalence 831–872; Ext-duality and closure proofs 873–998; Proposition 6.3 and the relation to the `(n,n)` condition 999–1054. |
| Iyama, *The relationship between homological properties and representation theoretic realization of artin algebras*, versioned `references/items/arxiv/math0307392v1/source/TAU4new.tex` | Grade/strong grade and conditions 338–349; τ and additive-function definitions 382–410; Nakayama-pair interface 421–445; Theorem 2.1 454–467; Hom-realization proof 474–505; extension-closure proof 508–541; proof of 2.1 546–557; Theorem 3.1 and proof 575–635; Proposition 3.2 and proofs 641–675; Theorem 3.3 677–699, with the used implication at 695–699. |
| Fossum–Griffith–Reiten, *Trivial Extensions of Abelian Categories*, `references/derived/text/fossum-griffith-reiten-trivial-extensions-abelian-categories.txt` | Pseudoduality/transpose 4012–4401; Proposition 3.3 and its omitted-proof citations 4402–4423; injective Tor–Ext and projective derived-functor proofs 4424–4479; strong grade/Corollary 3.6 4489–4558; Theorem 3.7 4560–4613; injective-flat-dimension equivalence 4614–4747; symmetry proof 5035–5213, with the needed `k=1` branch at 5035–5134. Proposition 3.8/Lemma 3.9 at 4755–5034 were also inspected but are not needed for this specialization. |

The realization route is Theorem 3.3 through Theorems 3.1 and Proposition 3.2, then the named ladder, Nakayama-pair, Auslander-condition, and FGR symmetry arguments, together with the Hom-realization proof in §2. Rump/order-realization and rejection branches are not used. The supplied category has a finite additive generator and nilpotent radical. Its additive function is inherited from the lengths of the actual modules, and its entire original injective boundary is the positive left-defect set. Thus the source hypotheses match the proposed application.

The source auditor checked images for the load-bearing statements and selected proofs: Iyama I PDF pages 13 and 22; Iyama II pages 7 and 8; Iyama III pages 14 and 15; and FGR PDF pages 50 and 56, printed pages 40 and 46. The remaining listed passages were inspected in the prepared text derivatives; the realization source was read in versioned v1 TeX. This is not a claim of image-checking every proof page.

The sources prove associated grading, mesh presentation, and module-category realization. They do not provide the scalar single-arrow specialization, ray comparison, or normed basis asserted in the candidate; those are separate local proofs checked above. This separation is necessary for the noncircular use of Iyama's results.

One source endpoint requires a precise qualification. FGR Proposition 3.3 cites proofs elsewhere rather than supplying them. The older Auslander/Fossum originals cited at that point were not read. The exact finite-projective specialization used here is elementary and was reconstructed in the audit as follows. For a finite projective presentation `P1 -> P0 -> M -> 0`, put `T=Tr M`, let `*=Hom(-,R)`, and let `K` be the image of `P0* -> P1*`. Dualize the two sequences

```text
0 -> M* -> P0* -> K -> 0,
0 -> K -> P1* -> T -> 0.
```

The resulting exact sequences, projective biduality, and naturality give

```text
0 -> Ext¹(T,R) -> M -> M** -> Ext²(T,R) -> 0.
```

Compatible presentations applied to `M=Tr B` give precisely the evaluation sequence used in FGR's `k=1` proof. No representation-theoretic structure theorem enters this reconstruction. I checked this argument directly after the source auditor returned it.

Two other endpoint citations were reduced to the declared elementary baseline. The Tor–Ext identity follows termwise from `Hom(P*,I)=I⊗P` for finite projectives and injectivity of `I`. Detection of a nonzero last term of a minimal projective resolution follows by tensoring with the semisimple quotient, whose radical-annihilation kills the differentials, and then decomposing it into simples. The general-ring theorem cited for that purpose in Iyama III is therefore unnecessary in the finite-dimensional specialization.

## Packet incidents and remaining limits

The initial permitted copy of `09-07 231728` lacked the mathematical sections needed for the higher-insertion extension. I reported the missing proof rather than using the linked assertion. The mathematical §§1–2 were then supplied at the same permitted path, and I checked them. The restored `09-07 111310` §6 was also inspected; its used content was already available in Part A §6 of the complete proof. Neither missing-copy issue remains a mathematical gap in the supplied argument.

There was no exposure to mathematical input outside the permitted packet and authorized external sources. The initial incomplete `231728` copy did contain a paragraph headed “A rejected shortcut in the next localization step.” I read that paragraph while looking for the cited proof and promptly reported the exposure. It described an unsupported restriction shortcut rather than supplying the required static argument. The final audit uses the subsequently supplied direct higher-insertion proof, not that paragraph or any inferred prior verdict. Some permitted mathematical notes also retain statements delimiting their own earlier scope; I did not use those as evidence about the final theorem.

I did not read original repository proof notes, ledgers, claims, programs, manuscripts, other scratch material, or prior audit reports. Nonmathematical source/report handling instructions were read as authorized. I made no candidate, packet, canonical, or source edits and produced no mathematical data files. This standalone report is the only file I wrote.

No mathematical issue remains unresolved within the stated used chain. The honest boundary of the verdict is an independent agent proof audit, with the external branch explicitly delegated and its elementary omitted-proof endpoints reconstructed, rather than a claim that every ancillary theorem or every historical source citation has been checked.


## Canonical implications

The full characteristic-two normed-basis construction and its used source
chain pass the required fresh isolated audit. Together with the assembled
proof and lead completion checks, this supplies the completion evidence for
the active basis goal. It does not establish a shorter total proof, eliminate
all local diagram arguments, or classify the realizable abstract periodic models.
