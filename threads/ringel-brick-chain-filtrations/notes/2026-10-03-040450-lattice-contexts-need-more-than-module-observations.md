# A lattice context need not itself be a module observation

Date: 2026-10-03T04:04:50+09:00
Agent: Codex; runtime model and reasoning settings unchanged
Status: proved/agent, with a self-contained any-field counterexample.
Not independently audited or owner-checked. No new enumeration.

## Universal property and the one mechanism tested

Let A be a finite-dimensional algebra over any field, L=tors A, and M
a finite-dimensional right module. Let E_M be equality of ACTUAL submodules
e_M(T)=t_T(M). For unary lattice polynomials p, with parameters in L, put

    T sigma_M U iff e_M(p(T))=e_M(p(U)) for every p.

This is the greatest ordinary lattice congruence contained in E_M.
Thus q_M:L -> Q(M)=L/sigma_M has the following universal property:
every surjective lattice homomorphism h:L -> H through which e_M factors
has a unique quotient map H -> Q(M) with q_M equal to its composite
with h. It is the coarsest lattice quotient preserving M's observation.

The syntactic-congruence construction is standard: Clark--Davey--Freese--
Jackson, Standard topological algebras and syntactic congruences,
author-hosted preprint, Lemma 2.1, printed p.3:
https://www.math.hawaii.edu/~ralph/Preprints/stasc-org.pdf.
The definition on p.2 and the exact largest-congruence statement were
read directly during this cycle. No novelty is claimed for them.

The finite brick completion supplies a finite complete congruence
theta<=E_M, hence theta<=sigma_M. Descending to L/theta proves that
Q(M) is finite and q_M is complete. This uses the verified completion
theorem, not the unreviewed forcing-label description.

The canonical-realization question is whether one can choose N=M+G
with E_N=sigma_M and with actual torsion-part inclusion reflecting the
quotient order. G may be any finite module. It need not be a brick sum.

A natural local bridge, stated BEFORE the test, is:

> For each fixed context p, its observation T -> e_M(p(T)) has exactly
> the same equality relation as T -> t_T(X) for some finite module X.

Such an X would automatically be sigma_M-compatible. A finite family of
such X is equivalent to one direct sum. This bridge is stronger than
canonical realization: a realizing module may retain additional information
beyond any individual context. That distinction is essential to the outcome.

## Finite contexts already recover the quotient ORDER

There is no remaining finiteness problem at the level of lattice contexts.
A finite family p1,...,pr gives an order embedding

    Q(M) -> product_i Sol(M),   [T] |-> (e_M(pi(T)))_i.          (1)

Here is the short argument, included only to isolate the missing bridge.
Every coordinate descends to Q(M) and is monotone. For monotonicity,
if [T]<=[U], then T meet U is sigma_M-equivalent to T, so replace T
by T meet U before applying the monotone polynomial and e_M.

If a is not <= b in Q(M), choose lifts T,U. Then [T meet U]!=[T].
Some polynomial r distinguishes their M-observations by the definition
of sigma_M. Since T meet U<=T, those observations are strictly nested.
The polynomial p(x)=r(x meet T) therefore has e_M(p(T)) not contained
in e_M(p(U)). Choose one such p for each ordered noncomparison in the
finite Q(M). This finite collection proves (1).

Consequently, exact module replacements for those coordinates would make
their direct sum N satisfy E_N=sigma_M. Actual order then follows too:
if t_T(N)=R is contained in t_U(N)=S, then tors(R)<=tors(S), and these
two torsion classes have the same N-parts as T and U respectively. Passing
to the congruence quotient gives [T]<=[U]. The reverse implication follows
from monotonicity. The counterexample below rules out this
coordinate-by-coordinate replacement mechanism.

## Exact A2 counterexample

Let A0=k(1 -> 2), and write

    S1=(k -> 0),  S2=(0 -> k),  P=(k --id--> k).

Every representation of this quiver decomposes into copies of these
three modules, by decomposing its defining linear map into kernel,
image and cokernel. Thus the torsion lattice has exactly five elements:

    0 < U=add S1 < W=add(S1,P) < 1=mod A0,
    0 < V=add S2 < 1,

with U join V=1 and W meet V=0. Quotient closure forces S1 when P
is present; the nonsplit sequence S2 -> P -> S1 forces P when both
simples are present. These facts also directly verify the five-element list.

Take M=P and p(T)=T meet W. The full exact table is

| T | 0 | U | V | W | 1 |
|---|---|---|---|---|---|
| t_T(P) | 0 | 0 | S2 | P | P |
| t_(T meet W)(P) | 0 | 0 | 0 | P | P |

For ANY module X, the set of torsion classes with t_T(X)=0 is closed
under arbitrary joins: it consists of those T contained in left-perp(X).
Thus equality of the proposed observations at 0,U,V would imply

    t_U(X)=t_V(X)=0, hence t_(U join V)(X)=t_1(X)=X=0.

