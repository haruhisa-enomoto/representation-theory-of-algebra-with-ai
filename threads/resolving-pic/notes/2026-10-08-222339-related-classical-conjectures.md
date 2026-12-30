# Classical connections: simple-minded systems, quasi-generators and completion

Date: 2026-10-08T22:23:39+09:00
Agent: /root

The owner requested interesting known or natural conjectures related to
resolving counting and dualizing dimension symmetry. This note records
additional connections, without opening a campaign or claiming novelty.
New deductions have status proved/agent, without independent audit or owner
check. The cited published definitions and reformulations have the source
scope specified below. Earlier agent results retain their original provenance.

Fix a field k and finite-dimensional k-algebras, using finite left modules.
Write Cnt for universal resolving PIC, Dsym for universal dualizing dimension
symmetry, and Frob for the common Frobenius assertion. The exact categories
in Dsym and Frob are skeletally small, Hom-finite, idempotent-complete,
k-linear and dualizing, with finite exact projective generator P and
injective cogenerator I. A good Wakamatsu module means a core of a complete
hereditary cotorsion pair in finite modules, as in resolving-pic:3.

## Simple-minded systems give an incoming counting implication

Koenig and Liu ask whether every simple-minded system has as many members
as there are nonprojective simple modules. See
[Simple-minded systems in stable module categories, arXiv:1009.1427v1](https://arxiv.org/abs/1009.1427v1),
the concluding question labelled `cardinality` in the source. This is a
published question; this note is not an exhaustive current-status audit.

For the following deduction take k algebraically closed. In the stable
category of a self-injective algebra, a simple-minded system is a finite
orthogonal family of stable bricks generating by extensions and summands.
The ordinary simple modules form such a system when none is projective.
Triangle equivalences preserve these properties.

If T is good over A, put B=End_A(T)^op. Chen–Wei's equivalence, already
used in resolving-pic:5, gives

```text
stmod(A ⋉ DA) ≃ stmod(B ⋉ DB).
```

Both algebras are symmetric, without projective simple modules. The images
of the s(A) simple modules on the left form a simple-minded system on the
right. The cardinality assertion for B ⋉ DB therefore gives
s(A)=s(B)=|T|. Consequently even the restriction of the Koenig–Liu question
to symmetric trivial extensions implies Cnt. No converse is established:
we do not realize an arbitrary simple-minded system by a good module.

## Good quasi-generators are equivalent to dimension symmetry

Cruz defines an n-quasi-generator by a shortest exact sequence

```text
0 → A → T_0 → T_1 → ... → T_n → 0,
T_i in add T,
```

which remains exact under Hom_A(-,T). His quasi-generator conjecture asks
that a self-orthogonal n-quasi-generator have pd_A T≤n. See
[Higher Morita–Tachikawa correspondence, BLMS 56 (2024), 2647–2660](https://doi.org/10.1112/blms.13090).
The definition and conjecture are also present in
[arXiv:2304.01370v1](https://arxiv.org/abs/2304.01370v1).
For the published equivalence with unrestricted WTC, use the published
version, Propositions 4.4–4.5 and Corollary 4.6, rather than v1; the source
audit is in the homological-implications note of 2026-07-21.

Consider the following restriction, universally over our fixed field:

> If a good Wakamatsu module T admits such a proper add T-coresolution of A
> of length n, then pd_A T≤n.

Using a length bound instead of minimal length gives the same assertion.
This restricted quasi-generator conjecture is equivalent to Dsym.

Proof of Dsym ⇒ the restriction. Choose a complete hereditary pair (C,V)
with core add T. Then C is a dualizing exact category with generators A,T.
Every kernel in the displayed finite coresolution belongs to C, working
backwards from T_n and using the resolving property. Thus id_C A≤n.
Dsym gives pd_C T finite. The equality theorem in resolving-pic:12 gives
pd_C T=id_C A≤n. Projective dimensions in the resolving category agree
with ambient projective dimensions, proving pd_A T≤n.

Conversely, let E be as above and suppose pd_E I=n<infinity. In E^op the
projective generator is I and the injective cogenerator is P. A length-n
P-resolution of I in E becomes a length-n P-coresolution of I in E^op.
The exact Morita embedding of E^op sends I to the regular module over
R=End_(E^op)(I)^op=End_E(I), and sends P to a good module U. The resulting
add U-coresolution of R is Hom_R(-,U)-exact, since P is injective in E^op.
The restricted assertion gives pd_R U≤n. Exact Morita transport gives
id_E P=pd_(E^op) P≤n. Applying the same argument to E^op proves the reverse
finiteness implication, hence Dsym.

The n=0 case says that every good Wakamatsu generator is projective,
which is exactly Frob. Thus this is a higher-dimensional module formulation
whose degree-zero case is the common consequence of counting and symmetry.
It must not be confused with the unrestricted quasi-generator conjecture:
goodness, hence finite-module approximation theory, is essential here.

## Gorenstein symmetry as symmetry of Auslander–Reiten triangles

Zheng and Huang, [Auslander–Reiten Triangles in Homotopy Categories,
arXiv:1511.08964v1](https://arxiv.org/abs/1511.08964v1), Theorem 4.4 and
Remark 4.5, record the equivalence between ordinary Gorenstein symmetry
and the assertion

```text
K^b(proj A) has right AR triangles iff it has left AR triangles.
```

Their Theorem 4.4 credits Happel, Section 3.4, for the relevant one-sided
criterion; Remark 4.5 uses the Nakayama equivalence from bounded projective
complexes to bounded injective complexes. The source uses right modules;
the two-sided equivalence is unchanged by the left-module convention.
The exact statement was checked in local TeX lines 329–390.

Thus Dsym implies this symmetry of almost split triangles. This is a known
reformulation of ordinary Gorenstein symmetry, not a proof that the full
dualizing exact-category Dsym is equivalent to it.

## The missing completion assertion has a silting formulation

Let K assert that every finite-pd good Wakamatsu module has a classical
tilting-module completion. Resolving-pic:11 gives Dsym iff Frob and K.

The existing agent theorem
[Wakamatsu silting completions reduce to module completions](../../homological-implications/notes/2026-09-17-140227-wakamatsu-silting-completions-reduce-to-module-completions.md)
shows that for finite-pd Wakamatsu modules, a silting-complex completion
exists exactly when a classical tilting-module completion exists. This
note uses that theorem with its original proved/agent provenance and does
not independently audit it. Its right-module formulation applies to left
modules by replacing the algebra by its opposite.

Consequently K is equivalently:

> Every finite-pd good Wakamatsu module, viewed as a perfect presilting
> object, is a summand of a silting object in K^b(proj A).

Here presilting means Hom(S,S[i])=0 for all i>0; silting additionally means
thick(S)=K^b(proj A). No general completion theorem for arbitrary presilting
objects is asserted. Under Cnt, which implies Frob, this restricted silting
completion assertion is equivalent to Dsym. Thus it identifies an actual
missing implication rather than merely another consequence of symmetry.

## A Tachikawa I specialization of the common consequence

Frob already gives ARC under the approximation hypotheses of
resolving-pic:10. Substitute M=DA. Since DA is injective,
Ext_A^{>0}(DA,DA)=0 and ^perp(A⊕DA)=^perp A. Hence Frob implies:

```text
Ext_A^{>0}(DA,A)=0,
and either res(DA) or ^perp A is contravariantly finite
    ⇒ DA is projective ⇒ A is self-injective.
```

For the last implication, the indecomposable injectives are all projective;
there are s(A) of each type, so the two additive categories coincide.
This is an approximation-restricted version of Tachikawa I. Both Cnt and
Dsym imply it. It does not imply unrestricted Tachikawa I or unrestricted
ARC, and no converse to this restricted consequence has been proved.

## Canonical implications

Strengthen resolving-pic:5 by the incoming simple-minded-system assertion,
resolving-pic:9 by the good quasi-generator equivalent, and resolving-pic:11
by the inherited silting-completion formulation. Update the framework and
ledger with this map. The AR-triangle and Tachikawa statements are recorded
consequences, not new independent catalog nodes. No resolution of Cnt or
Dsym, no full implication between them, and no novelty claim is made.
