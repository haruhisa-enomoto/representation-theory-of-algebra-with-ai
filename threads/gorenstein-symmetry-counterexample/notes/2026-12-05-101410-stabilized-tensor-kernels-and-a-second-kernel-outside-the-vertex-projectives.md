# Stabilized tensor kernels and a second kernel outside the vertex projectives

Date: 2026-12-05T10:14:10+09:00
Agent: Codex subagent radical_powers
Status: proved/agent

Use the setup and the one-step formula in the [first tensor kernel calculation](2026-12-05-101410-the-first-tensor-kernel-for-the-dual-of-a-radical-power.md). Put I=J^s, s≥1, Q_s=R⋉DI. For the two-comparison arguments suppose R has finite global dimension. Write F=−⊗ᴸ_R DI on finite perfect right complexes, G=F^R, ε:FG→Id and η:Id→GF. The actual transfer test identifies finite left regular dimension with F^a ε invertible for some a, and finite right regular dimension with G^a η invertible for some a. The right-module orientation can also be read directly by taking the right projective dimension of DQ_s in [Minamoto–Yamaura, v1, source lines 2434–2462](https://arxiv.org/abs/1710.01469v1).

## Stabilization in one direction

Assume ker F^n=ker F^b for all n≥b, with b≥1. A finite left regular dimension then implies a finite right one. Indeed suppose F^a ε is invertible; the same holds with any larger exponent. For any X put W=cone(η_X). The triangle identity ε_FX ∘ Fη_X=Id shows F^(a+1)W=0. For every m≥0 one also has F^(a+1+m)G^m W≅F^(a+1)W=0, by stripping one FG at a time after at least a outer F factors. The stable kernel gives F^b G^b W=0. Adjunction now gives

    End(G^b W) ≅ Hom(F^b G^b W,W) = 0.

Hence G^b W=0, so G^b η is invertible for every X. This proves the implication. Oppositely a uniform stabilization for G proves the reverse implication, and both stabilizations give symmetry. These arguments do not require that F itself be conservative. This also follows from the [quotient-layer argument for an eventual counit](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md).

Let e=Σ_{Ie_j=0} e_j. If eRe is semisimple, the one-step kernel consists precisely of finite sums of shifts of the e_jR in this subset. All cohomology of any F-output is annihilated on the right by Ann_l I. This holds termwise on any projective input because (D I)(Ann_l I)=0. This ideal contains soc(R_R), since I⊂J. No nonzero right projective is annihilated by it: for a summand e_jR take any nonzero x in its right socle and use e_j x=x. Thus no nonzero F-output lies in ker F. It follows that ker F²=ker F and all higher kernels agree with it. The same statement holds on any sequence of perfect iterates without a global dimension assumption.

Over a finite-global-dimension base, eRe semisimple therefore proves the finite-left to finite-right implication. The semisimple terminal corner on the opposite base suffices for the other implication. If both terminal corners are semisimple, both implications follow, with their powers stabilizing at one.

Without global dimension assumptions suppose the indicated terminal corner is semisimple and the left regular dimension of Q_s is finite. Minamoto–Yamaura gives right-perfect F-iterates of the actual cone K=cone(I⊗ᴸ_R DI→DR) and eventual vanishing. They stabilize as above, so FK=0 and H⁰K is projective. This cohomology is D Ann_l I: dualizing the H⁰ evaluation gives the left multiplication map R→End_R(I_R). Thus Ann_l I is an injective left module. Its inclusion in the left regular module splits, so Ann_l I=Rf for an idempotent f as a left direct summand. If I≠0 this is proper and nonzero (it contains a nonzero final radical power). As it is two-sided, fR(1−f)=0. This excludes a strongly connected ordinary quiver: after identifying f up to conjugacy with a sum of primitive idempotents there can be no arrow from that nonempty subset to its nonempty complement.

## A nonvertex second kernel at s=3

Take the path algebra of the following finite acyclic quiver over any field. The displayed arrows are all its arrows, and all listed letters are distinct vertices.

    b → a → u → v → w
    b → t
    x → y → z → t.

Use the right projectives P_i and right injectives I_i, with e_i R e_j spanned by paths i→j. For a path algebra J^s e_j is, as a left module, the direct sum of the Re_i corresponding to paths of length exactly s from i to j: decompose each path by its terminal s-arrow segment. Hence F(P_j)=D(J^s e_j) is the corresponding sum of right injectives.

At s=3 this gives F(P_v)=I_b and F(P_w)=I_a. The arrow v→w induces P_w→P_v, whose tensor image is the ordinary epimorphism I_a→I_b: on left modules, extension at w of the length-three path b→a→u→v identifies the short inclusion at b into Re_a using b→a. The right injective I_a is the interval at b→a, and I_b=S_b. The kernel is S_a. The minimal resolution 0→P_w→P_v→S_v→0 therefore gives F(S_v)=S_a[1]. Both P_a and P_u are killed since neither endpoint has an incoming path of length three, so the resolution 0→P_u→P_a→S_a→0 gives F(S_a)=0.

On the other hand the resolution of S_b has first projective P_a⊕P_t and degree-zero term P_b. Of these F(P_t)=I_x and the others vanish. Consequently F(I_b)=I_x[1]≠0. The preceding epimorphism triangle I_a→I_b with kernel S_a now gives F(I_a)≅F(I_b). Thus F²(S_v)=0 but both F²(P_v) and F²(P_w) are nonzero. A thick hull of an original subset of indecomposable projectives consists exactly of the perfect objects with minimal models using only that subset. Since the minimal model of S_v needs P_v and P_w, ker F² cannot be any such hull.

The same construction works for every s≥3. Take a chain b=v_0→a=v_1→v_2→⋯→v_s→v_(s+1), write v=v_s and w=v_(s+1), add b→t, and give t an independent incoming chain of length exactly s from x. Use the same maps at v,w and b. The only change is that the resolution of S_a uses P_a and P_{v_2}; the latter has longest incoming path length 2<s and is killed. This proof uses interval modules on a tree and works over any field. The quiver is hereditary, so the example concerns kernels, not a failure of Gorenstein symmetry.
