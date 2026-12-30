# A counterexample to nested τ-perpendicular inheritance

Date: 2026-09-27T14:06:45+09:00
Agent: /root; mathematical construction and proof by /root/paper_candidates
Status: complete constructing-agent argument; not independently audited and not
owner-checked. The argument works over every field. Computations below have the
separate finite scope recorded in the certificate.

## Target and conventions

Buan–Hanson, *τ-perpendicular wide subcategories*, arXiv:2107.01141v3,
`BuanHanson_final.tex:848–850`, conjecture `conj:iteratedReduction`, asserts:
if W is τ-perpendicular in mod Λ and V is wide in W, then V is
τ-perpendicular in mod Λ if and only if V is τ-perpendicular in W.

We work with finite-dimensional **right** modules and multiply paths in traversal
order. For comparison with the source's left-module convention, take Λ=A^op.
Write P_i=e_iA. An arrow u:i→j induces a projective homomorphism
P_j→P_i. Put J(U)=U^⊥∩{}^⊥(τU) for a τ-rigid module U. The definition with
a support pair additionally intersects with the Hom-perpendicular of its
projective component.

Let A=kQ/(ad,bc), where

    1 --a--> 2 --g--> 3 --c--> 4,
    1 --b--> 3,             2 --d--> 4.

This is a connected basic gentle algebra. A path basis is

    e_1,e_2,e_3,e_4, a,b,g,c,d, ag,gc,agc.

In particular dim A=12. Let M have one-dimensional space at each vertex, with
a,g,c acting by 1 and b,d acting by 0. Define

    W = {N in mod A : N(g) is invertible},
    V = add M.

We prove that W and V are τ-perpendicular in mod A, while V is not
τ-perpendicular in W.

## Presentation facts used

For a minimal projective presentation P^- --u--> P^+→U→0 and a module N,
the presentation complex C_u=(P^-→P^+) is in degrees −1,0. Then

    N∈J(U)  iff  Hom_A(P^+,N) --Hom(u,N)--> Hom_A(P^-,N)
                       is an isomorphism.

The kernel is Hom_A(U,N), and the cokernel is dual to Hom_A(N,τU).
Moreover U is τ-rigid iff Hom_Kb(C_u,C_u[1])=0; the same presentation
criterion tests compatibility of two τ-rigid modules.
These are AIR, arXiv:1210.1036v4, `TAUTILTING5.tex:686–692,1800–1812`.
AIR also proves that P^- and P^+ have no common nonzero summand when U is
τ-rigid (`TAUTILTING5.tex:709–724`).

For two complexes C_u=(P^-→P^+) and C_v=(Q^-→Q^+),
Hom_Kb(C_u,C_v[1]) is the quotient of Hom_A(P^-,Q^+) by the maps
factoring through u or v. We use this elementary formula below.

## The large subcategory W is τ-perpendicular

Let Y be the representation with dimension vector (0,1,0,1) and d=1. Its
minimal projective presentation is

    P_3 --g--> P_2 → Y → 0.

The space Hom_A(P_3,P_2) is kg. Thus every degree-one self-map of the
presentation complex factors through its differential, and Y is τ-rigid.
Evaluating the presentation at N gives exactly N(g):N_2→N_3. Consequently

    W=J(Y).

Identifying the spaces at vertices 2 and 3 by the invertible map g gives an
exact equivalence W≃mod B, where B has quiver and relations

    1 --a,b--> u --c,d--> 4,       ad=bc=0.

Under this equivalence, M becomes the thin B-module N with a=c=1 and b=d=0.

## The smaller subcategory V is τ-perpendicular in mod A

Let X have dimension vector (1,0,1,0), with b=1, and let S=S_3. Their minimal
projective presentations are

    C_a: P_2 --a--> P_1,
    C_c: P_4 --c--> P_3.

Both are presilting: the relevant self-map spaces are ka and kc, respectively,
and the differential spans each space. They are compatible. Indeed,

    Hom_A(P_2,P_3)=0,
    Hom_A(P_4,P_1)=k(agc),

and the latter map factors through a (using gc), and also through c (using ag).
The degree-one Hom quotient therefore vanishes in both directions. Thus
T=X⊕S is τ-rigid, and

    U:=J(T)={L : L(a) and L(c) are invertible}.

