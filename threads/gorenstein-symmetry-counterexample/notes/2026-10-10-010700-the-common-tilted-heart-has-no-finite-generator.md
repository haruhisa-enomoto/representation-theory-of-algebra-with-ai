# The N_F torsion class has no finite generator

Date: 2026-10-10T01:07:00+09:00
Agent: /root/regular_ext_construction; record assembled by /root
Status: `proved/agent`, using the literature statements and finite computation
specified below. Not independently audited or owner-checked.

The torsion class T=Tors_A(N_F) in the Liu–Shen 25-dimensional algebra is
not functorially finite. Consequently the backward HRS heart
H=<T^perp_0,T[-1]> has no finite projective generator. This decides the
finite-generation gap for this particular common heart; it neither
invalidates its derived realization equivalence nor excludes other hearts.

## 1. Fixed input and the small computation

Use the existing rational A25 representation convention, with vertices
1→2→3, four arrows a_1,...,a_4:1→2 and five arrows 2→3. All relations have
length two. The modules in the campaign are represented in QPA as row-action
right modules; transport to the paper's equivalent left-module convention
does not change the argument.

The cotilting strand materialized

    N_F = S_A^(-1)(F)[2],       dimvec N_F=(4,12,33).

Its complete rational arrow matrices are `negative.F` in
the `higher_serre_modules.json` member of `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`, SHA256
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
This note uses that materialization as input, with its original provenance;
it does not independently recompute the inverse Serre module.

Delete sink vertex3. The quotient B=A/Ae_3A is the hereditary path algebra
of the four-arrow Kronecker quiver 1→2. The quotient functor q replaces a
representation (V_1,V_2,V_3) by (V_1,V_2,0), retaining all a_i maps.
It is exact and has a natural epimorphism Id→q. In particular

    M=qN_F,       dimvec M=(4,12).

The standalone exact program `experiments/gorenstein-symmetry-counterexample/check_liu_shen_nf_sink_quotient_brick.py` embeds precisely
the first four arrow matrices from the source bundle. It constructs only
this 16-dimensional B-module and computes its endomorphism space by QPA.
It gives

    dim_Q End_B(M)=1.

Since M is nonzero, its identity spans the endomorphism algebra. Thus M is
a brick over Q. The hereditary Euler form gives

    χ_B(M,M)=4²+12²−4·4·12=−32,
    dim_Q Ext¹_B(M,M)=1−(−32)=33.

The second number is deduced from the Euler form, not claimed as a separate
resolution computation. No resolution of N_F and no HRS generator search
is allocated here.

## 2. A negative-Euler brick obstruction

Let B be a finite-dimensional hereditary algebra over a field k, and let M
be a brick such that χ_B(M,M)<0. Then Tors_B(M) is not functorially finite.

Proof. Suppose that Tors_B(M) is functorially finite. In the terminology of
Asai, the one-element semibrick {M} is left finite. Its filtration category

    W=Filt(M)

is wide, and is equivalent as an exact abelian category to the module
category of a finite-dimensional algebra. These are Asai's
`sbrick_wide`, `sttilt_fsbrick`, and `wide_B`, with precise locators below.
In particular W has a nonzero projective generator P. For some integer
n>0, a filtration of P gives [P]=n[M] in K_0(mod B).

Because W is extension closed, every ambient extension of P by M lies in
W. Its splitting in W therefore gives Ext¹_B(P,M)=0. Since B is hereditary,

    0 ≤ dim_k Hom_B(P,M)
      = χ_B(P,M)
      = n χ_B(M,M) < 0,

a contradiction. This proof is valid over Q; no algebraic closure, root
classification, or additional brick–τ-rigid correspondence is needed. ∎

The strict negativity suffices here. No assertion about all nonrigid bricks
over arbitrary algebras is made.

## 3. Exact sink deletion descends a torsion generator

Regard mod B as the full subcategory of mod A supported on vertices1,2.
For every finite A-module U,

    Tors_A(U) ∩ mod B = Tors_B(qU).                         (1)

Indeed qU is a quotient of U. Inflation from B to A preserves extensions
and quotients, so the right side lies in the left side. Conversely q is
exact and preserves quotients. Applying it to a finite filtration by
quotients of finite sums of U sends every object of Tors_A(U) into
Tors_B(qU). For an object already in mod B this is the object itself.

If Tors_A(U)=Fac_A(V) for some finite module V, then (1) implies

    Tors_B(qU)=Fac_B(qV).                                  (2)

For the nontrivial inclusion, every epimorphism V^r→X with X in mod B
factors through (qV)^r→X. The reverse inclusion follows because qV is
already in the left side of (1).

