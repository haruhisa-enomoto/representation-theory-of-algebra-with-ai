# A counterexample to marked-periodicity recovery

Date: 2026-09-27T16:15:03+09:00
Agent: /root, preserving the constructing proof of /root/paper_candidates

Constructing author: /root/paper_candidates. Argument preserved; artifact pointers
normalized during integration. No lead proof recheck was performed.

Evidence: `proved/agent`. The proof below is complete from the constructing
author's perspective. It has not been independently audited or owner-checked.
The finite rational calculation also has a fixed author-run Singular
certificate; the general parameter and dg arguments are mathematical proofs,
not claims of computational coverage.

## Result and exact target

Booth's formal Conjecture `perconj` in *Singularity categories via the derived
quotient*, arXiv:2003.05439v3, is false. The controlled statement is at
`source/singcats.tex:1303–1305`. Its hypotheses allow any complete local
isolated hypersurface R over an algebraically closed characteristic-zero field,
an MCM R-module M, and A=End_R(R⊕M), with e=id_R, provided A/AeA is Artinian
local. It asserts that the unmarked dg derived quotient determines the stable
derived endomorphism dg algebra with its structure over k[θ,θ⁻¹], |θ|=2.

We give one fixed pair (R,M), hence one fixed ordinary algebra A and idempotent
e, with two inequivalent periodic stable-endomorphism models. Both periodic
structures arise from identity shifts of honest 2-periodic free resolutions
of the same M. Their relative Hochschild cohomology algebras differ. Thus the
failure concerns the intended periodic dg structure, not a notation or shift
convention.

Take k=C, choose any t transcendental over Q, and put

    S = k[[x,y]],
    a = x^7+x^4 y^4+x^2 y^6,       b = y^7,
    f = xa+yb = x^8+y^8+x^5 y^4+x^3 y^6,
    v = 1+t x,                   s = v^(1/2) in 1+(x,y)S,
    g = v f,                    R = S/(f) = S/(g).

The square root is the formal binomial series with constant coefficient1.
Let

    φ = [ x   y ],       ψ = [ a  −y ].
        [−b   a ]           [ b   x ]

Then φψ=ψφ=f I_2. Define M=coker_S(φ), considered as an R-module. Let P be
the matrix factorization with even and odd terms S² and maps

    P^1 --φ--> P^0 --ψ--> P^1.

Let P_s be the factorization of g with maps sφ and sψ. Its cokernel is the
same module M: multiplying φ by the unit s leaves its image unchanged.

Write E_f=End_MF(S,f)(P) and E_g=End_MF(S,g)(P_s), unrolled into Z-graded dg
algebras with their usual degree-two period θ. These algebras have the
following properties:

1. Each is a periodic model for the derived stable endomorphisms of M over R,
   with the identity-shift marking prescribed by Booth.
2. Their underlying k-dg algebras are isomorphic. On degree n the isomorphism
   E_f→E_g is h↦s^n h. It sends θ to vθ.
3. A/AeA≅k[ε]/(ε²), so the Artinian-local hypothesis holds.
4. Their Hochschild cohomology relative to k[θ,θ⁻¹] has degree-zero algebra
   S/(f_x,f_y) and S/(g_x,g_y), respectively. These algebras are not isomorphic.

The last two periodic dg algebras therefore cannot be quasi-isomorphic over
the period ring, although their input derived quotients are identical.

## Source conventions and the dg comparison

The following primary results supply the categorical ingredients. The argument
after these source statements supplies the new construction and obstruction.

Booth's standing field convention is `singcats.tex:291`; Setup `sfsetup` is
at840–842, and the isolated-hypersurface specialization is at1238–1239. No
finite-global-dimension hypothesis is imposed on A in the conjecture. The
periodicity-witness definition is at1216–1219. The model description is
Proposition `periodicend` and Remark `dsgrmk` at1313–1314.

