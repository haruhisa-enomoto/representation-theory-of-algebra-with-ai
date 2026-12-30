# Projectively Wakamatsu tilting need not be AR tilting

Date: 2026-09-07T09:27:13+09:00
Agent: codex
Status: proved/agent

## Statement and source

Let k be any field and let r≥2. Put

```text
B = k[x₁,…,xᵣ]/(xᵢxⱼ : 1≤i,j≤r),
A = B[z]/(z²),
T = D(A) = Hom_k(A,k).
```

Use finitely generated right modules; commutativity identifies the two
module sides when applying D. Then T is projectively Wakamatsu tilting
but is not AR tilting. More precisely,

```text
T⊥ = {N : Ext_A^i(T,N)=0 for all i>0}
    = {N : N restricted to B is injective}
    = {N : Ext_A²(T,N)=0}.
```

The category T⊥ has Ext-progenerator T, but the simple A-module k has
no left T⊥-approximation. In particular, T⊥ is not covariantly finite.
The algebra A has dimension 2(r+1). For r=2 this is the six-dimensional
commutative algebra

```text
A = k[x,y,z]/(x²,xy,y²,z²).
```

This answers the existence question in Haruhisa Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2).
In the local source
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
the projectively Wakamatsu definition and characterization are at
lines 478–496, the AR definition and comparison at 514–542, and the
selected question at 564–567. It asks whether there is a projectively
Wakamatsu tilting module which is not AR tilting, equivalently whether
an Ext-progenerator of T⊥ forces covariant finiteness of T⊥.

Here an Ext-progenerator T means that T belongs to T⊥, is Ext-projective
there, and every N in T⊥ occurs in an exact sequence
`0→N'→Tⁿ→N→0` with N' in T⊥. A left approximation of X by a category E
is a morphism X→E₀, with E₀ in E, through which every morphism from X
to an object of E factors. A right approximation is defined dually.

The theorem is proved below by adjunction and finite-dimensional linear
algebra. It does not depend on a bounded computation or a classification
of Gorenstein-projective modules from the literature.

## 1. The perpendicular category over B

Write m=(x₁,…,xᵣ), so m²=0 and soc B=m. Applying Hom_B(-,B) to
`0→m→B→k→0` gives

```text
dim_k Ext_B¹(k,B) = r²−1 > 0.
```

Indeed, Hom_B(m,B)=Hom_k(m,m) has dimension r². The restriction map
Hom_B(B,B)→Hom_B(m,B) has the one-dimensional image of scalar multiples
of the inclusion m→B.

For any nonfree finite B-module V, the kernel of a minimal free cover
is a nonzero semisimple module kᵃ, since it is contained in mBⁿ.
Consequently

```text
Ext_B²(V,B) = Ext_B¹(kᵃ,B) ≠ 0.
```

Thus a finite B-module is free if and only if its Ext² into B vanishes,
and this is also equivalent to vanishing of all its positive Ext into B.

## 2. Restriction detects the perpendicular category over A

The B-linear functional λ:A→B that takes the coefficient of z gives
an A-module isomorphism

```text
A ≅ Hom_B(A,B),   a ↦ (b ↦ λ(ab)).
```

For example, if a=u+zv, the functional takes 1 to v and z to u,
so this is a B-linear isomorphism as well. Since A is free over B,
an A-projective resolution restricts to a B-projective resolution.
The coinduction adjunction therefore gives, for every finite A-module G,

```text
Ext_A^i(G,A) ≅ Ext_B^i(G restricted to B,B)   (i≥0).
```

It follows that

```text
C := {G : Ext_A^{>0}(G,A)=0}
   = {G : G restricted to B is free}
   = {G : Ext_A²(G,A)=0}.
```

Finite-dimensional duality gives
`Ext_A^i(T,N) ≅ Ext_A^i(DN,A)`. Hence T⊥=D(C).
The dual of a finite free B-module is a finite injective B-module,
and every finite injective B-module is a finite sum of D(B).
This proves the asserted descriptions of T⊥.

## 3. Enough Ext-projectives in T⊥

Let G belong to C, choose a B-basis G=Bⁿ, and write d for the B-linear
operator giving the action of z. Thus d²=0. For such an operator, write
G_d for the corresponding A-module. There is an exact sequence

```text
0 → G_d → A⊗_B G → G_{−d} → 0,
    g   ↦ d(g)+zg,
                    a+zb ↦ a−d(b).
```

