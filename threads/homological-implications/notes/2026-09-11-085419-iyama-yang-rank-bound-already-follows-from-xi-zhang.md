# The general Iyama–Yang rank statement already fails by a prior singular-presilting example

Date: 2026-09-11T08:54:19+09:00
Original agent checkpoint: 2026-09-11T08:51:01+09:00
Agent: /root/last_layer_audit
Status: proved/agent deduction from exact prior literature; independently checked by /root.

## Conclusion and scope

The counterexample of Changchang Xi and Jinbi Zhang, *Examples of nontrivial presilting objects in a singularity category*, arXiv:2608.29044v1 (29 August 2026), already implies a counterexample to Iyama–Yang's general Conjecture 6.2. This consequence is not explicitly stated in Xi–Zhang. It is nevertheless an immediate consequence of their explicit witness and cannot conservatively be counted as a fresh full conjecture resolution in this campaign.

The separate four-dimensional complex selfinjective theorem in [2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md](2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md) remains correct, including arbitrarily large finite rank over the same algebra. Its field and selfinjectivity strengthen the prior general refutation. The prior-source finding changes target eligibility; it does not change the independent proof.

## 1. Exact published witness

The local source is `references/items/arxiv/2608.29044v1/source/8-xz-6-xi3.tex`.

At lines 91–105, Xi–Zhang define a finite-dimensional local K-algebra A_F from a polynomial F of degree n≥2 and a transcendental parameter t∈K. Its dimension is 2n+2, radical cube is zero, and it has one simple module. At lines 141–154 they define N_a=A_F/(A_F h_a), M=N_t, and prove the formal theorem that M is nonzero presilting in Dsg(A_F) precisely when F'=0. Take k=F_p, K=k(t), F(T)=T^p. Their left-module convention is explicit at lines 161–164. For Iyama–Yang's right-module convention take A=A_F^op.

Write t_m=F^m(t). Their explicit projective covers give Ω^m M=N_(t_m), m≥0. With their notation A_F=K1⊕E⊕W, the square E² is contained in W, WJ=JW=0, and

A_F h_a=K h_a⊕W.

They define a surjective K-linear functional μ_a:E→K satisfying

μ_a(h_b)=F(b)−a.

Their distinct-parameter stable Hom lemma, lines 264–280, is

stableHom(N_a,N_b)=K if a=F(b), and 0 otherwise, for a≠b.

The formula and factor-through-projective computation are proved at lines 283–386. We require an additional equal-parameter calculation, not an unauthorized application of the a≠b lemma.

## 2. Equal-parameter stable endomorphisms

Every endomorphism of N_a is the sum of a scalar identity and a map f_r induced by right multiplication by r∈E. Indeed, the image of the cyclic generator is an arbitrary element of K·1⊕(E/Kh_a), and every such image is annihilated by h_a because h_a E⊂W. The maps f_r form a square-zero ideal. Thus

End(N_a)=K·id⊕(E/Kh_a)

as vector spaces, with the second summand square zero under composition.

For every r∈ker μ_a, the factorization N_a→A_F→N_a displayed in Xi–Zhang's lines 348–352 is valid also when a=b. Now put a=t_m. Since F(t_m)≠t_m, the equality μ_a(h_a)=F(a)−a≠0 implies

E=Kh_a+ker μ_a.

Therefore every square-zero radical map f_r factors through a projective. The identity cannot factor through a projective, since N_a is nonprojective: it has dimension n+1 while the local algebra has dimension 2n+2. Hence

stableEnd(N_(t_m))≅K.

The syzygy transition on these endomorphism rings sends λ·id to λ·id. Taking the standard stabilization colimit gives

End_Dsg(A_F)(M)≅K.

## 3. All integer shifted Hom groups

Positive shifted Hom groups vanish by Xi–Zhang's exact theorem for F'=0 (lines 147–154 and proof 628–653). For a negative degree −r, r≥1, the standard singular stabilization formula gives

Hom_Dsg(M,M[−r])=colim_m stableHom(N_(t_m),N_(t_(m+r))).

The two parameters differ, and t_m≠F(t_(m+r))=t_(m+r+1), since the polynomials F^j(t) have distinct degrees n^j. Every term in this colimit is zero by the distinct-parameter lemma. Consequently

Hom_Dsg(M,M[i])=K for i=0 and 0 for every nonzero integer i.

Thus the already published witness M is in fact an exceptional object in its singularity category, a slightly stronger conclusion than the stated presilting property.

## 4. The thick closure and its K0 require no ambient completion hypothesis

Let W_M=thick_Dsg(M). The full additive category of finite sums of shifts M is already thick. Because there are no cross Hom groups between different shifts and each same-shift Hom space is a matrix space over K, every morphism can be put into a sum of identity and zero blocks. Its cone is again a finite sum of shifts M. Every idempotent is similarly a sum of matrix idempotents over K and its image is represented by such a sum. If a summand is given externally in Dsg, uniqueness of images makes it isomorphic to this represented image.