The relevant dg enhancement is explicit in Booth's thesis, arXiv:1911.09626v1,
§6.6, Theorem6.6.4 (`dgmfs`). The local source is filed under the unversioned
directory `references/items/arxiv/1911.09626v1/source/thesis.tex`; its archived
HTTP content-disposition identifies v1. At2444–2466 it defines MF morphisms
by Z-unwinding, and lifts the cokernel equivalence to a quasi-equivalence

    MF(S,w) → D_sg,dg(S/(w)).

Its construction sends a factorization to its left-unwound periodic free
resolution, followed by the ind-system of shifts by2 with the identity
transition maps. Consequently the formal degree-two period of MF maps to the
identity-component periodicity map of that resolution. In particular this
is a dg comparison with the required marking, not merely an equivalence of
homotopy categories. Kalck, arXiv:2108.03292v1, source305–308, independently
states this same dg quasi-equivalence and cites Booth6.6.4. The latter is
corroborating literature, not an independent audit of the construction here.

This interpretation is also the one Booth intended: the thesis introduction
at489–499 and Remark `perconjrmk` at2864 explicitly relate the conjecture to
recovering the Z/2-graded matrix-factorization dg category. Forgetting the
period-ring structure is the usual Z-graded dg enhancement of D_sg.

Dyckerhoff, arXiv:0904.4713v5, provides the other ingredients. In its local
`source/generators3.tex`, §4.1 at839–865 constructs the stabilized residue
field as the Koszul factorization for w=Σx_i w_i. Theorem `generator` at831
and Theorem `equivalence` at1652 establish its generator/Morita property.
The convention at1417–1444 identifies Z/2 dg categories with categories over
k[u,u⁻¹], |u|=2. Theorem `Aformula` at1988–2003 identifies the cohomology
product with the Clifford algebra of the quadratic part of w. Corollary
`jacobi` at2268–2276 and its finite-rank version at2323–2336 identify relative
Hochschild cohomology, as an algebra, with the Jacobian algebra, concentrated
in even parity.

All these matrix-factorization assertions apply over the complete regular
local ring S=C[[x,y]]. The singularity is isolated, as verified below.

## Hypotheses and the two legitimate periodic models

The initial forms of f_x,f_y are 8x^7,8y^7. Since these form a homogeneous
regular sequence, the associated graded Jacobian algebra is

    k[x,y]/(x^7,y^7).

Thus the critical locus of f is supported at the closed point. The same is
true for g because its lowest-degree term is again x^8+y^8. This proves that
R is a complete local isolated hypersurface. In particular it is Gorenstein
and noetherian.

The factorization P is exactly the Koszul factorization of the residue field:
on S⟨e_1,e_2⟩, use contraction by (x,y) plus exterior multiplication by
(a,b). With even basis (1,e_1e_2) and odd basis (e_1,e_2), these are precisely
the displayed matrices ψ and φ. Therefore P is the stabilized residue field.
The cokernel M is MCM, either by the matrix-factorization correspondence or
by its length-one S-free resolution and Auslander–Buchsbaum. Indeed detφ=f
is a nonzerodivisor in S, so φ is injective and pd_S M=1.

For completeness, P_s is also the stabilized residue field for g up to an
isomorphism of matrix factorizations. Let N count exterior degree and let
U multiply Λ^j(S²) by s^j. Since s is a scalar,

    U(s δ_P)U⁻¹ = contraction by (x,y)
                    + exterior multiplication by (s²a,s²b).

This is the Koszul factorization for g=x(s²a)+y(s²b). Hence both P and P_s
are compact generators in their corresponding matrix-factorization categories.

The quadratic parts of f and g vanish. Dyckerhoff's cohomology-product theorem
therefore gives

    H^(Z/2)(E_f) ≅ Λ_k(α,β),

