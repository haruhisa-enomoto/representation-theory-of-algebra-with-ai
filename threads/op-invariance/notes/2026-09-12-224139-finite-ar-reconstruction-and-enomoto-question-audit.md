# Finite AR reconstruction and the Enomoto question audit

Date: 2026-09-12T22:41:39+09:00
Agent: /root
Status: proved/agent; existing factor-ladder theorem rechecked, further consequences proved below

## What the earlier remapping missed

ENO-016 and ENO-017 were already settled by the OP work, in full
representation-finite Artin scope with valued AR data. They are not limited
to representation-directed algebras or module-labelled Coxeter words.
The theorem is explicit in the live OP manuscript:

- factor-ladders.tex,
  `thm:factor-ladder`, lines 196–259, and `cor:ar-determination`, lines 270–281;
- [independent audit of the uniform ladder law](2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md),
  sections 2–3, explicitly for representation-finite Artin algebras;
- [valuation-scope audit](2026-07-13-0436-codex-valued-corank4-scope-and-b2-obstruction.md),
  section 1: the general recursion is valued; the subsequent four-vertex
  simplification, not the recursion, needed valuation one.

The manuscript's standing convention is an algebraically closed field
(`main.tex`, lines 443 onward). The earlier independent proof has the wider
Artin scope. The existing Lean file
ARQuiverDetermination.lean
contains `qClosure_isClosed_iff_quotientARClosedSupport`,
`sClosure_isClosed_iff_submoduleARClosedSupport`, and the arbitrary-field
finite-dimensional endpoint `rightARQuiverDetermination`. This check reads
the declaration types; it does not claim a new kernel replay or a Lean proof
of the additional syzygy consequences below.

The earlier remapping stopped at compact catalog entries and missed the
manuscript's explicit general result and its earlier audit. The new entries
op-invariance:32–33 make this machinery discoverable in the primary catalog.

## Input and the factor-Hom calculation

Let A be a representation-finite Artin algebra and I=ind A, using finite left
modules. The input consists of the finite vertex set, arrows with both
valuations, translation τ, and projective/injective marks. A valuation records
the actual summand multiplicity in the right or left almost-split middle.
No division-ring presentation, dimension vector, morphism matrix, mesh
polarization, standardness or characteristic restriction is an additional
input. The graph is assumed to be the actual AR graph of such an algebra;
this is not a realization test for arbitrary translation graphs.

For a vertex X, let θX be its right almost-split middle, including
θP=rad P for projective P. For K⊆I put D=I∖K and
C_K=(mod A)/[add K]. Define on the free group on D

```text
θ_D X = the D-summands of θX, with multiplicities;
τ_D X = τX if τX∈D and θ_D X≠0, and 0 otherwise;
v_0(X)=e_X, v_1(X)=θ_D X;
v_n(X)=(θ_D v_(n−1)(X)−τ_D v_(n−2)(X))_+.
```

The zero-middle rule is essential. The audited Iyama theorem says that
Hom_CK(−,v_n(X)) is the projective cover of rad_CK^n(−,X).
The latter functor's top is its next radical-layer quotient. Its simple
constituents are therefore indexed by Z∈D with multiplicity v_n(X)_Z.
The categorical radical is nilpotent, so every ladder terminates.

For an indecomposable Z, write ℓ_Z for composition length as a right
End_A(Z)-module, acting on Hom_A(Z,−) by precomposition. Evaluation at Z
annihilates every simple functor except S_Z, which evaluates to
End_A(Z)/rad End_A(Z), of length one. If Z∈D, the quotient endomorphism
ring in C_K has the same residue division ring: the ideal of maps through
K is proper and is contained in rad End_A(Z). Consequently

```text
F_K(Z,X) := ℓ_Z C_K(Z,X) = Σ_(n≥0) v_n(X)_Z.              (1)
```

Extend this by zero when Z or X belongs to K. Thus the graph determines
all these normalized factor-Hom lengths, not just their nonvanishing.
The dual recursion gives the corresponding lengths with postcomposition.
Ordinary vector-space dimensions must not be substituted for these
normalized lengths in nonsplit Artin scope.