A torsion class is functorially finite exactly when it is Fac of a finite
module; use AIR's proposition `basics`, cited below. Hence functorial
finiteness of Tors_A(U) would imply that of Tors_B(qU).

Apply this with U=N_F. Section1 gives a brick M=qN_F with χ(M,M)=−32;
section2 contradicts the conclusion of (2). Therefore

    Tors_A(N_F) is not functorially finite,
    Tors_A(N_F) ≠ Fac_A(V) for every finite A-module V.      (3)

This is stronger than merely observing that N_F itself is not τ-rigid.
The earlier computation Hom(N_F,τN_F)=33 is compatible with (3), but is
not used in this proof.

## 4. The backward HRS heart cannot have a finite generator

Put F=T^perp_0 and H=<F,T[-1]>. Every object of H has standard cohomology
only in degrees0,1, with H^0 in F and H^1 in T.

Suppose that an object G of H were a finite generator in the sense that
every object were a quotient in H of a finite direct sum of copies of G.
For any T_0 in T, choose an epimorphism G^r→T_0[-1] in H and let K be its
kernel. The associated triangle and H²(K)=0 give a surjection in mod A

    H¹(G)^r → T_0.

Since H¹(G) belongs to T, this implies T=Fac_A(H¹(G)), contrary to (3).
Thus H has no such generator, in particular no finite projective
generator and no realization as mod Λ for an ordinary finite-dimensional
algebra Λ.

This concerns the heart itself. It does not contradict the cotilting
strand's already established HRS realization equivalence
Db(H)≃Db(A). Nor does it rule out an alternative torsion pair placing the
same finite collection of objects into an algebraic heart.

## 5. Literature and method provenance

Sota Asai, *Semibricks*, arXiv:1610.05860v5. Local source
`references/items/arxiv/1610.05860v5/source/arxiv-source.tex`:

- Lines620–628 specify an arbitrary field and finite-dimensional right
  modules, so the required statements apply over Q.
- Lines801–819, theorem `sttilt_fsbrick`, give the correspondence between
  support τ-tilting modules and left-finite semibricks.
- Lines1980–2009, proposition `sbrick_wide`, identify Filt of a semibrick
  with its wide category and preserve left finiteness.
- Lines2096–2105, theorem `wide_B`, identify this wide category with
  mod B'/<e> for a finite-dimensional endomorphism algebra B'. This is
  the projective-generator input in section2.
- Lines4030–4076, example `MS_ex`, already use a sink quotient to a
  Kronecker algebra to obstruct left finiteness. The present quotient
  strategy follows this method; the negative-Euler proof above supplies
  the needed wild four-arrow endpoint without a tube classification.

Takahide Adachi, Osamu Iyama, Idun Reiten, *τ-tilting theory*,
arXiv:1210.1036v4. Local source
`references/items/arxiv/1210.1036v4/source/TAUTILTING5.tex`,
lines389–403, proposition `basics`, explicitly equates a torsion class's
functorial finiteness and its being Fac of a finite module, citing its
Auslander–Smalø/Hoshino/Smalø predecessors.

The A25 module, common-heart placement, and derived realization equivalence
are inputs from `/root/cotilting_construction`, recorded in
[the changed-projector construction](2026-10-10-010700-changed-projectors-and-an-ordinary-coupled-block.md),
sections7–8. The separate categorical exclusion of the concrete projector
word in its section9 is not needed here.

## 6. Computational scope and replay

Engine: `qpa-rust`0.1.0 through `import qpa`; field Q; exact numerator and
denominator inputs; row-action right modules. The session's QPA preflight
passed. The program imports no experiment module and needs no external
module-data file at replay: its four matrices are embedded.

Run from the repository root:

```sh
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_nf_sink_quotient_brick.py --output .research-scratch/gorenstein-symmetry-counterexample/changed-projectors-replay/nf_sink_quotient_brick.json
```

It checks the dimension vector, computes the full endomorphism basis, and
checks the nonzero identity. JSON contains the four rational arrow matrices
and both vertex matrices of the endomorphism basis, as well as the exact
Euler calculation and original source-bundle hash.

- Program:4977bytes; SHA256
  `e2927515e3a46a1dbb615dd897873dabe2afcf4211ee9abc891b06d1487fc51d`.
- Output:19294bytes; SHA256
  `8029c84cef56833364bc966f9eaacb5e634a1dcc323fae52f16cbc8f339615de`.

The verified computational scope is precisely this one rational
16-dimensional module's construction and endomorphism space. The
non-finiteness statement is the categorical argument above, not a bounded
τ-tilting census.

Durable local output: `data/gorenstein-symmetry-counterexample/liu_shen_nf_sink_quotient_brick.json`. Its [manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-nf-heart-tests.md) records the input correspondence and replay scope.