where α,β are odd, and the same statement holds for E_g. Its even part is
k·1⊕k·αβ with (αβ)²=0. Via the dg comparison this is the stable endomorphism
algebra of M. Since quotienting End_R(R⊕M) by maps factoring through the R
summand gives precisely stable End_R(M), we obtain

    A/AeA ≅ k[ε]/(ε²).

The algebra A is finite as an R-module, hence is left and right noetherian.
This verifies all of Booth's hypotheses and keeps the example within
noetherian representation theory.

Reduction modulo f, respectively g, gives the free resolutions

    ··· → R² --ψ--> R² --φ--> R² → M → 0,
    ··· → R² --sψ--> R² --sφ--> R² → M → 0.

They are both 2-periodic; in each case the degree-two map whose repeated
components are identities is its standard periodicity witness. The dg
comparison described above transports the central formal period in E_f or
E_g to exactly this map. This supplies genuine choices of the structure
specified by the conjecture. There is no arbitrary declaration that an
unrelated cohomology unit should serve as a period.

Explicitly, the unrolled algebra E_f has in degree n the S-linear maps of
parity n on S²⊕S², and differential

    d_f(h)=δ_P h−(−1)^n h δ_P.

The analogous differential for E_g is d_g(h)=s d_f(h). Thus

    F_n(h)=s^n h

defines an isomorphism of unmarked Z-graded dg algebras: it preserves products,
the unit, and differentials, since d_g(F_n(h))=s^(n+1)d_f(h)=F_(n+1)(d_f(h)).
The degree-two identity θ maps to s²θ=vθ. This makes the distinction between
the two periodic structures explicit while confirming the identical
unmarked stable-endomorphism type.

As R and M themselves are unchanged, their ordinary pair (A,e) and the derived
quotient A/^L AeA are unchanged. It remains to distinguish the marked outputs.

## A Jacobian deformation obstruction

We prove over Q that, for

    h=x^5 y^4+x^3 y^6,   f=x^8+y^8+h,
    B=Q[[x,y]]/(f_x,f_y),

the column (f,0) is not in the image of Hess(f):B²→B². The calculation then
remains valid over C.

The regular initial sequence 8x^7,8y^7 gives

    gr_m B=Q[x,y]/(x^7,y^7),   dim_Q B=49,   m^13=0.

One can see the associated-graded assertion directly by filtered division:
the only initial syzygies of x^7,y^7 are their Koszul syzygies, so cancellations
raise the order and the successive divisions converge in the complete ring.
In B the exact relations are

    x^7=−h_x/8,   y^7=−h_y/8,   f=−h/8,

the last because x f_x+y f_y=8f+h.

Suppose Hess(f)(a',b')=(f,0) in B. Expand a',b' by total degree using the
standard monomials x^i y^j, 0≤i,j≤6. All the following coefficient comparisons
are in the corresponding associated-graded pieces. The leading diagonal
Hessian entries are 56x^6 and 56y^6; the remaining terms have degree seven.

Degree six forces both constant coefficients to vanish. Degree seven forces
the linear parts to have the form a'_1=A x, b'_1=D y, since the other terms
would give uncancelable x^6y and xy^6, respectively.

After substituting the displayed relations for x^7,y^7, the degree-eight
contributions arising from x^5y^4 in h have coefficients

    first component at x^4y^4:  5(−3A+4D),
    second component at x^5y^3: 4(5A−4D).

No other contributions cancel them. In particular the leading Hessian times
quadratic terms can only contribute x^6y² to the first component and x²y^6
to the second at this order. The other monomial in h gives different terms.
The target has order nine, so both displayed coefficients vanish. Thus A=D=0.
The same order-eight comparison now restricts the quadratic parts to

    a'_2=α x²+β xy,   b'_2=γ xy+δ y².

In degree nine the first-component coefficients at x^5y^4 and x^3y^6 are

    5(−3α+4γ),   3(−5α+6γ),

respectively. The β,δ terms occur at different monomials. Cubic terms in a'
can only contribute x^6y³ in this component at degree nine, as terms involving
x^7 move to higher order. Since the target is −h/8, the two equations are

    −15α+20γ=−1/8,   −15α+18γ=−1/8.

