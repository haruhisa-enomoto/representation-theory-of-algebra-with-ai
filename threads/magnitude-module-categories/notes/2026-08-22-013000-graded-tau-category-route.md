# A graded tau-category route to the non-covering proof: the section drop identity

Date: 2026-08-22T01:30:00+09:00 (numbers updated below as the test completes)
Agent: Claude (Fable 5)
Status: programme with one tested identity; not a proof.  Companion to
[`2026-08-22-005012-cover-free-deletion-framework.md`](2026-08-22-005012-cover-free-deletion-framework.md).

## 1. What the cover experiment says, in intrinsic terms

In a cyclic Galois cover the lifts of `E` can be deleted one at a time; once
enough earlier lifts are gone, every further step has the same drop, equal
to `Delta=S(A)-S(A/AeA)`, and the hammock of that step has as vertices the
bottom layers `(X,d_min X)` of Ringel--Vossieck's radical-layer hammock
`H(E)` (`.research-scratch/magnitude-module-categories/claude-top-hammock/`;
in those four cases it was thin, but in general the extreme layers can be
two-dimensional: 17 of 700 bottom layers and 19 of 700 top layers in the
first census, e.g. cycle2_rad2_D4, `E=1`, has a module with a single layer
of dimension 2, so section hammocks can be thick and `e(S)>=0` is a genuine
Ringel--Vossieck term).

All of this can be phrased without any cover, using only the radical
filtration of `A-mod`:

- Igusa--Todorov (radical layers of representable functors, main theorem):
  for every almost split sequence `0->A->B->C->0` the graded sequence
  `0 -> G(-,A) -> G(-,B) -> G(-,C) -> S_C -> 0` is exact with the first two
  maps of degree `1`, where `G(-,X)=(+)_d rad^d(-,X)/rad^(d+1)(-,X)`.
  Equivalently the layered mesh matrix `KL` on vertices `(X,d)`,
  `KL[(Y,d'),(Z,d)] = [Y=Z,d=d'] - [Y->Z][d=d'+1] + [Y=tau Z][d=d'+2]`,
  is the inverse of the layered Hom matrix
  `HL[(Y,d'),(Z,d)] = dim rad^(d-d')(Y,Z)/rad^(d-d'+1)(Y,Z)`.
- Iyama, tau-categories I, 5.1--5.2: the associated completely graded
  category `G^(C)` of a tau-category `C` is again a tau-category (proved from
  the radical layers theorem); by I 9.2 a completely graded tau-category is
  the mesh category `M^(Q)` of a tau-species `Q`.  For `C=A-mod` the degree
  cover of `G^(A-mod)` (objects `(X,d)`, morphisms the layers) is the mesh
  category of the covering tau-species and hence a tau-category; its
  Auslander--Reiten species is the layered quiver above.  Call it `L`.
- `(P(E),k)` for `k in Z` are the "lifts" of `E` in `L`; an object `(X,d)`
  "has a factor at `(P(E),k)`" iff `L((P(E),k),(X,d)) = X(d-k) != 0`.

## 2. The section drop (definition, intrinsic)

Fix `E`.  Let `D={(X,d): d<d_max(X)}` (objects with a factor at some lift
`(P(E),k)`, `k<0`), `C=L \ D`, and `S={(X,d_max X): X in H_E}` the
hammock of `(P(E),0)` in `C`.  With the Schur complement

```text
K_C = KL[C,C] - KL[C,D] KL[D,D]^(-1) KL[D,C],
h   = (K_C[S,S])^(-1),   a=(K_C^T 1)|_S,   b=(K_C 1)|_S,
drop(E) := a^T h b - 1,
```

and `drop'(E)` defined the same way from `D'={(X,d): d>d_min X}` and the
bottom section.  These are finite computations: `KL` is block
upper-triangular in the degree, so a degree window around `S` is exact.

Conjecture/identity (tested): `drop(E) = drop'(E) = Delta`.

Test (`.research-scratch/magnitude-module-categories/claude-layered-drop/`,
exact rational arithmetic from Gamma_A and the radical layers, no cover):
pilot 9/9 pairs, full run over the 156 pairs of both censuses reported in
Section 5 below.

## 3. Why the identity should hold (proof sketch, to be completed)

Write `C_k` for the full subcategory of `L` on objects with no factor at
`(P(E),k')`, `k'<k`.  Then `C_k ⊃ C_(k+1)` and the difference is the
hammock of `(P(E),k)` in `C_k`, which is `S` shifted by `k` (shift
invariance of `L`).  For a degree window `W` of length `ell`:

- `chi(W)=ell*chi(A-mod)+n` (vertices `(ell+1)N`, arrows `ell*A`, meshes
  `(ell-1)E`; `KL` restricted to `W` is the inverse of `HL` restricted);