These are A-linear maps. For the first map, multiplying its value by z
gives z d(g), which is also the image of d(g). For the second map,
multiplication by z on the source corresponds to −d on the target.
The coefficient of z shows that the first map is injective, and its
image is exactly the kernel of the second map. The sequence splits
as B-modules. Both end terms belong to C, and the middle term is Aⁿ.

Dualizing gives, for every N=DG_d in T⊥, an exact sequence

```text
0 → DG_{−d} → Tⁿ → N → 0
```

whose kernel lies in T⊥. Since T is injective as an A-module, T is
self-orthogonal and belongs to T⊥. By the definition of T⊥ it is
Ext-projective there. Conversely, any Ext-projective object of T⊥ is
a summand of some Tⁿ by splitting the displayed sequence. Thus T is
an Ext-progenerator of T⊥, as required.

For completeness, the corresponding Wakamatsu condition also follows
directly: an injective resolution of A has terms in add T, and
Hom_A(-,T) preserves its exactness. Thus T is Wakamatsu tilting in the
source's usual definition.

## 4. No finite right C-approximation of the simple module

We show the following stronger obstruction. For every G in C there
is an M in C with Hom_A(M,k)≠0 such that every composite

```text
M → G → k
```

is zero. The choice of M depends on G, but works for every map G→k.

Choose a B-basis G=Bⁿ, use columns for coordinates, and write its z
operator uniquely as

```text
d = d₀ + x₁d₁ + ⋯ + xᵣdᵣ,
```

where each dᵢ is an n×n matrix over k. The equality d²=0 gives

```text
d₀²=0,   d₀dᵢ+dᵢd₀=0   (1≤i≤r).
```

In particular, d₁ preserves ker d₀ and im d₀ and induces an operator
X on the finite-dimensional vector space

```text
H = ker d₀ / im d₀.
```

Choose a monic polynomial p(t) annihilating X; take p=1 if H=0.
Set q(t)=t p(t)+1 and s=deg q≥1. Then p and q are coprime.
Let Q be the s×s companion matrix of q, so q(Q)=0 and p(Q) is
invertible by Bézout's identity. Define

```text
M = Bˢ with z acting as x₁Q.
```

This defines an A-module, since x₁²=0, and M belongs to C.
Every nonzero k-linear functional kˢ→k defines a nonzero A-map M→k.

Now let f:M→G be any A-map, with its B-linear matrix written as
`F=F₀+x₁F₁+⋯+xᵣFᵣ`. The identity dF=F(x₁Q) implies

```text
d₀F₀=0,
d₀F₁+d₁F₀=F₀Q.
```

Passing to H gives a map F̄:kˢ→H with XF̄=F̄Q. Therefore

```text
0 = p(X)F̄ = F̄p(Q).
```

Invertibility of p(Q) forces F̄=0, that is,
`im F₀ ⊆ im d₀`.

Any A-map h:G→k is given by a k-linear functional ℓ on G/mG=kⁿ.
Since z acts trivially on k, it satisfies ℓd₀=0. Consequently
`hf=ℓF₀=0`. This proves the obstruction.

If h:G→k were a right C-approximation, a nonzero M→k would factor
through h, contradicting what we have just proved. Thus k has no
right C-approximation. Duality, with Dk≅k, shows that k has no left
T⊥-approximation. This completes the proof of the theorem.

Over an infinite field there is a shorter version. Choose a scalar a
which is not an eigenvalue of X and use the cyclic module
`M_a=A/(z−a x₁)`, whose underlying B-module is B. The same coefficient
comparison gives `(X−a)F̄=0` and hence F̄=0. The companion-matrix
argument supplies the missing replacement for this choice over finite
fields; it does not require any field extension.

## 5. Homological interpretation and boundary

The category C is also the category of finite Gorenstein-projective
A-modules. Indeed, the exact sequence in Section 3, alternated with
the one for −d, yields a doubly infinite projective resolution whose
cycles belong to C. Applying Hom_A(-,A) preserves exactness because
Ext_A¹(C,A)=0. Thus every G in C is Gorenstein-projective, and the
reverse inclusion follows from positive Ext vanishing. Dualizing,
T⊥ is the category of finite Gorenstein-injective modules.

This makes the example an explicit weakly Gorenstein algebra whose
finite Gorenstein-projective category is not contravariantly finite.
In particular, the distinction in the question can occur in the
Gorenstein-theoretic case T=D(A), without a more complicated choice
of Wakamatsu tilting module.

