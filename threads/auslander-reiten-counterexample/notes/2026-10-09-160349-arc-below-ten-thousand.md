# A rational ARC algebra of dimension 9,688

Date: 2026-10-09T16:03:49+09:00
Agent: /root
Status: proved/agent; the specified finite module calculations are verified-computationally over Q

## Result and scope

There is a split basic rational algebra A with eight simple modules and a
finite nonprojective Gorenstein-projective left module Z such that

    dim A=9688,       dim Z=110,
    Ext_A^n(Z,Z⊕A)=0 for every n>0.

An indecomposable nonprojective summand has dimension at most 110 and
endomorphism residue field Q. Thus the requested ordinary-algebra dimension
below 10000 is attained. The symmetric trivial extension A⋉DA has dimension
19376 and gives a Tachikawa II counterexample by the existing transfer.

The construction replaces the derived-induction bimodule, then applies the
factor-swap corner. The unreduced triangular algebra has dimension 11296.
Even without the exact character calculation, the corner has dimension at
most 9900; Section 7 gives the sharper value 9688.

The proof combines the inherited all-degree construction with a new
replacement of its induction object. Python QPA certifies four finite
projective prefixes and five minimal cosyzygies for each. It does not
materialize the final algebra or establish an unrestricted Ext assertion
by checking finitely many degrees. All proof claims have constructing-agent
provenance and have not been independently audited or owner-checked.

Throughout, D denotes rational linear duality, mathematical modules are
left modules, and [1] denotes suspension. The intermediate top modules
and the computational certificate use right modules. Complexes indexed
homologically have differential from degree n to n−1; a module in degree
d represents its derived shift [d].

## 1. Retained core and all-degree input

Let C be the ten-dimensional rational bound-quiver algebra with vertices
e,f, arrows x:e→e, u:e→f, t:f→e, and relations, in traversal order,

    x²=0,       utu=3xu,       tut=6tx.

Put beta(x)=−x, beta(u)=u, beta(t)=−t, and set

    B=C⊗C,       theta=beta⊗beta,
    E=B⋉(DB)_theta,       R=E⊗E^op.

Let X be the left ff-simple, p=ff, and sigma_H the automorphism of E
fixing B and multiplying its dual ideal by H. Write U_H=E_(sigma_H).

The [tensor-first construction](2026-10-09-094049-tensor-first-tachikawa-core.md),
Sections 1–5, supplies the following inputs:

- E is weakly symmetric of dimension 200. Its left and right B-projective
  dimensions are at most four, and its Nakayama permutation fixes vertices.
- With I=E⊗_B^L E and J=E⊗_B^L X, one has IX=J and
  Ext_E^*(X,X)=Q[tau], with tau in degree five.
- For a side-projective representative Y of I[−1], the complete groups
  stableHom_E(X,YX[a]) are Q in degrees −3 and 0 and zero elsewhere.
- For H=2,4 there are bimodule lifts U_H→I[−1] whose evaluations at X
  are the same chosen nonzero degree-zero class.

Here and below, “side-projective” means projective separately as a left
and a right E-module. Replacing I by another side-perfect derived bimodule
and transporting these lifts is permissible if its evaluation at X is
identified with IX, compatibly with the maps. Sections 2–5 implement this
replacement and give finite side-projective representatives.

The core Cartan matrix and left projective dimensions, in order ee,ef,fe,ff,
are

    G=[[32,16,16,8],              p_E=(72,48,48,32).
       [16,16, 8,8],
       [16, 8,16,8],
       [ 8, 8, 8,8]]

## 2. A small complex that acts identically on the f-simple

Inside eCe take R_x=Q[x]/(x²), and form the C-bimodule

    Q_x=Ce⊗_(R_x)eC.

Both Ce as a right R_x-module and eC as a left R_x-module are free of
rank three. For explicit bases, put

    y=ut−2x,    z=yx,    v=xu,    j=tx,    n=tu/3.

The right R_x-generators e,y,t of Ce have x-multiples x,z,j; the left
R_x-generators e,y,u of eC have x-multiples x,2z,v. These six-element
lists are bases. Consequently Q_x has dimension 18 and is projective on
both C-sides.

Let mu:Q_x→C be multiplication. Define the two-term bimodule complex

    L=[Q_x --mu→ C],

in homological degrees 1 and 0. There is a canonical chain map C→L.
For the left f-simple s, one has Q_x⊗_C s=0, since e s=0. Thus

    L⊗_C^L s=s,

and C→L induces the identity under this identification. The identical
assertion on the other side holds for the right f-simple.

