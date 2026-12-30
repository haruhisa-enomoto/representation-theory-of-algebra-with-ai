# Restricted generation and Auslander–Reiten component reductions

Date: 2026-09-27T19:47:28+09:00
Agent: /root
Constructing authors: /root/fresh_candidates; /root/homological_candidates
Status: restricted constructing-agent arguments, not independently audited or
owner-checked; neither underlying conjecture is resolved here.

This note preserves two complete bounded-strand handoffs from the nineteenth
campaign. Their arguments are copied unchanged, without a lead proof recheck.
The Martínez–Mendoza result excludes split square-zero annihilator extensions
from the remaining Conjecture 3 search. The AUS-059 reduction reaches finitely
many AR components, with the missing finite-lattice-type step explicit.
These are route progress and necessary handoffs, not new full-resolution
catalog entries. No computation or data output was produced by either strand.

## Frozen Martínez–Mendoza argument

# Martínez–Mendoza Conjecture 3 for split square-zero annihilator extensions

Constructing agent: `/root/fresh_candidates`, 2026-09-27.
Status: **proved/agent**, proper-subclass result only. Not independently
audited or owner-checked. No computation is used.

Target: the formal Conjecture 3 in Martínez–Mendoza,
arXiv:2206.11755v2, source `arxiv-source.tex:1234–1235`, already recorded in
the HI188 source-match note and the eighteenth-campaign handoff. Use left
modules and cohomological shifts throughout.

Let A be an Artin algebra and M a sincere tau_n-rigid A-module which is
m-tilting over B=A/ann(M), with n>=m>=1. Assume additionally that I=ann(M)
has square zero and that A->B admits a unital algebra section. Then the
truncated minimal projective resolution R=P_A(M)_{>=-n} is silting.

The input from the earlier constructing-agent reduction is

    B tensor_A R ~= M in K^b(proj B).

That reduction and its provenance are preserved in
`../../2026-09-27-fifth-campaign/silting/conjecture-3-reduction.md`;
it is used here, not independently reviewed. Since I is radical and R is
minimal, its reduction Q=B tensor_A R is the minimal B-projective
resolution of M (allowing zero terms at its left end).

There is a termwise exact sequence of complexes

    0 -> IR -> R -> Q -> 0.

The augmentation identifies H^0(R)->H^0(Q) with the identity of M. The
other cohomology of R is confined to degree -n, whereas Q has no negative
cohomology. The long exact cohomology sequence therefore gives

    H^j(IR)=0 for j!=-n.

Square-zero is used at the next precise point: for each projective left
A-module P, multiplication induces an isomorphism

    I tensor_B (P/IP) -> IP.

For P=Ae this is I tensor_B Be=Ie, and it follows for finite direct sums
and summands. These isomorphisms commute with all differentials. Hence

    IR ~= I tensor_B Q

as complexes, and I tensor_B Q has cohomology only in degree -n.

Use the algebra section to form the induced complex

    L=A tensor_B Q.

It is a bounded complex of finitely generated projective A-modules in
degrees [-n,0]. As a complex of B-modules it is the direct sum
Q direct_sum (I tensor_B Q). Thus H^0(L)=M and its cohomology vanishes
in all degrees -n<j<0. The usual augmentation L->M is A-linear and
surjective. Its differential matrices have entries in rad(B), whose
image under the section lies in rad(A): the ideal I is radical and
rad(A)/I=rad(B). At degrees greater than -n, exactness and these radical
differentials show that the induced epimorphisms onto the successive
syzygies are projective covers. At degree -n the reduced differential is
injective, since Q is a projective resolution supported in [-n,0]. Hence
the kernel of the leftmost differential of L lies in I L^{-n}, and thus
in rad(L^{-n}); this epimorphism onto the nth syzygy is also a projective
cover. (If Q^{-n}=0 there is nothing to check at that degree.) Therefore
L, with its augmentation, is the minimal projective presentation of M
through degree -n. It is isomorphic to R.

Finally, the exact functor on bounded projective homotopy categories

    A tensor_B - : K^b(proj B) -> K^b(proj A)

preserves triangles and direct summands. Since M is a tilting B-module,
B belongs to thick(Q). Therefore

    A=A tensor_B B belongs to thick(A tensor_B Q)=thick(R).

Tau_n-rigidity supplies that R is presilting, so R is silting as claimed.

The proof imposes no restriction on n beyond n>=m>=1, and does not need
finite projective dimension over A. It rules out counterexamples from
split square-zero annihilator extensions, including the natural trivial
extension constructions. It does not settle nonsplit square-zero
extensions or general nilpotent annihilator ideals.

