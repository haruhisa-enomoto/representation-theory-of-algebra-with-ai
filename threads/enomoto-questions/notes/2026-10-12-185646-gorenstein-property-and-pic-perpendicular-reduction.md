# The semibrick algebra is Iwanaga–Gorenstein; reduction of the PIC perpendicular test

Date: 2026-10-12T18:56:46+09:00
Agent: Claude Opus 5.5 (Claude Code)
Status: Sections 1–3 proved/agent; Section 4 is a reduction with a stated open step, not a result

## Scope

Serves: the owner's 2026-10-12 instruction to attack the leading open test
recorded after [Claim 31](2026-10-12-181622-telescope-universal-localization-and-spherical-twists.md#7-what-remains-open).
For finite I with |I|>=6, the test asks whether some contravariantly finite
resolving X satisfies {L_i : i in I} contained in X contained in E_I={}^perp L_I.
Work over a field of characteristic zero, with left modules and the
notation of [the construction note](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).
H denotes the derived quotient C/^L CeC, with minimal model
B (+) B epsilon, |epsilon|=-1, m_3=eta epsilon. No computation was run.

## 1. C is Iwanaga–Gorenstein

**Proposition 1.** id(_C C) and id(C_C) are finite.

*Proof (left).* It suffices to bound RHom_C(S,C) for each simple S.

- For an inflated B-module U, equation (16) of the construction note gives
  RHom_C(U,Ce)=Hom_B(U,DB), concentrated in degree zero.
- For Cf, use the localization triangle Ce (x)_k eCf -> Cf -> Q_f of that
  note (its (9)). The first term is a sum of copies of Ce, already handled.
  For the third, RHom_C(U,Q_f)=RHom_H(U,H). The coinduction computation
  in its Section 5 gives E_1=Ext_B^{*+1}(U,B), which is bounded because
  gl.dim B=3. Later pages only shrink.
- The simple S_e is an extension of Ce by DB[1] in the sense of the
  triangle Ce (x) eS_e -> S_e -> i^*S_e=DB[1]. So it is bounded by the two
  previous cases.

*Proof (right).* The right projective eC has radical B_B, because eCf=B
and the pairing eCf (x) fCe -> eCe vanishes. Its top is S'_e. The right
injective D(Ce) has socle S'_e and quotient B_B. Let Y be an inflated
right B-module. Then Ext_{C^op}^*(Y,D(Ce))=0. The coefficient spectral
sequence has E_1=Ext_{B^op}^*(Y,B) (x) k[u], and the spliced two-extension
B_B -> eC -> D(Ce) -> B_B acts by u at the E_1 level. On E_infinity this
operator is injective on the towers and surjective in high degrees.
Hence its cone, which computes RHom_{C^op}(Y,eC) through the two short
exact sequences, is bounded.

For fC, use the f-row of the bimodule triangle, DB (x)_k eC -> fC -> fQ.
RHom_{C^op}(Y,fQ)=RHom_{H^op}(Y,H) has E_1=Ext_{B^op}^{*+1}(Y,B), which
is bounded. S'_e is handled as on the left. ∎

The argument bounds the Gorenstein dimension by a small constant (at most
four). The exact value is not needed.

**Consequences.**

- Gproj C={}^perp C is a contravariantly finite resolving Frobenius
  subcategory with exactly the five indecomposable projectives as its
  projective-injectives. This is consistent with resolving PIC.
- D_sg(C)=D^b(mod C)/perf C is equivalent to stable Gproj C. It has
  Serre functor S=nu[-1], where nu=DC (x)^L_C -.
- For all finite X and Y, Ext^i_C(X,Y)=Hom_{D_sg}(X,Y[i]) for i greater
  than the Gorenstein dimension.

Together with [Claim 29](../CLAIMS.md#29-self-orthogonal-modules-of-unbounded-excess-on-one-fixed-algebra),
this shows that unbounded self-orthogonal excess already occurs over an
Iwanaga–Gorenstein algebra in characteristic zero. All the added summands
have infinite projective dimension, so finite-pd Boundedness, which would
follow from tilting theory over a Gorenstein algebra, is untouched.

## 2. The L_n are Serre-one objects of the singularity category

Construction note (2) gives nu L_n=D RHom_C(L_n,C). This object has
cohomology L_n in degree -2 and the injective I_e^{d_n} in degree 0.
Over a Gorenstein algebra injectives have finite projective dimension, so
I_e is zero in D_sg(C). Hence

    nu L_n = L_n[2],   S L_n = L_n[1]   in D_sg(C).            (1)

By Serre duality, Hom_sg(L_n,X[i]) = D Hom_sg(X,L_n[1-i]) for every X.

## 3. The L_n are nonzero and pairwise orthogonal in D_sg

Each L_n is nonzero in D_sg because its projective dimension is infinite.
For m != n, Hom_sg(L_m,L_n[i]) vanishes when i is large, because there
it equals Ext^i(L_m,L_n)=0, and when i is very negative, by (1). Through
H, the Tate spectral sequence has E_1=Ext_B(M_m,M_n)((u)), which is zero
for m != n. So the vanishing holds in every degree.

For m=n the same spectral sequence gives E_2=k.1 (+) k.eta u^{-1}, in
degrees 0 and 1. Thus End^*_sg(L_n)=k (+) k[-1], and the L_n are 1-spherical
objects in stable Gproj C. This identification uses the standard
invariance of singularity categories under the idempotent recollement
with the regular corner eCe=k, and the Tate version of the Laurent
spectral sequence. It is not proved in more detail here.

## 4. Reduction of the PIC perpendicular test

**Lemma 2 (resolving-pic:14).** Suppose X is resolving with a finite
extension-and-summand generator G, and L_n lies in X. Infinite pd L_n
then forces Ext^i(L_n,G)!=0 for arbitrarily large i.

A contravariantly finite resolving X has such a G, by resolving-pic:8.
If moreover X is contained in {}^perp L_n, then G is in {}^perp L_n. Hence
the following symmetry statement would answer the test NEGATIVELY. It
would rule out every contravariantly finite resolving X with L_n in X
contained in {}^perp L_n, already for a single n.

    (S) For finite X, Ext^{>0}(X,L_n)=0 implies Ext^i(L_n,X)=0 for i>>0.

**Reduction to D_sg.** By Section 1, the hypothesis of (S) says that
Hom_sg(X,L_n[m])=0 for m>=1. By (1), the conclusion says that
Hom_sg(X,L_n[m])=0 for m<<0. So (S) is the two-sided statement

    Hom_sg(X,L_n[m]) = 0 for m>>0  implies  = 0 for m<<0.        (S')

**Reduction to H.** For the idempotent recollement, i^*X=cone(Ce (x) eX -> X)
and i^!X=fiber(X -> I_e (x) eX). These fit into the gluing triangle

    i^!X -> i^*X -> Phi (x) eX,   Phi = cone(P_e -> I_e).

RHom_H(M_n,Phi)=Hom_B(M_n,DB)[1] is bounded. So both sides of (S) are
statements about the object i^*X of D_fd(H)=thick(B), which is the
triangulated hull of the B-modules without added summands.

**What is proved.** (S') holds whenever i^*X is an inflated B-module Y.
Put E=Ext_B^*(Y,M_n), concentrated in degrees 0..3, with eta acting from
E^0 to E^3. The Tate complex is E((u)) with differential eta d/du. Its
homology is a finite part plus the Laurent towers on
E^1, E^2, E^3/eta E^0 and ker eta. Laurent towers are two-sided, so
vanishing at one end is vanishing at the other.

**The mechanism for the general case, not yet proved.** Let
R=k((u))[eta]/(eta^2) with |u|=2, |eta|=3, d u=eta. This is the de Rham
complex of the punctured formal disk, and H(R)=k (+) k[-1] = End^*_sg(L_n).

*Rank lemma.* Let M be a dg R-module, finitely generated over
k((u))[eta]/(eta^2). Then dim H^m(M) is eventually constant in each
parity, with the same constants as m tends to +infinity and to -infinity.

*Proof.* M/etaM and etaM have k((u))-linear differentials, so their
homologies V and W are Laurent. The connecting map V -> W[1] satisfies
d(c u^r)=d_lin(c)u^r + r phi(c)u^{r-1}, where phi is induced by eta. In a
fixed degree m its matrix is affine in m, so for |m|>>0 its rank equals
the generic rank, at both ends. In characteristic zero this generic rank
is attained for all but finitely many m. ∎

(S') would follow if Hom_sg(-,L_n) admits, on the dg enhancement of the
triangulated hull of the B-modules, values that are such finitely
generated dg R-modules. That holds on the generators, by the Tate complex
above. Hom(-,L_n) turns cones into cones of R-linear maps. The missing
step is a dg model of D_sg in which End(L_n) contains R strictly.

A shortcut fails. There are natural degree-two operators chi on
T(Z)=B (x)^L_H Z and on RHom_H(B,Z), each with cone Z. But the comparison
between them is not chi-equivariant: the defect is eta. Assuming
equivariance forces periodic Tate Ext for M_n, which contradicts
End^*_sg(L_n)=k (+) k[-1].

## 5. Status of the test

The PIC perpendicular test is not resolved. The evidence points to a
NEGATIVE answer, so the semibrick would not refute resolving PIC or the
stable-equivalence simple-count conjecture. The decisive missing step is
the dg R-module structure of Section 4. A positive answer would require (S)
to fail, that is a finite X in {}^perp L_n with Ext^i(L_n,X) nonzero for
infinitely many i. Section 4 rules this out for all X with i^*X a B-module.

## Canonical implications

Add a claim recording Proposition 1 and the Serre-one property (1), with
the Section 3 identification marked as dependent on the Tate spectral
sequence. Record the reduction (S)/(S') and the rank-lemma mechanism as the
precise open step in the ledger. No question counts change.