This operation need not preserve L as a derived bimodule: mu has
nine-dimensional kernel and one-dimensional cokernel. What is preserved
is its action on the chosen simple, which is the input the ARC proof uses.

Define

    I'=E⊗_B^L (L⊗L)⊗_B^L E.

The map B→L⊗L induces rho:I→I'. Evaluation gives an isomorphism

    rho_X: I⊗_E^L X → I'⊗_E^L X,
    I'⊗_E^L X=E⊗_B^L X=J.                         (1)

It is natural with respect to the two branch maps. This is an actual
derived identification, before passing to stable categories.

## 3. A finite side-projective representative

The complex L⊗L is concentrated in degrees 0,1,2 and is projective on
each B-side termwise. Resolve E as a left B-module in degrees 0 through
4. Tensoring this resolution with L⊗L, and then inducing on the left,
shows that I', as a left E-complex, is represented by a projective complex
in degrees 0 through 6. The right-side argument is the same.

Choose a nonnegative B-bimodule projective resolution P of L⊗L and put

    K'=E⊗_B P⊗_B E,
    V_0=coker(K'_8→K'_7),       V=Omega_R^(−5)V_0,             (2)

using minimal injective envelopes for the five cosyzygies. On either E-side,
K' is homotopy equivalent to a projective complex ending in degree six.
Its degree-seven cokernel is therefore projective on that side. All five
cosyzygy sequences split after restricting to either selfinjective E-side,
so V is side-projective and represents I'[−2].

Moreover V has no R-projective summands. A cokernel of an essential
embedding into an injective module over a selfinjective algebra has no
projective summand: such a summand would split off a disjoint injective
summand of the envelope. This applies already to the first minimal
cosyzygy and hence to the last one.

These choices also specify a finite indexed construction: only degrees
through eight of P and five finite injective envelopes are required.
There is no need to expand an infinite resolution to define V.

## 4. Four small right modules determine dim V

For a left-projective E-bimodule W put T_i(W)=S_i^r⊗_E W, where S_i^r
is the right simple at vertex i. The
[projective-summand lemma](2026-10-09-105849-tachikawa-ii-minimality-obstructions.md),
Section 2, identifies the multiplicity of Ee_i⊗e_jE in the R-projective
part of W with that of e_jE in the projective part of T_i(W).

For clarity, the reason is weak symmetry. A nonzero element zeta_i of
e_i soc(E)e_i induces a right-module isomorphism
T_i(W)→zeta_i W. A projective summand e_jE of T_i(W) lifts through
e_iW→T_i(W), giving a bimodule map Ee_i⊗e_jE→W injective on its essential
simple socle. It is therefore a split injection. The converse follows by
applying T_i to an R-projective summand.

Consequently all T_i(V) are projective-free. Their stable classes can be
computed without constructing V.

Let s_e^r,s_f^r be the right C-simples. Since L is left-projective
termwise, ordinary tensoring computes their derived tensors with L.
For s_f^r the result is s_f^r. For s_e^r it is

    [eC/x eC → s_e^r].

The displayed map is the top projection, hence is onto. Its kernel is
the two-dimensional right module

    M=fC/n fC,       n=tu/3.

Indeed the kernel has basis y,u modulo x eC, with u t=y, whereas M has
basis f,t modulo n fC, with f t=t. All other arrow actions match.
Thus s_e^r⊗_C^L L=M[1]. For the four B-simples we obtain

| i | N_i | d_i, with S_i^r⊗_B^L(L⊗L)=N_i[d_i] |
|---|---|---:|
| ee | M⊗M | 2 |
| ef | M⊗s_f^r | 1 |
| fe | s_f^r⊗M | 1 |
| ff | s_f^r⊗s_f^r | 0 |

Take a minimal right B-projective resolution P_i of N_i and define

    c_i=coker(P_(i,8−d_i)⊗_B E → P_(i,7−d_i)⊗_B E),
    G_i=Omega_E^(−5)c_i.                                      (3)

The B-projective dimension bound four for E puts the homology of
N_i⊗_B^L E in degrees at most four. Thus (3) represents
(N_i⊗_B^L E)[d_i−2], the stable class of T_i(V). The functor T_i
preserves the relevant stable triangles because the side-projective
short exact sequences split on the left and R-projectives go to
E-projectives. Both G_i and T_i(V) are projective-free, so stable
uniqueness gives actual isomorphisms.

Python QPA over Q certifies the projective prefixes of lengths 6,7,7,8,
the five minimal cosyzygies in (3), and the resulting dimension vectors:

    H=[[ 2, 2, 2, 2],
       [16,14,16,14],
       [16,16,14,14],
       [48,32,32,18]].                                    (4)