Hence γ=0 and α=1/120. But the second-component coefficient at x^6y³ is then

    4(5α−4γ)=1/6.

It cannot be canceled: the β,δ terms occur elsewhere, cubic terms in b' can
only contribute x³y^6 at this order, and all higher terms begin in degree ten.
This contradicts the zero second component. The obstruction is proved.

## Nonisomorphism for a transcendental parameter

For a variable parameter λ, put f_λ=(1+λx)f and

    B_λ=C[[x,y]]/((f_λ)_x,(f_λ)_y).

The initial forms of the two partials remain 8x^7,8y^7 for every λ. All B_λ
therefore have dimension49 and m^13=0. Work in the fixed finite jet algebra

    T=Q[x,y]/(x,y)^13.

Let I_λ be the ideal generated by the partials in T after base change. The
standard monomials x^iy^j, 0≤i,j≤6, give a uniform basis of the quotients.
The ideals hence form an algebraic family of codimension49 subspaces in T,
and thus a morphism from A¹_Q to a Grassmannian. The constructions are all
defined over Q.

Two such quotients are isomorphic as local C-algebras precisely when their
ideals are in the same orbit of G=Aut(T_C). Indeed an algebra isomorphism of
the quotients lifts by lifting the images of x,y; its invertible linear part
makes the resulting endomorphism of T_C invertible. The converse is immediate.

The tangent of the family at λ=0, on the two generators of I_0 and modulo
I_0, is

    ((xf)_x,(xf)_y) = (f+x f_x,x f_y) = (f,0) in B².

An infinitesimal coordinate change x↦x+εa', y↦y+εb' gives the tangent
Hess(f)(a',b'). Changes of ideal generators contribute zero modulo I_0.
The preceding lemma therefore says that the family tangent is not in the
tangent space of the G-orbit of I_0.

The orbit is locally closed and smooth in characteristic zero. Its preimage
under the affine-line family is constructible and contains0. If the preimage
were infinite, it would be cofinite and would contain an open neighborhood
of0. The family would then factor through the orbit near0, contradicting
the tangent obstruction. Thus only finitely many parameters yield a quotient
isomorphic to B_0. Since the family and orbit are defined over Q, this finite
exceptional set consists of parameters algebraic over Q. For our chosen
transcendental t,

    C[[x,y]]/(f_x,f_y) is not isomorphic to C[[x,y]]/(g_x,g_y).

This proves a definite counterexample for every transcendental choice of t;
no assertion about a specific rational parameter is needed.

## The marked dg obstruction and conclusion

Let K=k[θ,θ⁻¹]. Since P and P_s are compact generators, relative derived
Morita invariance and Dyckerhoff's Jacobian computation give isomorphisms
of k-algebras

    HH_K^0(E_f) ≅ S/(f_x,f_y),
    HH_K^0(E_g) ≅ S/(g_x,g_y).

Here relative Hochschild cohomology is essential: it is the invariant of the
2-periodic category, equivalently the dg category over the fixed ring K.
A quasi-isomorphism, or a zigzag of quasi-isomorphisms, of K-dg algebras would
induce an isomorphism of these degree-zero Hochschild algebras. The preceding
nonisomorphism rules this out.

We have verified that E_f and E_g are the marked stable-endomorphism models
of the same M over the same complete noetherian isolated hypersurface R,
with A/AeA Artinian local, while A/^L AeA is literally the same input. Their
marked quasi-isomorphism types differ. This refutes Booth's conjecture in
its stated generality.

## Fixed author-run certificate

The accompanying program
`experiments/homological-implications/verify_booth_marked_periodicity.py`
uses Singular's local standard bases over Q. This is a maintained commutative
algebra backend for the formal Jacobian/Hessian calculation; Python performs
only orchestration and structured input/output checks. It does not replace
QPA's finite-dimensional module engine.

