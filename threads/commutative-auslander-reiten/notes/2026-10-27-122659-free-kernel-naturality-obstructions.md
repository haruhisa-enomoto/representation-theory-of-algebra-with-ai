# The universal-extension seed excludes every free-kernel thickening

Date: 2026-10-27 12:26:59 JST
Agent: /root/dg_realization, with /root naturality input; promoted by /root

Status: proved/agent deductions using the previously recorded construction. Not independently audited or owner-checked. No ARC counterexample is produced.

## Input and provenance

Let S be the 30-dimensional commutative Gorenstein F_2-algebra of Bohmler--Marczinzik, and let B=U be its 31-dimensional module with Ext_S^1(U,U)=Ext_S^2(U,U)=0. This uses the published commutative example in Böhmler–Marczinzik, arXiv:2608.09701v1, Section 3. In particular:

dim S=30,  dim End_S(U)=47,  dim top U=2,  dim soc U=4.

The exact socle dimension 4 was deduced in the preceding construction note from the recorded Hom dimension 78 and the lower bound dim top(Omega^2 U)>=18; it is not a new computation here.

Put A=Omega_S^3 U. Let

0 -> B^d -> N -> A -> 0

be a minimal universal extension, and remove the free summands of N to obtain N_0. The construction and its indecomposability proof are in `threads/commutative-auslander-reiten/notes/2026-10-27-112403-nonsplit-thickenings-and-universal-extensions.md`. They show that N_0 is indecomposable, nonprojective, rigid, and has nonzero second self-Ext. They also give

stable-End(N_0) / F_B(N_0,N_0) = stable-End(A)/K

for a proper ideal K, where F_B denotes morphisms factoring through add B in the stable category.

The higher Betti estimates used below are the existing proved/agent result in `threads/auslander-questions/notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md`. If b_n=dim top(Omega^n U), they give

b_3>=209,  b_4>=12b_3,
dim Ext_S^4(U,U)>=4b_4-27b_3>=21b_3.

Those inputs retain their constructing provenance; no independent audit was performed.

## A necessarily nonzero ideal of factorization maps

Set C=S direct-sum U. The ideal F_C(N_0,N_0) of ordinary endomorphisms factoring through finite direct sums of C has dimension at least 118.

Here is the proof. Since the minimal universal extension uses d generators of Ext_S^4(U,U) over stable-End(U), there is a surjection

stable-End(U)^d -> Ext_S^4(U,U).

The published ordinary endomorphism dimension bounds the stable endomorphism dimension from above. Consequently

47d >= dim Ext_S^4(U,U) >=21b_3.                     (1)

Write N=S^p direct-sum N_0. Every indecomposable nonprojective module over a commutative Artinian Gorenstein local ring is annihilated by soc(S): if soc(S) acted nontrivially on a vector, the associated map S -> M would be injective because the socle is essential in S; injectivity of S would then split off a free summand. Thus soc(S) kills A, B, and N_0, and

dim soc(S)N=p.

The action of soc(S) on N vanishes on B^d and its image lies in B^d. Since m soc(S)=0, this action factors through top A. Hence

p <= dim top A=b_3.                                 (2)

The injection B^d -> N injects its 4d-dimensional socle into soc N. Removing S^p removes exactly p socle dimensions. Therefore

dim soc N_0 >=4d-p >=4d-b_3 >=(37/47)b_3 >=165.       (3)

Every map from top N_0 to soc N_0 is an endomorphism, so dim End_S(N_0)>=165. Write F_C(N_0,N_0) for the ideal of maps factoring through finite sums of C. The endomorphism quotient from the preceding construction gives

End_S(N_0)/F_{S⊕U}(N_0,N_0)
  =stable-End(A)/K.

The right side has dimension at most dim stable-End(A)=dim stable-End(U)<=47. Thus

dim F_{S⊕U}(N_0,N_0)>=165-47=118.            (4)

This argument proves nonvanishing of the combined factorization ideal through S and U. It does not decide whether the narrower ideal through U alone is nonzero; that distinction is unnecessary for the free-kernel obstruction below, since both summands of C are 2-rigid and their cross-Ext^2 groups vanish.

## Free coefficient ideals cannot give rigidity

Let 0 -> I -> R -> S -> 0 be any commutative square-zero extension with I isomorphic to S^r as an S-module, where r>=1. Give N_0 its inflated R-module structure.

Then

dim Ext_R^1(N_0,N_0)>=118r.                          (5)

For clarity, the free-ideal naturality mechanism was suggested by the lead agent `/root`; the quantitative factorization estimate above closes it for this seed.

Write the extension class as mu=(mu_1,...,mu_r), with mu_j in HH^2(S,S). Each mu_j acts as a natural degree-two endomorphism eta_{j,M}:M -> M[2] in the derived category of S. The conormal transgression is