Their total dimensions are 8,60,60,130. These are finite calculations;
the preceding argument explains why they determine the large bimodule.
Left projectivity now gives

    D_V=G H
       =[[960,800,800,656],
         [800,640,656,512],
         [800,656,640,512],
         [656,512,512,384]],

and hence

    dim V=72·8+48·60+48·60+32·130=10496.                    (5)

The [computation manifest](../../../results/auslander-reiten-counterexample/periodic-quotient-arc.md)
records the generator, saved maps, verifier, field, versions and exact scope.
Regenerate and check this finite certificate from the repository root with

```bash
uv run python experiments/auslander-reiten-counterexample/check_periodic_quotient_arc.py --generate --output data/auslander-reiten-counterexample/periodic-quotient-arc.json
```

## 5. Transport the two branches and retain all-degree vanishing

Compose the inherited lifts with rho[−1]:I[−1]→I'[−1]. By (1), their
evaluations are unchanged under the identification with J[−1]. View them
as extension classes in Ext_R^1(U_H,V) and form

    0→V→F→U_2⊕U_4→0.                                     (6)

The middle term is side-projective, and

    dim F=10496+400=10896,
    Lambda=[[E,0],[F,E]],       dim Lambda=11296.

Equation (6), evaluated at X, is the same stable triangle used by the
original construction. In particular there is a class v:X→FX whose
branch projection is (1,−1). Choose a representative and let
j:X→Ep be the socle injection. Then

    Z_Lambda=(X,(FX⊕Ep)/im(v,−j),inclusion)                 (7)

is Gorenstein-projective by the standard totally acyclic triangular
cone construction. It is nonprojective because its upper component X
is not E-projective.

The complete self-Ext comparison is unchanged: the coefficient triangle,
both branch evaluations, the scaling actions on X, and both compositions
in the comparison are identified by (1). Explicitly, the nonzero-degree
comparison matrices have determinants of

    [[2^(−m),1],[4^(−m),1]]       at degree 5m,     m≥1,
    [[2^(m+1),1],[4^(m+1),1]]     at degree −5m−1,  m≥0.

They are nonzero. The same degree-zero and degree-minus-two endpoint
calculation as in Section 5 of the tensor-first construction gives

    completeExt_Lambda^a(Z_Lambda,Z_Lambda)
       =Q for a=−1,0, and 0 otherwise.                    (8)

Total acyclicity gives all positive regular-Ext vanishing. Thus (7)
is already an ARC witness over the 11296-dimensional ordinary algebra.

The corner dimensions are

    D_F=D_V+2G
       =[[1024,832,832,672],
         [ 832,672,672,528],
         [ 832,672,672,528],
         [ 672,528,528,400]].                              (9)

Right projectivity and (9) give dimvec(FX)=(48,32,32,20), so the displayed
module (7) has dimension 164.

## 6. The factor-swap corner preserves the witness

Let sigma interchange the C factors of B and act contragrediently on DB.
The map C→L is the same in both factors, so L⊗L has its Koszul
interchange action and rho is equivariant. Choose the resolution and
minimal envelopes in (2) equivariantly. This is possible over Q: the
skew group algebras have radical (rad R)⋊C_2, and their minimal injective
envelopes restrict to minimal R-injective envelopes. Thus equivariance
does not increase the dimension in (5).

The evaluated degree-zero line is the same trivial representation as
before. Average the branch lifts, retaining their nonzero evaluation,
and realize (6) equivariantly. Average a representative of v; the socle
map j is fixed. This makes Lambda and Z_Lambda equivariant.

Write Lambda_sk=Lambda⋊C_2. In each diagonal copy of E⋊C_2 take

    h_r=e_(r,ee)+e_(r,ef)+e_(r,ff)(1+sigma)/2,
    h=h_0+h_1,
    A=h Lambda_sk h,       Z=h Z_Lambda.                    (10)

This retains ee+,ee−, one representative of the orbit {ef,fe}, and ff+
in each diagonal copy, hence eight primitive projective types.

The [factor-swap proof](2026-10-09-123053-factor-swap-arc-reduction.md),
Sections 1–3, applies unchanged. Its resolution-support argument depends
only on E, X, and the triangular cone form. Interchange fixes every
nonzero complete self-Ext class of X, so the ff− projective never occurs
in its minimal complete resolution over E⋊C_2. It is therefore absent
at both levels of the cone resolution of (7).