The local certificate is
`data/homological-implications/booth-marked-periodicity/certificate.json`.
Its ten checks cover the two matrix-factorization products, the Euler identity,
Jacobian length49, vanishing m^13, Hessian-cokernel length72, the length71
after adjoining (f,0), the two components of its normal form, and nonmembership.
The nonzero normal form is

    (−x^3y^6/32, 3x^4y^5/80).

The dimension drop72→71 separately records the same nonmembership. The
symbolic argument above supplies the general-parameter conclusion and every
categorical step. Exact invocation, software versions, and hashes are in the
[certificate manifest](../../../results/homological-implications/booth-marked-periodicity.md). The fixed calculation has no search component.

## Eligibility and source coverage

The source/ownership/forward-citation screen prepared by `/root` is preserved
at the eleventh campaign's `root/booth-source-screen.md`. Its current-version
and exact-target checks remain applicable to this same-day resumption. No
matching previous settlement was located; this is not a certification of
priority or comprehensive literature coverage. The separately settled Booth
universal-prodeformation target is not this conjecture.


## Source eligibility and literature coverage

Date: 2026-09-27
Agent: /root
Source eligibility only. No constructing-agent mathematics was rechecked.

The target is the formal `perconj`, arXiv:2003.05439v3,
`source/singcats.tex:1303–1305`. The current arXiv page confirms v3,
10 July 2021, correcting the published article; v3 retains the conjecture.
Journal: Advances in Mathematics381 (2021),107631,
DOI10.1016/j.aim.2021.107631. No separate reading of the published PDF
is claimed. The author's linked errata page was unavailable via the web
fetcher. The original v3 is the controlled target.

It asks whether an unmarked derived quotient determines the periodic
stable endomorphism dg algebra as an algebra over k[theta,theta^-1],
when A/AeA is Artinian local. The surrounding setting has k algebraically
closed of characteristic zero, R complete local isolated hypersurface,
M maximal Cohen–Macaulay, A=End_R(R⊕M), e=id_R. The earlier handoff
identifies the standing hypotheses at1238–1239 and periodic resolution
conventions at1216–1219. This is a statement about module categories
and dg endomorphism algebras of noetherian algebras; although the paper's
primary classification is AG, the target itself matches the owner's
express inclusion of noetherian representation theory and recent dg work.

Internal exact-target screening in the eighth handoff found no owned or
closed match. The separately settled Booth universal prodeformation
conjecture is different. The thesis generation conjecture is already
refuted by Booth's own later Remark6.2.11 and is not selected here.

The same-day forward query is preserved at
`data/homological-implications/booth-marked-periodicity/citations.json`.
It correctly resolves SS0bd6c022733f0fe2b1a8d6e9c217bce26930754e and
OpenAlexW3012495179, returning12 SS records,9 OA records (reported8),
13 merged records, complete pagination. Complete pagination does not
certify comprehensive scholarly coverage.

Relevant later primary-source screening:

- Karmazyn–Lepri–Wemyss2411.17359v2, current23January2025. Fetched TeX;
  read statements around1930ff and the application around2200. The
  periodic-resolution uniqueness lemma is for a simple module and
  concludes equivalence of unital dg algebras, without the marked
  k[theta,theta^-1] conclusion for general MCM modules. The application
  proves ordinary smooth-flop Donovan–Wemyss, not this target.
- Jasso–Keller–Muro2301.11593v3, version list current11May2024 (page
  comment also says v4 typos, but no v4 in the displayed history).
  Fetched v3; §3 defines the unmarked2Z-derived contraction algebra and
  its localisation description; the global theorem is Donovan–Wemyss
  for crepant resolutions, not the marked statement.
- Booth2510.02277v1, current2October2025. Fetched source;
  localisations.tex215 cites the original stable-Ext theorem in its
  construction of localisation by a well-pointed endofunctor. No
  conjecture resolution in the cited passage or main statements.