- the objects of `W` with no factor at any lift in `W` are the `(X,d)` with
  `X in ind B`, up to `O(1)` objects at the two edges; their restricted
  mesh matrix is the Toeplitz operator with symbol `K_B(t)=H_B(t)^(-1)`
  where `H_B(t)=sum_d (H_BB)_d t^d` is the graded Hom among `B`-modules, so
  its window magnitude is `ell*chi(B-mod)+O(1)` provided `K_B(t)` has
  finite support (locality, Section 4 (G1));
- telescoping `chi(W)-chi(W minus lifts)=sum_k (chi(C_k ∩ W)-chi(C_(k+1) ∩ W))`
  and letting `ell` grow gives `Delta+1 = drop+1`.

Everything here is linear algebra on `KL` plus the locality statement (G1).
No finite Galois cover of the algebra and no residual finiteness is used,
but the argument is an average over a window of the degree cover of the
graded category; the owner should decide whether this counts as a
"genuinely direct" method.  An exact (non-asymptotic) form of the identity
would be preferable and is open.

## 4. What a proof of `Delta >= 0` would still need

(G1) Rejectivity and locality.  `C_k` should be a rejective subcategory of
the tau-category `L` (Iyama II, 5.1), hence a tau-category (Iyama II, 6.3),
whose sink sequences are given by one-step ladders (Iyama II, 6.3.1) — the
tau-categorical form of Ringel--Vossieck's relative almost split sequences
used in the framework note.  Then `K_C` is supported on the arrows and
meshes of `C`'s Auslander--Reiten species and all window sums are local.

Notes on (G1).  Write `Y(j)` for the `P(E)`-layers of `Y`.  A pseudo-mono
`X_2 -> X_1` in `L` of degree `s` (i.e. `H_(X_2) -> H_(X_1)` injective in
`Mod L`) restricts to injections `X_2(j) -> X_1(j+s)` of `P(E)`-layers, so
both `L_B` (objects with all `P(E)`-layers zero) and `C_k` (objects
`(X,d)` with `X(d-k')=0` for `k'<k`) are closed under pseudo-subobjects;
dually `L_B` is closed under pseudo-quotients because `X in ind B` iff all
`I(E)`-layers vanish.  For `C_k` the quotient-closure is the sticking
point: a pseudo-epi `X_1 -> X_2` only controls the `I(E)`-layers of `X_2`,
and the `P(E)`-layers and `I(E)`-layers of a module are not related layer
by layer.  So Iyama II 6.1(4) (for strict tau-categories and co-Artinian
subcategories) settles rejectivity of `L_B` once `L` is shown strict and
co-Artinian, but `C_k` needs either a projectivity statement for the lifts
`(P(E),k)` in `L` (that `Hom((P(E),k),-)` carries pseudo-epis to
surjections) or a different intrinsic chain with the same section drop.
The numerical locality (window stability, Section 5) is consistent with
`C_k` being rejective.

(G2) The directed deletion inequality for tau-categories.  In the
tau-category `C_k`, the hammock of `(P(E),k)` is a finite hammock (RV),
so `e>=0` with equality iff thin (RV §8, combinatorial).  The missing
part is `c>=r` (Claim 9) for tau-categories: its directed proof used
Scheuer's canonical decomposition (combinatorial on hammocks) and the
one-point-extension almost split sequence (Simson--Skowronski XV.1.6,
module-theoretic) plus an `Ext^1` side-transfer lemma.  The natural
tau-categorical replacement is Iyama's Nakayama-pair theory (II, 2.1--2.3:
a new mesh corresponds to a Nakayama pair `(Y,p)` in the factor category,
with `s^-(Y)` and `s^+(p)` describing the two sides).  Not done.

(G3) The identity of Section 2--3 (needs (G1)).

(G4) Equality.  If `S(A)=0` then every step drop vanishes; the first drop
(no lifts deleted) is `e(H(E))+c_1-r_1`, so every radical-layer hammock
`H(E)` is thin.  Needed: "all `H(E)` thin implies `beta(A)<=2`" without
passing to the universal cover.  Thinness of `H(E)` only says every layer
`X(d)` is at most one-dimensional, not that modules are multiplicity-free
(loop_x3_arm_dx2 has thin sections and `[P(E):E]=3`), so this is a real
gap.

## 5. Test results (2026-08-22T01:10+09:00)

`.research-scratch/magnitude-module-categories/claude-layered-drop/layered_drop.py`
(exact integer Schur complements and rational inverses, from `Gamma_A` and
the radical layers only; engine qpa GF(2) for the AR data).  Scope: the 24
algebras / 88 pairs of the first census and the 24 representation-finite
algebras / 68 pairs of the broad cyclic census, 156 pairs in all, including
Iyama XDE(3), which admits no connected cyclic Galois cover from an arrow
grading.

