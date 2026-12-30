# Consequences of the audited OpenAI counterexamples

Date: 2026-10-07T08:56:15+09:00
Agent: /root

This note uses the [three-paper audit](2026-10-07-085615-three-paper-proof-audit.md), with k=F₂(q,H₁,H₂).
All modules are finite left modules. Counterexamples in right-module
threads are obtained by passing to the opposite algebra explicitly.
The three source results have `proved/literature` evidence with an independent
agent audit. New consequences below are `proved/agent` where they go beyond
the source or use previously agent-proved transfer results. No owner checking
is claimed. Conjectures contradicted by these statements have status `refuted`.

## The symmetric pair and its endomorphism algebra

Let A be the finite symmetric k-algebra and M its nonprojective
self-orthogonal module from the Tachikawa paper. Put G=A⊕M and
Γ=End_A(G)^op. The source proves domdim Γ=infinity and id_Γ Γ=infinity.
Here is an independent verification of the all-degree dominant-dimension
step, avoiding reliance on the numerical version of Müller's formula.

Take an injective coresolution of G over A. Its terms belong to add(A).
All positive Ext_A(G,G) vanish, so applying H=Hom_A(G,-) gives an exact
coresolution of H(G)=Γ. Each term is projective over Γ because add(A) is
contained in add(G). It is also injective: symmetry identifies
Hom_A(G,A) with DG, and G=Hom_A(A,G) is a projective right Γ-module
because A is a summand of G. Thus every term is projective-injective;
passing to the minimal coresolution preserves this property.

If Γ were self-injective, H(M) would be injective. Applying H to an
embedding M into a finite injective A-module J would give a split
monomorphism. H is fully faithful on add(G), so the original embedding
would split and M would be projective. This is a contradiction. A finite
projective-injective coresolution of Γ would split backwards, so its
injective dimension is infinite.

Applying the same argument over A^op to DG identifies the opposite
endomorphism algebra and proves id_(Γ^op) Γ=infinity as well. Thus this
witness satisfies ordinary Gorenstein symmetry with both dimensions infinite.

There is a nonprojective indecomposable injective Γ-module J₀. Otherwise
all injectives would be projective, forcing self-injectivity by counting
indecomposable types. Its simple socle S does not occur in the socle of
any term I^j of the regular minimal injective resolution. Hence
Hom_Γ(S,I^j)=0 for every j and

```text
Ext_Γ^j(S,Γ)=0 for every j≥0, with S≠0.
```

This directly refutes NC, GNC and SNC. Since pd I^j=0≤j for every j,
it also refutes Auslander–Gorenstein and the weaker assertion that finite
projective dimension of all I^j forces Iwanaga–Gorensteinness.

Let W be the basic sum of the projective-injective Γ-modules. It is
self-orthogonal, pd W=0, and the regular injective coresolution is an
add(W)-coresolution remaining exact under Hom(-,W), because W is injective.
Thus W is Wakamatsu tilting. It has fewer summand types than Γ and is
not tilting: a finite such coresolution would again split backwards.
This proves WTC and Proj=Inj false, even with pd W=0.

Writing C₀=Γ and C_(n+1)=coker(C_n->I^n), the first cokernel is
nonprojective of projective dimension one. Dimension shifting then gives
pd C_n=n for every n≥1. This is a second finitistic-dimension
counterexample, over k and every extension of k. It does not replace the
separate complex counterexample, which has different field scope.

Every assertion in this section survives extension K/k by finite Ext base
change and faithful preservation of a nonsplit projective presentation of M.
For a connected witness, choose a nonselfinjective block of Γ. It still has
infinite dominant dimension. Thus Yamagata's bound, as defined in the
repository on nonselfinjective algebras, fails at its fixed finite number
of simples. This is not a claim about a variant excluding infinite
dominant dimensions from the outset.

## Counting and relative-category consequences

The basic form of G=A⊕M contains all n(A) projective types and at least
one additional type, and is self-orthogonal. It refutes Boundedness
without any finite-projective-dimension hypothesis. A nonprojective
module over a self-injective algebra has infinite projective dimension,
so this does not refute the finite-pd Boundedness statement FDA23-049.

Both A and G are Wakamatsu tilting: for G use the split regular
coresolution with A in degree zero, followed by zeros. Consequently A
is not maximal self-orthogonal (G is a proper enlargement), and a
Wakamatsu tilting module over a symmetric, hence Iwanaga–Gorenstein,
algebra need not have finite projective dimension. This settles
ENO-001, ENO-002 in its module formulation, ENO-003 and ENO-007 negatively.

The exact-category version of Proj=Inj also has a direct witness.
Let E=G^perp, the modules X with Ext_A^{>0}(G,X)=0. It is extension-
and summand-closed. A surjective right add(G)-approximation of X exists
because G contains A. Its kernel is in E, by the approximation property
in degree one and dimension shifting in higher degrees. Thus G is an
Ext-progenerator and the Ext-projectives are add(G).

Every X in E embeds into an object of add(A); the cokernel is in E,
since A is injective and Ext_A^{>0}(G,X)=0. Thus A is an Ext-injective
cogenerator, and the Ext-injectives are exactly add(A) (their embeddings
split). Their summand counts differ. This directly refutes ENO-005 as
well as the exact formulation ENO-002. It does not decide ENO-004,
which asks existence of a finite cogenerator in greater generality.

