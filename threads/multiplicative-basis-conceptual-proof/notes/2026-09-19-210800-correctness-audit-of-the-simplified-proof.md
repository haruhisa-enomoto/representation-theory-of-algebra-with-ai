Date: 2026-09-19T21:08:00+09:00
Agent: Codex (GPT-6), direct audit in the existing writer session
Status: no invalidating error found in the audited assembly and replacement arguments; mathematical claims remain proved/agent

# Correctness audit of the simplified multiplicative-basis proof

## Verdict and scope

I read all eleven sections of SIMPLIFIED-PROOF.md and audited the new
connecting arguments against their supporting records. I found no false
assertion or unresolved gap invalidating the assembled all-characteristic
argument. In particular, the centralizer/crown proof supplies the full
nonzero-product lifting statement; the weaker cycle criterion is not being
substituted for an unproved universal assertion. The selected-module and
modulo-four deletions are legitimate.

This was a mathematical correctness audit, not an exposition review. It was
performed directly, without subagents, in the existing writer session. It is
not an isolated review, owner verification, or formal verification. No live
manuscript or mathematical proof text was revised.

The frozen assembly is the September 19, 20:36:57 version, last changed by
commit `277e0d260`; repository HEAD at the start was `6aa40d575`.
Its SHA-256 before the audit-status annotation is
`ac494e7b6b680e2f3406e0304847734b0a49f3d45f813b2a5e451c88b74e1e5c`.
Line references below use that version, preserved in Git and in session scratch.

All arguments newly used to replace prior proofs were checked directly.
Retained results were checked at their mathematical interfaces, with targeted
reading of the actual proofs, including the surviving one-sided local
exclusions and the cubic quotient. This is not a new recursive audit of every
historical research note, every stronger unused theorem, or every symbolic
A/D trace calculation. The finite exceptional certificate was inspected and
replayed completely in its specified scope. Prior audits have not been
silently extended to the new route.

## Coverage

| Assembly | Check and conclusion |
|---|---|
| §§1–2, lines 22–185 | Basic/nonbasic scope, opposite projective convention, categorical rather than algebra-radical filtration, endpoint chains, and occurrencewise mesh lifting agree with the retained source. The Iyama assumptions and conclusions match the checked source statements. |
| §3, lines 186–341 | Compatible grading, integral potentials, direct vanishing of upstairs H₁, deck descent, and freeness of the scalar coefficient group fit together without the second cyclic cover. The first universal walk cover and thin-category homology remain inputs. |
| §4, lines 342–446 | Shift signs in nonnegative Ext vanishing, selected module and map lifting, first-order flatness and the Hochschild/mesh comparison were checked. Completeness of the deformed module category is not needed. |
| §§5–6, lines 447–587 | Degree-by-degree normalization, same-support rescaling, integer characters and their independence supply the required parameter coordinates. The mesh annihilator uses only the retained periods. |
| §7, lines 588–782 | Homogeneous transfer and the dimension criterion are valid. The local statement has the exact scope needed later. The endpoint-return and cubic-quotient route retains its necessary local hypotheses. |
| §8, lines 783–1036 | Centralizer quotient, whole one-sided coefficients, crown comparison, return rows, and both maps identifying the coefficient presentation were checked. Every product-mask case is covered. |
| §9, lines 1037–1195 | Prime-field evaluation, free module/Hom lifts over Z/4, quadratic presentation, injective comparison, coefficient compatibility, Bockstein surjectivity and zero-product support were checked. |
| §10, lines 1196–1336 | Indicator equations, vanishing of nested insertions, polynomial coordinates, projective-corner recovery, ray-basis preservation and matrix enlargement were checked. |
| §11, lines 1337–1595 | Retained-input boundaries, dimension vectors, exceptional table, period filtering and dependency directions were checked. The certificate replay verifies its complete finite presentations, not a bounded sample of periods. |

## The main new proof checks

### 1. Gradings and homogeneous transfer