## Remaining obstruction

Without a section, the induced complex A tensor_B Q is unavailable.
When I^2 is nonzero, the identification IR=I tensor_B Q is also unavailable.
The known surjection End_K(R)->End_B(M) by itself does not lift a whole
finite generation witness: one must lift its differential relations and
higher coherences. No general lifting argument is asserted here.


## Frozen Martínez–Mendoza handoff

# Nineteenth campaign: Martínez–Mendoza restricted result

Constructing agent: `/root/fresh_candidates`, 2026-09-27.

The target was the pre-existing formal Martínez–Mendoza Conjecture 3,
arXiv:2206.11755v2, source `arxiv-source.tex:1234–1235`, explicitly left
open in
`threads/homological-implications/notes/2026-09-27-115808-martinez-mendoza-conjectures-already-follow-from-cao-wei.md`.
The eighteenth-campaign handoff records the internal closure check and
same-day literature provenance. HI188 closes only Conjectures 1 and 2.

## New result

The conjecture holds whenever the annihilator quotient A->A/ann(M)
is a split square-zero extension. The complete constructing proof is
`split-square-zero.md` in this directory. It uses the previously recorded
base-change reduction with its provenance and supplies a new induction
argument proving generation. It does not assume finite projective dimension
over A and allows every n>=m>=1.

Status: **proved/agent**, restricted scope; not independently audited or
owner-checked. This is not a full conjecture resolution.

The exact extra assumptions enter separately. Square-zero identifies the
kernel complex IR with I tensor_B Q, where Q is the B-projective resolution
of M. The algebra section then forms A tensor_B Q and makes its cohomology
computable from Q and IR. This induced complex is the minimal truncated
A-resolution; its generation follows by applying induction to a finite
tilting-generation witness over B.

## Remaining boundary and stopping point

The prior unrestricted reduction leaves n=m>=3 and
pd_B(M)=n<pd_A(M). The new result rules out split square-zero witnesses
inside that boundary. Nonsplit square-zero extensions and general nilpotent
annihilator ideals remain unresolved. Endomorphism surjectivity alone has
not been converted into a compatible lifted generation witness. No full
lifting criterion is asserted.

At the lead's request this strand stopped once another constructing agent
acquired a separate plausible full resolution. Zhang's finite weakly
simple-minded-system conjecture was not newly attacked or allocated beyond
the lead's fallback reservation. Its old handoff remains the substantive
record; a local reading of its later supporting note introduced no new
claim here.

## Literature and files

No new conjecture target was discovered, no source was fetched, and no
citation-provider query was made. Supporting web searches on nilpotent
lifting and the existing MM3 target did not furnish a load-bearing theorem;
the restricted proof is elementary and cites no new literature.

No computation, certificate, `data/` output, canonical edit, manuscript edit,
or commit was made. Only the two scratch files in this directory are owned
by this strand.


## Frozen AUS-059 reduction and handoff

# AUS-059: a finite-component reduction and the remaining gap

Date: 2026-09-27. Constructing agent: `/root/homological_candidates`.
This bounded strand is stopped at the lead's request. No full conjecture
resolution or canonical claim is proposed; no independent audit was performed.

## Existing target and selection boundaries

The target is already recorded as
`threads/auslander-questions/QUESTIONS.md`, AUS-059 (around line 476), and
`threads/auslander-questions/status/AUS-059.md`.

Exact recorded question: let R be a complete regular local ring and Λ an
R-order regular outside the closed point. If the kernel of

```
K₀^split(L(Λ)) → K₀(mod Λ)
```

is generated by the relations of almost split sequences of Λ-lattices,
must Λ have finite lattice type?

Original source: Auslander–Reiten, *Grothendieck groups of algebras and
orders*, catalog AUS-F026, PDF page 13, converse after Proposition 2.2.
The source dossier records affirmative Gorenstein-order and finite-global-
dimension cases. No new source fetch or citation-provider query was run in
this strand; current-version/forward eligibility remains to be completed
before a future claim of resolution.

The other screened pool directions were not allocated: AUS-025 is the
parked boundedness target; AUS-026 and AUS-037 overlap parked Proj=Inj;
AUS-035 contains generalized Nakayama; AUS-014 is separately owned;
AUS-006 and AUS-010 have no concrete new route in this strand. The Atlas
τ-tame implication FDA23-006 does not admit the tempting finite-field
shortcut: the tame-algebra setup explicitly assumes an algebraically closed
field (`references/derived/text/schroer-fd-atlas-2023.txt:1964–1965`).

