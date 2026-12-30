# Nonprojective τ-rigid bricks need not be determined by composition factors

Date: 2026-09-07T11:13:56+09:00
Agent: codex

Status: proved/agent. The authoring agent checked the proof and QPA checked the smallest witness over Q and F_2. Publication novelty and owner checking are not certified.

## Original question and selected scope

Maurice Auslander and Idun Reiten, *Modules determined by their composition factors*, Illinois Journal of Mathematics 29 (1985), 280–301, DOI [10.1215/ijm/1256045730](https://doi.org/10.1215/ijm/1256045730), printed p. 296, first paragraph (AUS-F037, PDF p. 17), ask whether an indecomposable nonprojective M with Hom_A(M,DTr M)=0 is determined among indecomposables by its composition factors. This is AUS-043. The rendered original page was checked: the question uses ordinary Hom, whereas the immediately preceding counterexample concerns Hom modulo projectives. The next, separate question AUS-044 imposes the condition on every indecomposable nonprojective of A.

The selected target is the local question over finite-dimensional algebras, allowing any field. The counterexample below works over every field. Both modules, rather than just the first one, satisfy the nonprojective and τ-rigid hypotheses.

We use finite left modules, τ=DTr and path multiplication in composition order. Arrows in Q act from their source space to their target space. Write [M] for the class in the Grothendieck group of finite modules, or equivalently its composition multiplicities for our split basic algebras.

## A seven-dimensional counterexample

Let A=kQ/J², where J is the arrow ideal and Q has vertices 1,2,3 and arrows

    a:1→2,     b:2→1,     c:1→3,     d:2→3.

Thus dim_k A=7. Define M and N to have dimension vector (1,1,0), with a acting as 1 on M and b acting as 1 on N; every other arrow acts as zero. Then

    top M=S_1,  soc M=S_2;       top N=S_2,  soc N=S_1,
    [M]=[N]=[S_1]+[S_2],        M ≄ N.

Commuting with the nonzero arrow forces the two scalar components of an endomorphism to agree. Hence End_A(M)=End_A(N)=k: both modules are bricks and indecomposable.

For P_i=Ae_i the projectives P_1 and P_2 have dimension vector (1,1,1), while P_3=S_3. Their indicated arrow submodules give minimal projective resolutions

    0 → P_3 --c--> P_1 → M → 0,
    0 → P_3 --d--> P_2 → N → 0.

The kernels are nonzero, and the quotients are not projective, so pd_A M=pd_A N=1.

The translates can be computed without any Ext-versus-stable-Hom substitution. Applying (−)*=Hom_A(−,A) to the presentation of M gives the right-module map

    e_1 A → e_3 A,       e_1↦c, b↦cb=0.

Here e_1 A has basis e_1,b and e_3 A has basis e_3,c,d. Its cokernel has basis the classes of e_3,d. Dualizing gives τM with dimension vector (0,1,1) and d acting as 1. Similarly τN has dimension vector (1,0,1) and c acting as 1.

A map M→τM must vanish at vertex 1, and the equation on a then forces its component at vertex 2 to vanish. Thus Hom_A(M,τM)=0. Exchanging 1 and 2 gives Hom_A(N,τN)=0. The cross Hom spaces Hom_A(M,τN) and Hom_A(N,τM) are also zero: the equations on c and d respectively force their only possible scalar components to vanish. In fact M⊕N is τ-rigid.

This refutes AUS-043, even for nonprojective τ-rigid bricks of projective dimension one. It does not establish the algebra-wide premise of AUS-044 and does not resolve that separate question.

## A general construction and arbitrarily many ambiguities

The example is a case of a general way to turn projectives into nonprojective τ-rigid modules. Let B be any nonzero finite-dimensional split basic algebra, let T=B/rad B as a right B-module, and form the triangular algebra

    A = [ B  0 ]
        [ T  k ].

A left A-module is a triple (X,V,f), where X is a left B-module, V is a k-space, and f:T⊗_B X→V. Inflation along A→B sends X to (X,0,0) and is exact and fully faithful. The projective for the new vertex is P_*=(0,k,0). If e_i is an old primitive idempotent, then

    Ae_i=(Be_i,Te_i,id),
    0 → P_* → Ae_i → (Be_i,0,0) → 0

is a minimal projective resolution, because dim_k Te_i=1. In particular every inflated indecomposable projective B-module is nonprojective of projective dimension one.

For completeness, the standard minimal-presentation criterion here follows directly from τ=DTr. If P_1→P_0→U→0 is a minimal projective presentation, dualizing its transpose definition gives an exact sequence

    0 → τU → D(P_1*) → D(P_0*).

For projective P, the natural isomorphism Hom_A(V,D(P*))≅D Hom_A(P,V) identifies the kernel after applying Hom_A(V,−) with the dual of the cokernel of

    Hom_A(P_0,V) → Hom_A(P_1,V).

For an inflated projective U and any inflated V, P_1 is a sum of P_* and Hom_A(P_*,V)=0. It follows that Hom_A(V,τU)=0. Thus the inflated regular module B is τ-rigid. Inflation preserves endomorphism rings, nonisomorphism and composition multiplicities, with zero multiplicity at the new vertex.

For each r≥2 choose B=kC_r/J^r, the cyclic Nakayama algebra with r vertices and Loewy length r. Its r indecomposable projectives are uniserial of length r, with different simple tops. Each contains every simple exactly once, and End_B(Be_i)=k since there is no nontrivial surviving path from i back to i. The construction therefore yields a split basic connected algebra A of dimension r²+r+1 and r pairwise nonisomorphic nonprojective τ-rigid bricks M_1,...,M_r satisfying

    pd_A M_i=1,
    [M_i]=[S_1]+...+[S_r]    for every i,
    Hom_A(M_i,τM_j)=0       for all i,j.

All these modules lie in one τ-rigid direct sum. The case r=2 is exactly the seven-dimensional presentation above. This assertion allows the algebra to vary with r; it does not assert infinitely many modules of a fixed dimension over one algebra.

## Literature check and its limits

The existing forward-citation output `data/auslander-questions/citations/modules-determined-by-their-composition-factors.json` exactly matches the original authors, year and DOI in OpenAlex. It retrieved all 102 provider records, giving 97 merged entries; Semantic Scholar failed with HTTP 429. The citing titles and the closest dimension-vector papers were screened, and focused searches for the nonprojective τ-rigid question did not identify this resolution. This is a selection audit, not proof that the result is unpublished.

The following primary sources explain why nearby results did not settle the selected statement during this check:

- Fu–Geng, *On indecomposable τ-rigid modules over cluster-tilted algebras of tame type*, arXiv:1705.10939v2, `arxiv-source.tex`, lines 255–259, proves uniqueness for that particular algebra class. Its conclusion compares τ-rigid modules.
- Fu–Geng, *Intersection vectors over tilings with applications to gentle algebras and cluster algebras*, arXiv:2212.11497v2, `arxiv-source.tex`, lines 340–347 and 1923–1927, characterizes dimension-vector uniqueness for all τ-rigid modules over gentle algebras. Its displayed negative-direction witnesses are projective and may be decomposable. Our seven-dimensional algebra is not gentle: each cycle arrow has two forbidden successors. These projective witnesses do not themselves answer the original nonprojective question.
- Yurikusa, *Dimension vectors of τ-rigid modules and f-vectors of cluster monomials from triangulated surfaces*, arXiv:2410.00133v1, `dim_tau_surface.tex`, lines 320–356, isolates the ambiguity in a specified projective part for its surface Jacobian algebras. That scope also differs from the present example.

The two Fu–Geng version histories were checked and their versioned sources fetched with the repository helper. No claim of priority is made for the general failure of dimension-vector uniqueness or for triangular-algebra techniques. The new record supplies a direct proof answering the exact historical question at its full negative scope.

## Verification and canonical implications

The QPA computation independently constructs the algebra and the two modules over Q and F_2; checks both endomorphism dimensions, nonisomorphism, minimal projective resolutions, the explicit translates, all four Hom-to-translate spaces, and all four first Ext groups. Its finite scope is supplementary to the all-field proof above. See [the computation record](../../../results/auslander-questions/tau-rigid-composition-counterexample.md).

AUS-043 is refuted at proved/agent evidence. The arbitrary-r family is the strongest reusable claim in this package. This is allocation 26 and resolution 21 of the five-source union campaign, giving 12 positive results and 9 refutations. AUS-044 and the general brick-finiteness conjectures are unaffected. No new thread or manuscript edit is included.