Taking invariants first preserves the complete self-Ext vanishings and
total acyclicity. All terms of this resolution then belong to add(Lambda_sk h),
so applying h identifies the self-Ext Hom complexes and the regular-Ext
Hom complexes with those over A. Nonprojectivity is reflected because
the first two resolution terms give the counit isomorphism
Lambda_sk h⊗_A hZ_Lambda≅Z_Lambda. This proves the required all-degree
ARC assertion for (10), as well as preservation of (8).

## 7. Exact dimension and witness size

For fixed vertices ee,ff, the matrix of interchange traces on E-corners is

    T=[[8,4],[4,4]].

It gives the diagonal corner algebra in (10) dimension 190. Applying the
sign-idempotent corner rule to (9), but leaving the trace t on pFp
unspecified, gives

    dim A=9700+t/2.

Since dim pFp=400, one has |t|≤400. Thus dim A≤9900 already proves
the target independently of the following exact trace refinement.

To compute t and the other fixed-corner traces, first compute traces on
the left multiplicity modules T_ee(F), T_ff(F).

For ee, Section 4 identifies T_ee(V) stably with

    (M⊗M)⊗_B^L E,

with the negative interchange: both factors M arose in homological
degree one. The right C-module M has the exact periodic projective
resolution with term fC and differential left multiplication by n.
Indeed n fC has basis n,j and equals the kernel of that multiplication.
Applying Hom_C(−,C) gives right multiplication by n on Cf, whose image
and kernel are both spanned by n,v. Thus Ext_C^i(M,C)=0 for all i>0.
Kunneth and tensor–dual adjunction imply

    Tor_i^B(M⊗M,DB)=0 for i>0.

Twisting by theta preserves this vanishing, so the displayed derived
tensor is ordinary. It is the direct sum of M⊗M and
(M⊗_C DC)⊗(M⊗_C DC), with the relevant beta twists. Each factor has
one-dimensional e and f components. Its total dimension is eight, and
its trace at each fixed vertex is −2. It has no projective E-summand,
since every indecomposable projective has dimension at least 32.
This gives the actual equivariant traces of T_ee(V).

For ff, the canonical identification S_ff^r⊗_B^L(L⊗L)=S_ff^r is
equivariant. Thus T_ff(V) is equivariantly stably isomorphic to the
projective-free ff-top of the old I[−2] representative. Projective-free
uniqueness also holds over E⋊C_2, so the isomorphism is actual.
The [old trace calculation](2026-10-09-123053-factor-swap-arc-reduction.md),
Section 4, gives fixed-corner trace matrix

    T_Fold=[[-64,−48],[−48,−32]].

Multiplying on the left by T^(-1) gives its left multiplicity traces
[[-4,−4],[−8,−4]]. Subtracting the two regular branches in the ff row
gives the traces (−8,−6) for the old, and hence new, T_ff(V).

Adding the two branches in (6) now gives

    T_topF=[[0,−2],[−8,−4]],
    T_F=T T_topF=[[-32,−32],[−32,−24]].                     (11)

The matrix product is justified by left projectivity. Interchanged
projective types ef,fe contribute zero to a fixed-corner trace; the
fixed types ee,ff contribute the product of the projective trace and
its multiplicity-space trace.

In the order ee+,ee−,m,ff+, the two corner matrices are

    D_Ecorner=[[20,12,16,6],
               [12,20,16,2],
               [16,16,24,8],
               [ 6, 2, 8,6]],

    D_Fcorner=[[496,528, 832,320],
               [528,496, 832,352],
               [832,832,1344,528],
               [320,352, 528,188]].

Their entries sum to 190 and 9308. Consequently

    dim A=2·190+9308=9688.

For the witness, right projectivity gives fixed-vertex traces on FX by
the ff column of T_F T^(-1): they are −8 at ee and −4 at ff. From (7),
the lower component has dimension vector (56,40,40,27) and fixed-vertex
traces −4,−1. Applying h gives lower dimension vector (26,30,40,13),
of total 109, while the upper component is the one-dimensional ff+.
Thus dim Z=110. Stable End(Z)=Q follows from (8) and the corner comparison.

## Canonical implications

The quantitative ARC target below dimension 10000 is achieved at
proved/agent level over Q. The best recorded algebra dimension improves
from 28476 to 9688, retaining eight vertices and a displayed witness of
dimension 110. Its symmetric Tachikawa II consequence improves to 19376.
No global minimality, new arrow count, or expanded final action matrices
are asserted. The existing Tachikawa I bound is unchanged.

The new local certificate is
`data/auslander-reiten-counterexample/periodic-quotient-arc.json`.
The proof and finite checks use Python QPA without GAP. No manuscript
was edited and no independent audit was performed.