The exact source inputs are Iyama, *τ-Categories I: Ladders* (2005),
7.2(2) and 7.3, and *τ-Categories II: Nakayama Pairs and Rejective
Subcategories* (2005), 1.3(5), 1.4(2)–(3). The independent 12 July audit
records their precise derivative locators and proof application. This session
rechecked that application and the normalization in (1); it does not upgrade
that inherited source audit to an owner check.

## ENO-016–017: Fac and Sub are already computed

Let K be the set of indecomposable summands of M. Evaluation at 1 gives

```text
C_K(A,X) ≅ X / tr_(add M)(X).
```

A module X belongs to Fac M exactly when its trace is all of X. Indeed,
finite length makes the trace a finite sum of images of maps from finite
sums of M. Hence for X∉K the following is an explicit finite test:

```text
X∈Fac M  iff  F_K(P,X)=0 for every indecomposable projective P.  (2)
```

Equivalently, its factor ladder reaches no surviving projective. Vertices
in K automatically belong to Fac M. Multiplicities in M do not affect
Fac M. Reverse the graph and swap the boundary marks to compute Sub M.
This directly computes the closures. Alternatively, one can reconstruct
all quotient/submodule-closed supports by the manuscript theorem and
intersect those containing K. Neither argument needs to solve the OP
counting conjecture.

## ENO-012–015: homological consequences of the same machinery

These consequences were not found as explicit earlier question resolutions.
They are proved here from the established finite AR machinery, rather than
attributed to the mail or described as pre-existing OP theorems.

Define the normalized Hom matrix and the mesh matrix by

```text
H_(Z,X)=ℓ_Z Hom_A(Z,X),
B e_X=e_X−[θX]+[τX]  for nonprojective X,
B e_P=e_P−[rad P]     for projective P.
```

Applying Hom_A(Z,−) to the AR sequence, or to rad P↪P, gives an exact
sequence ending in the simple functor S_X. Taking ℓ_Z gives

```text
H B = identity.                                              (3)
```

Both are finite square matrices. Thus B is invertible over the integers,
H=B^−1, and the graph determines H. The same proof on the reversed graph
gives H^rev. Here
H^rev_(S,X) is the composition length of Hom_A(X,S) under postcomposition
by End_A(S); in general H^rev is not simply H transposed.

First identify the simple modules: a singleton {S} is quotient-closed
exactly when S is simple. The forward implication follows by taking a
simple quotient of S; the reverse is immediate. For each indecomposable
projective P there is exactly one such simple in Fac P, namely top P.
This identifies P(S) using (2). The minimal projective cover of X is

```text
P_0(X)=⊕_(S simple) P(S)^(H^rev_(S,X)).                       (4)
```

To verify (4), Hom_A(X,S)=Hom_A(top X,S), and its length over the division
ring End_A(S) is exactly the multiplicity of S in top X. This explains
why the reverse normalization, rather than an unweighted Hom dimension,
is necessary. Write p_X for the multiplicity vector of (4).

Now let Pset⊆I be all indecomposable projectives and put
s_X=(F_Pset(Z,X))_(Z∈I). This is the normalized stable-Hom column,
computed by (1). From a minimal projective cover f:P_0(X)→X one gets

```text
0 → Hom(Z,ΩX) → Hom(Z,P_0(X)) → Hom(Z,X)
  → underline Hom(Z,X) → 0.                                 (5)
```

The final cokernel is stable Hom because every map through a projective
lifts through f. Taking ℓ_Z in (5), for all Z, and multiplying by B gives

```text
[ΩX] = p_X − e_X + B s_X.                                   (6)
```

Every term on the right is determined by the valued AR graph. This recovers
actual indecomposable summand multiplicities, not just the stable class or
composition factors. Projective X gives zero as required. Applying the same
argument to the opposite algebra recovers minimal cosyzygies.

For projective dimension, make the finite directed graph with an edge
X→Y when Y is a nonprojective summand of ΩX. A vertex has infinite
projective dimension exactly when it reaches a directed cycle. Otherwise
pd is computed along the resulting acyclic reachable graph using
pd P=0 and pd X=1+max{pd Y:Y divides ΩX} for nonprojective X.
The proof is dimension shifting plus the finiteness of I: an infinite chain
of nonprojective syzygy summands repeats a vertex, and every reachable
cycle survives arbitrarily many iterations. Apply the dual construction for
injective dimension. Global dimension is the maximum of the projective
dimensions of the finitely many simple modules, with infinity allowed.