For these representations the relations ad=bc=0 force d=b=0. Identifying
vertices 1,2 by a and vertices 3,4 by c gives an exact equivalence

    U ≃ mod k(• --g--> •).

Under this equivalence M is the interval representation k --1--> k. In the
two-vertex hereditary category, the source simple R is τ-rigid and J(R)
is precisely the representations with invertible g, namely the additive
closure of this interval representation.

Therefore V is τ-perpendicular in U, and U is τ-perpendicular in mod A.
Buan–Hanson's **proved** composition corollary (`BuanHanson_final.tex:835–841`,
`cor:mainB`) implies that V is τ-perpendicular in mod A. This uses only the
direction proved before their conjecture.

In particular V is wide in mod A and therefore also wide in W. Notice that
V⊂W because g acts invertibly on M.

## Elementary obstruction inside W

We prove the stronger statement that the only τ-perpendicular subcategory of
mod B containing N is mod B itself. This part does not require Liu–Zhou's
maximal-presilting theorem or any surface-model results.

Relabel B's vertices increasingly as 1,2,3, and put Q_i=e_iB. Its projective
dimension vectors, listed as rows, are

    C = [1 2 2]
        [0 1 2]
        [0 0 1].

Thus for every integral vector z,

    z^t C z = (z_1+z_2+z_3)^2.                         (1)

Suppose N∈J_B(H,P), where (H,P) is a support τ-rigid pair. Since N has a
one-dimensional space at every vertex, Hom_B(Q_i,N)=k for all i. Hence P=0.
Assume H≠0 and choose its minimal projective presentation

    D=(Q^- --h--> Q^+).

Write I for the vertex types occurring in Q^+ and J for those in Q^-.
Since H is τ-rigid, I and J are disjoint. Since N∈J_B(H), Hom_B(h,N) is an
isomorphism. Consequently both terms are nonzero and have the same number of
indecomposable projective summands, counted with multiplicities. If z_i is the
multiplicity of Q_i in Q^+ minus that in Q^-, then

    z_1+z_2+z_3=0.                                     (2)

Every nonzero component Q_j→Q_i of h is a linear combination of paths i→j;
because the supports are disjoint, this requires i<j. The invertibility of
Hom_B(h,N) implies that every type i∈I has some type j∈J with i<j, and every
type j∈J has some type i∈I with i<j. In fact **every** i∈I is less than
**every** j∈J. Otherwise a pair j<i would, by the preceding two requirements,
produce four distinct vertices i'<j<i<j', impossible in a three-vertex quiver.

It follows that Hom_B(Q^+,Q^-)=0: such a map would require a path from a
later vertex j∈J to an earlier vertex i∈I. Hence

    Hom_Kb(D,D[−1])=0.

Also Hom_Kb(D,D[1])=0 because D is presilting. The other nonzero shifts have
zero Hom for degree reasons. The Euler characteristic of the Hom complex
therefore gives

    0 < dim_k End_Kb(D) = χ(D,D) = z^t C z = 0,

where the strict inequality holds because D is a nonzero minimal complex
(indeed H≠0), and the last equality follows from (1)–(2). This contradiction
shows H=0. Thus J_B(H,P)=mod B.

Since add N is a proper subcategory of mod B, it cannot be τ-perpendicular.
Under W≃mod B, this proves that V is not τ-perpendicular in W.

We have obtained V⊂W⊂mod A with both V,W τ-perpendicular ambient and V wide
in W, but V not τ-perpendicular in W. This refutes the exact conjecture over
every field, in particular over an algebraically closed field if desired.

## Finite certificate and provenance

The QPA certificate is a fixed-witness calculation over F_2. It verifies A's
dimension and projective dimension vectors, the projective-presentation Betti
vectors of X,S,Y,M, the pairwise τ-Hom matrix, the Hom-perpendicular tests
at M, the intrinsic two-vertex reduction fixture, and B's Cartan matrix and
thin module. It does not claim to computationally enumerate all τ-rigid
B-modules; the exclusion of all such modules is the symbolic argument above.

The source eligibility check is recorded below. This proof and its
computational construction are due to /root/paper_candidates. No independent
audit, lead mathematical recheck or owner check was performed.

The fixed certificate and checker are:

- `experiments/homological-implications/buan_hanson_nested_tau_perpendicular.py`;
- `data/homological-implications/buan-hanson-nested-tau-perpendicular/certificate.json`.

