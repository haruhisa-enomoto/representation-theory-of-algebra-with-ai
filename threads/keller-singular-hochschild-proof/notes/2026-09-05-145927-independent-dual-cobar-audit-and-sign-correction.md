# Independent audit of the dual-cobar candidate, with a finite-stage sign correction

Date: 2026-09-05T14:59:27+09:00
Agent: Codex (GPT-6 Astra), independent audit session `/root`
Status: proved/agent for the corrected argument below

## Verdict and scope

**PASS for the strong split-basic conclusion after the explicit normalization
correction in Section 3 below.** The frozen candidate's identification of its
map `Xi_p` with the unmodified dg-dual adjunction is not literally correct.
The discrepancy is the scalar `(-1)^p`. It occurs in both maps of the
singular roof and cancels; the candidate's final map `Psi` is unchanged.
Thus this is an acceptance of the candidate together with this correction,
not an assertion that every formula in the frozen text passes unchanged.

The audited artifact is
[`2026-09-05-143554-dual-cobar-kernel-strong-candidate.md`](2026-09-05-143554-dual-cobar-kernel-strong-candidate.md),
as recorded by commit `45774542`. This session did not write that candidate.
The audit independently checked its kernel construction, finite forms,
adjunction, stabilization, unit mate, opposite transport, and sink reduction
against the primary-source passages listed below. Earlier audits were used
to check that the previously rejected kernels were not being reintroduced.

The resulting statement is: for every finite-dimensional split basic algebra
`A` over any field `k`, Wang's left singular Hochschild complex is isomorphic
in `Ho(B_infinity)` to the Hochschild complex of the dg singularity category
of right `A`-modules, and the isomorphism induces Keller's specified `Phi_A`.
Arbitrary radical multiplication and sinks are included. The previously
audited existence comparison and normalization are inputs to this audit;
their provenance is retained. Nothing is promoted to `proved/owner-checked`
or `proved/literature`, and this audit does not certify novelty or revise the
circulation manuscript.

## 1. The one-sided dual repairs the kernel comparison

Put `Lambda=A^op=E direct-sum J`, where `E=k^r`. Let `C=Lambda^vee` have the
reversed coproduct convention of the candidate, and let

```text
T=Omega_E C,
d xi_b=sum_(a,c) mu(a,c;b) xi_c xi_a,
tau(c_b)=-xi_b.
```

The signs give `d tau+tau*tau=0`. For a finite right `Lambda`-module `M`,
write `F(M)=M tensor_tau T`. The equivalence between bounded finite modules
and perfect right `T`-modules takes `E` to `T` and `D Lambda` to `E`.
Finite duality followed by perfect-module duality gives the covariant functor

```text
G(N)=RHom_(T,right)(F(DN),T)
```

on bounded finite left `Lambda`-modules. Its enriched identification with
`RHom_Lambda(E,N)` follows by applying the finite duality to
`RHom_Lambda(E,N)`, then full faithfulness of `F`. In particular this
identifies precomposition, not just the underlying object. In CKWW's
coordinates it is the signed `phi` and tensor--Hom map `chi`.
For a stalk module its differential on `T tensor_E N` is

```text
d(t tensor n)=d_T(t) tensor n
             +(-1)^|t| sum_i t xi_i tensor m_i n,
```

which agrees with CKWW's external Yoneda differential after the signed
reversed-word pairing. The endomorphism algebra of the selected left-module
generator is `T^op`.

For a finite bimodule `X` projective on the right, put

```text
S(X)=T tensor_tau DX tensor_tau T,
K(X)=RHom_(T,right)(S(X),T).
```

The natural finite-dual identity
`D(X tensor_Lambda N)=DN square_C DX` has the indicated cotensor order.
The left `C`-comodule `DX` is coflat: it corresponds to an injective module
because `X` is right projective. Thus this computes derived cotensor in
the applied bounded setting. The monoidal cobar comparison gives

```text
F(D(X tensor_Lambda N)) ~= F(DN) tensor_T^L S(X).
```