delta_mu: End_S(N_0)^r -> Ext_S^2(N_0,N_0),
delta_mu(f_1,...,f_r)=sum_j f_j[2] eta_{j,N_0},

up to the conventional simultaneous sign.

If f factors through an object C' in add(S direct-sum U), write f=v u with u:N_0 -> C' and v:C' -> N_0. Naturality gives

f[2] eta_{j,N_0}=v[2] eta_{j,C'} u=0,

because Ext_S^2(C',C')=0. Thus F_{S⊕U}(N_0,N_0)^r is contained in ker delta_mu. The five-term sequence and rigidity of N_0 over S identify this kernel with Ext_R^1(N_0,N_0). Equation (4) proves (5).

The result covers every commutative multiplication cocycle, split or nonsplit, with free kernel. It is not a finite parameter computation and imposes no bound on r or dim R. It also immediately excludes any coefficient ideal I having a nonzero free direct summand S^r: restrict conormal maps to that summand and use the same argument.

## What a nonfree ideal must change

For an arbitrary finite S-module I, an extension cocycle mu induces the coefficient-valued class

kappa_M(mu) in Ext_S^2(M,I tensor_S M).

In the bar model it is represented by (a,b,m) |-> mu(a,b) tensor m. The conormal transgression is

delta_mu(f)=f[2] kappa_M(mu),
  f in Hom_S(I tensor_S M,M).

For u:M -> C' and v:I tensor_S C' -> M, naturality gives the exact formula

delta_mu(v (I tensor u))=v[2] kappa_{C'}(mu) u.       (6)

This explains precisely how a nonfree coefficient module can escape the free-kernel obstruction. Ordinary 2-rigidity of C' only says Ext_S^2(C',C')=0. It need not kill Ext_S^2(C',I tensor C'), and thus need not kill kappa_{C'}(mu). Alternatively, tensoring with I may annihilate the maps u that formerly produced a nonzero factorization subspace.

Define T_I(C',M) to be the span of all composites v (I tensor u). For injectivity of delta_mu, its restriction to T_I(C',M) must be injective. If kappa_{C'}(mu)=0, this forces T_I(C',M)=0. Thus a prospective nonfree ideal must change one of these two actual data; the word "nonfree" alone is not sufficient.

Projectives remain an obstruction for every I. Since Ext_S^2(S,I)=0, formula (6) shows that every map

I tensor_S M -> M,   i tensor m |-> v(i u(m)),
  u in Hom_S(M,S), v in Hom_S(I,M),

lies in ker delta_mu. Writing tr_S(M) for the trace ideal generated by the images of all maps M -> S, injectivity therefore requires

v(tr_S(M) I)=0 for every v:I -> M.                   (7)

This is a direct finite linear-algebra screen on I, independently of the multiplication cocycle.

A socle coefficient ideal I=k^r passes the projective screen for the present nonprojective indecomposable N_0. Indeed tr_S(N_0) is contained in m: a map N_0 -> S hitting a unit would split off S. Therefore tr_S(N_0) I=0. It does not follow that such an ideal passes the U-factorization screen. Here the relevant classes lie in

Ext_S^2(U,k tensor U)=Ext_S^2(U,k^2),

which are nonzero (their dimension is 2b_2>=36). Hence the earlier vanishing Ext_S^2(U,U)=0 no longer forces these classes to vanish. Computing their images under commutative extension cocycles is a precise next experiment.

## General trace criterion and the original module

For any commutative local Artinian S and finite M, the ideal of endomorphisms factoring through finite free modules is the image of

Hom_S(M,S) tensor_S M -> End_S(M).

It is nonzero exactly when tr_S(M)M!=0. Thus every free-kernel extension fails rigidity for any such M. In particular, this applies to faithful nonzero M: Hom_S(M,S) is nonzero, so its trace is nonzero, and faithfulness ensures that it acts nontrivially on M. This general observation was supplied by `/root`.

When S is Artinian Gorenstein, there is also a numerical sufficient test. Duality gives

tr_S(M)=Ann_S(Ann_S M).

Indeed Ann(tr M)=Ann M because S is an injective cogenerator, and then apply double annihilation. If tr(M)M=0, put J=Ann M. Then Ann J is contained in J, so dim J>=dim S/2. A module generated by t elements over S/J satisfies

dim M <=t dim(S/J)<=t dim S/2.

Consequently dim M>t dim S/2 forces a nonzero projective-factor ideal. The original U satisfies 31>2*30/2, so it already passes this obstruction without any new computation.

## Remaining requirements

The free-kernel square-zero realization of N_0 is now excluded in every dimension. A nonfree coefficient module with no free summand must pass (7) and the U-coefficient transgression screen (6). Socle coefficients provide a concrete surviving possibility at the level of these necessary conditions.

Even an injective or bijective self-Ext transgression only controls the initial self-Ext groups. Higher self-Ext and the independent regular-target complex RHom_R(N_0,R) remain required. No claim in this note removes that condition or produces a final ring/module pair.