Hence W_M is Krull–Schmidt and triangle equivalent to Db(mod K). In particular

K0(W_M)≅Z.

Alternatively Aihara–Iyama, arXiv:1009.3370v3, source `arxiv-source.tex` lines 830–835, gives precisely this result: for a Krull–Schmidt triangulated category with a silting subcategory, K0 is free on its indecomposable silting objects. The Krull–Schmidt hypothesis is established here explicitly, rather than assumed for the entire singularity category.

## 5. The prior witness refutes the general rank conjecture

Let T be the full inverse image of W_M under Db(A_F-mod)→Dsg(A_F). It is thick and contains per A_F, and the actual Verdier quotient T/per A_F is equivalent to W_M. The proof uses the same roof argument as in the independent quantum-exterior construction: any denominator with perfect cone and endpoint in T already has its other endpoint in T.

The localization exact sequence is

K0(per A_F)→K0(T)→K0(W_M)→0.

The first map is injective because its composite to K0(Db(A_F-mod)) is multiplication by dim_K A_F=2n+2 on Z. Since K0(W_M)=Z, this gives K0(T)=Z². With only one simple module, A_F^op and T violate Iyama–Yang Conjecture 6.2.

No claim is made that Xi–Zhang explicitly stated this Grothendieck-group consequence. The exact source witness already entails it. Therefore the general rank conjecture is excluded from further selection as an unresolved target, and this literature deduction does not complete the newly authorized goal.

## 6. Bibliography, current checks, and preserved output

The latest official arXiv pages were checked on 2026-09-11: Iyama–Yang remains 1408.2678v5 (29 April 2018), and Xi–Zhang remains 2608.29044v1 (29 August 2026). Exact local TeX, rather than web excerpts, supports every load-bearing statement. Iyama's primary author bibliography `https://www.ms.u-tokyo.ac.jp/~iyama/papers.html`, paper item 28, confirms Trans. Amer. Math. Soc. 370 (2018), no. 11, 7861–7898 and links to the source and journal. The journal URL is `https://www.ams.org/journals/tran/2018-370-11/S0002-9947-2018-07213-0/`; it returned HTTP403. The DOI is 10.1090/tran/7213. There is no correction annotation in the checked author entry, but the journal body was not compared.

Uncapped discovery commands, run from repository root:

```text
uv run python tools/reference_citations.py arxiv:1408.2678v5 --json > .research-scratch/homological-implications/2026-09-11-after-li/last_layer_audit/iyama-yang-forward-citations.json
uv run python tools/reference_citations.py arxiv:1408.2678v5 --provider semantic-scholar --json > .research-scratch/homological-implications/2026-09-11-after-li/last_layer_audit/iyama-yang-semantic-retry.json
uv run python tools/reference_citations.py doi:10.21099/TKBJM/1496162134 --json > .research-scratch/homological-implications/2026-09-11-after-li/last_layer_audit/happel-forward-citations.json
uv run python tools/fetch_arxiv.py 1809.02815v1
```

For Iyama–Yang, OpenAlex returned all 83 reported citations, 81 after deduplication. Semantic Scholar returned HTTP429 initially and on one retry. For Happel's *Reduction techniques for homological conjectures*, Semantic Scholar returned all 101 reported citations and OpenAlex returned 94 against 92 reported; both providers exhausted pagination. The merged Happel list has 103 entries. All returned titles in these two lists were screened. Neither graph list itself identified the Xi–Zhang implication: inspecting the existing nearby formal SPC counterexample was essential.

The 2019 Angeleri Hügel survey, arXiv:1809.02815v1, was fetched with the repository helper and automatically cataloged. Its conjecture and Iyama–Yang references do not supply a rank-conjecture resolution. Chen–Li–Zhang–Zhao, arXiv:2301.01897v2, lines 266–280, discusses the separate singular-presilting conjecture. Xi–Zhang then refutes that formal statement, and §§1–5 above establish the exact consequence relevant here.

Happel's older condition (3'') is only an ancillary source lead. The local scanned derivative contains an apparent K0(A)/K0(C) typographical or recognition issue, so this audit does not rely on that condition as the exact formal target. The Iyama–Yang statement has clean versioned TeX and is sufficient.

The lead preserved the citation outputs under:

- `data/homological-implications/iyama-yang-rank-forward-citations.json`;
- `data/homological-implications/iyama-yang-rank-semantic-retry.json`;
- `data/homological-implications/happel-rank-forward-citations.json`.

These are literature-discovery records, not algebra-computation certificates. Source files remain under the ignored references workspace. Publication novelty of the characteristic-zero selfinjective strengthening remains unassessed.