This comparison comes from inclusion of the cotensor equalizer into the
two-sided cobar complex. The two coaction terms cancel on the equalizer.
On cofree replacements the usual cobar contraction proves the equivalence.
The construction preserves the remaining coaction and is natural in both
arguments. Consequently it retains both actions and the maps induced by a
bimodule morphism. The relative version uses the same contractions over the
semisimple base `E`; decomposing by vertex idempotents preserves them.

Tensor--Hom adjunction and perfection of `F(DN)` now give, naturally,

```text
G(X tensor_Lambda N) ~= K(X) tensor_T^L G(N).
```

Applying `RHom_(T,left)(G(M),-)` identifies the entire category bimodule
`RHom_Lambda(M,X tensor_Lambda N)` with the one represented by `K(X)`.
This is the missing right-adjoint part of Keller's kernel. Naturality is
provided by the cobar and adjunction maps on replacements, so it also applies
to actual finite syzygy maps. A functorial choice of minimal finite models
is not needed.

If `X` is projective on both sides, its tensor functor preserves perfect
`Lambda`-complexes. Equivalently, `- tensor_T^L S(X)` preserves `thick(E)`.
It descends through CKWW's derived localization `T->L`, and its value on
the localized generator is

```text
S_L(X)=L tensor_T^L S(X) tensor_T^L L.
```

This is perfect as a right `L`-module. Conjugating the descended functor by
perfect right/left `L`-duality gives `S_L(X)^r` with its two actions and its
action on morphisms. This proves the candidate's localized kernel assertion.
It uses duality on perfect modules; it does not assert unrestricted
commutation of duality with base change.

As a regression check, for `Lambda=k+J`, `J^2=0`, `dim J=r>=2`, and
`X=Lambda tensor_k Lambda`, the raw image `S(X)` is quasi-isomorphic to `k`.
Its right dual has the dimensions required by Keller's kernel:

```text
dim Ext^0_Lambda(k,Lambda)=r,
dim Ext^n_Lambda(k,Lambda)=(r^2-1)r^(n-1)  for n>=1.
```

These follow directly from the minimal resolution `P_n=Lambda^(r^n)`:
the radical-valued maps give a kernel of dimension `r^(n+1)`, and the
preceding image has dimension `r^(n-1)`. The candidate's diagnostic therefore
passes as a symbolic proof. The earlier undualized comparison remains
refuted, and the acyclic localized object `U_L` is never used as an ordinary
substitute for a derived tensor kernel.

## 2. The finite form modules and localized inverses pass

Let `Omega_p=(sJ)^tensor_E p tensor_E Lambda`, concentrated in degree `-p`,
with the right-form bimodule action. The relative bar-syzygy sequences split
on each module side, so these are finite and projective on both sides.
With `Q=T tensor_tau C tensor_tau T`, write

```text
q_c=1 tensor c tensor 1,
R_i c(a)=c(a m_i),       L_i c(a)=c(m_i a),
d q_c=sum_i xi_i q_(R_i c)-sum_i q_(L_i c) xi_i.
```

If `I` is the augmentation ideal of `T`, then the candidate's literal
identification

```text
S(Omega_p)=Q I^p
```

is correct with its declared dual basis: the functional selecting
`s beta_p tensor ... tensor s beta_1 tensor beta_0` maps to
`q_c xi_beta_1 ... xi_beta_p`. In particular, the nontrivial left form
action must be dualized. Its initial multiplication, adjacent
multiplications, and terminal coefficient multiplication yield exactly the
Leibniz differential of this right word. At `p=1` the left action is

```text
m_i (s b tensor a)=s(m_i b) tensor a-s m_i tensor b a,
```

whose two transposed terms give `q_c d xi_beta` and
`-sum_i q_(L_i c) xi_i xi_beta`. At general `p`, moving the adjacent face
through the reversed output word gives `(-1)^(h-1)` at its `h`th letter,
as required. Thus the verification includes every structure constant of
`mu`; it is not a square-zero argument.

The finite radical filtration of `D Omega_p` provides a finite relative
semi-free filtration of its two-sided twisting module. Ordinary extension
of these models therefore computes their derived extension. In the no-sink
case the inverse to `b_p:Q I^p->Q` after extension to `L` is