But the last two entries of the context row must differ from the first.
Contradiction. No nonzero module observation can even be a function of
this context observation. This excludes any family of module tests too,
since each of its coordinates would have to vanish on U and V.

Equivalently, the fiber {0,U,V} is not join-closed. Every fiber of a module
observation is the interval [tors(R),left-perp(X/R)] for its actual part R.
A lattice context can destroy that interval property.

This proof works over every field, uses no prior computational certificate,
and is independent of the larger agent-only nonrealizability examples.

## The obstruction also occurs for a context that adds information about M

The preceding A2 context is already determined by t_T(P). To ensure this
is not the only reason for failure, take the equally explicit product
algebra A=A0 x A0 and M=(P,P). Its torsion lattice is L0 x L0.
Use the SINGLE unary lattice polynomial

    p(x)=(x join (0,V)) meet (W,1).

Thus p(T1,T2)=(T1 meet W,T2 join V).

The inputs (0,0) and (0,U) have the same M-part (0,0), while the context
gives (0,S2) and (0,P). Hence this context genuinely distinguishes a pair
that the original module does not.

Nevertheless, (0,0),(U,0),(V,0) all have context value (0,S2), whereas
their join (1,0) has value (P,S2). Exact replacement by a module X would
force zero parts at the first three inputs, hence at their join, again
a contradiction. The failure is therefore present even for useful
contextual distinguishability, not just a redundant coordinate.

This is not a counterexample to canonical realization. Already for P
over A0, sigma_P is equality: the only nontrivial E_P-classes are
{0,U} and {W,1}. A congruence identifying 0,U would, after joining V,
identify V,1, whose P-parts differ. Identifying W,1 and meeting V
would identify 0,V, again impossible. For the product M, fixing either
coordinate gives the same argument, so Q(M)=L0 x L0.
Adding both simples in both factors realizes it. More concretely,
(P+S1+S2,P+S1+S2) distinguishes the five states in each factor and
reflects the two displayed chains and their incomparabilities.

## Fixed quotient images explain exactly what module observations miss

Let f:P -> S1 be the quotient with kernel S2. Then

    f(t_T(P)) = 0 for T=0,U,V,
    f(t_T(P)) = S1 for T=W,1.

So the bad A2 context DOES have an exact realization as the IMAGE of a
torsion part under a fixed module map, after identifying its two values.
It does not have an exact realization as a torsion part itself.

The product example has the same repair. Let

    X=(P,S1), Y=(S1,S1), f=(P -> S1, id).

The two components of f(t_(T1,T2)(X)) record, respectively, the conditions
T1 in {W,1} and T2 in {U,W,1}. These are exactly the two binary choices
in e_M(p(T1,T2)); the equality relations agree. No variable-dependent
module map or new type of invariant is being introduced.

The source module X necessarily records extra information that its image
forgets. In this example that is harmless because sigma_M is equality.
In general it is precisely the unresolved issue: a source module for a
contextual image might vary within a sigma_M-fiber. Taking its direct sum
would reintroduce the information that the fixed map erased.

A concrete, weaker replacement question is therefore meaningful:

> For an elementary meet or join context, can its observation be encoded
> by images of torsion parts under fixed maps whose SOURCE modules are
> sigma_M-compatible?

The image formulation passes the counterexample above. No general positive
answer, preservation under composing contexts, or implication independent
of the source-compatibility requirement is claimed. Dropping source
compatibility cannot establish canonical module realization. This is a
possible next test, not a new conjecture or a campaign authorization.

## Assessment and canonical implications

The attempted local bridge is decisively refuted. The obstruction is
closure of zero-observation fibers under joins (more generally, interval
fibers), not the old internal-label or substitute-generator conditions.
There is no appeal to retained-brick closure or a length census.

The context lens gives a precise failure mechanism and the distinction
between module observations and their fixed images. It does NOT yet give
a new proof of canonical realization or a counterexample to it. The finite
context order embedding is elementary infrastructure, not a new headline.
The open source-compatibility step remains substantial; merely renaming it
as a simultaneous context construction would restate the original problem.

Record this obstruction and the stopping boundary in the ledger. Do not
add a new claim-catalog entry, reopen the failed generator routes, promote
the larger agent-only examples, or edit a manuscript. No files in data/
were produced, and no computation workers or existing research sessions
were started or resumed.

## Subsequent bounded fixed-image test

Recorded: 2026-10-03T04:18:14+09:00. The elementary meet-context image question above
is answered negatively, even without source compatibility, by
[2026-10-03-041814-fixed-images-fail-meet-context-closure.md](2026-10-03-041814-fixed-images-fail-meet-context-closure.md).
The original A2 image constructions remain valid; they do not extend to
a class closed under lattice contexts. Canonical realization remains open.