Projection from the full labelled corner to its indicated homogeneous parts
is a bimodule retraction: multiplying by a retained morphism preserves the
weight difference from the selected component. The induced-module splitting
therefore proves finite representation type, including repeated object labels.
No assumption that all modules are gradable is being smuggled into this step.

In the compatible-grading lemma, the homogeneous inverse-composite argument
uses End in categorical degree zero equal to k. The prime is chosen larger
than both the finite orbit size and the maximum possible simple-cycle weight,
and different from the characteristic. Hence the eigenspace grading lifts to
integer potentials. The uniqueness argument uses invertible Laurent
polynomials, not a separability assertion in characteristic two.

For the scalar descent, all indecomposables upstairs are bricks and have
finite twist orbits on their fixed support. Weights on irreducibles extend
over mesh triangles. Simple connectedness then supplies object potentials.
The sign change at the opposite projective category is correct. Freeness of
upstairs H₁ is used before concluding it vanishes; vanishing of Hom(H₁,Z)
alone would not have sufficed without that fact.

### 2. Centralizer and crowns

In §8.1, distinct one-sided rays have distinct successor outputs, so they
cannot cancel in the commutator with q, even in characteristic two. The
retained basis of the quotient is precisely the supporting identities and
B rays. The product masks prove the required bimodule projection; it is not
incorrectly asserted to be an algebra retraction from the entire algebra.
Centrality of q identifies its multiplication with its own ray table. The
preceding scalar theorem therefore proves W free without invoking G free.

The decisive crown comparison in §8.3 is valid in a finite homogeneous
projective support containing the four specified points. The lower points
q_x and the ordinary L arrow a are incomparable: one comparison factors a,
and the other would give a its missing endpoint action. An upper comparison
cancels q_x and compares f and t. Reverse comparisons either factor a or
contradict the positive categorical degree. Thus incomparable f,t really
would give the full four-point crown.

For whole-output rows, comparability plus the rigidity of the last ordinary
R arrow forces equality of their output rays, not just equality modulo two.
For return rows, the first-B possibility reduces to the excluded depth-one
whole LR product. The successor required for that exclusion survives because
u(q_v²g)=q_x³ is nonzero. Return variables cannot also occur in a whole-output
row. Return rows sharing a variable have the same base and hence the same
label 2[q_x].

The resulting graph has a constant label on each connected component.
Subtracting that label from the L variables and negating the R variables
reduces its rows to ordinary variable identifications over Z. This proves
W injects with free cokernel; it does not assume saturation of an unspecified
cycle subgroup.

I also checked the passage back to every nonzero-product row. Local-input
rows imply the three relative identities for the Leibniz defect by d²=0.
Whole BL/RB products use a primitive reverse; whole LR proper products use
an endpoint-return transport. Proper inputs reduce by local powers and depth
preservation. BB products already belong to W. This exhausts the masks.
The constructed maps between the two presentations fix every generator.
Zero-product equations are excluded throughout, as required.

### 3. The retained local proof is not circular

The one-sided-contour proof precedes the mixed-terminal and all-B contour
classification and does not use them. Its two-branch reduction, six-object
and eight-object factorization checks remain. The uniform dimension vectors
replace only the infinity witnesses, not these factorization checks.

The proper-product argument still needs the one-sided length bound, the
two-object return calculation, the external-B exclusion at a return base,
and Steps 1–3 of the complementary-path argument. It does not need the
stronger bound on every external Hom in the entire cyclic corner.

The cubic ideal deletes exactly the controlled endpoint depths at least
three, by the opposite-controls lemma. For a proposed depth-one product,
the whole factors, their needed successors and the primitive complement
survive. The quotient's fine characters may split; the surviving two-sided
actions identify the two relevant endpoint characters, whose image is the
original primitive character. Applying the endpoint-return assertion to that
character would force length four in a quotient where its supporting local
lengths are at most three. This is the required contradiction. No coefficient
truncation or previously proved freeness of G is needed.

### 4. The modulo-four argument

Over F₂ the selected modules are obtained by evaluation. Faithful field
extension verifies their full Hom spaces and nonnegative Ext vanishing.
There is no need to classify all modules over F₂.