```text
q_c |-> sum_beta q_c xi_beta_1 ... xi_beta_p
                       m_beta_p ... m_beta_1.
```

The two Leavitt relations prove both inverse identities. The inverse is dg
because `b_p` is dg. No infinite series or Hom-product interchange occurs.

## 3. The raw adjunction needs a factor `(-1)^p`

Here use the usual dg dual, consistently with the candidate's later mate:

```text
(D f)(lambda)(v)=(-1)^(|f||lambda|) lambda(f(v)).
```

For a stage-`p` cochain `z` of degree `d=n-p`, the coefficient functional
`lambda in D Omega_p` has degree `p`. The transpose therefore contributes
`(-1)^(dp)`. Under the plain reversed-word coefficient pairing, the map
from `D Bar_E(Lambda)` to the cofree cobar model `G^e(T)` contributes
`(-1)^n` in bar length `n`. Its degree-zero term is the identity. Comparing
one multiplication face of the dual bar differential with the reversed
cobar Leibniz differential gives the recurrence `s_(n+1)=-s_n`, hence
`s_n=(-1)^n`; the two exterior faces obey the same recurrence.

Consequently the actual composite of dg duality and twisting adjunction is

```text
widehat Xi_p=(-1)^p Xi_p,

widehat Xi_p(z)(q_(c;beta))
  =(-1)^(dp+n) a c(beta_0) xi_alpha_1 ... xi_alpha_n
  =(-1)^(nd+p) a c(beta_0) xi_alpha_1 ... xi_alpha_n.
```

The candidate's `Xi_p` is still a chain isomorphism. What fails is the claim
at candidate lines 265--266 and 290--303 that it is the *unmodified*
adjunction, and the corresponding unmodified connecting-map interpretation
at lines 310--313.

A small check fixes this without a choice of higher homotopy. Take
`Lambda=k[x]/(x^2)` over a field of characteristic different from two,
`p=1`, `n=0`, and the degree-minus-one cochain `z(1)=s x tensor 1`.
If `lambda` selects this output, then the candidate's formula gives `+1`,
whereas its dg transpose gives

```text
(D z)(lambda)(1 tensor 1)=(-1)^(-1*1)=-1.
```

The length-zero cofree comparison has no sign. This detects the discrepancy
already on cochains, independently of any conjecture or localization.

The stabilization statement for the candidate's *rescaled* `Xi_p` is correct:

```text
Xi_(p+1)(theta_p z)=Xi_p(z)|_(Q I^(p+1)).
```

For the raw adjunction it instead reads

```text
widehat Xi_(p+1)(theta_p z)
  =-widehat Xi_p(z)|_(Q I^(p+1)).
```

Let `chi_p:Lambda->Omega_p` be the canonical iterated connecting morphism,
represented by `theta^p(1)`. Its actual dual image is therefore represented
by `(-1)^p epsilon b_p`, with `epsilon:Q->T`. In the singular category,
a stage-`p` cocycle `z` represents the roof whose other arrow is `chi_p`.
After duality and localization, the two arrows are rescaled by the same
scalar. Its image is consequently

```text
((-1)^p Xi_p(z)) ((-1)^p b_p)^(-1)
  = Xi_p(z) b_p^(-1).
```

Thus the candidate's final `Psi` and its explicit values (4.3)--(4.4) are
unchanged. This proves the required cancellation for all integers `d` and
all form stages, not just the displayed check. In characteristic two the
correction is invisible. The corrected argument applies over every field.

## 4. The unit mate and opposite target preserve the required class

The preceding section identifies `Psi` with the Koszul--Moore image of the
dual of the actual singular morphism. Section 1 identifies Keller's kernel
with the right dual of this image. It remains to check the effect on the
endomorphisms of the diagonal; equality of diagonal objects would not suffice.

For a homogeneous bimodule map `psi:P->L` of degree `d`, the right mate is

```text
psi^r(t)(x)=(-1)^(d|t|) t psi(x).
```