As a hand check on (6), take A=k[t]/(t³), vertices L_1,L_2,L_3 of lengths
1,2,3. Here τL_i=L_i for i=1,2, θL_1=L_2,
θL_2=L_1⊕L_3, and θL_3=L_2. The matrices are

```text
H = [1 1 1; 1 2 2; 1 2 3],
B = [2 −1 0; −1 2 −1; 0 −1 1].
```

The stable-Hom columns for L_1 and L_2 are both (1,1,0)^t and their
projective covers are L_3. Formula (6) gives ΩL_1=L_2 and ΩL_2=L_1,
so their projective dimensions are infinite. This illustrates the cycle
criterion without requiring representation-directedness. The proof above,
not a bounded example calculation, supplies the general result.

## ENO-018: exact partial answer and the remaining input

Let f:E→X be a right add M-approximation, K=ind add M and e=[E].
All maps through add M factor through f. Without requiring f to be epic,
left exactness of Hom yields

```text
[ker f]=e−e_X+B (F_K(Z,X))_(Z∈I).                            (7)
```

Thus once the source multiplicities e are given, the kernel is determined
by the valued AR graph; the actual map is unnecessary. The projective-cover
case is completely resolved by (4)–(6). This audit does not recover the
source of a minimal right add M-approximation for arbitrary M from the graph
alone, and therefore does not mark the full ENO-018 question resolved.

## ENO-011 and checks of other current work

The OP closure theorem does not by itself compute extension-closed supports.
There is no admissible deduction from quotient/submodule closure to closure
under all extensions. ENO-011 remains without a matched full graph-only
answer in this record.

The standardness work is also relevant but has a distinct input boundary.
[normalization-form-refactor:28](../../normalization-form-refactor/CLAIMS.md#28-representation-finite-algebras-are-standard-away-from-two)
and
[multiplicative-basis-away-from-two:11](../../multiplicative-basis-away-from-two/CLAIMS.md#11-mesh-standardness-is-equivalent-to-ray-standardness)
provide standardness away from two and the mesh/ray category comparison.
The detailed mesh comparison note uses a polarized quiver with scalar mesh
relations. Given that presentation and its standardness equivalence, the
whole module category and hence extension closure and minimal approximation
kernels are accessible. This audit does not silently replace the owner's
ordinary marked valued graph by that richer presentation or claim that the
characteristic-two forms have identical exact behavior.

The earlier concordance with wide-sperner, image-closed, CE/KE and
Grothendieck-monoid work remains in force. In particular:

- the hereditary monoid theorem already covers ENO-052–053;
- the CE/ICE cover, topology and equality-criterion results are substantive
  coverage for ENO-039–041, but not an algebra classification for ENO-041;
- image-closed/CE/KE classifications address ENO-048–049, with their exact
  closure conditions and finite/compact qualifications;
- wide-Sperner's Hall reduction and finite/family certificates do not settle
  the general conjecture;
- no other full-scope resolution is promoted merely from a related program,
  a bounded computation, or a stronger-input reconstruction.

## Canonical implications

1. ENO-016–017 are affirmative by existing OP results, at proved/agent.
2. ENO-012–015 are affirmative by (3)–(6) and the finite cycle criterion,
   at proved/agent. These are newly recorded consequences of existing work,
   not claimed new literature resolutions or new Lean endpoints.
3. ENO-018 records (7) as a partial answer; ENO-011 remains unresolved here.
4. The catalog now has 27 complete answers and 30 items without a complete
   answer: 7 negative and 20 affirmative/constructive. This supersedes the
   earlier 21/36 remapping count. The representation-infinite counterexamples
   remain correct and separate.
5. Add the missing primary AR-reconstruction claims to op-invariance and
   synchronize the question map and cross-thread reference. No campaign,
   manuscript, owner-check or publication-priority status changes.

This was a proof and record audit. No new algebra computation or data output
was produced, and the existing Lean package was not rebuilt.