- Booth–Goodbody–Opper2506.11213v2, source main.tex898 uses the original
  theorem to show reflexivity of relative singularity categories over
  hypersurfaces. It does not assert marked-periodicity recovery.
- Liu–Zeng2403.13637v6, current20April2025, abstract only: reconstructs
  singular-locus dimension from a dg singularity category.
- Kalck–Yang2006.09733v2, current12August2025, abstract only: canonical
  models for2-Calabi–Yau categories with cluster-tilting objects.

Other graph records (surveys, higher McKay, Morita-context singular
 equivalence, derived deformation, derived Auslander–Iyama) have only
bibliographic/earlier handoff screening here. Targeted public searches
for Booth periodicity conjecture, derived quotient theta conjecture,
and source-title counterexample found no exact later resolution. An
aggregator repeating the conjecture was not used as mathematical evidence.
These checks support provisional eligibility, not an openness or priority
certification.


## Supplementary source identification

Date: 2026-09-27
Agent: /root
This is requested literature support, not a check of the constructing argument.

Exact target and later-source screening remain in
`.research-scratch/homological-implications/2026-09-27-eleventh-campaign/root/booth-source-screen.md`.
The target is current2003.05439v3, singcats.tex1303–1305 (`perconj`).
No new later-resolution source was found in this supplemental search.

Kalck, Classifying dg-categories of matrix factorizations,
2108.03292v1, source fetched this turn. In arxiv-source.tex305–308 the
paper explicitly states a quasi-equivalence of Z-dg categories between
MF(C[[variables]],f) and D_sg,dg(C[[variables]]/(f)), lifting the
Buchweitz–Eisenbud cokernel equivalence. It cites Booth thesis6.6.4.
The precise theorem treats the formal power-series setting needed here.
The arXiv public version history displays the sole2021 submission.

The cited thesis is already local at
`references/items/arxiv/1911.09626v1/source/thesis.tex`, original v1.
At2461–2466, the formal theorem labelled `dgmfs` says the cokernel
triangle equivalence lifts to a dg quasi-equivalence, and describes it
using the left unwinding modulo the equation and an ind-object of even
shifts with the obvious transition maps. Intro489 explicitly describes
periodically extending the Z/2 morphism complexes into a Z-dg category.
Intro499 and remark2864 explicitly relate the thesis version of `perconj`
to recovery of the Z/2-graded category of matrix factorizations. These
locators were sent to the constructing author for their use in completing
the period comparison; root has not verified that application.

Also fetched Blanc–Robalo–Toën–Vezzosi1607.03012v6 (current16April2020),
Motivic Realizations of Singularity Categories and Vanishing Cycles.
Source padicMF.tex gives a dg enhancement of Orlov comparison (`t1`),
with explicit construction preceding1540 and proof ending1616. Its
statement involves Landau–Ginzburg models of finite type over a regular
noetherian local base; no unproved passage from that scope to another
scope is claimed in this literature note. The direct formal bridge is
the Booth/Kalck statement above.

Original source hashes:
-2108.03292v1 source.tex.gz:
 3148d475d2149c0acecd51ff68a35c081378b7ccd02f99fd489a24bcb9b10b01
-1607.03012v6 source.tar.gz:
 ae13bd5253ccbe5207f56659268f8924f422305365d66414a9f5ac15b6011849

Both were obtained through tools/fetch_arxiv.py, after catalog lookup,
and originals remain unmodified in the ignored reference workspace.


## Canonical implications

Claim198 records the refutation of Booth's formal marked-periodicity
conjecture. This is distinct from the already settled universal-prodeformation
conjecture and from recovery of the unmarked dg algebra. The
[finite computation manifest](../../../results/homological-implications/booth-marked-periodicity.md)
separates its rational finite scope from the symbolic complex-field and
categorical argument. Independent audits and owner checking remain deferred.
No manuscript was edited.