## Constructing reduction

Write C=L(Λ). Let AR(C) be the subgroup of K₀^split(C) generated by almost
split-sequence relations, and Ex(C) the subgroup generated by all exact
sequence relations in C. The source hypothesis implies

```
AR(C) = Ex(C),
```

because AR(C)⊆Ex(C)⊆ker(K₀^split(C)→K₀(mod Λ)).

**Input.** Enomoto, *Relations for Grothendieck groups and representation-
finiteness*, arXiv:1806.07650v1, Corollary labelled `syzygymain`, local
`references/items/arxiv/1806.07650v1/source/arxiv-source.tex:829–835`,
shows that AR(C)⊗Q=Ex(C)⊗Q implies that the category ΩC of lattice
syzygies has finite type. Its order hypotheses include the present complete
regular-local, isolated-order setting. Let G be a finite additive generator
of ΩC, and let P be a finite projective generator of C.

**Reduction.** Under the exact source hypothesis, the Auslander–Reiten
quiver of C has only finitely many connected components. Every component
meets add(P⊕G).

**Proof.** For every connected component Δ define an additive homomorphism

```
ρ_Δ: K₀^split(C) → Z
```

by sending an indecomposable lattice X to rank_R(X) if X belongs to Δ,
and to zero otherwise. Lattices are finite free R-modules, so this rank is
strictly positive on every nonzero lattice. Every indecomposable summand
of the middle term of an almost split sequence belongs to the same AR
component as both its endpoints: the component maps of a minimal almost
split sequence are irreducible. Consequently ρ_Δ kills every AR relation,
by additivity of R-rank in that sequence. Thus ρ_Δ kills AR(C).

Suppose Δ meets neither add P nor add G, and choose an indecomposable
M∈Δ. A projective presentation in the lattice category is a short exact
sequence

```
0 → ΩM → P_M → M → 0,
```

with P_M∈add P and ΩM∈add G. Its split-group relation belongs to
Ex(C)=AR(C). Applying ρ_Δ gives

```
0 = ρ_Δ([ΩM]−[P_M]+[M]) = rank_R(M) > 0,
```

a contradiction. There are only finitely many components meeting the
finitely many indecomposable summands of P⊕G, proving the reduction. In
particular, the number of components is at most ν(P)+ν(G). ∎

This argument proves only the finite-component reduction. It does not prove
that a component is finite. Nor does it replace exact AR relations by a
new assertion about the stable category.

## Remaining obstruction and abandoned shortcuts

The missing implication is:

```
isolated non-Gorenstein order + the above relation hypothesis
    + finitely many AR components
⇒ finite lattice type.
```

No theorem establishing this implication was verified. The analogous
finite-component theorem for finite-dimensional algebras over perfect
fields, Chang–Tang arXiv:2607.24466v1, does not automatically transport to
lattice categories of noetherian orders.

If local finiteness of the relevant lattice AR quiver is supplied, finite
component count gives countably many indecomposable lattices. That still
does not justify finiteness. The isolated countable-Cohen–Macaulay-type
boundary is itself a substantial unresolved issue in general; this strand
did not establish a result strong enough to cross it. An earlier progress
message's countability observation should be read with this local-finiteness
qualification, not as an additional proved theorem here.

Syzygy finiteness by itself should not be treated as finite lattice type.
For one-dimensional non-Gorenstein examples of the form k+t^n k[[t]],
minimal syzygies are naturally constrained by the normalization, suggesting
why a finite syzygy list may coexist with a large lattice category. No such
ring was certified as satisfying AR=Ex, and no counterexample is claimed.

## Limited supporting-literature check

Targeted web searches were limited to ingredients/status of the recorded
AUS-059 target. They did not allocate a newly discovered conjecture.

- [Fotouhi–Martsinkovsky–Salarian, arXiv:1805.09739](https://arxiv.org/abs/1805.09739),
  *Orders of bounded and strongly unbounded lattice type*: the primary
  abstract proves bounded lattice type implies finite lattice type, and
  conditional strong-unboundedness results. It does not by itself supply
  the missing universal AR-component implication. No full source was fetched.
- [Stone, arXiv:1307.6206](https://arxiv.org/abs/1307.6206), *Non-Gorenstein
  isolated singularities of graded countable Cohen–Macaulay type*: the
  primary abstract describes restricted graded positive results. This is
  evidence of the countability boundary, not an ingredient resolving it.

No QPA computation, experiment, data output, canonical edit or commit was
made. All mathematical content produced by this strand is in this scratch
handoff. No source-provider or computation process remains running.