## Transfers through the existing implication map

The source papers are not being credited with new proofs of all the
repository's implication theorems. The following transports retain the
evidence status and scope of their cited inputs.

| Universal assertion | Refutation route and scope |
|---|---|
| Tachikawa I | ARC counterexample and the already audited three-fold construction, `homological-implications:90`; over k and each extension |
| GPC | The ARC witness is explicitly Gorenstein-projective; over k and each extension |
| Idempotent Nakayama and the remaining literature members of C | Existing fixed-base equivalences, claims 27 and 64, with the audited NC/ARC counterexample |
| Self-orthogonal tau-tilting | The explicit SNC witness and the square-zero construction in claim 74; `proved/agent`, using the existing field-scope audit; over k and each extension |
| Finiteness of projective almost-complete tilting complements | The established universal GNC equivalence in FDA23-055; negative answer in Artin scope, with a field-preserving construction recorded in the source and claim 82 |
| Finiteness of general almost-complete tilting complements | Already false on the preceding projective subclass; also claim 82 |
| MSOC and weak MSOC | Direct proper self-orthogonal enlargement A⊂G; a change of algebra is unnecessary here |
| Quantitative Yamagata bound | A nonselfinjective block of Γ has infinite dominant dimension |
| Finite-stage Auslander–Gorenstein strengthening | Γ satisfies the Auslander inequalities at every finite stage, including 4s−2 for its finite simple count s, but has infinite injective dimension |
| Universal delooping and derived-delooping finiteness | Existing arrows to BigFDC/FDC imply refutation of any formulation with that universal implication and matching field scope; this does not compute a particular example's delooping invariant |

The TC1 conclusion is an actual universal refutation, rather than calling
an equivalence a resolution: the false ARC endpoint is now supplied by a
checked counterexample. This does not assert TC1 fails for the original ARC
algebra itself. Likewise, SτC is refuted at constructing-agent evidence
level; the newly built OpenAI Lean targets do not formalize the repository's
square-zero transfer. The final stratifying-ideal corollary in the Tachikawa
paper was source-matched but its separate Chen–Fang–Xi construction was
not independently audited here; no new stratification claim is promoted.

The relative derived-delooping criterion in self-orthogonal-tau-tilting:11
also shows that its proposed universal relative-finiteness input is false:
applying it to the new non-tilting self-orthogonal tau-tilting witness would
force that witness to be 1-tilting. This is a consequence of the existing
criterion, not a new computation of a finite relative delooping level.

Once a universal antecedent is false, a truth-valued implication from it
over all Artin algebras is vacuous. Earlier missing-arrow questions have
remaining substance as explicit transports, fixed-algebra questions, or
fixed-field schemata outside the refuted scope. They should not be presented
as unresolved global truth values with an assumed still-open antecedent.

## Exact catalog changes

The FDA23 statements remain frozen. The following mutable dossiers change:

| IDs | New result |
|---|---|
| 019, 020 | Refuted by Γ's projective-injective coresolution and infinite injective dimension |
| 029 | Refuted over C, and independently over k |
| 030 | Refuted over C by the auxiliary left/right example |
| 031–035 | Refuted by Γ and its omitted injective/simple S |
| 048 | Refuted by basic(A⊕M) |
| 051–053 | Refuted by the symmetric pair and its self-orthogonal generator-cogenerator |
| 055–056 | Refuted by the recorded GNC/complement equivalence |
| 058 | Refuted by W of projective dimension zero |

These are sixteen additional resolved statements, making 30 of 70 in the
current Atlas index. FDA23-028 (Cartan), 038 (Extension), 049 (finite-pd
Boundedness), 050 (Iyama's infinite family), and 057 (the finite-pd dual
regular module) are not resolved by these examples. In particular W is
not DΓ, and DΓ has infinite projective dimension in the relevant symmetric
endomorphism construction; WTC failing does not negate every special case.

ARS C8–C12 and AUS-022 become refuted. Enomoto ENO-001, 002, 003, 005
and 007 gain negative answers (five additional answered source items).
The implication map keeps its implication catalog and points to this
thread as primary owner of the external counterexamples. Parked/stopped
campaigns remain parked/stopped; the factual resolution does not authorize
restarting, closing, or reassigning them. The refactored classical campaign
and paper-resolution catalogs are not merged back into the map.

## Boundaries that remain

No argument here supplies ARC or Tachikawa counterexamples over C, Q,
finite fields, or algebraic closures of finite fields. k has transcendence
degree three over F₂; all-degree nonvanishing of determinant factors is
not preserved by arbitrary specialization. The active Auslander–Gorenstein
proof campaign chose F₂, so its field-specific target remains unresolved,
although the unrestricted conjecture is now refuted.

Ordinary Gorenstein symmetry is not refuted: both regular injective
dimensions of the symmetric endomorphism witness are infinite. Cartan determinant and the Extension
conjecture retain their independent targets. Finite-pd Boundedness and
the finite-pd dual-regular-module question remain separate from the
counterexamples just audited.

## Canonical implications

The new thread owns the direct counterexamples and the Γ consequence
package. The implication-map ledger and navigation view, the affected
campaign ledgers, thread index, and the three question collections are
synchronized by references to this evidence. Old dated search records
remain historical; an earlier failure to locate a resolution is not
retained as present mathematical openness.
