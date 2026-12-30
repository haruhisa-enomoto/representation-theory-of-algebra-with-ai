# Split-type reduction and the periodic tensor endpoint

Date: 2026-09-10T14:25:27+09:00
Agent: /root
Status: proved/agent for the reduction lemma; verified-computationally over GF(5) for the endpoint; allocation 45 unresolved

## Removing a nonprojective type

Let f:M->D be a map of finite modules over a field k, and let N satisfy
End(N)/rad End(N)=k. Write q:D->K=coker f. Choose bases g_i of
Hom(N,D) and h_j of Hom(K,N). Composition gives the scalar pairing

    R_ij = residue(h_j q g_i) in k.

If R has rank r, choose scalar matrices L,T for which LRT is invertible.
The corresponding linear combinations give G:N^r->D and H:D->N^r.
The residue of HG is invertible in Mat_r(k); hence HG is invertible in
End(N^r), whose radical is Mat_r(rad End(N)). Also Hf=0. Thus
D=ker H direct_sum N^r, and f factors through ker H. Discarding N^r
preserves any left approximation property and any summand-closed target
class. This is a checked split removal, without a claim of global minimality.
Here HG means first G then H; QPA writes G.compose(H).

The implementation obtains the residue by normalized trace on one vertex
component of top N whose dimension d is nonzero in k. An endomorphism of N
is lambda times the identity plus an element of the radical of End(N).
The latter is nilpotent, as is its induced endomorphism on top N, and has
trace zero. Thus trace/d equals lambda. The algorithm explicitly checks the
split-local condition, invertibility of the composite, and Hf=0.

`lib/delooping_qpa.py:remove_cokernel_summands_of_type` uses QPA for Hom,
composition, the scalar pairing's image and lifts, and the retained kernel.
Fourteen focused tests pass, including nonprojective types, a two-generator
top, and disjoint vertex supports. No module engine is reimplemented.
The companion [projective batch lemma](2026-09-10-134840-batch-projective-cokernel-reduction.md)
removes projective types more cheaply.

## The forty-dimensional candidate

Use the presentation and conventions in the
[ordinary tensor counterexample](2026-09-10-123502-ordinary-algebra-delooping-is-not-tensor-additive.md).
The second approximation starts at M_1=(0,3,1,43). Adding the projective
preapproximation to its saved stable unit gives target (24,468,89,1096).
Projective batches remove 24,16,21,10 copies of the four indecomposable
projectives, leaving (0,300,23,682).

The attempt to take a global left minimal version at this point aborted
with exit 134: its requested allocation was 4,683,568,946,496 bytes.
The saved preminimal map retained all completed work. It is not a live job.
The small-type method subsequently removed the following actual summands:

| Type | Dimension vector | Copies |
|---|---|---:|
| P_a tensor old simple | (0,1,0,1) | 22 |
| old simple at b | (0,0,0,1) | 12 |
| S_b tensor P_s | (0,0,1,3) | 21 |
| P_a tensor rad R | (0,5,0,5) | 55 |
| rad P_(b_o) | (0,0,0,11) | 24 |

The resulting left approximation, after a small final minimalization, is

    f_1 : (0,3,1,43) -> (0,3,2,46).

Its cokernel K_1 has vector (0,0,1,3). It is isomorphic to
S_b tensor P_s, and Omega K_1 is isomorphic to K_1. The saved third unit
is an isomorphism on this module. Hence its b_s restriction is the identity
of the noninjective dual-number simple. It fails the injective-factor
criterion; its target also fails the projective-restriction criterion.
The terminal checker reconstructs the two maps, checks the source relation,
monicity, periodicity and third unit. It does not independently check
universality of the preceding approximations, which rests on their
construction and the split-removal argument.

Periodicity also explains the precise theoretical limit. Taking the third
approximation to be the identity makes the second extension approximation
split: its target is the pullback of D_1->K_1 and a projective cover of K_1,
and the projection to that projective splits. Inducting once more makes
the three-extension approximation of M_0 split. Thus M_0 is a summand of
an object filtered by three Z_3 modules. This necessary condition for
`ddell Y<=2` holds. Its converse has not been proved and is not used.

The natural sequence

    0 -> S_b tensor T -> P_a tensor T -> S_a tensor T -> 0

also fails to certify level two: the GF(5) diagnostic finds
Omega^2(P_a tensor T) in Z_3 but Omega(S_b tensor T) outside Z_3.
This excludes that sequence only.

## Canonical implications

The ordinary delooping counterexample remains proved/agent. No value-two
upper certificate and no greater-than-two derived obstruction is established.
The present iterated approximation obstruction has reached a periodic endpoint;
repeating it cannot settle this candidate. Allocation 45 and the campaign
goal remain unresolved. Counts remain 45 allocations and 33 resolutions.
All owner exclusions persist. The [result manifest](../../../results/homological-implications/ordinary-tensor-candidate.md)
records the durable files and regeneration commands.