```text
drop(E)  = Delta :  156/156        drop'(E) = Delta :  156/156
drop = drop'     :  156/156        window-stable (lo=-2,hi=L+4 vs -4,L+8): 156/156
h = (K_C[S,S])^(-1) entrywise >= 0 : 156/156 (top and bottom sections)
K_C[S,S] singular : 0
```

Structure seen in all 156 pairs (both sections): `|S|=N_E`; every
inherited entry of `KL` (arrows with `d_max X=d_max Y+1`, meshes with
`d_max(tau X)=d_max X-2`) survives the Schur complement unchanged; the
non-inherited entries of `K_C[S,S]` are `-1` (new layered arrow) or `+1`
(new layered mesh) and occur in 19 pairs (loop_x3_arm_dx2, Iyama XDE(3),
bowtie at `star`, the `x^3`-only and `rad^3` loop algebras, the two
`R_E=-1` algebras); `a,b` have entries in `{-2,-1,0,1}`; `h` is an integer
matrix with nonnegative entries; the Schur corrections that reach rows or
columns of `S` live at levels `>=-1` and `<=L+1` (so the window stability
is structural).  The naive count `2N_S-(arrows)-p_S-1` equals `Delta` in
only 95 pairs: it is the Schur/hammock pairing `a^T h b-1`, i.e. the
excess plus the new-arrow/new-mesh terms of the rejective subcategory,
that equals `Delta`.

Thinness census (`thin_check.py`, same 48 algebras): `S(A)=0` iff every
radical-layer hammock `H(E)` is thin, with no exception in either
direction.  This is the data behind gap (G4).

In particular the identity holds in the two pairs where `R_E=-1`
(`S1_L1+a+b_rad2` at `E=S_2`, `S4_triangle+rev21_rad2` at `E=S_3`), where the
framework note's termwise split fails.  So the section drop is the
intrinsic quantity that equals `Delta` in every tested case, and
`Delta>=0` is exactly the statement that the top (or bottom) section,
with the rejective-subcategory structure of `C`, has nonnegative deletion
drop.

## 6. Two dead ends checked (2026-08-22T02:30+09:00)

- Realizing a window of the layered quiver `Gamma^Z` as the AR quiver of an
  honest directed algebra and then applying the directed theorem inside it:
  Brenner's Main Theorem (locally finite translation quivers without
  oriented cycles satisfying the hammock condition are AR quivers of
  locally representation-finite categories; sufficiency via the
  Auslander--Bongartz--Gabriel theorem, extraction lines 2969--2990) and
  Igusa--Todorov's numerical characterization (Main Theorem 2.1; its proof
  passes through the universal covering of the translation quiver, lines
  1050--1620) would do this, but the category so realized is the mesh
  category `k(Gamma^Z)`, i.e. a Galois `Z`-cover of the mesh category of
  `Gamma_A`.  Under the owner's return condition this is an equivalent
  covering reduction and is excluded, whichever theorem builds it.
- Consequently the only cover-free avatar of the route is Iyama's graded
  tau-category `G^(A-mod)` together with functor-category arguments in
  `Mod` of its degree cover; whether that degree cover is acceptable is the
  owner decision recorded above.

## 7. An Auslander-algebra reformulation (cover-free, exact)

Let `Gamma` be the Auslander algebra of `A`, `<-,->` its Euler form,
`V=Gamma/rad Gamma`, `P_S=Hom_A(-,S)` and `I_S=D Hom_A(S,-)` for the simple
`A`-modules `S`, `P_Sigma=(+)P_S`, `I_Sigma=(+)I_S`.  Then

```text
chi(A-mod) = <V,V>,     n = <P_Sigma,P_Sigma> = <I_Sigma,I_Sigma>,
chi(A-mod)-n = <V - I_Sigma, V - P_Sigma>
             = <V' - I_Sigma/soc I_Sigma, V' - rad P_Sigma>,
```

where `V'` is the sum of the simple `Gamma`-modules at the nonsimple
`A`-modules.  (Proof: `[P_Sigma]=t`, `[I_Sigma]=u` in the basis of simple
`Gamma`-modules, `K t = s`, `u^T K = s^T`, `s^T H s = n`; this is the
identity `S=(u-1)^T K(t-1)` of the earlier notes.)  Conjecture A's
inequality is therefore a positivity statement for the Euler form of the
Auslander algebra on two explicit virtual modules.  No positivity argument
is known; recorded as a direct angle that does not leave `A-mod`.