The module bar resolution over Z/4 computes the required Ext because the
selected modules are free over the coefficient ring. The two reductions of
a cocycle prove vanishing; an even matrix is divided only through the
identification F₂≅2(Z/4). The Hom basis argument proves freeness, rather
than merely a correct mod-two dimension.

For the quadratic presentation and the first-order comparison, the free
target splits the module surjection. Its kernel has zero reduction and is
zero by the square-zero ideal. This avoids the invalid general inference
that any map which is an isomorphism modulo two is itself an isomorphism.

The injective comparison with mesh corrections is sufficient. Compatibility
with coefficient inclusion is checked using twice the lifted linear
corrections. Since the retained mesh cokernels are killed by two, the map
on HH² induced by coefficient inclusion is zero. The connecting map is
therefore surjective. Freeness of G gives the partial Leibniz lift; it is
not asserted to give a full derivation lift. Its zero-product defect is
exactly what supplies the desired cocycle.

The excluded reflected E₆ trace of order four is not used in the
annihilator statement. The coefficient lift needs only the periods surviving
the characteristic-two deletion test, not representation-finiteness over a
characteristic-zero fraction field.

### 5. Recovery from selected modules and preservation of the basis

The full Hom category on the selected lifts has associated grading C. Its
positive filtration is nilpotent and its degree-zero quotient is the product
of the vertex fields, so it is its categorical radical filtration. Degree-one
generation supplies the converse inclusion of filtration and radical powers.
Thus mesh normalization applies without a completeness theorem.

A basis of ray weights can be lifted additively to mesh weights, giving a
simultaneous grading of the mesh presentation and its evaluated modules.
This avoids assuming arbitrary independently chosen module gradings commute.
All subsequent linear corrections can be chosen in these weight spaces.
The independence of the residual characters then makes every polynomial
coordinate a nonzero scalar times the corresponding parameter. Restriction
of the object-preserving same-support isomorphism to the actual labelled
projectives recovers the algebra.

Active zero pairs have whole nonlocal inputs. Therefore no product with a
local input changes. The local rings and their endpoint actions, including
their unit orbits, remain unchanged. Each component of a two-sided ideal is
a subbimodule of the same endpoint chain, hence a tail of that chain.
This proves adaptation to all radical powers without separately proving
representation-finiteness of each binary fibre. The matrix enlargement
preserves the original nonbasic multiplicities and radical powers.

## Sources and exact certificate replay

The external realization interfaces were checked against the local published
derivative of Iyama, *τ-Categories I*, Theorem 5.2 and Theorem 9.2 with 9.2.1,
and the versioned source `math0307392v1/source/TAU4new.tex`, Theorem 3.3,
conditions (5), (3), (6). This rechecks the imported statements, not every
proof dependency in Iyama's papers. No new literature claim is made.

I inspected the integer certificate verifier, including both ideal inclusions,
unit eliminations, all intersecting word occurrences, normal-word closure,
ordinary and reflected trace presentations, and graph recurrences. I ran:

```text
uv run python -S experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py verify data/multiplicative-basis-conceptual-proof/exceptional-trace-certificate/certificate.json --self-test
```

The replay succeeded and rejected all five damaged certificates. It confirms
integral ranks 12, 24, 60, top word degrees 5, 8, 14, the complete trace
tables printed in §11.3, and the D₄/E₇ return recurrences through degrees
4/16. The certificate hash is
`9f3fd27f82fda84523f396856384e5a7e014705eb7550dae06a1560e3ffbcb6d`.
This is a replay and inspection of the existing verifier, not a second
independent implementation. It imports no QPA on the verification path.
No new `data/` files were produced or changed.

## Canonical implications

The assembly and the September 19 replacement arguments now have this direct
correctness audit at the scope stated above. No mathematical claim is upgraded
to proved/owner-checked. The remaining proposal to remove the one-sided local
restrictions using only the weaker scalar-cycle criterion is still open; the
current assembly instead uses the proved crown argument. No live manuscript
integration or exposition verdict is implied.