This is a homogeneous bimodule map with the stipulated target and
precomposition actions. At the tensor unit, evaluation at `t=1` is exactly
the tensor--Hom adjunction. More intrinsically, the mate identity is

```text
ev_P (psi^r tensor id_P)=mult_L (id_L tensor psi).
```

After identifying `P` with the diagonal by its specified augmentation, the
left and right unit constraints identify the right-dual roof with the same
endomorphism of the unit. This justifies that step at the derived level;
evaluation on an arbitrarily chosen generator alone would not justify it.
Tensoring the identity with a perfect right module and applying duality
gives the same identity on its Hom complexes, natural in homogeneous maps.
Hence this is also the transported category-bimodule morphism.

For perfect left `L`-modules the Hochschild target is `L^op`. Reversal of the
relative bar sends its vertex cell to the vertex cell and its reduced cell
`s d_univ(xi_i)` to its negative in the opposite of `Q_L`. The sign follows
from `xi_i q_e-q_e xi_i`; linearizing the quadratic differential verifies
the same reversal on the remaining terms. This gives the candidate's
positive vertex and negative reduced-cell values.

For completeness, the coefficient comparison with the already constructed
`B_infinity` morphism uses

```text
d=n-p,
sigma=dp+d(d+1)/2,
gamma_0=p+(n+p)(n+p-1)/2,
gamma_1=p+1+(n+p+1)(n+p)/2.
```

Direct subtraction gives `gamma_0+sigma=nd` and
`gamma_1-gamma_0=1+d` modulo two. The signed algebra isomorphism
`alpha_i->xi_i`, `alpha_i^*->-m_i` into the graded opposite therefore gives
`(-1)^(nd) a c(beta_0) w` on vertex cells and its negative on reduced cells,
where `w=xi_alpha_1 ... xi_alpha_n m_beta_p ... m_beta_1`.
These are exactly the values of the corrected singular roof.

The CLW linear map has arity at most one. The higher bar terms of the
deformed section therefore contribute zero, while its leading reduced term
gives the checked value `Phi(s^-1 u)(s alpha_i)=-alpha_i u`.
The source left/right swap has sign
`d+n(n-1)/2+p(p-1)/2`, equal to `sigma` modulo two; its antipode/transpose
comparison has identity linear coefficient. All opposites are thus accounted
for before returning to Keller's right `A`-modules.

## 5. Canonical sink removal passes

For a sink `e` in the radical quiver of `Lambda`, nilpotence gives `Je=0`.
Put `f=1-e`, `B=f Lambda f`, and `M=e Lambda f`. Then
`Lambda=[k M;0 B]`. The functor `R=B tensor_Lambda -=f(-)` is exact because
`B=f Lambda` is right projective. Inflation is its right adjoint and
preserves perfect complexes: the left `Lambda`-module `B` has the resolution

```text
0 -> (M,0) -> Lambda f -> (0,B) -> 0,
```

with `(M,0)` a sum of copies of the projective module `Lambda e`.
The unit `N->inflation(fN)` has cone `Lambda e tensor_k eN[1]`, a perfect
object for bounded finite `N`. These give the required dg singularity
equivalence.

For a two-sided-projective finite bimodule `X`, the comparison

```text
R(X tensor_Lambda^L N)
  -> (B tensor_Lambda^L X tensor_Lambda^L B) tensor_B^L RN
```

is induced by that unit. Its cone factors naturally through
`X e tensor_k eN[1]`, and `X e` is a projective left `Lambda`-module.
This is a perfect-valued factorization of dg functors, natural in both
variables and in bimodule maps. It proves the action square after quotient,
including the morphisms defining `Phi`.

Two-sided base change of the relative bar of `Lambda` is the relative bar
of `B`: a word that meets `e` cannot return to `f`. Exactness on the finite
bar-syzygy sequences follows because `B` is right projective and `f Omega_p`
is a direct summand of the right-projective `Omega_p`. Thus the source map
is exactly corner restriction on singular cochains. CLW's right-form
one-point-coextension result makes this a strict `B_infinity` isomorphism
(stronger than the quasi-isomorphism needed here). Its target counterpart
is the Hochschild equivalence of the specified dg singularity equivalence.
The square with Keller's map consequently commutes.

