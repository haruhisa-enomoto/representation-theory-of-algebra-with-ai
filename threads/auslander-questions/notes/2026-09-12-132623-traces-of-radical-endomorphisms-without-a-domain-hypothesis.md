# Traces of radical endomorphisms without a domain hypothesis

Date: 2026-09-12T13:26:23+09:00
Agent: /root
Status: proved/agent

## The original question

Auslander–Reiten, *Almost split sequences in dimension two*, Advances
in Mathematics 66 (1987), 88–118,
[DOI](https://doi.org/10.1016/0001-8708(87)90031-4), ask immediately
before Proposition 1.5 on printed p. 93 whether its domain hypothesis
can be removed. This is an explicit question in corpus item AUS-F033,
previously present in the cue data but not normalized in the question
catalog. It is now AUS-074.

The answer is affirmative, including for nonreduced rings. Let (S,m)
be a commutative noetherian local S₂-ring. Let M be a finite S-module
satisfying

    depth M_p ≥ min(2, dim S_p) for every p,

and suppose M_p is free over S_p whenever ht p ≤ 1. Put
Γ = End_S(M), and let t:Γ→S be the trace of Proposition 1.3 and
Lemma 1.4 in the source. Then

    t(rad Γ) ⊆ m.

Moreover, for every S-linear map h:Γ→S,

    h(rad Γ) ⊆ m.

The source's phrase “free at height one primes” includes primes of
height zero: this is explicitly defined on printed p. 91. Section I.1
has no standing dimension-two, completeness, reducedness, or field
assumption. Those restrictions occur in later sections. The theorem
above preserves the full scope of the extension question.

## A polynomial for an element of the radical

Let (S,m) be any commutative noetherian local ring and let E be a
unital S-algebra finite as an S-module, with the image of S central.
If a∈rad E, there is a monic polynomial P(X)∈S[X] such that

    P(a)=0 and P(X) mod m = X^N

for some positive integer N.

Indeed, E/mE is a finite-dimensional algebra over S/m. The image of
rad E is contained in its Jacobson radical, which is nilpotent.
Consequently a^n∈mE for some n>0. Choose S-generators e₁,…,e_q of E.
Left multiplication by a^n sends each e_j into mE, so write

    a^n e_j = Σ_i b_ij e_i,  with b_ij∈m.

The determinant trick, applied to the S[X]-module E on which X acts
by left multiplication by a^n, shows that

    Q(X)=det(XI−(b_ij))

annihilates that action. Evaluating on 1∈E gives Q(a^n)=0.
Since Q(X) mod m=X^q, the polynomial P(X)=Q(X^n) has the asserted
properties. No S-freeness of E is used.

## Detecting the trace through one prime

Here is a useful general form of the argument. Let E be as above,
p⊆m a prime, K=Frac(S/p)=κ(p), and

    ρ:E→End_K(V)

an S-algebra representation on a finite-dimensional K-space, where
S acts through S→K. Suppose an S-linear map t:E→S satisfies

    image of t(a) in K = tr_K(ρ(a))  for every a∈E.

Then t(rad E)⊆m.

To prove this, fix a∈rad E and choose P from the preceding argument.
Write D=S/p and n=m/p. The image of P is a monic polynomial over D
whose reduction modulo n is a power of X. It annihilates ρ(a).
If V=0, the trace identity gives t(a)∈p⊆m immediately. Otherwise,
in a splitting field of the characteristic polynomial of ρ(a), list
the eigenvalues λ₁,…,λ_r with algebraic multiplicity. Each λ_i is a
root of P, and hence is integral over D. Thus

    B=D[λ₁,…,λ_r]

is a finite integral extension of the domain D. By lying over there
is a maximal ideal q of B with q∩D=n. Reducing P(λ_i)=0 modulo q
shows λ_i^N=0 in B/q, so every λ_i belongs to q. Therefore

    image of t(a) in D = Σ_i λ_i ∈ q∩D = n.

Here the equality is read in the splitting field, into which D and B
embed. It follows that t(a)∈m.

Only D is required to be a domain; it is obtained by quotienting by
a prime. In particular this proof does not replace S by S_red and
does not assume that a trace on an arbitrary quotient module exists.
It uses only the given scalar t(a) and a single field representation.

## The trace and its perfect pairing

We recall why the source trace has the properties needed here, also
over nonreduced S. For finite S-modules write N*=Hom_S(N,S).
The following elementary S₂ facts apply:

1. Hom_S(U,V) is S₂ when V is S₂.
2. A map between S₂ modules is an isomorphism if it is an
   isomorphism at every prime of height at most one.

For the second fact, an S₂ module has associated primes only of
height zero, which first gives injectivity. If the cokernel were
nonzero, localize at a minimal prime of its support. That prime has
height at least two. The depth lemma gives positive depth for the
localized cokernel, whereas its support there is zero-dimensional,
a contradiction. The first fact follows by expressing Hom as a
kernel between finite sums of V and applying the depth lemma (at
height at least two the image has depth at least one).

The natural map M→M** is an isomorphism: both modules are S₂ and
it is an isomorphism wherever M is free. The rank-one endomorphism
map

    δ:M*⊗_S M→Γ,   δ(f⊗x)(y)=f(y)x,

induces

    u:Γ*→Hom_S(M*⊗_S M,S)
          ≅ Hom_S(M,M**) ≅ Γ.

Both sides are S₂. At primes of height at most one, M is free,
δ is the usual matrix identification, and u is an isomorphism.
Thus u is an isomorphism globally. Define t=u⁻¹(1_M). Equivalently,

    t(δ(f⊗x))=f(x).

This agrees exactly with the source definition, and after localization
at each prime of height at most one it is ordinary matrix trace.
The argument also handles a zero localization of M.

The map

    Γ→Γ*,   b↦[a↦t(ba)]

is an isomorphism. For example, composing it with u sends b to the
endomorphism x↦b(x), since

    t(bδ(f⊗x))=t(δ(f⊗b(x)))=f(b(x)).

This proves the trace-pairing assertion directly, without a domain
assumption.

## Proof of the extension

Choose a minimal prime p of S. The module M_p is free, so the
representation of Γ on V=M⊗_S κ(p) has ordinary trace equal to the
image of t in κ(p). Apply the one-prime trace argument to E=Γ.
It yields t(rad Γ)⊆m.

Now let h∈Γ*. By the trace-pairing isomorphism there is b∈Γ such
that h(a)=t(ba) for every a. The Jacobson radical is a two-sided
ideal, so a∈rad Γ implies ba∈rad Γ. Therefore h(a)∈m as well.
This proves both conclusions of Proposition 1.5 after removing the
domain hypothesis. If M=0 both conclusions are immediate.

No characteristic assumption, equality of ranks on different
components, or finite projective dimension is needed. This is a
complete proof, not a finite computation or an equivalent reformulation.

## Source and literature audit

The source definitions, trace and question were read in the reusable
derivative
`references/derived/text/benson-auslander-reiten-almost-split-sequences-in-dimension-two.txt`.
Printed pp. 91–93 (PDF pp. 4–6) were rendered with the repository
helper; pp. 91 and 93 were visually checked. Proposition 1.3 and
Lemma 1.4 supply the trace before the domain restriction is imposed.
The proof above also establishes their needed trace statements.

Forward-citation commands:

```sh
uv run python tools/reference_citations.py \
  'Almost split sequences in dimension two' --json
uv run python tools/reference_citations.py \
  'doi:10.1016/0001-8708(87)90031-4' --json
```

Both queries resolved the correct paper through OpenAlex and exhausted
its 22 records, yielding 21 merged works. Semantic Scholar returned
HTTP 429 on both attempts. The two outputs are preserved as
`data/auslander-questions/domain-free-trace/title-citations.json` and
`data/auslander-questions/domain-free-trace/doi-citations.json`.
The combined-provider audit is incomplete; successful OpenAlex
pagination is not an exhaustive literature check.

All returned titles were screened. Focused checks of Auslander–Reiten,
*Almost split sequences for Cohen-Macaulay-modules*, and Martsinkovsky,
*Almost split sequences and Zariski differentials*, Trans. AMS 319
(1990), 285–307, did not identify this extension. The latter's relevant
setting is explicitly an integrally closed local domain; its full
repository-prepared text has no trace discussion. These were targeted
checks, not complete proof audits of the citing literature. No exact
prior settlement was identified, and publication priority is not
claimed. The evidence status of the present proof is proved/agent.

Selection also uncovered Zimmermann, *On Coxeter functors over tensor
rings with duality conditions*, Hokkaido Math. J. 19 (1990), 89–101.
Its introduction explicitly announces a confirmation of the
Auslander–Platzeck–Reiten conjecture from AUS-F022. Its Theorem 3 uses
an explicit sign-changing equivalence T in the formula DTrT. That
historical lead was excluded from new allocation; no unexamined
sign-convention identification is imported as a theorem here.
The Benson copy was prepared with the repository helper and its
introductory statement visually checked. The freeness lead AUS-F088
was also screened but is not resolved by this note.

## Canonical implications

AUS-074 is answered affirmatively at its original scope and Claim 57
records the reusable theorem. This completes the fresh free-choice
goal requested after AUS-073. It is a distinct original source question,
not a restriction of any previously resolved entry. The catalog now
contains 74 entries. The Coxeter-duality literature exclusion is
recorded in the reading audit. AUS-036 and the separate union retain
their existing status.