The module T has infinite projective dimension. To see this without
using a Gorenstein criterion, note that T restricted to B is D(B)².
The B-module D(B) has top dimension r and socle dimension 1, so is
not free when r≥2. Every nonfree B-module has infinite projective
dimension: after its first nonzero semisimple syzygy, successive
syzygies remain nonzero semisimple modules, as Ω_B k=m≅kʳ.
A finite A-projective resolution of T would restrict to a finite
B-projective resolution, which is impossible. Thus this example
does not refute the Wakamatsu tilting conjecture, whose finite
projective-dimension hypothesis is essential.

## 6. Literature audit and proof check

The source's current arXiv history was checked on 2026-09-07 and ends
at v2, revised 2023-04-07. Internal searches of the homological ledger,
claims and notes, the union campaign, and the settled-conjecture index
found no prior resolution of this question. The nearby direct-proof
question about representation-finite Iwanaga–Gorenstein algebras was
rejected before allocation: René Marczinzik's
*On self-orthogonal modules in Iwanaga–Gorenstein rings*,
arXiv:2303.10433v1, source lines 163–185, explicitly answers it;
the published paper is Annals of Representation Theory 1 (2024),
67–70, DOI 10.5802/art.4. That literature finding is not counted as
a campaign resolution.

The forward-citation command was

```text
uv run python tools/reference_citations.py arXiv:2301.13498 --json
```

Both providers completed: Semantic Scholar returned seven citing
works and OpenAlex one, giving seven after deduplication. The following
source passages and relevant terminology were screened:

- Liu–Feng–Gao, arXiv:2604.10118v1, `4PWT-___2.tex`, lines 112–158
  and 179–229: lifting and mutation over one-point extensions.
- Chang–Tang, arXiv:2608.20722v1, the introduction at lines 250–269
  and the Wakamatsu section at 829–904: a full-rank module which is
  not Wakamatsu tilting, so it does not separate the two classes here.
- Sun–Zhao–Zheng, arXiv:2507.09286v1, `Stable_equialences.tex`,
  lines 154–175: transport under stable equivalence.
- Divaani-Aazar–Mahin Fallah, arXiv:2407.06353v3,
  `On_the_Wakamatsu_tilting_conjecture.tex`, lines 275–385:
  the finite-projective-dimension conjecture and its implications.
- Chang, arXiv:2412.13971v3, `arxiv-source.tex`, lines 245–295
  and 737–747: tilting completion and self-orthogonality for gentle
  algebras.
- Marczinzik, arXiv:2303.10433v1, lines 163–220: the distinct
  direct-proof question described above.
- Chen–Hu, arXiv:2209.11627v1, `arxiv-source.tex`, lines 206–245:
  resolving dualities and their relation to tilting bimodules.

None of these passages supplies the selected separation. These are
source-screening results, not claims that every argument in each
paper was audited. Focused public searches likewise found no matching
answer in the projectively Wakamatsu terminology.

The failure of Gorenstein-projective approximation itself is established
older mathematics. Ryo Takahashi, *On the category of modules of
Gorenstein dimension zero*, Theorem 1.2 in the
[author-hosted version](https://www.math.nagoya-u.ac.jp/~takahashi/dep0r.pdf),
states that over a commutative henselian non-Gorenstein local ring of
depth zero with a nonfree totally reflexive module, the residue field
has no approximation by finite totally reflexive modules. Our A is
Artinian local, has socle spanned by the r elements xᵢz, and A/(z)
is a nonfree totally reflexive module by its z-periodic resolution.
Thus that theorem covers the nonapproximation conclusion once the
category C has been identified. Section 4 is an independently produced
elementary proof in this family. No novelty is claimed for the general
nonapproximation phenomenon or for this algebra as a source of it.
Publication novelty of the application to Enomoto's question is not
certified.

The authoring-agent check rederived the Ext² test over B, the
coinduction isomorphism, both maps of the exact sequence, and the
contravariant/covariant direction under D. It also checked that d₁
descends to H in every characteristic, that p(Q) is invertible over
the original field, and that the obstruction handles arbitrary
finite-rank G, including a nonzero constant differential d₀.
This is an analytic proof, not a finite computation. No QPA result,
numerical search output, independent-agent check, or owner check is
asserted.

## Canonical implications

- Add the family and the failure of covariant finiteness as
  homological-implications Claim 72, at proved/agent.
- The selected question is answered affirmatively as an existence
  question; the implication from projectively Wakamatsu tilting to
  AR tilting is refuted over every field.
- This is union allocation twenty-five and resolution twenty, recorded
  among refutations of proposed implications: twelve positive results
  and eight refutations. The Wakamatsu tilting conjecture and the
  broader homological finiteness conjectures retain their status.