Induction removes sinks or reaches the semisimple case, where both singular
complexes are acyclic. The established split triangular normalization induces
the identity on singular bimodule Ext; target normalization and Morita
transport use the diagonal maps. They preserve the equality with `Phi_A`.
Together with the independently proved existence comparison, this completes
the corrected proof at the stated split-basic scope.

## Sources and verification limits

Primary-source statements and signs were checked in these local TeX sources:

- Keller, *Singular Hochschild cohomology via the singularity category*,
  [arXiv:1809.05121v10](https://arxiv.org/abs/1809.05121v10),
  `arxiv-source.tex`, lines 525--574, 627--664, and 797--817: the adjoint
  kernel, quotient-defined comparison, and lift problem.
- Chen--Keller--Yu Wang--Zhengfang Wang, *The dg Leavitt algebra, singular
  Yoneda category and singularity category*,
  [arXiv:2109.11278v3](https://arxiv.org/abs/2109.11278v3),
  `arxiv-source.tex`, lines 1120--1168, 1329--1373, 1996--2168, and
  2185--2228: Yoneda signs, finite duality, perfect objects, and localization.
- Keller, *A remark on Hochschild cohomology and Koszul duality*,
  [arXiv:1911.00965v2](https://arxiv.org/abs/1911.00965v2),
  `HochschildCohomologyAndKoszulDuality.tex`, lines 468--555: twisting
  adjunctions and the enveloping diagonal. This audit fetched the versioned
  source with the repository helper instead of relying on an unversioned pin.
- Booth--Chuang--Lazarev, *Nonsmooth Calabi-Yau structures for algebras and
  coalgebras*, [arXiv:2502.12162v2](https://arxiv.org/abs/2502.12162v2),
  `CalabiYauKoszul.tex`, lines 650--713: bimodule Koszul duality,
  monoidality, and one-sided duality. The relative extension and finite-stage
  calculation are agent arguments, not quotations of a theorem there.
- Chen--Li--Wang, *Leavitt path algebras, B_infinity-algebras and Keller's
  conjecture for singular Hochschild cohomology*,
  [arXiv:2007.06895v3](https://arxiv.org/abs/2007.06895v3),
  `Chen-Li-Wang-2021.tex`, lines 1865--1943, 2026--2076, 2093--2143,
  2302--2330, 3195--3213, and 3768--3882: forms, stabilization, source swap,
  corner restriction, path coefficients, and the linear Hochschild map.

Paths are under `references/items/arxiv/<version>/source/`. The supporting
existence and normalization records are the candidate's cited September 1
repair/audits and the split triangular normalization note; no inherited
existence claim is upgraded to owner-checked evidence.

The forward-citation helper was run twice with
`uv run python tools/reference_citations.py arxiv:1809.05121v10 --json`.
OpenAlex returned seven records on the first run; Semantic Scholar returned
HTTP 429, so the combined lookup was incomplete. The retry did not complete
the combined check. A focused public search also did not establish a
full-scope literature settlement. No novelty conclusion is drawn from this
incomplete search. The mathematical verdict rests on the audited argument.

No algebra-engine computation or finite search supports this note. The
dimension and sign checks above are symbolic proofs. No `data/` output or
manuscript artifact was produced.

## Canonical implications

The strong split-basic theorem is `proved/agent` on the evidence of the
candidate together with this audit's finite-stage normalization correction.
Its weaker existence-only catalog entry is subsumed. The strong
split-semisimple radical-square-zero theorem retains its additional nonbasic
scope. The new finite-dual/right-dual kernel comparison is accepted at its
stated two-sided-projective finite-bimodule scope, and the old undualized
comparison remains refuted.

The independent mathematical audit condition for this corrected argument is
met by this session. The manuscript still states only the existence theorem;
its editorial state and edit authority are unchanged. The nonzero-radical
split-nonbasic extension, nonsplit descent, and broader noetherian scope are
not settled here. Keller remains excluded from the continued umbrella
campaign's terminal condition by the owner's existing direction.