The source-faithful qpa-rust 0.1.0 Python binding generated and then reloaded
the certificate successfully with the following commands:

    uv run python experiments/homological-implications/buan_hanson_nested_tau_perpendicular.py --write-certificate
    uv run python experiments/homological-implications/buan_hanson_nested_tau_perpendicular.py

Both returned `PASS: fixed Buan–Hanson witness over F_2 (20 checks)`.
The SHA-256 hashes, respectively, are
`eaceb65a25da6de469cd6b17ae3042b14a4d40f7ac8d6686d0d4311a60e4b53e`
and `f7d281aeb55b79098528ed0799e31a180aee0afb32e81f7d884d7698c5367211`.
No proof gap remains from the constructing author's perspective.

## Source eligibility and current-literature check

The exact target is Aslak Bakke Buan and Eric J. Hanson,
*τ-perpendicular wide subcategories*, arXiv:2107.01141v3,
DOI 10.1017/nmj.2023.16, Nagoya Mathematical Journal 252 (2023), 959–984.
The formal conjecture is `conj:iteratedReduction` in
`references/items/arxiv/2107.01141v3/source/BuanHanson_final.tex:848–850`.
The standing conventions at lines 195–197 are finite-dimensional basic
algebras over an arbitrary field and finitely generated left modules.
The preceding `cor:mainB`, lines 834–842, already proves composition:
intrinsic τ-perpendicularity in W implies ambient τ-perpendicularity.
The conjecture's unproved implication is ambient-to-intrinsic inheritance.
The official arXiv record still identified v3 as the latest version on
2026-09-27. The downloaded source archive has SHA-256
`94c06a34bcaea898c1e31a539bdc5ceb2a6d2d847b486ff1f4e27c60da9879e4`.

Internal searches of the settled-conjecture index and the relevant
homological-implications, paper-conjecture-resolutions and brick-semibrick
records found no prior closure or separate allocation of this exact target.
The bicompact thread's use of this paper concerns the all-wide-functorially-
finite converse, a different question, and its pause is respected.

A fresh forward-citation query on 2026-09-27 completed both providers:
Semantic Scholar returned 7 records and OpenAlex 2, merged to 9.
Output: `data/homological-implications/buan-hanson-nested-tau-perpendicular/citations.json`.
Invocation:

```bash
uv run python tools/reference_citations.py arxiv:2107.01141v3 --json
```

The previous strand inspected the relevant parts of Schroll–Tattar–Treffinger–
Williams 2302.12217v2, Kaipel 2408.03818v2 and 2311.05444v3,
Hanson 2410.01963v1, and Buan–Hanson–Marsh 2506.21372v1,
without locating a settlement of the inheritance conjecture.
The current source screening additionally inspected:

- Buan–Kaipel–Terland 2501.13694v1, `arxiv_version_1.tex`:
  the introduction and reduction/sequence statements concern mutation of
  TF-ordered τ-rigid modules and Nakayama transitivity, not the missing
  general inheritance implication.
- Nonis 2505.22770v2, `main.tex:77–145,234–246`:
  the results concern R tensor kQ with R local commutative and Q acyclic;
  this is not a settlement for arbitrary finite-dimensional algebras.
- Buan–Marsh 2211.10428v2, `arxiv-source.tex:180–265,416–422`:
  the displayed conjecture concerns uniqueness of exceptional sequences;
  the recalled perpendicular statements do not settle general inheritance.
- Fu–Geng–Liu–Zhou 2108.01925v4, `arxiv-source.tex:303–371`:
  the main results concern connectedness and reachability of the support
  τ-tilting graph of gentle algebras, not this inheritance assertion.

Targeted public searches also found Børve–Kaipel 2608.13175v1, which
was absent from the provider graph. Its thick-subcategory and reduction
correspondences were examined during construction, with no matching
resolution located. This concrete omission illustrates the limits of
forward-citation coverage. The search supports target eligibility; it is
not an exhaustive publication-priority certification.

This section is source and eligibility work by `/root`, not an independent
mathematical audit of `/root/paper_candidates`' construction.

## Canonical implications

This refutes Buan–Hanson’s formal inheritance conjecture and closes the
seventh resolution campaign at constructing-agent level (Claim 191).
The [computation manifest](../../../results/homological-implications/buan-hanson-nested-tau-perpendicular.md)
records the exact finite scope and regeneration commands.
